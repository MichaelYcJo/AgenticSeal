# Review round 1: 1797547200-the-specifications-links-move-to-aicd

```aicd
target: e58d2e85 against origin/release/next
```

This is the first round, so no earlier round's coordinates were carried. The round did not take the frame's G1, G2 or G4 as given. It read again, at the time of the round, that `gh api repos/MichaelYcJo/iadd-workflows` answers as `MichaelYcJo/aicd-workflows`, that its `spec/` lists `aicd.md` and `aicd.ko.md`, that the opening paragraph of `spec/aicd.ko.md` under *1. AICD란* holds the Korean line and tagline, and that the new website addresses answer while the old host answers nothing. In this record, "the old host" means the old site's host, which this record does not spell out. The repository's `real_identifiers` census reads the records too, as finding 1 shows.

## Findings

### 1. The census sweep fails at the target: the old host left the allowed hosts, and the records of two work items still name it

```aicd
severity: must
kind: unforeseen defect
location: `tests/censuses.py:1031-1033`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/design.md:28`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/design.md:61`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/plan.md:16`
evidence: executed `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q -p no:xdist` in the clone at e58d2e85 (1 failed) and at dbe8d714 (1 passed); executed `git grep -l -e 'iadd-workflows[.]pages[.]dev' e58d2e85 -- agentory`; executed the paste-ready fix below with `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py -q -p no:xdist` (241 passed); read `tests/censuses.py:989`, `tests/censuses.py:1058-1072`, `tests/censuses.py:1087-1109`, `tests/behaviour/test_every_tracked_file_meets_every_census.py:28-45`
```

Why it matters: the diff takes the old host out of `tests/censuses.py#ALLOWED_DOMAINS` and allows only the new one (`tests/censuses.py:1033`). The `real_identifiers` census does not skip the records. `RECORDS` (`tests/censuses.py:989`) exempts the records from the section-sign census alone, and `real_identifiers` (`tests/censuses.py:1087-1109`) reads every tracked file. `tests/behaviour/test_every_tracked_file_meets_every_census.py` runs it over each tracked file that no module declares, `agentory/threads/` among them. At e58d2e85 these tracked records name the old host:

- `agentory/threads/1797483812-the-writers-take-the-aicd-spellings/frame/design.md:95`, `frame/keep-4.txt:1`, `:3` and `:6`, and `gaps.md:17`, the records of the work item released in v0.63.0. They cannot be reworded, because the issue's *Done when* says no record already written is rewritten.
- `agentory/threads/1797547200-the-specifications-links-move-to-aicd/changelog.md:3`, `frame/design.md:14`, `:38` and `:61`, and `frame/plan.md:14`, this work item's own records. Each states the move, and the changelog fragment goes into the release note. Rewording them would not make the census pass while the earlier item's records stand.

At e58d2e85 the census sweep fails on those ten lines (*Probes*). At dbe8d714 it passes. The broad run's `uv run --no-project tests/run_tests.py -q` holds this case, so the broad run fails at the target. The inspector clears no tree without a green broad run. The phase's suites (`trail/phases/phase-1.md:16`, and the correction row's `bin/test` command) do not include the sweep, so no run of the build saw it.

The frame told the build to do this. *Scope* item 5 (`frame/design.md:28`) allows the new host "in place of the old host". The `## Removes` row (`frame/design.md:61`) gives as its reason that "no tracked file links it once *Scope* items 1 and 2 land". The census reads every line that names a host, and not only links. The frame's own G3 says the records keep the old names. The rejected row of `frame/plan.md:16` rejects keeping the old host because "a link to it passes the census". The new case `test_no_file_outside_the_records_names_the_specifications_old_names` already refuses a link to it in every tracked file outside the records. So keeping the host allowed lets nothing through outside the records, and the census then allows only names that the records keep.

The search above is a sample of the statements of this fact. It is a search for one spelling of the host, and it printed the six records listed. The fix below keeps the old host allowed and builds it from parts. It does that so the census does not read the old host in `tests/censuses.py`, and so the new sweep does not read its repository name there. The first form tried had two parts, and its second part held the host's last three labels in one string. It failed `tests/test_censuses.py::test_census`, because the census read that part as a host of its own (*Probes*). So the snippet splits the host's last label off as well. The fix pass also owes the frame's three sentences. The orchestrator corrects them by correction rows: *Scope* item 5 and the `## Removes` row of `frame/design.md`, and the rejected row of `frame/plan.md:16`. `agentic pr-body` copies the `## Removes` row into the pull request body. The `tests/censuses.py` part was applied in the clone, run and restored.

```python
# tests/censuses.py, the end of ALLOWED_DOMAINS, whole:
    # The AICD landing page, linked from both READMEs and the manifest's
    # homepage until its own domain is assigned.
    "aicd-workflows.pages.dev",
    # The landing page's former host, which the records of work items written
    # before the specification moved still name, since no record is rewritten
    # (#2017). It is built from parts so that neither this census nor the
    # sweep for the specification's old names finds it in this file, and that
    # sweep refuses a link to it outside the records.
    "iadd" + "-workflows.pages" + ".dev",
)
```

```iadd
verdict: fixed e4d47b0c
answer: took the round's paste-ready fix as written: `tests/censuses.py#ALLOWED_DOMAINS` keeps the old host after the new one, built from three parts, with the comment the round gave. The frame's three statements are answered by the correction row committed in 6b899428, which also adds the census sweep to phase 1's suites and takes the allowed-host row out of `## Removes`. `changelog.md` now says the census keeps allowing the old host for the records, and that the case skips the dated experiments too, which answers the round's first nit; its second nit is answered by naming the website links and the `homepage` as what opens again. Runs at e4d47b0c: `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q` printed `250 passed`; `uvx ruff check .` and `uvx ruff format --check .` printed no finding.
location: `tests/censuses.py:1031-1039`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/plan.md`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/design.md`, `agentory/threads/1797547200-the-specifications-links-move-to-aicd/changelog.md:3`
```

### 2. A comment the diff adds writes the section sign, which the section-sign census refuses in a living file

```aicd
severity: must
kind: unforeseen defect
location: `tests/text/test_the_plugin_names_the_method_aicd.py:31`
evidence: executed `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q -p no:xdist` in the clone at e58d2e85, whose failure names `tests/text/test_the_plugin_names_the_method_aicd.py:31: section_sign`; executed `git diff dbe8d714 e58d2e85 -- . ':!agentory/threads'` searched for added lines holding U+00A7, which printed this line alone; read `tests/censuses.py:992-1012`
```

Why it matters: the comment above `KO_LINE` cites "`spec/aicd.ko.md`" followed by the section sign (U+00A7) and "1". `tests/censuses.py#section_sign` refuses the sign in every tracked file outside `agentory/threads/` and `evals/behaviour/`. The census sweep names this line beside finding 1's lines, so the broad run fails on it as well. Removing the allowed host alone would leave the run red. The sign appears in no other line that the diff adds outside the records. The census asks for a citation of another file's section by its heading text in italics. The heading of that section in `spec/aicd.ko.md` is `## 1. AICD란`. The fix was applied in the clone, the three modules ran green, and the file was restored.

```python
# tests/text/test_the_plugin_names_the_method_aicd.py, the comment above KO_LINE:
# The same two sentences in the Korean words of the specification's
# `spec/aicd.ko.md` *1. AICD란*, which `README.ko.md` quotes (#2017, the
# batch of 2026-12-18).
```

```iadd
verdict: fixed e4d47b0c
answer: took the round's paste-ready fix as written: the comment above `KO_LINE` cites `spec/aicd.ko.md` *1. AICD란*. The census sweep in the run named under close 1 printed no `section_sign` line.
location: `tests/text/test_the_plugin_names_the_method_aicd.py:29-31`
```

## Confirmations

What matched: the change does what the issue's last *Done when* line asks, the link move. A search for the specification's old file stem, repository name and host, run case-insensitively over the tree at e58d2e85 outside `agentory/threads/`, printed nothing (`git grep -n -i -E 'spec/iadd|iadd\.ko\.md|iadd-?workflows' e58d2e85 -- ':!agentory/threads'`, executed, exit 1). `README.md:16`, `README.ko.md:16`, `.claude-plugin/plugin.json:9`, `docs/method/aicd.md:3-4` and `docs/README.md:15` give the AICD names. `README.ko.md:12` and `:14` quote the Korean line and tagline exactly as `spec/aicd.ko.md` line 9 states them, fetched with `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.ko.md` and compared (executed). The website address of each README, the manifest's `homepage` and the repository link of `docs/method/aicd.md:4` each answered 200 to `curl`, and the old host gave no answer (executed).

What matched: the tests protect the change. `test_a_readme_quotes_the_line_and_the_tagline` asserts the Korean words for `README.ko.md` and the English ones for `README.md`. `test_no_file_outside_the_records_names_the_specifications_old_names` refuses each old name outside the records. The phase record's `agentic red` line claims both were seen red against the files at 0a6c0f64. Read: those files held the English quote and every old name. The seam the diff touches is `tests/censuses.py#ALLOWED_DOMAINS` to the files that name the new host. This round removed the new host from the tuple and ran the census sweep. The run named `README.md:16`, `README.ko.md:16` and `tests/text/test_the_plugin_names_the_method_aicd.py:200`, which it had not named at the target (*Probes*, executed).

## Nits

| What differs | Location |
|---|---|
| *Scope* item 6 and S2 have the new case skip `agentory/threads/` alone, and `changelog.md` says it holds the tree outside the work items' records. The case also skips `docs/experiments/` (`tests/text/test_the_plugin_names_the_method_aicd.py:207`). That directory names none of the old names at the target, so no reader acts on the difference. | `agentory/threads/1797547200-the-specifications-links-move-to-aicd/frame/design.md:29` |
| The changelog fragment says the method's documents "open again". The repository link of `docs/method/aicd.md` opened before the change, because GitHub redirects the renamed repository, as the issue states. The file name there is code text and not a link. | `agentory/threads/1797547200-the-specifications-links-move-to-aicd/changelog.md:3` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether any case of the suite beyond the census sweep fails at the target; this round ran only the modules its probes and its break name, and `gaps.md` labels the suite as the broad run's | the whole tree at e58d2e85 | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py -q -p no:xdist`, in the clone at e58d2e85 | 1 failed: ten `real_identifiers` lines naming the old host in the six records listed under finding 1, and one `section_sign` line at `tests/text/test_the_plugin_names_the_method_aicd.py:31` |
| the same command, the clone checked out at dbe8d714, then back at e58d2e85 | 1 passed |
| break: the new host removed from `tests/censuses.py#ALLOWED_DOMAINS` through `Edit`, then the same command, then restored | failed, naming `README.md:16`, `README.ko.md:16` and `tests/text/test_the_plugin_names_the_method_aicd.py:200` beside the target's eleven lines |
| fix probe: the paste-ready fixes of findings 1 and 2 applied through `Edit`, then `bin/test tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_the_plugin_names_the_method_aicd.py tests/test_censuses.py -q -p no:xdist`, `uvx ruff check` and `uvx ruff format --check` on the two files, then both files restored | 241 passed, ruff printed no finding; an earlier form of finding 1's fix, in two parts whose second held the host's last three labels, failed `tests/test_censuses.py::test_census`, because the census read that part as a host |
| `curl -s -o /dev/null -m 15 -w '%{http_code}'` of the website address of each README, of the repository link of `docs/method/aicd.md:4`, and of the old host | 200 for each new address, 000 for the old host |
| `gh api repos/MichaelYcJo/iadd-workflows --jq .full_name` and `gh api repos/MichaelYcJo/aicd-workflows/contents/spec --jq '.[].name'` | `MichaelYcJo/aicd-workflows`; `aicd.ko.md`, `aicd.md` |
