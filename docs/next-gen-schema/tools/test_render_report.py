#!/usr/bin/env python3
"""Report-plane grouping exceptions and coarser anatomy scope."""

import subprocess
import sys
import unittest
import re
from pathlib import Path

import requires

requires.networkx()

from foundation import load, values  # noqa: E402
from render_report import ReportError, _arc, _mini, read_figure, read_report, render, text_pointer, validate  # noqa: E402


FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "pyelonephritis.report.jsonl"
RENDERER = Path(__file__).resolve().parent / "render_report.py"


class ReportValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = load()

    def setUp(self):
        self.report, self.contexts, self.observations, self.relations = read_report(FIXTURE)

    def validate(self):
        return validate(self.report, self.contexts, self.observations, self.relations, self.graph)

    def test_fixture_uses_coarser_kidney_location_for_hydronephrosis(self):
        _, findings = self.validate()
        self.assertEqual(sum("location coarser than scope" in finding for finding in findings), 2)

    def test_exception_allows_stone_below_absent_right_kidney_grouping(self):
        self.validate()
        stone = next(obs for obs in self.observations if obs["observation"] == "obs-stone")
        self.assertEqual(stone["_scope"]["via"], "overlay")

    def test_positive_stone_needs_exception(self):
        self.relations = [rel for rel in self.relations if rel["relation"] != "EXCEPT"]
        with self.assertRaisesRegex(ReportError, "needs EXCEPT"):
            self.validate()

    def test_grouping_sweep_accepts_value_ids(self):
        ids = {item["value"]: item["id"] for item in values(self.graph, "DE-000001")}
        group = next(obs for obs in self.observations if obs["observation"] == "obs-right")
        stone = next(obs for obs in self.observations if obs["observation"] == "obs-stone")
        group["values"]["DE-000001"] = ids["absent"]
        stone["values"]["DE-000001"] = ids["present"]
        self.validate()
        self.relations = [rel for rel in self.relations if rel["relation"] != "EXCEPT"]
        with self.assertRaisesRegex(ReportError, "needs EXCEPT"):
            self.validate()

    def test_exception_requires_absent_grouping_source(self):
        exception = next(rel for rel in self.relations if rel["relation"] == "EXCEPT")
        exception["from"] = "obs-abscess"
        with self.assertRaisesRegex(ReportError, "absent Grouping"):
            self.validate()

    def test_exception_target_must_be_below_grouping_location(self):
        exception = next(rel for rel in self.relations if rel["relation"] == "EXCEPT")
        exception["to"] = "obs-nephrogram"
        with self.assertRaisesRegex(ReportError, "at or below"):
            self.validate()

    def test_except_arc_is_labeled_and_dashed(self):
        context_ids, _ = self.validate()
        svg = render(self.report, context_ids, self.observations, self.relations, self.graph)
        self.assertIn(">EXCEPT</text>", svg)
        self.assertIn('stroke="#b45309" stroke-width="1.5" stroke-dasharray="5 3"', svg)

    def test_figure_selects_observations_but_keeps_full_text(self):
        for side, shown, hidden in (("left", "obs-nephrogram", "obs-stone"),
                                    ("right", "obs-stone", "obs-nephrogram")):
            path = FIXTURE.with_name(f"pyelonephritis-{side}.figure.json")
            view, report_path = read_figure(path)
            self.assertEqual(report_path, FIXTURE)
            self.assertEqual(view["kind"], "figure")
            result = subprocess.run([sys.executable, str(RENDERER), str(path)],
                                    capture_output=True, text=True, check=True)
            self.assertIn("No associated abscess", result.stdout)
            self.assertIn(f">{shown}</text>", result.stdout)
            self.assertNotIn(f">{hidden}</text>", result.stdout)
            self.assertIn(view["title"], result.stdout)

    def test_pointer_routes_around_an_intervening_card(self):
        target = {"x": 42, "y": 400, "w": 350, "h": 120, "color": "#2563eb"}
        intervening = {"x": 42, "y": 220, "w": 350, "h": 120, "color": "#dc2626"}
        self.assertEqual(len(text_pointer(220, 180, target, [target, intervening])), 4)
        self.assertEqual(len(text_pointer(900, 180, target, [target, intervening])), 1)

    def test_family_label_collision_moves_the_later_label_down(self):
        boxes = []
        _arc(100, 50, 300, 50, 95, "MAY_MANIFEST_AS", "#7c3aed", "arrow-purple",
             meta="frequent · suggestive", label_boxes=boxes)
        _arc(100, 50, 300, 50, 95, "SUBTYPE_OF", "#7c3aed", "arrow-purple",
             label_boxes=boxes)
        self.assertGreaterEqual(boxes[1][1], boxes[0][3])

    def test_interim_bridge_and_defining_value_are_visible(self):
        context_ids, _ = self.validate()
        svg = render(self.report, context_ids, self.observations, self.relations, self.graph)
        self.assertIn("part of (interim bridge)", svg)
        report, contexts, observations, relations = read_report(FIXTURE.with_name("part-solid-nodule.report.jsonl"))
        context_ids, _ = validate(report, contexts, observations, relations, self.graph)
        nodule_svg = render(report, context_ids, observations, relations, self.graph)
        self.assertIn("attenuation = part-solid (defining)",
                      " ".join(_mini(self.graph, "FC-000007", True)["extras"]))
        for picture in (svg, nodule_svg):
            anatomy_xs = re.findall(r'<g class="mini" id="m-RID[^\"]+"><rect x="([0-9.]+)"', picture)
            self.assertTrue(anatomy_xs)
            self.assertTrue(all(float(x) >= 32 for x in anatomy_xs))


if __name__ == "__main__":
    unittest.main()
