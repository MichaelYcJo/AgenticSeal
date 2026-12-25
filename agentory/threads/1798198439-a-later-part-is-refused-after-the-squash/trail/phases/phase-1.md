# Phase 1: 1798198439-a-later-part-is-refused-after-the-squash

## What this phase found

**The frame holds, but for one command it names.** `frame/design.md` S15 and `frame/plan.md` *Operational impact* say the new reading runs `git show <commit>:<path>`. `lib/earlier_part.py#texts` runs `git cat-file blob <commit>:<path>`, because `git show` of a directory exits 0 and H1 gives only a commit "that holds a file". H1 is built as stated. The case is `tests/lib/test_earlier_part.py`, `test_refuses_a_directory_at_the_path`; the mutation below that puts `show` back turns red.

**Gap: H2 says "that shared commit" and several can hold the record.** The first in git's order is taken (`lib/earlier_part.py#held_target`), following H1's order. The next round reads it.

**Choices taken from `left to the build` rows.** `lib/earlier_part.py` holds `texts`, `held_target` and `holds_close`; the two judgments take `read(text) -> (record, errors)`, the shape of `chain_check.py#round_of`, so phase 2 adds its memo judgment beside them over `texts`. The check asks once for each `fixed` finding, and `lib/gitcmd.py#one_run` keeps git's answers. The D7 refusal ends "a `fixed` names a commit on this branch, or one that this record, as written here, names in a commit HEAD shares with the base". The policy paragraph is the one opening **What an earlier part of the work item merged** in `docs/checks/the-pull-request-check.md`, and it states D1's wrong allow. A search for other words of R1 (`git grep -n -i -e orphan -e 'on this branch' -e 'commit is on' -- skills docs agents lib`) showed no further statement of the old rule; the lines on a squash orphaning a cited commit in `docs/layout/` are about citations and stand.

**For phase 2.** `tests/lib/test_earlier_part.py` needs a `Test_<name>` class for each new public function, and `agentic layout --check tests` refuses a class that names no top-level definition of its `TARGET`.

Each case that a later part passes is seen red against the code before the change. The case `test_refuses_to_pass_a_held_close_of_a_path_outside_the_records` with a path outside the records passes on that code, and the `any` mutation of `chain_check.py` below holds it.

```
bin/agentic red --from 3ea4be057 --tests "bin/test tests/skills/test_chain_check.py -q -p no:xdist -k 'accepts_a_later_part or accepts_a_third_part or accepts_two_rounds or accepts_one_of_several or later_part_with_no_round or unconfirmed_close or held_close_of_a_path or held_close_on_a_branch'" skills/code-review/scripts/chain_check.py
agentic red: red (exit 1 with the paths as 3ea4be057 holds them, exit 0 at HEAD 1ff6b94d4; 0 of 1 paths did not stand at 3ea4be057, and 0 files of HEAD's were taken out; 28.3s)
```

Mutations of `lib/earlier_part.py`, seen red: the shared commits replaced by the base's tip and cut to the first, each exit-code guard, `show` for `cat-file blob`, the refused-record guard, the `target` comparison, and each member of a close's comparison.

```
bin/agentic mutate lib/earlier_part.py --replace 'for commit in listed.stdout.split():' 'for commit in [base]:' --replace 'for commit in listed.stdout.split():' 'for commit in listed.stdout.split()[:1]:' --replace 'if shown.returncode == 0:' 'if True:' --replace 'if listed.returncode:' 'if False:' --replace '"cat-file", "blob", f"' '"show", f"' --replace 'if not errors:' 'if True:' --replace 'if record.target == target' 'if True' --replace 'return finding.number, finding.verdict, finding.located, finding.paths' 'return finding.verdict, finding.located, finding.paths' --replace 'return finding.number, finding.verdict, finding.located, finding.paths' 'return finding.number, finding.located, finding.paths' --replace 'return finding.number, finding.verdict, finding.located, finding.paths' 'return finding.number, finding.verdict, finding.paths' --replace 'return finding.number, finding.verdict, finding.located, finding.paths' 'return finding.number, finding.verdict, finding.located' --tests "bin/test tests/lib/test_earlier_part.py tests/skills/test_chain_check.py -x -q -p no:xdist -k 'texts or held or later_part or third_part or two_rounds or shared or join or holds_close'"
agentic mutate: 11 mutants, 11 red, 0 SURVIVED, 0 with no verdict (41.7s)
```

Mutations of `skills/code-review/scripts/chain_check.py`, seen red, the seams into `lib/earlier_part.py` among them (`held_close`'s call replaced by `False`, `records`' call of `held_target` taken out): the ancestor guard of a close and of the `target:`, the held close's pass, the D5 `all`, the held close's `in_records` branch, and each of `follows`, `merge_owing` and the small-change count read from the old `target:`.

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace 'if f.verdict[0] != FIXED or GITCMD.is_ancestor(root, f.verdict[1], "HEAD"):' 'if f.verdict[0] != FIXED:' --replace 'return reader.holds_close(root, base, here.path, read, f)' 'return False' --replace 'if kind != FIXED or held:' 'if kind != FIXED:' --replace 'return all(under(q, item) for q in f.paths)' 'return any(under(q, item) for q in f.paths)' --replace 'if (last.path, f.number) in held_closes:' 'if False:' --replace 'if since is not None and not GITCMD.is_ancestor(root, since, "HEAD"):' 'if since is not None:' --replace 'since = reader.held_target(root, base, last.path, read, since) or since' 'since = since' --replace 'follows(root, since, base, item)' 'follows(root, last.target, base, item)' --replace 'else merge_owing(root, since, base, item)' 'else merge_owing(root, last.target, base, item)' --replace 'tail = reader.read(root, home, item, since, base)' 'tail = reader.read(root, home, item, last.target, base)' --tests "bin/test tests/skills/test_chain_check.py -x -q -p no:xdist -k 'held or later_part or third_part or two_rounds or shared or join or unconfirmed'"
agentic mutate: 10 mutants, 10 red, 0 SURVIVED, 0 with no verdict (94.7s)
```

The phase's suites, at the last code commit.

```
bin/test tests/lib/test_earlier_part.py tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/lib/test_core.py -q
822 passed in 35.30s
bin/test tests/text tests/behaviour -q
2467 passed, 31 skipped, 1 warning in 10.74s
```

`uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check` exited 0 at the same commit.
