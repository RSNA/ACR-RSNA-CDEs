"""Write one section of the lung staging report in the renderer's line format (preview only).

Usage: python3 convert.py <14.md> <merged fixture .jsonl> <section heading> <out.jsonl>

The text is the section as the report now reads (14 §2). Observations come from the merged build's fixture,
by its section keys; their spans are found again in the current text. A quote the current text no longer
holds stops the conversion instead of being drawn wrong.
"""
import json, re, sys

md, fixture, heading, out = sys.argv[1:5]

# Sections of the current report and the merged fixture's keys that now fall in each (C21).
KEYS = {"Lungs and Airways": ["lungs"], "Pleura": ["pleura"],
        "Mediastinum and Hila": ["mediastinum", "heart", "vasculature", "esophagus"],
        "Bones": ["bones"], "Chest Wall and Soft Tissues": ["chestwall"], "Upper Abdomen": ["abdomen"],
        "Impression": ["impression"]}
# Quotes whose words changed in the report since the merged build.
QUOTES = {"Normal caliber without wall thickening": "normal in caliber without wall thickening", "Normal caliber": "normal in caliber"}
# The merged build's five-way certainty words, as the two flags (S136): a flat statement carries none.
FLAG = {"certain yes": None, "certain no": None, None: None, "near-certain yes": "near-certain",
        "near-certain no": "near-certain", "everything else": "possible"}
# The owner's answers (2026-12-01): "consistent with" and "highly suspicious for" are near-certain.
OWNER_FLAG = {"highly suspicious for primary lung cancer": "near-certain"}
# The relation saying an Impression Observation and a Findings Observation are about the same thing (S133).
SAME_REFERENT = "SAME_REFERENT"
# The owner's answers (2026-12-01): thymic involution is a finding class (S142); the central pulmonary arteries are
# the pulmonary arteries in the hila (C22), which RadLex 4.4 has no node for.
SUBJECT = {"obs-thymus": ("FC-905022", {"DE-000001": "present"})}
INTENDED = {"obs-pe": "pulmonary artery in the pulmonary hilum"}
SECTION_OF = {key: name for name, keys in KEYS.items() for key in keys}

block = re.search(r"<!-- report:start -->\n(.*?)<!-- report:end -->", open(md).read(), re.S).group(1)
match = re.search(r"^(?:###\s+)?\*\*" + re.escape(heading) + r":\*\*\s*\n(.*?)(?=^\*\*[^*\n]+:\*\*|^---|\Z)", block, re.S | re.M)
text = " ".join(p.strip().replace("\n", " ") for p in re.split(r"\n\s*\n", match.group(1)) if p.strip())
text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)

rows = [json.loads(line) for line in open(fixture) if line.strip()]
by_id = {r["observation"]: r for r in rows if "observation" in r}
keys = KEYS[heading]
problems, lines, ids = [], [{"report": "rep-lung-staging-" + keys[0], "text": text}], set()


def where(quote, after=0):
    start = text.find(quote, after)
    if start < 0:
        problems.append(f'quote not in the current text: "{quote}"')
    return start


def observation(r, here=True):
    quote = QUOTES.get(r["quote"], r["quote"])
    flags = {k: FLAG[a.get("certainty")] for k, a in r["attributes"].items()}
    if quote in OWNER_FLAG:
        flags["DE-000001"] = OWNER_FLAG[quote]
    if FLAG[r["where"].get("certainty")]:
        flags["location"] = FLAG[r["where"]["certainty"]]
    obs = {"observation": r["observation"], "subject": r["what"], "location": r["where"]["location"],
           "values": {k: ("present" if a["value"] == "indeterminate" else a["value"])  # S134: a hedge is present, flagged
                      for k, a in r["attributes"].items() if not k.startswith("MS-")},
           "measurements": {k: {"value": a["value"], "unit": a["unit"]} for k, a in r["attributes"].items() if k.startswith("MS-")},
           "quote": quote}
    if r["observation"] in SUBJECT:
        obs["subject"], obs["values"] = SUBJECT[r["observation"]]
    if r["where"].get("pending_radlex"):
        obs["stand_in_for"] = INTENDED.get(r["observation"], r["where"]["pending_radlex"]["intended"])
    if here:
        start = where(quote)
        obs["span"] = [start, start + len(quote)]
    else:
        obs["stated_in"] = SECTION_OF[r["section"]]
    flags = {k: v for k, v in flags.items() if v}
    if flags:
        obs["certainty"] = flags
    return obs


elsewhere = []
def need(ident):
    if ident not in ids and ident not in elsewhere:
        elsewhere.append(ident)

for r in rows:
    if r.get("section") not in keys:
        continue
    if "observation" in r:
        lines.append(observation(r)); ids.add(r["observation"])
    elif "connection" in r:
        quote = r["quote"]; start = where(quote)
        target = r["to"].get("location") or r["to"].get("observation")
        line = {"connection": r["id"], "kind": r["connection"], "from": r["from"], "to": target,
                "presence": r["presence"], "quote": quote, "span": [start, start + len(quote)]}
        if FLAG[r.get("certainty")]:
            line["certainty"] = FLAG[r["certainty"]]
        lines.append(line); need(r["from"])
        if "observation" in r["to"]:
            need(target)
    elif "assessment" in r:
        values = {r["classification"]["element"]: r["classification"]["value"]}
        values.update({de: c["value"] for de, c in r["categories"].items()})
        # Each category rests on everything behind it, the absences included (D41); the stage group on T, N, and M.
        rests = {de: c.get("rests_on", []) + c.get("also_rests_on", []) + c.get("rests_on_categories", [])
                 for de, c in r["categories"].items()}
        rests = {de: grounds for de, grounds in rests.items() if grounds}
        start = where(r["quote"])
        lines.append({"assessment": r["id"] if "id" in r else r["assessment"], "scheme": r["scheme"], "of": r["of"],
                      "values": values, "rests_on": rests, "quote": r["quote"], "span": [start, start + len(r["quote"])]})
        for grounds in rests.values():
            for ground in grounds:
                if ground not in values:
                    need(ground)
for r in rows:
    if "relation" in r and r["from"] in ids:  # a relation belongs to the section that asserts it
        name = r["relation"]
        need(r["from"]); need(r["to"])
        lines.append({"relation": name, "from": r["from"], "to": r["to"], "quote": r.get("quote", "")})
for ident in elsewhere:
    if ident not in ids:
        lines.append(observation(by_id[ident], here=False))
lines.sort(key=lambda line: 0 if "report" in line else 1 if "span" in line and "observation" in line else 2 if "observation" in line else 3)
if problems:
    sys.exit("cannot draw " + heading + " yet:\n  " + "\n  ".join(problems))
open(out, "w").write("".join(json.dumps(line) + "\n" for line in lines))
print(f"{heading}: {len(ids)} observations here, {len(elsewhere)} stated elsewhere, {len(lines) - 1 - len(ids) - len(elsewhere)} relations, connections, and stages")
