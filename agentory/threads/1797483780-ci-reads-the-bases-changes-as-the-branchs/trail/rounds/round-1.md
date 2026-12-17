# Review round 1: 1797483780-ci-reads-the-bases-changes-as-the-branchs

```iadd
target: be429ef8 against release/next
```

This round reviewed `4a14bf82..be429ef8` in a `git clone --no-local` of the repository at the branch's HEAD. It read issue #2013 through `gh issue view 2013` and `routing.md`, then the diff and the code it calls, before it opened any other record of the work item. One search of stage 1, for the rule's marker `the-check-runs-at-the-head`, printed two lines of `frame/design.md` (H2 and the `check:` line of `## Rule changes`), and the round read nothing else of the frame before stage 2. No earlier round exists, so no fact was carried from one. `agentory/parity.json` is not declared.

How the arms that read HEAD's tree were listed (contract rule 12). The list was built from what produces a base reading at GitHub's merge: each read of `skills/code-review/scripts/chain_check.py` that takes a file of HEAD's tree, or of the disk, outside the work item's own records. The command was `grep -n 'read_record(\|config_pairs\|declared_value\|config.json\|home_at\|policy_root('` over `chain_check.py`, and each hit was followed into the reader it calls. It gave the file length arm (`chain_check.py:2551`, `lib/file_length.py:304`), the rule changes arm (`chain_check.py:1614`, `:1629`), the body arm through `pr_body.py#first_part` and `inspection_mark` (`skills/code-review/scripts/pr_body.py:940-951`), the parity arm (`chain_check.py:2006`) and the records arm's count of a small change (`chain_check.py:1843`, `lib/small_change.py:52`). The search covers the readers `chain_check.py` calls in its own file, and a read made inside another module those readers load is reached only where the round followed it.

How the further places that state the checkout were looked for, which `frame/plan.md` *Alternatives considered* leaves to the build and to this round. Two searches ran at `be429ef8` over the tree outside `agentory/` and `CHANGELOG.md`: `git grep -n -i -E` on `merge ref`, `refs/pull`, `github.sha`, `GITHUB_SHA`, `CI checks out`, `head merged into`, `merged into the base` and kindred spellings, and a second on `merge GitHub`, `GitHub builds`, `head into the base`, `merge of the head`, `pull request's merge`, `checks run on`, `CI reads`, `CI runs` and `actions/checkout` near `merge`. Each line they printed either states the checkout of `.github/workflows/test.yml`, which this work leaves, names a merge a case builds itself, or was rewritten by this work. None states that the `hygiene` check takes GitHub's merge. Both searches use chosen words and are a sample: a sentence that states the checkout in other words escapes them.

## Findings

### 1. The rule and the changelog say two arms read the base at GitHub's merge, but the body arm also refuses a branch there for a key of `agentory/config.json` that only the base changed

```iadd
severity: should
kind: acted-on record
location: `docs/checks/the-pull-request-check.md:326`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/changelog.md:3`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/design.md:22`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/design.md:74`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/design.md:95`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/plan.md:17`, `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/plan.md:20`
evidence: executed `bin/test tests/skills/test_tmp_body_reads_the_bases_config.py -q -p no:xdist -s` in the clone, and `git grep -n -i -e 'read no commit of the base' -e 'rule changes arm resolve' -e 'composes from the work item' -e 'arms that read the tree' -e 'two arms' -- .` at be429ef8; read `skills/code-review/scripts/pr_body.py:935-951`, `skills/code-review/scripts/pr_body.py:1950-1980`, `skills/code-review/scripts/chain_check.py:2006`, `skills/code-review/scripts/chain_check.py:1843`, `lib/small_change.py:52`
```

Why it matters: the issue's first *Done when* asks whether any arm of the check reads a base change through HEAD under the merge checkout. The build answers in the rule it adds, at `docs/checks/the-pull-request-check.md:326-330`: "The arms that read commits read no commit of the base at that merge. The file length arm, though, ... and the rule changes arm ...". The changelog at `changelog.md:3` gives the same two arms. The body arm reads the base's state too. `chain_check.py#body` calls `pr_body.py#compared`, which composes the body with `first_part` and `inspection_mark`. Those read the two language keys and the `Pull request inspection mark` key from the root's `config.json` in the checkout (`pr_body.py:940-951`). The round's probe copied the fixture of `Test_body::test_accepts_the_body_at_a_merge_past_a_later_base_commit`, gave the base the branch's `config.json`, composed the body at the branch's head, and then had the base turn the mark key off. At the head the check exited 0. At GitHub's merge it exited 1, refusing the body at line 3, the mark's image, "which the records do not give". That is the class of Owlery #1373's symptom, a change of `agentory/config.json` that only the base made. `frame/design.md` G4 concluded that such a change refuses nothing at either commit, but G4 changed `Document token ceiling`, a key no arm reads. G3 at `frame/design.md:22` says the body arm "composes from the work item's own records at HEAD", and that was already false at `4a14bf82`. Read only, not run: the parity arm reads `agentory/parity.json` at HEAD (`chain_check.py:2006`), so a base that declares a migration after the fork refuses a branch whose records carry no `original:` line. The records arm's count reads the `Small change` key (`chain_check.py:1843`, `lib/small_change.py:52`).

The behaviour the build ships is right: at the head no arm reads the base, as the probe's head run shows. The defect is in the sentences, and each has a reader who acts on it. The rule is the one statement of why the workflows take the head, and both workflows' comments cite it. The settle copies `## Rule changes` from the frame. The changelog reaches the person whose older workflow still takes GitHub's merge (row S6). That person reads there which refusals `agentic pr-checks remove` and `install` end. A body refused after the base changed a language key or the mark key is not among them, so that person reads the change as one that does not concern them. Row S4 at `frame/design.md:74` promises that a base change of `agentory/config.json` refuses nothing at GitHub's merge. A later item that keeps the merge checkout for a fork's pull request, the second option of `frame/questions.md` Q1, would build on that promise.

The search on the evidence line printed `docs/checks/the-pull-request-check.md:326` and `:328`, `changelog.md:3`, `frame/design.md:21`, `:22` and `:95`, and `frame/plan.md:17` and `:20`. It also printed lines about other pairs of arms, which state nothing of this. It searches chosen words, so it is a sample (contract rules 12 and 19), and a statement of the fact in other words escapes it. The snippet below covers the rule and the changelog. The fix pass owes the statements in the frame as well: G3's body arm sentence, row S4, the `to:` of the `add` in `## Rule changes`, and the two plan rows. Who corrects the frame, and how, is the orchestrator's choice (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*). The `to:` of the `add` and the rule in the document state one text.

```markdown
The arms that read only commits read no commit of the base at that merge.
The file length arm, the rule changes arm, the body arm, the parity arm
and the records arm's count of a small change read files of that tree
outside the work item's records, though. The file length arm counts every
file of the tree it reads, the rule changes arm resolves each check line's
targets in that tree, the body arm composes the body with the language
keys and the inspection mark key of the root's `config.json`, the parity
arm reads the root's `parity.json`, and the count reads the `Small change`
key. So at the merge a file of the base past the limit, a test the base
moved, or a key the base changed refused a branch for what only the base
changed (#2013).
```

The sentence of `changelog.md:3` that opens "The check's arms that read commits", rewritten:

```markdown
The check's arms that read commits read no commit of the base there, but the file length arm counted every file of the merge's tree, the rule changes arm resolved each `check:` line's targets in it, and the body arm composed the body with the language and inspection mark keys of the root's `config.json`, so a file of the base past the `File length` limit, a test the base moved, or one of those keys the base changed refused a branch that changed none of them.
```

```iadd
verdict: fixed fe9cb194
answer: The finding holds, read at `skills/code-review/scripts/pr_body.py#first_part`, the parity arm's `read_record(root, config)` in `chain_check.py` and the records arm's `lib/small_change.py` reader. 9f0c6ef3 writes a correction row of `frame/plan.md` *Judgments of the run* naming G3's body arm sentence, row S4, the `to:` of the `add` and the two plan rows, and rewrites the `to:` in place to name five readings, the file length arm, the rule changes arm, the body arm, the parity arm and the small-change count; dc313f84 writes that text into `docs/checks/the-pull-request-check.md` and the changelog sentence, and the changelog's title names a key beside a file and a test; fe9cb194 rewrites the docstring of `tests/text/test_ci_gives_the_checks_what_they_need.py`, the one place outside the finding's location that `git grep -n -i -e 'arms that read commits' -e 'arms that read the tree' -e 'the-check-runs-at-the-head' -- . ':(exclude)agentory/threads'` printed stating the fact. The read at fe9cb194's parent dc313f84: `bin/agentic range agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs --from be429ef8 --out <scratch>/range-1.txt` printed `wrote: ... range-1.txt, 107 lines` and `printed hunks cut at it: 0`, and the read reached line 108, its last; it left `trail/phases/phase-1.md` standing, which states nothing of which arms read the base. The finding's evidence search, run again at fe9cb194, prints `docs/checks/the-pull-request-check.md:326` and `:329`, now the five readings; `changelog.md:3`, now the five; `frame/design.md:21`, G3's bullet on the arms that read commits, still true; `frame/design.md:22` and `frame/plan.md:17` and `:20`, corrected by the row at `frame/plan.md:60`, which the search also prints; `frame/design.md:95`, the rewritten `to:`; and lines about other pairs of arms that state another fact. The tree-wide search is a sample, and a sentence in other words escapes it. The suite: `bin/test tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_this_repository_passes_its_own_checks.py tests/skills/test_chain_check.py -q` gave `439 passed`, `bin/test tests/text/test_ci_gives_the_checks_what_they_need.py -q` gave `21 passed`, and the `Fast checks` command exited 0.
location: `tests/text/test_ci_gives_the_checks_what_they_need.py:49`
```

## Confirmations

What matched: the change does what the issue asks where its first *Done when* holds, executed and read. Both checkout steps, `templates/setup/hygiene.yml:82-85` and `.github/workflows/hygiene.yml:42-45`, take `${{ github.event.pull_request.head.sha }}` with `fetch-depth: 0`. A case holds a base change after the gate record, `tests/skills/test_chain_check.py` `Test_main::test_a_base_change_after_the_gate_run_refuses_no_branch`, per workflow file. Each arm that `chain_check.py` runs reads the head's tree and its history against the fork point there, and `changed` and `routing_trailers` read `<base>...HEAD` and `<base>..HEAD`, which give the same paths and commits at the head. The answer to the first *Done when* is incomplete, which is finding 1.

What matched: what worked before still works, read. The other steps of the `release` job read `"$base"...HEAD`, the working tree's `plugin.json` and the tree's rule lines, and the release-completeness step names `HEAD_SHA` as before (`.github/workflows/hygiene.yml:87`, `:102`, `:159`, `:194`). The template's `checks_release.py` step reads the gate record of the work item that names the branch, which the branch alone writes. The workflow runs on `pull_request` alone, so the payload always carries `pull_request.head.sha`. The check now reads less of the base: a branch is not judged against a `File length` key, or a test move, that the base made after the fork until the head holds the base's tip. `frame/plan.md` *Operational impact* states that narrowing and what reads the base before a merge.

What matched: the tests protect the change, executed. The round broke the seam between each workflow's checkout and the check that runs at the commit it takes, by taking the `ref:` line out of each file in turn. Each break failed the S1 or S2 case and the S3 case of that file and no other (`## Probes`). No new case duplicates a pair that `bin/agentic layout --pairs` prints.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Row S5 on the real path: GitHub's runner checking out the head commit in this work item's own pull request's `hygiene` run, and the chain step resolving `origin/<base>` there | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/questions.md` Q2 | the orchestrator, through `agentic pr-wait` and the `release` job's log once the pull request opens; a person answers Q2 |
| Row S7: whether GitHub serves a fork's head commit to the checkout's fetch | `agentory/threads/1797483780-ci-reads-the-bases-changes-as-the-branchs/frame/questions.md` Q1 | a person |
| The suite over the whole tree, the repository-wide lint and the typecheck, labelled `unverified` here | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_body_reads_the_bases_config.py -q -p no:xdist -s` in the clone. The probe takes the `bodied` fixture of `tests/skills/test_chain_check.py`, commits the branch's `config.json` on `main` and merges `main` into `feature/g`, commits a cleared inspection, composes the body, then commits on `main` a `config.json` with the mark key left out, and runs the check with that body in the payload at `feature/g` and at `git merge --no-ff feature/g` onto `main` | at the head: exit 0 and no line of the body arm; at GitHub's merge: exit 1 and one line, the body refused at line 3, the inspection mark's image, which the records do not give; 1 failed, 1 passed |
| `bin/agentic mutate templates/setup/hygiene.yml --replace 'ref: ${{ github.event.pull_request.head.sha }}' '# no ref' --tests "bin/test tests/text/test_ci_gives_the_checks_what_they_need.py tests/skills/test_chain_check.py -q -p no:xdist -k 'head_commit or base_change_after_the_gate_run'"` | red: `test_the_check_checks_out_the_pull_requests_head_commit[template]` failed on the checkout's `with:`, and `Test_main::test_a_base_change_after_the_gate_run_refuses_no_branch[template]` failed on the file length arm's line for `bases_long.txt`; the two cases of this repository's workflow passed |
| The same command on `.github/workflows/hygiene.yml` | red: the two `[this repository]` cases failed, and the two `[template]` cases passed |
