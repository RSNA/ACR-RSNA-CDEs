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
from render_report import ReportError, _arc, _mini, _spread, read_figure, read_report, render, validate  # noqa: E402


FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "pyelonephritis.report.jsonl"
RENDERER = Path(__file__).resolve().parent / "render_report.py"


class ReportValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = load()

    def setUp(self):
        self.report, self.contexts, self.observations, self.relations, self.connections, _ = read_report(FIXTURE)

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

    def test_exception_requires_absent_source(self):
        exception = next(rel for rel in self.relations if rel["relation"] == "EXCEPT")
        exception["from"] = "obs-nephrogram"
        with self.assertRaisesRegex(ReportError, "absent observation as its source"):
            self.validate()

    def test_exception_from_absent_finding_class(self):
        self.relations.append({"relation": "EXCEPT", "from": "obs-right-hydronephrosis",
                               "to": "obs-stone", "quote": "otherwise", "_line": 99})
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
        report, contexts, observations, relations, _, _ = read_report(FIXTURE.with_name("part-solid-nodule.report.jsonl"))
        context_ids, _ = validate(report, contexts, observations, relations, self.graph)
        nodule_svg = render(report, context_ids, observations, relations, self.graph)
        self.assertIn("attenuation = part-solid (defining)",
                      " ".join(_mini(self.graph, "FC-000007", True)["extras"]))
        for picture in (svg, nodule_svg):
            anatomy_xs = re.findall(r'<g class="mini" id="m-RID[^\"]+"><rect x="([0-9.]+)"', picture)
            self.assertTrue(anatomy_xs)
            self.assertTrue(all(float(x) >= 32 for x in anatomy_xs))

    def test_qualified_presence_is_drawn_as_a_flag(self):
        context_ids, _ = self.validate()
        svg = render(self.report, context_ids, self.observations, self.relations, self.graph)
        self.assertIn(">near-certain</text>", svg)
        self.assertNotIn("confidence", svg)

    def test_flag_must_be_near_certain_or_possible(self):
        self.observations[0]["certainty"] = {"DE-000001": "probable"}
        with self.assertRaisesRegex(ReportError, "not near-certain or possible"):
            self.validate()

    def test_confidence_phrase_is_refused(self):
        self.observations[0]["confidence"] = "consistent with"
        with self.assertRaisesRegex(ReportError, "replaced by near-certain and possible flags"):
            self.validate()

    def test_denied_connection_to_a_structure(self):
        text = self.report["text"]
        quote = "No associated abscess"
        start = text.index(quote)
        connection = {"connection": "c-test", "kind": "contacts", "from": "obs-stone", "to": "RID58",
                      "presence": "absent", "quote": quote, "span": [start, start + len(quote)], "_line": 99}
        context_ids, _ = validate(self.report, self.contexts, self.observations, self.relations, self.graph, [connection])
        svg = render(self.report, context_ids, self.observations, self.relations, self.graph, connections=[connection])
        self.assertIn("c-test: contacts · absent", svg)
        self.assertIn('id="m-RID58"', svg)
        self.assertIn('marker-end="url(#arrow-connection)"', svg)
        connection["kind"] = "touches"
        with self.assertRaisesRegex(ReportError, "connection kind"):
            validate(self.report, self.contexts, self.observations, self.relations, self.graph, [connection])

    def test_wide_layout_puts_cards_on_a_grid_and_leaves_the_standard_alone(self):
        context_ids, _ = self.validate()
        standard = render(self.report, context_ids, self.observations, self.relations, self.graph)
        wide = render(self.report, context_ids, self.observations, self.relations, self.graph, width=1900)
        self.assertIn('width="1100"', standard)
        self.assertIn('width="1900"', wide)
        self.assertEqual(standard, render(self.report, context_ids, self.observations, self.relations, self.graph))

    def test_observation_from_another_section_is_a_short_card_linking_there(self):
        stone = next(obs for obs in self.observations if obs["observation"] == "obs-stone")
        stone["stated_in"] = "Kidneys"
        del stone["span"]
        context_ids, _ = self.validate()
        svg = render(self.report, context_ids, self.observations, self.relations, self.graph)
        self.assertIn('<a href="#Kidneys">', svg)
        self.assertIn("see Kidneys →", svg)
        self.assertIn("presence: present", svg)
        self.assertIn(">EXCEPT<", svg)  # a line from a card of this section to the short card stays
        self.assertEqual(svg.count(">ASSOCIATED_WITH<"), 2)

    def test_overlapping_labels_move_apart(self):
        slots = [[100.0, 60.0, None, 0], [110.0, 60.0, None, 1], [400.0, 40.0, None, 2]]
        _spread(slots, 1100)
        first, second, third = slots
        self.assertGreaterEqual(second[0] - second[1] / 2, first[0] + first[1] / 2)
        self.assertEqual(third[0], 400.0)


if __name__ == "__main__":
    unittest.main()
