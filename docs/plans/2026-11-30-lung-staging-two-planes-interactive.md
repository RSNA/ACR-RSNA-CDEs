# Plan: the lung cancer staging report in two planes, interactive

**Written:** 2026-11-30 by Claude, at the owner's direction. **Status:** drafting; the owner's choices below are open. **Commits:** the owner approves each one.

## Goal

The whole chest CT staging report of [the lung staging demonstration](../next-gen-schema/14-lung-staging-demonstration.md), drawn as one report in two planes, the Patient Context above the Foundation Context (S68), as the pyelonephritis report is drawn by `tools/render_report.py`, but large and interactive. The pyelonephritis picture has nine Observations and fits on one static page; the lung report has several times that (the mass and its component, the nodes measured and denied, the pertinent negatives, the background findings, the staging), and a static picture of all of it cannot be read. Interaction is what lets one page hold the whole report.

## What carries over from the pyelonephritis picture

Every approved convention (D27 to D35): the report text with colored span underlines and pointers from each span to its Observation; Observation cards; relation arcs between Observations; the rule between the planes; subject cards in the Foundation Context with their family edges; only the anatomy mentioned, with the walk that satisfies scope; elements and measurements with their values; nothing hard-coded to one report.

## What is new since the pyelonephritis picture

The picture must show the decisions made since September, not the old shapes:

- **The Observation's shape** (S101, S104, S107, S136): one attributes table keyed by DataElement or Measurement; a certainty on each attribute and on the location, shown only when qualified, as a near-certain or possible flag (S136); a provenance record; no confidence phrase on the whole Observation.
- **Connections** (S105, S131): contact, invasion, compression, and mass effect as Patient Context relations from an Observation to a structure, with presence and certainty; nothing in the Foundation Context.
- **General descriptors** (S132, provisional): presence and the other general descriptors not drawn as edges from every class; only descriptors specific to one kind of lesion drawn as edges.
- **Groupings** (S123, S124): the covered findings as subtypes, with two parents where needed; "the visualized upper abdomen is otherwise unremarkable" (S100).
- **Anatomy** (S120, S121): RadLex ids only, as of RadLex 4.4; no local anatomy; what RadLex lacks is shown as a pending change request ([the RadLex plan](2026-11-30-radlex-change-requests.md)).
- **The staging** (S86, S97): the stage stated in the Patient Context with links to the Observations each category rests on; no rule in the definitions.

## Progress

- **2026-11-30, both builds done.** Codex and the Opus subagent each built the page in their own directory. An independent Fable review (`docs/next-gen-schema/.preview/lung-two-planes/fable/`) recommended the Opus build as the base: its fixture, RadLex 4.4 walk (with Part_Of's sub-properties), validator, and drawing are more correct. From Codex it takes the two-pane shell, the monospace report column, the S97 staging definitions, the Diameter node (S119), and the composition names (S88, S98).
- **2026-11-30, merge under way** in `.../lung-two-planes/final/`, by the Opus builder under Claude's merge brief. Claude's readings applied there: S62 governs the thymus descriptor (scoped to the structure, no edge on the RadLex node, as S121 also requires); the real RadLex 4.4 gaps are subcarinal under mediastinal lymph node and the aorta under artery.
- **2026-11-30, the hedged presence** (S134): presence is "present", and the certainty on it carries the doubt. The owner wants a pattern of its own for a present finding that could indicate one or more diagnoses, none certainly ("highly suspicious for primary lung cancer"). The interpretation is its own assertion, not a "could indicate" attribute of the finding (S135); the rest of the pattern is open.
- **2026-11-30, rework.** The owner rejected the merged page: it does not follow the existing pyelonephritis figure. Claude's merge brief had taken a two-pane shell with a divider, which cut the pointers from each Observation, attribute, and location down into the Foundation Context (D28), the point of the figure. The right side is being redrawn per section in the form of `report-pyelonephritis.svg` and `render_report.py`: one drawing, Patient Context over the rule over Foundation Context, pointers across the rule, the anatomy and the elements-and-measurements blocks as there; the report stays down the left (D37).
- **2026-11-30, paused by the owner** ("let's leave it alone for now"). The rework was stopped part-way. Where things stand, all in the gitignored `.preview/lung-two-planes/`: the merged two-pane page as the owner saw it is in `snapshot-2026-11-30/`; a copy with the slider removed and the panes fixed at full width is beside it (`-wide.html`), though its drawings are laid out 900 px wide and only scale up; the generator as the builder left it, half-moved to a single scrolling drawing, is in `final-at-stop/`. To use the width, the generator must lay the drawings out to the pane's width. Before resuming, the owner's objection stands: the page must follow the existing pyelonephritis figure (`render_report.py`), not a new design.
- **For the owner:** an exception from an absent finding class ("no separate nodules in the right upper lobe" except the mass); where "central" pulmonary arteries is located.

## Steps

1. **[this document]** Write the plan.
2. **The owner's choices** (below), one at a time.
3. **The definitions:** bring the demonstration's definitions in line with the decisions (the list in the reviewer response plan, step 7), and express them as graph files under `graph/` that the loader reads and checks.
4. **The report fixture:** `examples/lung-staging.report.jsonl` in the current Observation shape, every sentence of the report, validated by the loader. The line shapes and `render_report.py`'s validation move to the new Observation shape at the same time (step 3 of [the plan of 23 October](2026-10-23-report-patterns-from-the-basic-observation.md)).
5. **The interactive page:** a renderer that reads the merged graph and the fixture and writes one self-contained HTML page. Screenshots in light and dark, at desktop and phone width.
6. **Check, log, commit:** the checker gives 0 errors and knows the new page; the log is updated; each commit is asked for.

## The owner's choices

- **Three parts** (D37, 2026-11-30): the report, the finding plane (the Observations), and the Foundation Context (the definition plane).
- **Arrangement** (D37, 2026-11-30): the report down the left; the finding plane above the Foundation Context on the right, with the rule between them.
- **Section at a time** (D37, 2026-11-30): the planes show one report section, chosen by clicking its heading; clicking a phrase in that section highlights its part of both planes.
- **The Impression** (S133, 2026-11-30): its own section; a finding it restates is a separate Observation, a distinct assertion, joined to the Findings' Observation by a relation saying both are about the same thing.

- **Who builds it** (owner, 2026-11-30): "Let's have you send it BOTH to a Codex (gpt-6.1 sol medium) AND a Claude Opus 5.5 sub-agent and then you re-review with help from a Fable advisor, and then you synthesize a final product." Both build independently from one brief (`.preview/briefs/lung-two-planes-interactive.BRIEF.md`, gitignored), each writing only in its own gitignored directory (`docs/next-gen-schema/.preview/lung-two-planes/codex/` and `.../opus/`), so neither touches tracked files; Claude reviews both with a Fable advisor and synthesizes the final page, fixture, and definitions into the repository.
- **Where it lives** (Claude's default): one self-contained HTML page the owner can upload; joining it to the site comes after.

Still open:

- Where the page lives: the site, a standalone page the owner uploads, or both.
