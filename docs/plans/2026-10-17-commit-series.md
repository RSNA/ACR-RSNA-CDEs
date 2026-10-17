# Plan: committing the work since 23 September as a series

**Written:** 2026-10-17 by Claude, at the owner's request ("Obviously, this isn't one commit"). **Status:** all three commits made on 2026-10-17 (5911298, c389aeb, and the lung staging commit that carries this plan); the push and the upload of the lung page remain, under "After the series". **The owner approves each commit; Claude asks before every one.** Pushing is a separate step, also asked.

## Starting state

- Branch `next-gen-2026`. One local commit not on the remote: `b541b74` (the reconciliation dispositions and the note to the reviewer, 23 September). The to-do list calls it `1bdf404`, an id that is no longer on any branch.
- **Dropped, owner, 2026-10-17:** the September slide summary and its plan, stale and not worth keeping. They were never committed or published. Copies are in the session scratchpad until the session ends, and their index and log lines are removed.
- Uncommitted: 39 modified, 15 deleted, 49 new files (after the drop). `python3 docs/check_bundle.py` on the full working tree: 0 errors, 1 warning (inside the reviewer's read-only `alpha/`).
- The work falls into three commits, in order:
  1. The rebuild onto the reviewer's graph, with the renderer rework.
  2. The book of report patterns.
  3. The lung staging demonstration.

## Rules for the series

1. **Every commit leaves the bundle checker at 0 errors.** It is checked on an exported copy of the staged tree, not on the working tree.
2. **No code file is staged at a version that never existed.** The September tool changes from both plans import one another, and the old report renderer can't run against the new loader. That is why the first commit takes all the code at once.
3. **Append-only files may be split by line:** the decision record, the log, the index, the to-do list, and the anatomy gaps list. Each commit stages the head version plus only its own rows or entries. Nothing in those lines is reworded, except the fixes listed under step 0.
4. **If a boundary can't be made green, merge the two commits** and say so. Don't invent an intermediate version of a file to keep a split.
5. **Nothing in the working tree changes.** Partial files are staged from the scratchpad with `git hash-object -w` and `git update-index --cacheinfo`. Nothing uses `git stash`, `git checkout` or `git reset --hard`.

## Mechanics, per commit

1. Stage the whole files with `git add` (with `-A` for the deletions).
2. For each split file, write the commit's version to the scratchpad and stage it with `git hash-object -w` and `git update-index --cacheinfo`.
3. Show the owner `git diff --cached --stat`, plus the staged diff of each split file.
4. Export the staged tree with `git archive $(git write-tree)` into a fresh scratchpad folder. Copy in the two gitignored inputs the checker needs, `raw_sources/denylist.txt` and `docs/next-gen-schema/.cache/`. Then run `python3 docs/check_bundle.py` there.
5. Ask the owner, then commit with the agreed message, ending with the Claude co-author attribution line. That line is left out of this plan because the leak sweep rejects email addresses in plans.
6. After the last commit, `git status` must be clean apart from gitignored files, and the checker must give the same result as on the working tree before the series.

## Step 0: small fixes before staging (found while planning)

- [x] The decision record's title, description and heading still say "2–23 September", but its rows now run to 16 October. Update all three, and the index entry, to "2 September – 16 October 2026". This goes in commit 3.
- [x] To-do item 3 cites `1bdf404`. Change it to `b541b74`. This goes in commit 3.
- [x] To-do item 15 says "Commit still pending". Change it to name commit 1, once that commit exists. This goes in commit 3.

## Commit 1: rebuild the bundle on the reviewer's definition graph (23 and 24 September)

Both September plans, the cleanup and the two-plane renderer, with the renderer rework of 24 September. The pre-rework renderer of 23 September was never saved, so the rework can't be a commit of its own.

- **Tools:**
  - New: `foundation.py`, `requires.py`, `anatomy_overlay.py`, `test_render_report.py`.
  - Changed: `graph.py`, `render_cards.py`, `test_render_cards.py`, `render_report.py`, `build_site.py`.
  - `docs/check_bundle.py`.
  - `tools/README.md`, without the `render_doc_html.py` row.
- **Graph:**
  - `core.jsonl` deleted.
  - New: `measurements.jsonl`, `nodule.jsonl`, `relationships.jsonl`.
  - Changed: `concepts.jsonl`, `pleural-effusion.jsonl`, `pyelonephritis.jsonl`, `graph/README.md`.
- **Examples and pictures:**
  - Every new and changed mat, tree, report and figure under `examples/`.
  - Every new and changed SVG under `diagrams/`.
- **Archive:**
  - The 15 deletions.
  - `archive/2026-09-23-interim-specs/` and its line in `archive/index.md`.
  - The two `notes/` link repoints.
  - The `.gitignore` cache line.
- **Documents:**
  - `00`, `01`, `03`, `07`, `08`, `09` and `06`. If `06` links the book, it moves to commit 2; see the check below.
  - Their index entries, and the graph and tools index entries.
- **Record:**
  - Decision rows S69 to S83, D35, D36, C19 and C20.
  - The two anatomy-gap rows of 23 September: the kidney-pole bridge and the sided renal pelvis.
  - The record header at its 23 September version.
- **Plans:**
  - `2026-09-23-cleanup-onto-foundation.md` and `2026-09-23-two-plane-renderer.md`.
  - The reconciliation-process line.
  - To-do items 7 and 15. Item 8 goes in commit 2.
- **Log:** the cleanup and handoff paragraphs of 23 September, and the 24 September entry.
- **Check:** `06` links the book. If the old `06` breaks links in this tree, `06` must go in this commit. The book then comes too, and commits 1 and 2 merge.
- **Committed 2026-10-17 as `5911298`** (tree `e8cbffe`): 80 files; the interim specs show as renames into the archive. On the exported tree, with the old `06`, the checker gives 0 errors. Its warnings are the one inside `alpha/`, plus the two kidney figures, which nothing references until the book arrives in commit 2. So `06` stays in commit 2, and commits 1 and 2 stay separate. Split-file builder and staging script: the session scratchpad's `commits/` folder.

Message (rewritten 2026-10-17 for a reader of the history, at the owner's direction):

```
Rebuild the next-generation CDE schema drafts on the shared definition graph

- Our draft definitions of findings, diagnoses, data elements, and measurements no longer
  live in a separate graph; they load on top of the shared definition graph in
  docs/next-gen-schema/alpha/, and our files now hold only what that graph lacks
- The diagram tools are rewritten to read the combined graph, and every diagram in the
  design documents is regenerated from it
- The design documents are revised to match, and the older standalone JSON specifications,
  with the scripts that drew them, move to docs/next-gen-schema/archive/
- The bundle checker now fails when a committed diagram differs from what the tools draw
  from the current graph
```

## Commit 2: begin the book of report patterns (23 September)

- `13-book-of-report-patterns.md` and its index entry.
- `06-next-steps.md`, unless the check above moved it.
- The log's book paragraph of 23 September.
- To-do item 8.
- **Committed 2026-10-17 as `c389aeb`** (tree `15d91cb`, 5 files). On the exported tree the checker gives 0 errors, and the only warning is the one inside `alpha/`.

Message (rewritten 2026-10-17 for a reader of the history, at the owner's direction):

```
Start a collection of worked report examples for the next-generation CDE schema

- New document docs/next-gen-schema/13-book-of-report-patterns.md: each entry takes a
  sentence or two of report language and shows, with a diagram, the definitions it relies on
- First three entries: acute pyelonephritis with an "otherwise unremarkable" kidney,
  pleural effusion with pneumonia, and a part-solid lung nodule with its solid component
- The next-steps document now describes where the work stands after the move onto the
  shared definition graph
```

## Commit 3: the lung cancer staging demonstration (14 to 16 October)

- **Document:**
  - `14-lung-staging-demonstration.md` and its index entry.
  - `lung-staging-demonstration.html`.
  - `tools/render_doc_html.py` and its row in `tools/README.md`.
- **Plans:**
  - `2026-10-14-lung-staging-demo.md`, `2026-10-14-lung-staging-demo-example.md` (superseded) and `2026-10-14-lung-staging-references.md`.
  - `2026-10-15-individual-and-group-findings.md`. The demonstration and the record link it, so it can't be a commit of its own.
- **Record:**
  - Decision rows S84 to S99, with the header fix from step 0.
  - The five anatomy-gap rows of 15 October.
- **To-do:** items 16 to 19, and the step 0 fixes to items 3 and 15.
- **Log:** the 16 October entry.
- **This plan, marked complete.**

Message (rewritten 2026-10-17 for a reader of the history, at the owner's direction):

```
Add a worked example of lung cancer staging on chest CT

- New document docs/next-gen-schema/14-lung-staging-demonstration.md: a sample chest CT
  report staging a lung cancer under the AJCC 9th edition, the CDE definitions the report
  needs written out as pseudo-code, and notes on what those definitions add to or change
  in the shared definition graph
- A standalone HTML version of the document for sharing, and a script that produces such
  a page from any document in docs/next-gen-schema/
- Decisions from reviewing the example go into the decision record, and the anatomy terms
  it needs but cannot find (bronchus, lung segments, bone, upper abdomen) go into the list
  of anatomy gaps
```

## After the series

- [ ] **Ask** before pushing `next-gen-2026` (b541b74 plus the three commits).
- [ ] Upload the lung page from the committed file. The owner runs the command, since uploads from the agent are denied. Then check anonymous retrieval: HTTP 200 and a matching sha256. Record the address in the demonstration plan's upload step and in the log. Those two edits are a small follow-up commit, which needs its own ask.
- [ ] Review the documentation. This plan and the demonstration plan are marked complete, and the to-do list matches the history.
