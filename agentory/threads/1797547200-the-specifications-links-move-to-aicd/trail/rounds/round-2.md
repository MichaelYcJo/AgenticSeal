# Review round 2: 1797547200-the-specifications-links-move-to-aicd

```aicd
target: 47927b40, fixes e58d2e85..47927b40
```

This round verifies the fix pass of round 1. The fix range holds three commits: 6b899428, the correction row for `round-1#1` with the frame's in-place rewrites; e4d47b0c, the fix and the changelog; and 47927b40, round 1's record with its closes. The code the round reviewed is the diff of `tests/censuses.py` and `tests/text/test_the_plugin_names_the_method_aicd.py` in that range.

Carried from round 1, not established again: that `MichaelYcJo/iadd-workflows` answers as `MichaelYcJo/aicd-workflows`, that its `spec/` lists `aicd.md` and `aicd.ko.md`, that the Korean line and tagline of `README.ko.md` match the specification, and the status codes of the new and old addresses. The fix range changes none of these. This round read one thing again, because finding 2's fix cites it: the heading of the section of `spec/aicd.ko.md` that holds the Korean line, through `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.ko.md`. It reads `## 1. AICD란`. As in round 1, "the old host" means the old site's host, which this record does not spell out.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `tests/censuses.py:1034-1039` keeps the old host in `ALLOWED_DOMAINS` after the new one, built from three parts, with the comment round 1 gave. The census sweep, the case module and the census module passed at the target together (*Probes*, executed). The close holds for the whole class. A break that takes the entry out makes the sweep fail on nine lines: five lines of the records of `1797483812-the-writers-take-the-aicd-spellings` and four of this work item's own records. Round 1's tenth line, `frame/design.md:61`, left with the `## Removes` row. So the entry is what lets every record that names the old host pass, and no other host left the tuple. No mechanism is replaced, the defect is no race, and no mutation run was claimed. Each frame statement round 1 named is answered at the target. `frame/plan.md` *Judgments of the run*, the newest correction row, corrects *Scope* item 5, the rejected row of *Alternatives considered* and phase 1's suite command. The `## Removes` row and phase 1's `Verified by` cell were rewritten in place in the same commit, 6b899428, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* asks for the parts a script reads. The row's statement agrees with the target. Read at `frame/plan.md:39`, `frame/design.md:56-60` and `frame/plan.md:24`.

```aicd
confirms: round-1#2
```
What holds: the comment above `KO_LINE` at `tests/text/test_the_plugin_names_the_method_aicd.py:30-32` cites `spec/aicd.ko.md` *1. AICD란*, which is the specification's heading. The fix range adds no line holding the section sign: U+00A7 appears only on a line the diff removes (executed). The census sweep at the target printed no `section_sign` line (*Probes*, executed).

What matched: the fix range keeps what worked before. `ALLOWED_DOMAINS` allows the same hosts as at the base `dbe8d714` plus the new one. The old host is now written in parts where the base wrote it whole, and the tuple holds the same value. A search for the specification's old names outside `agentory/threads/` at the target printed nothing (`git grep -n -i 'iadd.\?workflows\|iadd-workflows' 47927b40 -- ':!agentory/threads'`, executed, exit 1). `uvx ruff check` and `uvx ruff format --check` on the two changed files printed no finding (executed).

What matched: the tests protect the seams the fix diff touches. One seam is `ALLOWED_DOMAINS` to the records that name the old host. The other is the same entry to the case `test_no_file_outside_the_records_names_the_specifications_old_names`, which reads `tests/censuses.py`. Each was broken in the clone and restored, and a case failed on each break (*Probes*, executed). With the entry taken out, the census sweep failed on the records' lines. With the entry written whole, the case named `tests/censuses.py`. So the parts are what keep the case green.

## Nits

| What differs | Location |
|---|---|
| *Scope* item 6 and S2 still have the new case skip `agentory/threads/` alone. The case also skips `docs/experiments/` (`tests/text/test_the_plugin_names_the_method_aicd.py:207`). The newest correction row states that skip only for the names of the old host, and not for the old file stem or the old repository name. `changelog.md` now states the skip. That directory names none of the old names at the target, so no reader acts on the difference. Round 1 wrote this nit, and the fix pass corrected the changelog but left the frame's sentences. | `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/design.md:29` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether any case of the suite fails at the target outside the three modules this round ran; `gaps.md` gives the suite to the broad run | the whole tree at 47927b40 | the orchestrator's broad run |
| The two changed test files on Linux and Windows; every run of this round was on one macOS machine | `tests/censuses.py`, `tests/text/test_the_plugin_names_the_method_aicd.py` | the pull request's checks (`.github/workflows/test.yml`) |

This round leaves nothing open. Next come the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py -q -p no:xdist`, in the clone at 47927b40; this repeats the `evidence: executed` lines of round 1's findings | 241 passed |
| break: the old host's entry taken out of `tests/censuses.py#ALLOWED_DOMAINS` through `Edit`, then `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q -p no:xdist`, then restored | 1 failed, `real_identifiers` at nine lines: `frame/design.md:95`, `frame/keep-4.txt:1`, `:3` and `:6` and `gaps.md:17` of `1797483812-the-writers-take-the-aicd-spellings`, and `changelog.md:3`, `frame/design.md:14` and `:38` and `frame/plan.md:14` of this work item |
| break: the old host's entry written as one string through `Edit`, then `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_the_plugin_names_the_method_aicd.py -q -p no:xdist`, then restored | 1 failed, 15 passed: `test_no_file_outside_the_records_names_the_specifications_old_names` named `tests/censuses.py`; the census sweep passed |
| `git diff e58d2e85 47927b40 -- tests`, searched for U+00A7 | one line, a removed line of the comment above `KO_LINE` |
| `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.ko.md`, its headings | `## 1. AICD란` at line 7 |
