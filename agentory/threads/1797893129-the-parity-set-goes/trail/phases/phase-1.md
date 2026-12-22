# Phase 1: 1797893129-the-parity-set-goes

## What this phase found

The frame held against the tree, and no statement of it was found false.

**Choices taken from `left to the build` rows** (`frame/plan.md` *Alternatives considered*), for the round's proofer:

- Heading levels of `docs/running/the-routing-declaration.md`: *The two arms* and *Review arm* became one `## The review arm`, and *The declaration, and where the check went* became `###` under it. Grounds: *Scope* item 7 leaves the document the review arm alone.
- Comments: the Windows example path in `lib/optin.py` names `agentory\config.json`.

**Removals and renames the frame did not name**, for the framer and the round:

- `tests/skills/test_chain_check.py`: the helper `stop_reader` and the `originals` parameter of `test_names_each_grown_file_after_the_reason_the_check_stopped` went, since `originals_of` was their one subject. `test_names_each_grown_file_on_stderr_where_an_arm_raises` raises from `body` in its place.
- `tests/lib/test_fields.py`: the confirms case is now `test_accepts_confirms_lines_between_the_target_and_the_verdict`, since its old name stated the removed line.
- The paragraph `docs/checks/the-pull-request-check.md` lost also said that a diff the check cannot read ends it with exit 2. `chain_check.py#_checked` still does that (`cannot diff against`), and the sentence went with the parity rule it stood in. Judged against *Rule changes* of `frame/design.md`, which removes the two rules.

**For phase 2:**

- Between the phases `skills/code-review/SKILL.md` *The record* still lists a migration's walk line that `docs/forms/the-round-record.md` no longer names, and the proofer's and inspector's definitions still ask for an `original:` line the grammar refuses, as `frame/plan.md` *Alternatives considered* expects.
- `frame/keep-2.txt` holds the line of the older-record case in `tests/lib/test_fields.py`.

**Runs on the real path**, in a clone of the branch at 9f95bc70c, `<scratch>` being this phase's scratch directory. The clone held a committed `agentory/parity.json` and a committed `trail/rounds/round-1.md` with no `original:` line.

```
python3 skills/code-review/scripts/chain_check.py --baseline d5a1c291f
```

It exited 0 as a run that observed no pull request. Its refusal lines, neither of which names `parity.json` or an `original:` line:

```
agentory/threads/1797893129-the-parity-set-goes/inspection.md:0  the work item is not cleared: git carries no inspection file; the inspector writes it from `templates/records/sdd-inspection.md`, spawned after the preflight
agentory/config.json:0  `Test runner` names `broad gate`, the check that runs the broad gate on the pull request's head, so this check reads no `trail/gate.md` and refuses none, and `agentic pr-wait` and `agentic pr-merge` read that check
```

The check as `36d6582a2` holds it, run over the same clone with `python3 <scratch>/old/skills/code-review/scripts/chain_check.py --root <scratch>/clone --baseline d5a1c291f`, printed a line opening:

```
agentory/threads/1797893129-the-parity-set-goes/trail/rounds/round-1.md:3  no `original:` line in the round block: `agentory/parity.json` declares a migration
```

After a new commit adding `original: 0123456789abcdef` to the round block, the first command printed:

```
agentory/threads/1797893129-the-parity-set-goes/trail/rounds/round-1.md:5  `original: 0123456789abcdef` is no field of a round block, which takes `target:`, each written `<key>: <value>`
```

**The older-record case**, `tests/lib/test_fields.py#Test_read.test_refuses_a_line_that_is_no_field_of_its_kind`, seen red against the parent:

```
bin/agentic red --from 36d6582a2 --tests "bin/test tests/lib/test_fields.py -q -p no:xdist -k test_refuses_a_line_that_is_no_field_of_its_kind" lib/fields.py
agentic red: red (exit 1 with the paths as 36d6582a2 holds them, exit 0 at HEAD 9f95bc70c; 0 of 1 paths did not stand at 36d6582a2, and 0 files of HEAD's were taken out; 0.7s)
```

**Seams broken** in `chain_check.py#_checked`: the call to `unread` with the chained items (noticed by `test_names_a_line_it_did_not_read_as_a_notice_and_keeps_the_exit`, as was the dropped `chained.append`) and the call to `inspection` (by `test_names_a_near_opener_and_reads_no_verdict`), all in `tests/skills/test_chain_check.py`:

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace "                chained.append(item)
" "                pass
" --replace "            gate += inspection(root, item, args.baseline, notices)
" "" --replace "            notices.extend(unread(routing, root, item, item in chained))
" "            notices.extend(unread(routing, root, item, False))
" --tests "bin/test tests/skills/test_chain_check.py -q -x -p no:xdist" --out "<scratch>/mutants-chain"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (142.4s)
```

**Suite run at the close**, 1138 passed: `bin/test` over `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `test_docs_line_wrap.py`, `test_release_hygiene.py`, `test_the_inspector_inspects.py`, `test_the_pull_request_language_is_the_repositorys.py` and `test_waiver_decided_at_start.py` of `tests/behaviour/`, `tests/lib/test_config.py`, `test_fields.py`, `test_optin.py` and `test_routing.py`, `tests/skills/test_chain_check.py`, and `test_a_declaring_repository_takes_no_broad_run.py`, `test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py` and `test_the_direct_answer_owes_the_inspectors_record.py` of `tests/text/`.
