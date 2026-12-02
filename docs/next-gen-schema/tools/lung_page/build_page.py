"""Build the preview page: one section's two-plane figure, and a "Show report" modal for choosing the section.

Usage: python3 build_page.py <14-lung-staging-demonstration.md> <out_dir> [--work DIR --tour tour.json --graph DIR]
With --work (the folder of per-section report files), --tour (the tour content) and --graph (a folder of graph
*.jsonl files), the page also carries the guided tour, with every record and definition it shows filled in from
those files; a record or definition that cannot be found stops the build.
Figures drawn so far are listed in FIGURES; the others show their text and say they are not drawn yet.
"""
import argparse, html, json, re, sys
from pathlib import Path

FIGURES = {name: name.lower().replace(" ", "-") + ".svg" for name in
           ("Lungs and Airways", "Pleura", "Mediastinum and Hila", "Bones", "Chest Wall and Soft Tissues", "Upper Abdomen", "Impression")}

ap = argparse.ArgumentParser()
ap.add_argument("source"); ap.add_argument("out")
ap.add_argument("--work"); ap.add_argument("--tour"); ap.add_argument("--graph")
args = ap.parse_args()
source, out = Path(args.source), Path(args.out)
block = re.search(r"<!-- report:start -->\n(.*?)<!-- report:end -->", source.read_text(), re.S).group(1)


def inline(text):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(text))


# Walk the report: a bold line ending in a colon, or an "Impression" heading, starts a section.
parts, sections, current = [], [], None
for raw in block.strip().split("\n"):
    line = raw.strip()
    heading = re.fullmatch(r"\*\*(.+?):\*\*(.*)", line) or re.fullmatch(r"###\s+\*\*(.+?):\*\*", line)
    if heading and heading.group(1) not in ("Findings",):
        name = heading.group(1)
        rest = heading.group(2).strip() if heading.re.groups > 1 else ""
        findings = current is not None or name not in ("Date of Exam", "Technique", "Indication", "Comparison")
        if findings and name not in ("Date of Exam", "Technique", "Indication", "Comparison"):
            current = {"name": name, "paras": []}
            sections.append(current)
            parts.append(("section", current))
            if rest:
                current["paras"].append(rest)
            continue
        parts.append(("plain", f"<p><strong>{html.escape(name)}:</strong> {inline(rest)}</p>"))
        current = None
        continue
    if line == "---":
        parts.append(("plain", "<hr>")); current = None; continue
    if line.startswith("###"):
        parts.append(("plain", f"<h3>{inline(line.lstrip('#').strip())}</h3>")); current = None; continue
    if not line:
        if current is not None:
            current["paras"].append("")
        continue
    if current is not None:
        current["paras"].append(line)
    elif parts and parts[-1][0] == "plain" and parts[-1][1].startswith("<p><strong>") and parts[-1][1].endswith(": </p>"):
        parts[-1] = ("plain", parts[-1][1][:-4] + inline(line) + "</p>")
    else:
        parts.append(("plain", f"<p>{inline(line)}</p>"))


def paras_html(paras):
    text = "\n".join(paras).strip()
    return "".join(f"<p>{inline(p.replace(chr(10), ' '))}</p>" for p in re.split(r"\n\s*\n", text) if p.strip())


report_html = []
for kind, item in parts:
    if kind == "plain":
        report_html.append(item)
    else:
        drawn = item["name"] in FIGURES
        report_html.append(
            f'<button class="section{" drawn" if drawn else ""}" data-section="{html.escape(item["name"])}">'
            f'<span class="head">{html.escape(item["name"])}'
            f'<span class="tag">{"drawn" if drawn else "not drawn yet"}</span></span>'
            f'{paras_html(item["paras"])}</button>')

PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Lung Staging, Two Planes</title>
<style>
:root{--ink:#1f2937;--muted:#65758e;--rule:#d8dee8;--accent:#2563eb;--bg:#fff;--panel:#f6f8fb;--hh:56px;--panelw:clamp(300px,26vw,380px)}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,sans-serif}
header{position:sticky;top:0;z-index:3;display:flex;gap:14px;align-items:center;padding:8px 16px;background:var(--bg);border-bottom:1px solid var(--rule);min-height:var(--hh)}
header .mark{height:28px;width:28px;display:block;flex:none}
header h1{font-size:18px;margin:0;font-weight:700} header .sub{color:var(--muted);font-size:14px}
header .spacer{flex:1}
header .prov{color:var(--muted);font-size:12.5px}
header a.bg{color:var(--accent);font-size:14px;text-decoration:none} header a.bg:hover{text-decoration:underline}
button.show{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border:1px solid var(--accent);color:var(--accent);background:#fff;border-radius:6px;cursor:pointer}
button.show:hover{background:#eef3ff}
button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
main svg{display:block;width:100%;height:auto}
.pending{max-width:900px;margin:32px auto;padding:0 16px} .pending .note{color:var(--muted)}
footer{display:flex;gap:8px;align-items:center;justify-content:center;padding:18px 16px;color:var(--muted);font-size:13px;border-top:1px solid var(--rule)}
footer img{height:18px;width:18px}
dialog{width:min(920px,calc(100vw - 32px));max-height:calc(100vh - 48px);border:1px solid var(--rule);border-radius:10px;padding:0}
dialog::backdrop{background:rgba(15,23,42,.45)}
.modal-head{position:sticky;top:0;display:flex;justify-content:space-between;align-items:center;padding:12px 18px;background:#fff;border-bottom:1px solid var(--rule)}
.modal-head h2{margin:0;font-size:16px} .modal-head .hint{color:var(--muted);font-size:13px}
.close{font:inherit;font-size:20px;border:0;background:none;cursor:pointer;color:var(--muted)}
.report{padding:8px 18px 18px;font-size:15px;line-height:1.5} .report hr{border:0;border-top:1px solid var(--rule)}
button.section{display:block;width:100%;text-align:left;font:inherit;color:inherit;background:none;border:1px solid transparent;border-radius:8px;padding:6px 10px;margin:4px -10px;cursor:pointer}
button.section:hover{background:var(--panel);border-color:var(--rule)}
button.section.current{border-color:var(--accent);background:#eef3ff}
button.section p{margin:4px 0}
.head{display:flex;gap:10px;align-items:baseline;font-weight:700}
.tag{font-weight:600;font-size:12px;color:var(--muted);border:1px solid var(--rule);border-radius:10px;padding:0 7px}
button.section.drawn .tag{color:#15803d;border-color:#86efac}
/* The tour: the figure area is everything left of the panel and below the header. */
#stage{position:fixed;top:var(--hh);left:0;right:var(--panelw);bottom:0;z-index:1;background:var(--bg);pointer-events:none}
#stage svg{display:block;width:100%;height:100%}
#panel{position:fixed;top:var(--hh);right:0;bottom:0;width:var(--panelw);z-index:2;display:flex;flex-direction:column;background:var(--panel);border-left:1px solid var(--rule)}
#panel[hidden],#stage[hidden]{display:none}
#panel .scroll{flex:1;overflow-y:auto;padding:16px 18px 8px}
#panel .brand{padding:10px 18px 12px;background:var(--panel)} #panel .brand img{display:block;height:40px;width:auto;margin:0 auto}
#panel h2{font-size:19px;line-height:1.25;margin:0 0 4px;padding-right:34px} #panel h2:focus{outline:none}
#panel .count{color:var(--muted);font-size:13px;margin:0 0 12px}
#panel p{font-size:15px;line-height:1.5;margin:0 0 10px}
#panel .rec{margin:14px 0 4px} #panel .rec .label{font-size:13px;font-weight:700;margin:0}
#panel .rec .fmt{font-size:12px;color:var(--muted);margin:0 0 4px}
#panel pre{margin:0;padding:8px 10px;background:#fff;border:1px solid var(--rule);border-radius:6px;font:12px/1.4 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;max-height:260px;overflow:auto}
#panel .explore{margin:14px 0 0;padding:0;list-style:none} #panel .explore p{margin:0 0 6px;font-weight:600}
#panel .explore button{display:block;width:100%;text-align:left;font:inherit;font-size:14px;line-height:1.4;color:var(--accent);background:#fff;border:1px solid var(--rule);border-radius:6px;padding:6px 10px;margin:0 0 6px;cursor:pointer}
#panel .explore button:hover{background:#eef3ff}
#panel .finish{font-weight:600} #panel .finish a{color:var(--accent)}
#panel .nav{display:flex;gap:8px;align-items:center;padding:10px 18px 14px;border-top:1px solid var(--rule);background:var(--panel)}
#panel .nav button{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:6px;cursor:pointer;border:1px solid var(--accent);color:var(--accent);background:#fff}
#panel .nav button.next{background:var(--accent);color:#fff;margin-left:auto}
#panel .nav button:disabled{opacity:.4;cursor:default}
#panel .x{position:absolute;top:6px;right:8px;font:inherit;font-size:22px;line-height:1;width:32px;height:32px;border:0;background:none;cursor:pointer;color:var(--muted)}
#panel .scroll{animation:fade .18s ease-out}
@keyframes fade{from{opacity:.4}to{opacity:1}}
@media (prefers-reduced-motion:reduce){#panel .scroll{animation:none}}
@media (max-width:820px){
  header .sub,header .prov{display:none}
  :root{--panelw:100vw}
  #stage{right:0;bottom:46vh} #panel{top:auto;height:46vh;width:100%;border-left:0;border-top:1px solid var(--rule)}
}
</style></head><body>
<header id="hdr"><img class="mark" src="assets/mark.svg" alt="Open Imaging Data Model" width="28" height="28">
<button class="show" id="show">Show report</button><button class="show" id="tourbtn" hidden>Tour</button>
<h1 id="title"></h1><span class="sub">CT chest with contrast · lung cancer staging</span>
<span class="spacer"></span><span class="prov">Provisional definitions · synthesized clinical data</span><a class="bg" href="background.html">Background</a></header>
<div id="stage" hidden></div>
<main id="main"></main>
<footer><img src="assets/mark.svg" alt="" width="18" height="18"><span>Open Imaging Data Model</span></footer>
<aside id="panel" role="dialog" aria-label="Guided tour" hidden><button class="x" id="tourclose" aria-label="Close the tour">×</button><div class="scroll" id="tourbody" aria-live="polite"></div>
<div class="brand"><img src="assets/logo-color.svg" alt="Open Imaging Data Model"></div><div class="nav"><button id="back">Back</button><button class="next" id="next">Next</button></div></aside>
<dialog id="dlg"><div class="modal-head"><div><h2>Report</h2><span class="hint">Click a section to show it in two planes.</span></div><button class="close" id="close" aria-label="Close">×</button></div>
<div class="report">@@REPORT@@</div></dialog>
<script>
const DATA = @@DATA@@;
const VERSION = @@VERSION@@;
const TOUR = @@TOUR@@;
const DEFAULT = 'Lungs and Airways';
const dlg = document.getElementById('dlg');
const hashName = () => { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return ''; } };
const svgCache = {};
let currentName = DEFAULT;
async function fetchSvg(file, v) {
  const key = file + '?v=' + v;
  if (!(key in svgCache)) svgCache[key] = fetch(key).then(r => { if (!r.ok) throw new Error(key + ' ' + r.status); return r.text(); });
  return svgCache[key];
}
// The figure goes into the page itself, not as an image, so its links to other sections can be followed.
async function show(name, replace) {
  const s = DATA[name]; if (!s) return;
  currentName = name; document.getElementById('title').textContent = name;
  const main = document.getElementById('main');
  if (s.figure) {
    const svg = await fetchSvg(s.figure, VERSION[name]);
    main.innerHTML = svg;
    const figure = main.querySelector('svg');
    figure.removeAttribute('width'); figure.removeAttribute('height');
    figure.style.width = '100%'; figure.style.height = 'auto'; figure.style.display = 'block';
  } else {
    main.innerHTML = `<div class="pending"><h2>${name}</h2>${s.text}<p class="note">This section is not drawn in two planes yet.</p></div>`;
  }
  document.querySelectorAll('button.section').forEach(b => b.classList.toggle('current', b.dataset.section === name));
  if (hashName() !== name) history[replace ? 'replaceState' : 'pushState'](null, '', '#' + encodeURIComponent(name));
  if (!replace) window.scrollTo(0, 0);
}
window.addEventListener('hashchange', () => { closeTour(false); show(hashName()); });
document.getElementById('show').onclick = () => dlg.showModal();
document.getElementById('close').onclick = () => dlg.close();
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
document.querySelectorAll('button.section').forEach(b => b.onclick = () => { show(b.dataset.section); dlg.close(); window.scrollTo(0, 0); });
const hdr = document.getElementById('hdr');
const setHeader = () => document.documentElement.style.setProperty('--hh', hdr.offsetHeight + 'px');
setHeader(); window.addEventListener('resize', setHeader);

// ---- The guided tour ----
const stops = TOUR ? TOUR.slides.flatMap((slide, si) => slide.stops.map((stop, k) => ({slide, si, k, n: slide.stops.length, stop}))) : [];
const stage = document.getElementById('stage'), panel = document.getElementById('panel');
const body = document.getElementById('tourbody'), backBtn = document.getElementById('back'), nextBtn = document.getElementById('next');
const tourBtn = document.getElementById('tourbtn');
let at = 0, open = false, token = 0;
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
// Everything outside the stop's region, over the figure: a white veil with the region cut out.
function veil(svg, [x, y, w, h]) {
  const r = stage.getBoundingClientRect(), k = Math.min(r.width / w, r.height / h);
  const vw = r.width / k, vh = r.height / k, vx = x + w / 2 - vw / 2, vy = y + h / 2 - vh / 2;
  let p = svg.querySelector('#tour-veil');
  if (!p) { p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.id = 'tour-veil'; svg.append(p); }
  p.setAttribute('d', `M${vx} ${vy}h${vw}v${vh}h${-vw}zM${x} ${y}h${w}v${h}h${-w}z`);
  p.setAttribute('fill', '#fff'); p.setAttribute('fill-opacity', '.7'); p.setAttribute('fill-rule', 'evenodd'); p.style.pointerEvents = 'none';
}
window.addEventListener('resize', () => { if (open) { const svg = stage.querySelector('svg'); if (svg) veil(svg, stops[at].stop.region); } });
async function showStop(i) {
  at = i; const t = stops[i], mine = ++token;
  const svgText = await fetchSvg(t.stop.figure + '.svg', VERSION[t.stop.figure]);
  if (mine !== token || !open) return;
  stage.innerHTML = svgText;
  const svg = stage.querySelector('svg'), [x, y, w, h] = t.stop.region;
  svg.removeAttribute('width'); svg.removeAttribute('height'); svg.removeAttribute('preserveAspectRatio');
  svg.setAttribute('viewBox', `${x} ${y} ${w} ${h}`);
  svg.style.pointerEvents = 'none';
  veil(svg, t.stop.region);
  document.getElementById('title').textContent = t.stop.section;
  body.replaceChildren();
  const title = el('h2', null, t.slide.title); title.id = 'tourtitle'; title.tabIndex = -1; body.append(title);
  panel.setAttribute('aria-labelledby', 'tourtitle');
  body.append(el('p', 'count', `Slide ${t.si + 1} of ${TOUR.slides.length}` + (t.n > 1 ? ` · stop ${t.k + 1} of ${t.n}` : '')));
  t.stop.text.forEach(p => { const e = el('p'); e.innerHTML = p; body.append(e); });
  if (t.stop.explore) {
    const box = el('div', 'explore'); box.append(el('p', null, t.stop.explore.intro));
    t.stop.explore.links.forEach(l => {
      const b = el('button', null, l.section + ': ' + l.text); b.type = 'button';
      b.onclick = () => { closeTour(false); show(l.section); };
      box.append(b);
    });
    body.append(box);
  }
  (t.stop.records || []).forEach(r => {
    const box = el('div', 'rec');
    box.append(el('p', 'label', r.label), el('p', 'fmt', 'working format, not the final exchange format'), el('pre', null, r.text));
    body.append(box);
  });
  if (t.stop.finish) {
    const f = el('p', 'finish');
    const phrase = 'read the background on this worked example';
    const pre = t.stop.finish.split(phrase);
    f.append(pre[0]);
    if (pre.length > 1) { const a = el('a', null, phrase); a.href = 'background.html'; f.append(a, pre.slice(1).join(phrase)); }
    body.append(f);
  }
  body.scrollTop = 0;
  backBtn.disabled = i === 0;
  nextBtn.textContent = i === stops.length - 1 ? 'Explore the report' : 'Next';
  return title;
}
function seen() { try { localStorage.setItem('lung-tour-seen', '1'); } catch (e) {} }
async function openTour() {
  if (!stops.length || open) return;
  open = true; seen();
  panel.hidden = false; stage.hidden = false;
  const title = await showStop(0);
  if (title) title.focus();
}
function closeTour(focusButton) {
  if (!open) return;
  open = false; token++;
  panel.hidden = true; stage.hidden = true; stage.replaceChildren();
  document.getElementById('title').textContent = currentName;
  if (focusButton) tourBtn.focus();
}
function step(d) {
  const i = at + d;
  if (i < 0) return;
  if (i >= stops.length) { closeTour(false); dlg.showModal(); return; }
  showStop(i);
}
if (stops.length) {
  tourBtn.hidden = false;
  tourBtn.onclick = openTour;
  document.getElementById('tourclose').onclick = () => closeTour(true);
  backBtn.onclick = () => step(-1);
  nextBtn.onclick = () => step(1);
  document.addEventListener('keydown', e => {
    if (!open || dlg.open) return;
    if (e.key === 'Escape') { e.preventDefault(); closeTour(true); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    else if (e.key === 'Tab') {
      const f = [...panel.querySelectorAll('button:not(:disabled),a[href]')];
      const first = f[0], last = f[f.length - 1];
      if (!panel.contains(document.activeElement)) { e.preventDefault(); (e.shiftKey ? last : first).focus(); }
      else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
}

// A plain load shows the default section, written into the address in place: it is not a section link.
// The tour opens by itself on a first visit when the address names no section other than the default.
const start = hashName();
const plain = !start || start === DEFAULT;
show(start in DATA ? start : DEFAULT, true).then(() => {
  if (!plain || !stops.length) return;
  let first = true;
  try { first = !localStorage.getItem('lung-tour-seen'); } catch (e) {}
  if (first) openTour();
});
</script></body></html>
"""

data = {s["name"]: {"figure": FIGURES.get(s["name"]), "text": paras_html(s["paras"])} for s in sections}
version = {name: int((out / f).stat().st_mtime) for name, f in FIGURES.items()}


def die(message):
    sys.exit(f"build_page.py: {message}")


def build_tour():
    """Read the tour content and fill in each record and definition from the files it names."""
    if not (args.tour and args.work and args.graph):
        return None, {}
    tour = json.load(open(args.tour))
    work, reports = Path(args.work), {}

    def report_lines(slug):
        if slug not in reports:
            path = work / f"{slug}.report.jsonl"
            if not path.exists():
                die(f"no report file for section {slug!r}: {path}")
            reports[slug] = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        return reports[slug]

    nodes, edges = {}, []
    for f in sorted(Path(args.graph).glob("*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                d = json.loads(l)
                if d.get("node") == "Edge":
                    edges.append(d)
                else:
                    nodes[d["id"]] = d

    def pretty(obj, indent=0):
        """2-space JSON; an array of scalars, or a short object of scalars, stays on one line."""
        scalar = lambda v: not isinstance(v, (dict, list))
        if isinstance(obj, list) and all(scalar(v) for v in obj):
            return json.dumps(obj, ensure_ascii=False)
        if isinstance(obj, dict) and obj and all(scalar(v) for v in obj.values()):
            one = json.dumps(obj, ensure_ascii=False)
            if len(one) <= 50:
                return one
        pad = " " * (indent + 2)
        if isinstance(obj, dict) and obj:
            body = ",\n".join(f"{pad}{json.dumps(k, ensure_ascii=False)}: {pretty(v, indent + 2)}" for k, v in obj.items())
            return "{\n" + body + "\n" + " " * indent + "}"
        if isinstance(obj, list) and obj:
            return "[\n" + ",\n".join(pad + pretty(v, indent + 2) for v in obj) + "\n" + " " * indent + "]"
        return json.dumps(obj, ensure_ascii=False)

    def record_text(ref):
        if "definition" in ref:
            el = nodes.get(ref["definition"]) or die(f"definition {ref['definition']} not in the graph")
            kids = sorted((e for e in edges if e["edge"] == "HAS_VALUE" and e["from"] == el["id"]),
                          key=lambda e: e.get("props", {}).get("rank", 0))
            ids = [e["to"] for e in kids]
            values = []
            for vid in ids:
                v = nodes.get(vid) or die(f"value {vid} of {el['id']} not in the graph")
                item = {"id": vid, "name": v["name"]}
                parents = [e["to"] for e in edges if e["edge"] == "SUBTYPE_OF" and e["from"] == vid and e["to"] in ids]
                if parents:
                    item["subtype_of"] = parents[0] if len(parents) == 1 else parents
                values.append(item)
            if not values:
                die(f"definition {el['id']} has no values")
            return pretty({"id": el["id"], "node": el["node"], "name": el["name"], "values": values})
        rec = ref["record"]
        lines = report_lines(rec["section"])
        if "id" in rec:
            found = [d for d in lines if rec["id"] in (d.get("observation"), d.get("assessment"))]
        else:
            a, b = rec["relation"]
            found = [d for d in lines if d.get("from") == a and d.get("to") == b]
        if len(found) != 1:
            die(f"record {rec} matched {len(found)} lines in {rec['section']}.report.jsonl")
        return pretty(found[0])

    versions = {}
    for slide in tour["slides"]:
        for stop in slide["stops"]:
            fig = out / (stop["figure"] + ".svg")
            if not fig.exists():
                die(f"figure {stop['figure']} was not drawn")
            versions[stop["figure"]] = int(fig.stat().st_mtime)
            slug = stop["figure"]
            if slug.startswith("view-"):
                vf = Path(args.tour).parent / "views" / (slug[5:] + ".json")
                slug = json.load(open(vf))["section"]
            names = {v[:-4]: k for k, v in FIGURES.items()}
            stop["section"] = names.get(slug) or die(f"no section for figure {stop['figure']}")
            stop["records"] = [{"label": r["label"], "text": record_text(r)} for r in stop.get("records", [])]
    tour.pop("note", None)
    return tour, versions


tour, tour_versions = build_tour()
version.update({k: v for k, v in tour_versions.items() if k not in version})
page = (PAGE.replace("@@REPORT@@", "".join(report_html))
        .replace("@@DATA@@", json.dumps(data).replace("</", "<\\/"))
        .replace("@@VERSION@@", json.dumps(version))
        .replace("@@TOUR@@", json.dumps(tour).replace("</", "<\\/")))
(out / "index.html").write_text(page)
print("sections:", ", ".join(data), "| tour:", f"{sum(len(s['stops']) for s in tour['slides'])} stops" if tour else "none")
