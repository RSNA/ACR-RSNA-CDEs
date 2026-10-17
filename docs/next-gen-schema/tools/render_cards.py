#!/usr/bin/env python3
"""The mat and the tree, drawn from the merged graph (the reviewer's definition graph plus our
additions, loaded by foundation.py as a NetworkX graph and queried through its functions). The display grammar is 09-mat-and-tree.md.

  render_cards.py VIEW.json > out.svg        VIEW is {"kind": "mat"|"tree", "hub": "<id>", "title": "..."}
  render_cards.py mat  FC-000007 > out.svg   a mat on any hub: a class, an element, a measurement, an anatomic location
  render_cards.py tree GR-900001 > out.svg   the SUBTYPE_OF outline under a root

The MAT is one context object drawn in full. On a class (finding, diagnosis, grouping) that is the
title with any defining value as a badge, the effective scope with its strength and any refinement
rule, the text, the effective elements and measurements, the relationship containers, the codes, and
the stat row. Inherited elements, measurements, scope, and context carry a "from <parent>" marker
(D36); nothing is copied onto the subtype's own edges. On an element, a measurement, or an anatomic
location, the mat shows what that hub is and what uses it. Everything one hop away is a mini-card
(name, kind, id) inside a container labelled with the relationship read from the hub's side. An edge
with typicality, specificity, or a minimum count draws as a dotted edge box with those values riding
the bottom border. No wires.

The TREE is the SUBTYPE_OF outline under a root: one mini-card per row, indented by subsumption, a
subtype's defining value in gray after its name, nothing else drawn.

Hover: every mini-card has a detail card revealed by CSS (`:has()`), so the SVG works alone in a
browser and inline in HTML. Deterministic output; byte-checked by the bundle checker.
"""
import json, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import requires  # noqa: E402
requires.networkx()
import foundation  # noqa: E402

ACCENT = {"FindingClass": ("#2563eb", "#1e3a8a", "#eff6ff"), "Diagnosis": ("#7c3aed", "#4c1d95", "#f5f3ff"),
          "Grouping": ("#64748b", "#334155", "#f8fafc"), "DataElement": ("#16a34a", "#14532d", "#f0fdf4"),
          "Value": ("#65a30d", "#365314", "#f7fee7"), "Measurement": ("#0d9488", "#134e4a", "#f0fdfa"),
          "AnatomicLocation": ("#d97706", "#78350f", "#fffbeb"), "AnatomicRefinementRule": ("#d97706", "#78350f", "#fffbeb"),
          "AssessmentScheme": ("#e11d48", "#881337", "#fff1f2"), "Etiology": ("#94a3b8", "#475569", "#f8fafc"),
          "Modality": ("#94a3b8", "#475569", "#f8fafc"), "Subspecialty": ("#94a3b8", "#475569", "#f8fafc"),
          "Concept": ("#94a3b8", "#475569", "#f8fafc"), "RelationshipType": ("#94a3b8", "#475569", "#f8fafc")}
KIND = {"FindingClass": "FINDING", "Diagnosis": "DIAGNOSIS", "Grouping": "GROUPING", "DataElement": "ELEMENT",
        "Value": "VALUE", "Measurement": "MEASUREMENT", "AnatomicLocation": "ANATOMY",
        "AnatomicRefinementRule": "REFINEMENT RULE", "AssessmentScheme": "ASSESSMENT", "Etiology": "ETIOLOGY",
        "Modality": "MODALITY", "Subspecialty": "SUBSPECIALTY", "Concept": "CONCEPT", "RelationshipType": "RELATIONSHIP"}
CLASS_TYPES = {"FindingClass", "Diagnosis", "Grouping"}
INK, MUTED, RULE, SOFT, GRAY = "#1f2937", "#64748b", "#cbd5e1", "#f8fafc", "#94a3b8"
OURS = "#b45309"                       # the "proposed to the reviewer" tag
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, monospace"
W, PAD, GAP = 1100, 14, 8
FS, FS_S, FS_T = 15, 12.5, 24          # body, small, title
FS_XS = 12                             # floor: ids, container labels, edge-box props (>= 11 px rendered on the site)
MINI_H, MINI_COLS = 50, 3
# (label, edge, direction): "out" lists targets of edges leaving the hub, "in" sources of edges reaching it
CONTAINERS = [("A KIND OF", "SUBTYPE_OF", "out"), ("KINDS OF", "SUBTYPE_OF", "in"),
              ("HAS COMPONENT", "HAS_COMPONENT", "out"), ("COMPONENT OF", "COMPONENT_OF", "out"),
              ("MANIFESTS AS", "MAY_MANIFEST_AS", "out"), ("MAY REPRESENT", "MAY_MANIFEST_AS", "in"),
              ("MAY BE CAUSED BY", "MAY_CAUSE", "in"), ("MAY CAUSE", "MAY_CAUSE", "out"),
              ("PROGRESSES TO", "MAY_PROGRESS_TO", "out"), ("PROGRESSES FROM", "MAY_PROGRESS_TO", "in"),
              ("OCCURS WITH", "OCCURS_WITH", "both"), ("ASSESSED BY", "ASSESSED_BY", "out"), ("ASSESSES", "ASSESSED_BY", "in")]
CONTEXT = ["MODALITY", "REGION", "SUBSPECIALTY", "SEX", "AGE", "COURSE", "ETIOLOGY"]
DIRECT_CONTEXT = {"SEX": "SEX", "AGE": "AGE_APPLICABILITY", "COURSE": "TIME_COURSE"}   # the loader's effective definition does not carry these
PROP_WORDS = {"very_frequent": "very frequent", "highly_suggestive": "highly suggestive", "very_rare": "very rare"}
MATCH_WORDS = {"closeMatch": " (close)", "narrowMatch": " (narrower)", "broadMatch": " (broader)", "relatedMatch": " (related)"}
OVERLAY_NEIGHBOURS = [("UNSIDED", "unsidedRef"), ("LEFT", "leftRef"), ("RIGHT", "rightRef"),
                      ("PART OF", "partOfRef"), ("CONTAINED BY", "containedByRef")]


def esc(s): return html.escape(str(s), quote=True)
def tw(s, fs, bold=False): return len(str(s)) * fs * (0.58 if bold else 0.53)


def txt(x, y, s, fs: float = FS, fill=INK, anchor="start", weight=None, mono=False, italic=False):
    a = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-size="{fs}"', f'fill="{fill}"']
    if anchor != "start": a.append(f'text-anchor="{anchor}"')
    if weight: a.append(f'font-weight="{weight}"')
    if mono: a.append(f'font-family="{MONO}"')
    if italic: a.append('font-style="italic"')
    return f'<text {" ".join(a)}>{esc(s)}</text>'


def wrap(s, fs, max_w, max_lines=None, bold=False):
    words, lines, cur = str(s).split(), [], ""
    for w in words:
        if cur and tw(cur + " " + w, fs, bold) > max_w:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]; lines[-1] = lines[-1].rstrip(" .,;") + " …"
    return lines


def words(v): return PROP_WORDS.get(v, str(v).replace("_", " "))


def lookup(graph, nid):
    """A node of the merged graph, or, for anatomy the graph only references, a card-shaped record from the overlay."""
    node = foundation.node(graph, nid)
    if node is None and isinstance(nid, str) and nid.startswith("RID"):
        rec = graph.graph["anatomy"].by_id.get(nid)
        if rec is not None:
            node = {"node": "AnatomicLocation", "id": nid, "name": rec.get("description", nid),
                    "definition": rec.get("definition", ""), "synonyms": [{"term": t} for t in rec.get("synonyms", [])[:4]]}
    return node


class Cards:
    def __init__(self, graph):
        self.g = graph                 # the NetworkX graph from foundation.load()
        self._eff = {}

    def node(self, nid): return lookup(self.g, nid)
    def known(self, nid): return lookup(self.g, nid) is not None

    # ---- graph queries -----------------------------------------------------------
    def name(self, nid): return (self.node(nid) or {}).get("name", nid)
    def type(self, nid): return (self.node(nid) or {}).get("node", "Concept")
    def kind(self, nid): return KIND.get(self.type(nid), "NODE")
    def is_class(self, nid): return self.type(nid) in CLASS_TYPES

    def status(self, obj):
        return obj.get("status") or (obj.get("props") or {}).get("status")

    def effective(self, nid):
        if nid not in self._eff:
            self._eff[nid] = foundation.effective(self.g, nid) if self.is_class(nid) else None
        return self._eff[nid]

    def lineage(self, nid):
        """The class and its ancestors, nearest first."""
        return list(reversed(foundation.lineage(self.g, nid))) if self.is_class(nid) else [nid]

    def children(self, nid):
        return sorted((e["from"] for e in foundation.in_(self.g, nid, "SUBTYPE_OF") if self.known(e["from"])),
                      key=lambda c: self.name(c).lower())

    def scope(self, nid):
        """Effective scope as ([(target, props)], None); inherited items keep `inherited_from` in props."""
        eff = self.effective(nid)
        es = eff["scope"] if eff else foundation.out(self.g, nid, "SCOPED_TO")
        return [(e["to"], dict(e.get("props", {}), inherited_from=e.get("inherited_from"))) for e in es], None

    def values(self, eid):
        return foundation.values(self.g, eid) if self.type(eid) == "DataElement" else []

    def element_of(self, vid):
        owners = foundation.in_(self.g, vid, "HAS_VALUE")
        return owners[0]["from"] if owners else None

    def context(self, nid):
        """{label: [(text, inherited_from)]} for the stat row."""
        eff = self.effective(nid)
        out = {k: [] for k in CONTEXT}
        if eff:
            for label, bucket in (("MODALITY", "modalities"), ("SUBSPECIALTY", "subspecialty"), ("ETIOLOGY", "etiology")):
                out[label] = [(self.concept_str(e["to"]), e.get("inherited_from")) for e in eff[bucket]]
            regions = []
            for target, p in sorted(self.scope(nid)[0], key=lambda t: t[1].get("inherited_from") is not None):
                reg = self.g.graph["anatomy"].region(target) if target.startswith("RID") else None
                if reg and (reg.lower() + " (derived)") not in [r for r, _ in regions]:
                    regions.append((reg.lower() + " (derived)", p.get("inherited_from")))
            out["REGION"] = regions
            for label, edge in DIRECT_CONTEXT.items():
                for src in self.lineage(nid):
                    es = foundation.out(self.g, src, edge)
                    if es:
                        out[label] = [(self.concept_str(e["to"]), src if src != nid else None) for e in es]
                        break
        else:
            out["MODALITY"] = [(self.concept_str(e["to"]), None) for e in foundation.out(self.g, nid, "SEEN_ON")]
        return out

    def mappings(self, nid):
        return [(b["system"], b["code"], b.get("source_label", ""), b.get("match", "exactMatch"))
                for b in (self.node(nid) or {}).get("bindings", [])]

    def code_str(self, system, code, display, match="exactMatch"):
        s = f'{code} “{display}”' if display else code
        s = {"RADLEX": "RadLex ", "SNOMEDCT": "SNOMED CT ", "LOINC": "LOINC "}.get(system, system + " ") + s
        return s + MATCH_WORDS.get(match, "")

    def concept_str(self, cid):
        c = self.node(cid)
        if not c: return cid
        if c["node"] == "Modality":
            return c["name"]
        if c["node"] == "Subspecialty" and c.get("definition"):
            return f'{c["definition"]} {cid}'
        return f'{c["name"]} {cid}'

    def anatomy_lines(self, nid):
        """The effective scope as lines: (text, inherited_from)."""
        out = []
        for loc, p in self.scope(nid)[0]:
            bits = [b for b in (p.get("strength"), p.get("kind")) if b]
            out.append((f'⌂ {loc} “{self.name(loc)}”' + (" · " + " · ".join(bits) if bits else ""), p.get("inherited_from")))
        eff = self.effective(nid)
        for e in (eff or {}).get("refinement_rules", []):
            rule = self.node(e["to"]) or {}
            tc = rule.get("target_constraint") or {}
            if tc.get("root"):
                root = tc["root"]
                incl = "root included" if tc.get("include_root") else "root excluded"
                what = "descendants of" if tc.get("include_descendants") else "the root"
                out.append((f'   refined to {what} {root} “{self.name(root)}” ({incl}) · rule {e["to"]}', e.get("inherited_from")))
        return out

    def constraints(self, nid):
        """Value constraints as badge strings: 'attenuation = part-solid (defining)'."""
        out = []
        for e in (self.effective(nid) or {}).get("value_constraints", []):
            el = self.element_of(e["to"])
            p = e.get("props", {})
            out.append((f'{self.name(el) if el else p.get("element", "?")} = {self.name(e["to"])} '
                        f'({"defining" if p.get("defining") else "fixed"})', e.get("inherited_from")))
        return out

    def fixed_elements(self, nid):
        return {self.element_of(e["to"]) for e in (self.effective(nid) or {}).get("value_constraints", [])}

    def defining_suffix(self, nid):
        vals = [self.name(e["to"]) for e in foundation.out(self.g, nid, "HAS_VALUE_CONSTRAINT") if e.get("props", {}).get("defining")]
        return " · ".join(vals)

    def container_rows(self, hub):
        """[(label, [(other_id, edge)])] in fixed order, empty ones dropped; direct edges only."""
        rows = []
        for label, etype, direction in CONTAINERS:
            items = []
            if direction in ("out", "both"):
                items += [(e["to"], e) for e in foundation.out(self.g, hub, etype) if self.known(e["to"])]
            if direction in ("in", "both"):
                items += [(e["from"], e) for e in foundation.in_(self.g, hub, etype) if self.known(e["from"])]
            items = sorted({o: e for o, e in items}.items(), key=lambda t: self.name(t[0]).lower())
            if items: rows.append((label, items))
        return rows

    def hub_rows(self, hub):
        """Containers for element, measurement, anatomy, and other non-class hubs."""
        t = self.type(hub)
        rows = []

        def add(label, items):
            items = sorted({o: e for o, e in items if self.known(o)}.items(), key=lambda t_: self.name(t_[0]).lower())
            if items: rows.append((label, items))

        if t == "DataElement":
            add("BOUND BY", [(e["from"], e) for e in foundation.in_(self.g, hub, "HAS_DATA_ELEMENT")])
            fixed = [(e["from"], e) for v in self.values(hub) for e in foundation.in_(self.g, v["id"], "HAS_VALUE_CONSTRAINT")]
            add("FIXED BY", fixed)
        elif t == "Measurement":
            parents = [e["to"] for e in foundation.out(self.g, hub, "SUBTYPE_OF")]
            add("A KIND OF", [(e["to"], e) for e in foundation.out(self.g, hub, "SUBTYPE_OF")])
            add("KINDS OF", [(e["from"], e) for e in foundation.in_(self.g, hub, "SUBTYPE_OF")])
            add("SIBLINGS", [(e["from"], e) for p in parents for e in foundation.in_(self.g, p, "SUBTYPE_OF") if e["from"] != hub])
            add("BOUND BY", [(e["from"], e) for e in foundation.in_(self.g, hub, "HAS_MEASUREMENT")])
            add("RECOMMENDED BY", [(e["from"], e) for e in foundation.edges(self.g, "HAS_MEASUREMENT")
                                   if e.get("props", {}).get("recommended") == hub])
            add("INTERPRETED BY", [(e["from"], e) for e in foundation.in_(self.g, hub, "INTERPRETED_FROM")])
            add("HAS MEASUREMENT COMPONENT", [(e["to"], e) for e in foundation.out(self.g, hub, "HAS_MEASUREMENT_COMPONENT")])
            add("DERIVED FROM", [(e["to"], e) for e in foundation.out(self.g, hub, "DERIVED_FROM_MEASUREMENT")])
        elif t == "AnatomicLocation":
            scoped = [(e["from"], e) for e in foundation.in_(self.g, hub, "SCOPED_TO")]
            for label, types in (("FINDINGS SCOPED HERE", {"FindingClass"}), ("DIAGNOSES SCOPED HERE", {"Diagnosis"}),
                                 ("GROUPINGS SCOPED HERE", {"Grouping"}), ("ELEMENTS SCOPED HERE", {"DataElement"}),
                                 ("MEASUREMENTS SCOPED HERE", {"Measurement"})):
                add(label, [(o, e) for o, e in scoped if self.type(o) in types])
            rec = self.g.graph["anatomy"].by_id.get(hub, {})
            for label, field in OVERLAY_NEIGHBOURS:
                ref = rec.get(field)
                if isinstance(ref, dict) and ref.get("id") and ref["id"] != hub:
                    add(label, [(ref["id"], {"edge": field, "props": {}})])
        else:
            by_edge = {}
            for e in foundation.in_(self.g, hub):
                by_edge.setdefault(e["edge"], []).append((e["from"], e))
            for etype in sorted(by_edge):
                add(etype.replace("_", " ") + " (FROM)", by_edge[etype])
        return rows

    # ---- drawing primitives -------------------------------------------------------
    def mini(self, nid, x, y, w, h=MINI_H, suffix=""):
        node = self.node(nid) or {"node": "Concept"}
        a, dark, bg = ACCENT.get(node["node"], ACCENT["Concept"])
        name = self.name(nid)
        fs = min(15, (w - 24) / (len(name + suffix) * 0.58)) if name else 15
        out = (f'<g class="mini" id="m-{esc(nid)}" data-node="{esc(nid)}">'
               f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="6" fill="{bg}" stroke="{RULE}"/>'
               f'<rect x="{x:.1f}" y="{y:.1f}" width="4" height="{h}" rx="2" fill="{a}"/>'
               + txt(x + 12, y + 22, name, fs, dark, weight="600"))
        if suffix:
            out += txt(x + 18 + tw(name, fs, True), y + 22, suffix, fs, GRAY)
        return out + txt(x + 12, y + 40, f'{self.kind(nid)} · {nid}', FS_XS, MUTED, mono=True) + "</g>"

    def connections(self, nid, hub=None):
        conns = []
        for label, etype, direction in CONTAINERS:
            for e in (foundation.out(self.g, nid, etype) if direction in ("out", "both") else []):
                if e["to"] != hub and self.known(e["to"]): conns.append((label.lower(), e["to"], e))
            for e in (foundation.in_(self.g, nid, etype) if direction in ("in", "both") else []):
                if e["from"] != hub and self.known(e["from"]): conns.append((label.lower(), e["from"], e))
        return conns

    def detail(self, nid, x, y, w=480, hub=None):
        """The hover card: a fuller mini-card, not the whole mat."""
        node = self.node(nid) or {"node": "Concept", "name": nid}
        a, dark, bg = ACCENT.get(node["node"], ACCENT["Concept"])
        lines = []   # (text, fs, fill)
        if self.status(node): lines.append((f'ours · {self.status(node).replace("-", " ")}', FS_XS, OURS))
        for ln in wrap(node.get("definition", ""), FS_S, w - 24, 4): lines.append((ln, FS_S, INK))
        for s, frm in self.anatomy_lines(nid)[:2]:
            lines.append((s + (f'  (from {self.name(frm)})' if frm else ""), FS_S, "#78350f"))
        syn = node.get("synonyms") or []
        if syn: lines.append(("synonyms: " + " · ".join(s["term"] for s in syn), FS_XS, MUTED))
        eff = self.effective(nid)
        if eff:
            names = [self.name(e["to"]) for e in eff["elements"]] + [self.name(e["to"]) for e in eff["measurements"]]
            if names:
                lines.extend((ln, FS_XS, "#14532d") for ln in wrap("attributes: " + " · ".join(names), FS_XS, w - 24, 2))
        elif node["node"] == "Measurement":
            lines.append((f'{node.get("quantity_kind", "")} · {", ".join(node.get("permitted_units", []))} · {node.get("method", "")}'[:90], FS_XS, "#134e4a"))
        conns = self.connections(nid, hub)
        for label, other, e in conns[:6]:
            extra = self.edge_line(e)
            st = self.status(e)
            lines.append((f'{label}  {self.name(other)}' + (f'  · {extra}' if extra else "") + (f'  · {st.replace("-", " ")}' if st else ""), FS_XS, "#4c1d95"))
        if len(conns) > 6: lines.append((f'… {len(conns) - 6} more', FS_XS, MUTED))
        for m in self.mappings(nid)[:3]: lines.append((self.code_str(*m), FS_XS, MUTED))
        if eff:
            ctx = self.context(nid)
            stats = " · ".join(f'{label.lower()} {", ".join(t for t, _ in items)}' for label, items in ctx.items() if items)
            if stats: lines.extend((ln, FS_XS, MUTED) for ln in wrap(stats, FS_XS, w - 24, 2))
        h = 48 + sum(16 if fs >= FS_S else 15 for _, fs, _ in lines) + 6
        idstr = f'{self.kind(nid)} · {nid}'
        nm = node.get("name", nid)
        namefs = min(15, (w - 40 - len(idstr) * 7.2) / (len(nm) * 0.58)) if nm else 15
        out = [f'<g class="detail" id="d-{esc(nid)}" transform="translate({x:.1f},{y:.1f})">',
               f'<rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#ffffff" stroke="{a}" stroke-width="1.2"/>',
               f'<rect x="0" y="0" width="{w}" height="36" rx="8" fill="{bg}"/><rect x="0" y="26" width="{w}" height="10" fill="{bg}"/>',
               txt(12, 24, nm, namefs, dark, weight="700"), txt(w - 12, 24, idstr, FS_XS, MUTED, anchor="end", mono=True)]
        yy = 52
        for s, fs, fill in lines:
            out.append(txt(12, yy, s, fs, fill)); yy += 16 if fs >= FS_S else 15
        out.append("</g>")
        return "".join(out)

    def edge_line(self, e):
        p = e.get("props", {})
        bits = [words(p[k]) for k in ("typicality", "specificity") if k in p]
        if p.get("min_count"): bits.append(f'at least {p["min_count"]}')
        if p.get("narrow"): bits.append("narrowed")
        return " · ".join(bits)

    # ---- mat sections ----------------------------------------------------------------
    def title_band(self, hub, body):
        node = self.node(hub)
        a, dark, bg = ACCENT.get(node["node"], ACCENT["Concept"])
        badges = self.constraints(hub) if self.is_class(hub) else []
        st = self.status(node)
        h = 56 + (22 if badges or st else 0)
        body.append(f'<rect x="0" y="0" width="{W}" height="{h}" fill="{bg}"/><rect x="0" y="0" width="6" height="{h}" fill="{a}"/>'
                    + txt(PAD + 4, 37, node["name"], FS_T, dark, weight="700")
                    + txt(W - PAD, 36, f'{self.kind(hub)} · {hub}', FS_S, MUTED, anchor="end", mono=True))
        x = PAD + 4
        for s, frm in badges:
            s = s + (f'  from {self.name(frm)}' if frm else "")
            bw = tw(s, FS_S) + 16
            body.append(f'<rect x="{x:.1f}" y="52" width="{bw:.1f}" height="20" rx="10" fill="#ffffff" stroke="{a}"/>'
                        + txt(x + 8, 66, s, FS_S, dark, weight="600"))
            x += bw + 8
        if st:
            body.append(txt(W - PAD, 66, "ours · " + st.replace("-", " "), FS_XS, OURS, anchor="end", weight="700"))
        return h

    def text_block(self, node, y, body):
        iw = W - 2 * PAD
        y += 10
        for ln in wrap(node.get("definition", ""), FS, iw - 8):
            y += 19; body.append(txt(PAD + 4, y, ln, FS, INK))
        syn = node.get("synonyms") or []
        if syn:
            y += 17; body.append(txt(PAD + 4, y, "synonyms: " + " · ".join(s["term"] + (f' ({s["type"]})' if s.get("type") not in (None, "synonym") else "") for s in syn), FS_S, MUTED))
        for key in ("criterion", "note"):
            if node.get(key):
                for ln in wrap(f'{key}: {node[key]}', FS_S, iw - 8, 2):
                    y += 16; body.append(txt(PAD + 4, y, ln, FS_S, MUTED, italic=True))
        return y + 12

    def table(self, y, body, title, header, rows):
        """rows: [(cells, sublines)] where cells are four strings and sublines gray lines under column 3."""
        cols = [PAD + 4, PAD + 300, PAD + 410, PAD + 560]
        body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>')
        y += 21; body.append(txt(PAD + 4, y, title, FS_XS, MUTED, weight="700"))
        y += 18
        for h_, cx in zip(header, cols): body.append(txt(cx, y, h_, FS_XS, GRAY, weight="600"))
        y += 4
        for (name, marker, ident, kind, value), subs in rows:
            y += 22
            body.append(f'<line x1="{PAD}" y1="{y - 15}" x2="{W - PAD}" y2="{y - 15}" stroke="{SOFT}"/>')
            namelines = wrap(name, 14, cols[1] - cols[0] - 14, 2, bold=True)
            for j, nl in enumerate(namelines): body.append(txt(cols[0], y + 16 * j, nl, 14, INK, weight="600"))
            if marker: body.append(txt(cols[0], y + 16 * len(namelines), marker, FS_XS, GRAY, italic=True))
            body.append(txt(cols[1], y, ident, FS_XS, MUTED, mono=True))
            body.append(txt(cols[2], y, kind, 14, MUTED))
            vlines = wrap(value, 14, W - PAD - cols[3], 2)
            for j, vl in enumerate(vlines): body.append(txt(cols[3], y + 16 * j, vl, 14, INK))
            y += 16 * (max(len(namelines) + (1 if marker else 0), len(vlines)) - 1)
            for s in subs:
                y += 16; body.append(txt(cols[3], y, s, FS_XS, GRAY))
        return y + 14

    def element_rows(self, hub):
        eff = self.effective(hub)
        fixed = self.fixed_elements(hub)
        rows = []
        for e in eff["elements"]:
            eid, p = e["to"], e.get("props", {})
            if eid in fixed: continue            # a fixed element is not offered as a choice (her rule); its badge is in the title
            el = self.node(eid)
            vals = self.values(eid)
            if p.get("narrow"):
                keep = set(p["narrow"])
                vals = [v for v in vals if v["id"] in keep]
            names = [v["name"] for v in vals]
            value = " · ".join(names[:5]) + (" · …" if len(names) > 5 else "")
            subs = []
            if p.get("narrow"):
                subs.append("narrowed" + (f' ({p["narrow_strength"]})' if p.get("narrow_strength") else "") + " from " + str(len(self.values(eid))) + " values")
            if p.get("modality"): subs.append("on " + ", ".join(p["modality"]) + " only")
            subs += [self.code_str(*m) for m in self.mappings(eid)[:2]]
            marker = f'from {self.name(e["inherited_from"])}' if e.get("inherited_from") else ""
            rows.append(((el["name"], marker, eid, el.get("select_cardinality", "") + "-select", value), subs))
        return rows

    def measurement_rows(self, hub):
        rows = []
        for e in self.effective(hub)["measurements"]:
            m = self.node(e["to"])
            subs = []
            rec = e.get("props", {}).get("recommended")
            if rec: subs.append(f'recommended: {self.name(rec)} {rec}')
            marker = f'from {self.name(e["inherited_from"])}' if e.get("inherited_from") else ""
            rows.append(((m["name"], marker, e["to"], m.get("quantity_kind", ""), ", ".join(m.get("permitted_units", [])) + " · " + (m.get("method") or "not otherwise specified")), subs))
        return rows

    def containers(self, rows, y, body, details, hub):
        iw = W - 2 * PAD
        if rows:
            body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>')
            y += 6
        colw = (iw - 2 * GAP) / MINI_COLS
        for label, items in rows:
            has_props = any(self.edge_line(e) for _, e in items)
            tile_h = MINI_H + (24 if has_props else 0)
            nrows = (len(items) + MINI_COLS - 1) // MINI_COLS
            ch = 26 + nrows * (tile_h + GAP) + 4
            y += 6
            body.append(f'<rect x="{PAD}" y="{y}" width="{iw}" height="{ch}" rx="8" fill="{SOFT}" stroke="{RULE}" stroke-dasharray="3 3"/>'
                        + txt(PAD + 10, y + 18, label, FS_XS, MUTED, weight="700"))
            for i, (other, e) in enumerate(items):
                cx = PAD + 8 + (i % MINI_COLS) * (colw + GAP) - 8 * (i % MINI_COLS) / MINI_COLS
                cy = y + 26 + (i // MINI_COLS) * (tile_h + GAP)
                tw_ = colw - 8
                line = self.edge_line(e)
                if has_props:
                    body.append(f'<rect x="{cx:.1f}" y="{cy}" width="{tw_:.1f}" height="{tile_h}" rx="7" fill="none" stroke="{GRAY}" stroke-dasharray="2 3"/>')
                    if line:
                        lw = tw(line, FS_XS) + 10
                        body.append(f'<rect x="{cx + 12:.1f}" y="{cy + tile_h - 9}" width="{lw:.1f}" height="16" fill="#ffffff"/>'
                                    + txt(cx + 17, cy + tile_h + 4, line, FS_XS, MUTED))
                    body.append(self.mini(other, cx + 5, cy + 4, tw_ - 10, MINI_H - 4))
                    details.append(self.detail(other, min(cx, W - 480 - PAD), cy + tile_h + 2, hub=hub))
                else:
                    body.append(self.mini(other, cx, cy, tw_))
                    details.append(self.detail(other, min(cx, W - 480 - PAD), cy + MINI_H + 2, hub=hub))
            y += ch
        return y + 10

    def mappings_line(self, hub, y, body):
        body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>')
        maps = self.mappings(hub)
        s = " · ".join(self.code_str(*m) for m in maps) if maps else "no external codes"
        for ln in wrap(s, FS_S, W - 2 * PAD - 8, 3):
            y += 19; body.append(txt(PAD + 4, y, ln, FS_S, MUTED if maps else GRAY))
        return y + 12

    def stat_row(self, hub, y, body):
        a = ACCENT.get(self.type(hub), ACCENT["Concept"])[0]
        ctx = self.context(hub)
        iw = W - 2 * PAD
        cellw = iw / len(CONTEXT)
        cells, maxl = [], 1
        for label in CONTEXT:
            wrapped, groups = [], {}
            for text, frm in ctx[label] or [("—", None)]:
                groups.setdefault(frm, []).append(text)
            for frm, texts in groups.items():
                wrapped.extend((ln, INK if texts != ["—"] else GRAY) for ln in wrap(" · ".join(texts), FS_S, cellw - 12, 3))
                if frm: wrapped.append((f'from {self.name(frm)}', GRAY))
            cells.append((label, wrapped)); maxl = max(maxl, len(wrapped))
        rh = 26 + 16 * maxl
        body.append(f'<rect x="0" y="{y}" width="{W}" height="{rh}" fill="{SOFT}"/><line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{a}" stroke-width="1.5"/>')
        for i, (label, wrapped) in enumerate(cells):
            cx = PAD + i * cellw
            if i: body.append(f'<line x1="{cx - 6:.1f}" y1="{y + 4}" x2="{cx - 6:.1f}" y2="{y + rh - 4}" stroke="{RULE}"/>')
            body.append(txt(cx, y + 17, label, FS_XS, MUTED, weight="700"))
            for j, (ln, fill) in enumerate(wrapped):
                body.append(txt(cx, y + 35 + 16 * j, ln, FS_S if fill != GRAY or ln == "—" else FS_XS, fill))
        return y + rh

    # ---- the mat --------------------------------------------------------------------
    def mat(self, hub, title=None):
        node = self.node(hub)
        body, details = [], []
        y = self.title_band(hub, body)
        if self.is_class(hub):
            lines = self.anatomy_lines(hub) or [("⌂ —", None)]
            ah = 10 + 18 * len(lines)
            body.append(f'<rect x="0" y="{y}" width="{W}" height="{ah}" fill="#fffbeb"/>')
            for j, (s, frm) in enumerate(lines):
                body.append(txt(PAD + 4, y + 19 + 18 * j, s, FS_S, "#78350f"))
                if frm: body.append(txt(W - PAD, y + 19 + 18 * j, f'from {self.name(frm)}', FS_XS, GRAY, anchor="end", italic=True))
            y += ah
            body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>')
            y = self.text_block(node, y, body)
            els = self.element_rows(hub)
            if els: y = self.table(y, body, "ELEMENTS", ("element", "id", "select", "values"), els)
            ms = self.measurement_rows(hub)
            if ms: y = self.table(y, body, "MEASUREMENTS", ("measurement", "id", "quantity", "units · method"), ms)
            y = self.containers(self.container_rows(hub), y, body, details, hub)
            y = self.mappings_line(hub, y, body)
            y = self.stat_row(hub, y, body)
            aria = f'The {self.kind(hub).lower()} {node["name"]} as a mat: its effective scope, elements, and measurements, and everything one relationship away as cards in labelled containers.'
        else:
            y = self.hub_header(hub, y, body)
            y = self.text_block(node, y, body)
            y = self.hub_table(hub, y, body)
            y = self.containers(self.hub_rows(hub), y, body, details, hub)
            y = self.mappings_line(hub, y, body)
            aria = f'The {self.kind(hub).lower()} {node["name"]} as a mat: what it is, and what uses it.'
        return self.svg(W, y + 2, body, details, aria, title)

    def hub_header(self, hub, y, body):
        """The line under the title for a non-class hub: scope and modalities, or the anatomy's place."""
        node, t = self.node(hub), self.type(hub)
        bits = []
        if t in ("DataElement", "Measurement"):
            for e in foundation.out(self.g, hub, "SCOPED_TO"):
                p = e.get("props", {})
                bits.append(f'⌂ {e["to"]} “{self.name(e["to"])}”' + "".join(f' · {p[k]}' for k in ("strength", "kind") if p.get(k)))
            if not bits: bits.append("⌂ no anatomic scope: usable anywhere")
            mods = [self.concept_str(e["to"]) for e in foundation.out(self.g, hub, "SEEN_ON")]
            if mods: bits.append("seen on " + ", ".join(mods))
        elif t == "AnatomicLocation":
            reg = self.g.graph["anatomy"].region(hub)
            bits.append(f'⌂ {hub}' + (f' · region {reg.lower()}' if reg else "") + ("" if foundation.node(self.g, hub) is not None else " · from the anatomic locations overlay"))
        if not bits: return y
        h = 10 + 18 * len(bits)
        body.append(f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="#fffbeb"/>')
        for j, s in enumerate(bits): body.append(txt(PAD + 4, y + 19 + 18 * j, s, FS_S, "#78350f"))
        y += h
        body.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>')
        return y

    def hub_table(self, hub, y, body):
        node, t = self.node(hub), self.type(hub)
        if t == "DataElement":
            rows = []
            for v in self.values(hub):
                rank = [e.get("props", {}).get("rank") for e in foundation.in_(self.g, v["id"], "HAS_VALUE")]
                rows.append(((v["name"], "", v["id"], f'rank {rank[0]}' if rank and rank[0] is not None else "", (v.get("definition") or "")[:160]),
                             [self.code_str(*m) for m in self.mappings(v["id"])[:1]]))
            return self.table(y, body, f'VALUES · {node.get("select_cardinality", "")}-select', ("value", "id", "order", "definition"), rows)
        if t == "Measurement":
            fam = foundation.measurement_family(self.g, hub)
            rows = [((node["name"], "", hub, node.get("quantity_kind", ""), ", ".join(node.get("permitted_units", [])) + " · " + (node.get("method") or "not otherwise specified")),
                     [f'family top: {fam["top"]["name"]} {fam["top"]["id"]}' if fam["top"]["id"] != hub else f'top of a family of {len(fam["members"])}'])]
            return self.table(y, body, "MEASUREMENT", ("measurement", "id", "quantity", "units · method"), rows)
        return y

    # ---- the tree -------------------------------------------------------------------
    def tree(self, root, title=None):
        rows, seen = [], set()
        def walk(nid, depth):
            if nid in seen: return
            seen.add(nid); rows.append((nid, depth))
            for c in self.children(nid): walk(c, depth + 1)
        walk(root, 0)
        body, details = [], []
        RH, IND = MINI_H + 16, 22        # row height = card + 16 px of clearance for the site layer's relationship labels
        y = 8
        body.append(txt(PAD, y + 14, f'{self.name(root)} · is-a outline · {len(rows)} nodes', FS_S, MUTED, weight="700"))
        y += 26
        tops = {}
        for nid, depth in rows:
            x = PAD + depth * IND
            w = W - PAD - x
            cy = y + (RH - MINI_H) / 2
            body.append(self.mini(nid, x, cy, w, MINI_H, self.defining_suffix(nid)))
            tops[nid] = (x, cy)
            details.append(self.detail(nid, min(x, W - 480 - PAD), cy + MINI_H + 2))
            y += RH
        guides = []
        for nid, depth in rows:
            kids = [c for c in self.children(nid) if c in tops]
            if not kids: continue
            px, py = tops[nid]
            lx = px + 8
            last = tops[kids[-1]]
            guides.append(f'<path d="M{lx},{py + MINI_H} L{lx},{last[1] + MINI_H / 2}" fill="none" stroke="{RULE}" stroke-width="1"/>')
            for c in kids:
                cx, cy = tops[c]
                guides.append(f'<path d="M{lx},{cy + MINI_H / 2} L{cx},{cy + MINI_H / 2}" fill="none" stroke="{RULE}" stroke-width="1"/>')
        return self.svg(W, y + 8, guides + body, details, f'The is-a outline of {self.name(root)}: one mini-card per row, indented by subsumption.', title)

    def svg(self, w, h, body, details, aria, title=None):
        ids = [d.split('id="d-', 1)[1].split('"', 1)[0] for d in details]
        css = (".detail{display:none;pointer-events:none}.mini{cursor:default}"
               + "".join(f'svg:has(#m-{i}:hover) #d-{i}{{display:inline}}' for i in ids))
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:.0f}" font-family="{FONT}" role="img" aria-label="{esc(aria)}">',
               f'<style>{css}</style>', f'<rect width="{w}" height="{h:.0f}" fill="#ffffff"/>',
               f'<rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5:.0f}" rx="10" fill="none" stroke="{RULE}" stroke-width="1.5"/>']
        out.extend(body)
        out.append('<g class="details">' + "".join(details) + "</g>")
        out.append("</svg>")
        return "".join(out) + "\n"


def render_view(graph, view):
    c = Cards(graph)
    return c.mat(view["hub"], view.get("title")) if view.get("kind", "mat") == "mat" else c.tree(view["hub"], view.get("title"))


if __name__ == "__main__":
    g = foundation.load()
    if sys.argv[1] in ("mat", "tree"):
        view = {"kind": sys.argv[1], "hub": sys.argv[2]}
    else:
        view = json.load(open(sys.argv[1], encoding="utf-8"))
    sys.stdout.write(render_view(g, view))
