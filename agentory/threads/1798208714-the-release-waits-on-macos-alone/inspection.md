# Inspection: 1798208714-the-release-waits-on-macos-alone

`<scratch>` is the inspector's scratch directory, `<clone>` a clone of the repository there at the audited commit, and `<cases>` is `tests/text/test_ci_gives_the_checks_what_they_need.py`.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The case of the legs by job is red against the workflow before the change | `trail/phases/phase-1.md`, the first `agentic red` | in `<clone>`: `bin/agentic red --from d7c6c243b --tests "bin/test <cases> -q -k 'release_branch_runs_ubuntu'" .github/workflows/test.yml` | holds: red, exit 1 at d7c6c243b and exit 0 at HEAD, failing at the comparison of the legs |
| The cases that read the checklist are red against the checklist before the change | `trail/phases/phase-1.md`, the second `agentic red` | in `<clone>`: `bin/agentic red --from d7c6c243b --tests "bin/test <cases> -q -k 'who_reads_the_macos or commands_of_the_release'" docs/releasing/release-checklist.md` | holds: four cases red at d7c6c243b, exit 0 at HEAD |
| `pytest-macos` added to the gate's `needs:` is refused | `trail/phases/phase-1.md`, the last command before *The account of the search* | in `<clone>`: `bin/agentic mutate --replace 'needs: [version-only, lint, pytest, pytest-wide]' 'needs: [version-only, lint, pytest, pytest-wide, pytest-macos]' --tests "bin/test <cases> -x -q -k broad_gate_is_one_job" .github/workflows/test.yml` | holds: red, on the line `these jobs wait for the macOS leg: ['broad-gate']` |
| Each pinned sentence and each command block is red when taken out alone | `trail/phases/phase-1.md`, `trail/rounds/round-1.md` findings 1 to 3, `answer:` | in `<clone>`: `.venv/bin/python <scratch>/mut.py`, which hands `agentic mutate` one removal for each entry of `MACOS_SENTENCES`, for each of the two blocks and for the fourth line of the wait | holds: 34 mutants, 34 red, none survived |
| First judged clause of the fix b5a35cdf7: a test holds the changed behaviour | `trail/rounds/round-1.md` findings 1 to 3 | in `<clone>`: `bin/agentic red --from b066a7421 --tests "bin/test <cases> -q -k 'who_reads_the_macos or commands_of_the_release'" docs/releasing/release-checklist.md` | holds: the case of the wait's block and both cases of the sentences are red at b066a7421; the case of the macOS command passes there, since the fix did not touch that command |
| Second judged clause of the fix b5a35cdf7: it alters no format another program reads | `trail/rounds/round-1.md` findings 1 to 3 | `git -C <root> show b5a35cdf7` | holds: the commit changes the checklist, which the orchestrator reads, and its test |
| Finding 1's close: the watch exits 0 on a cancelled required check, and the fourth command names it | `trail/rounds/round-1.md` finding 1 | `python3 <scratch>/test_tmp_replay.py`, which replays GitHub's answer for #2153 to `gh` 2.92.0 over a local socket, with the conclusion of `release` changed | holds: unchanged, watch exit 0 and the read prints nothing; `CANCELLED`, watch exit 0 and the read prints `release cancel`; `FAILURE`, watch exit 1 and the read prints `release fail` |
| Finding 2's close: each state of the leg read after the merge has one act | `trail/rounds/round-1.md` finding 2 | read of the box in `docs/releasing/release-checklist.md` *After the merge* | holds: a pass, a failure the code caused, a leg that waits or runs, a leg with no reading, and a rerun with no reading each have one act, at the head and at the merge commit |
| Finding 3's close: `mergeable` must read `MERGEABLE`, and `UNKNOWN` is read again | `trail/rounds/round-1.md` finding 3 | read of `docs/releasing/release-checklist.md` *The release pull request* | holds |
| `broad gate` ended without the macOS leg on GitHub | `gaps.md` row 1 | `gh run view 51800984837 --json status,conclusion,headSha,jobs` | holds: `broad gate` succeeded at 14:44:00Z on 2026-12-25, ubuntu 3.14 ran, and the macOS leg was cancelled at 14:53:35Z |
| The gate's and the release table's wait on macOS is removed | `frame/design.md` `## Removes`, `changelog.md` | `git grep -n 'needs:' -- .github/workflows/test.yml`, and `git grep -n -i -E 'every leg\|all (the )?legs\|each leg\|two (wide )?legs\|those legs\|both legs\|pytest-wide\|no runner took\|macos[ -](leg\|entry)\|wait(s\|ed)? (on\|for) macos' -- . ':!agentory/threads' ':!docs/experiments' ':!CHANGELOG*'`, a sample | holds: no job needs `pytest-macos`, `pytest-wide` holds ubuntu 3.14 alone, and no sentence printed says that the gate or the table waits for macOS |

The clone's `git status --porcelain` printed nothing before and after the runs.

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| Done when: the owner has answered | the owner's comment on #2160 of 2026-12-25 | holds: macOS leaves the required legs |
| Done when: a release pull request passes without waiting on macOS | `.github/workflows/test.yml`, `pytest-macos`, `broad-gate` and `release-report`; `docs/releasing/release-checklist.md` *The release pull request*; both rulesets, which require `lint`, `release` and `broad gate` | holds: no required check needs the leg, and the wait reads the required checks alone |
| Done when: the macOS result is still reported before the merge where a runner took it | `.github/workflows/test.yml`, the `if` of `pytest-macos`; `docs/releasing/release-checklist.md` *The release pull request* | holds: the leg runs on the pull request into `main` under its own check, and the orchestrator tells the owner its state at the hand-over |
| Decision: macOS runs beside the pull request and reports without blocking | `.github/workflows/test.yml`, `pytest-macos` | holds |
| Decision, the owner's comment: the other legs stay required, ubuntu at Python 3.14 among them | `.github/workflows/test.yml`, `needs:` of `broad-gate`; `.github/scripts/broad_gate_job.py`, whose code is unchanged | holds |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `frame/design.md` *Scope* item 2, "with the two commands of H3" | H3 and the checklist hold four commands |

```aicd
target: e44280f3b0990ffe75cd89b6412369eb1e20027c against fbbe725fc69be986b9405e32aa3031bff1d22781
confirms: round-1#1
confirms: round-1#2
confirms: round-1#3
Verdict: cleared
```
