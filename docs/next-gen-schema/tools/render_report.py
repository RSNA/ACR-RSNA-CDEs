#!/usr/bin/env -S uv run
# /// script
# dependencies = ["networkx>=3.4,<4"]
# ///
"""Validate and draw one report with Patient Context above Foundation Context.

The JSON Lines input has one ``{"report": id, "text": text}`` line, an optional
``{"context": [class ids]}`` line, and observation and relation lines. An
observation has ``observation``, ``subject``, ``location``, ``values`` keyed by
DataElement id, ``measurements`` keyed by Measurement id with number and unit,
``quote``, and half-open ``span``. ``confidence`` is free text. A component may
omit its location and inherit the whole observation's location. A relation has
``relation`` (an uppercase name), ``from``, ``to``, and optional ``quote``.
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
INK, MUTED, RULE = "#17233b", "#65758e", "#d6dfeb"
PALETTE = ("#2563eb", "#0891b2", "#d97706", "#7c3aed", "#dc2626",
           "#0f766e", "#a21caf", "#4f46e5", "#b45309", "#be123c", "#4d7c0f")
REL_COLOR = {"SUPPORTS": "#7c3aed", "ASSOCIATED_WITH": "#dc2626",
             "HAS_COMPONENT": "#0f766e", "COMPONENT_OF": "#0f766e",
             "EXCEPT": "#b45309"}
FAMILY_EDGES = {"SUBTYPE_OF", "HAS_COMPONENT", "COMPONENT_OF", "MAY_MANIFEST_AS",
                "MAY_CAUSE", "OCCURS_WITH", "MAY_PROGRESS_TO"}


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
        kinds = [key for key in ("report", "context", "observation", "relation") if key in row]
        if len(kinds) != 1:
            raise ReportError(f"line {number}: expected one line kind")
        row["_line"] = number
        rows.append(row)
    reports = [row for row in rows if "report" in row]
    if len(reports) != 1:
        raise ReportError(f"expected exactly one report line, found {len(reports)}")
    return reports[0], [row for row in rows if "context" in row], [row for row in rows if "observation" in row], [row for row in rows if "relation" in row]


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


def validate(report, contexts, observations, relations, graph):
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
        if not subject or subject["node"] not in {"FindingClass", "Diagnosis", "Grouping"}:
            raise ReportError(f"line {number}: subject {subject_id} is not a class")
        definition = effective(graph, subject_id)
        components = definition["component_of"]
        parents = [by_obs[rel["from"]] for rel in relations if rel["to"] == obs["observation"] and rel["relation"] in {"HAS_COMPONENT", "COMPONENT_OF"}]
        if components:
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
        span, quote = obs.get("span"), obs.get("quote")
        if not isinstance(span, list) or len(span) != 2 or any(type(x) is not int for x in span) or not (0 <= span[0] <= span[1] <= len(text)) or text[span[0]:span[1]] != quote:
            raise ReportError(f"line {number}: quote does not equal text at span")
        findings.append(f"line {number}: {obs['observation']} scope via {obs['_scope']['via']}")
    for rel in relations:
        if rel["relation"] != "EXCEPT":
            continue
        source, target = by_obs[rel["from"]], by_obs[rel["to"]]
        group = node(graph, source["subject"])
        if group["node"] != "Grouping" or presence(graph, source) != "absent":
            raise ReportError(f"line {rel['_line']}: EXCEPT needs an absent Grouping observation as its source")
        if not location_at_or_below(graph, target["location"], source["location"]):
            raise ReportError(f"line {rel['_line']}: EXCEPT target must be at or below the Grouping location")
    exceptions = {(rel["from"], rel["to"]) for rel in relations if rel["relation"] == "EXCEPT"}
    for group_obs in observations:
        group = node(graph, group_obs["subject"])
        if group["node"] != "Grouping" or presence(graph, group_obs) != "absent":
            continue
        for other in observations:
            if other is group_obs or presence(graph, other) != "present":
                continue
            if (is_subtype(graph, other["subject"], group_obs["subject"])
                    and location_at_or_below(graph, other["location"], group_obs["location"])
                    and (group_obs["observation"], other["observation"]) not in exceptions):
                raise ReportError(f"line {other['_line']}: positive {other['observation']} needs EXCEPT from absent grouping {group_obs['observation']}")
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


def text_pointer(sx, sy, target, boxes):
    tx, ty = target["x"] + target["w"] / 2, target["y"]
    for box in boxes:
        if box is target:
            continue
        top, bottom = max(box["y"], sy), min(box["y"] + box["h"], ty)
        if top >= bottom:
            continue
        x_at_top = sx + (tx - sx) * (top - sy) / (ty - sy)
        x_at_bottom = sx + (tx - sx) * (bottom - sy) / (ty - sy)
        if min(x_at_top, x_at_bottom) < box["x"] + box["w"] and max(x_at_top, x_at_bottom) > box["x"]:
            corridors = [MARGIN - 12, W - MARGIN + 12]
            for left, right in zip(sorted(boxes, key=lambda item: item["x"])[:-1],
                                   sorted(boxes, key=lambda item: item["x"])[1:]):
                if left["x"] + left["w"] < right["x"]:
                    corridors.append((left["x"] + left["w"] + right["x"]) / 2)
            corridor = min(corridors, key=lambda x: abs(sx - x) + abs(tx - x))
            bend_y = ty - 12
            return [line(sx, sy, corridor, sy, target["color"]),
                    line(corridor, sy, corridor, bend_y, target["color"]),
                    line(corridor, bend_y, tx, bend_y, target["color"]),
                    line(tx, bend_y, tx, ty, target["color"])]
    return [line(sx, sy, tx, ty, target["color"])]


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


def _rows(items, top, columns, gap=14, row_gap=95):
    rows = [items[i:i + columns] for i in range(0, len(items), columns)]
    y = top
    for row_number, row in enumerate(rows):
        width = sum(item["w"] for item in row) + gap * (len(row) - 1)
        x = (W - width) / 2
        for item in row:
            item.update(x=x, y=y, row=row_number)
            x += item["w"] + gap
        y += max(item["h"] for item in row) + row_gap
    return rows, y - row_gap if rows else top


def _shown_value(graph, element, stated):
    return next((str(value.get("value", value["name"])) for value in values(graph, element)
                 if stated in (value["id"], value.get("value"))), str(stated))


def _observation_box(obs, graph, color):
    subject = node(graph, obs["subject"])
    title = card_wrap(subject["name"], 18, 308, None, True)
    quote = card_wrap(f'“{obs["quote"]}”', 14, 308)
    location = card_wrap(f'⌂ {anatomy_name(graph, obs["location"])}', 14, 308, None, True)
    rows = len(obs["values"]) * 41 + sum(31 + 17 * len(card_wrap(node(graph, measurement)["name"], 14, 245, None, True))
                                             for measurement in obs["measurements"])
    height = 35 + 9 + len(title) * 21 + 17 + 8 + len(location) * 17 + 17 + 10 + rows + 8 + len(quote) * 18 + (20 if obs.get("confidence") else 0) + 13
    return {"id": obs["observation"], "obs": obs, "color": color, "w": 332, "h": height,
            "title": title, "quote": quote, "location": location}


def _draw_observation(box, graph):
    obs, x, y, w, h, color = (box[key] for key in ("obs", "x", "y", "w", "h", "color"))
    subject = node(graph, obs["subject"])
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
    result.append(txt(x + 12, yy, obs["location"], 14, MUTED, mono=True)); yy += 27
    for element, stated in obs["values"].items():
        result.append(f'<rect x="{x + 8:.1f}" y="{yy - 15:.1f}" width="{w - 16:.1f}" height="38" rx="4" fill="{ACCENT["DataElement"][2]}"/>')
        result.append(txt(x + 14, yy, node(graph, element)["name"], 14, ACCENT["DataElement"][1], weight="600"))
        result.append(txt(x + w - 14, yy, _shown_value(graph, element, stated), 14, ACCENT["DataElement"][1], anchor="end", weight="700"))
        result.append(txt(x + 14, yy + 17, element, 14, MUTED, mono=True)); yy += 41
    for measurement, stated in obs["measurements"].items():
        label_lines = card_wrap(node(graph, measurement)["name"], 14, 245, None, True)
        row_height = 31 + 17 * len(label_lines)
        result.append(f'<rect x="{x + 8:.1f}" y="{yy - 15:.1f}" width="{w - 16:.1f}" height="{row_height - 3:.1f}" rx="4" fill="{ACCENT["Measurement"][2]}"/>')
        result.append(txt(x + w - 14, yy, f'{stated["value"]} {stated["unit"]}', 14, ACCENT["Measurement"][1], anchor="end", weight="700"))
        for label_line in label_lines:
            result.append(txt(x + 14, yy, label_line, 14, ACCENT["Measurement"][1], weight="600")); yy += 17
        result.append(txt(x + 14, yy, measurement, 14, MUTED, mono=True)); yy += row_height - 17 * len(label_lines)
    yy += 8
    for line_value in box["quote"]:
        result.append(txt(x + 12, yy, line_value, 14, MUTED, italic=True)); yy += 18
    if obs.get("confidence"):
        result.append(txt(x + 12, yy + 2, f'confidence: {obs["confidence"]}', 14, color, weight="700"))
    result.append("</g>")
    return "".join(result)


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
    name_lines = card_wrap(name, 14, width - 22, None, True)
    lines = []
    if with_scope:
        definition = effective(graph, ident)
        for edge in definition["scope"][:1]:
            scope = anatomy_name(graph, edge["to"])
            parent = node(graph, edge["inherited_from"]) if edge.get("inherited_from") else None
            label = f'scope: {scope}' + (f' · from {parent["name"]}' if parent else "")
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


def render(report, context_ids, observations, relations, graph, title=None):
    body, guides = [], []
    report_fs, char_w, line_h = 16, 9.76, 38
    report_lines = _report_lines(report["text"], 98)
    y = 36
    if title:
        body.append(txt(32, y, title, 20, INK, weight="700")); y += 38
    body.append(txt(32, y, "PATIENT CONTEXT", 14, INK, weight="700"))
    text_y = y + 34
    for line_number, (start, end, content) in enumerate(report_lines):
        ty = text_y + line_number * line_h
        body.append(txt(65, ty, content, report_fs, INK, mono=True))
        for i, obs in enumerate(observations):
            left, right = max(start, obs["span"][0]), min(end, obs["span"][1])
            if left < right:
                x1, x2 = 65 + (left - start) * char_w, 65 + (right - start) * char_w
                color = PALETTE[i % len(PALETTE)]
                body.append(line(x1, ty + 5, x2, ty + 5, color, 3))
                body.append(txt((x1 + x2) / 2, ty + 21, obs["observation"], 14, color, anchor="middle", weight="700"))
    text_bottom = text_y + (len(report_lines) - 1) * line_h + 23
    boxes = [_observation_box(obs, graph, PALETTE[i % len(PALETTE)]) for i, obs in enumerate(observations)]
    obs_top = text_bottom + 58
    body.append(txt(32, obs_top - 22, "OBSERVATIONS", 14, MUTED, weight="700"))
    rows, obs_bottom = _rows(boxes, obs_top, 3, gap=18, row_gap=90)
    by_id = {box["id"]: box for box in boxes}
    for box in boxes:
        body.append(_draw_observation(box, graph))
    for i, box in enumerate(boxes):
        obs = box["obs"]
        midpoint = sum(obs["span"]) / 2
        line_number = next(j for j, (a, b, _) in enumerate(report_lines) if a <= midpoint <= b)
        sx = 65 + (midpoint - report_lines[line_number][0]) * char_w
        sy = text_y + line_number * line_h + 25
        tx = box["x"] + box["w"] / 2
        if box["row"] == 0:
            points = [(sx, sy), (sx, box["y"] - 12), (tx, box["y"])]
        else:
            gutter = 22 if i % 2 == 0 else 1078
            points = [(sx, sy), (gutter, sy), (gutter, box["y"] - 12), (tx, box["y"])]
        body.append(_poly(points, box["color"], .22, 1))
    for i, rel in enumerate(relations):
        source, target = by_id[rel["from"]], by_id[rel["to"]]
        color = REL_COLOR.get(rel["relation"], MUTED)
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
    same_row_relations = sum(by_id[rel["from"]]["row"] == by_id[rel["to"]]["row"] for rel in relations)
    divider = obs_bottom + max(57, 65 + 23 * (same_row_relations - 1))
    body.append(line(32, divider, 1068, divider, RULE, 1.5))
    body.append(txt(32, divider + 27, "FOUNDATION CONTEXT", 14, INK, weight="700"))
    class_ids = list(dict.fromkeys(obs["subject"] for obs in observations))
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
    class_boxes = [_mini(graph, ident, True) for ident in class_ids]
    class_top = divider + 45
    _rows(class_boxes, class_top, 7, gap=6, row_gap=28)
    class_by_id = {box["id"]: box for box in class_boxes}
    for box in class_boxes:
        body.append(_draw_mini(box))
    for i, source in enumerate(boxes):
        target = class_by_id[source["obs"]["subject"]]
        sx, tx = source["x"] + source["w"] / 2, target["x"] + target["w"] / 2
        sy = source["y"] + source["h"]
        if source["row"] == len(rows) - 1:
            points = [(sx, sy), (sx, class_top - 10), (tx, class_top)]
        else:
            row_bottom = max(box["y"] + box["h"] for box in rows[source["row"]])
            gutter = 22 if i % 2 == 0 else 1078
            points = [(sx, sy), (sx, row_bottom + 10), (gutter, row_bottom + 10),
                      (gutter, class_top - 10), (tx, class_top - 10), (tx, class_top)]
        guides.append(_poly(points, ACCENT[node(graph, source["obs"]["subject"])["node"]][0], .13, 1))
    class_bottom = max((box["y"] + box["h"] for box in class_boxes), default=class_top)
    main_class_bottom = class_bottom
    family = [edge for _, _, edge in graph.edges(data=True)
              if edge.get("edge") in FAMILY_EDGES and edge["from"] in class_by_id and edge["to"] in class_by_id]
    context = [_mini(graph, ident, True) for ident in dict.fromkeys(context_ids + contextual)
               if ident not in class_by_id]
    if context:
        _, context_bottom = _rows(context, class_bottom + 130, 7, gap=12, row_gap=20)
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
        apex = main_class_bottom + 28 + (i % 5) * 21
        props = edge.get("props", {})
        meta = " · ".join(str(props[key]).replace("_", " ") for key in ("typicality", "specificity") if props.get(key))
        kind = node(graph, edge["from"])["node"]
        color = ACCENT.get(kind, ACCENT["Concept"])[0]
        label_t = .18 if edge["edge"] == "SUBTYPE_OF" and source["y"] <= main_class_bottom else .78
        body.append(_arc(x1, y1, x2, y2, apex, edge["edge"], color,
                         f'family-{kind.lower()}', meta, label_t=label_t,
                         label_boxes=family_label_boxes))
    anatomy_top = class_bottom + (92 if family and not context else 58)
    scope_targets = list(dict.fromkeys(edge["to"] for obs in observations for edge in effective(graph, obs["subject"])["scope"]))
    observed = list(dict.fromkeys(obs["location"] for obs in observations))
    steps = {(step["from"], step["to"]): step["relation"] for obs in observations for step in obs["_scope"].get("path", [])}
    anatomy_ids = list(dict.fromkeys(scope_targets + observed + [rid for pair in steps for rid in pair]))
    body.append(txt(32, anatomy_top - 18, "ANATOMY", 14, MUTED, weight="700"))
    body.append(txt(674, anatomy_top - 18, "ELEMENTS AND MEASUREMENTS", 14, MUTED, weight="700"))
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
    for root in roots:
        if root_left > 32 and root_left + widths[root] > 645:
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
    element_ids = list(dict.fromkeys(element for obs in observations for element in obs["values"]))
    measurement_ids = list(dict.fromkeys(measurement for obs in observations for measurement in obs["measurements"]))
    detail_y = anatomy_top
    detail_pos = {}
    for ident in element_ids + measurement_ids:
        item = node(graph, ident)
        kind = item["node"]
        accent, dark, bg = ACCENT[kind]
        if kind == "DataElement":
            value_text = " · ".join(str(value.get("value", value["name"])) for value in values(graph, ident))
            lines = card_wrap(value_text, 14, 375)
        else:
            lines = [f'quantity: {item.get("quantity_kind", "")}',
                     f'units: {", ".join(item.get("permitted_units", []))}',
                     f'method: {item.get("method") or "not otherwise specified"}']
        title_lines = card_wrap(item["name"], 16, 365, None, True)
        height = 54 + 20 * (len(title_lines) - 1) + 18 * len(lines) + 10
        detail_pos[ident] = (674, detail_y)
        body.append(rounded(674, detail_y, 394, height, RULE, bg, 7))
        body.append(f'<rect x="674" y="{detail_y:.1f}" width="4" height="{height:.1f}" rx="2" fill="{accent}"/>')
        for j, title_line in enumerate(title_lines):
            body.append(txt(688, detail_y + 23 + j * 20, title_line, 16, dark, weight="700"))
        title_offset = 20 * (len(title_lines) - 1)
        body.append(txt(688, detail_y + 42 + title_offset, f'{KIND[kind].upper()} · {ident}', 14, MUTED, mono=True))
        for j, line_value in enumerate(lines):
            body.append(txt(688, detail_y + 63 + title_offset + j * 18, line_value, 14, dark))
        detail_y += height + 16
    for source in class_boxes:
        definition = effective(graph, source["id"])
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
                    guides.append(_poly([(sx, sy), (sx, anatomy_top - 12), (tx, anatomy_top - 12),
                                         (tx, ty + 18)], ACCENT["DataElement"][0], .10, 1, "4 3"))
    lower_bottom = max(anatomy_bottom, detail_y)
    footer_y = lower_bottom + 35
    body.append(txt(32, footer_y, "Solid pointers: report observations → definitions. Dashed guides: foundation scope and bindings.", 14, MUTED))
    body.append(txt(32, footer_y + 20, "Sided locations satisfy unsided scope through anatomy; patient relations do not point to foundation relations.", 14, MUTED))
    height = footer_y + 42
    colors = {**REL_COLOR, **{f'family-{kind.lower()}': accent[0] for kind, accent in ACCENT.items()}}
    defs = '<defs>' + ''.join(f'<marker id="arrow-{relation.lower()}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,4 L0,8 Z" fill="{color}"/></marker>' for relation, color in REL_COLOR.items())
    defs += ''.join(f'<marker id="{key}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,4 L0,8 Z" fill="{color}"/></marker>' for key, color in colors.items() if key.startswith('family-')) + '</defs>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height:.0f}" viewBox="0 0 {W} {height:.0f}" font-family="{FONT}" role="img" aria-label="Two-plane radiology report">'
            f'<rect width="{W}" height="{height:.0f}" fill="#fff"/>' + defs + ''.join(guides) + ''.join(body) + '</svg>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    try:
        graph = load()
        figure = None
        report_path = args.report
        if args.report.name.endswith(".figure.json"):
            figure, report_path = read_figure(args.report)
        report, contexts, observations, relations = read_report(report_path)
        context_ids, findings = validate(report, contexts, observations, relations, graph)
        if figure:
            by_id = {obs["observation"]: obs for obs in observations}
            selected = set(figure["observations"])
            unknown = selected - by_id.keys()
            if unknown:
                raise ReportError(f"figure names unknown observations: {', '.join(sorted(unknown))}")
            observations = [by_id[ident] for ident in figure["observations"]]
            relations = [rel for rel in relations if rel["from"] in selected and rel["to"] in selected]
            context_ids = []
        if args.validate_only:
            print("validated " + str(args.report))
            for finding in findings:
                print(finding)
        else:
            sys.stdout.write(render(report, context_ids, observations, relations, graph,
                                    figure["title"] if figure else None))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"report validation failed: {exc}\n")


if __name__ == "__main__":
    main()
