# Review round 1: 1796098499-a-new-subject-lives-in-its-own-module

```iadd
target: 7b08c1e6 against origin/release/next
```

The target is the branch at `7b08c1e6`, reviewed against the release branch at `c81160aa`, which the branch merged at `ac3143ac`. The merge brought in other work items' text and holds no resolution of this work item's own, so the round reviewed the work item's own commits from `bb8f64cc` and held the records against the merged tree. This is the first round: no earlier record exists, so no fact is carried and every verdict below is this round's own.

## Findings

### 1. A failing chain arm's quote in the gate holds the guide's notices and not the refusal the arm failed on

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:2299-2308`, `skills/code-review/scripts/chain_check.py:19-23`, `tests/skills/test_chain_check.py`
evidence: executed `python3 test_tmp_quote.py` (the round's probe, below); read `skills/verify/scripts/broad_gate.py:207`, `skills/verify/scripts/broad_gate.py:938-941`
```

Why it matters: `agentic gate` quotes the first 8 non-blank lines of a failing arm's output (`QUOTED` at `skills/verify/scripts/broad_gate.py:207`, `Check.first_lines` at `:938-941`). The orchestrator reads that quote to learn why the arm failed. The new arm prints its refusals and then its notices before every other arm's lines (`chain_check.py:2304-2308`). The notices include one line for each counted file the change grew past the guide. So where a branch grew seven or more such files and the chain arm fails on another arm's refusal, the quote holds only the guide's notices. Those notices decide nothing, and the refusal that failed the arm falls outside the quote.

The probe showed it on this branch. It gave the clone's `agentory/config.json` a `File length` key with a `guide` of 400 over `**`, and ran the check as the gate runs it, under `--inspecting`. The check exited 1 on the records arm's refusal at `routing.md:0`, "declares `through the review chain` and ... holds no `round-N.md`". The 8 quoted lines were the two lines on how the run was judged and six notices of grown files. The refusal stood below them. The gate passes no `--worktree`, so its quote would hold seven notices.

The comment at `chain_check.py:2300-2303` and the module docstring at `:19-23` give the order as the reason the quote holds the arm's lines. That holds for the arm's refusals. It does not hold for its notices, which then push every other arm's lines out of the quote. Where the lines stand is a choice `frame/plan.md` *Alternatives considered* leaves to the build, so this finding takes no frame sentence as its ground. No case holds the quote of a chain arm that fails on another arm while grown-file notices stand.

The fix keeps the refusals first, which `test_refuses_it_under_inspecting_on_the_line_after_the_first` pins, and prints the notices after every other arm's lines, whichever return ends the run:

```python
    kind = "error" if strict else "notice"
    # The file-length arm, on every pull request, declared or not. Its
    # refusals print before any other arm's line, so the lines `agentic gate`
    # quotes of a failing chain arm hold them. Its notices print after every
    # other arm's lines, whichever return ends the run: one stands for each
    # file the change grew past the guide, and printed first they would fill
    # that quote and push out the refusal another arm failed on.
    length_problems, length_notices = file_lengths(root, fork)
    for rel, line, message in length_problems:
        print(CONSOLE.annotate(kind, rel, line, message))
    try:
        # The rest of `_checked`, from `for rel, line, message in carried:`
        # to its last `return`, unchanged and indented one level.
        ...
    finally:
        for rel, line, message in length_notices:
            print(CONSOLE.annotate("notice", rel, line, message))
```

The module docstring at `chain_check.py:20-22` changes with it, to: "its refusals print before every other arm's line, so the gate's quote of a failing chain arm holds them, and its notices after every other arm's lines". A case owed in `tests/skills/test_chain_check.py` `Test_main`: a branch that grows more counted files past the guide than `QUOTED` and fails another arm under `--inspecting`. The case asserts that the other arm's refusal stands before the first notice of a grown file.

```iadd
verdict: fixed 6cad9ee3
answer: The arm's refusals still print first, and its notices now print in a `finally` after every other arm's lines, whichever return ends `_checked`; the comment and the module docstring state both, as the paste-ready fix has them. The fix wraps the existing body in a `try` and adds no unit, and it replaces no mechanism, since what each arm decides and the exit code stay as they were. The class is each way `_checked` ends after the arm, read from its code at `6cad9ee3`: the return where nothing is declared, the four `return 2` paths, and the last return. The `finally` covers each, and a case holds each of the two that can exit 1: `test_names_each_grown_file_after_the_refusal_of_another_arm` fails the records arm under `--inspecting` with a work item declared, and `test_names_each_grown_file_after_a_trailer_refusal` fails a trailer with nothing declared. Each grows one file more past the guide than `broad_gate.QUOTED`, and asserts that the notices are the check's last lines and that the refusal stands in `broad_gate.Check.first_lines()`. Both were seen red against the check at `be667e29`, at the last-lines assertion (executed). `agentic mutate` on two breaks, the notices printed before the `try` again and the `finally` iterating nothing, read `red` in both cases, the first at the quote assertion and the second at the last-lines assertion (executed). On the real path, `agentic gate --preflight --base origin/main` in a scratch repository whose branch grew eleven files past the guide and carried a trailer naming no declared work item exited 1, and the trailer's refusal was the fifth line it quoted of the chain arm, before every notice of a grown file (executed). The other arms print their own notices before their refusals at both exits, as they did before this work, so enough of those notices can still push a refusal out of the quote; that order is outside this finding's class, and the hand-back names it for a follow-up.
```

### 2. In CI, a counted file's path is printed into a workflow command unescaped

```iadd
severity: should
kind: unforeseen defect
location: `lib/console.py:116-127`, `skills/code-review/scripts/chain_check.py:2305-2308`
evidence: executed `python3 test_tmp_annotate.py` (the round's probe, below); read `lib/console.py:116-127`, `lib/file_length.py:89-93`, `lib/file_length.py:118-122`
```

Why it matters: the new arm annotates every counted file past the limit, and every counted file the change grew, at its own path (`chain_check.py:2305-2308`). That is any path of HEAD's tree that the repository's globs match. Before this work the check annotated the paths of the plugin's own records, test files and rule documents. `lib/console.py#annotate` writes the path into the `file=` property of a GitHub workflow command unescaped. It also writes the message unescaped (`lib/console.py:126-127`). The refusal's sentence names no path (`lib/file_length.py:89-93`), and neither does the guide's notice (`:118-122`), so the `file=` property is the line's only statement of which file it is.

The probe printed, under `GITHUB_ACTIONS`:

- `::error file=src/a,b.py,line=0::4 lines, past the ...` for `src/a,b.py`;
- `::error file=src/a:b.py,line=0::...` for `src/a:b.py`;
- a line holding a raw line feed, followed by `::stop-commands::x.py,line=0::...`, for a path holding a line feed.

GitHub's runner should end a property value at `,`, so the first annotation names `src/a` or no file, and the person reading it is not told which file was refused. A line feed in a path ends the command, and the rest of the path prints as a line of its own. Where that rest opens with `::`, the runner reads it as a workflow command written by whoever named the file. The pull request still fails on the exit code. The class is every caller of `annotate` (`agentic unverified` among them), so the fix stands in `annotate` and reaches each one. It sits at no OS boundary and reads only strings:

```python
def _escaped(value, prop=False):
    """VALUE as a workflow command carries it, for GitHub's runner to
    unescape: `%`, CR and LF always, and `:` and `,` too in a property's
    value, where they would end it."""
    value = value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return value.replace(":", "%3A").replace(",", "%2C") if prop else value


def annotate(kind, path, line, message):
    """A GitHub annotation in CI, a plain line anywhere else. In CI the path
    and the message are escaped as the runner reads a workflow command, so a
    path holding `,`, `:` or a line break stays one property of one line."""
    if os.environ.get("GITHUB_ACTIONS"):
        # (the comment on `git_path` stays as it stands)
        from gitcmd import git_path

        where = f" file={_escaped(git_path(path), True)},line={line}" if path else ""
        return f"::{kind}{where}::{_escaped(message)}"
    return f"{path}:{line}  {message}" if path else message
```

A case owed in `tests/lib/test_console.py`, under `GITHUB_ACTIONS`: a path holding `,`, `:` and a line feed comes back as one line, with each of the three escaped in `file=`.

```iadd
verdict: fixed e5924a35
location: `lib/console.py`, `tests/lib/test_console.py`
answer: In CI `annotate` now escapes `%`, CR and LF in the message, and those three with `:` and `,` in the `file=` value, `%` first, as the paste-ready fix has it. The escapes stand in `annotate`'s body and not in a helper `_escaped`, since a new module-level name is a unit the frame does not hold (`skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold*). The fix adds to the way that stands and replaces no mechanism. The class is every caller of `annotate`, listed by `git grep -n "annotate(" -- '*.py' ':!tests'`: at `e5924a35`, the eight calls in `skills/code-review/scripts/chain_check.py` and the one in `skills/verify/scripts/unverified_check.py`, which the fix in `annotate` reaches; the `annotate` of `evals/scripts/noninferiority.py` is another function. `test_accepts_a_path_and_a_message_escaped_as_the_runner_reads_them` holds the five escapes of the path, the three of the message, the `:` and `,` the message keeps, and the plain line outside CI. It was seen red against `annotate` at `be667e29`, which printed both raw (executed). `agentic mutate` read `red` on each of eight breaks: each of `%`, CR and LF taken out, `%` moved last, each of `:` and `,` taken out of the property, the message left unescaped, and `:` and `,` escaped in the message (executed). One break survived that case: `git_path(path)` replaced by `path`, which no input tells apart where `os.sep` is `/`. `test_accepts_a_windows_path_as_git_spells_it_before_it_is_escaped`, committed at `cfb3bda7`, monkeypatches `os.sep` and read `red` on it (executed). On the real path, the check run with `GITHUB_ACTIONS` set and a ready payload in a scratch repository refused `src/a,b:c.py` as `::error file=src/a%2Cb%3Ac.py,line=0::...` (executed); how GitHub's runner renders that line is a new row of `gaps.md` `## Not verified`, for a person at the run of Q1. Writers of workflow commands that do not go through `annotate`, in `.github/scripts/` and `.github/workflows/hygiene.yml`, are a sample found by `git grep -n '"::\|f"::\|::error\|::notice\|::warning'`; they stand outside this finding's class, and the hand-back names them for a follow-up.
```

### 3. Three `to` texts of `## Rule changes` repeat `templates/setup/config.md` *File length*, which the template keeps after the settle

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:107`, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:112`, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:121-143`, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md:172-184`, `templates/setup/config.md:542-545`, `templates/setup/config.md:580-601`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline c81160aa --root <the branch worktree> --worktree`; read `templates/setup/config.md:538-601`
```

Why it matters: the settle writes each `to` into the policy root as it stands. The template is shipped and keeps its section. So after the settle, each fact below stands in two files, and a later change to one leaves the other stating the old fact. The pull request check printed three notices on this frame:

- "this `to` repeats a passage of `templates/setup/config.md`: 19 of its runs of 15 words stand there, one of them "its exceptions are a list of paths, each with a reason in a person's words,"" at `frame/design.md:107`;
- "this `to` repeats a passage of `templates/setup/config.md`: 11 of its runs of 15 words stand there, one of them "head's tree whatever the pull request changed, so a tree that passes holds no unlisted"" at `frame/design.md:121`;
- "this `to` repeats a passage of `templates/setup/config.md`: 9 of its runs of 15 words stand there, one of them "and agentic gate --record writes them as the grew: line of the run block, which"" at `frame/design.md:172`.

The repeated passages are why `File length` is an object (`templates/setup/config.md:542-545`), what the check refuses and names, the limit read over HEAD's tree among them, the proofer's judgment of a grown file (`:580-592`), and what the gate prints and records (`:594-601`). *Scope* item 6 makes the template the key's one home for what the check names and refuses. The `to` at `:121` already cites that home. So the fix takes the design's side and has each `to` cite the home where it restated it. The Korean edition at `:112` restates the same reason as `:107`, and the check reads no Korean against the template, so the fix owes it the same change. The template's side is the alternative for each fact, and the framer's fold weighs it.

Overlap with the release: the work item of #1704, #1723 and #1725 quotes, as its `from`, the span of `:107` from `` `File length` is the exception `` to `a list of paths,`, and the span of `:112` from `` `File length` 만은 예외로 `` to `이 키의 예외 목록은` (`frame/plan.md` *Overlap with the release*). The fix below leaves both spans word for word and changes only what follows them. Its `from` therefore still stands, and the fold's hand-back still names the change for the orchestrator to carry to that work item. The operations on `docs/checks/the-pull-request-check.md` and `docs/running/the-broad-gate.md` stand in no span that row names.

```text
:107, the `to`:
  to: A key written twice has no value, and neither has a key whose value is not of the JSON type `templates/setup/config.md` gives it, and every other key is read. Each value is a string in the grammar that file gives its key, so a shell command carries a pipe as written. `File length` is the exception, and its value is an object: its exceptions are a list of paths, each with a reason, and `templates/setup/config.md` *File length* says why that list is read from the parser and not cut from a string.

:112, the `to`:
  to: 두 번 적힌 키는 값이 없고, 값이 `templates/setup/config.md` 가 그 키에 정한 JSON 타입이 아닌 키도 값이 없으며, 나머지 키는 읽습니다. 값은 그 파일이 키에 정한 문법의 문자열이므로, 셸 명령은 파이프를 적힌 그대로 담습니다. `File length` 만은 예외로, 값이 객체입니다. 이 키의 예외 목록은 경로마다 이유가 붙는 목록이고, 그 목록을 문자열을 잘라서가 아니라 파서가 돌려준 값으로 읽는 까닭은 `templates/setup/config.md` *File length* 가 말합니다.

:121-143, the `to` of the `add`:
  to: **On every pull request, declared or not, the check reads
    `agentory/config.json`'s `File length` key, refuses each file past the
    key's `limit` that its `exceptions` do not name, and names each file
    past its `guide` that the pull request grew.** The gate runs on the
    orchestrator's machine, and a pull request a person opens never passes
    through it, so the limit is held here as well. The key's home is
    `templates/setup/config.md` *File length*, which states what is
    counted, refused and named and what each state of the key does, and
    `lib/file_length.py` is its one reader, for this check and for
    `agentic gate`. A refusal fails a ready pull request and prints at a
    draft, as every refusal of the check does, and a grown file's notice
    refuses nothing. A base the check cannot diff ends it with exit 2
    before this reading, as before every other arm, so nothing is counted
    there.
    check: tests/skills/test_chain_check.py

:172-184, the `to` of the `add`:
  to: **The gate names each file the change grew past the `File length`
    key's `guide`, in its report and in the run block it records, and
    refuses nothing for it.** The chain arm's output is kept in a file, so
    a notice printed only there would not reach the orchestrator or the
    pull request. The gate therefore reads `lib/file_length.py`'s reading
    itself, the one the pull request's check prints, and has no arm of its
    own for a file past the `limit`. `templates/setup/config.md`
    *File length* states which lines it prints, the `grew:` line it records
    and what fails the run.
    check: tests/skills/test_broad_gate.py
```

After the fold, the run of the check this finding's evidence names prints none of the three notices.

```iadd
verdict: fixed be667e29
location: `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/design.md`
answer: The framer's fold at `be667e29` has the four `to` texts the finding names cite `templates/setup/config.md` *File length* where they restated it, in the words of the paste-ready text, and leaves word for word the two spans the light-route work item quotes as its `from` (read: the `frame/design.md` hunks of `agentic range` from `7b08c1e6`). The fix pass edited no frame file. The finding's evidence command, `python3 skills/code-review/scripts/chain_check.py --baseline c81160aa --root <the branch worktree> --worktree`, run again after the pass's last fix commit, exited 0 and printed no notice that a `to` repeats a passage of the template (executed).
```

### 4. The pull request body defers the platforms to the build, and no record the body carries names one

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/frame/plan.md:83`, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/pr.md:8`, `agentory/threads/1796098499-a-new-subject-lives-in-its-own-module/gaps.md:5-9`
evidence: executed `grep -rn -i "macos\|linux\|windows\|darwin\|platform" agentory/threads/1796098499-a-new-subject-lives-in-its-own-module`; read `CONTRIBUTING.md:395-397`
```

Why it matters: `CONTRIBUTING.md` *What a change to a gate must carry* asks the pull request to name each platform the contributor could not test. `frame/plan.md:83`, which `pr.md:8` quotes into the body, answers that item with "the build names the platforms it ran on". The search printed no platform in any record of the work item, `gaps.md` and the three phase records among them. So the owner who reads the body for that item finds the answer deferred to a statement that no record makes. The earlier work item of #1729 answered the same item with a row of its `gaps.md` `## Not verified`, which the body copies. The platform below is the one this session's environment reports. The crafter confirms it from its own runs before the row is written:

```text
frame/plan.md:83, the sentence on the platform:
  Platform: the reading runs git and reads bytes and inspects no process; the build ran its cases on macOS alone, and `gaps.md` `## Not verified` names Linux and Windows.

gaps.md, a row of `## Not verified`:
  | the cases of `lib/file_length.py`, of the check's file-length arm and of the gate's lines, on Linux and Windows. The three phases ran them on macOS alone | the orchestrator, reading CI's runs on the pull request |

pr.md:8: the quote is taken again from `frame/plan.md:83` as rewritten, since `agentic pr-body` refuses a quote its record no longer holds.
```

```iadd
verdict: fixed f1cdce2d
answer: `f1cdce2d` adds the row of `gaps.md` `## Not verified` that the sentence of `frame/plan.md` *Operational impact*, as the framer's fold rewrote it at `be667e29`, points at. The row says the cases of the reading, of the arm, of the gate's lines and of `annotate` ran on macOS alone in this fix pass, as `uname -srm` printed `Darwin 25.5.0 arm64` and the test runner's interpreter printed `macOS-26.5-arm64-arm-64bit-Mach-O 3.13.9`, and it gives Linux and Windows to the orchestrator, reading the `tests` workflow's legs on the pull request. The phase records name no platform, so the row states this pass's runs and not theirs. `pr.md` at HEAD already quotes the rewritten sentence, from `be667e29` (read), and the fix pass did not edit it. The finding's evidence command, `grep -rn -i "macos\|linux\|windows\|darwin\|platform" agentory/threads/1796098499-a-new-subject-lives-in-its-own-module`, run again after the pass's last fix commit, prints the new row at `gaps.md:10`, the rewritten sentence at `frame/plan.md:83` and its quote at `pr.md:9`; it also prints Q1 and its quote, which name GitHub Actions, the judgment row of this finding, and this record (executed). The fix pass's narrow set, `bin/test` on `tests/text`, `tests/behaviour`, `tests/test_workflows.py`, `tests/lib/test_file_length.py` and each test file under `tests/` that `git grep -l -e console -e chain_check` names, passed at `cfb3bda7` with 2954 passed and 12 skipped (executed); the full suite is the orchestrator's broad run. `changelog.md` is unchanged: neither fix changes a sentence it states, and its "at its own path" holds in CI now for a path holding a `,`.
```

## Confirmations

What matched: *Scope* item 1 and D4. The key's grammar and the reading stand in `lib/file_length.py` (read, whole). `lib/config.py` gains docstring sentences and no grammar of the key (read, `git diff c81160aa HEAD -- lib/config.py`). `chain_check.py#file_lengths` at `:2141-2155` and `broad_gate.py#grown` at `:1609-1616` are calls into the module. The gate's `_left_out`, `grew_value` and `grew_lines` at `broad_gate.py:1619-1647` compose H4's line and the report lines that D6 gives the gate. The placement holds, read.

What matched: A1, A2, A3, A7 to A10, A12 and A14 in `lib/file_length.py#read` and `#declared`, and in the arm at `chain_check.py:2299-2308` with both exits at `:2326` and `:2420` taking `length_problems`. Each has a case in `tests/lib/test_file_length.py`, `tests/skills/test_chain_check.py` or `tests/skills/test_broad_gate.py`. Phase 1's record gives its seen-red runs and its mutation table, and its real-path runs as executed by the crafter. The narrow run below passed those files, executed.

What matched: H1's glob reading. A probe over a scratch repository showed `:(glob)tests/*` and `:(glob)tests/*.py` naming `tests/top.py` and not `tests/deep/below.py`, and `:(glob)src/*.py` naming nothing inside a directory named `src/x.py`, executed. A literal directory such as `tests` names every file below it, as git reads a pathspec; H1 says the glob is git's.

What matched: A4 to A6 and A15, and H4's order. `read` orders the counted paths by their UTF-8 bytes (`lib/file_length.py:299-301`), which is git's index order. `lib/fields.py`'s `GREW_ENTRY` refuses a backtick, CR and LF in a path, and `_left_out` leaves out the same three. `lib/blocks.py` ends a line at LF and CR alone (`lib/blocks.py:116`), so no other separator splits the line (read). The A6 case runs `--check` on the composed body, executed in the narrow run.

What matched: A11, A13 and D15. `lib/config.py#config_value` still refuses a value that is not a string for the asked key alone, and the A11 case reads `Broad gate` beside an object-valued `File length` (read, executed in the narrow run). A13's notice stands in the reading given no merge base. The check stops with exit 2 before its arms at `chain_check.py:2245-2248`, as D15 states. Phase 1's record says the case holds the reading "over two unrelated histories". The case at `tests/lib/test_file_length.py:532-544` hands `read` a fork of None and builds no such history. That is what the reading is handed, and the gate's `grown` hands it None for unrelated histories (`broad_gate.py:1615`). So the claim is worded past what the case does, and the promise holds (read).

What matched: A16 to A19 and H5. `agents/framer.md` *A new subject lives in a module of its own* and its row in the guide's table state D10's subject and the four other facts of A16. `agents/proofer.md` holds the three new rules, step 7 cites the last two by their leads, and `templates/records/sdd-round.md` shows the `One subject:` line outside every block. Each is read by a case of `tests/text/test_review_axes.py` or `tests/text/test_the_rules_have_one_owner.py`, executed in the narrow run. Phase 3's mutation table gives each case's red. One break survived there, "gives its ground.", and the record names it.

What matched: the issue's *Done when* lines, read against `gh issue view 1727` (executed). Each line maps to *Scope* items 3 to 9, and Q1 holds the one run the build could not take. `gaps.md` `## Not verified` names its answerer for each promise whose run the plan gives to the orchestrator or a person: the GitHub Actions run (a person, Q1) and the proofer's run under the tree's `agents/proofer.md` (the orchestrator). Neither open row is a finding.

What matched: the cost of the reading on a real tree, which `frame/plan.md` *Alternatives considered* leaves to the build "on a real tree" and no phase record measured. Over this repository with `paths` of `**`, the reading counted 755 files in 0.25 seconds with a peak resident size of 44 MB (executed). It named 13 files this branch grew past a guide of 400, `chain_check.py` at 2424 lines and `broad_gate.py` at 2350 among them.

Outside the findings, `frame/plan.md:80` says that a repository that writes no `File length` key sees no change. Phase 1 decided, under A9, that a `config.json` `lib/config.py` refuses is refused by the arm whether or not it holds the key (`trail/phases/phase-1.md:18`). So a ready pull request in a repository whose `config.json` will not parse now fails on this arm. Every command that reads that file already refuses it, so the round opens no finding and names the coordinate here.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check. The round ran the changed test files alone and labels the suite `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, once the rounds settle |
| Whether the installed workflow, run by GitHub Actions on a ready pull request, refuses a file past the limit, and how the runner renders the annotations of finding 2 | `frame/questions.md` Q1 | a person, as Q1 names |
| What a proofer does under the tree's `agents/proofer.md`: the placement finding and the `One subject:` line or the split finding. This round ran under the installed definition, and its own chain run printed no notice of a grown file, since this repository sets no key | `gaps.md` `## Not verified`, the third row | the orchestrator, as phase 3's *Verified by* cell gives it |
| The reading, the arm and the gate's lines on Linux and Windows, `_place`'s `realpath` among them | `lib/file_length.py:230-238` | the orchestrator, reading CI's runs on the pull request |

When these rows are answered, what comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_file_length.py tests/lib/test_fields.py tests/lib/test_config.py tests/skills/test_chain_check.py tests/skills/test_broad_gate.py tests/skills/test_pr_body.py tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py tests/text/test_the_settings_have_a_front_door.py -q`, in a clone at the target | 1017 passed, 1 skipped, exit 0 |
| `python3 skills/code-review/scripts/chain_check.py --baseline c81160aa --root <the branch worktree> --worktree`, before the record was written | exit 0; the three notices finding 3 quotes, and the notices that the work item holds no round record, gate record or inspection |
| `git diff-tree -r --name-only --no-renames <empty tree> HEAD -- ':(glob)<glob>'` for `tests/*`, `tests/*.py`, `src/*.py`, `*.py` and `tests`, over a scratch repository holding `tests/top.py`, `tests/deep/below.py`, `src/x.py/inner.txt` and `top.py`, git 2.50.1 | `tests/top.py`; `tests/top.py`; nothing; `top.py`; both files under `tests/` |
| `python3 test_tmp_cost.py`: `lib/file_length.py#read` over the clone, `paths` of `**`, `guide` 400, `limit` 800 | 755 counted, 54 past the limit, 13 grown; 0.25 seconds; 44 MB peak |
| `python3 test_tmp_quote.py`: the clone's `config.json` given `"File length": {"guide": 400, "paths": ["**"]}`, the check run under `--inspecting --worktree`, its output cut by `broad_gate.Check.first_lines` | exit 1; the 8 quoted lines are two run lines and six notices of grown files; the refusal at `routing.md:0` stands outside them; the clone's `config.json` restored with `git checkout` after |
| `python3 test_tmp_annotate.py`: `lib/console.py#annotate` under `GITHUB_ACTIONS` for `src/a,b.py`, `src/a:b.py` and a path holding a line feed | `file=src/a,b.py`, `file=src/a:b.py`, and a line feed inside the command, as finding 2 quotes |
