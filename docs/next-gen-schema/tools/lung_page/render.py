"""Draw one report section with the repository's renderer, plus the preview-only adjustments below.

Usage: python3 render.py <side graph dir> <section.report.jsonl> --width 1900   (run from tools/; see build.sh)
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import foundation, render_report
side = Path(sys.argv[1])
render_report.load = lambda: foundation.load(additions=side)
# Where the renderer's anatomy finds no walk, the RadLex 4.4 walk the merged build extracted is used, each step
# marked as from RadLex 4.4; a step RadLex 4.4 lacks is drawn as a pending request to RadLex (preview only).
sys.path.insert(0, str(HERE))
from radlex44 import RadLex44
R44 = RadLex44()
WORDS = {"is_a": "is a", "part_of": "part of", "contained_in": "contained in"}
# Steps RadLex 4.4 lacks, requested of RadLex: subcarinal under mediastinal lymph node; the aorta under artery.
PENDING = {"RID1482": "RID28891", "RID480": "RID478"}
_orig = render_report.ancestry_path
def known_path(graph, rid, target):
    found = _orig(graph, rid, target)
    if found is not None:
        return found
    walk = R44.walk(rid, target)
    return None if walk is None else [{"from": a, "to": b, "relation": WORDS[rel] + " (RadLex 4.4)"} for a, rel, b in walk]
def ancestry_path(graph, rid, target):
    found = known_path(graph, rid, target)
    if found is not None:
        return found
    for child, parent in PENDING.items():
        below, above = known_path(graph, rid, child), known_path(graph, parent, target)
        if below is not None and above is not None:
            return below + [{"from": child, "to": parent, "relation": "is a (pending RadLex request)"}] + above
    return None
render_report.ancestry_path = ancestry_path
# S132 (provisional): general descriptors are allowed on any class without an edge from it. Validation only,
# so the figure draws no guide from every class to them (preview only).
GENERAL = {"DE-000001", "DE-000015", "DE-000020", "DE-905002"}
GENERAL_MS = {"MS-900001", "MS-900002", "MS-900003"}  # the size families
_effective, _validate = render_report.effective, render_report.validate
def effective_with_general(graph, ident):
    definition = _effective(graph, ident)
    have = {edge["to"] for edge in definition["elements"]}
    extra = [{"from": ident, "to": de, "edge": "HAS_DATA_ELEMENT", "props": {}} for de in sorted(GENERAL - have)]
    have_ms = {edge["to"] for edge in definition["measurements"]}
    extra_ms = [{"from": ident, "to": ms, "edge": "HAS_MEASUREMENT", "props": {}} for ms in sorted(GENERAL_MS - have_ms)]
    return {**definition, "elements": definition["elements"] + extra, "measurements": definition["measurements"] + extra_ms}
def validate(*args):
    render_report.effective = effective_with_general
    try:
        return _validate(*args)
    finally:
        render_report.effective = _effective
render_report.validate = validate
# A partial view of one section (examples/lung-staging/views/*.json) names its section's report file, which the
# build writes outside examples/, so the view's report is taken as given (preview only).
def read_figure(path):
    import json
    view = json.loads(path.read_text(encoding="utf-8"))
    return view, Path(view["report"])
render_report.read_figure = read_figure
sys.argv = ["render_report.py"] + sys.argv[2:]
render_report.main()
