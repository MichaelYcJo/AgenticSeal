# Review round 3: 1797777084-crafter-opens-its-step

```aicd
target: 843c7fed4, fixes 35b80089b..843c7fed4
```

In this record, `<root>` is the repository's root, `<scratch>` is this round's scratch directory, and `<clone>` is the `git clone --no-local` of the repository at `843c7fed4` inside it, with the worktree's `.venv` copied in. The issue was read with `gh issue view 2057`. This round reviews the fix diff, `35b80089b..843c7fed4`: `403d7a5d6`, which adds round 2's record and rewrites the third cell of the first `## Removes` row of `frame/design.md` with its correction row; `e739d5acd` for round-2#1; `94ce08b10` and `3682729d6` for round-2#2; and `843c7fed4`, which adds round 2's closes and two rows to `frame/plan.md` *Judgments of the run*.

Carried from rounds 1 and 2 as coordinates, not verdicts: where `probe.py#_read` collects the plugin directories and where `probe.py#_where` decides a path, and that `trail/phases/phase-2.md:9` is a phase record true of its own commit. The fix pass's `agentic red` run, its nine mutants and its re-run of the probe over the issue's session and Owlery's 71 crafters are read as claims. This round did not run them again. It wrote round-2#1's probe again from round 2's `## Probes` row and ran it, with three more cases, once.

During the round the worktree held uncommitted edits of `frame/plan.md` and `gaps.md`: a row of *Judgments of the run* on whether S5's run stands, and the S5 row of `gaps.md` closed on that run. They stand beyond the target. This round read the records at `843c7fed4` and judged neither edit. The spawn prompt gives that run's standing to the orchestrator.

## Findings

This round opens no finding.

## Confirmations

```aicd
confirms: round-2#1
```
What holds: a preload whose base directory stands under `.claude/skills/` no longer adds a plugin directory (`probe.py:244`). Round 2's case 2, written again and run against `<clone>`, now prints the tree's `.claude/skills/deploy/SKILL.md`, its `.claude/settings.json` and `lib/a.py` each as "the tree" (`## Probes`, row 1, case c1). The fix adds a condition on what enters `plugins` and replaces no way `_where` decides. It fixes no race. Its one surviving mutant, the cache guard of `probe.py:244` removed, is equivalent, as the `answer:` says. The `answer:` gives a different reason: it says a cache base's plugin root is a directory under `plugins/cache/<marketplace>/<plugin>/<version>`. `probe.py:191-193` returns the string `installed <version>` for a cache base, so the mutant adds that string to `plugins`, and no absolute path a `Read` names starts with it. Each path into and out of the unit that the `recurs:` line of round-2#1 owes is listed in the `answer:`, and a case holds each one. The round's probe also ran cases that no fixture holds. A plugin directory outside the cache, preloaded beside a project's skill, still prints its files as the plugin directory's (case c2). A plugin directory under a user's `.claude/` that is not `.claude/skills/` still counts as one (case c3). A project skill in a subdirectory's `.claude/skills/` prints as the tree's, by its path from the tree (case c4). H2, as the correction rows of `frame/plan.md` *Judgments of the run* that correct H2 alone state it, holds at the target (executed and read).

```aicd
confirms: round-2#2
```
What holds: the S5 row of `gaps.md` names the correction row that corrects G2, G4, G16 and S5, and only `frame/plan.md:68` corrects those four statements. The third cell of the first `## Removes` row names the correction row that corrects H1 and that row, and only `frame/plan.md:69` corrects both. The `## Removes` row was rewritten in place, and `frame/plan.md:72` is its correction row, as `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* has a rewrite of `## Removes` stand. The docstring of `test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill` names the same row by the same statements. A search for a reference to a row by its place, in wordings wider than the finding's, printed `frame/plan.md:72`, which quotes the old cell, and `trail/phases/phase-2.md:9`, the phase record round 2 left as it stands (`## Probes`, row 2). That search is a sample of the wordings (executed and read).

What matched: the fix diff keeps what the issue asks. *Asked* item 1 and the second *Done when* item read a crafter's context through the probe, and the probe now gives the tree's own files under `.claude/` to the tree. Case c1 of the round's probe shows this (executed).

What matched: what worked before still works across the fix diff. A cache path, a path under a plugin directory outside the cache, a path under a root and any other path are each decided as before. The `Skills loaded from:` line still prints each base's directory (`probe.py:241`, and the line printed in each case of `## Probes`, row 1). `uvx ruff check` and `uvx ruff format --check` over the three Python files the diff changes exited 0 (`## Probes`, row 3) (executed).

What matched: the tests protect the fix diff's one seam, `probe.py#_read` handing `plugins` to `probe.py#_where`. The new case `test_a_skill_of_the_project_or_the_user_names_no_plugin_directory` asserts the four rows as the tree's or outside the tree, and asserts that "the plugin directory" is printed nowhere. Without the new condition, round 2's probe printed `.claude/skills/deploy/SKILL.md` as the plugin directory's. The break of the guard is therefore settled by reading, and it agrees with the fix pass's `agentic red` claim. The case covers a kind of base that no other case of its group holds (read). The other changes of the diff are a docstring of `tests/text/test_a_moved_rule_leaves_its_definition.py` and records, and they touch no seam.

## Nits

| What differs | Location |
|---|---|
| The correction row of 2026-12-21 that adds the `.claude/skills/` rule to H2 says "H2 holds as the correction row that corrects H2 alone states it". That row also corrects H2 alone, so two rows fit the description: `frame/plan.md:71`, which is meant, and the row itself. Its `holds` cell also cites another correction row in place of stating H2 whole. A later row that corrects H2 alone would add a third row the words fit. This is the way round-2#2's reference went stale | `agentory/threads/1797777084-crafter-opens-its-step/frame/plan.md:74` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether S5's run, taken on the tree of `4b2d04f77`, stands after the fixes, and the closed S5 row and *Judgments of the run* row that the worktree held uncommitted during this round. The spawn prompt gives this to the orchestrator's row after the run, and both edits stand beyond the target | `agentory/threads/1797777084-crafter-opens-its-step/gaps.md:8`, `frame/design.md` H4 | the orchestrator |
| Whether Claude Code prints "Base directory for this skill:" for a source that is neither a plugin directory nor a `.claude/skills/` directory, such as a command under `.claude/commands/`. Such a base would still count as a plugin directory at `probe.py:244`. Only transcripts outside this round's directories can settle it, so the round did not open any | `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py:244` | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at `843c7fed4`, labelled `unverified`: contract rule 2 gives the broad run to the orchestrator. The round ran only its probe, its search and the narrow lint of `## Probes` | the tree at `843c7fed4` | the orchestrator's broad run |
| Whether the crafter cases of `evals/behaviour/crafter/` still pass under the cut. A run spawns agents, which a round does not do, and `frame/design.md` G19 says no edit owes one | `evals/behaviour/crafter/` | the orchestrator |
| Whether the owner meant `skills/implement/SKILL.md` itself to be split into files | `frame/questions.md` Q1 | a person, Q1 |

## Probes

| Command | Result |
|---|---|
| `<clone>/.venv/bin/python -m pytest -q -s -p no:cacheprovider test_tmp_round3_probe.py` in `<scratch>`, run once against `<clone>`'s `probe.py`. Case c1 is round 2's case 2 written again: a crafter whose `cwd` is the tree, with a preload from the cache and one of its tree's `.claude/skills/deploy`, reads that skill's `SKILL.md`, the tree's `.claude/settings.json` and `lib/a.py`. Case c2 has a preload of a plugin directory outside the tree and the cache, beside a project's skill. Case c3 has a plugin directory under a user's `.claude/plugins/marketplaces/` and outside the cache. Case c4 has a skill of `sub/.claude/skills/x` in the tree and two skills of the user | exit 0, 4 passed. c1: `` `.claude/skills/deploy/SKILL.md` \| whole \| the tree ``, `` `.claude/settings.json` \| whole \| the tree `` and `` `lib/a.py` \| whole \| the tree ``. c2: `` `skills/implement/SKILL.md` `` and `` `skills/verify/SKILL.md` ``, each `whole \| the plugin directory`, and `` `.claude/skills/deploy/SKILL.md` \| whole \| the tree ``. c3: `` `skills/implement/SKILL.md` `` and `` `skills/verify/SKILL.md` ``, each `whole \| the plugin directory`. c4: `` `sub/.claude/skills/x/SKILL.md` \| whole \| the tree `` and the two skills of the user as one row, `` \| 2 \| `SKILL.md` \| whole \| outside the tree ``, which is the basename the probe gives every path outside the tree. Each case printed its `Skills loaded from:` line with each base's directory |
| `git grep -n -i -E "last correction row\|latest correction row\|previous correction row\|correction row (above\|below\|before\|after)\|(first\|second\|third\|last) row of .*Judgments\|row (above\|below) (it\|this)\|the (last\|latest) row" 843c7fed4 -- agentory/threads/1797777084-crafter-opens-its-step tests docs/experiments ':!agentory/threads/1797777084-crafter-opens-its-step/trail/rounds'` in `<root>` | under the work item: `frame/plan.md:72` and `trail/phases/phase-2.md:9`. Under `tests/`: lines on table rows of other subjects, none of which names a correction row |
| `uvx ruff check` and `uvx ruff format --check` over `probe.py`, `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py` in `<clone>` | each exited 0 |
