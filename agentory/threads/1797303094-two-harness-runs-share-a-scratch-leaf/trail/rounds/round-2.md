# Review round 2: 1797303094-two-harness-runs-share-a-scratch-leaf

```iadd
target: 67a4ede6 against def997d3
```

This is a finding round over `def997d3..67a4ede6`: the orchestrator's answer to `frame/questions.md` Q1, the framer's fold, phase 2's build (H3, the refusal in `run-claude.sh`, and its cases) and the records phase 2 closed. The repository declares no `agentory/parity.json`, so no parity review applies. Stage 1 read issue #1980, `routing.md`, the diff of the range, every shell script of `docs/experiments/2026-12-10-iadd-against-vanilla/` that starts a session, and the dated note of `docs/experiments/2026-12-10-iadd-against-vanilla.md`, before any other record of the work item.

Carried from round 1, not re-established: the list of every start of a Claude Code session in the folder (`run.sh`, `lean.sh`, `resume.sh`, `review.sh`, each through `run-claude.sh`), which round 1 made whole by taking the folder apart. The range changes none of those four scripts (read `git diff --stat def997d3..67a4ede6`), so the list stands. Round 1 found nothing, so no close is answered here. Round 1's second row of `## Not judged`, a long root stopping a session through its socket path, is answered by `frame/design.md` *Grounding* G12, which records the socket at a short path outside the run's root; this round did not run it again.

The code of phase 2 stands in a commit whose subject is `wip` and which carries no attribution line (`608c1080`). The work item squashes into the release branch, so the subject does not reach the base; it is said here for the orchestrator and is no finding.

## Findings

### 1. No case holds that the refusal's line reaches the error files of `lean.sh` and `resume.sh`, which S9 promises

```iadd
severity: should
kind: promise not shown
location: `tests/docs/test_run_claude.py:340`
evidence: executed `bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/lean.sh --replace '--output-format json > "$R/$1.json" 2> "$R/$1.err"' '--output-format json > "$R/$1.json"' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -p no:xdist"` and the same for `resume.sh`'s `2>> "$R/run.err"`, both SURVIVED; read `frame/design.md` S9, `tests/docs/test_run_claude.py:340-351`
```

Why it matters: S9 of `frame/design.md` promises that, for each of `run.sh`, a step of `lean.sh`, a turn of `resume.sh` and `review.sh`, "H3's line stands in the script's error file". H3 names the person who measures as the reader who "reads the line and moves the folder", and the error file is where that person finds it, since none of the four scripts shows `run-claude.sh`'s standard error on the terminal. The cases hold the line for `run.sh` (`tests/docs/test_run_claude.py:335`) and for `review.sh` (`:357`). For `lean.sh` and `resume.sh`, `test_refuses_each_step_of_lean_sh_and_each_turn_of_resume_sh` (`:340`) asserts only that no session starts and that no `tmp/` is made. The code keeps the promise today: `lean.sh:22` sends each step's standard error to `$R/<step>.err`, and `resume.sh:11` appends each turn's to `$R/run.err`. But taking either redirection out leaves every case of the file green, as the two breaks in `## Probes` show, so a later edit can send the refusal's line where the person does not look and no case fails.

```python
    def test_refuses_each_step_of_lean_sh_and_each_turn_of_resume_sh(self, pad):
        run = pad.run_dir("a")
        with open(pad.path("issue.md"), "w", encoding="utf-8") as handle:
            handle.write("an issue")
        pad.start("lean.sh", "a", pad.path("issue.md"), "")
        for step in ("design", "build", "review", "fix"):
            assert REFUSAL in read(os.path.join(run, step + ".err"))
        with open(os.path.join(run, "run.json"), "w", encoding="utf-8") as handle:
            handle.write('{"session_id": "s-first"}')
        with open(os.path.join(run, "base"), "w", encoding="utf-8") as handle:
            handle.write("HEAD")
        pad.start("resume.sh", "a")
        assert REFUSAL in read(os.path.join(run, "run.err"))
        assert pad.starts() == []
        assert not os.path.exists(os.path.join(run, "tmp"))
```

The snippet needs no precondition beyond the case's own: `lean.sh` writes no `run.err`, so the line found there after `resume.sh` is a turn's. Each new assertion is shown red by the break of its redirection that `## Probes` names.

```iadd
verdict: fixed 2dffb7c2
answer: Applied the paste-ready case as written, in `tests/docs/test_run_claude.py`'s `test_refuses_each_step_of_lean_sh_and_each_turn_of_resume_sh`, after reading it against `lean.sh:22` and `resume.sh:11`: it asserts the line in each of `design.err`, `build.err`, `review.err` and `fix.err`, and in `run.err` after `resume.sh`. Shown red by `agentic mutate` with `--tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -x -p no:xdist"`, one call for each script. `lean.sh` with `2> "$R/$1.err"` taken out: 1 failed, 13 passed, FileNotFoundError on `design.err`. `resume.sh` with `2>> "$R/run.err"` taken out: 1 failed, 13 passed, FileNotFoundError on `run.err`. No mutant survived. The pass replaced no mechanism and adds no unit.
```

### 2. The dated note says every run of both records started inside a scratchpad, which the frame's own grounding contradicts

```iadd
severity: should
kind: unforeseen defect
location: `docs/experiments/2026-12-10-iadd-against-vanilla.md:13`
evidence: read `docs/experiments/2026-12-10-iadd-against-vanilla.md:13-17`, `docs/experiments/2026-12-14-iadd-after-the-record-and-party-changes.md:3-7`, `agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf/frame/design.md:15-17`, `agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf/frame/design.md:42`; executed `git grep -n -F "started without" -- docs agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf` and `git grep -n -F "inside the starting session's" -- docs agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf`
```

Why it matters: the note phase 2 rewrote says that "The runs this record and `2026-12-14-iadd-after-the-record-and-party-changes.md` report were started without either, from a folder inside the starting session's scratchpad, so two runs of one frame met in one scratch leaf." That is a statement about every run of two measurements. `frame/design.md` *Grounding* G3 records that the session which started the runs of #1940 on 2026-12-14 (its scratchpad is `<M>`) started `iadd1044` and `iadd1133` of `e2e60c` with working directories under `<measure>/e2e60c`, outside every scratchpad, and that each of those sessions took a scratchpad of its own. G1 and G2 show four runs inside `<M>/e2e` that shared one, and no row of *Grounding* shows where the runs of 2026-12-10 were started. The note before phase 2 stated the sharing as a condition ("a session started from a folder inside another session's scratchpad shared that scratchpad"), and *Scope* item 3 asked for that reading; item 5, which replaces it by the correction row of 2026-12-15, asks the note to state the cause and the refusal, not where every past run was started. `docs/experiments/` exists so that nobody measures a thing twice (`docs/experiments/README.md`), and a person deciding which of the two records' results read another run's files, before repeating one, reads this note to decide. Read as written, it discounts every run of both records, the 2026-12-14 IADD runs that G3 shows apart among them.

The searches list the statements of the fact: the note's line 15, and *Scope* item 3 at `frame/design.md:42`, which the correction row replaces and the fix leaves. The changelog's "Two crafter runs of one frame, started from a folder inside the starting session's scratchpad" is G1's two runs and holds. A search on words is a sample, so a statement of the same fact in other words may stand elsewhere; the fix pass reads the note whole for one.

```markdown
> **Note, 2026-12-15 (#1980).** From this date the folder's scripts
> (`run.sh`, `lean.sh`, `resume.sh` and `review.sh`) start each Claude Code
> session through `run-claude.sh`. It sets `CLAUDE_CODE_TMPDIR` to the
> `tmp` directory inside the run's own directory, which moves the session's
> own directories there and not its scratchpad: Claude Code gives a
> `claude -p` session no scratchpad, and an agent the session spawns took
> the starting session's scratchpad from the working directory's path, when
> that path held a component named `scratchpad`. So `run-claude.sh` refuses
> to start a session from a folder inside a directory named `scratchpad`,
> and a person copies the folder outside every scratchpad before a run. The
> runs this record and
> `2026-12-14-iadd-after-the-record-and-party-changes.md` report were
> started without either. A run started from a folder inside the starting
> session's scratchpad took that scratchpad, so two runs of one frame
> started there met in one scratch leaf. The *Method* below stays as
> measured.
```

```iadd
verdict: fixed 2dffb7c2
answer: Applied the paste-ready text of the note in `docs/experiments/2026-12-10-iadd-against-vanilla.md`, read against `frame/design.md` G1 to G3 and *Scope* item 5: the sentence is again a condition, a run started from a folder inside the starting session's scratchpad took that scratchpad. The read of the note whole found no other statement of the fact in it. `git grep -n -F "started without" -- docs agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf` and `git grep -n -F "inside the starting session's" -- docs agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf`, run at 2dffb7c2, still print the places below, each left with its reason. The note's line 15 is the fixed text. `frame/design.md` *Scope* item 3 (line 42) is the sentence a correction row of `frame/plan.md` *Judgments of the run* corrects, so nobody builds to it. `frame/design.md` S3 and `frame/plan.md` *Technical context* describe a folder copied inside the orchestrator's own scratchpad, G1's condition, and hold. The changelog's first sentence is G1's two runs and holds. `trail/rounds/round-2.md` quotes the old text as the finding. Both searches are samples on words; the note was read whole for the rest. Read at 2dffb7c2 per the paragraph on records HEAD contradicts: `changelog.md` said Q2's run on the real path was open, and now says it showed the agents' scratch under the run's `tmp/` (`frame/questions.md` Q2, answered at 1163f45b), fixed in the same commit. `trail/phases/phase-2.md` says a row for phase 2's run stands open for the orchestrator; that was true at the Status cell's commit, the orchestrator closed the row at 1163f45b, and the sentence stays as it reads. `gaps.md` is the orchestrator's closed row and needs nothing from this pass. Ran `agentic range ... --from 67a4ede6 --out <scratch>/range.txt` and read the hunks and the two whole records; the file's 292 lines were read as printed except the middle of the test file's hunks, whose cases the commit's own diff shows.
```

## Confirmations

What matched: whether the change does what the issue asks, for the part the tree holds. `run-claude.sh:7-13` reads the working directory as the shell names it and with every link resolved, and refuses a path with a component named exactly `scratchpad` before it makes `tmp/` or starts `claude`, so no session of a run starts where an agent can take another session's scratchpad from the path. Outside every scratchpad, `run-claude.sh:14-17` gives each session the root `<run directory>/tmp`, named after the run, as at `def997d3` (read). Whether the agents of such a session then write under that root is Claude Code's behaviour and a row of `## Not judged`.

What matched: whether what worked before still works. The refusal is the one change to the scripts in the range, and it stands before the lines phase 1 wrote, which are unchanged (read `git diff def997d3..67a4ede6 -- docs/experiments/2026-12-10-iadd-against-vanilla/`). A name that only holds the word, as `scratchpads`, `my-scratchpad` or `scratchpad.d`, does not match `*/scratchpad/*` on `"/$dir/"` (read `run-claude.sh:8-9`). In the test file, `World.start` now runs from `os.path.dirname(self.folder)`, which is `self.base` where `under` is empty, so phase 1's cases run from the folder they ran from before (read `tests/docs/test_run_claude.py:68-72` and `:110-121`).

What matched: whether the tests protect the change. The diff touches no seam of the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names them: it splits no module and removes, moves or narrows no case. The refusal is a unit the diff adds, and `trail/phases/phase-2.md` claims a seven-mutant run on it, each red, covering each read, the match's width, the exit status and the standard error (read). The two link cases reach each read alone: through a link into a scratchpad only `pwd -P` matches, and through a link that lies in one only `pwd` does (read `tests/docs/test_run_claude.py:362-384`).

What matched: whether the hand-over's label of the broad gate is honest. `gaps.md` `## Not verified`, third row, names the orchestrator for the suite, the lint, the format check and the typecheck over the whole tree, and says what phase 2 ran in their place (read).

## Nits

| What differs | Location |
|---|---|
| The row for phase 2's run on the real path names the refused run and the two runs outside every scratchpad, and leaves out the cell's third act, the same two runs from a second `mktemp -d` directory with the folder at `ead72190`, which shows where the agents wrote before the root. | `agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf/gaps.md` *Not verified* |
| The list under "What `CONTRIBUTING.md` *What a change to a gate must carry* asks of the refusal" answers the failure direction, the prompt budget, the platforms and what it removes, and not what the refusal reads, which that section's closing paragraph places in *Operational impact* too. H3 holds the answer: the working directory's path, read twice, matched on a component named exactly `scratchpad`, with no line named as not read and no agent judging the match. | `agentory/threads/1797303094-two-harness-runs-share-a-scratch-leaf/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's *Done when* on the platform: whether an agent that a `claude -p` session spawns, with the folder outside every scratchpad and `CLAUDE_CODE_TMPDIR` set to the run's root, makes its scratch directory under that root, so two runs of one frame take one unsuffixed leaf each (S11, Q2), and whether the folder copied inside a scratchpad is refused on the real path (S9's first run). The cases run a stand-in `claude`, which holds only that the refusal fires and that the variable is set. Where Q2 answers otherwise, the changelog's opening line, that two runs no longer share a scratchpad, no longer holds either. | `gaps.md` `## Not verified`, second row; `frame/questions.md` Q2; `changelog.md` | the orchestrator, by its run on the real path |
| The suite, the lint, the format check and the typecheck over the whole tree. This round ran only the breaks in `## Probes`. | `gaps.md` `## Not verified`, third row | the orchestrator, by the broad run |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, a `git clone --no-local` of the branch at `67a4ede6` under this round's scratch directory: `bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/lean.sh --replace '--output-format json > "$R/$1.json" 2> "$R/$1.err"' '--output-format json > "$R/$1.json"' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -p no:xdist" --out <scratch>/m-lean` | `SURVIVED`: `21 passed` with `lean.sh`'s steps sending the refusal's line nowhere a case reads. No case failed. |
| In `<clone>`: `bin/agentic mutate docs/experiments/2026-12-10-iadd-against-vanilla/resume.sh --replace '> "$R/resume-$i.json" 2>> "$R/run.err"' '> "$R/resume-$i.json"' --tests "uv run --no-project tests/run_tests.py -q tests/docs/test_run_claude.py -p no:xdist" --out <scratch>/m-resume` | `SURVIVED`: `21 passed` with `resume.sh`'s turns sending the refusal's line nowhere a case reads. No case failed. `git -C <clone> status --porcelain` printed nothing after both runs. |
