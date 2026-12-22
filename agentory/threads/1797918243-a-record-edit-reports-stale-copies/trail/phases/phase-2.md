# Phase 2: 1797918243-a-record-edit-reports-stale-copies

## What this phase found

In the commands below, `<scratch>` is this phase's scratch directory and `$D` is `agentory/threads/1797918243-a-record-edit-reports-stale-copies/frame/design.md`.

**Gaps of the frame filled.**

- Row A7 asks the command to name why a path is no record, and H1's `located` gives no reason. Gap filled: `lib/stale_copies.py#read_as` returns the same answer with one sentence of why, and `located` calls it, so the conditions stand in one place. The round reads it.
- Row A8 names a record the command cannot write. The command writes through a file beside the record, as `skills/implement/scripts/open_row.py#_replace` does and which it calls, so on POSIX a record whose own permission bits forbid writing is replaced where its directory is writable. Gap filled: no permission check of its own, the convention of the tree's record writers (`frame/plan.md` *Alternatives considered*, the row on leaving the record whole). The round reads it.
- *Scope* item 4 says each tool names the places. A keep file the same paragraph lists can stand outside the work item, where neither names anything. Gap filled: the sentence opens "In a record of the work item". The round reads it.

**Choices taken from `left to the build` rows.** `agentic replace` is classed `NO_WALK` in `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`. The unit names in the new script are `split`, `standing`, `read`, `refuse`, `parser` and `main`.

**Suites the *Verified by* cell does not name.** `bin/test tests/hooks/test_edit_leaves_copies.py tests/lib/test_stale_copies.py -q` also holds `lib/stale_copies.py`, which this phase changed.

**The real path run (*Done when* 1).** Each run was the clone's `bin/agentic replace` on `$D` in a `git clone --no-local` of the branch at 75d80ab55 under `<scratch>`, with a quoted heredoc and `git checkout -q -- .` after each replacement. `git status --porcelain` printed nothing before the first run and after the third.

```
bin/agentic replace $D <<'EOF'   # "over the milestone after the release that carries this" <<< with >>> "... after the version that carries this", then EOF
exit 0; named - `frame/plan.md` line 29: "milestone after the release that carries this"
```

```
bin/agentic replace $D <<'EOF'   # "a person meets no new step" <<< with >>> "a person meets no further step", then EOF
agentic replace: no record of the work item outside `trail/` and `inspection.md` holds the words it replaced
```

```
bin/agentic replace $D <<'EOF'   # "agentic replace" <<< with >>> "agentic swap", then EOF
agentic replace: the old text stands at 11 places in `frame/design.md`, and not at one
```

The text cases for rows A13, A14 and A15 were seen red against the three documents as they stood at c3cce5f19:

```
bin/agentic red --from c3cce5f19 --tests "bin/test tests/text/test_the_rules_have_one_owner.py -q -p no:xdist -k 'decision_after_the_frame_is_written or changed_quote_is_named or policy_states_what_agentic_replace'" skills/implement/decisions-after-the-frame.md skills/code-review/pr-first-part.md docs/running/what-a-script-gates.md
agentic red: red (exit 1 with the paths as c3cce5f19 holds them, exit 0 at HEAD a2a6217ed; 0 of 3 paths did not stand at c3cce5f19, and 0 files of HEAD's were taken out; 2.6s)
```

The units of `skills/implement/scripts/record_replace.py`, and its seams into `lib/stale_copies.py` (`read_as`, `records`, `places`, `context`) and `open_row.py#_replace`, are broken in this mutation claim:

```
bin/agentic mutate skills/implement/scripts/record_replace.py --replace 'located, why = LOOK.read_as(path)' 'located, why = (os.path.dirname(os.path.dirname(path)), "frame/design.md"), ""' --replace 'path = os.path.abspath(args.record)' 'path = args.record' --replace 'split(said.replace("\r\n", "\n"))' 'split(said)' --replace 'if len(at) > 1:' 'if False:' --replace 'if not at:' 'if False:' --replace 'new = new.removesuffix("\n")' 'new = new.rstrip("\n")' --replace 'if not old:' 'if False:' --replace 'if old == new:' 'if False:' --replace 'at = text.find(old, at + 1)' 'at = text.find(old, at + len(old))' --replace 'if "\r\n" in text:' 'if False:' --replace 'if len(places) != 1:' 'if not places:' --replace 'for other in LOOK.records(item):' 'for other in []:' --replace 'OPEN_ROW._replace(path, replaced)' 'open(path, "w", encoding="utf-8", newline="").write(replaced)' --replace 'holding = LOOK.places(item, rel, old, new)' 'holding = []' --replace 'print(LOOK.context(NAMING.format(rel=rel, item=name), holding))' 'print(NAMING.format(rel=rel, item=name))' --replace 'with open(path, encoding="utf-8", newline="") as handle:' 'with open(path, encoding="utf-8") as handle:' --tests "bin/test tests/skills/test_record_replace.py -q -x -p no:xdist" --out <scratch>/mutants-replace
agentic mutate: 16 mutants, 16 red, 0 SURVIVED, 0 with no verdict (17.8s)
```

The reasons `read_as` gives are broken in two claims. The first run of the first one left the not-absolute and the root-is-a-link mutants alive, and `tests/lib/test_stale_copies.py#Test_read_as` was written for them, seen red in the second:

```
bin/agentic mutate lib/stale_copies.py --replace 'return None, NOT_ABSOLUTE' 'return None, NO_WORK_ITEM' --replace 'return None, ROOT_IS_LINK' 'return None, NO_WORK_ITEM' --replace 'return None, NOT_MARKDOWN' 'return None, NO_WORK_ITEM' --replace 'return None, IS_INSPECTION if inner == INSPECTION else IN_TRAIL' 'return None, IN_TRAIL' --replace 'return (None, LINKED) if' 'return (None, NO_WORK_ITEM) if' --replace 'return read_as(path)[0]' 'return None' --tests "bin/test tests/skills/test_record_replace.py tests/lib/test_stale_copies.py tests/hooks/test_edit_leaves_copies.py -q -x -p no:xdist" --out <scratch>/mutants-lib
agentic mutate: 6 mutants, 4 red, 2 SURVIVED, 0 with no verdict (18.4s)
```

```
bin/agentic mutate lib/stale_copies.py --replace 'return None, NOT_ABSOLUTE' 'return None, NO_WORK_ITEM' --replace 'return None, ROOT_IS_LINK' 'return None, NO_WORK_ITEM' --tests "bin/test tests/lib/test_stale_copies.py -q -x -p no:xdist" --out <scratch>/mutants-lib-2
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (1.8s)
```

The seam from the `TOOLS` row to the script is broken in this mutation claim:

```
bin/agentic mutate skills/implement/scripts/agentic.py --replace '"skills/implement/scripts/record_replace.py",' '"skills/implement/scripts/open_row.py",' --tests "bin/test tests/skills/test_agentic.py -q -x -p no:xdist -k 'accepts_each_tool or replace_line'" --out <scratch>/mutants-tools
red: the cases failed against the mutation (exit 1) (4.9s)
```

**Account of the search for each fact the work item removed or changed.** The list is a sample, since a sentence that states a fact in none of these words is printed by none of these commands.

The orchestrator's rewrite is made with `Edit` or with `agentic replace`:

```
git grep -n -F 'with `Edit`' -- . ':!agentory/threads'
```

- `skills/implement/fold-and-reframe.md`, `tests/text/test_a_rule_reaches_the_copies_it_names.py` and the pin of the framer's sentence in `tests/text/test_the_rules_have_one_owner.py`: the framer's rewrite, which *Scope* *Out* keeps on `Edit`.

A record edit can get the look from the command as well as from the hook:

```
git grep -c -F 'edit-leaves-copies' -- . ':!agentory/threads'
git grep -c -F 'PostToolUse' -- . ':!agentory/threads'
git grep -c -F 'stale-copies' -- . ':!agentory/threads'
```

- `README.md`, `README.ko.md`, `SECURITY.md`, `CONTRIBUTING.md`, `hooks/hooks.json`: they describe the hook and its registration, which did not change, and none calls it the one look.
- `agentory/follow-up.md`: its rows weigh the hook by the hook's own notes (*Scope* *Out*).
- `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `tests/hooks/test_edit_leaves_copies.py`: the hook's registration and behaviour.
- `docs/running/what-a-script-gates.md`, the hook's row: states what the hook reads, unchanged.

The look's units stand in `lib/stale_copies.py`, and `read_as` reads on the way up:

```
git grep -nE '_located|Test__located' -- . ':!agentory/threads'
git grep -n -F '`located`' -- . ':!agentory/threads'
git grep -nF 'stale_copies.located' -- . ':!agentory/threads'
```

- `tests/lib/test_stale_copies.py` `Test_located`, and `tests/skills/test_chain_check.py`'s case on `located`: the new class name, and an unrelated field of the chain check.
- `skills/code-review/scripts/chain_check.py`, `tests/github/test_finding_counts.py`, `tests/skills/test_chain_check.py`: their `located` is a finding's paths.
- `lib/stale_copies.py` and `hooks/edit-leaves-copies.py`: `located` still answers what these sentences say.

`agentic` holds a `replace` subcommand:

```
git grep -c -F 'status-cell' -- . ':!agentory/threads'
```

- `agents/crafter.md`, `skills/implement/SKILL.md`, `skills/implement/decisions-after-the-frame.md`, `skills/implement/scripts/status_cell.py` and its cases: they state the Status cell's command, not a list of subcommands.
