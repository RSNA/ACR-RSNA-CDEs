"""Pinned anatomic-locations overlay and native RadLex taxonomy fallback."""

from __future__ import annotations

import json
from collections import deque
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
PINNED_COMMIT = "854d1f55d3ed039c455fe8eaa9a2a2983dcefc32"
URL = (
    "https://raw.githubusercontent.com/openimagingdata/findingmodel/"
    f"{PINNED_COMMIT}/notebooks/data/anatomic_locations_noembed.json"
)
CACHE = ROOT / ".cache" / "anatomic_locations.json"
RADLEX = ROOT / "alpha" / "scripts" / "anatomy.json"
NATIVE_KIDNEY_POLE_PARTS = {
    "RID33424": "RID29662",  # superior pole of right kidney
    "RID33425": "RID29663",  # superior pole of left kidney
    "RID33426": "RID29662",  # inferior pole of right kidney
    "RID33427": "RID29663",  # inferior pole of left kidney
}
"""Interim part-of bridges for four native RadLex kidney poles absent from the overlay.

Native RadLex has these four pole concepts but no relation to their sided kidneys.
These locally authored bridges remain visible in report figures until anatomy supplies them.
"""


class Anatomy:
    def __init__(self, cache: Path = CACHE):
        if not cache.exists():
            try:
                with urlopen(URL, timeout=30) as response:
                    data = response.read()
                records = json.loads(data)
                if not isinstance(records, list):
                    raise ValueError("anatomic-locations source is not a list")
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_bytes(data)
            except (OSError, URLError, ValueError) as exc:
                raise RuntimeError(f"anatomy cache missing and pinned source unavailable: {exc}") from exc
        records = json.loads(cache.read_text(encoding="utf-8"))
        self.by_id = {item["_id"]: item for item in records}
        self.fallback_used: set[str] = set()
        self._native_parents: dict[str, list[str]] | None = None
        self._native_ids: set[str] | None = None
        self._native_names: dict[str, str] | None = None

    def _parents(self, rid: str, mark_fallback: bool = True):
        item = self.by_id.get(rid)
        if item is not None:
            for field, label in (
                ("unsidedRef", "unsided"),
                ("partOfRef", "part of"),
                ("containedByRef", "contained by"),
            ):
                ref = item.get(field)
                if isinstance(ref, dict) and ref.get("id") and ref["id"] != rid:
                    yield ref["id"], label
            return
        if self._native_parents is None:
            index = json.loads(RADLEX.read_text(encoding="utf-8"))
            self._native_ids = set(index["classes"])
            self._native_names = {ident: item.get("label", ident) for ident, item in index["classes"].items()}
            parents: dict[str, list[str]] = {}
            for edge in index["taxonomy"]:
                parents.setdefault(edge["from"], []).append(edge["to"])
            self._native_parents = parents
        if rid in self._native_parents:
            if mark_fallback:
                self.fallback_used.add(rid)
            if rid in NATIVE_KIDNEY_POLE_PARTS:
                yield NATIVE_KIDNEY_POLE_PARTS[rid], "part of"
            for parent in sorted(self._native_parents[rid]):
                yield parent, "is a"

    def contains(self, rid: str) -> bool:
        if rid in self.by_id:
            return True
        list(self._parents(rid, mark_fallback=False))
        return rid in (self._native_ids or ())

    def ancestors(self, rid: str) -> list[dict]:
        """Return reachable parent steps, including the relation used for each step."""
        if not self.contains(rid):
            raise KeyError(f"unknown anatomy id: {rid}")
        seen = {rid}
        queue = deque([rid])
        result = []
        while queue:
            child = queue.popleft()
            for parent, relation in self._parents(child):
                if parent in seen:
                    continue
                seen.add(parent)
                result.append({"from": child, "to": parent, "relation": relation})
                queue.append(parent)
        return result

    def region(self, rid: str) -> str | None:
        seen = set()
        while rid and rid not in seen:
            seen.add(rid)
            item = self.by_id.get(rid)
            if item is None:
                return None
            if item.get("region"):
                return item["region"]
            rid = (item.get("unsidedRef") or {}).get("id")
        return None

    def name(self, rid: str) -> str:
        item = self.by_id.get(rid)
        if item:
            return item.get("description", rid)
        if self._native_names is None:
            list(self._parents(rid, mark_fallback=False))
        return (self._native_names or {}).get(rid, rid)


_default: Anatomy | None = None


def _instance() -> Anatomy:
    global _default
    if _default is None:
        _default = Anatomy()
    return _default


def ancestors(rid: str) -> list[dict]:
    return _instance().ancestors(rid)


def region(rid: str) -> str | None:
    return _instance().region(rid)
