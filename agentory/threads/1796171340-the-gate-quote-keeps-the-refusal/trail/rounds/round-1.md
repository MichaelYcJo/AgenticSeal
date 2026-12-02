# Review round 1: 1796171340-the-gate-quote-keeps-the-refusal

```iadd
target: 70c9b411b against origin/release/next
```

The range is `25c8efa25..70c9b411b`: the frame at `a78153aff`, phase 1 at `840eb9815..36831750f`, and the orchestrator's `70c9b411b`. No earlier round exists, so no fact is carried from one. One fact is carried from the frame and not re-established: the gate runs the gated tree's own copy of its scripts (`frame/design.md` *Grounding*, the older-builds row), which the *An older tree* row stands on. This round's probe at the target printed the same `agentic gate: gate <clone>/skills/verify/scripts/broad_gate.py` first line, and no file the range changes touches `gate_copy`.

## Findings

### 1. Where an exception leaves `main`, every notice prints before the traceback, so the gate's quote can lose the reason H1 keeps

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/chain_check.py:2621-2628`, `skills/code-review/scripts/chain_check.py:185-191`, `tests/skills/test_chain_check.py:5963-5998`, `tests/skills/test_chain_check.py:5830-5850`
evidence: executed `python3 <scratch>/test_tmp_exception_order.py <clone>` (exit 1) and `python3 <scratch>/test_tmp_quote.py <clone> exc.out exc.err 1`; executed `git grep -n -F -e 'exception leaves' -e "exception's traceback" -e 'exception leaving' -e 'traceback that follows' -e 'an arm raises' 70c9b411b -- skills tests docs`; read `skills/code-review/scripts/chain_check.py:163-173`, `skills/code-review/scripts/chain_check.py:2393-2414`, `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/frame/design.md:113`
```

Why it matters: H1 (`frame/design.md:113`) puts every notice on stderr "after the reason where it ends with 2 or an exception leaves `main`", and closes with "No notice line prints before a refusal or a reason". The module docstring repeats this at `chain_check.py:168-172`. The build's own case claims it as well. The docstring of `test_prints_the_reason_before_the_carried_notices_where_the_check_stops` says "The reason, or the exception's traceback, stands before every notice on stderr" (`tests/skills/test_chain_check.py:5968-5970`).

The code does not do this. `_checked` catches only `GITCMD.Failed` (`chain_check.py:2621`). Any other exception runs the `finally` at `chain_check.py:2625-2628` first, which prints every deferred notice on stderr. Python prints the traceback only after that, once the exception leaves the interpreter. The probe ran the check as a script with nine carried declarations and `routing_trailers` raising. It exited 1. Stderr held the nine notices at lines 1 to 9 and the traceback from line 10. Passed through `broad_gate.py#Check.first_lines`, the quote held the judged line and eight notices, with no line of the traceback. That is the loss #1739 fixes, on the one way out the fix leaves open.

The `raise` case cannot see this. pytest catches the exception, so no traceback reaches `capsys`. Its order assertion is then `0 < seen.err.index(said)` (`tests/skills/test_chain_check.py:5994-5995`), which holds for any output whose stderr does not open with that notice's text. That half of the case pins only that the notices go to stderr and not to stdout. #1727's case `test_names_each_grown_file_on_stderr_where_an_arm_raises` states the opposite order: "the traceback that follows them says why the check stopped" (`tests/skills/test_chain_check.py:5836-5837`). So the tree now holds two contradicting statements of where the traceback stands, and the code matches #1727's.

The search above printed three statements of this order: `chain_check.py:170`, `tests/skills/test_chain_check.py:5836` and `tests/skills/test_chain_check.py:5968`. The snippet below makes the first and the third true, and rewrites the second. A search on these words is a sample. A statement in other words would escape it. The fix keeps every exit code the frame's *Out* fixes. An uncaught exception exits 1 today, and `SystemExit(1)` exits 1 without a second traceback. No code outside the tests calls `chain_check.main` in-process (`git grep -n "chain.main(" -- tests` lists only `tests/conftest.py` and `tests/skills/test_chain_check.py`, and `broad_gate.py` runs the check as a subprocess). The other way to settle it is to accept the order and fold H1, the docstring and the case to say the traceback follows the notices. That is the framer's text to write, and it leaves the quote losing the reason.

```python
# skills/code-review/scripts/chain_check.py, with the standard-library imports:
import sys
import traceback

# skills/code-review/scripts/chain_check.py, `_checked`, between the
# `GITCMD.Failed` clause and `finally`:
    except GITCMD.Failed as unanswered:
        # `main`'s line, said here so that it stands before the notices.
        print(f"chain-check: {unanswered.line}", file=sys.stderr)
        return 2
    except Exception:
        # An arm raised: its traceback is the reason, printed here so that it
        # stands before the notices `finally` prints on stderr. The run exits
        # 1, as an exception leaving the interpreter does, so no exit code
        # moves.
        traceback.print_exc()
        raise SystemExit(1) from None
    finally:
        stream = sys.stderr if code == 2 else sys.stdout
        for rel, line, message in deferred + length_notices:
            print(CONSOLE.annotate("notice", rel, line, message), file=stream)

# tests/skills/test_chain_check.py, #1739's case, from `else:` to its end:
        else:

            def crash(*_args, **_kwargs):
                raise RuntimeError("an arm raised, in this case")

            monkeypatch.setattr(chain, "routing_trailers", crash)
            with pytest.raises(SystemExit) as stopped:
                chain.main(["--baseline", "main", "--root", str(root)])
            assert stopped.value.code == 1
        if ends == "return":
            code = chain.main(["--baseline", "main", "--root", str(root)])
            assert code == 2
        seen = capsys.readouterr()
        joined = gate_joined(seen)
        assert said not in seen.out, joined
        assert seen.err.count(said) == len(rels), joined
        reason = (
            "cannot read the commits after main"
            if ends == "return"
            else "Traceback (most recent call last)"
        )
        assert seen.err.index(reason) < seen.err.index(said), joined
        exit_code = 2 if ends == "return" else 1
        quoted = quoting.Check("chain", exit_code, joined, None).first_lines()
        assert any(reason in ln for ln in quoted), joined

# tests/skills/test_chain_check.py, #1727's
# `test_names_each_grown_file_on_stderr_where_an_arm_raises`: its docstring's
# "where the traceback that follows them says why the check stopped" becomes
# "after the traceback that says why the check stopped", and
        with pytest.raises(SystemExit):
            chain.main(["--baseline", "main", "--root", str(root)])
```

The new `raise` assertion is shown red against `chain_check.py` at `70c9b411b` before the fix lands (contract rule 15).

```iadd
verdict: fixed 3f06a5269
location: `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/changelog.md`
answer: Took the proposal as written, after reading it against the code: `_checked` now has `except Exception`, which prints the traceback on stderr and ends in `raise SystemExit(1) from None`. `code` is still 2 there, so `finally` prints the deferred notices on stderr after it. The exit stays 1 and nothing outside the tests calls `chain_check.main` in-process (`git grep -n "chain.main(" -- tests` lists `tests/conftest.py` and `tests/skills/test_chain_check.py`), so no exit code moves. `GITCMD.Failed` keeps its clause above. The statements of the class: the module docstring's `Order:` paragraph now says an arm that raises exits 1 with its traceback as the reason, the comment at the new clause says the same, #1727's case `test_names_each_grown_file_on_stderr_where_an_arm_raises` now reads "after the traceback" and expects `SystemExit`, and this work's `raise` case asserts `Traceback (most recent call last)` stands before the first notice on stderr and in the quote of `first_lines`, exit code 1. `changelog.md` gained one sentence for what a person sees (contract rule 14). Seen red: the two cases that expect the exit (`-k "carried_notices_where or an_arm_raises"`) failed against the check at `70c9b411b`, `DID NOT RAISE SystemExit`. Mutants over `chain_check.py`: `traceback.print_exc()` replaced by `pass` was red, and `raise SystemExit(1) from None` replaced by `raise` was red. The search of the finding's `evidence:` (`git grep -n -F -e 'exception leaves' -e "exception's traceback" -e 'exception leaving' -e 'traceback that follows' -e 'an arm raises' -- skills tests docs`) now prints `chain_check.py:169` ("or an arm raises", the `Order:` paragraph), `chain_check.py:2627` (the new comment, "an exception leaving the interpreter", which states what a raised exception does outside this check) and the `raise` case's docstring in `tests/skills/test_chain_check.py`, each stating the new order; it is a sample, and a statement in other words would escape it. Class of the unit: every way `_checked` ends is a return of 0, 1 or 2 held by the cases of #1727 and #1739, `GITCMD.Failed` (held by the `git` case), an arm raising (held by the two `raise` cases), or an exception that is no `Exception`, such as `KeyboardInterrupt`, which still prints the notices before the interpreter's traceback; that last path is left as it is, since an interrupted run has no reason the quote must hold.
```

### 2. The file-length entry of the docstring and the comment above that arm still state the arm's order, which *Scope* item 2 and `## Removes` take out

```iadd
severity: should
kind: promise not shown
location: `skills/code-review/scripts/chain_check.py:20-21`, `skills/code-review/scripts/chain_check.py:2493-2498`
evidence: executed `git grep -n -i -E 'notices? (print|stand|come|last|after|before)|after every other arm|before every other arm|push.{0,15}out of|print before|prints? last' -- docs skills templates agents lib tests CONTRIBUTING.md README.md`; read `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/frame/design.md:74-76`, `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/frame/design.md:124-126`, `skills/code-review/scripts/chain_check.py:163-173`
```

Why it matters: *Scope* item 2 promises that "the file-length arm's entry and the comment above that arm stop stating their own order". `## Removes` rows 1 and 3 take out "The file-length arm's own statement that its refusals print first" and "The comment above the file-length arm stating that arm's order", and land both on the docstring's statement of H1. Row 3 allows the comment to cite it. The build moved the statement into an `Order:` paragraph (`chain_check.py:163-173`). The file-length entry still says "its refusals print before every other arm's lines (`Order:` below)" (`chain_check.py:20-21`). The comment still says "Its refusals print before any other arm's line, and every notice of the run waits in `deferred` and prints last, the file-length arm's notices after the rest, whichever way the run ends" (`chain_check.py:2493-2496`). Both cite `Order` and repeat it. A later change to the order then has three places to keep in step, and that is the copy #1727 left and this work set out to remove (`frame/design.md` *Grounding*, the policy row on *The rule a mechanism is kept against*). The search above printed these two places and `Order:` itself. No other file states the order. The search is a sample: a statement in other words would escape it.

```python
# skills/code-review/scripts/chain_check.py, the module docstring's
# `file length` entry, lines 18-23:
                refused at the config, and each counted file the change
                grew past the key's `guide` and what the reader names as
                not read are notices (`file_lengths`), each printed where
                `Order:` below places it; no root, as a check in CI finds
                where the root is local, reads no key

# skills/code-review/scripts/chain_check.py, `_checked`, the comment above
# `file_lengths(root, fork)`:
    # The file-length arm, on every pull request, declared or not. Every
    # notice of the run waits in `deferred` and prints in `finally`, where the
    # `Order` paragraph of the module docstring places each line. GitHub's
    # runner reads a workflow command on either stream.
```

```iadd
verdict: fixed 3f06a5269
answer: Took the proposal. The file-length entry of the docstring now reads "each printed where `Order:` below places it" and names no order of its own, and the comment above `file_lengths(root, fork)` says every notice waits in `deferred` and prints in `finally` where the `Order` paragraph places each line. The statement of the order stands in one place, the `Order:` paragraph. The finding's `evidence:` command (`git grep -n -i -E 'notices? (print|stand|come|last|after|before)|after every other arm|before every other arm|push.{0,15}out of|print before|prints? last' -- docs skills templates agents lib tests CONTRIBUTING.md README.md`) now prints `chain_check.py:171` (the `Order:` paragraph itself), `skills/verify/scripts/session_cost.py:3327` (another script's own lines, unrelated), `tests/skills/test_broad_gate.py:2466` and `tests/skills/test_chain_check.py:5749`, `:5944` (docstrings that say what the check printed before #1739 or what the case holds, not the order the check keeps), and `tests/skills/test_chain_check.py:2500` (a helper docstring on notices at a path, unrelated). It is a sample.
```

### 3. `pr.md` states neither the prompt budget nor what the gate reads, two of the answers `CONTRIBUTING.md` asks of a change to a gate

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/pr.md:1-17`, `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/frame/plan.md:57-62`
evidence: executed `git grep -n -i -E 'prompt budget|question to a person|puts no question|form the gate reads|not read|reads the same' 70c9b411b -- agentory/threads/1796171340-the-gate-quote-keeps-the-refusal`, which printed only `frame/plan.md:26` and `trail/phases/phase-1.md:30`, neither of them an answer; read `CONTRIBUTING.md:370-429`, `.github/PULL_REQUEST_TEMPLATE.md`, the orchestrator's dry run of `agentic pr-body` in the scratch directory
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* (`CONTRIBUTING.md:386-395` and `:407-415`) asks a pull request that changes a gate to say how many times it puts a question to a person, and to name the form the gate reads, what it names as not read, and the agent and step that judge the meaning of the same text. It adds that the prompt budget is "answered in the pull request body or [it is] not answered" (`CONTRIBUTING.md:423-426`). The repository's pull request template points a gate change at that section. `pr.md` answers the failure direction, through the quote of `frame/design.md` *Grounding*, and what goes, through the `## Removes` quotes. It answers the platforms through the `gaps.md` quote. The prompt budget and what the gate reads are in no record of the work item, so neither `pr.md` nor the body `agentic pr-body` composes from the records can carry them. The owner merging the release would read a gate change whose body skips two answers the guide requires. The search above found none. Pull requests #1752 and #1765 carry both answers as quotes of a frame row.

The fix is a row of `frame/plan.md` *Judgments of the run*, which the orchestrator writes, and `pr.md` bullets quoting it:

```markdown
| 2026-12-02 | What the pull request states for the prompt budget and for what the gate reads, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a gate change: the change puts no question to a person, and the chain check reads what it read at `25c8efa25`. | The change moves where the chain check prints its lines and adds no prompt, hook or question. No arm reads a form it did not read before, so each `not read:` line it printed it still prints, now after the refusals. The proofer and the inspector judge the meaning of the records the check reads, as before. | `CONTRIBUTING.md` *What a change to a gate must carry* |
```

```markdown
- "What the pull request states for the prompt budget and for what the gate reads, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a gate change: the change puts no question to a person, and the chain check reads what it read at `25c8efa25`." (`frame/plan.md` *Judgments of the run*)
- "The change moves where the chain check prints its lines and adds no prompt, hook or question. No arm reads a form it did not read before, so each `not read:` line it printed it still prints, now after the refusals. The proofer and the inspector judge the meaning of the records the check reads, as before." (`frame/plan.md` *Judgments of the run*)
```

```iadd
verdict: fixed ae76f127f
location: `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/pr.md`, `agentory/threads/1796171340-the-gate-quote-keeps-the-refusal/frame/plan.md`
answer: Repaired (the row is in `frame/plan.md` *Judgments of the run*) by the orchestrator in `ae76f127f`, which adds the row of `frame/plan.md` *Judgments of the run* and the two `pr.md` bullets quoting it; I wrote none of it. Account of the read of the fix pass's range, after `70c9b411b`: at `dfcf66592`, the commands were `bin/agentic range agentory/threads/1796171340-the-gate-quote-keeps-the-refusal --from 70c9b411b --out <scratch>/range-2.txt`, which printed `wrote: ..., 723 lines` and `bound: 40 lines, printed hunks cut at it: 5`, and I read the file to its last line. Its hunks are the orchestrator's `pr.md` and `plan.md` changes, the `chain_check.py` and `test_chain_check.py` changes of `3f06a5269` and `dfcf66592`, and the changelog sentence. No statement the read printed is contradicted by HEAD in a file I write. In frame files, `frame/design.md` H1 (d) says notices print "on stderr after the reason where it ends with 2 or an exception leaves `main`"; an exception no longer leaves `main` uncaught except one that is no `Exception`, and the run's notices still stand on stderr after the traceback that is its reason, so the sentence reads true of the behaviour and I name it for the orchestrator without a fold. `frame/design.md` *Scope* item 2 and `## Removes` name the `Exit:` paragraph for the order, where the build placed it in `Order:`, which the phase record already names as a departure. Run set: `bin/test tests/skills/test_chain_check.py tests/skills/test_broad_gate.py -q` 557 passed, 1 skipped; `bin/test tests/text tests/behaviour -q` 992 passed, 11 skipped; `uvx ruff format` and `uvx ruff check` on the two changed code files passed, all on macOS. The run on the real path, `python3 skills/verify/scripts/broad_gate.py --preflight --base dfcf66592 --root <clone> --keep-output <dir>` in a fresh `git clone --no-local` with nine `no work item` commits and one `no-such-item`, exited 1 and its `chain    exit 1` form quoted the `no-such-item` refusal as its second line.
```

## Confirmations

What matched: *Scope* item 1 and H1 (a) to (c), and (d) where the run ends with 0, 1 or 2. Every notice of the carried declarations, the undeclared run's `why` line and trailer notices, and the declared run's gathered notices now waits in `deferred` (`chain_check.py:2503`, `:2515-2516`, `:2616`). It prints in `finally` after the file-length refusals at `:2500-2501`, after the other arms' refusals at `:2517-2518` and `:2617-2618`, and after every exit-2 reason. The file-length notices print last (`:2627`). The judged line and the `--worktree` line still print first (`:2477-2491`). Read, and executed through the cases below.

What matched: the four print paths of *Scope* item 1 each meet a case of *Scope* item 3. The trailer case covers the undeclared path, ready and draft (`tests/skills/test_chain_check.py:5912-5936`). The declared case covers the gathered notices and the file-length notices last (`:5938-5960`). The `return` half of the exit-2 case covers the carried notices (`:5962-5998`), and the gate case covers the preflight (`tests/skills/test_broad_gate.py:2458-2497`). The draft row and the counting of lines in *Same lines, same exits* are held by the trailer case's single-line unpacks and its `len(notices) == quoting.QUOTED + 1`. Read.

What matched: the build's `seen red` claim. With `chain_check.py` set back to `25c8efa25`, which `840eb9815` holds unchanged, all six new cases failed. They failed on `assert (11 < 2)` twice, `assert (13 < 1)`, `said not in seen.out` twice and `'no-such-item' in` the `PREFLIGHT FAILED` form, the lines `trail/phases/phase-1.md:13-16` names. At the target they pass. Executed, under `## Probes`.

What matched: the run on the real path that the *Verified by* cell gives the build, which `trail/phases/phase-1.md:26-38` records. This round ran it again at the target: nine `IADD-Routing: no work item` commits and one `IADD-Routing: no-such-item` commit in the clone. The `PREFLIGHT FAILED` form quoted the trailer's refusal second under `chain    exit 1`. The cell names `bin/agentic gate`, and the build ran `broad_gate.py` directly. These are the same script: `agentic.py`'s `TOOLS["gate"]` names `skills/verify/scripts/broad_gate.py`. Executed.

What matched: the departure the crafter named, H1 stated in an `Order:` paragraph and not in `Exit:` (`trail/phases/phase-1.md:7`). *Scope* item 2 and the *Where it lands* cells of `## Removes` name `Exit:`. That is a coordinate no later step reads by value: the exception `skills/implement/orchestration.md` *A name is not folded* makes is the `Coordinate` column of a `## Removes` row. The rows' `Coordinate` cells hold, since the `Exit:` clause about the file-length notices is gone (`chain_check.py:175-178`). The `pr.md` quote of *Where it lands* at `pr.md:10` therefore names `Exit:`, the paragraph directly below `Order:`, and no reader acting on it does anything wrong. Read. What the entry and the comment still state is finding 2.

What matched: the `left to the build` row on exit 2. A declared run that ends with 2 still prints none of its gathered `notices`, as at `25c8efa25`, and only the carried notices move to after the reason. `gaps.md` `## Not done` says so (`gaps.md:12`). Read at `chain_check.py:2568-2595`.

What matched: each new case read against its group. The trailer and declared cases add notice kinds that #1727's `test_names_each_grown_file_after_a_trailer_refusal` and `test_names_each_grown_file_after_the_refusal_of_another_arm` do not hold. The gate case adds the trailer path beside the file-length gate case at `tests/skills/test_broad_gate.py:2499`. No new case covers only what its group covers. Read.

What matched: the records a later step acts on, read for what their reader does. `routing.md`'s `Branch` row names the branch under review. *Phases* row 1's Status `9b520560` is the commit the build closed at. `changelog.md:3` states the order of the target for every way the run ends with 0, 1 or 2. `gaps.md` `## Not verified` names the orchestrator for the broad gate and for the Linux and Windows legs. `frame/questions.md` has no open row, and no `pr.<lang>.md` is owed, since `Commit and pull request language` is English. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. The build hands over with the suite `unverified`, and that label is honest: `gaps.md:7` names the orchestrator. This round ran the two modules the change touches | `gaps.md:7` | the orchestrator, after the last round, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, before the inspector's spawn |
| The new cases on Linux and Windows. The build and this round ran them on macOS alone | `gaps.md:8` | the orchestrator, reading the `tests` workflow on the pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py tests/skills/test_broad_gate.py -q` in the clone at `70c9b411b` | exit 0, 557 passed, 1 skipped |
| `git checkout 25c8efa25 -- skills/code-review/scripts/chain_check.py`, then `bin/test tests/skills/test_chain_check.py tests/skills/test_broad_gate.py -q -p no:xdist -k "trailer_refusal_beside or trailer_refusal_before or declared_runs_refusal or reason_before_the_carried"`, then the file restored | exit 1, 6 failed: `assert (11 < 2)` for ready and draft, `assert (13 < 1)`, `said not in seen.out` for return and raise, `'no-such-item' in` the gate's form |
| `python3 <scratch>/test_tmp_exception_order.py <clone>`: the check run as a script with nine carried declarations and `routing_trailers` raising | exit 1; stdout held the judged line; stderr held the nine carried notices at lines 1 to 9, then `Traceback (most recent call last):` at line 10, through `RuntimeError: an arm raised, in this probe` at line 20 |
| `python3 <scratch>/test_tmp_quote.py <clone> exc.out exc.err 1`: that output through `broad_gate.py#Check.first_lines` | the judged line and eight carried notices; no line of the traceback |
| `python3 skills/verify/scripts/broad_gate.py --preflight --base 70c9b411b --root <clone> --keep-output <scratch>/keep` on a branch of the clone with nine `IADD-Routing: no work item` commits and one `IADD-Routing: no-such-item` commit, the branch deleted after | exit 1; `chain    exit 1` quoted the judged line, the `no-such-item` refusal, the `declared neither way` notice and five `no work item` notices |
