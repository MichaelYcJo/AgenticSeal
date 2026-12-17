# Review round 3: 1797483812-the-writers-take-the-aicd-spellings

```aicd
target: ec60cd89, fixes 3ebf7de3..ec60cd89
```

This round verifies the fix pass of round 2. The range holds four commits. The first is the orchestrator's widening of the correction row of `round-1#1` to name the two passages of `templates/setup/config.md` (dc816d19). Then come the fix (7385acd7), a wrap of two of its lines (c2c65975), and round 2's record with its close (ec60cd89). The range holds no merge of the base.

This round carried two facts and did not establish them again. The first is the 0.61.1 probe of rounds 1 and 2: a pinned reader of that release returns no release from a run block opened with `aicd`, and its `chain_check.py#round_read` refuses this release's round template as holding no round block. The second is round 1's list of the seams of the build's diff. This round established the reading behind the fix's qualifier again, at the tags. `git grep` at `v0.50.0` and at `v0.61.1` printed `skills/code-review/scripts/checks_release.py:226` keeping only a fence equal to `FIELDS.OPENER`, whose `INFO` is `iadd`. `git show v0.62.0:skills/code-review/scripts/checks_release.py` keeps a fence in `FIELDS.OPENERS` at line 225, and `v0.62.0:lib/fields.py:84` gives both openers. `git tag --contains 303a6c09` names `v0.50.0` first, so a pin before v0.50.0 holds no record step. Every verdict below was reached at the target.

The crafter's hand-back says it did not take round 2's wording "a workflow pinned to a release before v0.62.0 holds the step" into `templates/setup/config.md`, because a pin before v0.50.0 holds no step. That holds. Round 2's own paste-ready text for that file repeated the false clause in its "So does a workflow pinned to a release before v0.62.0: its step reads", and the fix's "whose step, where it has one" at `templates/setup/config.md:833-834` is the true statement.

`CONTRIBUTING.md:221-225` says a change to the chain check or the mode check "reaches a user's pull requests once their session gates its work with a release that carries it". That is not so for a workflow pinned before v0.62.0, and it was already not so for a workflow written before the record step. Its reader is a contributor to this plugin, who changes no workflow of a user by it, so this round opens no finding on it. It stands outside the fix diff.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-2#1
```
What holds: each place the finding's `location:` names now states the break of a workflow pinned before v0.62.0. `templates/setup/config.md:828-840`, the *File length* paragraph, says such a workflow runs its pin "whose step, where it has one, reads only a run block opened with `iadd`", and gives the repair. `templates/setup/config.md:896-907`, the *Small change* paragraph, makes "needs no such act" hold "unless it is pinned to a release before v0.62.0". `templates/setup/hygiene.yml:24-28` names "a workflow that holds the step and is pinned to a release before v0.62.0", and `templates/setup/hygiene.yml:29-31` makes the record-following workflow "pinned to v0.62.0 or later". Each statement matches the tags read above (executed). The three records the finding said the fix owed follow it: the break item of `changelog.md`, the S15 row of `gaps.md` *Not verified*, and the correction row of `frame/plan.md` dated 2026-12-17 that opens with `frame/design.md` *Scope* item 2, which now names both passages of `templates/setup/config.md` (read). The fix replaces no mechanism, is of no race, ran no mutation and stands on no `recurs:` line, so the close owes none of the lists of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*. The close's search, `git grep -n -i -e 'follows the record' -e 'nothing else to move' -e 'needs no such act' -- templates docs skills README.md README.ko.md CONTRIBUTING.md`, run again at the target, prints the six lines the close names and no other (executed). This round's wider search below is a sample too, and it printed `CONTRIBUTING.md:221`, the sentence weighed above. The close claims that `frame/keep-4.txt` was written again. The G15 content search diffed against it printed nothing and exited 0 at the target (executed).

What matched: the fix keeps the change doing what the issue's step 2 asks. It moves no writer back, leaves every link to `spec/iadd.md` where it was, and states the break the writers' move causes, as the issue's two-step order expects. Read at `templates/setup/config.md:828-840`, `templates/setup/config.md:896-907` and `templates/setup/hygiene.yml:13-35`.

What matched: what worked before still works. The fix changes prose in a document and comments in the workflow template. No case under `tests/` or `evals/` pins a sentence it took out: `git grep -n -e 'holds the step, but' -e 'follows the record runs' -e 'nothing else to move' -e 'needs no such act' -e 'whatever a record names, and a check' -e 'release that wrote the record' -- tests evals` printed no line and exited 1 (executed). The one case that reads `templates/setup/config.md` *Small change* reads its table and its globs (`tests/behaviour/test_waiver_decided_at_start.py:698-721`, read). The `v0.62.0` the fix adds to the header of `templates/setup/hygiene.yml` meets no reader of the installed file. `agentic pr-checks install` replaces only the literal `v<version>` (`skills/implement/scripts/agentic.py:1421`), and `agentic pr-checks` reads the pin after `--branch` (`skills/implement/scripts/agentic.py:1409`, `:1725-1728`), which no line of the header holds (read).

What matched: the fix diff touches no seam. It wires in no call and removes, moves or narrows no case's assertion, so it owes no break, and this round ran none (read, the diff of 3ebf7de3..c2c65975).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `agentic pr-checks` should name a workflow pinned to a release before v0.62.0, as `follows_no_record` names one with no record step. Carried from round 1 | `skills/implement/scripts/agentic.py:1730-1741`, `skills/implement/scripts/agentic.py:2050-2054` | the orchestrator |
| Whether Owlery reads a spelling this release moves, the hook's header `IADD core from` or the routing trailer, in its own repository. Carried from round 1 | MichaelYcJo/owlery#1405 | the orchestrator |
| The broad gate over the target, the full suite and the repository-wide lint, labelled `unverified` by the build | `gaps.md` *Not verified* | the orchestrator |
| The cases on the platforms of `.github/workflows/test.yml` other than macOS | `.github/workflows/test.yml` | CI, read by the orchestrator |
| The behaviour suites with the changed graders, and their new baseline | `evals/behaviour/proofer/`, `evals/behaviour/inspector/` | the owner |

## Probes

| Command | Result |
|---|---|
| `git grep -n -e 'OPENER' -e '"iadd"' -e "'iadd'" <tag> -- skills/code-review/scripts/checks_release.py lib/fields.py` at `v0.50.0`, `v0.61.1` and `v0.62.0` | at `v0.50.0` and `v0.61.1`, `checks_release.py:226` keeps a fence equal to `FIELDS.OPENER` and `lib/fields.py` sets `INFO = "iadd"`; at `v0.62.0`, `lib/fields.py:84` sets `OPENERS` to both openers, and `checks_release.py:225` keeps a fence in `FIELDS.OPENERS` |
| `git tag --contains 303a6c09`, sorted by version | `v0.50.0` first |
| `git grep -n -i -e 'release the gate record' -e 'runs the release' -e 'release that wrote the record' -e 'record names' -e 'moves the line' -e 'nothing to move' -e 'nothing else to move' -e 'needs no such act' -e 'follows the record' -e 'before v0.62.0' -e 'v0.62.0 or later' -- ':!agentory' ':!CHANGELOG.md' ':!evals'` | the two passages of `templates/setup/config.md` and the header of `templates/setup/hygiene.yml`, each with its exception; `README.md:115-119` and `docs/checks/the-pull-request-check.md:296-320` with theirs; `CONTRIBUTING.md:221` and `docs/releasing/branch-and-release.md:353`, which say where the checks run from; `skills/implement/scripts/agentic.py:1413`, the code comment round 2 left; and lines of other subjects. A search on words, so a sample |
| `git grep -n -e 'holds the step, but' -e 'follows the record runs' -e 'nothing else to move' -e 'needs no such act' -e 'whatever a record names, and a check' -e 'release that wrote the record' -- tests evals` | no line, exit 1 |
| the content search of `frame/design.md` G15, piped to `diff - frame/keep-4.txt` | nothing printed, exit 0 |
| `python3 skills/code-review/scripts/chain_check.py --baseline 43f758e6 --root <clone> --worktree`, with this record written, where `<clone>` is this round's clone at the target | exit 0; it refused no line of this record, named the absent `trail/gate.md` and `inspection.md`, did not read the body, and printed no notice at `frame/design.md` and no `File length` line |
