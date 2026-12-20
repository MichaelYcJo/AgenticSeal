# Review round 3: 1797714838-correction-and-rewrite-in-one-act

```aicd
target: 8853074a5, fixes a20f4481a..8853074a5
```

`<scratch>` below is this round's scratch directory. `<scratch>/clone` is a
`git clone --no-local` of the repository checked out at `8853074a5`, and
every run of this round took place there. This is a verifying round, and
its range holds a merge of the base, so it reviewed as
`skills/code-review/merge-round.md` states. The range holds two commits.
`41a4bc062` is the branch's own commit since round 2's target, and it
changes records alone: round 2's record and the prefix row of
`frame/plan.md` *Judgments of the run*. `8853074a5` merges the release
branch at `51f87be4b`, which holds #2050. Its resolution changed one file,
`docs/running/what-a-script-gates.md` *The checks*, as
`git show --remerge-diff 8853074a5` prints. The text #2050 brought in was
not reviewed as code. This work item's diff and its records were held
against the merged tree, the texts of #2050 that meet them among it.

Round 2 opened no finding and closed none, so this round owes no
`confirms:`, `regression:` or `reopens:` line. Carried from rounds 1 and 2
and not established again: the break of the seam in
`skills/implement/scripts/agentic.py#TOOLS`; the build's mutation claims on
the units of `skills/implement/scripts/correction.py`; and where the
reader of the table lives, `skills/settle/scripts/settle.py#plan_rows`. The
fix diff touches none of these.

## Findings

No finding.

## Confirmations

What matched: whether the change does what the issue asks. The range
changes no code of `agentic correct`. The command's row in the merged table
(`docs/running/what-a-script-gates.md:123`) is byte for byte the `to` of
the first operation of `frame/design.md` `## Rule changes`
(`frame/design.md:264`), so the operation still stands in its document
after the merge (executed, `## Probes`). The answer rounds 1 and 2 gave
for the issue's first *Done when* item stands. The second item is a row of
`## Not judged`.

What matched: whether what worked before still works. The resolution keeps
both rows. Against the file as `51f87be4b` holds it, the merged file adds
only this work's `agentic correct` row. Against the file as `41a4bc062`
holds it, the merged file differs only in the row of
`skills/verify/scripts/gate_records.py`, which is #2050's (executed,
`## Probes`). #2050 changed no module that `correction.py` loads. Of
`lib/`, `skills/settle/` and `skills/implement/scripts/`, it adds
`lib/answerer.py` alone, which `correction.py` does not load
(`correction.py:92-101`, read; executed, `## Probes`). The texts of #2050
that meet this work read together with it:
`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the
real path* has a row spelt `before the preflight` take another opening once
a row of `frame/questions.md` or a *Verified by* cell is written, as
`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision
made after the frame is committed* has a decision written. That section, as
this work leaves it, has the part rewritten first and the row placed
through `agentic correct`, which compares both `frame/questions.md` and
`## Phases` (`decisions-after-the-frame.md:34-76`, read). Step 4 of
`agents/inspector.md` *Order of work*, which this work's table row and
`frame/plan.md` *Operational impact* cite, is still the step of the
outgoing records (`agents/inspector.md:126`, read). The two text test files
that read the whole tree for a passage pasted into a second file and for a
rule's owner pass over both items' texts, and `bin/agentic rules --check`
holds (executed, `## Probes`).

What matched: whether the tests protect the change. The range touches no
seam, in the sense of the seams row of `skills/verify/SKILL.md` *The narrow
command still has to be able to fail*: the resolution changes one row of a
table that no case holds, as the table's own paragraph says
(`docs/running/what-a-script-gates.md:124-131`, read), and the prefix row
is a record. So the round broke no seam. What reads the row exactly is the
records arm, through the settle's dry run, and it read this work item and
refused nothing at the merge (executed, `## Probes`).

What matched: S15 of `frame/design.md`, this work item's memo in the
openings of H4, which the merged tree now reads. The two open rows of
`gaps.md` `## Not verified` open `the broad run` and
``the pull request checks, `.github/workflows/test.yml` ``, each followed
by a colon, which `lib/answerer.py#read` matches (`lib/answerer.py:71-79`,
read). The workflow file stands, and it runs on `pull_request`
(`.github/workflows/test.yml:7`, read). The records arm at the merge printed
that this work item was read and nothing refused (executed, `## Probes`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's second *Done when* item: the pull request body counts how many of the 21 grounds the change would have prevented. The phase record holds the count, and the body is written after the verdict | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/plan.md` *Alternatives considered*, the `left to the build` row of the count | the orchestrator |
| The full suite, the repository-wide lint and the typecheck at the audited commit. The memo gives them to the broad run, and that label is honest | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the orchestrator, by its broad run |
| The cases on Linux and Windows | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml` |
| Q1, whether the body goes on copying the `Verified by` cells, which was built on its default | `agentory/threads/1797714838-correction-and-rewrite-in-one-act/frame/questions.md` Q1 | a person |

This round leaves nothing open. What comes due next is the orchestrator's
runs on the real path and then its broad run, in the order
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `git show --remerge-diff 8853074a5` in `<scratch>/clone` | one file, `docs/running/what-a-script-gates.md`: the conflict between the two rows of `skills/verify/scripts/gate_records.py`, resolved to #2050's row, followed by this work's row of `agentic correct` |
| `diff` of `docs/running/what-a-script-gates.md` as `51f87be4b` and as `41a4bc062` hold it, each against the file at `8853074a5`, through `git show` into `<scratch>` | against `51f87be4b`: one line added, line 123, the `agentic correct` row; against `41a4bc062`: one line changed, line 122, the `gate_records.py` row |
| A shell comparison of `frame/design.md:264` after its `to: ` with `docs/running/what-a-script-gates.md:123` at `8853074a5` | equal, exit 0 |
| `git diff --stat 5cfb10cd0 51f87be4b -- lib skills/settle skills/implement/scripts` in `<scratch>/clone` | `lib/answerer.py` alone |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_rules_have_one_owner.py -q` in `<scratch>/clone` | exit 0, 97 passed |
| `bin/agentic rules --check` in `<scratch>/clone` | exit 0, `all 231 check lines in 83 rule files hold`; one line names `skills/agent-contract/SKILL.md:343` as not read, a file neither side of the merge changed |
| `python3 skills/verify/scripts/gate_records.py --base 51f87be4b --root <scratch>/clone` | exit 0; `agentory/threads/1797714838-correction-and-rewrite-in-one-act: read, and nothing refused` |
