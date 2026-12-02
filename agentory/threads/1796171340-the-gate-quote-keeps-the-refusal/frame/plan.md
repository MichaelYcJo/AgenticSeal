# Implementation Plan: the gate quote keeps the refusal (#1739)

## Technical context

The tree as read at `25c8efa25`.

- `skills/code-review/scripts/chain_check.py`, the check whose output order
  changes (`_checked`, and the module docstring's `file length` entry and
  `Exit:` paragraph). Where each kind of line prints today is the
  `frame/design.md` *Grounding* row on where notices print.
- `skills/verify/scripts/broad_gate.py`, unchanged: the reader of H1, whose
  quote is the *Grounding* row on what the gate quotes.
- `tests/skills/test_chain_check.py`, which holds #1727's cases on the
  file-length arm's order, and `tests/skills/test_broad_gate.py`, which
  holds the preflight cases over a fixture repository (the *Grounding* row
  on the cases that stand).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The chain check prints every notice after every refusal and every exit 2's reason (H1), extending to each arm the deferral #1727 gave the file-length arm | A later arm that prints a notice straight away, outside the deferred notices, brings the loss back; the cases of *Scope* item 3 cover each print path the check has at `25c8efa25`, so such an arm meets a case only where it uses one of those paths | chosen: the check alone knows which of its lines is a refusal, so it puts them where the gate's first lines reach; the gate keeps reading the first lines of a text and judges nothing of it, and no exit code moves |
| The gate picks the refusals out of the chain arm's output and quotes them first | Outside CI, `lib/console.py#annotate` prints a refusal and a notice in the same shape, `path:line  why`, so the gate would need a grammar telling them apart, which `skills/core/SKILL.md` *The first value: efficient development through the IADD process* forbids; the knowledge of which line is a refusal would stand in two scripts | rejected |
| Keep the gate's quote, the structure, and change what it reads; or replace it by raising `QUOTED` or quoting the whole output | Any number of lines is beaten by one more notice, and a whole output of hundreds of notices buries the form the orchestrator reads | rejected: the quote is kept on the premise that the check controls which lines come first, checked in `frame/design.md` *Grounding* (what the gate quotes: stdout, then stderr, first non-blank lines) |
| The check prints notices on stderr and refusals on stdout, which the gate keeps first | An exit 2's reason is on stderr too, so notices printed before it still push it out unless they are deferred anyway, and the CI log splits one run across two streams | rejected |
| The check prints at most a few notices and a count of the rest | The CI annotations lose notices the proofer judges, such as each `not read:` line and each pin or copy at a design's operation | rejected |
| A rule in `docs/checks/the-pull-request-check.md` stating the order | A rule is a mechanism that has caught nothing yet, and the order is the check's own contract with one reader, the gate, stated in the check's docstring and held by its cases | rejected: `frame/design.md` `## Rule changes` holds the no-change block |
| How the check gathers its notices for the end: one list for every arm, or the arms' lists printed together | Neither: H1 states what prints and in which order, and no reader sees how the lines were gathered | left to the build: no person, program or later phase reads the gathering |
| Whether a run that ends with exit 2 prints the notices the arms gathered before it stopped, which at `25c8efa25` it prints only for the carried declarations and the file-length arm | Neither: by H1 every notice it prints stands after the reason, so the gate's quote holds the reason either way | left to the build: the gate reads the reason first whichever notices follow it, and the exit code is 2 either way |
| Which test file of `tests/skills/` holds each case of *Scope* item 3, and whether the check's cases are parametrized over the print paths | Neither: the suites of *Phases* run both files | left to the build: no reader depends on a case's file or shape |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `frame/design.md` *Scope* items 1, 2 and 3; H1 | `bin/test tests/skills/test_chain_check.py tests/skills/test_broad_gate.py -q`; `bin/test tests/text tests/behaviour -q`, which hold the tree-wide files (`CONTRIBUTING.md` *What a contribution is asked for*). Each case of *Scope* item 3 seen red against `chain_check.py` at `25c8efa25`. The *Done when* item "a refusal reaches the gate's quote whatever number of notices": one run of `bin/agentic gate --preflight --base <base> --keep-output <dir>` from a fixture repository in the shape of the *Grounding* probe (nine `IADD-Routing: no work item` commits and one whose trailer names no declared work item), its `PREFLIGHT FAILED` form quoting that trailer's refusal under `chain    exit 1`, the output written into the phase record. The *Done when* item "a case holds it": the gate case of *Scope* item 3, which runs the gate's preflight with the real chain arm over a fixture repository | `9b520560` |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1740 | No file is shared as its issue reads on 2026-12-02: it changes `.github/scripts/issue_claims_check.py`, `.github/scripts/release_completeness_check.py`, `.github/scripts/release_mark.py` and a step of `.github/workflows/hygiene.yml`, beside `lib/console.py#annotate`. Its branch carried no committed frame at `f1e6b9e20`, read on 2026-12-02. They meet only where #1740 adds a check over every writer of a workflow command in the tree, which would read `chain_check.py`; this work adds no writer, since every line it moves still prints through `annotate` | #1739 | a check reading the whole tree merges after the content it reads, and this work is the smaller diff, so it likely clears first; where #1740 adds no such check, the two meet nowhere and the order costs nothing |

#1769 and #1710, read from their issues on 2026-12-02, change the release
documents, `skills/implement/orchestration.md`,
`skills/code-review/SKILL.md`, `skills/verify/orchestration.md` and
`.github/scripts/release_completeness_check.py`, none of which this work
changes or reads, and neither adds a check reading what this work adds;
neither meets this work.

## Operational impact

None: no migration, environment variable or dependency, and no exit code
moves. The CI log of `.github/workflows/hygiene.yml` shows a run's
refusals ahead of its notices.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the reading of the frame against the issue propose? 0 proposals; agree 0, agree with a change 0, reject 0 | the frame at `a78153aff`, read against #1739's *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | Which prefix the pull request's title takes: `fix:`. | `agentic gate` already quoted a failing chain arm's first lines so that the orchestrator sees why the arm failed, and notices printed ahead of a refusal pushed that refusal out of the quote; the change restores what the quote was for and adds no behaviour. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-02 | What the pull request states for the prompt budget and for what the gate reads, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a gate change: the change puts no question to a person, and the chain check reads what it read at `25c8efa25`. | The change moves where the chain check prints its lines and adds no prompt, hook or question. No arm reads a form it did not read before, so each `not read:` line it printed it still prints, now after the refusals. The proofer and the inspector judge the meaning of the records the check reads, as before. | `CONTRIBUTING.md` *What a change to a gate must carry* |
| 2026-12-02 | Does round 1's fix pass go to the inspector's confirmation in place of a verifying round? Yes | The chain check names both closes of round 1 with the words of `CONFIRMATION_OWED`, so the counted clause holds. A case holds each fix, each seen red against the check before the pass. No format another program reads changes: each line's text and each exit code stay, and the order the fix gives an exception's traceback and the notices is the order H1 already hands the gate, which quotes first lines and parses none | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*; `skills/implement/orchestration.md` *A small change* |
