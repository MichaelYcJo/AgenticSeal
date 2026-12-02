# Design: every workflow command is escaped (#1740)

## Grounding

The tree as read at `f1e6b9e20`, the release branch's tip at `25c8efa25` plus this work item's `routing.md`.

| Policy clause | What it fixes for this work |
|---|---|
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work changes `lib/` and `.github/workflows/`, which the section covers. Each case of *Scope* item 7 is seen red against `f1e6b9e20`, the failure direction is S10 (no check blocks or allows more), and `## Removes` names what the new module of *Scope* item 5 takes out. |
| `CONTRIBUTING.md` *The test layout* | The new module of *Scope* item 5 gets its own file, `tests/github/test_rules_notices.py`, with `TARGET` and a class per public function. The case of S9 holds one property across two modules, so it stands in `tests/behaviour/` and declares no `TARGET`. |
| `lib/console.py`, the module docstring, the paragraph opening *`annotate` is the one spelling of a line a check prints about a file* | The escape has one owner, and *Scope* item 1 keeps it in this module. The docstring's paragraph on scripts that spell the stream loop inline is the precedent for the inline copy *Scope* item 4 writes into `release_mark.py`. |

Facts the *Scope* items stand on:

- **G1. The escape the issue holds the other writers to.** `read`: `lib/console.py` escapes, in CI, the message of the annotation line it writes by `%` to `%25`, carriage return to `%0D` and line feed to `%0A`, `%` first, and the `file=` value by those three and `:` to `%3A` and `,` to `%2C`. Outside CI it prints a plain line. `tests/lib/test_console.py` holds both forms, the escape among them.
- **G2. The two checks already load `lib/console.py` at import.** `read`: `.github/scripts/issue_claims_check.py` and `.github/scripts/release_completeness_check.py` put `lib/` on `sys.path` and load `lib/console.py` through `lib/sibling.py` at import, for the stream loop. The routing's caution that a script under `.github/scripts/` may not import `lib/` does not hold for these two.
- **G3. `release_mark.py` loads nothing from `lib/` until it is asked, and its warning reports a failed load.** `read`: `.github/scripts/release_mark.py`'s docstring says its exit is 0 always and every failure is one log line and one `::warning::`; its `__main__` spells the stream loop inline for that reason, and `lib/console.py`'s docstring names it among the scripts that do. Its `skipped` warning is printed where any load of the tree's modules failed, `lib/console.py` among the modules it loads.
- **G4. Each writer prints its value raw today.** `executed` in a `git clone --no-local` of the worktree at `f1e6b9e20`, under the scratch directory:
  - `python3 .github/scripts/issue_claims_check.py --body-file body1.txt`, the body `Fixes #12 and #13 at 100%0A::error::forged`, printed `::warning::this sentence claims #12 and NOT #13: "Fixes #12 and #13 at 100%0A::error::forged" ...` with `%0A` raw, which the runner unescapes to a line break in the shown message.
  - A probe calling the release check's number judgment with base `0.46.1`, head `0.49.0` and the subject `feat: 100% of %0A cases` printed `::error::the head moves plugin.json to 0.49.0, ... The feat: subjects: \`feat: 100% of %0A cases\`. ...` raw.
  - `TAG='v1%0A::x' REPO=o/r DRY_RUN=1 python3 .github/scripts/release_mark.py` printed `::warning::release mark skipped: 'v1%0A::x' is not a vX.Y.Z tag` and exited 0.
  - The hygiene step's two lines run under bash over a tree holding `docs/a,b.md` and `docs/c:d.md`, each with a `Check:` line, printed `::notice file=docs/a,b.md,line=6::not read: ...`, which ends the `file=` value at the comma, and printed nothing for `docs/c:d.md`, because the step's `sed` takes the path up to the first `:`.
- **G5. Which characters can reach each value.** `executed` and `read`: the claims check folds the sentence's whitespace, so the body with a line feed (`body2.txt`) printed its two lines as one; `release_mark.py` folds the reason's whitespace before it prints it (`read`); the release check reads the head version through an integer parse, which raised `ValueError` on `0.48.0\n::error::forged` (`executed`), and its subjects are `git log --format=%s` lines, one line each (`read`). So `%` is the character every writer of the class can print raw, and the escape of *Data & interfaces* H1 is applied to every value whatever its source.
- **G6. `rules.py` hands out its unread lines as fields.** `read`: `skills/settle/scripts/rules.py` returns every rule file of a tree as a map of `/`-spelled paths to text, and every line of one text that opens like a check line and is not one as its line number, heading and reason. The step's `sed` instead re-reads the printed line `agentic rules: not read: <path>:<line>: <heading>: <why>`, a grammar that cannot tell a path holding `:<digits>: ` from the fields after it.
- **G7. The version step prints a value in its refusal.** `read`: `.github/workflows/hygiene.yml`, the step *a change to what ships must move the version*, writes the base's `plugin.json` version, `$old`, into its `::error::` line. The version is read by `json.load` and not checked to be `X.Y.Z` there. The step prints `version: $old -> $new` as a plain log line before the refusal.
- **G8. The class, listed.** `executed`: the programs each workflow step runs were listed by `grep -n -E '^\s+- name:|python3? |uv run|bin/|agentic|uses:' .github/workflows/*.yml`. Each is a tracked `.py` file or a `run:` script in a workflow, and every module they load is a tracked `.py` file. The search below, run from the top level at `f1e6b9e20`, covers every tracked `.py`, `.yml`, `.yaml` and `.sh` file outside `tests/`:

  ```
  git grep --no-color --no-line-number -P '::(error|warning|notice|debug|group|endgroup|add-mask|set-output|save-state|stop-commands|add-matcher|remove-matcher|echo)\b|"::\{' -- '*.py' '*.yml' '*.yaml' '*.sh' ':!tests' ':!agentory/threads/1796171341-every-workflow-command-is-escaped' | LC_ALL=C sort
  ```

  It printed twelve lines, and it found the lines known to be present, the issue's four writers among them. They are the escaping writer of `lib/console.py`; the claims check's warning; the release check's two errors; `release_mark.py`'s two warnings and two docstring lines; the hygiene workflow's version refusal, its `sed`, and its README warning, which holds no value; and a comment of `.github/workflows/publish-release.yml`. *Scope* items 1 to 6 and `frame/keep-1.txt` account for each, as the kinds table under *Scope* says. The list is a sample in one respect: a writer that builds `::` from parts with no `::` literal is not found. No file under `templates/` printed a line, so no workflow the plugin ships writes a workflow command.
- **G9. The cases that read the two hygiene steps.** `read`: `tests/behaviour/test_release_hygiene.py` runs the script of the step *the check lines rules.py did not read* under bash over a scratch tree and pins its whole output. `tests/behaviour/test_the_release_check_watches_what_ships.py` reads the `::error::` text of the version step and asserts it names `release/next`, `plugin.json` and `CONTRIBUTING.md` and is followed by `exit 1`.
- **G10. No parity declaration.** `executed`: `ls agentory/parity.json` printed `No such file or directory`, so this frame lists no original's output surface.

## Scope

1. **`lib/console.py` holds the one escape of a workflow command.** One unit of the module forms a workflow command line from a kind, a message, and an optional file and line, escaped by H1, and reads no environment variable. The annotation writer forms its CI line through that unit, so its output for every input is what it was at `f1e6b9e20` (S8). The module docstring names the unit as the one spelling of a workflow command and names the inline copy of *Scope* item 4 with its reason.
2. **The claims check's warning goes through that unit.** `.github/scripts/issue_claims_check.py` forms its `::warning::` line through *Scope* item 1's unit, so the line is a workflow command wherever the script runs, as it is today (S1).
3. **The release check's two errors go through that unit.** `.github/scripts/release_completeness_check.py` forms its `::error::` line on the version and its `::error::` line on the labels through *Scope* item 1's unit (S2).
4. **`release_mark.py` escapes its two warnings inline.** `.github/scripts/release_mark.py` escapes the message of its image warning and of its `skipped` warning by H1's rule for a message, spelled in the file and naming `lib/console.py` as the answer's owner, as its stream loop does (S3, S4). The case of S9 holds the inline spelling equal to *Scope* item 1's unit.
5. **A module of its own prints the unread check lines as notices.** `.github/scripts/rules_notices.py` reads the rule files and their unread lines through `skills/settle/scripts/rules.py`'s own readers (G6) and prints each as H2's line through `lib/console.py`. The hygiene step *the check lines rules.py did not read* runs it in place of its `rules.py --check` call and its `sed`, and stays a report that passes whatever the module exits (S5, S6).
6. **The version refusal's annotation carries no value.** In `.github/workflows/hygiene.yml`, the step *a change to what ships must move the version* writes its `::error::` line with no `$old` and no other expansion, and names the base's version in words. The plain log line before it keeps both versions (S7).
7. **A case holds each writer.** Each of S1 to S9 has the case its *Verifiable how* cell names, each seen red against `f1e6b9e20` where it pins a change.
8. **Out of scope.**
   - A plain line that a program in a step prints from a value, such as the version step's `echo "$ships"`. A line break in such a value followed by `::` is read by the runner as a command. That class is every print of every program a step runs, which the issue does not name, and GitHub's `::stop-commands::` is the mechanism that answers it. A follow-up issue is the orchestrator's to file.
   - `lib/console.py`'s writer of `$GITHUB_OUTPUT`, which writes an environment file and no workflow command.
   - The release check's traceback on a `plugin.json` version that is not `X.Y.Z` (G5), a defect of its own that escapes nothing.
   - The annotation writer's plain form outside CI, which is unchanged.

The kinds of line the phase search (`frame/plan.md` *Phases*, phase 1) keeps, and why, with the lines that leave the search's output:

| Kind | Lines at `f1e6b9e20` | Why it stays |
|---|---|---|
| Prose that names a workflow command | `release_mark.py`'s two docstring lines; `.github/workflows/publish-release.yml`'s comment | Each names the line for a reader and writes nothing. |
| A writer whose message holds no value | the README step's warning in `.github/workflows/hygiene.yml`; the version step's refusal, as *Scope* item 6 rewrites it | No value reaches it, so nothing is escaped. |
| The escaping writer of `lib/console.py` | the line that forms the command, as *Scope* item 1 rewrites it | It is the one escape. |
| `release_mark.py`'s inline writer | its two warning lines, as *Scope* item 4 rewrites them | It is the inline copy that `frame/plan.md` *Alternatives considered* chooses. |

The claims check's warning (*Scope* item 2), the release check's two errors (*Scope* item 3) and the step's `sed` (*Scope* item 5) leave the search's output.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1: the claims warning | Given a pull request body whose sentence claims one number, names another and holds `%`, when the claims check runs, then its `::warning::` line carries `%25` for each `%` and stays one line. A sentence holding none of `%`, carriage return and line feed prints as it did at `f1e6b9e20`. | a case in `tests/github/test_issue_claims_check.py` |
| S2: the release check's errors | Given a release whose `feat:` subject holds `%` and whose head moves `plugin.json` to a number its subjects do not read, when the release check judges it, then its `::error::the head moves` line carries the subject escaped by H1. Its `::error::` line on the labels is formed by the same unit. | a case in `tests/github/test_release_completeness_check.py` |
| S3: the mark's warnings | Given a `TAG` holding `%`, or a value of the key `Release note inspection mark` holding `%` or a line break, when the mark job runs, then each `::warning::` line it prints carries its message escaped by H1's rule for a message, stays one line, and the exit is 0. | a case in `tests/github/test_release_mark.py` |
| S4: the mark with `lib/console.py` absent | Given a tree from which a module the mark loads is absent, `lib/console.py` among them, when the mark job runs, then it prints its `::warning::release mark skipped:` line naming the absent module and exits 0, as at `f1e6b9e20`. | the absent-module cases of `tests/github/test_release_mark.py`, green |
| S5: the unread check lines | Given documents of the policy root at `docs/a,b.md` and `docs/c:d.md`, each holding a line that opens like a check line and holds `%`, when the hygiene step runs in CI, then it prints one H2 line for each, `file=docs/a%2Cb.md` and `file=docs/c%3Ad.md`, and exits 0. At `f1e6b9e20` the first named the file `docs/a` and the second printed nothing (G4). | the step case of `tests/behaviour/test_release_hygiene.py`, which runs the step's script, and a case in `tests/github/test_rules_notices.py` |
| S6: the notices cannot be read | Given a tree that `rules.py` cannot read, or a module it loads that is absent, when the hygiene step runs, then the step passes, prints no notice, and its log carries the module's reason. | a case in `tests/github/test_rules_notices.py` on the module's output, and the step case on the step's exit |
| S7: the version refusal | Given a pull request into `main` that changes what ships and leaves `plugin.json`, when the step refuses, then its `::error::` line names `plugin.json`, `release/next` and `CONTRIBUTING.md`, holds no shell expansion, and is followed by `exit 1`. | a case in `tests/behaviour/test_the_release_check_watches_what_ships.py` reading `.github/workflows/hygiene.yml` in the tree |
| S8: the annotation writer is unchanged | Given any kind, path, line and message, when the annotation writer of `lib/console.py` runs, in CI or outside it, then it returns the line it returned at `f1e6b9e20`. | the cases of `tests/lib/test_console.py`, green and unedited |
| S9: one escape in two spellings | Given messages holding `%`, carriage return, line feed, `:`, `,` and other characters, when `release_mark.py`'s inline escape and *Scope* item 1's unit escape them, then both return the same message. | a case in `tests/behaviour/` that loads both modules |
| S10: no verdict moves | Given any input, when each writer's script runs, then its exit code is what it was at `f1e6b9e20`: no check blocks more and none allows more. | each script's existing exit cases, green |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | A workflow command line is `::<kind>::<message>`, or `::<kind> file=<path>,line=<line>::<message>` where a file is named. In the message, `%` becomes `%25`, carriage return `%0D` and line feed `%0A`, with `%` replaced first. In the `file=` value, those three and `:` becomes `%3A` and `,` becomes `%2C`, on the path as git spells it. `<kind>` is `error`, `warning` or `notice`, and `<line>` is an integer. | GitHub's runner, which unescapes the same five; the cases of *Scope* item 7 |
| H2 | The hygiene step prints, for each unread check line, `::notice file=<path>,line=<line>::not read: <heading>: <why>`, escaped by H1, and nothing else on stdout. `<path>` is the document's path from the repository's top level as git spells it, and `<line>`, `<heading>` and `<why>` are the fields `rules.py` returns for the line. | GitHub's runner; the step case of `tests/behaviour/test_release_hygiene.py` |

## Rule changes

- nothing
  why: No document of the policy root, `docs/`, states how a check writes a workflow command. The rule stands in `lib/console.py`'s module docstring, which *Scope* item 1 rewrites in place in this pull request.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The `sed` that re-reads `rules.py`'s printed unread line, a second reader of that line | `.github/workflows/hygiene.yml`, the step *the check lines rules.py did not read* | `.github/scripts/rules_notices.py` (*Scope* item 5), which takes the fields from `rules.py`'s readers. The module replaces the `sed` in the same step, so the work adds no step and no check. |
| The value `$old` in the version refusal's annotation | `.github/workflows/hygiene.yml`, the step *a change to what ships must move the version* | The plain log line `version: $old -> $new` that the step prints before the refusal names it (G7). |
| The escape written inside the annotation writer's CI branch | `lib/console.py` | *Scope* item 1's unit, which the annotation writer calls. |

Framed 2026-12-02 by framer, before the build.
