#!/usr/bin/env -S uv run --with duckdb python
"""RadLex 4.4 anatomy for the lung staging page: extract once, then look up and walk.

`extract` reads the 4.4 triples (`.preview/radlex44/triples.parquet` at the repository
root) and writes `docs/next-gen-schema/.cache/radlex44.json` (gitignored; 5.9 MB): every RID's English label and its outgoing
is-a, Part_Of (with its sub-properties Regional_Part_Of, Constitutional_Part_Of, and
Segment_Of, which RadLex declares under Part_Of), and Contained_In links. Nothing else
of RadLex is used.

`find <label>`, `like <fragment>`, `show <RID>`, `up <RID>` query the extract.

The module also gives `RadLex44`, used by the merged-graph loader and the validator:
`contains`, `name`, `parents`, and `walk(location, target)`, the shortest upward path
from a location to a scope target over is-a, part of, and contained in.
"""

from __future__ import annotations

import json
import sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
PARQUET = REPO / ".preview" / "radlex44" / "triples.parquet"
EXTRACT = HERE.parents[1] / ".cache" / "radlex44.json"  # gitignored: too large to commit; rebuilt by `extract`
PART_OF = {"Part_Of", "Regional_Part_Of", "Constitutional_Part_Of", "Segment_Of"}
CONTAINED_IN = {"Contained_In"}
LABEL = {"is_a": "is a", "part_of": "part of", "contained_in": "contained in"}


def extract() -> None:
    import duckdb

    con = duckdb.connect()
    con.execute(f"create view t as select * from '{PARQUET}'")
    labels = {}
    for subject, obj, lang in con.execute(
            "select subject, object, lang from t where predicate='label'").fetchall():
        if subject.startswith("RID") and (lang in (None, "en") or subject not in labels):
            if lang in (None, "en") or subject not in labels:
                labels[subject] = obj
    links: dict[str, list[list[str]]] = {}
    for subject, obj in con.execute(
            "select subject, object from t where predicate='subClassOf'").fetchall():
        if not subject.startswith("RID"):
            continue
        if obj.startswith("RID"):
            links.setdefault(subject, []).append(["is_a", obj])
    rows = con.execute("""
        select s.subject, p.object, v.object from t s
        join t p on p.subject = s.object and p.predicate = 'onProperty'
        join t v on v.subject = s.object and v.predicate = 'someValuesFrom'
        where s.predicate = 'subClassOf'""").fetchall()
    for subject, prop, target in rows:
        if not subject.startswith("RID") or not target.startswith("RID"):
            continue
        if prop in PART_OF:
            links.setdefault(subject, []).append(["part_of", target])
        elif prop in CONTAINED_IN:
            links.setdefault(subject, []).append(["contained_in", target])
    synonyms: dict[str, list[str]] = {}
    for subject, obj in con.execute(
            "select subject, object from t where predicate='hasExactSynonym'").fetchall():
        if subject.startswith("RID"):
            synonyms.setdefault(subject, []).append(obj)
    EXTRACT.parent.mkdir(parents=True, exist_ok=True)
    EXTRACT.write_text(json.dumps({"source": str(PARQUET.relative_to(REPO)), "version": "RadLex 4.4",
                                   "labels": labels, "links": links, "synonyms": synonyms}),
                       encoding="utf-8")
    print(f"wrote {EXTRACT}: {len(labels)} labels, {sum(map(len, links.values()))} links")


class RadLex44:
    def __init__(self, path: Path = EXTRACT):
        if not path.exists():
            raise RuntimeError(f"{path} missing: run `uv run --with duckdb python radlex44.py extract`")
        data = json.loads(path.read_text(encoding="utf-8"))
        self.labels: dict[str, str] = data["labels"]
        self.links: dict[str, list[list[str]]] = data["links"]
        self.synonyms: dict[str, list[str]] = data.get("synonyms", {})

    def contains(self, rid: str) -> bool:
        return rid in self.labels

    def name(self, rid: str) -> str:
        return self.labels.get(rid, rid)

    def parents(self, rid: str):
        for relation, target in self.links.get(rid, []):
            yield relation, target

    def walk(self, location: str, target: str):
        """Shortest upward path from location to target: a list of (from, relation, to), [] if equal, None if none."""
        if location == target:
            return []
        queue, seen = deque([(location, [])]), {location}
        while queue:
            current, path = queue.popleft()
            for relation, parent in self.parents(current):
                step = path + [(current, relation, parent)]
                if parent == target:
                    return step
                if parent not in seen:
                    seen.add(parent)
                    queue.append((parent, step))
        return None

    def ancestors(self, rid: str, relations=("is_a",)):
        seen, queue, out = {rid}, deque([rid]), []
        while queue:
            current = queue.popleft()
            for relation, parent in self.parents(current):
                if relation in relations and parent not in seen:
                    seen.add(parent)
                    out.append(parent)
                    queue.append(parent)
        return out


def main(argv: list[str]) -> int:
    if not argv or argv[0] == "extract":
        extract()
        return 0
    rl = RadLex44()
    command, *terms = argv
    for term in terms:
        if command == "find":
            hits = [rid for rid, label in rl.labels.items() if label.lower() == term.lower()]
            hits += [rid for rid, syns in rl.synonyms.items() if any(s.lower() == term.lower() for s in syns) and rid not in hits]
            print(f"## {term}: " + ("; ".join(f"{rid} {rl.name(rid)}" for rid in hits) or "NOT FOUND"))
        elif command == "like":
            hits = [(rid, label) for rid, label in rl.labels.items() if term.lower() in label.lower()]
            print(f"## like {term}: " + "; ".join(f"{rid} {label}" for rid, label in sorted(hits, key=lambda x: len(x[1]))[:25]))
        elif command == "show":
            rels = "; ".join(f"{LABEL[r]} {t} ({rl.name(t)})" for r, t in rl.parents(term))
            print(f"## {term} {rl.name(term)}: {rels}")
        elif command == "up":
            print(f"## is-a ancestors of {term} {rl.name(term)}: " + " < ".join(f"{a} {rl.name(a)}" for a in rl.ancestors(term)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
