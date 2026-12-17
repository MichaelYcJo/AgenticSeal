# Phase 2: 1797469223-the-readers-take-the-aicd-spellings

## What this phase found

**The frame holds, as its correction row corrects it.** The tree at HEAD matched `frame/design.md` G4 and G8: `chain_check.py` held one key in one constant and read the pull request's own commits, `no_item_commits.py` held `IADD-Routing` and `Seal-Routing`, and `git grep -n -I -i 'built-by'` printed no line outside this work item's own directory. The judged document is `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**Gaps of the frame filled.** Each is a choice no other person or program breaks on, filled with the choice the frame's decisions point to. Reader: the proofer.

- `chain_check.py` keeps `TRAILER = "IADD-Routing"` as the key a session writes and adds `KEYS = (TRAILER, "AICD-Routing")` as the keys it reads, the pair H2 states for blocks. `tests/behaviour/test_waiver_decided_at_start.py` and `tests/text/test_settle_reads_before_it_removes.py` spell the trailer a text must name from `TRAILER`, and that is a writer's key, so it stays one.
- A trailer is read as `(commit, key, value)`, and the three messages that quote a commit's line, `UNDECLARED_TRAILER`, `LOCAL_TRAILER` and `NO_WORK_ITEM_TRAILER`, take the key as a format field. Git prints the key as the commit holds it (G5), so a commit carrying `aicd-routing:` is quoted `aicd-routing:`, as H4 asks. The two messages that name the trailer without quoting a commit, `PRINTED_TRAILERS` and the arm's docstring, name both keys.
- `skills/settle/scripts/settle.py`'s `NO_ITEM_HEADING` is reflowed on its lines, since the third key made one line 104 columns wide. `skills/settle/SKILL.md` is rewrapped to the 88 columns `tests/behaviour/test_docs_line_wrap.py` holds.
- `templates/setup/hygiene.yml`'s two comments are the *Scope* item 7 pair: the one on the review-chain step names both keys, and the one on a copy left after a switch to local says the commits of a local-mode session carry neither. The second states what a writer does, and the change is only the added key.
- Texts G10 sorts as stating what a party writes were left as they stand, and no further text stating what a reader takes was found by reading the files that name `IADD-Routing` at HEAD (`git grep -n -I 'IADD-Routing' -- ':!agentory' '*.md' '*.py' '*.yml'`).

**What the build found about each case.** The cases that pin a message changed with it: `UNDECLARED_TRAILER`, `LOCAL_TRAILER` and `NO_WORK_ITEM_TRAILER` are called with `key=`, the two cases that pin the words of `PRINTED_TRAILERS` read the new words, and each asserts what it asserted. Two new cases passed against the old code on first writing, the one accepting a declared item under `AICD-Routing` and the one of a commit its author did not commit, because the old reader read no `AICD-Routing` line and so judged nothing. Each now first asserts that `routing_trailers` reads the session's own commit, which the old code does not, and so is red there.

**Seen red.** Each new case, run against the three files as `76b971d2` holds them:

```
bin/agentic red --from 76b971d2 --tests "bin/test tests/skills/test_chain_check.py tests/skills/test_no_item_commits.py tests/skills/test_settle.py -p no:xdist -q -k 'new_key or new_routing or under_the_new or both_keys or routed_under'" skills/code-review/scripts/chain_check.py skills/settle/scripts/no_item_commits.py skills/settle/scripts/settle.py
agentic red: red (exit 1 with the paths as 76b971d2 holds them, exit 0 at HEAD c096b0cf; 0 of 3 paths did not stand at 76b971d2, and 0 files of HEAD's were taken out; 6.5s)
```

The run listed 7 failures at the base, the seven new cases of the three test files.

**Mutation claims.** The units this phase adds are `chain_check.py`'s `KEYS` and the key carried through `routing_trailers` and `trailer_findings`, `no_item_commits.py`'s `KEYS` and `settle.py`'s heading. In one call, `agentic mutate` broke `KEYS` back to the one key, the key `routing_trailers` returns (to `TRAILER`), the key each of the three messages is formatted with (to `TRAILER`), the words of `PRINTED_TRAILERS` (back to the first key), and a guard of the line read. Six were red under `tests/skills/test_chain_check.py` and one survived, the guard `if key.strip() and value.strip()`: git gives every trailer line a key, so the key's test was unreachable. The build removed it in `42608125` and broke the remaining test of the line, `if value.strip()` to `if True`, which is red under `Test_routing_trailers`:

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace 'KEYS = (TRAILER, "AICD-Routing")' 'KEYS = (TRAILER,)' --replace 'found.append((sha.strip(), key.strip(), value.strip()))' 'found.append((sha.strip(), TRAILER, value.strip()))' --replace 'NO_WORK_ITEM_TRAILER.format(sha=sha[:8], key=key)' 'NO_WORK_ITEM_TRAILER.format(sha=sha[:8], key=TRAILER)' --replace 'LOCAL_TRAILER.format(sha=sha[:8], key=key, item=value)' 'LOCAL_TRAILER.format(sha=sha[:8], key=TRAILER, item=value)' --replace 'UNDECLARED_TRAILER.format(sha=sha[:8], key=key, item=value)' 'UNDECLARED_TRAILER.format(sha=sha[:8], key=TRAILER, item=value)' --replace '+ " or ".join(f"`{key}`" for key in KEYS)' '+ " or ".join(f"`{key}`" for key in KEYS[:1])' --replace 'if key.strip() and value.strip():' 'if value.strip():' --tests "bin/test tests/skills/test_chain_check.py -p no:xdist -x -q" --out "<scratch>/mut-chain"
agentic mutate: 7 mutants, 6 red, 1 SURVIVED, 0 with no verdict (350.1s)
```

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace '            if value.strip():
                found.append' '            if True:
                found.append' --tests "bin/test tests/skills/test_chain_check.py -p no:xdist -x -q -k Test_routing_trailers" --out "<scratch>/mut-chain2"
red: the cases failed against the mutation (exit 1) (8.2s)
```

The settle's reader and heading, each in its own call, are red under the cases of `tests/skills/test_no_item_commits.py` and `tests/skills/test_settle.py`, `Test_listing::test_accepts_the_trailer_under_the_new_key` and `Test_report::test_a_commit_under_the_new_routing_key_is_read_as_under_the_old_one`:

```
bin/agentic mutate skills/settle/scripts/no_item_commits.py --replace 'KEYS = ("IADD-Routing", "AICD-Routing", "Seal-Routing")' 'KEYS = ("IADD-Routing", "Seal-Routing")' --tests "bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -p no:xdist -x -q" --out "<scratch>/mut-noitem"
red: the cases failed against the mutation (exit 1) (23.4s)
```

```
bin/agentic mutate skills/settle/scripts/settle.py --replace '"carries no `IADD-Routing`, `AICD-Routing` or `Seal-Routing` trailer "' '"carries no `IADD-Routing` or `Seal-Routing` trailer "' --tests "bin/test tests/skills/test_settle.py -p no:xdist -x -q -k new_routing" --out "<scratch>/mut-settle"
red: the cases failed against the mutation (exit 1) (3.1s)
```

The break of the seam between `chain_check.py` and git's trailer parser is the first mutant of the first call, and the seam between `settle.py` and `no_item_commits.py` is the second call.

**Suites.** The commands of the plan's *Verified by* cell: `bin/test tests/skills/test_chain_check.py tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q` and `bin/test <files> -q` on each further test file that `git grep -l -F -e <path> -- tests` lists for the changed files (`chain_check.py`, `no_item_commits.py`, `settle.py`, `skills/settle/SKILL.md`, `templates/setup/hygiene.yml` and the four documents of `## Rule changes`) ran 1,775 cases, with 23 skipped, and exited 0 at HEAD `92f722d0`. The first run of them failed `tests/behaviour/test_docs_line_wrap.py` for `skills/settle/SKILL.md`, which the rewrap repaired. `tests/e2e/teammate/test_teammate_flow.py`, which names `templates/setup/hygiene.yml`, ran separately and passed 8 cases, and `tests/workflows.py` is a helper of cases and holds none. The `Fast checks` command ran once over the tree at that commit: ruff check, ruff format check, `bin/agentic layout --check tests` and `bin/agentic rules --check` each exited 0. The broad gate is the orchestrator's.

**The run on the real path (S9, S10, S14, S15).** In a clone of the branch under the scratch directory, on a branch no declaration names, three commits carried `AICD-Routing: 1799999999-not-declared`, `AICD-Routing: no work item` and `AICD-Routing: 1792000000-a-routed-item`. `python3 skills/code-review/scripts/chain_check.py --baseline <the clone's HEAD before them>`, with `GITHUB_EVENT_PATH` naming a file `{"pull_request": {"draft": false}}`, judged it as a ready pull request, exited 1, quoted the first and third commit under `AICD-Routing: <id>` and printed the second. `bin/agentic settle --released-at <that branch>` exited 0 and listed the second commit, `chore: scratch b  (carries `AICD-Routing: no work item`)`, and neither of the others. `git grep -n -I -i 'built-by'` outside this work item's directory printed no line. The event file stands in for GitHub's payload. The plan's cell names a declared work item, and a first run on the branch the work item's own declaration names, at `42608125` before the last two commits, printed the same two trailer lines and three more lines about this work item's own missing round records, which are no trailer's. The run at HEAD was made on an undeclared branch so that exit 1 is the trailers' alone.

**Departures from the frame.** None beyond the gaps above. `changelog.md` was committed in `42608125`, one commit before the commits that close the phase, since the first `git add -A` held it; it holds the phase's final text.
