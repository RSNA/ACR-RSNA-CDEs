# /// script
# dependencies = ["networkx>=3.4,<4"]
# ///
"""Load the foundation and additions into a NetworkX MultiDiGraph.

Requires NetworkX 3. Run with ``uv run --with networkx`` if it is not installed.
Source JSON fields remain node and edge attributes.
"""

from __future__ import annotations

import argparse
import copy
import json
from collections import Counter
from pathlib import Path

from requires import networkx as require_networkx

require_networkx()
import networkx as nx

from anatomy_overlay import Anatomy

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "alpha" / "graph" / "definition-graph.json"
ADDITIONS = ROOT / "graph"
CLASS_TYPES = {"FindingClass", "Diagnosis", "Grouping"}
EFFECTIVE_EDGES = {
    "HAS_DATA_ELEMENT": "elements", "HAS_MEASUREMENT": "measurements",
    "SCOPED_TO": "scope", "HAS_ANATOMIC_REFINEMENT_RULE": "refinement_rules",
    "SEEN_ON": "modalities", "IN_SUBSPECIALTY": "subspecialty",
    "ASSESSED_BY": "assessment_schemes", "HAS_COMPONENT": "has_components",
    "COMPONENT_OF": "component_of", "HAS_VALUE_CONSTRAINT": "value_constraints",
    "MAY_MANIFEST_AS": "may_manifest_as", "MAY_CAUSE": "may_cause",
    "OCCURS_WITH": "occurs_with", "MAY_PROGRESS_TO": "may_progress_to",
    "HAS_ETIOLOGY": "etiology", "INTERPRETED_FROM": "interpreted_from",
}


class GraphError(ValueError):
    """Invalid graph data or query."""


def by_type(graph: nx.MultiDiGraph, kind: str) -> list[dict]:
    return [data for _, data in graph.nodes(data=True) if data.get("node") == kind]


def out(graph: nx.MultiDiGraph, ident: str, edge: str | None = None) -> list[dict]:
    if ident not in graph:
        return []
    return [data for _, _, data in graph.out_edges(ident, data=True) if edge is None or data["edge"] == edge]


def in_(graph: nx.MultiDiGraph, ident: str, edge: str | None = None) -> list[dict]:
    if ident not in graph:
        return []
    return [data for _, _, data in graph.in_edges(ident, data=True) if edge is None or data["edge"] == edge]


def edge_by_id(graph: nx.MultiDiGraph, ident: str) -> dict | None:
    location = graph.graph["edge_by_id"].get(ident)
    return graph.edges[location] if location else None


def _add_node(graph: nx.MultiDiGraph, item: dict, origin: str) -> None:
    ident = item.get("id")
    if not ident or not item.get("node") or item["node"] == "Edge":
        raise GraphError(f"{origin}: invalid node")
    if ident in graph and not graph.nodes[ident].get("_placeholder"):
        raise GraphError(f"{origin}: duplicate node id {ident}")
    if ident in graph.graph["edge_by_id"]:
        raise GraphError(f"{origin}: node id overlaps edge id {ident}")
    graph.add_node(ident, **item)
    graph.nodes[ident].pop("_placeholder", None)
    if item["node"] == "RelationshipType":
        graph.graph["relationships"][ident] = graph.nodes[ident]


def _add_edge(graph: nx.MultiDiGraph, item: dict, origin: str) -> None:
    if item.get("node") != "Edge" or not all(item.get(k) for k in ("id", "edge", "from", "to")):
        raise GraphError(f"{origin}: invalid edge shape")
    ident = item["id"]
    if ident in graph or ident in graph.graph["edge_by_id"]:
        raise GraphError(f"{origin}: duplicate edge id {ident}")
    for endpoint in (item["from"], item["to"]):
        if endpoint not in graph:
            graph.add_node(endpoint, _placeholder=True)
    graph.add_edge(item["from"], item["to"], key=ident, **item)
    graph.graph["edge_by_id"][ident] = (item["from"], item["to"], ident)


def _endpoint_type(graph: nx.MultiDiGraph, ident: str) -> str | None:
    if ident in graph and not graph.nodes[ident].get("_placeholder"):
        return graph.nodes[ident]["node"]
    if ident in graph.graph["edge_by_id"]:
        return "Edge"
    if ident.startswith("RID") and graph.graph["anatomy"].contains(ident):
        return "AnatomicLocation"
    return None


def _taxonomy(graph: nx.MultiDiGraph, kind: str | None = None) -> nx.DiGraph:
    tax = nx.DiGraph()
    for ident, data in graph.nodes(data=True):
        if data.get("node") == kind or (kind is None and data.get("node") in CLASS_TYPES):
            tax.add_node(ident)
    for _, _, data in graph.edges(data=True):
        if data["edge"] == "SUBTYPE_OF" and data["from"] in tax and data["to"] in tax:
            tax.add_edge(data["from"], data["to"])
    return tax


def validate(graph: nx.MultiDiGraph) -> None:
    for rel in by_type(graph, "RelationshipType"):
        if any(key not in rel for key in ("name", "definition", "domain", "range", "inverse", "symmetric", "props")):
            raise GraphError(f"relationship {rel['id']} has missing declaration fields")
        if any(not isinstance(rel[key], list) for key in ("domain", "range", "props")):
            raise GraphError(f"relationship {rel['id']} has invalid declaration lists")
    for _, _, data in graph.edges(data=True):
        rel = graph.graph["relationships"].get(data["edge"])
        if rel is None:
            raise GraphError(f"{data['id']}: undeclared edge type {data['edge']}")
        for key, allowed in (("from", rel["domain"]), ("to", rel["range"])):
            actual = _endpoint_type(graph, data[key])
            if actual not in allowed:
                raise GraphError(f"{data['id']}: {key} {data[key]} has type {actual}, expected {allowed}")
        extra = set(data.get("props", {})) - set(rel["props"])
        if extra:
            raise GraphError(f"{data['id']}: undeclared properties {sorted(extra)}")
    for ident, data in graph.nodes(data=True):
        if data.get("_placeholder") and _endpoint_type(graph, ident) is None:
            raise GraphError(f"unknown endpoint {ident}")
    for kind in ("FindingClass", "Diagnosis", "Grouping", "Measurement"):
        if not nx.is_directed_acyclic_graph(_taxonomy(graph, kind)):
            raise GraphError(f"SUBTYPE_OF cycle among {kind} nodes")


def _lineage(graph: nx.MultiDiGraph, class_id: str) -> list[str]:
    if class_id not in graph or graph.nodes[class_id].get("node") not in CLASS_TYPES:
        raise GraphError(f"not a class: {class_id}")
    tax = _taxonomy(graph)
    family = nx.descendants(tax, class_id) | {class_id}
    return list(reversed(list(nx.topological_sort(tax.subgraph(family)))))


def effective(graph: nx.MultiDiGraph, class_id: str) -> dict[str, list[dict]]:
    buckets: dict[str, dict[tuple, dict]] = {name: {} for name in EFFECTIVE_EDGES.values()}
    for source in _lineage(graph, class_id):
        for edge in out(graph, source):
            bucket = EFFECTIVE_EDGES.get(edge["edge"])
            if bucket is None:
                continue
            item = copy.deepcopy(edge)
            item["inherited_from"] = source if source != class_id else None
            if edge["edge"] == "HAS_VALUE_CONSTRAINT":
                owner = in_(graph, edge["to"], "HAS_VALUE")
                key = (edge["edge"], owner[0]["from"] if owner else edge["props"].get("element", edge["to"]))
            else:
                key = (edge["edge"], edge["to"])
            buckets[bucket][key] = item
    result = {name: list(items.values()) for name, items in buckets.items()}
    for constraint in result["value_constraints"]:
        if constraint.get("props", {}).get("defining"):
            owners = in_(graph, constraint["to"], "HAS_VALUE")
            for element in result["elements"]:
                if owners and element["to"] == owners[0]["from"]:
                    element["fixed_value"] = constraint["to"]
    return result


def values(graph: nx.MultiDiGraph, de_id: str) -> list[dict]:
    if de_id not in graph or graph.nodes[de_id].get("node") != "DataElement":
        raise GraphError(f"not a DataElement: {de_id}")
    edges = sorted(out(graph, de_id, "HAS_VALUE"), key=lambda item: (item.get("props", {}).get("rank", 0), item["to"]))
    return [graph.nodes[edge["to"]] for edge in edges]


def measurement_family(graph: nx.MultiDiGraph, ms_id: str) -> dict:
    if ms_id not in graph or graph.nodes[ms_id].get("node") != "Measurement":
        raise GraphError(f"not a Measurement: {ms_id}")
    tax = _taxonomy(graph, "Measurement")
    if not nx.is_directed_acyclic_graph(tax):
        raise GraphError("Measurement SUBTYPE_OF cycle")
    tops = [node for node in nx.descendants(tax, ms_id) | {ms_id} if tax.out_degree(node) == 0]
    if len(tops) != 1:
        raise GraphError(f"Measurement {ms_id} has {len(tops)} family tops")
    top = tops[0]
    return {"top": graph.nodes[top], "members": [graph.nodes[node] for node in sorted(nx.ancestors(tax, top) | {top})]}


def reach(graph: nx.MultiDiGraph, ident: str) -> list[dict]:
    if ident not in graph and ident not in graph.graph["edge_by_id"]:
        raise GraphError(f"unknown id: {ident}")
    reached = []
    for kind in ("FindingClass", "Diagnosis", "Grouping"):
        for node in by_type(graph, kind):
            definition = effective(graph, node["id"])
            if ident in _lineage(graph, node["id"]) or any(
                ident in (edge.get("id"), edge["to"], edge["from"])
                for items in definition.values() for edge in items
            ):
                reached.append(node)
                continue
            elements = {edge["to"] for edge in definition["elements"]}
            measurements = {edge["to"] for edge in definition["measurements"]}
            if any(edge["to"] == ident for de in elements for edge in out(graph, de, "HAS_VALUE")):
                reached.append(node)
            elif any(ident == measurement_family(graph, ms)["top"]["id"] for ms in measurements):
                reached.append(node)
    return sorted(reached, key=lambda node: node["id"])


def load(base: Path = BASE, additions: Path = ADDITIONS) -> nx.MultiDiGraph:
    graph = nx.MultiDiGraph()
    graph.graph.update(edge_by_id={}, relationships={}, sources=Counter(), anatomy=Anatomy())
    data = json.loads(base.read_text(encoding="utf-8"))
    for node in data["nodes"]:
        _add_node(graph, node, str(base))
        graph.graph["sources"]["foundation nodes"] += 1
    for edge in data["edges"]:
        _add_edge(graph, edge, str(base))
        graph.graph["sources"]["foundation edges"] += 1
    base_edges = {(edge["edge"], edge["from"], edge["to"]): edge["id"] for edge in data["edges"]}
    overlays = []
    for path in sorted(additions.glob("*.jsonl")):
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            origin = f"{path}:{line_number}"
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise GraphError(f"{origin}: {exc}") from exc
            if item.get("overlay") is True:
                overlays.append((item, origin))
            elif item.get("node") == "Edge":
                _add_edge(graph, item, origin)
                graph.graph["sources"]["addition edges"] += 1
            else:
                _add_node(graph, item, origin)
                graph.graph["sources"]["addition nodes"] += 1
    for overlay, origin in overlays:
        if overlay.get("node") != "Edge":
            raise GraphError(f"{origin}: only an edge can be overlaid")
        key = (overlay.get("edge"), overlay.get("from"), overlay.get("to"))
        edge_id = base_edges.get(key)
        if edge_id is None or not isinstance(overlay.get("props"), dict):
            raise GraphError(f"{origin}: overlay must match one foundation edge and provide props")
        edge_by_id(graph, edge_id).setdefault("props", {}).update(overlay["props"])
        graph.graph["sources"]["overlays"] += 1
    validate(graph)
    return graph


def nodes(graph: nx.MultiDiGraph) -> list[dict]:
    """Every real node in load order; endpoints known only from an edge (placeholders) are left out."""
    return [data for _, data in graph.nodes(data=True) if data.get("node") and not data.get("_placeholder")]


def node(graph: nx.MultiDiGraph, ident: str) -> dict | None:
    """A node's data, or None for an unknown id or a placeholder endpoint."""
    if ident in graph and graph.nodes[ident].get("node") and not graph.nodes[ident].get("_placeholder"):
        return graph.nodes[ident]
    return None


def edges(graph: nx.MultiDiGraph, edge: str | None = None) -> list[dict]:
    """Every edge in load order, optionally of one type."""
    return [data for _, _, data in graph.edges(data=True) if edge is None or data["edge"] == edge]


def lineage(graph: nx.MultiDiGraph, class_id: str) -> list[str]:
    """A class and its ancestors over SUBTYPE_OF, most general first."""
    return _lineage(graph, class_id)


def origin(graph: nx.MultiDiGraph, ident: str) -> str | None:
    """The file a node or edge was authored in, relative to docs/next-gen-schema: the foundation or one of our files."""
    table = graph.graph.get("origin")
    if table is None:
        table = {}
        for item in (lambda d: d["nodes"] + d["edges"])(json.loads(BASE.read_text(encoding="utf-8"))):
            table[item["id"]] = str(BASE.relative_to(ROOT))
        for path in sorted(ADDITIONS.glob("*.jsonl")):
            for line in path.read_text(encoding="utf-8").splitlines():
                item = json.loads(line) if line.strip() else {}
                if item.get("id"):
                    table.setdefault(item["id"], str(path.relative_to(ROOT)))
        graph.graph["origin"] = table
    return table.get(ident)


def is_foundation(graph: nx.MultiDiGraph, ident: str) -> bool:
    """True when the node or edge comes from the reviewer's definition graph."""
    return origin(graph, ident) == str(BASE.relative_to(ROOT))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "reach"])
    parser.add_argument("id", nargs="?")
    args = parser.parse_args()
    try:
        graph = load()
        if args.command == "check":
            print("validated foundation and additions")
            for key, count in graph.graph["sources"].items():
                print(f"{key}: {count}")
            for kind, count in sorted(Counter(data["node"] for _, data in graph.nodes(data=True) if not data.get("_placeholder")).items()):
                print(f"node {kind}: {count}")
            for kind, count in sorted(Counter(data["edge"] for _, _, data in graph.edges(data=True)).items()):
                print(f"edge {kind}: {count}")
        else:
            if not args.id:
                parser.error("reach requires an id")
            for node in reach(graph, args.id):
                print(f"{node['id']}\t{node['name']}")
    except (GraphError, OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"foundation: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
