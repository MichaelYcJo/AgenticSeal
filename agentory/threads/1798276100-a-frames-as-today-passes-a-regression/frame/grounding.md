# Grounding: a frame's "as today" passes a regression, and a left-out case is decided before the build

`<evidence>` is the directory of the kept runs of #2173, and `<item>` the work item `agentory/threads/1798228343-a-number-given-before-the-step-can-be-given-again/` in the kept clone `<evidence>/iadd1767/owlery`. `<target>` is the commit the `target:` line of its `trail/rounds/round-1.md` names, at which `<item>` was read, and `<base>` the one `<evidence>/iadd1767/base` names.

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md`, *The rule a mechanism is kept against* | No script decides whether an "as today" speaks of a failure. The evidence is a cell and a row that the next party reads. |
| `skills/core/SKILL.md`, *Each agent judges its own target, independently of the others* | The round runs the events again and does not take the frame's `at the base:` for the answer. |
| `skills/implement/orchestration.md`, *Orchestrator: the order inside a ticket*, the paragraph opening **Before the frame is committed, the orchestrator folds a decision into the issue body** | H6's exception is written into the issue's item in place. `docs/running/the-run.md` *The run* names that write as the run's own. |
| `agents/inspector.md`, *Job* and step 4 | The inspector's reference is the issue body, and it opens no frame, so a deferral reaches it there. It takes no agent's word, so *Job* has to say when the orchestrator's exception is part of an item. |
| `docs/running/the-run.md`, *The run*, the rule opening **After the batch asked before the first edit** | A default that leaves the *Done when* stops the work item, so the owner's direction on #2176 needs an exception written there. |
| `CONTRIBUTING.md`, *What a change to a gate must carry* | `frame/design.md` `## Removes` and `frame/plan.md` *Operational impact* answer it. |

## Facts

- **F1. The regression stands at the target of the measurement.** `executed`, in a scratch clone: `node scripts/test-in-electron.mjs test/test_tmp_probe-1767.test.ts` from `apps/desktop`, the file being a copy of `<evidence>/probes/probe-1767.test.ts`. At `<base>` both cases end with the milestone `release: 0.9.5`. At `<target>` both end with `release: 0.8.0`, and no read follows the close.
- **F2. What produces it.** The base renames at the read after the word and tries again at each later read. The build moved the first try to the read that passes the step, which can also close the release. In the case "at the word" the probe counted two renames at the base and one at the target.
- **F3. S11 is true of the base after other events.** The base also keeps the planned title where every try before the close failed. So "as today" can be defended by a reading of the base's code. It is false for one failure, and only the same events run at both commits show that.
- **F4. The framer had the fact in hand.** `<item>` `frame/grounding.md` says that with Owlery's merge one read can go from the step to `closed`, after which no read comes, and that this grounds S11.
- **F5. The round closed it by reading, in stage 1.** Its record lists "the rename that failed and is tried again" on the line for what worked before, after the word "Read", and its `## Probes` holds no row on it. The text it followed allows this: it says that the round "runs or reads the promise there".
- **F6. A search for the words finds mostly other sentences.** `executed`: `git show <target>:<item>/frame/design.md | grep -o -i "as today" | wc -l` prints 12. Those of S3, S5 and S7, for example, speak of no failure.
- **F7. The early number of owlery#1767 is deferrable under H6.** The base refuses the second word too, so nothing that worked is lost. The issue names no earlier build. Only an entry an earlier build left leads there.
- **F8. The folder case of owlery#1831 is not.** Its round 1 ran it at both commits: the base removed the folder and the target keeps it. The round raised it as `should` and the run deferred it to `agentory/follow-up.md`, which this work leaves as it is.
- **F9. The inspector does not read *Cases left out*.** Step 2 of `agents/inspector.md` *Order of work* names what the inspector opens, and of `frame/design.md` that is `## Removes`.
- **F10. The limits the tree holds.** `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` holds a supporting file under `skills/`, and each named part of a long `SKILL.md`, to 30,000 bytes. `executed`, bytes at the commit read: `skills/implement/framing.md` 22,511, `skills/implement/frame-reading.md` 7,743, `skills/code-review/the-rounds.md` 22,000, and *Two stages, in order* of `skills/code-review/SKILL.md` 14,113. The key `Document token ceiling` of `agentory/config.json` is 25,000 tokens for a policy document; `docs/running/the-agent-set.md` holds 31,862 bytes and `docs/running/the-run.md` 21,130. The texts of `frame/design.md` *The wording* come near none of these. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of 15 words that two files share.
- **F11. The kept run ran on `claude-opus-5-6`.** `executed`: a read of `modelUsage` in `<evidence>/iadd1767/run.json`. The measurement takes the same model.
- **F12. The builder writes `gaps.md`, and the memo does not stand when the orchestrator decides.** `agents/crafter.md` *Order of work* step 8 has the crafter begin it at the first phase's close, from `templates/records/sdd-gaps.md`, and write *Not done*. The crafter reads `frame/design.md` whole before that. Step 8 does not open the section of `skills/implement/SKILL.md` on the memo, so the template's placeholder has to name the deferred case.
- **F13. `agentic pr-body` copies *Not done* whole, as prose, inside the fold.** `SECTIONS` in `skills/code-review/scripts/pr_body.py` places it there and reads no row of it. So any text stands in it, and a reader of the pull request opens the fold to see it.
- **F14. The existing route is not taken by itself.** The memos of work items whose `### Cases left out` holds rows, such as `agentory/threads/1798208121-the-inspector-waits-for-a-run-it-does-not-need/`, read `nothing` under *Not done*.
- **F15. `skills/implement/orchestration.md` has room.** `executed`, `wc -c`: 18,712 bytes, against the 30,000 of F10.
- **F16. The framer's answer can be what makes a row decidable.** The reading proposes a case that no row holds and a row that does not say its cost, so the row or the cost the orchestrator weighs may first stand after the framer has answered.
- **F17. The run's table counts a reading by its row of four numbers.** `skills/verify/orchestration.md` *Measure the run, and feed the flow log* sums them, and prints `no reading: the session framed` where no framer drew the frame.
- **F18. A deferral can commit outside the work item's directory before the build.** Its home may be a row of `agentory/follow-up.md`, so the first commit outside `agentory/`, and not the first one outside the work item's directory, marks the build's start.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The same instruction in stronger words | The round reads the row, finds it true of some events at the base, and passes it | It failed once in this place (F3, F5). A row with two results is either there or not. |
| The frame's evidence alone, with no run by the round | The framer quotes the line that says a failed rename holds nothing of the close, and the round takes it | F3: a true line of the base does not show what one failure gives. |
| The round's run alone, with nothing asked of the frame | The regression is built and costs a fix pass | A framer that runs the events sees the moved try before the build. |
| A script or a hook that refuses a frame or a record with an "as today" and no evidence | It refuses rows that speak of no failure, and passes "stays as it was" | F6. Whether a sentence speaks of a failure is a judgment. |
| A field of the round record's `aicd` block that `chain_check.py` reads | The check cannot know that a row was owed, so a missing field reads as none owed | The same judgment, with a second reader for the form. The orchestrator reads the row instead. |
| An `agentic` command that runs a probe at two commits | Each repository's runner and dependencies differ | The proofer already has a clone and the forms of `skills/agent-contract/another-commits-code.md`. |
| Both commits for every promise a later act keeps | Each round runs new behaviour at a base that does not have it | Only a row that claims the base's result owes the base's run. |
| The deferral in the frame's cell alone, which the inspector then opens | Every inspection carries a rule for it, and an agent's word clears a *Done when* item | The inspector's reference is the issue body. The exception in the item costs the inspector one sentence of *Job* and no read. |
| An exception counted by the inspector whenever it was written | An orchestrator that a finding or a verdict has reached writes the exception afterwards, and the next inspection clears the case | The exception carries its time, and the build's first commit carries its own. |
| The inspector checking the time of a deferral in the frame's *Decision* cell | Each such inspection opens the frame and its history | The item gives the time where the inspector already reads. |
| A fresh framer's fold for a case decided as built after the framer's answer | It reads the whole frame again, at the price #2176 reports for a fold | The framer that framed holds the frame, and nothing is built yet. |
| A condition in the reading's one message, such as the cost up to which a case is built | The orchestrator weighs cost against who meets the harm, and a bound set before the row exists weighs neither | The decision comes once the row stands. |
| The framer may reject a case decided as built | The row stays `open`, and the round raises it as a `must` after the build | The owner gave the decision to the orchestrator. The framer says what the row did not, and the orchestrator decides once more. |
| The grounds of a case decided as built in the reading's row, with a row apart only where the session drew the frame | Two forms for one judgment, and a reading that proposed nothing has its row committed before the framer folds the case | F17: one row apart from the reading's serves both. |
| The deferral in the issue body alone | A row skipped by the orchestrator looks like a decided one, and the grounds stand outside the work item's records | The *Decision* cell shows `open`, and the core asks for the judgment in the records. |
| The deferral as a row of `frame/questions.md` or of *Judgments of the run* | The round has to match a row there with a row of the table, and an open row of `frame/questions.md` asks a person for an answer that nobody owes | The cell stands beside the case. A row of `frame/questions.md` would stand above the fold of the pull request body, which *Not done* does not, and that is the price of this choice. |
| An issue for each deferred case | A case that ends by itself, such as an entry an earlier version left, opens an issue nobody will act on | The cell reads `nothing owed` with the reason there, and every other case takes a home. |
| The orchestrator writes the row of *Not done* when it defers | The memo is begun by the builder, and a second party would write its prose section | F12: the builder copies the case from the frame it reads. |
| A case that comes only at an update rated `should` by the round | The case is still found after the build | The owner did not take this direction (#2176). |
| No bars, the orchestrator weighing each case | An unattended run defers the regression or the harm the issue reports | It would undo #2146. |
| Every departure from a *Done when* item left to the owner | An unattended run stops, or the case goes to the round as today | The owner decided that the orchestrator decides. Q1 of `frame/questions.md` offers a narrower form. |
| Two phases, one for each issue | Two crafters read and rewrite the same paragraphs and files | One phase, with the commits of #2177 before those of #2176. |
| One measuring run that holds both the untouched row and a deferral | A miss could come from the changed frame as well as from the text | Run 1 reads the frame the kept round read, so the two rounds compare. |
| A new test module | The rules of one table are held in two files | The existing module's subject is the case the frame leaves out and the later act. |
