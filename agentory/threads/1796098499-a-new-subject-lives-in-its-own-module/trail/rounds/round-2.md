# Review round 2: 1796098499-a-new-subject-lives-in-its-own-module

```iadd
target: 15278f79, fixes 7b08c1e6..15278f79
```

This round verifies round 1's fix pass. The range runs from round 1's target `7b08c1e6` to `15278f79` and holds no merge of the base. The code reviewed is the diff of `6cad9ee3`, `e5924a35` and `cfb3bda7`. The records reviewed are the fold at `be667e29`, the gaps row at `f1cdce2d` and the orchestrator's records, each read whole at the target.

Facts carried from round 1 without re-deriving them: where the gate quotes a failing arm (`skills/verify/scripts/broad_gate.py:207`, `:938-941`), and every confirmation round 1 wrote under `## Confirmations` for code this range does not change. That covers A1 to A19, H1, H4 and H5, and the cost of the reading on a real tree. Facts this round re-established: the spans the light-route work item quotes, the template's *File length* sentences the folded `to` texts now cite, and the callers of `annotate`.

## Findings

### 1. On an exit 2 after the file-length arm, the gate's quote still holds the guide's notices and not the reason the check stopped

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:2302-2312`, `skills/code-review/scripts/chain_check.py:2321`, `skills/code-review/scripts/chain_check.py:2380`, `skills/code-review/scripts/chain_check.py:2399`, `skills/code-review/scripts/chain_check.py:2407`, `skills/code-review/scripts/chain_check.py:2411`, `skills/code-review/scripts/chain_check.py:2425-2427`, `skills/code-review/scripts/chain_check.py:2223-2225`, `skills/code-review/scripts/chain_check.py:20-24`, `tests/skills/test_chain_check.py`
evidence: executed `bin/test tests/skills/test_tmp_exit2.py -q -p no:xdist -s` (the round's probe, below); read `skills/verify/scripts/broad_gate.py:962`, `skills/code-review/scripts/chain_check.py:2218-2225`, `skills/code-review/scripts/chain_check.py:1435-1440`, `skills/code-review/scripts/chain_check.py:1659-1661`
reopens: round-1#1
recurs: round-1#1
```

Why it matters: round 1's close does not hold on the exit-2 paths. Its `answer:` names "the four `return 2` paths" as part of the class and says "The `finally` covers each". The `finally` prints the guide's notices last on stdout. But every exit 2 says why on stderr: each `return 2` inside the `try` prints its reason there first (`chain_check.py:2321`, `:2380`, `:2399`, `:2407`, `:2411`, and the readers' lines at `:1435-1440` and `:1659-1661`). `agentic gate` joins an arm's output as stdout and then stderr (`broad_gate.py:962`) before it quotes the first 8 lines. So a run that grew 7 or more counted files past the guide and stopped with exit 2 still has a quote holding the guide's notices, and the reason falls outside it. That is round 1's finding 1, on the paths its fix named and did not reach. Before the fix the notices also stood before the reason, so the fix left the defect standing. It did not add it.

The probe showed it. It grew one file more than `QUOTED` past a guide of 1, made `routing_trailers` return None as `test_refuses_to_run_where_the_commits_cannot_be_read` does, and joined the check's output as the gate does. The check exited 2. The quote held the run's first line and seven notices of grown files. "chain-check: cannot read the commits after main" stood on stderr, outside the quote.

The `try` holds five `return 2` paths, not four: `:2321`, `:2380`, `:2399`, `:2407` and `:2411`. The class also holds one way out that the `answer:` does not list. A git read inside the `try` that raises `GITCMD.Failed` runs the `finally` first, and only then does `main` print the reason on stderr and return 2 (`:2223-2225`). Both findings stand in `_checked`. The ways out of `_checked` after the arm are the five `return 2` paths, the `GITCMD.Failed` raise, the return where nothing is declared (`:2330`) and the last return (`:2424`). The two new cases hold the last two. No case holds the first six. Each case builds its quote from stdout alone, which matches the gate only where stderr is empty.

The fix keeps the notices last on whichever stream the run ends on. Exits 0 and 1 keep stdout. An exit 2 prints them on stderr after its reason, and the `GITCMD.Failed` line moves inside `_checked` so it stands before them. Not printing the notices on exit 2 was weighed and is not the fix. H3 has the check print a notice for each grown file wherever it runs its arms, and an exit 2 after this arm has run it. Precondition: the fix assumes that GitHub's runner reads a workflow command written to stderr as it reads one on stdout. The tree does not show that, so `## Not judged` names it. Where it does not hold, an exit-2 run loses its notices' annotations in CI. That run already fails the pull request, at a draft too.

```python
    kind = "error" if strict else "notice"
    # The file-length arm, on every pull request, declared or not.
    # `agentic gate` quotes the first lines of this check's output where its
    # chain arm fails, stdout's before stderr's (`broad_gate.run`). The arm's
    # refusals print before any other arm's line, so that quote holds them.
    # Its notices print last, whichever way the run ends: on stdout after
    # every other arm's lines where it ends with 0 or 1, and on stderr after
    # the reason where it ends with 2. One stands for each file the change
    # grew past the guide, and printed before that refusal or that reason
    # they would fill the quote and push it out.
    length_problems, length_notices = file_lengths(root, fork)
    for rel, line, message in length_problems:
        print(CONSOLE.annotate(kind, rel, line, message))
    code = 2
    try:
        # The body as it stands at 15278f79, with each `return 2` unchanged,
        # and each of its two other returns, at :2330 and :2424, written as:
        #     code = 1 if (problems or length_problems) and strict else 0
        #     return code
        ...
    except GITCMD.Failed as unanswered:
        # `main`'s line, said here so that it stands before the notices.
        print(f"chain-check: {unanswered.line}", file=sys.stderr)
        return 2
    finally:
        said = sys.stderr if code == 2 else sys.stdout
        for rel, line, message in length_notices:
            print(CONSOLE.annotate("notice", rel, line, message), file=said)
```

The module docstring at `chain_check.py:20-24` changes with it, to: "its refusals print before every other arm's lines, so the gate's quote of a failing chain arm holds them, and its notices last, on stdout after every other arm's lines or, where the check ends with exit 2, on stderr after the reason, so they push neither out of that quote". Two cases are owed in `tests/skills/test_chain_check.py` `Test_main`, each growing `grown_past_the_guide`'s files and joining `out` and `err` as `broad_gate.run` does. In the first, `routing_trailers` returns None. In the second, a git read inside the arms raises `GITCMD.Failed`, as the file's `unanswered` helper makes it. Each asserts exit 2 and that the reason stands in `quoting.Check(...).first_lines()`.

```iadd
verdict: fixed 50e26e5f
answer: The fix is the paste-ready one: `code` starts at 2, the two returns of 0 or 1 set it, `_checked` now catches `GITCMD.Failed` itself and prints `main`'s line, and the `finally` prints the notices on stderr where `code` is 2 and on stdout otherwise; the comment, `_checked`'s docstring and the module docstring's arm and exit paragraphs say so (`50e26e5f`, `ba6f356b`), and `a74c30ba` names the stream `stream`, since `said` already held the body arm's reason. It adds a branch and no unit and replaces no mechanism. The fix rests on GitHub's runner reading a workflow command on stderr as on stdout. That was read, not run: in `actions/runner` at `4812b901`, `ScriptHandler.cs:333-336` gives each stream its own `OutputManager`, and `OutputManager.cs:77-90` hands every line holding `::` to `TryProcessCommand` whichever stream it came on. A new row of `gaps.md` `## Not verified` names that premise for a person at the run of Q1. Not printing the notices on exit 2 was weighed and dropped, since H3 has the check print them wherever it runs its arms. Every way `main` and `_checked` end, read from their code at `ba6f356b`, with the stream of its reason and the case that holds it. Before the arm, nothing of the arm is printed yet: argparse's refusal (stderr, exit 2), the four `return 2` of `_checked` where the shared reader will not load, the root is no repository, the baseline does not resolve or the diff cannot be read (stderr), and a `GITCMD.Failed` raised before the `try`, which `main` reads (stderr). These end before the arm prints a line, so no notice can stand before their reason; the fix does not touch them, and `test_refuses_a_git_that_did_not_answer_in_one_line` and `test_refuses_a_baseline_that_does_not_resolve_with_exit_2` are among the cases that already hold them. After the arm, there are five `return 2` where the trailers, a declared design's rule changes, the body, an edited design's rule changes or the originals cannot be read, each with its reason on stderr, and a `GITCMD.Failed` raised inside the `try`, read now by `_checked` (stderr). Each is held by one parameter of `test_names_each_grown_file_after_the_reason_the_check_stopped` (`trailers`, `rule_changes`, `body`, `edited_rule_changes`, `originals`, `git`), which joins stdout and stderr as `broad_gate.run` does. The case asserts exit 2, the notices as the last lines of stderr and on no line of stdout, and the reason inside `broad_gate.Check.first_lines()`. The return where nothing is declared and the last return, each with exit 0 or 1 and its lines on stdout, are held by round 1's two cases. An exception the check does not catch leaves `main` with the notices on stderr and the traceback after them, held by `test_names_each_grown_file_on_stderr_where_an_arm_raises`. Its last line, the reason, already falls outside the gate's 8-line quote: a traceback through `<module>`, `main`, `_checked` and an arm holds at least ten lines. So the notices before it change only how many of the traceback's first lines the quote holds. Each of the six parameters was seen red against the check at `15278f79`, at the last-lines assertion, and the crash case against the same stream choice (executed). `agentic mutate` read `red` on seven breaks (executed): notices always on stdout, which turned all six parameters red; notices always on stderr, which turned round 1's two cases red; `code` starting at 0; the `except GITCMD.Failed` removed, which turned `git` red; and each of the two returns of 0 or 1 leaving `code` unset. The two stream breaks also read `red` again after the rename. On the real path, `agentic gate --preflight --base origin/main` in the scratch repository of round 1's pass, a branch that grew eleven files past the guide and carried a trailer naming no declared work item, still exited 1 with the trailer's refusal as the fifth line quoted of the chain arm. The check's workflow command line there still refused `src/a,b:c.py` and `src/long.py` and exited 1 (executed). A real run ending with exit 2 after the arm was not reached: a design whose bytes do not decode left the check at exit 1, so the cases' stand-in readers hold those paths. The narrow set, the same files as round 1's pass, passed at `d2bd4670` with 2960 passed and 12 skipped. After the later commits, `bin/test tests/skills/test_chain_check.py tests/text tests/behaviour -q` passed at `ba6f356b` with 1246 passed and 11 skipped (executed); the full suite is the orchestrator's broad run. `d2bd4670` also brings `changelog.md` in line with the fold at `38f854db`: the check now refuses a `config.json` that will not read in a repository that wrote no key, and so fails a ready pull request that declares no work item, where before only one that declares a work item failed.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: `lib/console.py:116-143` escapes `%`, CR and LF in the message, and those three with `:` and `,` in the `file=` value, `%` first, on the path as `git_path` spells it. The probe printed `file=src/a%2Cb.py`, `file=src/a%3Ab.py` and `file=src/a%0A%3A%3Astop-commands%3A%3Ax.py`, each as one line, and a message holding a line feed and `::warning::` as one line (executed). Against the class list the fix owed: the fix adds escapes and replaces no mechanism, and the finding is not a race. The `answer:` names one surviving mutant, `git_path(path)` replaced by `path`, and hands it to a case: with that break the Windows case failed and the other 15 cases of the file passed (executed). Both new cases failed against `lib/console.py` at `be667e29` (executed). The callers are the eight calls in `chain_check.py` and the one in `unverified_check.py`, listed by `git grep -n "annotate(" -- '*.py' ':!tests'` (executed). Writers of workflow commands outside `annotate` stand outside the class, and #1740 holds them. How GitHub's runner renders the escaped line is the new row at `gaps.md:11`, given to a person, and `agentic pr-body` puts that row into the body (executed).

```iadd
confirms: round-1#3
```
What holds: the `to` texts at `frame/design.md:107`, `:112`, `:121-135` and `:165-173` now cite `templates/setup/config.md` *File length* where they restated it. That section states each fact they cite: why the value is an object (`:540-545`), what is counted, refused and named, an unreadable `config.json` among them (`:570-620`), and the gate's lines, its `grew:` line and what fails the run (`:594-601`) (read). The check's run over the branch worktree printed no notice that a `to` repeats a passage (executed). The light-route work item's `from` lines on its branch, `` `File length` is the exception, and its value is an object: its exceptions are a list of paths, `` and `` `File length` 만은 예외로, 값이 객체입니다. 이 키의 예외 목록은 ``, each stand word for word in the folded `to` texts (executed: `git show` of its `frame/design.md`).

```iadd
confirms: round-1#4
```
What holds: `frame/plan.md:83` now points the platform at a row of `gaps.md` `## Not verified`, and `gaps.md:10` is that row. It names Linux and Windows and gives them to the orchestrator. `.github/workflows/test.yml` runs the suite on ubuntu and on Windows on every pull request, so the legs the row names exist (read). `pr.md:9` quotes the rewritten sentence as it stands, and the body `agentic pr-body` composes at the target holds the row (executed).

What matched: the two new cases of `Test_main` failed against `chain_check.py` at `be667e29` (executed), and round 1's quote probe, written again, now shows the records arm's refusals inside the quote, with the 13 grown-file notices as the check's last 13 lines (executed). This holds for the exits 0 and 1. Finding 1 covers the exit 2.

What matched: the fold's new sentences in `frame/plan.md` *Operational impact* and D12, and the folded `to` at `frame/design.md:121-135`, agree with A9 as built. `lib/file_length.py:309-311` and `templates/setup/config.md` *File length* refuse a `config.json` that will not read whether or not it holds the key (read).

Outside the findings, `frame/plan.md:80` and its quote at `pr.md:7` say the check before this work "refused nothing" for a `config.json` that will not read. At `bb8f64cc` the body arm already refused such a file at a ready pull request that declares a work item, through `pr_body.py#first_part`'s read of the language keys (read: `git show bb8f64cc:skills/code-review/scripts/pr_body.py`, `first_part`). So the new refusal is new only where the body arm does not run, a pull request that declares nothing among them. The sentence overstates the change and does not understate it, so its reader does nothing wrong on it, and the round opens no finding. `changelog.md:3` likewise names "a key that will not read" and not a `config.json` that will not read in a repository with no key. That file already fails every command that reads it.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. The round ran the changed test files and their neighbours alone and labels the suite `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, once the rounds settle |
| Whether the installed workflow refuses a file past the limit on GitHub Actions, and how GitHub's runner renders an escaped path | `frame/questions.md` Q1, `gaps.md:8`, `gaps.md:11` | a person, as Q1 names |
| Whether GitHub's runner reads a workflow command written to stderr as one on stdout, which finding 1's fix assumes | `skills/code-review/scripts/chain_check.py:2425-2427` | the fix pass, which states its source or takes the other fix and says what it costs against H3; and a person at Q1's run |
| What a proofer does under the tree's `agents/proofer.md`. This round ran under the installed definition, and its chain run printed no notice of a grown file, since this repository sets no `File length` key | `gaps.md:9` | the orchestrator, as phase 3's *Verified by* cell gives it |
| The cases on Linux and Windows | `gaps.md:10` | the orchestrator, reading the `tests` workflow's legs on the pull request |

Finding 1 is open. What comes due is a fix pass on it and a verifying round on that pass. After that come the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_console.py tests/skills/test_chain_check.py tests/skills/test_unverified_check.py tests/lib/test_file_length.py tests/skills/test_broad_gate.py tests/skills/test_settle.py tests/test_censuses.py -q`, in a clone at the target | 1011 passed, 1 skipped, exit 0 |
| `git checkout be667e29 -- skills/code-review/scripts/chain_check.py lib/console.py`, then `bin/test tests/skills/test_chain_check.py tests/lib/test_console.py -q -p no:xdist -k "grown_file_after or escaped_as_the_runner or windows_path_as_git"`, in the clone | 4 failed, each new case; the two files restored to `15278f79` after |
| `lib/console.py` with `git_path(path)` replaced by `path`, then `bin/test tests/lib/test_console.py -q -p no:xdist`, in the clone | 1 failed, the Windows case; 15 passed; the file restored with `git checkout` after |
| `python3 test_tmp_r2.py`: the clone's `config.json` given `"File length": {"guide": 400, "paths": ["**"]}`, the check run under `--inspecting --worktree`, its output cut by `broad_gate.Check.first_lines`; then `annotate` under `GITHUB_ACTIONS` | exit 1; the 8 quoted lines hold the records arm's refusals at `round-1.md:51`, `:99` and `:0`; the 13 notices of grown files are the last 13 lines; the escaped lines finding 1's confirmation quotes; the clone's `config.json` restored with `git checkout` after |
| `bin/test tests/skills/test_tmp_exit2.py -q -p no:xdist -s`: grows 9 files past a guide of 1, `routing_trailers` returning None, stdout and stderr joined as `broad_gate.run` joins them | exit 2 from the check; the quote holds the run's first line and seven notices; the reason "cannot read the commits after main" stands on stderr, outside the quote; the probe's assertion failed |
| `python3 skills/code-review/scripts/chain_check.py --baseline c81160aa --root <the branch worktree> --worktree`, before the record was written | exit 0; notices that round 1's two fixed findings and the commits after its target await a round, and that the work item holds no gate record or inspection; no notice at `frame/design.md` |
| `bin/agentic pr-body agentory/threads/1796098499-a-new-subject-lives-in-its-own-module --body <scratch>/body.md --base origin/release/next`, in the clone | exit 0; the body's `## Not verified` holds the rows at `gaps.md:10` and `:11` |
