# Design: the gate quote keeps the refusal (#1739)

## Grounding

The tree as read at `25c8efa25`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | "a script does not re-encode that judgment as a grammar rule": the gate does not pick refusals out of the chain check's text. The chain check, which knows which of its lines is a refusal, prints them where the gate's quote reaches (`frame/plan.md` *Alternatives considered*) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | "when fixes chase one mechanism's edge cases, ask what it decides": #1727 deferred one arm's notices, and this work states one order for every line the check prints (*Scope* item 1) in place of a second arm's fix |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | a refusal is named `path:line  why`, a ready pull request fails on any, and a draft prints the same lines and exits 0. The work changes the order of the lines and neither their text nor the exit code, so this section holds as it reads (`## Rule changes`) |
| `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* | the orchestrator acts on the `PREFLIGHT FAILED` lines, which "name each failing arm with its first lines", and spawns a verifying round where a line holds `chain_check.py#VERIFYING_ROUND`'s words. That reader is why the refusal has to stand in the quote (H1) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | a case seen red before the fix, and a stated failure direction. The direction is neither: the check refuses and passes exactly what it did, so no exit code moves (*User scenarios & acceptance*, *Exit codes stand*) |

- **executed**, the loss on the real path. In a `git clone --no-local` of
  this worktree under the scratch directory, on a branch cut at `25c8efa25`
  with nine empty commits carrying `IADD-Routing: no work item` and a tenth
  carrying `IADD-Routing: no-such-item`, the command
  `python3 skills/verify/scripts/broad_gate.py --preflight --base 25c8efa25 --root <clone> --keep-output <dir>`
  exited 1. Its `PREFLIGHT FAILED` form quoted for `chain    exit 1` the
  line naming how the run was judged, the notice that nothing is declared,
  and six of the nine `no work item` notices. The refusal
  `commit 65cc8d98 carries IADD-Routing: no-such-item, and no routing declaration this pull request judges names that work item: …`
  stood only in the kept `chain.txt`, as its last line.
- **read**, what the gate quotes: `skills/verify/scripts/broad_gate.py`
  keeps a check's stdout followed by its stderr (`run`), and for a failing
  arm quotes the first `QUOTED` non-blank lines of that text
  (`Check.first_lines`, `failed_form`). `QUOTED` is 8 at `25c8efa25`.
- **read**, how the gate runs the chain arm: with `--inspecting` and
  without `--worktree`, in the preflight and in the broad run alike
  (`broad_gate.py`, the `checks[CHAIN_NAME]` run in `gate`).
- **read**, where notices print today, in
  `skills/code-review/scripts/chain_check.py` (`_checked`): the line naming
  how the run was judged, then the file-length arm's refusals, then each
  carried declaration's notice; in a run that declares nothing, the notice
  saying so and each trailer notice, before the trailer refusals; in a run
  that declares a work item, every notice the arms gathered, before every
  refusal; and last, in `finally`, the file-length arm's notices, on stdout
  where the run ends with 0 or 1 and on stderr after the reason where it
  ends with 2. So every print path but the file-length arm's puts notices
  ahead of a refusal, and the carried notices stand ahead of an exit 2's
  reason as well.
- **read**, why this reaches every preflight of a chained work item: under
  `--inspecting` the broad-gate and inspection arms' findings, the body
  arm's and `CONFIRMATION_OWED` go to the notices (`_checked`), so a work
  item with no `trail/gate.md` or `inspection.md` yet prints notices ahead
  of a refusal such as a verifying round owed.
- **executed**, where the order is stated:
  `git grep -n -i -E 'notices? (print|stand|come|last|after|before)|after every other arm|before every other arm|push.{0,15}out of' -- docs skills templates agents lib tests CONTRIBUTING.md README.md`
  at `25c8efa25` printed the module docstring of `chain_check.py` (its
  `file length` arm), the comment above the file-length arm in `_checked`,
  and two lines of `tests/skills/test_chain_check.py`. No policy document
  states the order.
- **read**, the cases that stand: `tests/skills/test_chain_check.py` holds
  #1727's cases that run the check and pass its output to
  `broad_gate.py#Check.first_lines`, and pin the file-length notices as the
  last lines; `tests/skills/test_broad_gate.py` holds preflight cases that
  run the real chain arm over a fixture repository through the gate.
- **executed**, older builds: the probe's first line read
  `agentic gate: gate <clone>/skills/verify/scripts/broad_gate.py (tree 0.46.1)`.
  The gate runs the gated tree's own copy of its scripts (`broad_gate.py`,
  `gate_copy`), so a tree whose chain check predates this work keeps its
  own order and nothing migrates.

## Scope

In:

1. `skills/code-review/scripts/chain_check.py` prints its lines in the
   order H1 states, on every way the run ends. Each print path the
   *Grounding* read lists is in: the carried declarations' notices, the
   undeclared run's notice and its trailer notices, the declared run's
   gathered notices, and the file-length arm's notices.
2. The module docstring of `chain_check.py` states H1 once, in its
   `Exit:` paragraph, and the file-length arm's entry and the comment above
   that arm stop stating their own order (`## Removes`).
3. Cases, each seen red against the check at `25c8efa25`, that hold the
   rows of *User scenarios & acceptance*: one for each print path of item 1
   where more notices than the gate quotes stand beside a refusal or an
   exit 2's reason, and one through the gate's preflight over a fixture
   repository.

Out:

- The gate's quote: how many lines it quotes and which, `QUOTED` and
  `Check.first_lines`, stay as they are. The issue's loss is a notice
  displacing a refusal, and the order alone answers it
  (`frame/plan.md` *Alternatives considered*).
- A run that prints more refusals than the quote holds. The quote then
  holds the first of them and the line naming the kept output, as it does
  today, and the issue asks about notices, not about the quote's length.
- The gate's other arms. The suite arm prints the repository's own
  command's output, which this plugin does not order, and the mode arm
  prints no notice (`skills/implement/scripts/agentic.py`, `mode_report`).
- The text of any line, and every exit code.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| Undeclared, many notices | Given a branch that declares no work item, with more commits carrying `IADD-Routing: no work item` than the gate quotes lines and one commit whose trailer names no declared work item, when `agentic gate --preflight` runs, then its `PREFLIGHT FAILED` form quotes that trailer's refusal under the chain arm | the gate case of *Scope* item 3; the run on the real path in `frame/plan.md` *Phases* |
| Declared, many notices | Given a branch that declares a chained work item whose run gathers more notices than the gate quotes, such as files under `trail/rounds/` that are no `round-N.md`, and one refusal, when the check runs under `--inspecting`, then the refusal stands among the lines the gate quotes | a case of *Scope* item 3 passing the check's output to `broad_gate.py#Check.first_lines` |
| Exit 2 after notices | Given a run that prints notices and then cannot go on, a carried declaration's notice among them, when it ends with exit 2, then its reason stands among the lines the gate quotes and every notice follows it on stderr | a case of *Scope* item 3, in the shape of #1727's case for each return of 2 |
| Draft, or no pull request seen | Given a run judged as a draft, when it prints refusals and notices, then it prints them in the same order and exits 0 | a case of *Scope* item 3 |
| Same lines, same exits | Given any run that ends with 0 or 1, when it ends, then it prints each line it printed at `25c8efa25`, each once, and exits with the same code; only the order moves. A run that ends with 2 exits 2 as before, and which of the notices gathered before it stopped it prints is `frame/plan.md` *Alternatives considered*'s `left to the build` row | the cases of *Scope* item 3 counting the lines; the suites of `frame/plan.md` *Phases* |
| Exit codes stand | Given a run that refuses or passes at `25c8efa25`, when it runs after the change, then it refuses or passes alike: the gate blocks neither more nor less | the suites of `frame/plan.md` *Phases* |
| An older tree | Given a gated tree whose chain check predates this work, when the gate runs, then it runs that tree's copy and quotes its output as before | *Grounding*, the older-builds row; no case |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The chain check's output, in this order: (a) the line naming how the run was judged, and under `--worktree` the line saying so; (b) every refusal, the file-length arm's first and then the other arms' in the order they run, as at `25c8efa25`; (c) where the run ends with exit 2, the reason, on stderr; (d) every notice the run prints, last: on stdout where the run ends with 0 or 1, and on stderr after the reason where it ends with 2 or an exception leaves `main`. The notices keep the order the arms produce them in, the file-length arm's last, as #1727's cases pin. No notice line prints before a refusal or a reason | `skills/verify/scripts/broad_gate.py` (`Check.first_lines`, `failed_form`), whose quote of a failing chain arm holds the first lines; the orchestrator reading the `PREFLIGHT FAILED` and `BROAD GATE FAILED` forms (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*); a person reading the CI log of `.github/workflows/hygiene.yml` |

## Rule changes

- nothing
  why: the order of the check's lines is the check's own output contract with the gate, stated in its docstring (*Scope* item 2); no policy document states the order, and `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* holds as it reads.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The file-length arm's own statement that its refusals print first and its notices last, so that they push nothing out of the gate's quote | `skills/code-review/scripts/chain_check.py`, the module docstring's `file length` entry | the docstring's `Exit:` paragraph, which states H1 for every arm (*Scope* item 2) |
| The `Exit:` paragraph's clause that the file-length arm's notices follow an exit 2's reason | `skills/code-review/scripts/chain_check.py`, the module docstring's `Exit:` paragraph | the same paragraph's statement of H1, which places every notice after the reason |
| The comment above the file-length arm stating that arm's order | `skills/code-review/scripts/chain_check.py#_checked` | the docstring's statement of H1; the comment may cite it |

Framed 2026-12-02 by framer, before the build.
