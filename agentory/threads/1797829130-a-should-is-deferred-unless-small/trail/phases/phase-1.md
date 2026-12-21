# Phase 1: 1797829130-a-should-is-deferred-unless-small

## What this phase found

The seven operations of `frame/design.md` `## Rule changes` were written into
`docs/` by `skills/settle/scripts/rule_changes.py#apply_op`, each placed
without error, and then rewrapped by hand where the `to` text joined a line
past `tests/behaviour/test_docs_line_wrap.py`'s limit. The other statements of
the old rule were written as *Scope* items 1 to 6 and `## Removes` give them.

Departures and additions the frame did not state:

- The signals row of `skills/code-review/orchestration.md` stands under a new
  one-sentence lead, **The signals that a run is not converging**, because the
  weighing paragraph that led it is removed. The row is unchanged but for "with
  no weighing", which has no weighing to refer to any more. Judged against
  *Scope* item 2 ("the signals row stays").
- The sentence "A fix that changes no assertion owes no round of its own where
  another fix already owes one" went with the weighing paragraph. The rule of
  *Scope* item 1 states its case, a `should` judged small riding in a `must`'s
  fix pass.
- Three further places stated the old rule and were rewritten with it, outside
  the search of the plan's cell: "or before it ends the rounds" in
  `skills/implement/agentic-route.md` *Under agentic*; and "and it does not
  count" and "the round the orchestrator stopped at" in the paragraph of
  `skills/code-review/orchestration.md` opening **The run does not end on the
  condition that a round found nothing**. The proofer reads them under the
  sample of `frame/design.md` G10.
- `tests/behaviour/test_chain_hooks_hardening.py`'s case lost its assertion of
  "three finding rounds by default" and with it the words "default round count"
  of its name: it is now
  `test_the_run_owes_a_round_to_a_must_and_names_the_follow_up_file`, still the
  `check:` target of the paragraph. The case that replaces
  `test_the_review_chain_leaves_the_counts_of_rounds_to_the_run` is
  `tests/text/test_review_axes.py#test_a_should_is_deferred_unless_its_fix_is_small`.
- `tests/behaviour/test_the_inspector_inspects.py` ends its three slices at
  **A `should` is deferred unless its fix is small**, the paragraph that now
  follows the user-flow one (G12).
- `agentic rules --check` prints one line this phase did not write, "not read:
  `skills/agent-contract/SKILL.md:343`", and exits 0.

The search of the plan's cell, `git grep -P -e 'run excessive' -e 'one review'
-e 'default of three' -e 'three finding rounds' -e 'stop paying' -e 'say why
not' -e 'rung 4'` over `-- . ':!agentory/threads' ':!docs/experiments'`, piped
through `LC_ALL=C sort` and `diff` against `frame/keep-1.txt`, printed nothing
and exited 0, so the pattern finds the keep file's two known lines and no other.
The keep file is unchanged.

The suite commands: `bin/test tests/text tests/behaviour -q` printed 2331 passed
and 1 failed, `test_every_spec_directory_that_reached_the_ladder_has_an_overview`,
which fails until `gaps.md` stands and was not run again after it. `bin/test
tests/skills/test_close_blocks.py tests/skills/test_chain_check.py -q` printed
`435 passed`. `bin/agentic rules --check` printed `all 233 check lines in 83 rule
files hold.` The `Fast checks` command exited 0 after `ruff format` on one test
file.

Seen red, for the case of the paragraph of `skills/code-review/orchestration.md`,
by seven mutants, one for each fact the case pins:

```
agentic mutate skills/code-review/orchestration.md --replace "round's `target:` stay small by count with it." "round's `target:` stay." --replace ... --tests "bin/test tests/text/test_review_axes.py -x -k should_is_deferred -p no:xdist" --out <scratch>/m1
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (1.4s)
```

For the pins of `docs/running/the-run.md`. A first batch left one mutant alive,
since the citation stands twice in the file and the case pinned the wrong one;
the case was then made to name the first paragraph's own sentence:

```
agentic mutate docs/running/the-run.md --replace "is deferred unless its fix is small**. While" "is deferred**. While" --replace "takes rung 1 only where its fix is" "takes rung 1 where its fix is" --tests "bin/test tests/behaviour/test_chain_hooks_hardening.py -x -k owes_a_round -p no:xdist" --out <scratch>/m4
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

For the **Review** bullet and the raise paragraph of
`skills/implement/agentic-route.md`:

```
agentic mutate skills/implement/agentic-route.md --replace "review chain and never goes `straight to the PR`." "review chain." --replace ... --replace ... --tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -x -k 'review_bullet or raised or removes' -p no:xdist" --out <scratch>/m3
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

`<scratch>` is the builder's scratch directory of contract rule 17. The seams
the change touches are text that cases of `tests/text` and `tests/behaviour`
read, which these runs break. `skills/code-review/scripts/chain_check.py`,
`lib/small_change.py` and `agentic close` are unchanged, and their cases ran as
the plan's cell names.
