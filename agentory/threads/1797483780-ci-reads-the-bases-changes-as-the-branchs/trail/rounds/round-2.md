# Review round 2: 1797483780-ci-reads-the-bases-changes-as-the-branchs

```iadd
target: 628376ce, fixes be429ef8..628376ce
```

This verifying round reviewed the fix range `be429ef8..628376ce`. The range holds four commits: 9f0c6ef3 writes the correction row and rewrites the `to:` of the `add` in place, dc313f84 rewrites the rule and the changelog, fe9cb194 rewrites a test's docstring, and 628376ce is round 1's record with its close. The round worked in a `git clone --no-local` of the repository checked out at 628376ce, in its scratch directory. It read `trail/rounds/round-1.md` first, then issue #2013 through `gh issue view 2013` and `routing.md`, then the fix diff and the code that diff's sentences describe. Only after that did it open the correction row, the rest of the frame, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. `agentory/parity.json` is not declared.

Carried from round 1, not established again: round 1's probe of the body arm at the head and at GitHub's merge, `test_tmp_body_reads_the_bases_config.py`, and its result. GitHub's merge is the merge commit of the head into the base that a checkout naming no `ref:` takes. This round re-derived each verdict below itself, and it read each of the five readings the fix names at its own coordinate again.

How the readings of the checked-out tree were listed (contract rule 12). The list was built from what produces a base reading at GitHub's merge: a read, made by an arm of `skills/code-review/scripts/chain_check.py` or a reader it calls, of a file of the checkout outside the work item's directory. The round took each arm the module docstring names (`chain_check.py:9-140`) and followed every file read the arm makes. It ran `grep -n 'read_record(\|config_pairs\|declared_value\|config.json\|parity.json\|home_at\|policy_root(\|read_text(\|open(\|^def '` over `chain_check.py` and `grep -n '^def \|open(\|config\|home_at'` over `skills/code-review/scripts/pr_body.py`, and read each hit. The readings outside the work item's directory are these. The file length arm reads every counted file and the `File length` key (`chain_check.py:2541-2556`). The rule changes arm reads the `Policy root` key and each `check:` line's targets (`chain_check.py:1610-1632`). The body arm reads the two language keys (`pr_body.py:906-932`, called by `first_part` at `:935`) and the `Pull request inspection mark` key (`pr_body.py:1102`). The parity arm reads `parity.json` and its `Baseline commit` (`chain_check.py:2005-2016`). The records arm's count reads the `Small change` key (`chain_check.py:1842-1844`, `lib/small_change.py:52`). Every other file read in `compared` reads the work item's own directory: `read_item`, `_unstood` (`pr_body.py:880-903`), `lib/screenshots.py#links` and `run_path.py#section`. The declaration, trailer, broad gate and inspection arms read commits or the work item's records. That gives the five readings the fix names. The method follows the readers by hand from the arms, so a read made deeper inside a module those readers load is reached only where the round followed it.

One reading the round weighed and did not write up. This repository's own workflow runs the chain step from the checkout itself (`.github/workflows/hygiene.yml:124`). So at GitHub's merge the code of every arm was the base's too, and so was `.claude-plugin/plugin.json`. The body arm builds the inspection mark's address and the room the fold measures from that file (`pr_body.py:674`, `:1034-1060`, `:1667-1677`). The template clones the plugin outside the workspace (`templates/setup/hygiene.yml:87-99`), so in a user's repository neither is a file of the checked-out tree. In this repository the rule's decision to take the head holds as it stands. No reader of the rule or the changelog would choose otherwise for want of that sentence, so it is no finding.

How the other statements of the fact were looked for (contract rule 19). At 628376ce the round ran the close's own search, `git grep -n -i -e 'arms that read commits' -e 'arms that read the tree' -e 'the-check-runs-at-the-head' -- . ':(exclude)agentory/threads'`. It printed only the rule's `check:` line and the two cases' markers. A second search, `git grep -n -i -e "GitHub's merge" -e 'read no commit of the base' -e 'two arms' -e 'arms that read the tree' -e 'composes from the work item' -e 'only the base changed' -e 'base changed' -- . ':(exclude)CHANGELOG.md'`, printed no line outside the work item's records that states which arms read the base at GitHub's merge, other than the rule and the rewritten docstring. The docstring of `Test_main::test_a_base_change_after_the_gate_run_refuses_no_branch` (`tests/skills/test_chain_check.py:5537-5546`) names the file length arm and the rule changes arm. It names them as what that case's fixture refuses at GitHub's merge, and it does not say they are the only readings, so it holds. Inside the work item's records the search printed the two sentences under `## Nits` and the sentences the correction row names. Both searches use chosen words and are a sample: a sentence that states the fact in other words escapes them.

## Findings

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the rule at `docs/checks/the-pull-request-check.md:326-335` now names five readings: the file length arm, the rule changes arm, the body arm with the language keys and the inspection mark key, the parity arm with `parity.json`, and the records arm's count with the `Small change` key. Each matches the code at the coordinates listed above, read. The `to:` of the `add` at `frame/design.md:95` is the same text as the rule's paragraph, executed (`## Probes`). The changelog sentence at `changelog.md:3` names the same readings, and its title names a key beside a file and a test. The docstring at `tests/text/test_ci_gives_the_checks_what_they_need.py:47-54` names a file, a test or a key. The correction row at `frame/plan.md:60` opens with the correction row's words. It names G3's bullet and its body arm sentence, row S4, the `to:` and the two plan rows round 1 listed, and states the five readings in their place. The close's `answer:` owes no list of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*: the fix replaces no mechanism, mends no race, ran no mutation, and the finding carries no `recurs:` line. The fix's class is every statement of the fact, which the searches above sampled. The close named its one place outside the finding's location, the test file, on its own `location:` line, and fe9cb194 touches that file.

What matched: the change does what the issue asks, read. The issue's first *Done when* asks whether any arm reads a base change through HEAD under the merge checkout. The rule now answers with every reading the round's list holds for a user's repository, where round 1's version named two of them. The second *Done when* item, the head checkout and its case, is unchanged by the fix range.

What matched: what worked before still works, read. The fix range changes prose alone: one paragraph of `docs/checks/the-pull-request-check.md`, one module docstring and three records of the work item. The rule keeps its `check: the-check-runs-at-the-head` line at `docs/checks/the-pull-request-check.md:343`. The cases at `tests/skills/test_chain_check.py:5532` and `tests/text/test_ci_gives_the_checks_what_they_need.py:575` still carry that marker.

What matched: the fix range touches no seam that `skills/verify/SKILL.md` *The narrow command still has to be able to fail* names, read. It adds or moves no call and narrows no assertion, so no break is owed.

## Nits

| What differs | Location |
|---|---|
| The *Delivers* cell of phase 1 says that "a file or a test that only the base changed" no longer refuses the branch. The correction row at `frame/plan.md:60` adds the keys that the body arm, the parity arm and the small-change count read. | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/plan.md:37` |
| *Failure direction* names a file of the base past the `File length` limit and a test the base moved as what GitHub's merge refused. It leaves out the keys of the five readings, which the correction row adds. The direction, "the check refuses less", and its reasoning hold for those keys as well. `agentic pr-body` copies this section into the body as it stands. | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Row S5 on the real path: GitHub's runner checking out the head commit in this work item's own pull request's `hygiene` run, and the chain step resolving `origin/<base>` there | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/questions.md` Q2 | the orchestrator, through `agentic pr-wait` and the `release` job's log once the pull request opens; a person answers Q2 |
| Row S7: whether GitHub serves a fork's head commit to the checkout's fetch | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/questions.md` Q1 | a person |
| The suite over the whole tree, the repository-wide lint and the typecheck, labelled `unverified` here | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| A `python3` heredoc in `<clone>`, the round's clone at 628376ce, that joins the lines of `docs/checks/the-pull-request-check.md` from the line opening `**The workflow checks out the pull` up to its `check:` line, and compares them with the `to:` of the `add` in `frame/design.md` | `True`: the rule's paragraph and the `to:` are one text |
| `git grep -n -i -e 'arms that read commits' -e 'arms that read the tree' -e 'the-check-runs-at-the-head' -- . ':(exclude)agentory/threads'` at 628376ce | three lines: `docs/checks/the-pull-request-check.md:343` and the markers at `tests/skills/test_chain_check.py:5532` and `tests/text/test_ci_gives_the_checks_what_they_need.py:575` |
