# Review round 1: 1796769427-the-framer-fixes-a-symptom-without-its-source

```iadd
target: b6c456d56 against release/next
```

The round reviewed the whole range `6b7947e95..b6c456d56`, the commit the branch was cut from to HEAD. Stage 1 held the build to `frame/design.md` *Scope* items 1 to 3, the rows S1 to S12, the handovers H1 and H2, and the `chosen` rows A1, A4 and A8 of `frame/plan.md` *Alternatives considered*. Stage 2 read the rule as text a framer acts on, the reflowed step 4, the new case, and the records a later step acts on. This is the first round, so no fact was carried from an earlier one, and every coordinate below was opened at the target.

## Findings

### 1. The rule's statement of what stands outside the repository reaches past the framer's texts that H2 bounds it to, and names itself where it means the sentence before

```iadd
severity: should
kind: handover mismatch
location: `agents/framer.md:207-209`, `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-87`
evidence: read `agents/framer.md:204-209`, `agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source/frame/design.md:59`; executed `git grep -n -F -e 'one statement of what stands outside' -e 'states no second definition' -e 'cites this rule' HEAD -- agents skills tests docs agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source` and `git grep -n -i -E 'outside (the|this|a) repositor' HEAD -- agents skills docs CONTRIBUTING.md`
```

Why it matters: H2 at `frame/design.md:59` bounds the handover twice. The rule is the one statement "in the framer's texts" of what stands outside the repository, and the rule that must cite it is "a rule of `agents/framer.md` or `skills/implement/framing.md`", which "cites the rule by H1". The build at `agents/framer.md:207-209` drops both bounds: "This sentence is the one statement of what stands outside the repository: a rule that splits on what stands outside the repository cites this rule and states no second definition." The handover is held word for word, and this difference changes what a reader does.

The plugin already uses the words in another sense. `skills/agent-contract/SKILL.md` rule 17 says "outside the repository's working tree", `CONTRIBUTING.md:506` says "The plugin's hooks write nothing outside the repository", and `docs/running/the-run.md:101` says "a file outside the repository". Each means a path on disk, not "a host, a service or a platform the repository does not run". A framer who frames work on one of those texts reads the unbounded sentence as the plugin's one definition. It may then take a scratch file for something not outside the repository, or decide the hook rule owes a citation of the framer's rule. #1905's framer and crafter, the readers H2 names, write their rule in one of the two files either way, so H2's own reader is not broken. The wider reach is the defect.

A second reading problem sits in the same sentence. "This sentence" names the sentence it opens, which holds no definition. The definition stands in the sentence before it, so a reader has to guess the referent.

The `git grep` above prints three statements of the sentence: `agents/framer.md:207` and `:209`, the pin at `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-86`, and H2 itself, which is right as written. The second grep prints no other definition of the term in the framer's texts. A search on the sentence's words is a sample under contract rules 12 and 19, since a statement in other words escapes it. The snippet below covers both places that need a change.

```markdown
- Where the producer stands outside the repository, a host, a service or a
  platform the repository does not run, and no run of the repository's own
  adds to it, `## Grounding` says where it stands and you frame the fix of the
  symptom. The sentence before is the one statement, in the framer's texts,
  of what stands outside the repository: a rule of this file or of
  `skills/implement/framing.md` that splits on what stands outside the
  repository cites this rule by its opening sentence and states no second
  definition.
```

```python
    "H2 a later rule cites this one and states no second definition": (
        "a rule of this file or of `skills/implement/framing.md` that splits on "
        "what stands outside the repository cites this rule by its opening "
        "sentence and states no second definition"
    ),
```

The pin stays shown red by deleting the sentence it holds, as contract rule 15 asks. The case's `_rule()` flattens the rule's lines, so the new wrap matches the single-line string. `agents/framer.md` is held to 88 display columns by `tests/behaviour/test_docs_line_wrap.py`, and each line above is shorter than that.

```iadd
verdict: fixed fecafbbf7
answer: Took the paste-ready fix as written after reading it against H2 and the rule's items: the sentence now says "The sentence before is the one statement, in the framer's texts, of what stands outside the repository" and a rule "of this file or of `skills/implement/framing.md`" cites this rule "by its opening sentence", so both of H2's limits stand and the self-reference is gone. The pin "H2 a later rule cites this one and states no second definition" holds the new sentence. Seen red by deleting that sentence from `agents/framer.md` with a script that wrote the file back from memory: only that case failed, and the worktree was clean after. Read of the range, run at fecafbbf7: `bin/agentic range agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source --from b6c456d56 --out <scratch>/fixrange.txt --fix-pass`, 150 lines, all read to the last; the hunk of the case's `RULE_SENTENCES` was cut at the bound, and the lines it kept out hold other entries that this fix did not touch. The re-run of the finding's two `git grep` commands at HEAD prints the sentence at `agents/framer.md:204-210`, the pin at `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-87` and H2 at `frame/design.md:59`, each stating the fact as the fix words it, and the second command prints the same unrelated path senses as before, which this rule does not claim to define. The narrow set, `bin/test tests/text/test_a_fix_of_a_symptom_names_its_producer.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, passed 139 with the one known warning; ruff check and format passed on the case. No sentence of `trail/phases/phase-1.md` or `changelog.md` states the old wording. The statements are a sample of searches on the sentence's words, so a statement of the fact in other words in a text I did not search for is where the sample stops. The run on the real path stays the orchestrator's row in `gaps.md`.
```

## Confirmations

What matched: *Scope* item 1 and H1. The rule opens at `agents/framer.md:189` with exactly H1's sentence. It stands once in *Rules*, between *A question a command answers is answered by running it* and *Replacing a structure is weighed with keeping it*. A13 leaves that place to the build. Read, and `_rule()` asserts the single block (executed, below).

What matched: S2 to S10 at `agents/framer.md:190-231`. The lead holds S2 and S6. The items hold S3, S4 with H2, S5, S7, and S8 with S9. The closing sentence holds S10. S6 sends the case to *A question a command answers is answered by running it*. At `agents/framer.md:180-182` that rule writes a row only where no probe can run, and "its reason says which", so the cited rule holds what S6 says it holds. The `Who can answer` value `a person` and the `Default until answered` column are the ones `templates/records/sdd-questions.md` and `skills/implement/SKILL.md` *3. The SDD file set* give. The cited section of `skills/implement/fold-and-reframe.md` stands, because `tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed. Read.

What matched: the departure from the frame that the build names. The phase record says the rule writes "where the producer stands outside the repository, as the second item says" for S7's "where S4 holds", and that both name the same condition. Claimed that; `agents/framer.md:216-217` points at the second item, which holds both halves of S4. A narrower reading, outside the repository alone, still leads to no wrong frame. "It is `chosen` ... only where" is a necessary condition. A producer outside the repository that a run of the repository's own adds to falls under the first item at `agents/framer.md:200-203`, whose fix of the symptom alone is `rejected`. Read.

What matched: S2's "such as a failure, a delay, a load or a cost" is an example list, and `agents/framer.md:190` closes it to those four. A symptom an issue reports that is none of the four would be one the rule does not reach. The round found none: a wrong output, a check refusing correct code and a flaky case all read as a failure. So this is no finding. Read.

What matched: *Scope* item 2, S11 and the `## Removes` row. Step 4 at `skills/implement/framing.md:72-75` asks, for a symptom the issue reports, a bug's failure among them, what produces it, and cites the rule by H1. `git grep -n -F "bug's cause" HEAD -- . ':!agentory/threads'` prints only the new case's docstring, so the clause G2 names is gone from the texts. Steps 5, 6 and 7 keep their numbers. The commits `103013496` and `b6c456d56` change step 4 by whitespace alone: `git diff --word-diff=porcelain 56a2dfbe2 HEAD -- skills/implement/framing.md` prints no changed word. Executed.

What matched: *Scope* item 3 and the claim that each sentence fails its own case. The crafter claimed each sentence of `RULE_SENTENCES` fails its own case when deleted. Each pinned string occurs exactly once in the flattened rule, and each of the three strings of step 4 once in the flattened step (executed, below). So deleting the one occurrence fails the `in` assertion that holds it. The phase record also says the steps-after-step-4 case passed against the old text and shows it red by no edit. The probe below renumbered each of steps 5, 6 and 7 in a copy of the guide, and the case failed on each. So it can fail.

What matched: the *Verified by* cell of phase 1. `bin/test $(git grep -l -e framer.md -e framing.md -- tests) tests/text/test_a_fix_of_a_symptom_names_its_producer.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_docs_line_wrap.py -q` passed 459 at the target, with the one warning the phase record names at `skills/code-review/SKILL.md:397`. `uvx ruff check`, `uvx ruff format --check` and `bin/agentic layout --check` exit 0 on the case. Executed. The cell gives the run on the real path to the orchestrator. Row 1 of `gaps.md` `## Not verified` names the orchestrator and the run the cell describes, so that open row is no finding. The suite is labelled for the orchestrator in row 3, and that label is honest: the phase record ran the set alone.

What matched: the tests that read every agent definition, which the cell's grep does not list. `tests/behaviour/test_every_shipped_agent_and_document_is_measured.py`, `tests/skills/test_payload_meter.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_a_section_marked_for_one_role_reaches_only_that_role.py`, `tests/text/test_every_agent_reads_the_contract.py`, `tests/text/test_the_record_is_written_in_words.py` and `tests/behaviour/test_this_repository_passes_its_own_checks.py` passed 182. Executed.

What matched: the records a later step acts on. `routing.md`, `frame/design.md` *Scope*, the acceptance rows, *Data & interfaces*, `## Rule changes` and `## Removes`, and `frame/plan.md` *Alternatives considered*, *Phases*, *Overlap with the release*, *Operational impact* and *Judgments of the run* say nothing the target contradicts. Finding 1 is a defect of the build against H2 and not of H2's sentence. `## Removes` and *Operational impact* answer what `CONTRIBUTING.md` *What a change to a gate must carry* asks of a pull request that adds a rule: what it removes, a failure direction, a prompt budget and the platforms not tested. The pull request template asks nothing more of a rule. `frame/questions.md` holds no row. `changelog.md` states the rule and the step as the target holds them, and its headings are the `### Changed` and `### Process changes` that earlier fragments carry. Read.

Weighed, no finding: the new case pins the rule's sentences by their wording. `docs/running/what-a-script-gates.md` *The checks* says a case that pins wording goes. The round reads each pinned sentence as a fact the framer acts on, as `tests/text/test_a_frame_names_what_the_build_fills.py` pins its rule's sentences, and *Scope* item 3 asks for exactly these pins. The assertion at `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:159` pins the absence of the removed clause, which no rule of the guide forbids. By the same row of *The checks*, once a shipped release has removed that clause, the assertion is one the settle may take out. S11 states the fact, so it stays for this release.

## Not judged

| What | Location | Who answers |
|---|---|---|
| A framer acting on the rule on the real path: S2 and S3 in a frame drawn from a fixture issue | `frame/plan.md` *Phases*, row 1, *Verified by*; `gaps.md` `## Not verified`, row 1 | the orchestrator |
| Whether the rule would have caught the two frames the issue reports from another repository | `frame/design.md` `## Removes` | the repository's owner |
| The suite, the repository-wide lint and the typecheck at HEAD | `gaps.md` `## Not verified`, row 3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `WT=<worktree> <worktree>/.venv/bin/python -m pytest -q -p no:cacheprovider <scratch>/test_tmp_round1.py --rootdir=<scratch> -c /dev/null`, which loads the new case, points its `FRAMING` at a copy of the guide with step 5, 6 or 7 renumbered, and expects `test_the_steps_after_step_4_keep_their_numbers` to fail, then green on an unchanged copy | 4 passed: the case failed on each renumbering and passed on the unchanged copy |
| `<worktree>/.venv/bin/python -c` that loads the new case and prints how often each string of `RULE_SENTENCES` occurs in `_rule()`, and each of `CITATION`, `what produces it` and `a bug's failure among them` in `_step_4()` | every count is 1 |
