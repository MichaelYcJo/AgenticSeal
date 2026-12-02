# Review round 1: 1796181342-the-pr-body-copies-what-the-thread-holds

```iadd
target: 36bd9b422 against 47ff8bac1
```

This round reviewed the range `47ff8bac1..36bd9b422` against `frame/design.md`, `frame/plan.md`, `frame/questions.md`, #1743 with its comment of 2026-12-02 and #1771. It follows the rule the work writes (H3, stated at the target in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2): `pr.md` and the prefix row come after the rounds, so their absence at the target is the order the frame states and no finding, and this round read neither file. No earlier round exists, so nothing was carried: every fact below was opened at the target.

## Findings

### 1. `CONTRIBUTING.md` now counts a gate change's answers only in frame files that the same guide tells a contributor not to write

```iadd
severity: should
kind: unforeseen defect
location: `CONTRIBUTING.md:423-432`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md:63`, `tests/text/test_the_rules_have_one_owner.py:2220-2223`
evidence: read `CONTRIBUTING.md:65`, `CONTRIBUTING.md:380-432`, `.github/PULL_REQUEST_TEMPLATE.md:29-32`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md:63`; executed `git grep -n -F 'answered in the pull request' 36bd9b422 -- . ':!agentory/threads'`, which prints only the test's guard at `tests/text/test_the_rules_have_one_owner.py:2221`
```

Why it matters: the closing paragraph of *What a change to a gate must carry* now says the prompt budget and what a change removes "are answered in those two sections or they are not answered" (`CONTRIBUTING.md:430-432`). The two sections are `frame/plan.md` *Operational impact* and `frame/design.md` `## Removes` (`CONTRIBUTING.md:423-427`). The same guide's *What a contribution is not asked for* tells an outside contributor that a contribution writes no `frame/design.md` or `frame/plan.md` (`CONTRIBUTING.md:65`). The pull request template sends a contributor who changes a gate to this section for "what this body answers for it" (`.github/PULL_REQUEST_TEMPLATE.md:29-32`), and the bullets above the paragraph still say "The pull request says" (`CONTRIBUTING.md:380-412`). A contributor who follows the closing sentence has no place to answer at all, or writes frame files the guide says nothing reads. A maintainer's work item is served by the new paragraph, so only the sentence that makes the frame the one home is wrong.

The build wrote the sentence that `frame/design.md` *Scope* item 8 orders (`frame/design.md:63`), so the frame decided it and the fix reaches the frame through the framer's fold. The case `test_the_frames_two_sections_are_where_a_pull_requests_answers_stand` holds the old sentence absent (`tests/text/test_the_rules_have_one_owner.py:2220-2223`). The snippet below does not bring back the guarded string word for word, but the guard's message ("with no home") stops being the defect it names, so the fix pass rewrites the guard to the presence of the new sentence. The search on `answered in the pull request` is a sample under contract rules 12 and 19, since a statement in other words escapes it. It printed only the guard, and the snippet covers the two paragraphs and the guard.

```markdown
A work item's frame holds these answers: the failure direction, the prompt
budget, the platforms not tested and what the gate reads stand in
`frame/plan.md` *Operational impact*, and what the change removes in
`frame/design.md` `## Removes`. `agentic pr-body` copies both sections into
the pull request body. A contribution writes no frame (*What a contribution
is not asked for*), so its pull request body states the answers itself.

The prompt budget and what a change removes are the two a passing suite
cannot report on: nothing counts interruptions, and nothing weighs a
mechanism's catches against its cost. Both are answered in the pull request
body, by that copy or in the contribution's own words, or they are not
answered. `skills/implement/orchestration.md`
```

```python
# tests/text/test_the_rules_have_one_owner.py, in place of the absence guard
assert "A contribution writes no frame" in gate, (
    "`CONTRIBUTING.md` no longer says where a contribution with no frame answers"
)
```

```iadd
verdict: fixed 258e6773b
answer: The framer's fold `eedfd4825` decided the frame side (design *Scope* item 8, S17, plan A14). The build writes it into `CONTRIBUTING.md` *What a change to a gate must carry*: the paragraph on a work item's frame now ends "A contribution writes no frame (*What a contribution is not asked for*), so its pull request body states the answers itself", and the closing sentence reads "Both are answered in the pull request body, by that copy or in the contribution's own words, or they are not answered". The class of statements that made the frame the one home was listed by `git grep -n -i -E 'two sections|answered in|## Removes`?.{0,20}(listed|goes)|what goes is listed' -- . ':!agentory/threads' ':!tests' ':!docs' ':!skills/code-review/scripts'` and `git grep -n -E 'frame/design.md.{0,12}Removes' -- CONTRIBUTING.md .github README.md` (a sample, as contract rule 12 calls a search on words), and it printed one more place, the bullet *What it removes* of the same section, which said "What goes is listed under its `frame/design.md`'s `## Removes`"; finding 1's snippet did not cover it, so it now reads "For a work item, what goes is listed under its `frame/design.md`'s `## Removes` ... A contribution with no frame lists it in the pull request body". `.github/PULL_REQUEST_TEMPLATE.md` sends a contributor to the section and states no home of its own, so it stands. The case `test_the_frames_two_sections_are_where_a_pull_requests_answers_stand` turns from the absence guard into the presence of both homes (S17): three phrases for the contribution's home and an absence guard on "answered in those two sections or they are not answered". It was red against `CONTRIBUTING.md` at `36bd9b422` on "A contribution writes no frame" (executed). `agentic mutate` broke each clause: removing the sentence that the body states the answers itself first stayed green, because the case pinned only "A contribution writes no frame", so the case now pins "so its pull request body states the answers itself" too and the same mutant goes red (`5adc2ed2d`); removing "by that copy or in the contribution's own words" went red, and removing the bullet's last sentence went red. Not mutated: the absence guard on the old closing sentence, and the case's earlier facts on the frame home, which the earlier phase's mutants reached.
```


### 2. The inspector's step 2 has it judge which lines `pr.md` owes without reading `frame/questions.md` or `routing.md`, which two of those lines come from

```iadd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:80-96`
evidence: read `agents/inspector.md:73-96`, `agents/inspector.md:153`, `skills/code-review/orchestration.md:521-543`; executed `grep -n "questions.md\|routing.md\|Judgments of the run" agents/inspector.md`, which prints lines 153, 154, 158 and 225 and none in step 2
```

Why it matters: step 2 lists what the inspector reads: the issue, the diff, `frame/design.md`, `frame/plan.md`, the phase and round records, `changelog.md` and the body's first part (`agents/inspector.md:80-87`). It then makes "a line of that list that `pr.md` owes and lacks" a `withheld` reason (`agents/inspector.md:87-96`). The list it cites owes one pair of quote lines for each row of `frame/questions.md` whose `Who can answer` cell reads `a person`, and the sentence of `routing.md` *Why this way* where the language keys were written as a default (`skills/code-review/orchestration.md:533-541`). Neither file is in step 2's list. The definition names `frame/questions.md` only for a person's run row in step 4 (`agents/inspector.md:153`). Before this work the rounds read `frame/questions.md`, `routing.md` and `pr.md` together (`agents/proofer.md` step 3 at `47ff8bac1`). Now the owner says no round reads `pr.md` and the inspector reads it (`skills/code-review/orchestration.md:526-527`). An inspector that reads what step 2 names cannot tell that an `a person` row's question is missing from `pr.md`, which is the failure #1743's comment keeps the inspector to catch. *Scope* item 7 asks for this reading, and the step names the files it reads without the two the reading needs.

```markdown
   `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `routing.md`,
   every `trail/phases/phase-N.md`, every
   `trail/rounds/round-N.md`, `changelog.md`, and the part of the pull
```

The case `test_the_inspector_reads_pr_md_against_the_owners_list_and_each_rendering_at_its_coordinate` (`tests/text/test_the_rules_have_one_owner.py:2165`) gains `"`frame/questions.md`"` among the facts step 2 holds.

```iadd
verdict: fixed 4ec75676e
answer: Step 2 of `agents/inspector.md` now reads `frame/questions.md` and `routing.md` beside `frame/design.md` and `frame/plan.md`, the sources of H2's lines (c) and (e). `test_the_inspector_reads_pr_md_against_the_owners_list_and_each_rendering_at_its_coordinate` gained both names and was red on "step 2 of the inspector lost '`frame/questions.md`'" against the text at `36bd9b422`. That first failure hid whether `routing.md` was red too, so a mutant took each name out of the new text alone: the case failed on `routing.md` for the first and on `frame/questions.md` for the second, each on the fact it names (executed). The other facts of the case were not mutated again.
```


### 3. `templates/setup/config.md` *What no key governs* does not name the two headings `agentic pr-body` now reads literally

```iadd
severity: should
kind: unforeseen defect
location: `templates/setup/config.md:139-158`
evidence: read `templates/setup/config.md:128-159`, `skills/code-review/scripts/pr_body.py:276-280`, `skills/code-review/scripts/pr_body.py:843-863`; executed `git grep -n -e 'Removes"' -e 'Operational impact"' 47ff8bac1 -- '*.py' ':!tests'`, which prints nothing at the base, and `git grep -n -F '`## Phases`' 36bd9b422 -- . ':!agentory/threads' ':!tests'`, which prints the list's line 147 as the one list of read headings
```

Why it matters: the list names the section headings a checker reads literally, which stay English whatever `Record language` says. It names `frame/plan.md`'s `## Phases` heading "which `agentic pr-body` copies a section under, as it does those two of `gaps.md`" (`templates/setup/config.md:147-149`). `pr_body.py` now reads `## Removes` and `## Operational impact` by exact spelling (`skills/code-review/scripts/pr_body.py:279-280`). It names any other spelling as a lack and refuses nothing (`skills/code-review/scripts/pr_body.py:843-855`, design S3). At the base no script read either heading. In a repository whose `Record language` is not English, a framer who takes this list as the line between prose and checked headings may translate the two. The body then carries the fixed line `` `frame/plan.md` has no `## Operational impact` section. `` in place of the failure direction and the catch record that `CONTRIBUTING.md` asks for, with no refusal anywhere. The list is the text that stood on which headings a checker reads, so the change that grew that set rewrites it (contract rule 19).

```markdown
  `why:`, and its `## Not done` heading; a `frame/plan.md`'s `## Phases`
  and `## Operational impact` headings and a `frame/design.md`'s
  `## Removes` heading, which `agentic pr-body` copies a section under, as
  it does those two of `gaps.md`; a `frame/design.md`'s `## Rule changes` heading, the
```

```iadd
verdict: fixed 4ec75676e
answer: `templates/setup/config.md` *What no key governs* now lists `## Operational impact` of `frame/plan.md` and `## Removes` of `frame/design.md` beside `## Phases`, as headings `agentic pr-body` copies a section under. The case that derives the list from the checkers' constants, `test_the_exclusion_list_holds_every_string_a_checker_matches` in `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`, gained `body.REMOVES` and `body.OPERATIONAL` in `_literal_strings`, and was red for each of the two literals before the template changed, naming the missing one (executed). A mutant took each heading out of the list alone and the case for that heading went red. The other places the frame's *Scope* item 13 says restate nothing of the list were left as they stand.
```


### 4. The new S9 case holds nothing its group did not already hold, and passed against the code before the build

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_pr_body.py:2420-2433`
evidence: read `tests/skills/test_pr_body.py:1663-1685`, `tests/skills/test_pr_body.py:2420-2433`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/trail/phases/phase-1.md:17`; executed `bin/test tests/skills/test_pr_body.py -q -rf` in the clone with `skills/code-review/scripts/pr_body.py` checked out at `115fd594e`, where the S9 case is not among the 38 failures
```

Why it matters: `test_writes_the_same_bytes_at_each_run_and_replaces_a_cut_short_file` holds that a second run writes the same bytes and that a cut-short body file is replaced whole. The existing case `test_accepts_pr_md_above_the_heading_whatever_the_body_held` already holds both. It writes over a file holding a stale copy and a first part of its own, and a fresh file, and asserts each equals `OWN + EXPECTED` (`tests/skills/test_pr_body.py:1673-1685`). A file cut short is one more stale file, and two writes that each equal one constant are one byte string. The phase record says the case passed against the old code (`trail/phases/phase-1.md`, *Each new case was seen red*), and the probe confirms it. The frame's S9 row names its proof as "read: the diff adds no state; the existing cases on the write", so no case was owed. The case adds run time and a second statement of a fact the existing case owns.

```python
# tests/skills/test_pr_body.py: delete
# test_writes_the_same_bytes_at_each_run_and_replaces_a_cut_short_file
# (lines 2420-2433). S9 rests on the reading the frame's row names and on
# test_accepts_pr_md_above_the_heading_whatever_the_body_held.
```

```iadd
verdict: fixed 4ec75676e
answer: `test_writes_the_same_bytes_at_each_run_and_replaces_a_cut_short_file` is deleted from `tests/skills/test_pr_body.py`, since `test_accepts_pr_md_above_the_heading_whatever_the_body_held` holds the replacement of a file whole and the frame's S9 row names its proof as a read and the existing cases. Phase 1's record `trail/phases/phase-1.md` still says the S9 case passed against the old code, which was true of the case when it stood and describes a phase's build, so it is left as the record of that phase. The read of the range ran at `258e6773b` after the last fix commit: `bin/agentic range agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds --from 36bd9b422 --out <scratch>/crafter-2/range3.txt` printed `agentic range: 36bd9b422f6ca686f4369232183b37421a2bd733..258e6773bd482271c2a16a95c63381a4a6ce2f56`, `wrote: ..., 1022 lines` and `bound: 40 lines, printed hunks cut at it: 2`. I read the hunks of `CONTRIBUTING.md`, `agents/inspector.md`, `templates/setup/config.md` and the three test files, and the records printed whole. Reading the hunks showed three lines of `agents/inspector.md` past the wrap, which `tests/behaviour/test_docs_line_wrap.py` named, and they were rewrapped before the commit `4ec75676e`. The statements of the fold `eedfd4825` that the range holds are the framer's and stand. The changelog fragment names the contribution's own answers and the inspector's two further reads (`258e6773b`). Narrow set: `bin/test tests/text tests/behaviour -q` exited 0 (1044 passed, 11 skipped); `bin/test tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/github/test_publish_release_note.py tests/skills/test_rules.py tests/evals/test_rule_cases.py -q` exited 0 (640 passed); `uvx ruff check` and `uvx ruff format --check` over `tests/text`, `tests/behaviour` and `tests/skills/test_pr_body.py` exited 0.
```


## Confirmations

What matched: H1 at `skills/code-review/scripts/pr_body.py:1224-1232` lays out the changelog's section, then the two frame sections in `SECTIONS` order, then `FOLD`, the sections inside it and `FOLD_END`. `bin/agentic pr-body` over `agentory/threads/1796177255-a-frame-names-what-the-build-fills` in the clone exited 0, and its body holds `## What changed` at line 11, `## What the work removes` at 25, `## Operational impact` at 34 and `<details>` at 40. `--check` on that body exited 0 (executed).

What matched: the heading is left out and the blank lines at either end are dropped (`pr_body.py:793-805`). The section ends at the next heading of level 2 or higher (`skills/code-review/scripts/chain_check.py:305-313`, which `_section` calls). A second heading is refused at its line (`pr_body.py:821-824`). Each copied frame line meets the refusals of `_unfolded` (`pr_body.py:1104-1163`), and the fold sorts the frame sections with the others, longest first (`pr_body.py:1209-1215`), as S4, S5 and S6 state (read).

What matched: the owner's list at `skills/code-review/orchestration.md:527-543` holds H2's lines (a) to (f) word for word. It says "no other quote", and keeps the quote form, the row-quote sentence and the "no sentence of the orchestrator's own" sentence (read).

What matched: step 2 of `skills/implement/orchestration.md:48-66` states H3: rounds after the last phase, the runs on the real path after the last round or after the last phase where no round runs, then the drain, then the prefix row and `pr.md` committed before `agentic gate --preflight`. Step 3 drops the route condition (`skills/implement/orchestration.md:88-89`) (read).

What matched: the refusal texts name "before `agentic gate --preflight`" (`pr_body.py:296-298`, `pr_body.py:334-338`), and the rule-case comment does too (`evals/scripts/rule_cases.py:875-879`) (read). The narrow run below holds both texts (executed).

What matched: each text of *Scope* item 6 is rewritten as listed: `skills/implement/SKILL.md:418`, `skills/commit-pr-convention/SKILL.md:63-65`, `:230-243`, `:248-252` and `:273-275`, `templates/setup/config.md:88`, `skills/writing-style/outside-the-review.md:21-37` and `:71`, `skills/code-review/gate-to-pull-request.md:128-133`, `skills/verify/orchestration.md:234-236`, the two `agentory-README.md` copies at line 104, `README.md:292`, `README.ko.md:294` and the docstring of `tests/text/test_the_chain_section_has_one_shape.py` (read). A `git grep` for `pr.md` and `pr.<lang>.md` outside `agentory/threads`, `tests` and `evals/behaviour` found no other text outside `docs/` that times `pr.md` by a round or has a round read it. This is a sample by contract rule 12, since a statement that names the file another way escapes it (executed).

What matched: S14 as text. `agents/proofer.md:29-33` names neither file, and `agents/proofer.md:123-130` reads `## Removes` and *Operational impact* against the contribution guide and the pull request template (read). Read that way, this work item's `## Removes` and *Operational impact* answer each item of `CONTRIBUTING.md` *What a change to a gate must carry*: the failure direction and why it is the cheaper mistake, the prompt budget, the platforms, what the gate reads, what it removes and what that caught against its cost (read).

What matched: the `## Rule changes` operations. `chain_check.py` read them with exit 0 and printed no copy notice. Its seven notices at `frame/design.md:121`, `:126` and `:131` each name an absence guard, such as "a test pins text this operation takes out of `docs/forms/the-inspection.md`: `tests/text/test_the_rules_have_one_owner.py:2049` holds "before the first round", and the `to` does not". Each named pin (`:2049`, `:2084`, `:2090`, `:2126`) asserts that a phrase is absent from a file under `skills/` or from a README, and reads no file of `docs/`. So the settle's rewrite leaves each one passing, and none pins the wording of the rule the operation changes. They give no finding (executed, read).

What matched: the seen-red claims. With the phase 2 texts checked out at `3ad531d7b`, the eight new cases and the moved case of G14 each failed (executed). With `pr_body.py` at `115fd594e`, every new case of S1 to S8 failed by name and the S9 case passed, as phase 1 says. The run counted 38 failures where the phase record says 37. The test file at the target is later than the one the crafter ran, and the count is an aggregate, so the round names the difference and builds nothing on it (executed).

What matched: the new failure paths. A `frame/design.md` that will not read as UTF-8 is now refused by `_read_into` (`pr_body.py:508-517`, `:528`). So is a second heading, and so is a copied frame line holding a keyword, a tag, an unclosed comment or an unclosed fence. Each is a deliberate refusal that *Operational impact* states as the cheaper mistake. The first is held by no case for any record, a guard of code the diff did not change, and phase 1 names it. Two docstring and prose lines still run past the wrap, `pr_body.py:25` and `skills/verify/orchestration.md:237`, and that is phrasing (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| S15: the inspector suite's two runs and their `compare` under the new step 2 | `gaps.md` `## Not verified`, the S15 row | the orchestrator, whose runs are open at the target |
| S7 at the pull request: the body arm on GitHub's runner | `gaps.md` `## Not verified`, the S7 row | the orchestrator, with `agentic pr-wait <N>` |
| The broad gate, labelled `unverified` by both phases, and the label is honest: no phase claims it and each `gaps.md` row names the orchestrator | `gaps.md` `## Not verified` | the orchestrator, by contract rule 2. With findings open here, its runs on the real path and the broad run come after the round that leaves none open |
| S14 as behaviour: a proofer spawned under the new `agents/proofer.md`. This round's proofer was spawned under the installed release's definition, and its prompt carried the new rule, so this round is no run under the new text | `agents/proofer.md:29-33`, `agents/proofer.md:123-130` | the orchestrator, at the first proofer spawn of a release that carries this text |
| Whether the absence guards on removed wording in `tests/text/test_the_rules_have_one_owner.py`, such as `:2049` and `:2126`, stand under the row on prose cases of `docs/running/what-a-script-gates.md` *The checks* once the release that carries them ships | `docs/running/what-a-script-gates.md:106` | the settle of that release |
| How GitHub renders the two sections above the fold | `gaps.md` `## Not verified` | the orchestrator, at the open pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_body.py tests/text/test_the_rules_have_one_owner.py tests/text/test_review_axes.py tests/text/test_the_chain_section_has_one_shape.py tests/evals/test_rule_cases.py -q`, in a `git clone --no-local` at `36bd9b422` | exit 0, 276 passed |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour -q`, same clone | exit 0, 677 passed, 11 skipped |
| `bin/agentic rules --check`, same clone | exit 0, all 193 check lines in 69 rule files hold |
| `python3 skills/code-review/scripts/chain_check.py --baseline 47ff8bac1 --root . --worktree`, same clone, before the record | exit 0; notices for no round record, no gate record, no inspection, and seven test-pin notices at `frame/design.md:121`, `:126`, `:131` |
| the phase 2 texts checked out at `3ad531d7b`, then `bin/test tests/text/test_the_rules_have_one_owner.py -q -rA -k "pr_md or two_sections or proofer_names_neither or inspector_reads or readmes or real_path_where_no_round or owner_cites"`, then the tree restored to `36bd9b422` | 9 failed: the eight new cases and the moved case. 1 passed, an earlier case the selection caught. `git status` was clean after the restore |
| `skills/code-review/scripts/pr_body.py` checked out at `115fd594e`, then `bin/test tests/skills/test_pr_body.py -q -rf`, then the tree restored | 38 failed, 111 passed. Every new S1 to S8 case is among the failures, and the S9 case is not. `git status` was clean after the restore |
| `bin/agentic pr-body agentory/threads/1796177255-a-frame-names-what-the-build-fills --body <scratch file>`, then the same with `--check` | exit 0 and exit 0; the headings sit at lines 11, 25, 34 and 40, as H1 orders them |
