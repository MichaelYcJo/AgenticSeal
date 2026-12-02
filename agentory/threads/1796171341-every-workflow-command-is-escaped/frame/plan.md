# Implementation Plan: every workflow command is escaped (#1740)

## Technical context

The tree as read at `f1e6b9e20`.

- `lib/console.py`: the annotation writer and its escape (`frame/design.md` *Grounding* G1), and the module docstring that names the one spelling of a line a check prints about a file. *Scope* item 1.
- `.github/scripts/issue_claims_check.py` and `.github/scripts/release_completeness_check.py`: each loads `lib/console.py` at import (G2). *Scope* items 2 and 3.
- `.github/scripts/release_mark.py`: loads the tree's modules only when asked and exits 0 whatever fails (G3). *Scope* item 4.
- `skills/settle/scripts/rules.py`: its readers of the rule files and of their unread lines (G6), which the new module of *Scope* item 5 calls. The build leaves `rules.py` unedited.
- `.github/workflows/hygiene.yml`: the steps *the check lines rules.py did not read* and *a change to what ships must move the version* (G7). *Scope* items 5 and 6.
- `tests/lib/test_console.py`, `tests/github/test_issue_claims_check.py`, `tests/github/test_release_completeness_check.py`, `tests/github/test_release_mark.py`, `tests/behaviour/test_release_hygiene.py` and `tests/behaviour/test_the_release_check_watches_what_ships.py`: the cases each writer has today (G9), and the files *Scope* item 7's cases stand in, with the new `tests/github/test_rules_notices.py`.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One unit in `lib/console.py` forms an escaped workflow command and reads no environment variable; the annotation writer's CI branch and the two checks that load `lib/console.py` at import call it (*Scope* items 1 to 3) | A later writer prints a raw `::` line without the unit; the phase search finds it while this work runs, and nothing finds it after | chosen: the escape keeps one owner, the two checks print the same line as today for a safe value, and `judge` and `judge_number` stay pure, so their cases read the same lines in CI and on a contributor's machine |
| The two checks print through the annotation writer itself | The writer prints a plain line outside CI, so the lines the release check's pure judgments return depend on `GITHUB_ACTIONS`. The cases in `tests/github/test_release_completeness_check.py` and `tests/github/test_issue_claims_check.py` that assert the `::error::` and `::warning::` prefix pass in CI, where the variable is set, and fail on a contributor's machine | rejected: the issue allows it, and it moves what a person sees outside CI and splits the suite's result by where it runs |
| Each writer spells the escape in its own file | Four spellings of one answer drift apart one edit at a time | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* gives a fact one source, and the two checks already load its owner (G2) |
| The escape in a module of its own under `lib/`, which `lib/console.py` loads | `lib/console.py`'s docstring says a load of it reads nothing beside the standard library until the annotation writer is called, so an entry point that loads it for the stream loop meets an absent module in `lib/sibling.py`'s sentence; a sibling loaded at import breaks that | rejected: forming a workflow command is the subject the annotation writer already answers for, split from its reading of the environment, so the unit stays beside it |
| `release_mark.py` spells H1's message escape inline, naming `lib/console.py` as the owner, and a case holds the two spellings equal (*Scope* item 4, S9) | A change to the escape in `lib/console.py` that leaves the inline copy turns the case of S9 red | chosen: the precedent is the stream loop the same file spells inline for the same reason (G3), and the case makes the second spelling a checked copy |
| `release_mark.py` loads `lib/console.py` for its warnings | The `skipped` warning reports a failed load, `lib/console.py` among the modules it loads; a second failure inside the handler ends the job with a traceback and a non-zero exit | rejected: the docstring's exit of 0 whatever fails is what the job's `publish-release.yml` stands on |
| A module of its own, `.github/scripts/rules_notices.py`, takes the unread lines from `rules.py`'s readers and prints each through `lib/console.py` (*Scope* item 5) | `rules.py`'s readers change their return shape; the module's case and the step case go red at that change | chosen: the fields come from the one reader of the check line grammar, so a path holding `:` or `,` is named exactly (G6), and printing them for one workflow is a subject `rules.py` does not answer for |
| Keep the step's `sed` and add the escape to it | The `sed` takes the path up to the first `:` and drops a path holding one (G4); a shell spelling of the escape is a third copy that no case of `lib/console.py` reads | rejected: it keeps the structure whose reading is the defect |
| A filter that parses `rules.py --check`'s printed lines from stdin | The grammar `<path>:<line>: <heading>: <why>` cannot tell a path holding `:<digits>: ` from the fields after it (G6) | rejected |
| `rules.py` prints its unread lines through the annotation writer, which prints an annotation in CI | `tests/skills/test_rules.py` pins the `agentic rules: not read:` line and runs in CI with `GITHUB_ACTIONS` set; `agentic rules` ships, so the output of a user's CI run changes too | rejected |
| A flag of `rules.py` that prints the notices | A flag of a shipped command serves this repository's one CI step, and printing for a workflow is not what `rules.py` answers for | rejected: the subject goes to the module of its own above, as `agents/framer.md` *A new subject lives in a module of its own* places it |
| The version refusal's annotation drops `$old` and names the base's version in words (*Scope* item 6) | A person reading the annotation in the checks summary opens the log to see the number, which the plain line `version: $old -> $new` prints just before the refusal | chosen: the refusal's fix, moving `plugin.json` or changing the base, needs no number, and the line then carries no value to escape |
| Escape `$old` in the step with bash parameter expansion | A third spelling of the escape, in shell, that no case of `lib/console.py` reads | rejected |
| Print the version refusal through a Python entry point that calls `lib/console.py` | A new entry point for one value the log already names, and the cases of `tests/behaviour/test_the_release_check_watches_what_ships.py` that read the refusal's text in the step rewritten to find it in an argument | rejected |
| The unit's name and arguments, where the escape's helpers stand inside `lib/console.py`, and the name and shape of `release_mark.py`'s inline helper | Nobody but the build's own cases calls them by name | left to the build: H1 states every fact the runner reads, and S9 holds the two spellings equal whatever they are called |
| Whether `.github/scripts/rules_notices.py` prints through the annotation writer or through *Scope* item 1's unit directly | The step runs on a runner, where `GITHUB_ACTIONS` is set and both print the H2 line | left to the build: the step case sets the variable where it needs it, and no other reader runs the module |
| How `.github/scripts/rules_notices.py` takes the repository's root and what it writes to stderr when `rules.py` cannot read the tree | The step passes whatever the module exits (S6), and no program reads the module's stderr | left to the build: a person reads the reason in the log, and the case of S6 holds that a reason is printed and no notice |
| The words of the version refusal that stand where `$old` stood | S7 holds the facts a reader acts on: `plugin.json`, `release/next`, `CONTRIBUTING.md` and `exit 1` | left to the build: no program parses the sentence |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 7; H1 and H2; S1 to S10 | `bin/test <each test file the phase changed, and each that reads a path it changed> -q`, the repository's one pytest suite (`tests/e2e/teammate` reads none of these paths, and the Windows and `pytest-wide` legs are the orchestrator's through the broad run), and `bin/test tests/text tests/behaviour -q` for the tree-wide files `CONTRIBUTING.md` *The test layout* names. The class search of `frame/design.md` *Grounding* G8, piped as `\| LC_ALL=C sort \| diff - agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt` from the top level, prints nothing and exits 0. For *Done when* item 1, one run on the real path for each writer: `GITHUB_ACTIONS=true python3 .github/scripts/issue_claims_check.py --body-file <a body whose claiming sentence holds 100%0A>`; in a `git clone --no-local` under the scratch directory, a commit whose subject is `feat: 100%0A` and a `plugin.json` moved to a number the subjects do not read, then `REPO=<owner/repo> BASE=<the clone's base> HEAD_SHA=HEAD python3 .github/scripts/release_completeness_check.py`, reading the `::error::the head moves` line it prints before its calls to `gh`; `TAG='v1%0A' REPO=o/r DRY_RUN=1 python3 .github/scripts/release_mark.py`; the `run:` script of the step *the check lines rules.py did not read* run under `bash -eo pipefail` with `GITHUB_ACTIONS=true` in a clone holding `docs/a,b.md` and `docs/c:d.md`; and for the version step, whose promise is what `.github/workflows/hygiene.yml` states, the case of S7 reading that file in the tree. For *Done when* item 2, each case of *Scope* item 7 seen red against `f1e6b9e20`, as the phase record names. No run spawns an agent, and the build's machine runs bash | |

## Overlap with the release

The other work items of the release were read on 2026-12-02 from their issues, as the spawn names them; none had a committed frame then.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1769 | `.github/scripts/release_completeness_check.py`: this work changes how the check's two `::error::` lines are formed (*Scope* item 3), and #1769's point 5 adds a comparison of the number the check reads with the open `release: X.Y.Z` milestone and names a mismatch in the check's output | #1769 | The phase search of *Phases* reads every writer of a workflow command in the tree. Merged after #1769, this work brings #1769's mismatch line into that search and into its rounds at the merge of the base, where a raw workflow command among it is escaped as *Scope* item 3 escapes the others. Merged first, it leaves that line to a build whose frame names no such class. The text both change is two lines' construction against an added judgment, which the merge of the base resolves. |

#1739 changes how `agentic gate` quotes a failing chain arm, whose lines the chain check prints through `lib/console.py`'s annotation writer; S8 keeps that writer's output as it is, so this work changes nothing #1739 reads. #1710 rewrites sentences in three skill files, none of which this work touches.

## Operational impact

No migration, no new environment variable and no new dependency. An annotation whose value holds none of `%`, carriage return and line feed, nor `:` and `,` in its `file=` value, reads as it did. The version refusal's annotation no longer states the base's version, which the step's log line still prints. This work item does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
