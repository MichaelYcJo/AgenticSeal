# Review round 2: 1796769427-the-framer-fixes-a-symptom-without-its-source

```iadd
target: 4089b96a4, fixes b6c456d56..4089b96a4
```

This is the verifying round after round 1's fix pass. It reviewed the range `b6c456d56..4089b96a4`. The range holds the fix commit `fecafbbf7`, which changes `agents/framer.md` and `tests/text/test_a_fix_of_a_symptom_names_its_producer.py`, and the commit `4089b96a4`, which adds `trail/rounds/round-1.md` alone. The range holds no merge of the base.

Carried from round 1 as coordinates, and not re-established: where H2 stands (`frame/design.md:59`), where the rule stands in `agents/framer.md` *Rules*, and the reading of S2 to S10 against the rule's other items, which the fix diff does not touch. Re-established at the target: the rule's sentence the fix rewrote, against H2 word for word; the case's pin of it; round 1's two `git grep` commands; and the narrow set the close names.

## Findings

### 1. The case holds only the second of H2's two limits, so the first limit and the sentence's referent can be taken back with every case green

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:81-88`, `agents/framer.md:207-208`
evidence: read `agents/framer.md:204-211`, `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:81-88`, `agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source/frame/design.md:59`; executed `WT=<worktree> <worktree>/.venv/bin/python -m pytest -q -s -p no:cacheprovider <scratch>/test_tmp_round2.py --rootdir=<scratch> -c /dev/null`
reopens: round-1#1
```

Why it matters: the close of round-1#1 does not hold in full. `skills/code-review/SKILL.md` *A finding is not closed too early* says that a claim a fix writes into a document closes when a test pins the document, not when the sentence lands. The fix wrote three things into `agents/framer.md:207-211`. It wrote the first limit, "in the framer's texts". It wrote the referent, "The sentence before", in place of "This sentence". It wrote the second limit, "a rule of this file or of `skills/implement/framing.md`". The pin at `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-88` holds only the clause that carries the second limit. The answer claims that "The pin ... holds the new sentence". It holds the second half of it.

The probe in `## Probes` ran every case of the file against copies of `agents/framer.md`. In one copy the first limit was taken out. In another "This sentence" came back. In a third both changes were made. No case failed on any of the three. A control copy without the second limit failed the H2 pin, so the probe reaches the case.

The first limit is the half of round-1#1 that changes what a reader does. Without it, the sentence reads again as the plugin's one definition of "outside the repository". `CONTRIBUTING.md:506`, `docs/running/the-run.md:101` and `skills/agent-contract/SKILL.md:170` use the words in the sense of a path on disk. A later edit that shortens the sentence would bring round-1#1 back, and the suite would not see it. *Scope* item 1 promises a rule that states H2, and *Scope* item 3 has the case pin the rule. So this part of H2 is a promise that no test holds.

The statements of the fact are three: the sentence at `agents/framer.md:207-211`, H2 at `frame/design.md:59`, and the pin. Round 1's first `git grep`, re-run at the target, printed exactly these. The sentence and H2 are right as they stand. The pin is the one place to change. A search on the sentence's words is a sample under contract rules 12 and 19, since a statement in other words escapes it.

Add one entry to `RULE_SENTENCES`, after the entry `"H2 what stands outside the repository is stated here once"`. `_rule()` flattens the rule to one line, so the line break after "texts," reads as one space. Each line is under the 88 columns `pyproject.toml` gives ruff.

```python
    "H2 the sentence before is the one statement in the framer's texts": (
        "The sentence before is the one statement, in the framer's texts, of "
        "what stands outside the repository"
    ),
```

Contract rule 15 asks for the entry to be shown red with only the guard it names removed. Take ", in the framer's texts," out of `agents/framer.md:207`, and separately put "This sentence is" back for "The sentence before is". The new case fails on each, and no other case fails.

```iadd
verdict: fixed 60d791334
answer: Took the paste-ready entry as written after reading it against H2 and the rule's sentence at `agents/framer.md:207-211`: it holds "The sentence before is the one statement, in the framer's texts, of what stands outside the repository", so the referent and the first limit are pinned beside the second limit the earlier entry holds. Seen red with only the guard it names removed, by a script that wrote the file back from memory: taking ", in the framer's texts," out of `agents/framer.md` failed the new case alone, and putting "This sentence is" back for "The sentence before is" failed the new case alone. The narrow set `bin/test tests/text/test_a_fix_of_a_symptom_names_its_producer.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` passed 140 with the one known warning, and ruff check and format pass on the case. Read of the range, at 60d791334: `bin/agentic range agentory/threads/1796769427-the-framer-fixes-a-symptom-without-its-source --from 4089b96a4 --out <scratch>/fixrange2.txt --fix-pass`, 183 lines; I read the hunk of the case, the head of the round-2 hunk, and the file's section list, and did not read the rest of round 2's added text, which the proofer wrote and the pass edits nothing of; the cut hunk at the bound is the case's `RULE_SENTENCES`, whose other entries this fix did not touch. The finding's evidence names no command that lists places, so I ran round 1's `git grep -n -F -e 'one statement of what stands outside' -e 'states no second definition' -e 'cites this rule' -e "framer's texts" HEAD -- agents skills tests docs <work item>`: it prints the sentence at `agents/framer.md:207` and `:210`, the entries at `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-91`, H2 at `frame/design.md:59`, and quotes in the round records; each stands as the sentence and H2 state it. No sentence of `trail/phases/phase-1.md` states the pin's earlier shape. That grep is a sample of the sentence's words and a statement in other words escapes it. The run on the real path and the broad gate stay the orchestrator's rows in `gaps.md`.
```

## Confirmations

What matched: the fix's text against H2. `agents/framer.md:207-211` reads "The sentence before is the one statement, in the framer's texts, of what stands outside the repository: a rule of this file or of `skills/implement/framing.md` that splits on what stands outside the repository cites this rule by its opening sentence and states no second definition." H2 at `frame/design.md:59` bounds the statement to "the framer's texts" and the citing rule to "a rule of `agents/framer.md` or `skills/implement/framing.md`", which "cites the rule by H1". The sentence carries both limits. "By its opening sentence" names H1, the rule's bold lead, which is how H1 has a text cite the rule. "The sentence before" names the item's first sentence, which holds the definition "a host, a service or a platform the repository does not run". The diff of `fecafbbf7` is round 1's paste-ready fix as written. Read.

What matched: the close's claim that the second limit's pin can fail. The control copy of the probe, with "of this file or of `skills/implement/framing.md`" taken out, failed the case `H2 a later rule cites this one and states no second definition` and no other case. Executed, below.

What matched: the close's re-run of round 1's two `git grep` commands. At the target the first prints `agents/framer.md:210`, `tests/text/test_a_fix_of_a_symptom_names_its_producer.py:84-87`, H2 at `frame/design.md:59`, and lines of `trail/rounds/round-1.md`, the record that quotes the finding. The second prints the rule's own lines and the path senses round 1 named. No text of `agents/framer.md` or `skills/implement/framing.md` states a second definition. Executed.

What matched: the close's narrow set. `bin/test tests/text/test_a_fix_of_a_symptom_names_its_producer.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` passed 139 at the target, with the one warning at `skills/code-review/SKILL.md:397` that round 1 and the phase record name. So the rewrapped lines hold the 88 columns of `tests/behaviour/test_docs_line_wrap.py`. Executed.

What matched: the records a later step acts on, at the target. `changelog.md` *Process changes* says the rule "also states once what stands outside the repository". The rule states it once, in the framer's texts, so a settle that copies that row does nothing wrong by it. `frame/design.md` H2 and S4 and `gaps.md` `## Not verified` say nothing the fix contradicts. The close block of `trail/rounds/round-1.md` carries `verdict: fixed fecafbbf7`, and `fecafbbf7` touches `tests/text/test_a_fix_of_a_symptom_names_its_producer.py`, a path its finding's `location:` names. Read.

The suite is labelled `unverified` for the orchestrator in row 3 of `gaps.md` `## Not verified`, and that label is honest: the fix pass ran the narrow set alone.

## Not judged

| What | Location | Who answers |
|---|---|---|
| A framer acting on the rule on the real path: S2 and S3 in a frame drawn from a fixture issue | `frame/plan.md` *Phases*, row 1, *Verified by*; `gaps.md` `## Not verified`, row 1 | the orchestrator |
| Whether the rule would have caught the two frames the issue reports from another repository | `frame/design.md` `## Removes` | the repository's owner |
| The suite, the repository-wide lint and the typecheck at HEAD | `gaps.md` `## Not verified`, row 3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `WT=<worktree> <worktree>/.venv/bin/python -m pytest -q -s -p no:cacheprovider <scratch>/test_tmp_round2.py --rootdir=<scratch> -c /dev/null`, which loads the case, points its `FRAMER` at copies of `agents/framer.md` that take back one part of `fecafbbf7` each, and runs the lead case and every entry of `RULE_SENTENCES` against each copy | 5 passed. No case failed on the copy without ", in the framer's texts,", on the copy that reads "This sentence is" again, or on the copy with both. The control copy without "of this file or of `skills/implement/framing.md`" failed the case `H2 a later rule cites this one and states no second definition` alone. The unchanged file failed no case |
