# Phase 2: 1798198439-a-later-part-is-refused-after-the-squash

## What this phase found

**The frame holds.** `lib/earlier_part.py#holds_closed_row` compares the `item:` and `closure:` values of a row over `texts`, with `lib/gaps.py#check_text` as the reader. A shared copy of `gaps.md` with a line that reader refuses holds nothing, as `frame/plan.md` *Operational impact* states of a record.

**Choices taken from `left to the build` rows.** `gate_records.py#closings` takes `base` as a last argument, and `Closings` takes the held reading as an argument that defaults to "not held". So `agentic close-row`, which calls `Closings.commit`, reads no shared commit, as *Scope* leaves it. A row whose commit git reads as no commit or as several is held the same way as one HEAD does not descend from, since H3 names every commit that "does not resolve as one HEAD is or descends from". A git that gives the new reading no answer is caught where the commit's own reading is, so the row is named as not read and the arm exits 1. No further statement of R2 was found by `git grep -n -i -e "commit of the work item's branch" -e "run's commit" -e "off the branch" -- skills docs lib templates agents`: `skills/implement/SKILL.md` *A closed row's `closure:` line names exactly what closed the item* is about the row as it is written, which stands.

The S11 cases are seen red against the code before the change. The S12 and S15 cases pass on that code, and the mutations below hold them.

```
bin/agentic red --from 0602113ce --tests "bin/test tests/skills/test_gate_records.py -q -p no:xdist -k 'accepts_the_earlier_parts_row'" skills/verify/scripts/gate_records.py
agentic red: red (exit 1 with the paths as 0602113ce holds them, exit 0 at HEAD fd2899c87; 0 of 1 paths did not stand at 0602113ce, and 0 files of HEAD's were taken out; 5.2s)
```

Mutations of `lib/earlier_part.py#holds_closed_row`, seen red: the comparison cut to the `closure:` value, to the `item:` value, and replaced by `True`.

```
bin/agentic mutate lib/earlier_part.py --replace $'return any(\n        (held.item, held.closure) == (row.item, row.closure)' $'return any(\n        held.closure == row.closure' --replace '(held.item, held.closure) == (row.item, row.closure)' 'held.item == row.item' --replace '(held.item, held.closure) == (row.item, row.closure)' 'True' --tests "bin/test tests/lib/test_earlier_part.py tests/skills/test_gate_records.py -x -q -p no:xdist -k 'holds_closed_row or earlier_parts_row or base_does_not_hold or reader_refuses or new_reading'"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (8.3s)
```

Mutations of `skills/verify/scripts/gate_records.py`, seen red, the seams into `lib/earlier_part.py` and `lib/gaps.py` and from `main` among them: the memo reader's errors dropped, each of the two held answers taken out, the off-branch refusal replaced by a pass, `args.base` not handed to `closings`, and `gitcmd.Failed` no longer caught.

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace 'return memo, memo.errors' 'return memo, []' --replace $'if held():\n                    return None' $'if False:\n                    return None' --replace 'return None if held() else OFF_BRANCH.format(commit=name)' 'return OFF_BRANCH.format(commit=name)' --replace 'return None if held() else OFF_BRANCH.format(commit=name)' 'return None' --replace 'found += closings(r, root, item, rel, args.base)' 'found += closings(r, root, item, rel)' --replace $'        except gitcmd.Failed as unanswered:\n            return COMMIT_UNREAD' $'        except ZeroDivisionError as unanswered:\n            return COMMIT_UNREAD' --tests "bin/test tests/skills/test_gate_records.py -x -q -p no:xdist -k 'earlier_parts_row or base_does_not_hold or reader_refuses or new_reading'"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (19.5s)
```

The phase's suites, the first at the last commit of code and tests and the second with the document commit after it.

```
bin/test tests/skills/test_gate_records.py tests/lib/test_earlier_part.py tests/skills/test_close_row.py -q
218 passed in 4.57s
bin/test tests/text tests/behaviour -q
2469 passed, 31 skipped, 1 warning in 12.18s
```

`uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check` exited 0 on the tree of the document commit.
