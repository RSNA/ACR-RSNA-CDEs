#!/usr/bin/env python3
"""Inheritance on the mat (S55, D36): a subtype's mat shows what it inherits, marked with its
source, and nothing is copied onto the subtype's own edges."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import requires  # noqa: E402
requires.networkx()
import foundation  # noqa: E402
from render_cards import Cards  # noqa: E402


class InheritedDisplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = Cards(foundation.load())

    def test_subtype_mat_shows_parent_scope_and_elements_as_inherited(self):
        svg = self.cards.mat("FC-000007")                 # part-solid pulmonary nodule
        self.assertIn("RID1301 “lung”", svg)                # the parent's scope
        self.assertIn("pulmonary margin", svg)              # an element bound only on the parent
        self.assertIn("from pulmonary nodule", svg)
        self.assertIn("attenuation = part-solid (defining)", svg)

    def test_inherited_items_name_their_source(self):
        scope, _ = self.cards.scope("FC-000007")
        self.assertEqual([(t, p["inherited_from"]) for t, p in scope], [("RID1301", "FC-000005")])
        eff = self.cards.effective("FC-000007")
        margin = [e for e in eff["elements"] if e["to"] == "DE-000039"]
        self.assertEqual(margin[0]["inherited_from"], "FC-000005")

    def test_nothing_is_copied_onto_a_subtype(self):
        # The subtypes' own edges carry no scope or measurement their parent already declares. A Grouping parent is
        # exempt: a grouping is a negation sweep, not a definition a finding takes its place from, so a finding under
        # one still states its own scope (her location-anchored rule; renal calculus under renal abnormality, C20).
        g = self.cards.g
        for edge in foundation.edges(g, "SUBTYPE_OF"):
            child, parent = edge["from"], edge["to"]
            if not self.cards.is_class(child) or self.cards.type(parent) == "Grouping":
                continue
            for etype, bucket in (("SCOPED_TO", "scope"), ("HAS_MEASUREMENT", "measurements")):
                own = {e["to"] for e in foundation.out(g, child, etype) if e["id"].startswith("EDGE-9")}
                theirs = {e["to"] for e in self.cards.effective(parent)[bucket]}
                with self.subTest(child=child, edge=etype):
                    self.assertFalse(own & theirs)

    def test_fixed_element_is_not_offered_as_a_choice(self):
        rows = [cells[2] for cells, _ in self.cards.element_rows("FC-000007")]
        self.assertNotIn("DE-000002", rows)                 # attenuation is fixed by the defining constraint


if __name__ == "__main__":
    unittest.main()
