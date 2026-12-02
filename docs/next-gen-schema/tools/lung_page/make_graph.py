"""Side copy of the merged build's definitions, adjusted only so the renderer's loader accepts them (preview only)."""
import json, sys
from pathlib import Path
src, dst = sys.argv[1], sys.argv[2]
DROP_PROPS = {"clinical_values"}
DROP_EDGES = set(sys.argv[3:])
# The staging definitions, the link from lung cancer to the scheme included, live in the repository (S143).
STAGING = set(json.load(open(Path(__file__).resolve().parents[2].joinpath("examples", "lung-staging", "staging_ids.json")))) - {None}
# Thymic involution is a finding class (S142), not a descriptor of the thymus.
THYMUS_DE = {"DE-905004", "EDGE-905040", "EDGE-905041", "EDGE-905042", "EDGE-905043", "V-905010", "V-905011", "V-905012"}
out = []
for line in open(src):
    if not line.strip():
        continue
    r = json.loads(line)
    if "props" in r:
        r["props"] = {k: v for k, v in r["props"].items() if k not in DROP_PROPS}
    r.pop("can_be_described_as", None)
    if r.get("node") == "Edge" and r.get("id") in DROP_EDGES:
        continue
    if r.get("id") in THYMUS_DE or r.get("id") in STAGING:
        continue
    out.append(r)
# The solid component's long-axis size, not yet bound to it in the definitions (preview only).
out.append({"edge": "HAS_MEASUREMENT", "from": "FC-000009", "id": "EDGE-905990", "node": "Edge",
            "props": {"status": "proposed-to-reviewer"}, "to": "MS-000001",
            "version": {"contributors": [{"id": "AGENT-000001", "role": "author", "via": "lung-two-planes-figure-2026-12-01"}],
                        "created": "2026-12-01", "last_modified": "2026-12-01", "number": 1, "published": None}})
VERSION = {"contributors": [{"id": "AGENT-000001", "role": "author", "via": "lung-two-planes-figure-2026-12-01"}],
           "created": "2026-12-01", "last_modified": "2026-12-01", "number": 1, "published": None}
out.append({"bindings": [], "defined_concept": False, "id": "FC-905022", "name": "thymic involution", "node": "FindingClass",
            "definition": "Replacement of thymic tissue by fat (S142).", "status": "pending-confirmation", "synonyms": [], "version": VERSION})
out.append({"edge": "SCOPED_TO", "from": "FC-905022", "id": "EDGE-905991", "node": "Edge", "to": "RID1430", "version": VERSION,
            "props": {"kind": "specific", "status": "pending-confirmation", "strength": "required"}})
# The staging output (S97) needs two declarations the shared schema lacks: a scheme has its elements, and a
# value can be a subtype of another value (N2a under N2). Widened in the side copy's declarations only.
from pathlib import Path
rels = Path(dst).with_name("relationships.jsonl")
decl = [json.loads(line) for line in rels.read_text().splitlines() if line.strip()]
for d in decl:
    if d.get("id") == "HAS_DATA_ELEMENT" and "AssessmentScheme" not in d["domain"]:
        d["domain"].append("AssessmentScheme")
    if d.get("id") == "SUBTYPE_OF" and "Value" not in d["domain"]:
        d["domain"].append("Value"); d["range"].append("Value")
rels.write_text("".join(json.dumps(d) + "\n" for d in decl))
open(dst, "w").write("".join(json.dumps(r) + "\n" for r in out))
print(len(out), "records")
