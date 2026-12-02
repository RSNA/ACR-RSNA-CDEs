#!/usr/bin/env -S uv run
# /// script
# dependencies = ["networkx>=3.4,<4"]
# ///
"""Validate and draw one report with Patient Context above Foundation Context.

The JSON Lines input has one ``{"report": id, "text": text}`` line, an optional
``{"context": [class ids]}`` line, and observation and relation lines. An
observation has ``observation``, ``subject`` (a class, or a structure observed
for itself, S106), ``location``, ``values`` keyed by
DataElement id, ``measurements`` keyed by Measurement id with number and unit,
``quote``, and half-open ``span``. A flatly stated observation carries no
certainty; an optional ``certainty`` object flags each qualified part, keyed by
DataElement or Measurement id or ``location``, as ``near-certain`` or
``possible`` (S136). A component may omit its location and inherit the whole
observation's location. A relation has ``relation`` (an uppercase name),
``from``, ``to``, and optional ``quote``. A connection (S131) has ``connection``
(its id), ``kind`` (contacts, invades, compresses, or exerts mass effect on),
``from`` (an observation), ``to`` (an anatomic location or an observation),
``presence`` (present or absent), an optional ``certainty`` flag, ``quote``, and
``span``. An observation stated in another section of the report, which a line
of this section points at, gives ``stated_in`` (that section's name) in place of
``span``. A stage (S86, S97) is an ``assessment`` line: ``scheme`` (an
AssessmentScheme), ``of`` (the observation assessed), ``values`` keyed by the
scheme's DataElements, ``rests_on`` keyed the same way and listing the
observations each value rests on (or, for a value that comes from other values of
the same stage, such as the stage group from T, N, and M, those elements), ``quote``,
and ``span``. Where RadLex lacks
the structure, ``location`` is the nearest class it has and ``stand_in_for``
names the structure meant, pending a request to RadLex; a denial at a stand-in
covers only observations standing in for the same structure.
Report relations do not point at foundation edges. A ``*.figure.json`` view
names a report and the observation ids to draw; the whole report is validated
before the view selects its observations.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import deque
from pathlib import Path

from anatomy_overlay import NATIVE_KIDNEY_POLE_PARTS
from foundation import effective, in_, load, measurement_family, out, values
from render_cards import ACCENT, FONT, MONO, KIND, tw, txt, wrap as card_wrap

W, MARGIN = 1100, 32
# The standard layout is 1100 wide, as the committed figures are drawn. A wider layout (--width) puts more cards in
# each row, so a long report section is not drawn several thousand pixels tall. In both, the pointer from each
# Observation to its definition is drawn in the Observation's own color.
STANDARD = {"wrap": 98, "obs_columns": 3, "class_columns": 7, "anatomy_wrap": 645, "below_at": 660,
            "detail_x": [674], "detail_below_x": [32, 674], "pointer": (.5, 1.6), "structure_pointer": (.6, 1.6)}
LAYOUT = dict(STANDARD)


def _layout(width):
    if width is None or width == 1100:
        return 1100, dict(STANDARD)
    half = width // 2
    return width, {"wrap": 98 + int((width - 1100) / 9.76), "obs_columns": max(3, int((width - 64 + 30) / 362)), "grid": True,
                   "class_columns": 7 + int((width - 1100) / 149), "anatomy_wrap": half - 40, "below_at": half - 20,
                   "detail_x": list(range(half + 14, width - 32 - 394 + 1, 410)) or [width - 426],
                   "detail_below_x": list(range(32, width - 32 - 394 + 1, 410)),
                   "pointer": (.5, 1.6), "structure_pointer": (.6, 1.6)}
INK, MUTED, RULE = "#17233b", "#65758e", "#d6dfeb"
PALETTE = ("#2563eb", "#0891b2", "#d97706", "#7c3aed", "#dc2626",
           "#0f766e", "#a21caf", "#4f46e5", "#b45309", "#be123c", "#4d7c0f")
REL_COLOR = {"SUPPORTS": "#7c3aed", "ASSOCIATED_WITH": "#dc2626",
             "HAS_COMPONENT": "#0f766e", "COMPONENT_OF": "#0f766e",
             "EXCEPT": "#b45309"}
FLAGS = ("near-certain", "possible")
FLAG_COLOR = "#c2410c"
CONNECTION_KINDS = ("contacts", "invades", "compresses", "exerts mass effect on")
CONNECTION_COLOR = "#334155"
FAMILY_EDGES = {"SUBTYPE_OF", "HAS_COMPONENT", "COMPONENT_OF", "MAY_MANIFEST_AS",
                "MAY_CAUSE", "OCCURS_WITH", "MAY_PROGRESS_TO", "ASSESSED_BY"}


class ReportError(ValueError):
    pass


def line(x1, y1, x2, y2, color=RULE, width=1, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{width}"{extra}/>' )


def rounded(x, y, w, h, stroke=RULE, fill="#fff", radius=8, width=1):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def read_report(path: Path):
    rows = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ReportError(f"line {number}: invalid JSON: {exc}") from exc
        kinds = [key for key in ("report", "context", "observation", "relation", "connection", "assessment") if key in row]
        if len(kinds) != 1:
            raise ReportError(f"line {number}: expected one line kind")
        row["_line"] = number
        rows.append(row)
    reports = [row for row in rows if "report" in row]
    if len(reports) != 1:
        raise ReportError(f"expected exactly one report line, found {len(reports)}")
    return (reports[0], [row for row in rows if "context" in row], [row for row in rows if "observation" in row],
            [row for row in rows if "relation" in row], [row for row in rows if "connection" in row],
            [row for row in rows if "assessment" in row])


def read_figure(path: Path):
    try:
        view = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ReportError(f"invalid figure JSON: {exc}") from exc
    ids = view.get("observations") if isinstance(view, dict) else None
    report = view.get("report") if isinstance(view, dict) else None
    if (not isinstance(view, dict) or view.get("kind") != "figure" or not isinstance(view.get("title"), str)
            or not view["title"].strip() or not isinstance(report, str)
            or not isinstance(ids, list) or not ids or any(not isinstance(ident, str) for ident in ids)
            or len(ids) != len(set(ids))):
        raise ReportError("figure needs kind, title, report, and unique observation ids")
    root = Path(__file__).resolve().parents[1]
    report_path = (root / report).resolve()
    if not report_path.is_relative_to(root / "examples") or not report_path.name.endswith(".report.jsonl"):
        raise ReportError("figure report must name an examples/*.report.jsonl file")
    return view, report_path


def node(graph, ident):
    return graph.nodes[ident] if ident in graph and not graph.nodes[ident].get("_placeholder") else None


def anatomy_name(graph, rid):
    authored = node(graph, rid)
    if authored:
        return authored["name"]
    return graph.graph["anatomy"].name(rid)


def ancestry_path(graph, rid, target):
    """Shortest overlay path from an observed location to a scope target."""
    if rid == target:
        return []
    steps = graph.graph["anatomy"].ancestors(rid)
    by_source = {}
    for step in steps:
        by_source.setdefault(step["from"], []).append(step)
    queue = deque([(rid, [])])
    seen = {rid}
    while queue:
        current, path = queue.popleft()
        for step in by_source.get(current, []):
            if step["to"] == target:
                return path + [step]
            if step["to"] not in seen:
                seen.add(step["to"])
                queue.append((step["to"], path + [step]))
    return None


def refinement_match(graph, definition, rid):
    for binding in definition["refinement_rules"]:
        rule = binding["to"]
        for target in out(graph, rule, "TARGET_TAXONOMY_ROOT"):
            root = target["to"]
            if rid == root and target.get("props", {}).get("include_root"):
                return rule, root
            if target.get("props", {}).get("include_descendants") and ancestry_path(graph, rid, root) is not None:
                return rule, root
    return None


def is_subtype(graph, child, parent):
    if child == parent:
        return True
    seen, queue = {child}, deque([child])
    while queue:
        for edge in out(graph, queue.popleft(), "SUBTYPE_OF"):
            if edge["to"] == parent:
                return True
            if edge["to"] not in seen:
                seen.add(edge["to"])
                queue.append(edge["to"])
    return False


def location_at_or_below(graph, location, ancestor):
    return (isinstance(location, str) and isinstance(ancestor, str)
            and ancestry_path(graph, location, ancestor) is not None)


def coarser_scope_target(graph, location, target):
    """Allow a sided organ when only its unsided internal structure has an id."""
    candidates = [location]
    candidates.extend(step["to"] for step in graph.graph["anatomy"].ancestors(location)
                      if step["from"] == location and step["relation"] == "unsided")
    return any(ancestry_path(graph, target, candidate) is not None for candidate in candidates)


def presence(graph, obs):
    stated = obs["values"].get("DE-000001")
    return next((value.get("value") for value in values(graph, "DE-000001")
                 if stated in (value["id"], value.get("value"))), stated)


def _check_span(row, text, what="quote"):
    span, quote = row.get("span"), row.get("quote")
    if not isinstance(span, list) or len(span) != 2 or any(type(x) is not int for x in span) or not (0 <= span[0] <= span[1] <= len(text)) or text[span[0]:span[1]] != quote:
        raise ReportError(f"line {row['_line']}: {what} does not equal text at span")


def is_location(graph, rid):
    return isinstance(rid, str) and bool((node(graph, rid) and node(graph, rid)["node"] == "AnatomicLocation") or graph.graph["anatomy"].contains(rid))


def _validate_structure(obs, graph, text):
    """A structure observed for itself (S106): its location is the structure; an element must be scoped to it or above it."""
    number, rid = obs["_line"], obs["subject"]
    obs["_structure"] = True
    obs.setdefault("location", rid)
    if obs["location"] != rid:
        raise ReportError(f"line {number}: an observation of a structure is located at the structure")
    obs["values"], obs["measurements"] = obs.get("values", {}), obs.get("measurements", {})
    for de, stated in obs["values"].items():
        if not node(graph, de) or node(graph, de)["node"] != "DataElement":
            raise ReportError(f"line {number}: unknown DataElement {de}")
        scopes = [edge["to"] for edge in out(graph, de, "SCOPED_TO")]
        if de != "DE-000001" and not any(location_at_or_below(graph, rid, scope) for scope in scopes):
            raise ReportError(f"line {number}: {de} is not scoped to {rid} or a structure containing it")
        if not any(stated in (value["id"], value.get("value")) for value in values(graph, de)):
            raise ReportError(f"line {number}: {stated!r} is not a value of {de}")
    for ms, measurement in obs["measurements"].items():
        if not node(graph, ms) or node(graph, ms)["node"] != "Measurement":
            raise ReportError(f"line {number}: unknown Measurement {ms}")
        if measurement.get("unit") not in node(graph, ms).get("permitted_units", []):
            raise ReportError(f"line {number}: unit {measurement.get('unit')} is not permitted for {ms}")
    obs["_scope"] = {"via": "structure"}
    if "stated_in" not in obs:
        _check_span(obs, text)
    flags = obs.setdefault("certainty", {})
    for part, flag in flags.items():
        if (part != "location" and part not in obs["values"] and part not in obs["measurements"]) or flag not in FLAGS:
            raise ReportError(f"line {number}: certainty must flag a stated part as near-certain or possible")


def scheme_elements(graph, scheme):
    return [edge["to"] for edge in out(graph, scheme, "HAS_DATA_ELEMENT")]


def validate(report, contexts, observations, relations, graph, connections=(), assessments=()):
    text = report.get("text")
    if not isinstance(text, str) or not report.get("report"):
        raise ReportError(f"line {report['_line']}: report needs an id and text")
    context_ids = []
    for row in contexts:
        if not isinstance(row["context"], list):
            raise ReportError(f"line {row['_line']}: context must be a list")
        for ident in row["context"]:
            if not node(graph, ident) or node(graph, ident)["node"] not in {"FindingClass", "Diagnosis", "Grouping"}:
                raise ReportError(f"line {row['_line']}: context {ident} is not a class")
            context_ids.append(ident)
    by_obs = {}
    for obs in observations:
        ident = obs.get("observation")
        if not isinstance(ident, str) or ident in by_obs:
            raise ReportError(f"line {obs['_line']}: missing or duplicate observation id {ident}")
        by_obs[ident] = obs
    for rel in relations:
        label = rel.get("relation")
        if not isinstance(label, str) or not re.fullmatch(r"[A-Z][A-Z0-9_]*", label):
            raise ReportError(f"line {rel['_line']}: relation needs an uppercase name")
        if rel.get("from") not in by_obs or rel.get("to") not in by_obs:
            raise ReportError(f"line {rel['_line']}: relation endpoints must be observation ids")
    findings = []
    for obs in observations:
        number, subject_id = obs["_line"], obs.get("subject")
        subject = node(graph, subject_id)
        if (not subject or subject["node"] not in {"FindingClass", "Diagnosis", "Grouping"}) and is_location(graph, subject_id):
            _validate_structure(obs, graph, text)
            findings.append(f"line {number}: {obs['observation']} is about the structure {subject_id}")
            continue
        if not subject or subject["node"] not in {"FindingClass", "Diagnosis", "Grouping"}:
            raise ReportError(f"line {number}: subject {subject_id} is not a class or an anatomic location")
        definition = effective(graph, subject_id)
        components = definition["component_of"]
        parents = [by_obs[rel["from"]] for rel in relations if rel["to"] == obs["observation"] and rel["relation"] in {"HAS_COMPONENT", "COMPONENT_OF"}]
        if components and not (obs.get("stated_in") and not parents and obs.get("location")):  # its whole may be in its own section
            valid_parents = [parent for parent in parents if any(is_subtype(graph, parent.get("subject"), edge["to"]) for edge in components)]
            if not valid_parents:
                raise ReportError(f"line {number}: component needs a relation from its whole")
            if not obs.get("location"):
                obs["location"] = valid_parents[0].get("location")
            elif obs["location"] != valid_parents[0].get("location"):
                raise ReportError(f"line {number}: component location differs from its whole")
            obs["_whole"] = valid_parents[0]["observation"]
        rid = obs.get("location")
        if not isinstance(rid, str) or not (node(graph, rid) and node(graph, rid)["node"] == "AnatomicLocation") and not graph.graph["anatomy"].contains(str(rid)):
            raise ReportError(f"line {number}: unknown anatomic location {rid}")
        bindings = {edge["to"]: edge for edge in definition["elements"]}
        if not isinstance(obs.get("values", {}), dict):
            raise ReportError(f"line {number}: values must be an object")
        obs["values"] = obs.get("values", {})
        for de, stated in obs["values"].items():
            if de not in bindings:
                raise ReportError(f"line {number}: element {de} is not in the effective definition of {subject_id}")
            allowed = values(graph, de)
            if allowed:
                matches = [value for value in allowed if stated in (value["id"], value.get("value"))]
                if not matches:
                    raise ReportError(f"line {number}: {stated!r} is not a value of {de}")
                fixed = bindings[de].get("fixed_value")
                if fixed and matches[0]["id"] != fixed:
                    raise ReportError(f"line {number}: {de} is fixed to {fixed} by {subject_id}")
        bound_ms = {edge["to"] for edge in definition["measurements"]}
        if not isinstance(obs.get("measurements", {}), dict):
            raise ReportError(f"line {number}: measurements must be an object")
        obs["measurements"] = obs.get("measurements", {})
        for ms, measurement in obs["measurements"].items():
            if not node(graph, ms) or node(graph, ms)["node"] != "Measurement":
                raise ReportError(f"line {number}: unknown Measurement {ms}")
            if ms not in bound_ms and not any(measurement_family(graph, bound)["top"]["id"] == ms for bound in bound_ms):
                raise ReportError(f"line {number}: Measurement {ms} is not bound to {subject_id}")
            if not isinstance(measurement, dict) or not isinstance(measurement.get("value"), (int, float)) or isinstance(measurement.get("value"), bool):
                raise ReportError(f"line {number}: {ms} needs a numeric value")
            if measurement.get("unit") not in node(graph, ms).get("permitted_units", []):
                raise ReportError(f"line {number}: unit {measurement.get('unit')} is not permitted for {ms}")
        direct_scope = [edge for edge in definition["scope"] if edge.get("inherited_from") is None]
        scope_edges = direct_scope or definition["scope"]
        scope_paths = [(edge["to"], ancestry_path(graph, rid, edge["to"])) for edge in scope_edges]
        matched = [(target, path) for target, path in scope_paths if path is not None]
        coarser = next((target for target, _ in scope_paths if coarser_scope_target(graph, rid, target)), None) if not matched else None
        refinement = refinement_match(graph, definition, rid) if not matched and not coarser else None
        if scope_edges and not matched and not coarser and not refinement:
            raise ReportError(f"line {number}: {rid} does not satisfy the effective scope of {subject_id}")
        obs["_scope"] = ({"via": "overlay", "target": matched[0][0], "path": matched[0][1]} if matched
                         else {"via": "location coarser than scope", "target": coarser} if coarser
                         else {"via": "refinement", "rule": refinement[0], "target": refinement[1]} if refinement
                         else {"via": "component" if components else "none"})
        if "stated_in" in obs:
            if not isinstance(obs["stated_in"], str) or not isinstance(obs.get("quote"), str) or "span" in obs:
                raise ReportError(f"line {number}: an observation stated in another section names it and has a quote but no span")
        else:
            _check_span(obs, text)
        if "confidence" in obs:
            raise ReportError(f"line {number}: confidence is replaced by near-certain and possible flags in certainty (S136)")
        flags = obs.setdefault("certainty", {})
        if not isinstance(flags, dict):
            raise ReportError(f"line {number}: certainty must be an object")
        for part, flag in flags.items():
            if part != "location" and part not in obs["values"] and part not in obs["measurements"]:
                raise ReportError(f"line {number}: certainty names {part}, which the observation does not state")
            if flag not in FLAGS:
                raise ReportError(f"line {number}: certainty {flag!r} is not near-certain or possible")
        findings.append(f"line {number}: {obs['observation']} scope via {obs['_scope']['via']}")
    for rel in relations:
        if rel["relation"] != "EXCEPT":
            continue
        source, target = by_obs[rel["from"]], by_obs[rel["to"]]
        if presence(graph, source) != "absent":
            raise ReportError(f"line {rel['_line']}: EXCEPT needs an absent observation as its source")
        if not location_at_or_below(graph, target["location"], source["location"]):
            raise ReportError(f"line {rel['_line']}: EXCEPT target must be at or below the location of the absent observation")
    seen = set(by_obs)
    for row in connections:
        number = row["_line"]
        if not isinstance(row["connection"], str) or row["connection"] in seen:
            raise ReportError(f"line {number}: missing or duplicate connection id {row['connection']}")
        seen.add(row["connection"])
        if row.get("kind") not in CONNECTION_KINDS:
            raise ReportError(f"line {number}: connection kind must be one of {', '.join(CONNECTION_KINDS)}")
        if row.get("from") not in by_obs:
            raise ReportError(f"line {number}: a connection runs from an observation")
        if row.get("to") not in by_obs and not is_location(graph, row.get("to")):
            raise ReportError(f"line {number}: a connection runs to an anatomic location or an observation")
        if row.get("presence") not in ("present", "absent"):
            raise ReportError(f"line {number}: connection presence must be present or absent")
        if row.get("certainty") not in (None, *FLAGS):
            raise ReportError(f"line {number}: certainty {row.get('certainty')!r} is not near-certain or possible")
        _check_span(row, text)
    for row in assessments:
        number, scheme = row["_line"], row.get("scheme")
        if not isinstance(row["assessment"], str) or row["assessment"] in seen:
            raise ReportError(f"line {number}: missing or duplicate assessment id {row['assessment']}")
        seen.add(row["assessment"])
        if not node(graph, scheme) or node(graph, scheme)["node"] != "AssessmentScheme":
            raise ReportError(f"line {number}: scheme {scheme} is not an AssessmentScheme")
        assessed = by_obs.get(row.get("of"))
        if not assessed or scheme not in {edge["to"] for edge in effective(graph, assessed["subject"])["assessment_schemes"]}:
            raise ReportError(f"line {number}: the assessed observation's class is not assessed by {scheme}")
        elements = scheme_elements(graph, scheme)
        if not isinstance(row.get("values"), dict) or not row["values"]:
            raise ReportError(f"line {number}: an assessment needs values")
        for de, stated in row["values"].items():
            if de not in elements:
                raise ReportError(f"line {number}: {de} is not an element of {scheme}")
            if not any(stated in (value["id"], value.get("value")) for value in values(graph, de)):
                raise ReportError(f"line {number}: {stated!r} is not a value of {de}")
        for de, grounds in row.get("rests_on", {}).items():
            if de not in row["values"] or any(ground not in by_obs and (ground not in row["values"] or ground == de) for ground in grounds):
                raise ReportError(f"line {number}: rests_on needs a stated element and observation ids or other elements of the stage")
        _check_span(row, text)
    exceptions = {(rel["from"], rel["to"]) for rel in relations if rel["relation"] == "EXCEPT"}
    for denial in observations:
        if presence(graph, denial) != "absent":
            continue
        for other in observations:
            if other is denial or presence(graph, other) != "present":
                continue
            if denial.get("stand_in_for") and denial.get("stand_in_for") != other.get("stand_in_for"):
                continue  # the denial's real location is not in the graph yet
            if (is_subtype(graph, other["subject"], denial["subject"])
                    and location_at_or_below(graph, other["location"], denial["location"])
                    and (denial["observation"], other["observation"]) not in exceptions):
                raise ReportError(f"line {other['_line']}: positive {other['observation']} needs EXCEPT from absent {denial['observation']}")
    return context_ids, findings


def wrap(text, width=38):
    words, lines, current = str(text).split(), [], ""
    for word in words:
        if current and len(current) + len(word) + 1 > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    if current:
        lines.append(current)
    return lines or [""]


def _report_lines(content, max_chars):
    lines, start = [], 0
    while start < len(content):
        limit = min(len(content), start + max_chars)
        end = limit if limit == len(content) else content.rfind(" ", start, limit + 1)
        if end <= start:
            end = limit
        lines.append((start, end, content[start:end]))
        start = end + (end < len(content) and content[end] == " ")
    return lines


def _poly(points, color, opacity=.25, width=1.2, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" '
            f'fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}"{extra}/>')


def _rows(items, top, columns, gap=14, row_gap=95, grid=False):
    """Cards in rows, each row centered; on a grid, every row starts at the first column, so the gaps
    between the columns run clear from top to bottom."""
    rows = [items[i:i + columns] for i in range(0, len(items), columns)]
    y = top
    for row_number, row in enumerate(rows):
        width = sum(item["w"] for item in row) + gap * (len(row) - 1)
        if grid:
            width = sum(item["w"] for item in rows[0]) + gap * (len(rows[0]) - 1)
        x = (W - width) / 2
        for column, item in enumerate(row):
            item.update(x=x, y=y, row=row_number, col=column)
            x += item["w"] + gap
        y += max(item["h"] for item in row) + row_gap
    return rows, y - row_gap if rows else top


def _shown_value(graph, element, stated):
    return next((str(value.get("value", value["name"])) for value in values(graph, element)
                 if stated in (value["id"], value.get("value"))), str(stated))


def by_obs_id(observations, ident):
    return next((obs for obs in observations if obs["observation"] == ident), {})


def _route(source, target, rows, lane, color, label, marker, meta="", dashed=False):
    """An arc between cards that are not in the same or the next row: down the row gap, along a side margin, and in."""
    bottom = lambda row: max(box["y"] + box["h"] for box in rows[row])
    top = lambda row: min(box["y"] for box in rows[row])
    x1, y1 = source["x"] + source["w"] / 2 - 30 + (lane % 4) * 20, source["y"] + source["h"]
    x2 = target["x"] + target["w"] / 2 - 30 + (lane % 4) * 20
    side = 6 + 3.5 * lane if (x1 + x2) / 2 < W / 2 else W - 6 - 3.5 * lane
    if "channels" in LAYOUT:
        side = _channel(source, target) + ((lane % 5) - 2) * 4
    out_y = bottom(source["row"]) + 14 + 5 * (lane % 6)
    if target["row"] > source["row"]:
        in_y, y2 = top(target["row"]) - 14 - 5 * (lane % 6), target["y"]
    else:
        in_y, y2 = bottom(target["row"]) + 14 + 5 * (lane % 6), target["y"] + target["h"]
    points = [(x1, y1), (x1, out_y), (side, out_y), (side, in_y), (x2, in_y), (x2, y2)]
    dash = ' stroke-dasharray="5 3"' if dashed else ""
    text = label + (f" · {meta}" if meta else "")
    label_w = tw(text, 14, True) + 12
    lx = min(max(x2, MARGIN + label_w / 2), W - MARGIN - label_w / 2)
    return (f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3" fill="{color}"/>'
            f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="url(#{marker})"/>'
            f'<rect x="{lx - label_w / 2:.1f}" y="{in_y - 17:.1f}" width="{label_w:.1f}" height="16" rx="3" fill="#fff" opacity=".9"/>'
            + txt(lx, in_y - 4, text, 13, color, anchor="middle", weight="700"))


def _channel(source, target):
    """The clear gap between two columns of cards beside the source, on the side toward the target."""
    channels = LAYOUT["channels"]
    column = source["col"]
    toward_right = target["col"] > column or (target["col"] == column and column + 1 < len(channels) - 1)
    return channels[column + 1] if toward_right else channels[column]


def _near(source, target):
    """Cards in the same row or in neighboring rows take the curved arc; others are routed."""
    if not getattr(_near, "routing", False):
        return True
    side_by_side = source["row"] == target["row"] and abs(source["x"] - target["x"]) < 400
    straight_down = abs(source["row"] - target["row"]) == 1 and abs(source["x"] - target["x"]) < 50
    return side_by_side or straight_down


def _value_text(graph, element):
    """The values of an element; a value with subtypes lists them after it (N2 (N2a, N2b))."""
    listed = values(graph, element)
    ids = {value["id"] for value in listed}
    parent = {value["id"]: edge["to"] for value in listed for edge in out(graph, value["id"], "SUBTYPE_OF") if edge["to"] in ids}
    def shown(value):
        name = str(value.get("value", value["name"]))
        kids = [child for child in listed if parent.get(child["id"]) == value["id"]]
        return name + (f' ({", ".join(shown(child) for child in kids)})' if kids else "")
    return " · ".join(shown(value) for value in listed if value["id"] not in parent)


def _compact_values(graph, obs):
    """An Observation's values on one line: presence: absent · severity: moderate · long-axis diameter: 3.4 cm."""
    parts = [f'{node(graph, de)["name"]}: {_shown_value(graph, de, stated)}' for de, stated in obs["values"].items()]
    parts += [f'{node(graph, ms)["name"]}: {stated["value"]} {stated["unit"]}' for ms, stated in obs["measurements"].items()]
    flags = obs.get("certainty", {})
    flagged = [flag for key, flag in flags.items() if key != "location"]
    return " · ".join(parts) + (f' ({", ".join(dict.fromkeys(flagged))})' if flagged else "")


def _reference_box(obs, graph, color):
    """An Observation stated in another section, which this one points at: a short card linking to that section."""
    subject = node(graph, obs["subject"]) or {"name": anatomy_name(graph, obs["subject"])}
    title = card_wrap(subject["name"], 16, 308, None, True)
    location = card_wrap(f'⌂ {anatomy_name(graph, obs["location"])}', 14, 308, None, True)
    summary = card_wrap(_compact_values(graph, obs), 14, 308)
    height = 35 + 26 + len(title) * 20 + len(location) * 17 + len(summary) * 17 + 30
    return {"id": obs["observation"], "obs": obs, "color": color, "w": 332, "h": height, "reference": True,
            "title": title, "location": location, "summary": summary}


def _draw_reference(box, graph):
    obs, x, y, w, h, color = (box[key] for key in ("obs", "x", "y", "w", "h", "color"))
    subject = node(graph, obs["subject"]) or {"name": anatomy_name(graph, obs["subject"]), "node": "AnatomicLocation"}
    accent = ACCENT[subject["node"]][1]
    result = [f'<g id="{html.escape(obs["observation"])}">',
              f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="9" fill="#fff" stroke="{color}" stroke-width="1.5" stroke-dasharray="6 4"/>',
              f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="35" rx="9" fill="{color}" opacity=".06"/>',
              txt(x + 12, y + 23, obs["observation"], 14, color, weight="700", mono=True),
              txt(x + w - 12, y + 23, KIND.get(subject["node"], subject["node"]).upper(), 14, MUTED, anchor="end")]
    yy = y + 58
    for line_value in box["title"]:
        result.append(txt(x + 12, yy, line_value, 16, accent, weight="700")); yy += 20
    for line_value in box["location"]:
        result.append(txt(x + 12, yy, line_value, 14, ACCENT["AnatomicLocation"][1], weight="600")); yy += 17
    for line_value in box["summary"]:
        result.append(txt(x + 12, yy, line_value, 14, ACCENT["DataElement"][1])); yy += 17
    section = obs["stated_in"]
    result.append(f'<a href="#{html.escape(section.replace(" ", "%20"))}">'
                  + txt(x + 12, yy + 8, f'see {section} →', 14, color, weight="700").replace("<text ", '<text text-decoration="underline" ', 1)
                  + '</a>')
    result.append("</g>")
    return "".join(result)


def _observation_box(obs, graph, color):
    if obs.get("stated_in"):
        return _reference_box(obs, graph, color)
    subject = node(graph, obs["subject"]) or {"name": anatomy_name(graph, obs["subject"]), "node": "AnatomicLocation"}
    title = card_wrap(subject["name"], 18, 308, None, True)
    quote = card_wrap(f'“{obs["quote"]}”', 14, 308)
    location = card_wrap(f'⌂ {anatomy_name(graph, obs["location"])}', 14, 308, None, True)
    stand_in = card_wrap(f'stand-in for {obs["stand_in_for"]}, pending RadLex', 14, 308) if obs.get("stand_in_for") else []
    rows = len(obs["values"]) * 41 + sum(31 + 17 * len(card_wrap(node(graph, measurement)["name"], 14, 245, None, True))
                                             for measurement in obs["measurements"])
    height = 35 + 9 + len(title) * 21 + 17 + 8 + len(location) * 17 + 17 + 10 + rows + 8 + len(quote) * 18 + 13 + (18 if obs.get("stated_in") else 0) + 17 * len(stand_in)
    return {"id": obs["observation"], "obs": obs, "color": color, "w": 332, "h": height,
            "title": title, "quote": quote, "location": location, "stand_in": stand_in}


def _flag(x, y, flag):
    """A near-certain or possible flag, right-aligned at x on the baseline y."""
    width = tw(flag, 14, True) + 12
    return (f'<rect x="{x - width:.1f}" y="{y - 13:.1f}" width="{width:.1f}" height="17" rx="8" fill="#fff" stroke="{FLAG_COLOR}"/>'
            + txt(x - width / 2, y, flag, 14, FLAG_COLOR, anchor="middle", weight="700"))


def _draw_observation(box, graph):
    if box.get("reference"):
        return _draw_reference(box, graph)
    obs, x, y, w, h, color = (box[key] for key in ("obs", "x", "y", "w", "h", "color"))
    subject = node(graph, obs["subject"]) or {"name": anatomy_name(graph, obs["subject"]), "node": "AnatomicLocation"}
    accent = ACCENT[subject["node"]][1]
    result = [f'<g id="{html.escape(obs["observation"])}">', rounded(x, y, w, h, color, "#fff", 9, 1.5),
              f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="35" rx="9" fill="{color}" opacity=".09"/>',
              txt(x + 12, y + 23, obs["observation"], 14, color, weight="700", mono=True),
              txt(x + w - 12, y + 23, KIND.get(subject["node"], subject["node"]).upper(), 14, MUTED, anchor="end")]
    yy = y + 61
    for line_value in box["title"]:
        result.append(txt(x + 12, yy, line_value, 18, accent, weight="700")); yy += 21
    result.append(txt(x + 12, yy, obs["subject"], 14, MUTED, mono=True)); yy += 25
    for line_value in box["location"]:
        result.append(txt(x + 12, yy, line_value, 14, ACCENT["AnatomicLocation"][1], weight="600")); yy += 17
    for line_value in box["stand_in"]:
        result.append(txt(x + 12, yy, line_value, 14, MUTED, italic=True)); yy += 17
    result.append(txt(x + 12, yy, obs["location"], 14, MUTED, mono=True))
    flags = obs.get("certainty", {})
    if flags.get("location"):
        result.append(_flag(x + w - 12, yy, flags["location"]))
    yy += 27
    for element, stated in obs["values"].items():
        result.append(f'<rect x="{x + 8:.1f}" y="{yy - 15:.1f}" width="{w - 16:.1f}" height="38" rx="4" fill="{ACCENT["DataElement"][2]}"/>')
        result.append(txt(x + 14, yy, node(graph, element)["name"], 14, ACCENT["DataElement"][1], weight="600"))
        result.append(txt(x + w - 14, yy, _shown_value(graph, element, stated), 14, ACCENT["DataElement"][1], anchor="end", weight="700"))
        result.append(txt(x + 14, yy + 17, element, 14, MUTED, mono=True))
        if flags.get(element):
            result.append(_flag(x + w - 14, yy + 18, flags[element]))
        yy += 41
    for measurement, stated in obs["measurements"].items():
        label_lines = card_wrap(node(graph, measurement)["name"], 14, 245, None, True)
        row_height = 31 + 17 * len(label_lines)
        result.append(f'<rect x="{x + 8:.1f}" y="{yy - 15:.1f}" width="{w - 16:.1f}" height="{row_height - 3:.1f}" rx="4" fill="{ACCENT["Measurement"][2]}"/>')
        result.append(txt(x + w - 14, yy, f'{stated["value"]} {stated["unit"]}', 14, ACCENT["Measurement"][1], anchor="end", weight="700"))
        for label_line in label_lines:
            result.append(txt(x + 14, yy, label_line, 14, ACCENT["Measurement"][1], weight="600")); yy += 17
        result.append(txt(x + 14, yy, measurement, 14, MUTED, mono=True))
        if flags.get(measurement):
            result.append(_flag(x + w - 14, yy + 1, flags[measurement]))
        yy += row_height - 17 * len(label_lines)
    yy += 8
    for line_value in box["quote"]:
        result.append(txt(x + 12, yy, line_value, 14, MUTED, italic=True)); yy += 18
    if obs.get("stated_in"):
        result.append(txt(x + 12, yy, f'stated in {obs["stated_in"]}', 14, color, weight="700"))
    result.append("</g>")
    return "".join(result)


def _assessment_box(row, graph):
    scheme = node(graph, row["scheme"])
    title = card_wrap(scheme["name"], 18, 308, None, True)
    quote = card_wrap(f'“{row["quote"]}”', 14, 308)
    height = 35 + 9 + len(title) * 21 + 17 + 8 + 17 + 10 + len(row["values"]) * 41 + 8 + len(quote) * 18 + 13
    return {"id": row["assessment"], "asm": row, "color": ACCENT["AssessmentScheme"][0], "w": 332, "h": height,
            "title": title, "quote": quote}


def _draw_assessment(box, graph):
    row, x, y, w, h, color = (box[key] for key in ("asm", "x", "y", "w", "h", "color"))
    dark = ACCENT["AssessmentScheme"][1]
    result = [f'<g id="{html.escape(row["assessment"])}">', rounded(x, y, w, h, color, "#fff", 9, 1.5),
              f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="35" rx="9" fill="{color}" opacity=".09"/>',
              txt(x + 12, y + 23, row["assessment"], 14, color, weight="700", mono=True),
              txt(x + w - 12, y + 23, "ASSESSMENT", 14, MUTED, anchor="end")]
    yy = y + 61
    for line_value in box["title"]:
        result.append(txt(x + 12, yy, line_value, 18, dark, weight="700")); yy += 21
    result.append(txt(x + 12, yy, row["scheme"], 14, MUTED, mono=True)); yy += 25
    result.append(txt(x + 12, yy, f'of {row["of"]}', 14, dark, weight="600")); yy += 27
    from_elements = {de: [g for g in grounds if g in row["values"]] for de, grounds in row.get("rests_on", {}).items()}
    from_elements = {de: grounds for de, grounds in from_elements.items() if grounds}
    joined = {de for grounds in from_elements.values() for de in grounds} | set(from_elements)
    mids = {}
    for element, stated in row["values"].items():
        inset = 22 if element in joined else 8
        result.append(f'<rect x="{x + inset:.1f}" y="{yy - 15:.1f}" width="{w - 8 - inset:.1f}" height="38" rx="4" fill="{ACCENT["DataElement"][2]}"/>')
        result.append(txt(x + inset + 6, yy, node(graph, element)["name"], 14, ACCENT["DataElement"][1], weight="600"))
        result.append(txt(x + w - 14, yy, _shown_value(graph, element, stated), 14, ACCENT["DataElement"][1], anchor="end", weight="700"))
        sources = from_elements.get(element)
        note = (" · from " + ", ".join(_short(graph, de) for de in sources)) if sources else ""
        result.append(txt(x + inset + 6, yy + 17, element + note, 14, MUTED, mono=not note))
        mids[element] = yy + 4; yy += 41
    box["mids"] = mids
    for element, sources in from_elements.items():  # the bracket: the value comes from these values together
        xb = x + 14
        ys = [mids[de] for de in sources] + [mids[element]]
        result.append(line(xb, min(ys), xb, max(ys), color, 2))
        for de in sources:
            result.append(line(xb, mids[de], x + 22, mids[de], color, 2))
        result.append(f'<path d="M{x + 22:.1f},{mids[element]:.1f} L{x + 15:.1f},{mids[element] - 4:.1f} L{x + 15:.1f},{mids[element] + 4:.1f} Z" fill="{color}"/>')
        result.append(line(xb, mids[element], x + 16, mids[element], color, 2))
    yy += 8
    for line_value in box["quote"]:
        result.append(txt(x + 12, yy, line_value, 14, MUTED, italic=True)); yy += 18
    result.append("</g>")
    return "".join(result)


def _short(graph, element):
    """T, N, M: the letter a category is known by."""
    name = node(graph, element)["name"]
    return name.split()[0] if name.endswith(" category") else name


def _spread(slots, width):
    """Labels under one line of the report text, moved apart sideways where two would overlap."""
    ordered = sorted(slots, key=lambda slot: slot[0])
    for slot in ordered:  # the width estimate runs short of the drawn text; leave room
        slot[1] = slot[1] * 1.08 + 8
    for before, after in zip(ordered, ordered[1:]):
        if after[0] - after[1] / 2 < before[0] + before[1] / 2 + 6:
            after[0] = before[0] + before[1] / 2 + 6 + after[1] / 2
    if ordered and ordered[-1][0] + ordered[-1][1] / 2 > width - 8:
        ordered[-1][0] = width - 8 - ordered[-1][1] / 2
        for after, before in zip(ordered[::-1], ordered[-2::-1]):
            if before[0] + before[1] / 2 > after[0] - after[1] / 2 - 6:
                before[0] = after[0] - after[1] / 2 - 6 - before[1] / 2


def _arc(x1, y1, x2, y2, apex, label, color, marker, meta="", dashed=False,
         label_t=.5, label_boxes=None):
    control_x = (x1 + x2) / 2
    control_y = 2 * apex - (y1 + y2) / 2
    label_x = x1 + (x2 - x1) * label_t
    label_y = ((1 - label_t) ** 2 * y1 + 2 * (1 - label_t) * label_t * control_y
               + label_t ** 2 * y2 + 4)
    dash = ' stroke-dasharray="5 3"' if dashed else ""
    path = f'M {x1:.1f} {y1:.1f} Q {control_x:.1f} {control_y:.1f} {x2:.1f} {y2:.1f}'
    label_w = tw(label, 14, True) + 14
    meta_w = tw(meta, 14) + 12 if meta else 0
    if label_boxes is not None:
        half_width = max(label_w, meta_w) / 2
        left, right = label_x - half_width, label_x + half_width
        while True:
            overlapping = [box for box in label_boxes
                           if left < box[2] and right > box[0]
                           and label_y - 14 < box[3] and label_y + (22 if meta else 4) > box[1]]
            if not overlapping:
                break
            label_y = max(box[3] for box in overlapping) + 17
        label_boxes.append((left, label_y - 14, right, label_y + (22 if meta else 4)))
    result = [f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3" fill="{color}"/>',
              f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="url(#{marker})"/>',
              f'<rect x="{label_x - label_w / 2:.1f}" y="{label_y - 14:.1f}" width="{label_w:.1f}" height="18" rx="3" fill="#fff"/>',
              txt(label_x, label_y, label, 14, color, anchor="middle", weight="700")]
    if meta:
        result.extend([f'<rect x="{label_x - meta_w / 2:.1f}" y="{label_y + 4:.1f}" width="{meta_w:.1f}" height="18" rx="3" fill="#fff"/>',
                       txt(label_x, label_y + 18, meta, 14, MUTED, anchor="middle")])
    return "".join(result)


def _mini(graph, ident, with_scope=False):
    item = node(graph, ident)
    name = item["name"] if item else anatomy_name(graph, ident)
    kind = item["node"] if item else "AnatomicLocation"
    width = 143 if with_scope else max(145, min(205, tw(name, 14, True) + 26))
    if with_scope:  # a word wider than the card widens it rather than running out of it
        width = max(width, max(tw(word, 14, True) for word in name.split()) + 26)
    name_lines = card_wrap(name, 14, width - 22, None, True)
    lines = []
    if with_scope and kind in {"FindingClass", "Diagnosis", "Grouping"}:
        definition = effective(graph, ident)
        own = [edge for edge in definition["scope"] if edge.get("inherited_from") is None]
        for edge in own or definition["scope"][:1]:  # its own anatomic scope; an inherited one only when it has none (D40)
            scope = anatomy_name(graph, edge["to"])
            parent = node(graph, edge["inherited_from"]) if edge.get("inherited_from") else None
            label = f'anatomy: {scope}' + (f' · from {parent["name"]}' if parent else "")
            lines += card_wrap(label, 14, width - 22)
            region = graph.graph["anatomy"].region(edge["to"])
            if region:
                lines += card_wrap(f'region: {region.lower()} (derived)', 14, width - 22)
        for edge in definition["value_constraints"]:
            if not edge.get("props", {}).get("defining") or edge.get("inherited_from"):
                continue
            owner = in_(graph, edge["to"], "HAS_VALUE")
            element = node(graph, owner[0]["from"])["name"] if owner else edge["props"].get("element", "value")
            value = node(graph, edge["to"])["name"]
            lines += card_wrap(f'{element} = {value} (defining)', 14, width - 22)
    height = 12 + len(name_lines) * 17 + 17 + 18 + len(lines) * 17 + 9
    return {"id": ident, "w": width, "h": height, "name": name_lines, "kind": kind, "extras": lines}


def _draw_mini(box):
    x, y, w, h = (box[key] for key in ("x", "y", "w", "h"))
    accent, dark, bg = ACCENT.get(box["kind"], ACCENT["Concept"])
    result = [f'<g class="mini" id="m-{html.escape(box["id"])}">', rounded(x, y, w, h, RULE, bg, 6),
              f'<rect x="{x:.1f}" y="{y:.1f}" width="4" height="{h:.1f}" rx="2" fill="{accent}"/>']
    yy = y + 22
    for line_value in box["name"]:
        result.append(txt(x + 12, yy, line_value, 14, dark, weight="600")); yy += 17
    result.append(txt(x + 12, yy, KIND.get(box["kind"], box["kind"]).upper(), 14, MUTED, weight="600")); yy += 17
    result.append(txt(x + 12, yy, box["id"], 14, MUTED, mono=True)); yy += 17
    for line_value in box["extras"]:
        result.append(txt(x + 12, yy, line_value, 14, MUTED)); yy += 17
    result.append("</g>")
    return "".join(result)


def render(report, context_ids, observations, relations, graph, title=None, connections=(), assessments=(), width=None):
    global W
    W, layout = _layout(width)
    LAYOUT.clear(); LAYOUT.update(layout)
    body, guides = [], []
    report_fs, char_w, line_h = 16, 9.76, 38
    report_lines = _report_lines(report["text"], layout["wrap"])
    y = 36
    if title:
        body.append(txt(32, y, title, 20, INK, weight="700")); y += 38
    body.append(txt(32, y, "PATIENT CONTEXT", 14, INK, weight="700"))
    text_y = y + 34
    for line_number, (start, end, content) in enumerate(report_lines):
        ty = text_y + line_number * line_h
        body.append(txt(65, ty, content, report_fs, INK, mono=True))
        slots = []  # [x, width, draw, index]: the labels under this line, placed once all are known
        def slot(cx, label_width, draw):
            slots.append([cx, label_width, draw, len(body)]); body.append("")
        shared = {}  # observations underlining the same words share one underline, split, and one label
        for i, obs in enumerate(observations):
            if "span" in obs and max(start, obs["span"][0]) < min(end, obs["span"][1]):
                shared.setdefault((max(start, obs["span"][0]), min(end, obs["span"][1])), []).append((obs["observation"], PALETTE[i % len(PALETTE)]))
        for i, obs in enumerate(observations):
            if "span" not in obs:
                continue
            left, right = max(start, obs["span"][0]), min(end, obs["span"][1])
            if left < right:
                x1, x2 = 65 + (left - start) * char_w, 65 + (right - start) * char_w
                color = PALETTE[i % len(PALETTE)]
                group = shared[(left, right)]
                if len(group) == 1:
                    body.append(line(x1, ty + 5, x2, ty + 5, color, 3))
                    slot((x1 + x2) / 2, tw(obs["observation"], 14, True),
                         lambda cx, ident=obs["observation"], color=color, ty=ty: txt(cx, ty + 21, ident, 14, color, anchor="middle", weight="700"))
                elif group[0][0] == obs["observation"]:
                    part = (x2 - x1) / len(group)
                    for k, (_, member_color) in enumerate(group):
                        body.append(line(x1 + k * part, ty + 5, x1 + (k + 1) * part, ty + 5, member_color, 3))
                    spans = '<tspan fill="#65758e"> · </tspan>'.join(f'<tspan fill="{member_color}">{html.escape(ident)}</tspan>' for ident, member_color in group)
                    half = tw(" · ".join(ident for ident, _ in group), 14, True) / 2
                    cx = min(max((x1 + x2) / 2, 8 + half), W - 8 - half)
                    slot(cx, 2 * half, lambda cx, spans=spans, ty=ty: f'<text x="{cx:.1f}" y="{ty + 21:.1f}" font-size="14" text-anchor="middle" font-weight="700">{spans}</text>')
        for j, row in enumerate(assessments):
            left, right = max(start, row["span"][0]), min(end, row["span"][1])
            if left < right:
                x1, x2 = 65 + (left - start) * char_w, 65 + (right - start) * char_w
                body.append(line(x1, ty + 5, x2, ty + 5, ACCENT["AssessmentScheme"][0], 3))
                slot((x1 + x2) / 2, tw(row["assessment"], 14, True),
                     lambda cx, ident=row["assessment"], ty=ty: txt(cx, ty + 21, ident, 14, ACCENT["AssessmentScheme"][0], anchor="middle", weight="700"))
        for row in connections:
            left, right = max(start, row["span"][0]), min(end, row["span"][1])
            if left < right:
                x1, x2 = 65 + (left - start) * char_w, 65 + (right - start) * char_w
                body.append(line(x1, ty + 5, x2, ty + 5, CONNECTION_COLOR, 3, "6 3" if row["presence"] == "absent" else ""))
                slot((x1 + x2) / 2, tw(row["connection"], 14, True),
                     lambda cx, ident=row["connection"], ty=ty: txt(cx, ty + 21, ident, 14, CONNECTION_COLOR, anchor="middle", weight="700"))
        _spread(slots, W)
        for cx, _, draw, index in slots:
            body[index] = draw(cx)
    text_bottom = text_y + (len(report_lines) - 1) * line_h + 23
    boxes = [_observation_box(obs, graph, PALETTE[i % len(PALETTE)]) for i, obs in enumerate(observations)]
    boxes += [_assessment_box(row, graph) for row in assessments]
    if any(obs.get("stated_in") for obs in observations) or assessments:
        # Keep related cards together: a card stated in another section follows the card relating to it here,
        # and a stage follows the observation it stages.
        follows = {rel["to"]: rel["from"] for rel in relations if by_obs_id(observations, rel["to"]).get("stated_in")}
        follows.update({row["from"]: row["to"] for row in connections if by_obs_id(observations, row["from"]).get("stated_in")})
        follows.update({row["assessment"]: row["of"] for row in assessments})
        follows.update({ground: row["assessment"] for row in assessments for grounds in row.get("rests_on", {}).values()
                        for ground in grounds if by_obs_id(observations, ground).get("stated_in")})
        ordered = [box for box in boxes if box["id"] not in follows]
        for box in [box for box in boxes if box["id"] in follows]:
            anchor = next((k for k, other in enumerate(ordered) if other["id"] == follows[box["id"]]), len(ordered) - 1)
            ordered.insert(anchor + 1, box)
        boxes = ordered
    obs_top = text_bottom + 58
    body.append(txt(32, obs_top - 22, "OBSERVATIONS", 14, MUTED, weight="700"))
    grid = layout.get("grid", False)
    obs_gap = 30 if grid else 18
    rows, obs_bottom = _rows(boxes, obs_top, layout["obs_columns"], gap=obs_gap, row_gap=90 if not grid else 110, grid=grid)
    if grid and rows:
        first = rows[0]
        LAYOUT["channels"] = ([first[0]["x"] - obs_gap / 2] + [box["x"] + box["w"] + obs_gap / 2 for box in first]
                              + [first[-1]["x"] + first[-1]["w"] + obs_gap / 2] * (layout["obs_columns"] - len(first)))
    by_id = {box["id"]: box for box in boxes}
    _near.routing = any(obs.get("stated_in") for obs in observations) or bool(assessments)
    lane = 0
    for box in boxes:
        body.append(_draw_assessment(box, graph) if "asm" in box else _draw_observation(box, graph))
    for i, rel in enumerate(relations):
        source, target = by_id[rel["from"]], by_id[rel["to"]]
        color = REL_COLOR.get(rel["relation"], MUTED)
        if not _near(source, target):
            body.append(_route(source, target, rows, lane, color, rel["relation"], f'arrow-{rel["relation"].lower()}',
                               dashed=rel["relation"] == "EXCEPT"))
            lane += 1
            continue
        same = source["row"] == target["row"]
        if same:
            x1, y1 = source["x"] + source["w"] / 2, source["y"] + source["h"]
            x2, y2 = target["x"] + target["w"] / 2, target["y"] + target["h"]
            apex = max(y1, y2) + 31 + (i % 2) * 23
        else:
            x1, y1 = source["x"] + source["w"] / 2, source["y"] + source["h"]
            x2, y2 = target["x"] + target["w"] / 2, target["y"]
            apex = y1 + 29 + (i % 3) * 22
        body.append(_arc(x1, y1, x2, y2, apex, rel["relation"], color,
                         f'arrow-{rel["relation"].lower()}', dashed=rel["relation"] == "EXCEPT"))
    if grid:
        lane_count = {}
        for row in assessments:
            stage = by_id[row["assessment"]]
            categories = [(de, [g for g in grounds if g in by_id]) for de, grounds in row.get("rests_on", {}).items()]
            categories = [(de, grounds) for de, grounds in categories if grounds]
            color = ACCENT["AssessmentScheme"][0]
            for k, (de, grounds) in enumerate(categories):
                channel = LAYOUT["channels"][stage["col"] + 1] + (k - (len(categories) - 1) / 2) * 7
                start_y = stage["mids"][de]
                drops = []
                for ground in grounds:
                    target = by_id[ground]
                    row_top = min(box["y"] for box in rows[target["row"]])
                    lane_y = row_top - 14 - 7 * k
                    gx = target["x"] + target["w"] / 2 + (k - 1) * 16
                    drops.append((lane_y, gx, target["y"]))
                ys = [start_y] + [lane_y for lane_y, _, _ in drops]
                body.append(f'<circle cx="{stage["x"] + stage["w"]:.1f}" cy="{start_y:.1f}" r="3" fill="{color}"/>')
                body.append(line(stage["x"] + stage["w"], start_y, channel, start_y, color, 1.8))
                body.append(line(channel, min(ys), channel, max(ys), color, 1.8))
                for lane_y, gx, gy in drops:
                    body.append(f'<polyline points="{channel:.1f},{lane_y:.1f} {gx:.1f},{lane_y:.1f} {gx:.1f},{gy:.1f}" fill="none" '
                                f'stroke="{color}" stroke-width="1.8" marker-end="url(#arrow-rests_on)"/>')
                    body.append(txt(gx + 6, gy - 6, f"rests on · {_short(graph, de)}", 13, color, weight="700"))
        assessments_routed = True
    else:
        assessments_routed = False
    rests = [] if assessments_routed else [(row["assessment"], ground, node(graph, de)["name"]) for row in assessments
             for de, grounds in row.get("rests_on", {}).items() for ground in grounds if ground not in row["values"]]
    for i, (source_id, ground, element) in enumerate(rests):
        source, target = by_id[source_id], by_id[ground]
        if not _near(source, target):
            body.append(_route(source, target, rows, lane, ACCENT["AssessmentScheme"][0], "RESTS_ON", "arrow-rests_on", element))
            lane += 1
            continue
        x1, y1 = source["x"] + source["w"] / 2 - 40, source["y"]
        x2 = target["x"] + target["w"] / 2 - 40
        y2 = target["y"] + target["h"]
        if source["row"] == target["row"]:
            y1 = source["y"] + source["h"]
        body.append(_arc(x1, y1, x2, y2, (y1 + y2) / 2 - 20 - (i % 3) * 14, "RESTS_ON", ACCENT["AssessmentScheme"][0],
                         "arrow-rests_on", element, label_t=.5))
    to_observation = [row for row in connections if row["to"] in by_id]
    for i, row in enumerate(to_observation):  # a connection between two observations stays in the Patient Context
        source, target = by_id[row["from"]], by_id[row["to"]]
        x1, y1 = source["x"] + source["w"] / 2 + 40, source["y"] + source["h"]
        x2 = target["x"] + target["w"] / 2 + 40
        y2 = target["y"] + target["h"] if source["row"] == target["row"] else target["y"]
        apex = max(y1, y2) + 31 + (i % 2) * 23 if source["row"] == target["row"] else y1 + 29
        label = row["kind"] + (" · absent" if row["presence"] == "absent" else "") + (f' · {row["certainty"]}' if row.get("certainty") else "")
        body.append(_arc(x1, y1, x2, y2, apex, label, CONNECTION_COLOR, "arrow-connection", dashed=row["presence"] == "absent"))
    same_row_relations = sum(by_id[rel["from"]]["row"] == by_id[rel["to"]]["row"] and _near(by_id[rel["from"]], by_id[rel["to"]])
                             for rel in [*relations, *to_observation])
    if grid:  # only arcs under the last row of cards need room above the rule
        same_row_relations = sum(by_id[rel["from"]]["row"] == by_id[rel["to"]]["row"] == len(rows) - 1
                                 and _near(by_id[rel["from"]], by_id[rel["to"]]) for rel in [*relations, *to_observation])
    divider = obs_bottom + max(57, 65 + 23 * (same_row_relations - 1))
    body.append(line(32, divider, W - 32, divider, RULE, 1.5))
    body.append(txt(32, divider + 27, "FOUNDATION CONTEXT", 14, INK, weight="700"))
    here = [obs for obs in observations if not obs.get("stated_in")]  # a card from another section brings no definitions
    class_ids = list(dict.fromkeys([obs["subject"] for obs in here if not obs.get("_structure")] + [row["scheme"] for row in assessments]))
    # A contextual subtype can explain a family edge without becoming a patient observation.
    visible = set(class_ids)
    contextual = []
    for candidate, parent, edge in graph.edges(data=True):
        if edge.get("edge") != "SUBTYPE_OF" or parent not in visible or candidate in visible:
            continue
        if node(graph, candidate)["node"] != "Diagnosis":
            continue
        if any(family_edge.get("edge") in FAMILY_EDGES - {"SUBTYPE_OF"}
               and family_edge["from"] == candidate and family_edge["to"] in visible
               for _, _, family_edge in graph.edges(data=True)):
            contextual.append(candidate)
    if grid:
        in_family = {end for _, _, edge in graph.edges(data=True) if edge.get("edge") in FAMILY_EDGES
                     and edge["from"] in visible and edge["to"] in visible for end in (edge["from"], edge["to"])}
        class_ids = [ident for ident in class_ids if ident in in_family] + [ident for ident in class_ids if ident not in in_family]
    class_boxes = [_mini(graph, ident, True) for ident in class_ids]
    class_top = divider + 45
    class_rows, _ = _rows(class_boxes, class_top, layout["class_columns"], gap=6, row_gap=28)
    first_row_bottom = None
    if grid and len(class_rows) > 1 and in_family:
        first_row_bottom = max(box["y"] + box["h"] for box in class_rows[0])
        for later in class_rows[1:]:
            for box in later:
                box["y"] += 28 + 5 * 21 + 24
    class_by_id = {box["id"]: box for box in class_boxes}
    for box in class_boxes:
        body.append(_draw_mini(box))
    side_lanes = {True: 0, False: 0}
    for i, source in enumerate(boxes):
        if "obs" in source and (source["obs"].get("_structure") or source["obs"].get("stated_in")):
            continue  # its pointer goes to the structure, drawn with the anatomy, or is drawn in its own section
        target = class_by_id[source["asm"]["scheme"] if "asm" in source else source["obs"]["subject"]]
        sx, tx = source["x"] + source["w"] / 2, target["x"] + target["w"] / 2
        sy = source["y"] + source["h"]
        if grid:
            turn = class_top - 12 - (i % 6) * 4
            if target["y"] > class_top + 1:  # a card in a later row: between two cards of the first row, then in
                gaps = [box["x"] + box["w"] + 3 for box in class_rows[0][:-1]]
                gap_x = min(gaps, key=lambda x: abs(x - tx)) if gaps else tx
                ending = [(gap_x, turn), (gap_x, target["y"] - 10 - (i % 4) * 3), (tx, target["y"] - 10 - (i % 4) * 3), (tx, target["y"])]
            else:
                ending = [(tx, turn), (tx, class_top)]
            if source["row"] == len(rows) - 1:
                points = [(sx, sy), (sx, turn)] + ending
            else:
                row_bottom = max(box["y"] + box["h"] for box in rows[source["row"]])
                column = source["col"]
                channel = LAYOUT["channels"][column + 1 if column + 1 < len(LAYOUT["channels"]) - 1 or column == 0 else column]
                channel += (source["row"] % 4 - 1.5) * 4
                out_y = row_bottom + 8 + (column % 5) * 3
                points = [(sx, sy), (sx, out_y), (channel, out_y), (channel, turn)] + ending
            guides.append(_poly(points, source["color"], *layout["pointer"]))
            continue
        if source["row"] == len(rows) - 1:
            points = [(sx, sy), (sx, class_top - 10), (tx, class_top)]
        else:  # down the nearer side margin, each pointer on a lane of its own
            row_bottom = max(box["y"] + box["h"] for box in rows[source["row"]])
            left = sx < W / 2 if abs(sx - W / 2) > 1 else tx < W / 2
            k = side_lanes[left]
            side_lanes[left] += 1
            gutter = 12 + 5 * k if left else W - 12 - 5 * k
            out_y, turn = row_bottom + 8 + 4 * k, class_top - 10 - 4 * k
            points = [(sx, sy), (sx, out_y), (gutter, out_y),
                      (gutter, turn), (tx, turn), (tx, class_top)]
        guides.append(_poly(points, source["color"], *layout["pointer"]))
    class_bottom = max((box["y"] + box["h"] for box in class_boxes), default=class_top)
    main_class_bottom = class_bottom
    family = [edge for _, _, edge in graph.edges(data=True)
              if edge.get("edge") in FAMILY_EDGES and edge["from"] in class_by_id and edge["to"] in class_by_id]
    context = [_mini(graph, ident, True) for ident in dict.fromkeys(context_ids + contextual)
               if ident not in class_by_id]
    if context:
        _, context_bottom = _rows(context, class_bottom + 130, layout["class_columns"], gap=12, row_gap=20)
        for box in context:
            body.append(_draw_mini(box))
        class_by_id.update({box["id"]: box for box in context})
        class_bottom = context_bottom
    family = [edge for _, _, edge in graph.edges(data=True)
              if edge.get("edge") in FAMILY_EDGES and edge["from"] in class_by_id and edge["to"] in class_by_id]
    family_label_boxes = []
    for i, edge in enumerate(family):
        source, target = class_by_id[edge["from"]], class_by_id[edge["to"]]
        x1, x2 = source["x"] + source["w"] / 2, target["x"] + target["w"] / 2
        y1 = source["y"] if source["y"] > main_class_bottom else source["y"] + source["h"]
        y2 = target["y"] if target["y"] > main_class_bottom else target["y"] + target["h"]
        apex = (first_row_bottom if first_row_bottom is not None else main_class_bottom) + 28 + (i % 5) * 21
        props = edge.get("props", {})
        meta = " · ".join(str(props[key]).replace("_", " ") for key in ("typicality", "specificity") if props.get(key))
        kind = node(graph, edge["from"])["node"]
        color = ACCENT.get(kind, ACCENT["Concept"])[0]
        label_t = .18 if edge["edge"] == "SUBTYPE_OF" and source["y"] <= main_class_bottom else .78
        body.append(_arc(x1, y1, x2, y2, apex, edge["edge"], color,
                         f'family-{kind.lower()}', meta, label_t=label_t,
                         label_boxes=family_label_boxes))
    anatomy_top = class_bottom + (92 if family and not context else 58)
    scope_targets = list(dict.fromkeys(edge["to"] for obs in here if not obs.get("_structure")
                                       for edge in effective(graph, obs["subject"])["scope"]))
    observed = list(dict.fromkeys(obs["location"] for obs in here))
    steps = {(step["from"], step["to"]): step["relation"] for obs in here for step in obs["_scope"].get("path", [])}
    to_structure = [row for row in connections if row["to"] not in by_id]
    anatomy_ids = list(dict.fromkeys(scope_targets + observed + [rid for pair in steps for rid in pair] + [row["to"] for row in to_structure]))
    body.append(txt(32, anatomy_top - 18, "ANATOMY", 14, MUTED, weight="700"))
    detail_heading = len(body)
    body.append("")
    parents = {child: parent for child, parent in steps}
    children = {rid: [] for rid in anatomy_ids}
    for child, parent in parents.items():
        children[parent].append(child)
    roots = [rid for rid in anatomy_ids if rid not in parents]
    widths = {}
    def width_of(rid):
        if rid not in widths:
            card_width = _mini(graph, rid)["w"]
            child_width = sum(width_of(child) for child in children[rid]) + max(0, len(children[rid]) - 1) * 12
            widths[rid] = max(card_width, child_width + (14 if len(children[rid]) == 1 else 0))
        return widths[rid]
    for root in roots:
        width_of(root)
    anatomy_boxes = {}
    def place(rid, left, top, depth, parent=None):
        span = widths[rid]
        box = _mini(graph, rid)
        x = max(MARGIN, left + (span - box["w"]) / 2)
        if parent is not None and len(children[parent["id"]]) == 1:
            x = max(x, parent["x"] + 14)
        box.update(x=x, y=top + depth * 105)
        anatomy_boxes[rid] = box
        child_width = sum(widths[child] for child in children[rid]) + max(0, len(children[rid]) - 1) * 12
        child_left = left + (span - child_width) / 2
        for child in children[rid]:
            place(child, child_left, top, depth + 1, box)
            child_left += widths[child] + 12
    root_left, root_y = 32, anatomy_top
    anatomy_wrap = layout["anatomy_wrap"]
    if grid and sum(widths[root] + 18 for root in roots) > 2 * anatomy_wrap:
        anatomy_wrap = W - 32
    for root in roots:
        if root_left > 32 and root_left + widths[root] > anatomy_wrap:
            root_left, root_y = 32, max(box["y"] + box["h"] for box in anatomy_boxes.values()) + 20
        place(root, root_left, root_y, 0)
        root_left += widths[root] + 18
    for (child, parent), relation in steps.items():
        a, b = anatomy_boxes[child], anatomy_boxes[parent]
        cx, px = a["x"] + a["w"] / 2, b["x"] + b["w"] / 2
        y1, y2 = b["y"] + b["h"], a["y"]
        bend = (y1 + y2) / 2
        body.append(_poly([(px, y1), (px, bend), (cx, bend), (cx, y2)], ACCENT["AnatomicLocation"][0], .75, 2.5))
        label = relation.replace("Ref", "").replace("SUBTYPE_OF", "is a").replace("partOf", "part of").replace("containedBy", "contained by").lower()
        if NATIVE_KIDNEY_POLE_PARTS.get(child) == parent:
            label = "part of (interim bridge)"
            label_width = tw(label, 14) + 10
            body.append(f'<rect x="{cx - label_width / 2:.1f}" y="{y2 - 24:.1f}" width="{label_width:.1f}" height="18" rx="3" fill="#fff"/>')
        body.append(txt(cx, y2 - 8, label, 14, MUTED, anchor="middle"))
    for box in anatomy_boxes.values():
        body.append(_draw_mini(box))
    anatomy_bottom = max((box["y"] + box["h"] for box in anatomy_boxes.values()), default=anatomy_top)
    element_ids = list(dict.fromkeys([element for obs in here for element in obs["values"]]
                                     + [element for row in assessments for element in row["values"]]))
    measurement_ids = list(dict.fromkeys(measurement for obs in here for measurement in obs["measurements"]))
    # The elements sit beside the anatomy unless the anatomy runs into their column; then below it, in two columns.
    anatomy_right = max((box["x"] + box["w"] for box in anatomy_boxes.values()), default=0)
    below = anatomy_right > layout["below_at"]
    detail_top = anatomy_bottom + 58 if below else anatomy_top
    detail_xs = layout["detail_below_x"] if below else layout["detail_x"]
    body[detail_heading] = txt(detail_xs[0], detail_top - 18, "ELEMENTS AND MEASUREMENTS", 14, MUTED, weight="700")
    columns = {x: detail_top for x in detail_xs}
    detail_y = detail_top
    detail_pos = {}
    for ident in element_ids + measurement_ids:
        item = node(graph, ident)
        kind = item["node"]
        accent, dark, bg = ACCENT[kind]
        if kind == "DataElement":
            value_text = _value_text(graph, ident)
            lines = card_wrap(value_text, 14, 375)
        else:
            lines = [f'quantity: {item.get("quantity_kind", "")}',
                     f'units: {", ".join(item.get("permitted_units", []))}',
                     *card_wrap(f'method: {item.get("method") or "not otherwise specified"}', 14, 365)]
        title_lines = card_wrap(item["name"], 16, 365, None, True)
        height = 54 + 20 * (len(title_lines) - 1) + 18 * len(lines) + 10
        dx = min(columns, key=lambda key: (columns[key], key))
        detail_y = columns[dx]
        detail_pos[ident] = (dx, detail_y)
        body.append(rounded(dx, detail_y, 394, height, RULE, bg, 7))
        body.append(f'<rect x="{dx}" y="{detail_y:.1f}" width="4" height="{height:.1f}" rx="2" fill="{accent}"/>')
        for j, title_line in enumerate(title_lines):
            body.append(txt(dx + 14, detail_y + 23 + j * 20, title_line, 16, dark, weight="700"))
        title_offset = 20 * (len(title_lines) - 1)
        body.append(txt(dx + 14, detail_y + 42 + title_offset, f'{KIND[kind].upper()} · {ident}', 14, MUTED, mono=True))
        for j, line_value in enumerate(lines):
            body.append(txt(dx + 14, detail_y + 63 + title_offset + j * 18, line_value, 14, dark))
        columns[dx] = detail_y + height + 16
    detail_y = max(columns.values())
    for source in class_boxes:
        definition = (effective(graph, source["id"]) if source["kind"] in {"FindingClass", "Diagnosis", "Grouping"}
                      else {"scope": [], "measurements": [], "elements": out(graph, source["id"], "HAS_DATA_ELEMENT")})
        sx, sy = source["x"] + source["w"] / 2, source["y"] + source["h"]
        for edge in definition["scope"]:
            target = anatomy_boxes.get(edge["to"])
            if target:
                tx = target["x"] + target["w"] / 2
                guides.append(_poly([(sx, sy), (sx, anatomy_top - 23), (tx, anatomy_top - 23),
                                     (tx, target["y"])], ACCENT["AnatomicLocation"][0], .12, 1, "4 3"))
        for key in ("elements", "measurements"):
            for edge in definition[key]:
                target = detail_pos.get(edge["to"])
                if target:
                    tx, ty = target
                    if below:
                        gutter = 22 if tx < W / 2 else W - 22
                        route = [(sx, sy), (sx, anatomy_top - 12), (gutter, anatomy_top - 12),
                                 (gutter, ty + 18), (tx, ty + 18)]
                    else:
                        route = [(sx, sy), (sx, anatomy_top - 12), (tx, anatomy_top - 12), (tx, ty + 18)]
                    guides.append(_poly(route, ACCENT["DataElement"][0], .10, 1, "4 3"))
    for i, source in enumerate(boxes):  # an observation of a structure points at the structure itself
        if "obs" not in source or not source["obs"].get("_structure") or source["obs"].get("stated_in"):
            continue
        target = anatomy_boxes[source["obs"]["subject"]]
        sx, sy = source["x"] + source["w"] / 2, source["y"] + source["h"]
        tx = target["x"] + target["w"] / 2
        row_bottom = max(box["y"] + box["h"] for box in rows[source["row"]])
        gutter = 16 if sx < W / 2 else W - 16
        guides.append(_poly([(sx, sy), (sx, row_bottom + 10), (gutter, row_bottom + 10), (gutter, target["y"] - 10),
                             (tx, target["y"] - 10), (tx, target["y"])], ACCENT["AnatomicLocation"][0], *layout["structure_pointer"]))
    for i, row in enumerate(to_structure):  # from the observation down across the rule to the structure it touches
        source, target = by_id[row["from"]], anatomy_boxes[row["to"]]
        sx, sy = source["x"] + source["w"] / 2 + 40 + 10 * i, source["y"] + source["h"]
        tx, ty = target["x"] + target["w"] / 2 + 10 * i, target["y"]
        row_bottom = max(box["y"] + box["h"] for box in rows[source["row"]])
        gutter = 10 + 6 * i if sx < W / 2 else W - 10 - 6 * i
        lane = target["y"] - 12 - 8 * i  # along the side margin, turning in just above the structure
        body.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="3" fill="{CONNECTION_COLOR}"/>')
        points = [(sx, sy), (sx, row_bottom + 14 + 6 * i), (gutter, row_bottom + 14 + 6 * i), (gutter, lane), (tx, lane), (tx, ty)]
        dash = ' stroke-dasharray="6 3"' if row["presence"] == "absent" else ""
        body.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" stroke="{CONNECTION_COLOR}" '
                    f'stroke-width="2"{dash} marker-end="url(#arrow-connection)"/>')
        label = f'{row["connection"]}: {row["kind"]}' + (" · absent" if row["presence"] == "absent" else "") + (f' · {row["certainty"]}' if row.get("certainty") else "")
        label_w = tw(label, 14, True) + 12
        lx = min(max(tx, MARGIN + label_w / 2), W - MARGIN - label_w / 2)
        body.append(f'<rect x="{lx - label_w / 2:.1f}" y="{lane - 22:.1f}" width="{label_w:.1f}" height="18" rx="3" fill="#fff"/>')
        body.append(txt(lx, lane - 8, label, 14, CONNECTION_COLOR, anchor="middle", weight="700"))
    lower_bottom = max(anatomy_bottom, detail_y)
    footer_y = lower_bottom + 35
    body.append(txt(32, footer_y, "Solid pointers: report observations → definitions. Dashed guides: anatomic scope and bindings in the definitions.", 14, MUTED))
    body.append(txt(32, footer_y + 20, "Sided locations satisfy an unsided anatomic scope through the anatomy; patient relations do not point to foundation relations.", 14, MUTED))
    height = footer_y + 42
    extra_markers = {**({"CONNECTION": CONNECTION_COLOR} if connections else {}), **({"RESTS_ON": ACCENT["AssessmentScheme"][0]} if assessments else {})}
    colors = {**REL_COLOR, **extra_markers, **{f'family-{kind.lower()}': accent[0] for kind, accent in ACCENT.items()}}
    defs = '<defs>' + ''.join(f'<marker id="arrow-{relation.lower()}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,4 L0,8 Z" fill="{color}"/></marker>' for relation, color in {**REL_COLOR, **extra_markers}.items())
    defs += ''.join(f'<marker id="{key}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,4 L0,8 Z" fill="{color}"/></marker>' for key, color in colors.items() if key.startswith('family-')) + '</defs>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height:.0f}" viewBox="0 0 {W} {height:.0f}" font-family="{FONT}" role="img" aria-label="Two-plane radiology report">'
            f'<rect width="{W}" height="{height:.0f}" fill="#fff"/>' + defs + ''.join(guides) + ''.join(body) + '</svg>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--width", type=int, help="lay the figure out this wide (default 1100, as the committed figures are)")
    args = parser.parse_args()
    try:
        graph = load()
        figure = None
        report_path = args.report
        if args.report.name.endswith(".figure.json"):
            figure, report_path = read_figure(args.report)
        report, contexts, observations, relations, connections, assessments = read_report(report_path)
        context_ids, findings = validate(report, contexts, observations, relations, graph, connections, assessments)
        if figure:
            by_id = {obs["observation"]: obs for obs in observations}
            selected = set(figure["observations"])
            unknown = selected - by_id.keys()
            if unknown:
                raise ReportError(f"figure names unknown observations: {', '.join(sorted(unknown))}")
            observations = [by_id[ident] for ident in figure["observations"]]
            relations = [rel for rel in relations if rel["from"] in selected and rel["to"] in selected]
            connections = [row for row in connections if row["from"] in selected and (row["to"] in selected or row["to"] not in by_id)]
            assessments = [row for row in assessments if row["of"] in selected]
            context_ids = []
        if args.validate_only:
            print("validated " + str(args.report))
            for finding in findings:
                print(finding)
        else:
            sys.stdout.write(render(report, context_ids, observations, relations, graph,
                                    figure["title"] if figure else None, connections, assessments, args.width))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"report validation failed: {exc}\n")


if __name__ == "__main__":
    main()
