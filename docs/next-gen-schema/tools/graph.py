#!/usr/bin/env python3
"""Check, normalize, and dump our graph additions (docs/next-gen-schema/graph/*.jsonl).

The merged graph is the reviewer's definition graph plus our additions, loaded by
foundation.py (graph/README.md). This script is a thin command over that loader.

Canonical form of our files: one JSON object per line; nodes before edges; nodes sorted
by id; edges (including overlays) sorted by (edge, from, to, id); keys sorted; compact
separators; UTF-8. `relationships.jsonl` keeps the order of its seed and is not reordered.

Usage:
  graph.py check            foundation.py check, plus canonical order of our files
  graph.py normalize        rewrite our files in canonical order (never hers)
  graph.py dump             print the merged graph as JSONL: her lines, then ours
  graph.py reach <id>       every class whose effective definition includes this node
"""
import json, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                       # docs/next-gen-schema
GRAPH_DIR = os.path.join(BASE, "graph")
EXAMPLES_DIR = os.path.join(BASE, "examples")
UNORDERED = {"relationships.jsonl"}                # seed order is kept as written
sys.path.insert(0, HERE)
import requires  # noqa: E402
requires.networkx()
import foundation  # noqa: E402


def dumps(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def is_edge(obj):
    return obj.get("node") == "Edge"


def sort_key(obj):
    if not is_edge(obj):
        return (0, obj["id"], "", "", "")
    return (1, obj["edge"], obj["from"], obj["to"], obj.get("id", ""))


def canonical_text(objs):
    return "".join(dumps(o) + "\n" for o in sorted(objs, key=sort_key))


def read_jsonl(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"{path}:{n}: bad JSON: {e}")
    return out


def graph_files(ordered_only=False):
    files = sorted(glob.glob(os.path.join(GRAPH_DIR, "*.jsonl")))
    return [p for p in files if not (ordered_only and os.path.basename(p) in UNORDERED)]


def check_normalized():
    return [os.path.relpath(p, BASE) for p in graph_files(True)
            if open(p, encoding="utf-8").read() != canonical_text(read_jsonl(p))]


def normalize_files():
    for path in graph_files(True):
        text = canonical_text(read_jsonl(path))
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "normalize":
        normalize_files(); print("normalized", len(graph_files(True)), "files")
        return 0
    try:
        g = foundation.load()
    except (foundation.GraphError, OSError, ValueError, RuntimeError) as e:
        print(f"ERROR: {e}")
        print("0 nodes, 0 edges, 1 errors")
        return 1
    if cmd == "dump":
        for obj in foundation.nodes(g) + foundation.edges(g):
            sys.stdout.write(dumps(obj) + "\n")
        return 0
    if cmd == "reach":
        if len(sys.argv) < 3:
            raise SystemExit("reach requires an id")
        for node in foundation.reach(g, sys.argv[2]):
            print(f"{node['id']}\t{node['name']}")
        return 0
    drift = check_normalized()
    for d in drift:
        print(f"NOT CANONICAL: {d} (run graph.py normalize)")
    print(f"{len(foundation.nodes(g))} nodes, {len(foundation.edges(g))} edges, 0 errors, {len(drift)} files not canonical")
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
