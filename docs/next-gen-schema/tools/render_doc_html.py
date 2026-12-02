#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.6", "pyyaml>=6"]
# ///
"""Render one bundle document as a self-contained, readable HTML page for publication.

  uv run docs/next-gen-schema/tools/render_doc_html.py 14-lung-staging-demonstration.md lung-staging-demonstration.html

Paths are relative to docs/next-gen-schema. The page has no external assets and no links:
every link in the document points at a file that is not published with it, so links are
kept as plain text. Pseudo-code blocks are set off by kind: a block after a paragraph that
starts "**How the report uses it**" is result graph; every other block is definition graph.
Marks in the right-hand column of a block (new, change, existing, provisional anatomy, and
so on) are colored. A report written between <!-- report:start --> and <!-- report:end -->
is drawn as a report.
"""
import argparse, datetime, html, os, re

import markdown, yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK_COL = 62
HEADS = ("FindingClass", "Diagnosis", "DataElement", "Grouping", "AssessmentScheme",
         "AnatomicLocation", "Anatomy description", "Observation", "Absent", "Assessment")


def split_frontmatter(text):
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4)
        return yaml.safe_load(text[4:end]), text[end + 5:]
    return {}, text


def mark_class(mark):
    m = mark.lower()
    if m.startswith("new"):
        return "m-new"
    if m.startswith("change") or m.startswith("moved"):
        return "m-change"
    if m.startswith("existing") or m.startswith("ours") or m.startswith("data"):
        return "m-existing"
    if m.startswith("provisional") or m.startswith("radlex"):
        return "m-anat"
    return "m-note"


def render_code_line(line, state):
    if line.lstrip().startswith("#"):
        state["mark"] = None
        return f'<span class="c-comment">{html.escape(line)}</span>'
    body, mark, cls = line, "", None
    if len(line) > MARK_COL and line[MARK_COL - 1] == " " and line[MARK_COL:].strip():
        if line[:MARK_COL].strip():
            body, mark = line[:MARK_COL], line[MARK_COL:]
            cls = state["mark"] = mark_class(mark.strip())
        elif state.get("mark"):
            body, mark, cls = "", line, state["mark"]
    elif line.strip():
        state["mark"] = None
    out = html.escape(body)
    for h in HEADS:
        if body.startswith(h):
            rest = body[len(h):]
            m = re.match(r"(\s+[A-Z]\d?\b)?", rest) if h in ("Observation", "Assessment") else None
            head = h + (m.group(1) if m and m.group(1) else "")
            out = f'<span class="c-head">{html.escape(head)}</span>' + html.escape(body[len(head):])
            break
    else:
        out = re.sub(r"^(\s+)([a-z][a-z -]*?)(\s{2,})",
                     lambda m: f'{m.group(1)}<span class="c-key">{m.group(2)}</span>{m.group(3)}', out, count=1)
    out = re.sub(r"\b(EXCEPT|HAS_COMPONENT|SUPPORTS)\b", r'<span class="c-rel">\1</span>', out)
    if mark:
        out += f'<span class="{cls}">{html.escape(mark)}</span>'
    return out


def render_code(code, kind):
    label = {"result": "Result graph · for orientation only", "definition": "Definition graph"}[kind]
    state = {"mark": None}
    lines = "\n".join(render_code_line(l, state) for l in code.rstrip("\n").split("\n"))
    return (f'<figure class="code code-{kind}"><figcaption>{label}</figcaption>'
            f'<pre tabindex="0"><code>{lines}</code></pre></figure>')


def preprocess(body):
    """Pull fenced blocks out (rendered by hand) and mark the report region."""
    blocks, out, prev, i = [], [], "", 0
    lines = body.split("\n")
    in_report = False
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            kind = "result" if prev.startswith("**How the report uses it**") else "definition"
            blocks.append(render_code("\n".join(lines[i + 1:j]), kind))
            out.append(f"\n<!--BLOCK{len(blocks) - 1}-->\n")
            i = j + 1
            continue
        if line.strip() == "<!-- report:start -->":
            in_report = True
            out.append('<div class="report" markdown="1">')
        elif line.strip() == "<!-- report:end -->":
            in_report = False
            out.append("</div>")
        elif in_report and line.startswith("### "):
            out.append('<p class="report-head" markdown="1">' + line[4:].replace("*", "").rstrip(":") + "</p>")
        else:
            # Nested list items are indented two spaces in the bundle; Python-Markdown wants four.
            out.append(re.sub(r"^  (?=[-*] |\d+\. )", "    ", line))
        if line.strip():
            prev = line.strip()
        i += 1
    return "\n".join(out), blocks


def unlink(htmltext):
    return re.sub(r'<a href="[^"]*">(.*?)</a>', r'<span class="ref">\1</span>', htmltext, flags=re.S)


def toc_html(tokens):
    items = []
    for t in tokens:
        for h in t.get("children", []):
            sub = "".join(f'<li><a href="#{c["id"]}">{c["name"]}</a></li>' for c in h.get("children", []))
            items.append(f'<li><a href="#{h["id"]}">{h["name"]}</a>' + (f"<ol>{sub}</ol>" if sub else "") + "</li>")
    return "<ol>" + "".join(items) + "</ol>"


CSS = """
:root{--ink:#18263a;--muted:#5a6b80;--line:#d7dfea;--paper:#ffffff;--wash:#f3f6fa;--accent:#1f5fae;
--code-bg:#f7f9fc;--res-bg:#f6f4fb;--res-line:#cfc4e8;--new:#11704a;--change:#9a5a06;--existing:#4f6077;
--anat:#6b3fa8;--note:#5a6b80;--comment:#6c7a8c;--head:#123f7a;--key:#36506f;--rel:#a3355a;
--report-bg:#fffdf8;--report-line:#e6dcc8;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--ink:#e3e9f1;--muted:#9aabbf;--line:#2c3a4d;
--paper:#141c27;--wash:#0e141c;--accent:#7fb0f0;--code-bg:#111924;--res-bg:#191726;--res-line:#463a68;--new:#5fd09a;
--change:#e6a94d;--existing:#9fb0c6;--anat:#c19bf2;--note:#9aabbf;--comment:#8492a5;--head:#9cc4f7;--key:#b6c7dc;
--rel:#f08aa9;--report-bg:#1b1a16;--report-line:#3d3727;color-scheme:dark}}
:root[data-theme="dark"]{--ink:#e3e9f1;--muted:#9aabbf;--line:#2c3a4d;--paper:#141c27;--wash:#0e141c;--accent:#7fb0f0;
--code-bg:#111924;--res-bg:#191726;--res-line:#463a68;--new:#5fd09a;--change:#e6a94d;--existing:#9fb0c6;--anat:#c19bf2;
--note:#9aabbf;--comment:#8492a5;--head:#9cc4f7;--key:#b6c7dc;--rel:#f08aa9;--report-bg:#1b1a16;--report-line:#3d3727;color-scheme:dark}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:16px}
body{margin:0;background:var(--wash);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent);text-underline-offset:3px}
.wrap{display:grid;grid-template-columns:270px minmax(0,1fr);gap:40px;max-width:1320px;margin:0 auto;padding:0 32px}
header.top{max-width:1320px;margin:0 auto;padding:44px 32px 8px}
.eyebrow{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
h1{font-size:clamp(28px,4vw,40px);line-height:1.15;margin:8px 0 12px;letter-spacing:-.01em}
.lede{font-size:18px;color:var(--muted);max-width:820px;margin:0 0 8px}
nav.toc{position:sticky;top:16px;align-self:start;max-height:calc(100vh - 32px);overflow:auto;padding:20px 0 40px;font-size:14px}
nav.toc .t{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:700;margin-bottom:8px}
nav.toc ol{list-style:none;margin:0;padding:0}
nav.toc ol ol{padding-left:14px;margin:4px 0 10px;border-left:1px solid var(--line)}
nav.toc li{margin:3px 0}
nav.toc a{color:var(--ink);text-decoration:none;display:block;padding:2px 6px;border-radius:4px}
nav.toc a:hover{background:var(--paper);color:var(--accent)}
nav.toc ol ol a{color:var(--muted)}
main{min-width:0;padding:8px 0 80px}
main>section,.card{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:28px 36px;margin:0 0 24px}
main>section>:first-child{margin-top:0}
h2{font-size:26px;line-height:1.25;margin:4px 0 14px;padding-bottom:10px;border-bottom:1px solid var(--line)}
h3{font-size:20px;margin:34px 0 10px}
p,li{max-width:860px}
ul,ol{padding-left:22px}
li{margin:6px 0}
strong{font-weight:650}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;color:var(--muted);margin:14px 0 0;padding:12px 14px;border:1px dashed var(--line);border-radius:8px}
.legend b{font-weight:600}
.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:baseline}
figure.code{margin:18px 0 22px;border:1px solid var(--line);border-radius:8px;background:var(--code-bg);overflow:hidden}
figure.code-result{background:var(--res-bg);border-color:var(--res-line)}
figure.code figcaption{font-size:11.5px;letter-spacing:.07em;text-transform:uppercase;font-weight:700;color:var(--muted);padding:7px 14px;border-bottom:1px solid var(--line)}
figure.code-result figcaption{border-color:var(--res-line);color:var(--anat)}
figure.code pre{margin:0;padding:12px 14px 14px;overflow-x:auto;font:13px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
figure.code pre:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
.c-head{color:var(--head);font-weight:700}.c-key{color:var(--key)}.c-comment{color:var(--comment);font-style:italic}
.c-rel{color:var(--rel);font-weight:600}
.m-new{color:var(--new)}.m-change{color:var(--change)}.m-existing{color:var(--existing)}.m-anat{color:var(--anat)}.m-note{color:var(--note)}
.report{background:var(--report-bg);border:1px solid var(--report-line);border-radius:6px;padding:26px 34px;margin:18px 0;font-family:Georgia,"Iowan Old Style","Times New Roman",serif;font-size:16.5px;line-height:1.6;box-shadow:0 1px 0 var(--report-line)}
.report hr{border:0;border-top:1px solid var(--report-line);margin:18px 0}.report>hr:first-child,.report>hr:last-child{display:none}.report>hr:first-child+p{margin-top:0}
.report p,.report li{max-width:none}
.report .report-head{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:13px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:var(--muted);margin:22px 0 4px}
.ref{border-bottom:1px dotted var(--muted)}
footer{color:var(--muted);font-size:13px;padding:0 0 40px}
.theme{position:fixed;right:16px;bottom:16px;border:1px solid var(--line);background:var(--paper);color:var(--ink);border-radius:20px;padding:6px 12px;font:13px system-ui,sans-serif;cursor:pointer}
details.mtoc{display:none}
@media (max-width:980px){
 .wrap{grid-template-columns:minmax(0,1fr);padding:0 16px;gap:0}
 header.top{padding:28px 16px 4px}
 nav.toc.side{display:none}
 details.mtoc{display:block;background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:10px 16px;margin:12px 0 16px}
 details.mtoc summary{font-weight:600;cursor:pointer}
 details.mtoc nav.toc{position:static;max-height:none;padding:8px 0 4px}
 main>section,.card{padding:20px 18px;border-radius:8px}
 .report{padding:18px 18px;font-size:15.5px}
 figure.code pre{font-size:11.5px}
}
@media print{
 body{background:#fff;color:#000;font-size:11pt}
 nav.toc,details.mtoc,.theme{display:none!important}
 .wrap{display:block;padding:0}
 main>section,.card{border:0;padding:0;margin:0 0 12pt}
 figure.code{break-inside:avoid-page}
 figure.code pre{white-space:pre-wrap;font-size:8.5pt;overflow:visible}
 h2,h3{break-after:avoid}
}
"""

JS = """
(function(){var b=document.querySelector('.theme'),r=document.documentElement;
function lab(){var d=r.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');b.textContent=d==='dark'?'Light':'Dark';}
try{var s=localStorage.getItem('theme');if(s)r.setAttribute('data-theme',s);}catch(e){}
lab();b.addEventListener('click',function(){var d=(r.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'))==='dark'?'light':'dark';
r.setAttribute('data-theme',d);try{localStorage.setItem('theme',d);}catch(e){}lab();});
document.querySelectorAll('details.mtoc a').forEach(function(a){a.addEventListener('click',function(){a.closest('details').open=false;});});})();
"""

LEGEND = """<div class="legend" aria-label="How to read the pseudo-code">
<span><b>Right-hand marks:</b></span>
<span><i class="sw" style="background:var(--new)"></i>new: a proposed new definition</span>
<span><i class="sw" style="background:var(--change)"></i>change: a proposed change to one of the reviewer's definitions</span>
<span><i class="sw" style="background:var(--existing)"></i>existing: in the reviewer's graph, or already ours, or in the anatomy data</span>
<span><i class="sw" style="background:var(--anat)"></i>provisional anatomy: made for this example, for the anatomy track</span>
<span><i class="sw" style="background:var(--res-line)"></i>shaded blocks: the result graph, for orientation only</span>
</div>"""

# For a page published to readers outside the project (--outside): no decision numbers, no right-hand marks.
OUTSIDE_LEGEND = """<div class="legend" aria-label="How to read the pseudo-code">
<span><i class="sw" style="background:var(--res-line)"></i>shaded blocks: the Patient Context, how the report uses the definitions, for orientation only</span>
</div>"""


def build(src, dst, outside=False):
    meta, body = split_frontmatter(open(src, encoding="utf-8").read())
    body = re.sub(r"^# .*\n", "", body, count=1, flags=re.M)
    text, blocks = preprocess(body)
    md = markdown.Markdown(extensions=["toc", "md_in_html", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-3"}})
    out = md.convert(text)
    for n, b in enumerate(blocks):
        out = out.replace(f"<!--BLOCK{n}-->", b)
    out = unlink(out)
    # Wrap each h2 and what follows it in a section card; the opening matter is its own card.
    parts = re.split(r"(?=<h2 )", out)
    intro, secs = parts[0], parts[1:]
    intro = intro.replace("</p>", "</p>", 1)
    cards = [f'<section class="intro">{intro}{OUTSIDE_LEGEND if outside else LEGEND}</section>'] + [f"<section>{s}</section>" for s in secs]
    toc = toc_html([{"children": getattr(md, "toc_tokens")}])
    title = meta.get("title", "Document")
    desc = meta.get("description", "")
    date = str(meta.get("generated", {}).get("at", datetime.date.today()))
    if outside:
        eyebrow = f"Worked example · provisional definitions · synthesized clinical data · {date}"
        lede = html.escape(desc)
        footer = "Every clinical detail is synthesized for this example. Every definition is provisional."
    else:
        eyebrow = f"Next-generation CDE schema · worked example · draft of {date}"
        lede = ("Initial imaging staging of a part-solid lung mass under AJCC 9th edition: the report, the definition-graph nodes "
                "and edges it needs, and the change notes. Numbers such as S93 are rows of the project's decision record, where "
                "the owner's words are quoted.")
        footer = f"Generated from the bundle document {html.escape(os.path.basename(src))} on {date}. Every clinical detail is illustrative."
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(desc)}">
<meta name="dcterms.modified" content="{date}">
<title>{html.escape(title.replace("The ", "", 1))}</title>
<style>{CSS}</style>
</head>
<body>
<header class="top">
<div class="eyebrow">{eyebrow}</div>
<h1>{html.escape(title)}</h1>
<p class="lede">{lede}</p>
</header>
<div class="wrap">
<nav class="toc side" aria-label="Contents"><div class="t">Contents</div>{toc}</nav>
<main>
<details class="mtoc"><summary>Contents</summary><nav class="toc" aria-label="Contents">{toc}</nav></details>
{"".join(cards)}
<footer>{footer}</footer>
</main>
</div>
<button class="theme" type="button" aria-label="Toggle dark mode">Dark</button>
<script>{JS}</script>
</body>
</html>
"""
    open(dst, "w", encoding="utf-8").write(page)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--outside", action="store_true", help="for readers outside the project: no decision numbers or right-hand marks legend")
    a = ap.parse_args()
    build(os.path.join(BASE, a.src), os.path.join(BASE, a.dst), a.outside)
