# A guided tour of the lung staging two-plane page, published as a small site

**Written:** 2026-12-02 by Claude, at the owner's direction. **Status:** complete; deployed by the owner on 2026-12-02 to https://lung-staging-two-planes.talkasab.workers.dev. **Branch:** `lung-two-planes-figure`. **Deploy:** the owner runs it; Claude prepares everything up to the command.

## Goal

A short guided tour, five slides at most, over the interactive two-plane page of the lung cancer staging report. It shows software engineers and architects, people whose systems may use this model as the standard way to represent radiology report information, two things:

1. how the CDE definitions work and are being fleshed out (the Foundation Context);
2. how those definitions support, but are distinct from, the grammar of assertions a report makes (the Patient Context): the two planes.

The tour ends by handing the page over for exploring. It is part of a larger presentation; it says nothing about authoring or contributing definitions. The owner sends the link to people; it is not publicized.

## Decisions

**OWNER** (2026-12-01 and 2026-12-02):

- Five slides at most, as proposed: one report in two planes; how a finding is defined; a staging system is a definition too; what a radiologist can assert ("here's what to go check out", not every example shown); the stage this patient got and what it rests on.
- The tour shows on a first visit without pressing a button, but not when the address names a section (a link such as `#Impression`). Private windows need no special handling.
- People can leave the tour at any time, including with Escape, which closes it and leaves focus somewhere sensible.
- Every slide focuses on an example that is readable on screen.
- Provisional definitions may be shown; everything is provisional before the next-generation repository starts. The made-up codes stay: they show that real codes will come.
- The tour's words: not "short card" and not "stand-in"; "grounds" and "grammar of assertions" are fine.
- A few short JSON records are shown where they help.
- The OIDM marks, unobtrusive, from `../oidm-knowledge/assets/brand/oidm/`.
- Hosting: a Cloudflare Worker serving static files at `https://lung-staging-two-planes.talkasab.workers.dev`.
- Background: the current lung staging demonstration document, cleaned for outside readers.
- The build scripts move out of Claude's scratchpad and are kept.
- After an advisor's review (below), 2026-12-02: the stage slide and the staging scheme slide use partial views drawn from the same report (as the pyelonephritis figure has left- and right-kidney views), not a zoom into the full Impression; the background page is rewritten for outside readers, not cleaned by pattern; "stand-in" stays on the figures as drawn; phones are out of scope; the page says "synthesized clinical data"; overlapping labels in the definitions are left for now; JSON is shown as report records exactly as the files hold them and definition records trimmed to what matters (id, name, kind, values), each labeled as a working format, not the final exchange format.

**CLAUDE DEFAULT:**

- The OIDM mark about 28 pixels tall at the left of the header; the full logo small on the first slide's panel; a quiet footer line. The files are copied into the site.
- Escape returns focus to the Tour button. The arrow keys move between slides; Tab stays inside the tour while it is open.
- The background page keeps the scenario, the report, and the definitions with their "how the report uses it" notes; it drops the change notes, decision numbers, and who-decided-what attributions, and is generated from the same source document.
- The site asks search engines not to index it, by an `X-Robots-Tag: noindex` response header (not a robots file, which would stop crawlers from reading it); Workers preview addresses turned off if the current documentation allows.
- Each slide zooms and pans the figure to a region shown at close to full size; on 1440 × 900 with the panel open that is about three card columns by two rows.
- Slide 1 uses the Pleura section, the only one whose two planes and the pointers between them fit one screen.
- The default section the page opens on is written into the address without counting as a section link, so a forwarded address still shows the tour; tour slides that change section replace the history entry rather than adding one. The tour panel is not modal; Escape closes whichever of the tour or the report window is on top.
- A line in the page header, on every screen, says the definitions are provisional and the clinical data synthesized.
- The site is built into a folder of its own, not `site/`, which holds internal documents.
- The figures are fetched without the no-store setting, so readers' browsers can cache them.
- The lung definitions the page draws, which are not in the shared graph, are kept in a folder of their own marked provisional, outside what the graph check loads.

## Steps

1. **Move the build into the repository.** The converter, graph assembly, page builder, and rebuild script, now in Claude's scratchpad, and the provisional lung definitions and report fixture, now in the gitignored preview, go under `docs/next-gen-schema/` (scripts beside the other tools; data in a provisional folder). Rebuild from there and confirm the seven figures are byte-identical to the current preview (the page itself embeds file times and will differ).
2. **The background page.** Extend the document-to-HTML tool with an outside-reader mode; read the result in full for anything internal left behind.
3. **The site build.** One command builds the static site into a gitignored folder: the page, the seven figures, the background page, the OIDM marks, and the files telling search engines not to index it.
4. **Choose the slide examples by screenshot.** For each slide, a region of the figure readable at full size on a 1440 × 900 screen with the slide panel open; the list goes to the owner before the tour is built.
5. **Build slide 1 and show it to the owner.** Then the other four.
6. **Check what people will see** (below), and fix what it finds.
7. **Deploy setup.** Read the current Cloudflare documentation for Workers static assets; write the Wrangler configuration; run a dry run; hand the owner the deploy command.
8. **Documents.** This plan, the log, and the tools README updated as each step is done; at the end, the plan marked complete.

## Who does what, in parallel (2026-12-02)

At the owner's direction, focused tasks go to workers whose results Claude reviews before anything is kept. Each owns its files; none touches another's.

| Worker | Task | Writes only |
|---|---|---|
| Sonnet subagent | Step 1: move the build into the repository and confirm the figures rebuild byte-identical | `docs/next-gen-schema/tools/lung_page/`, `docs/next-gen-schema/examples/lung-staging/`, `docs/next-gen-schema/.preview/lung-two-planes/rebuilt/` |
| Gemini 4 Neon (Antigravity terminal) | Step 2: the background page, rewritten for outside readers | `docs/next-gen-schema/tour/lung-staging-background.md`, `docs/next-gen-schema/.preview/background-draft/` |
| Sonnet subagent | Step 7: deploy setup from the current Cloudflare documentation, with a trial run | `docs/next-gen-schema/tour/wrangler.jsonc`, `docs/next-gen-schema/tour/_headers`, `docs/next-gen-schema/.preview/tour-site-placeholder/` |
| Sonnet subagent | Step 4, first pass: readable regions for slides 1, 2 and 4, by screenshot | Claude's scratchpad only |
| Claude | Review of each result; the partial views for slides 3 and 5; the tour itself | everything else |

The built site goes to `docs/next-gen-schema/.preview/tour-site/` (gitignored).

## Checking what people will see

- A browser at 1440 × 900, 1920 × 1080, and 1280 × 800, each starting as a first visit. No phone check: phones are out of scope.
- A screenshot of every slide at actual size, looked at without zooming: the focused region wholly on screen and not under the panel; the figure's text at least 12 pixels on screen.
- Escape and the close button on every slide; focus afterwards; the Back button.
- A second visit shows no tour; the Tour button brings it back; a link to a section is not taken over.
- The keyboard alone gets through the tour; no console errors.
- A reader with no context is given only the screenshots and says what each slide claims; where that differs from what the slide meant, the slide is changed.
- A script measures, for every slide, the on-screen text size (font size times the zoom) and whether the focused region lies wholly inside the window and clear of the panel.
- A search of the built site for internal words (she, her, owner, reviewer, Claude, AGENT-, decision numbers, "short card"), and a listing of every file to be published, checked against the deploy dry run.
- The address copied after a first visit, opened in a fresh browser profile, shows the tour.
- 125% browser zoom; reduced motion; the page as it looks after the tour closes, shown to the reader with no context at 1280 wide.
- The deployed site checked the same way after the owner deploys.

## Progress

- **2026-12-02, plan written** after the owner's answers.
- **2026-12-02, advisor's review.** An independent review of the plan against the live page found: the figures cannot be read at the page's scale (about 10 px text at 1440 wide), so each slide needs zoom; the two planes fit one screen only in Pleura; the stage's grounds and the scheme's elements lie too far apart for one view; the background document needs a rewrite, not pattern-stripping; the page writes the default section into the address, which would defeat the first-visit rule; definition records carry internal notes; the deploy must use a folder of its own and a response header for not being indexed. The owner's answers to the calls it raised are under Decisions.
- **2026-12-02, step 1 done** (Sonnet worker, reviewed by Claude). The build is `docs/next-gen-schema/tools/lung_page/build.sh <out_dir>`; its inputs are in `docs/next-gen-schema/examples/lung-staging/`, where only `graph/lung-staging.jsonl` holds provisional definitions. The staging scheme and the relationship declarations are read from `graph/` itself (Claude removed the worker's older copies of both, and a duplicate of the assessed-by edge). The seven figures rebuild byte-identical, and the served preview is now drawn by it. The RadLex 4.4 extract it needs (`radlex44.json`, 5.9 MB) is not committed (owner: "Don't commit the RadLex extract"); it lives in the gitignored `docs/next-gen-schema/.cache/`, and the build extracts it from the gitignored RadLex 4.4 triples when it is missing.
- **2026-12-02, the assessed-by link drawn.** The renderer draws the link from a class to the scheme that assesses it, so lung cancer shows its staging scheme; the five committed report figures are byte-identical, and only the lung Impression gains the line. The partial views for slides 3 and 5 are prototyped: the scheme fits one screen; the stage and its 18 grounds need about five, so slide 5 moves down in steps.
- **2026-12-02, step 7 prepared** (Sonnet worker, reviewed by Claude). `docs/next-gen-schema/tour/wrangler.jsonc`: no script, the assets directory `../.preview/tour-site` (resolved from the config file), workers.dev on, version addresses off, compatibility date 2026-11-30 (the newest the installed Wrangler accepts). `tour/_headers`: `X-Robots-Tag: noindex, nofollow` on every path; SVG and PNG cached a day; pages and data revalidate. A trial run with a placeholder site was accepted without warnings, and a local server showed the header on every response, 404s and redirects included; `/index.html` redirects to `/`. The deploy command, from the repository root: `wrangler deploy --config docs/next-gen-schema/tour/wrangler.jsonc`. The site build must copy `_headers` into the site folder, or the deploy succeeds silently without it; the checks after deploying include the header. Not checked: whether the API token may edit Workers (an auth error on the first deploy would mean it may not).
- **2026-12-02, slide examples approved by the owner** ("This is OK"), each rendered and checked readable at 1440 × 900 with the panel open: (1) the Pleura section, "No pleural effusion, pleural nodularity, or pneumothorax", three absent Observations pointing to their classes; (2) Lungs and Airways in two stops, the part-solid pulmonary mass class with its anatomy and component, then its elements and measurement; (3) the partial view of lung cancer, its scheme, and the scheme's elements; (4) one region of the Impression (the absent contralateral hilar node, its restatement link to the same Observation in Mediastinum and Hila, the near-certain flags on distant disease), then a list of what else to look at (the possible flags; "No mediastinal invasion"; the exception for separate nodules); (5) the partial view of the stage in two stops, its tumor and nodal grounds, then its absences. Regions in figure units are in Claude's scratchpad (`regions/regions.json`) until the tour content is written.
- **2026-12-02, step 2 done** (Gemini 4 Neon, reviewed by Claude). `docs/next-gen-schema/tour/lung-staging-background.md`: the scenario, the report, and the definitions with their "how the report uses it" notes, without change notes, decision numbers, or who-decided-what; a search for internal words finds none. Claude corrected one error carried over from the source (lung cancer "possible", which is near-certain). `tools/render_doc_html.py` gains `--outside`, which drops the internal opening paragraph and the right-hand marks legend; the existing lung staging page is byte-identical without it. Gemini also found inconsistencies in the source document, now fixed there: lung cancer "possible"; thymic involution called "not a finding" and "an element"; every block said to show the Findings' Observations; the chest wall with two statuses; the scheme's categories described as inline.
- **2026-12-02, the tour content** is `docs/next-gen-schema/examples/lung-staging/tour.json`, written by Claude; the partial views are `examples/lung-staging/views/`, drawn 1148 wide by `build.sh`. Slide 5 takes three stops, not two: its grounds fill three screens. The records come from the report files at build time; slide 4 shows the distant-disease record rather than the hilar node's, whose record has a field named for the stand-in location. A Sonnet worker is building the tour's mechanics and the site build.
- **2026-12-02, steps 3 and 5 built** (Sonnet worker, reviewed by Claude). `docs/next-gen-schema/tools/lung_page/build_site.sh` builds the site into `docs/next-gen-schema/.preview/tour-site/` (15 files: the page, seven section figures, three views, the background page, `_headers`, and the OIDM marks copied into `docs/next-gen-schema/tour/assets/`). The tour fades the figure outside each stop's region; the header names the stop's section; records print compactly. Slide 1 now uses a narrow view of the Pleura section (`views/pleura.json`), since the full figure cut the pneumothorax card off; slide 4 shows one record, so its list of what to look at shows without scrolling. Measured at 1440 × 900, the smallest text in every stop is 12.3 px or more. Escape, the arrow keys, the Tab trap, the first-visit rule (a forwarded address included), the explore links, and the closing "Explore the report" all pass in a browser, with no console errors. Shown to the owner on the preview server at `/tour/index.html`.
- **2026-12-02, the owner on slide 1:** "pretty good"; the OIDM logo moves to the bottom of every slide, above the Back and Next buttons and their rule; slide 2 is titled "How a finding class is defined". Both done.
- **2026-12-02, step 6 checks.** A search of every file to be published finds no internal words but "stand-in" on node cards in four figures, which stay as drawn (owner). At 125% browser zoom four stops fell to 11.5 px; the panel now narrows with the window (300 to 380 px), and every stop measures 12.1 px or more. A reader with no context, given only the eight screenshots, described the two planes correctly; from its confusions the panel text now names the has-component link, the imp- and obs- ids, the stage's red lines on slide 4, what the c in cT2a means, and the absences and dashed cards on slide 5; and slide 4's list of what to look at sits above its record, so it shows without scrolling.
- **2026-12-02, deployed by the owner** (`wrangler deploy --config docs/next-gen-schema/tour/wrangler.jsonc`, version a89f14a8). Checked live: every response carries `X-Robots-Tag: noindex, nofollow`; figures and marks are cached a day, the page and the background revalidate; `/index.html` and `/background.html` redirect to `/` and `/background`; `_headers` itself is not served. In a browser at 1440 × 900 the tour opens on a first visit and walks all eight stops (smallest text 12.3 px or more); Escape closes it with focus on the Tour button; a reload, and a link to `#Impression`, show no tour; a forwarded address does; the background page links back; no console errors. To update the site: `docs/next-gen-schema/tools/lung_page/build_site.sh`, then the same deploy command.
