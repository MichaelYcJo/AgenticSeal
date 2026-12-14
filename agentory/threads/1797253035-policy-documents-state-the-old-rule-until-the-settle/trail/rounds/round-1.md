# Review round 1: 1797253035-policy-documents-state-the-old-rule-until-the-settle

```iadd
target: ebdbc9432 against 99a5f12ed
```

This is the first round of the work item, so no fact is carried from an earlier round. Every run below was made in a `git clone --no-local` of the branch's worktree at `ebdbc9432`, written `<scratch>/clone`, where `<scratch>` is the proofer's scratch directory of contract rule 17, outside the repository. The issue was read with `gh issue view 1970 --json body,comments`, its body and the orchestrator's post of *The reading of Asked 1*.

One assertion of a new case pins nothing: `tests/skills/test_settle.py:4773` asserts that `skills/settle/draft.md` does not hold `No guard stops that`, and `skills/settle/draft.md:50` still holds `no guard stops that` in lower case, so the assertion passes against either text. The case's other assertions hold rows A9 and A11.

The chain check over the branch's worktree printed one notice at a line of the design, and it gives no finding: `frame/design.md:170  a test pins text this operation takes out of docs/checks/the-pull-request-check.md: tests/skills/test_session_cost.py:6210 holds "has no pull request", and the to does not`. The literal at `tests/skills/test_session_cost.py:6210` is a parameter of the session-cost command's own message for a branch with no pull request. It does not read `docs/checks/the-pull-request-check.md`, so the operation breaks nothing there.

## Findings

### 1. `agentic rules --check` excuses a check line in a section that a pending `remove` takes out, and tells the builder the settle removes it, which the new rule gives to the build

```iadd
severity: should
kind: unforeseen defect
location: `skills/settle/scripts/rules.py:42-52`, `skills/settle/scripts/rules.py:371-394`, `skills/settle/scripts/rule_changes.py:625-629`, `skills/settle/rule-changes.md:146-152`, `skills/implement/SKILL.md:62`, `tests/skills/test_rules.py:603-631`
evidence: executed `bin/test tests/skills/test_rules.py -q` in `<scratch>/clone`, whose case `test_a_refusal_in_a_section_a_pending_remove_takes_out_is_excused_and_named` asserts exit 0 and the line `agentic rules: excused: docs/a.md:6: The heading: tests/test_gone.py does not exist; agentory/threads/1-a/ removes this section at the settle`; executed `git grep -n "\.pending(\|removed_by" -- tests lib skills .github`; read `skills/implement/SKILL.md:62`, `skills/settle/scripts/rules.py:42-52`, `skills/settle/rule-changes.md:146-152`
```

Why it matters: after this change, `skills/implement/SKILL.md:62` has the build of a work item whose subject is the code write each operation of its design into the policy root in its own pull request. A `remove` is one of those operations. Once the build writes a `remove` with no `from`, its section is gone, and the excuse in `rules.py#unresolved` has nothing to excuse. So the excuse now fires in two cases. The first is a design built before this rule, which `frame/design.md` G10 keeps it for. The second is a build that left its own `remove` unwritten. In the second case `agentic rules --check` exits 0, and its line says `<work item> removes this section at the settle`. A builder who reads that line takes an unfinished build as finished.

The frame keeps the excuse in *Scope* (out of scope), in `## Removes` and in G10's fourth bullet. Its ground is that the excuse "stays true of a design of G9 until its settle". That ground covers the first case, and the message speaks to both. The same docstring also says, at `rules.py:49-50`, that a pending `change` "excuses nothing, so the test the line names stays until the settle". Under the new rule the build changes that line in the work item's own pull request.

Nothing else in the rule closes the second case. `skills/implement/SKILL.md:62` says "The build is not finished while an operation's `to` does not stand there". A `remove` has no `to`, so no sentence says that a build with an unwritten `remove` is not finished. The round and the inspector read the diff against the operations (row A1), but the suite reports nothing for that case.

The class is the readers of the pending designs, listed by the `git grep` above. They are `rules.py#unresolved` and the `excuser` of `tests/behaviour/test_a_cited_section_stands_in_its_file.py:222`. The second excuses a citation that a pending `change` corrects. It prints no reason, so it tells no one anything wrong, but it also hides an unwritten `change` from the suite. The fix pass weighs whether that case needs its own guard. The snippet below does not reach it.

The message, its docstrings and the case that pins it, with the rule sentence the excuse leans on:

```python
# skills/settle/scripts/rules.py, in `unresolved`
                excused.append(
                    f"{failure}; {item} removes this section, by its build, or "
                    "at the settle where no build wrote the remove"
                )
```

```text
skills/settle/scripts/rules.py, module docstring, lines 42-52:
`agentic rules --check` excuses one shape of a pending rule change: a refused
line inside a section that an unsettled design's `remove` with no `from`
takes out is printed as `agentic rules: excused: path:line: heading: why;
<work item> removes this section, by its build, or at the settle where no
build wrote the remove`, and is no refusal. [...] A pending `change`, or a
`remove` with a `from`, whose `from` holds the line excuses nothing, so the
line is refused until its operation is written.

skills/settle/scripts/rules.py, `unresolved` docstring, line 373: the same
words after `; <work item> removes this section`.

skills/settle/scripts/rule_changes.py, `removed_by` docstring, line 628:
That section leaves with the operation: the build writes it, or the settle
where no build wrote it.

skills/settle/rule-changes.md:146-152:
A refused line inside a section that a pending `remove` with no `from` takes
out is printed as excused, with the work item that removes it, and is no
refusal: the work item's build removes the section in its own pull request,
and the settle removes it where no build wrote the `remove`.

skills/implement/SKILL.md:62, after "The build is not finished while an
operation's `to` does not stand there":
, nor while the text or the section a `remove` takes out still stands there

tests/skills/test_rules.py:617-620, the expected line:
"not exist; agentory/threads/1-a/ removes this section, by its build, or at "
"the settle where no build wrote the remove\n"
```

```iadd
verdict: fixed 235777b3a
answer: Read the paste-ready fix against the code and applied it in my own wording where it spoke of a build that left its remove unwritten: the excuse line of `rules.py` now reads `removes this section, by its build or, where no build wrote the remove, at the settle`, in the message, the module docstring, the `unresolved` docstring and the case that pins it (`tests/skills/test_rules.py`, seen red against the old `rules.py` with `agentic red`, and the mutant that changes the message's `by its build` is red); the `removed_by` docstring, `skills/settle/rule-changes.md` and the pending-`change` sentence of the `rules.py` docstring say the same, and `skills/implement/SKILL.md` *Document layout* adds that the build is not finished while the text or the section a `remove` takes out still stands there, pinned by `test_the_build_writes_its_operations_into_the_policy_root` (seen red against the old row). The readers of pending designs, listed by the finding's `git grep` run again at HEAD, are `rules.py` lines 388 and 393 (fixed), the definition in `rule_changes.py` (docstring fixed), the `excuser` and the pending read of `tests/behaviour/test_a_cited_section_stands_in_its_file.py` and `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_this_repository_passes_its_own_checks.py`, and `settle.py#removed_by` and `tests/skills/test_stamp.py#pending`, which read removed plans and the stamp and not designs. Judgment on the `excuser` class: it is left as it is. It prints no reason, so it tells no one a wrong reason, and a guard that fails where a pending operation is unwritten is the check D6 of `frame/plan.md` rejects for every operation's `to`; the round and the inspector read the diff against the operations (row A1), which is what holds a build that left its own operation unwritten, judged against `frame/plan.md` *Alternatives considered* D6 and `skills/core/SKILL.md` *The first value*.
```

### 2. The notice of pins names no pin in a section that a built `remove` took out, and names that section as not read instead

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/chain_check.py:1513-1528`, `skills/code-review/scripts/chain_check.py:1531-1565`, `skills/code-review/scripts/chain_check.py:1607-1638`, `tests/skills/test_chain_check.py`
evidence: executed `bin/test tests/skills/test_tmp_proofer_1970.py -q -p no:xdist -s` in `<scratch>/clone`, a probe whose `## Probes` row gives what it planted and printed; read `skills/code-review/scripts/chain_check.py:1513-1528`, `docs/checks/the-pull-request-check.md:212-230`, `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/frame/plan.md:29`
```

Why it matters: `docs/checks/the-pull-request-check.md:212-230`, which this build rewrote, keeps the notice of pins for one reason. A pin in a test file outside the builder's narrow run otherwise meets the suite first at the broad run, after the rounds. The same paragraph says a pin is read in "the section a `remove` with no `from` takes out". `frame/plan.md` row D9 chooses to keep the notice because it reads "the design at the frame's commit, before the build writes the operation".

`_section_text` (`chain_check.py:1513-1528`) does not read the design's commit. It reads the section from the working tree of the commit the check runs on, and that commit comes after the build. Under the new rule the build has already taken that section out. The probe planted a test literal that pinned the section's wording and a policy document whose build had removed the section. The check named no pin. It printed one notice: "not read: the section `A section` of `docs/policy.md` that this `remove` takes out could not be read (no heading `A section`), so no pin in it is named". So for each `remove` with no `from` that a build writes correctly, the notice never names the pin it is kept for, and it adds a `not read` line to every such pull request. A `change` and a `remove` with a `from` take their text from the design's `from` and keep working.

The fix reads the section where the branch was cut when the working tree no longer holds it. The base is `main`'s `args.baseline`, which `merge_base` already resolves.

```python
def _section_text(rules, root, op, fork=None):
    """`(text, None)` for the section OP takes out, as its document in the
    working tree at ROOT holds it, or, where the build has taken it out
    there, as FORK, the merge base, holds it (`rule_changes.py#section_lines`);
    `(None, why)` where neither holds it once or the document cannot be
    opened or decoded."""
    try:
        with open(os.path.join(root, *op.file.split("/")), encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        text = None
    except (OSError, UnicodeDecodeError) as exc:
        return None, type(exc).__name__
    span, why = rules.section_lines(text, op.section)
    if span is None and fork:
        # Precondition: FORK is a commit `merge_base(root, args.baseline)`
        # gave; `git` returns None for a path that commit does not hold.
        before = git(root, "show", f"{fork}:{op.file}")
        span_before, _ = rules.section_lines(before, op.section)
        if span_before:
            text, span = before, span_before
    if span is None:
        return None, why
    return "\n".join(BLOCKS.gfm_lines(text)[span[0] - 1 : span[1]]), None
```

`pins_and_copies_in`, `rule_changes_read` and `rule_changes_of` each take `fork` and pass it on, and `main` passes `merge_base(root, args.baseline)` at its two calls (`chain_check.py:2746`, `:2779`). The case goes in `tests/skills/test_chain_check.py` `Test_pins_and_copies_in`. It is the probe's tree, with the section committed at the fork and removed after it, and it asserts the pin notice at the operation's line. It is seen red against the code as it stands. The sentence of `frame/plan.md` row D9 is a nit below.

```iadd
verdict: fixed 701839c21
answer: Applied as the correction row at `84d43e565` and the paste-ready fix give it: `_section_text` reads the section from the working tree and, where the build already took it out there, from the merge base, `pins_and_copies_in`, `rule_changes_read` and `rule_changes_of` take `fork`, and `main` passes `fork` at its two calls (the judged items and the edited designs). No unit is added: `fork` is a parameter of existing functions, and `main` already held `fork`. The sentence of `docs/checks/the-pull-request-check.md` on what a pin is now says where the section is read, and the changelog fragment names the fix. Cases in `tests/skills/test_chain_check.py`, `Test_pins_and_copies_in`: `test_names_a_pin_in_a_section_the_build_already_took_out` through `rule_changes_read`, and `test_the_check_reads_the_merge_base_for_a_section_the_build_took_out` through `main` for the judged item and for an edited design. Seen red with `agentic red --from ebdbc9432` over `chain_check.py` (both cases fail against the old code). `agentic mutate` over `chain_check.py` made 7 mutants and 7 were red: `if span is None and fork:` and `if span_before:` replaced by `if False:`, the `git show` of the fork replaced by `None`, `fork` dropped from `pins_and_copies_in`'s call, from `rule_changes_read`'s call, and from each of `main`'s two calls; the first batch left the second call of `main` surviving, and the case through an edited design closed it. The frame row of the nit stands as the correction row, so I changed no frame line.
location: `docs/checks/the-pull-request-check.md`
```

### 3. The proofer's definition says a named pin of a fact is no finding because the settle repoints it, which the policy now gives to the build

```iadd
severity: should
kind: unforeseen defect
location: `agents/proofer.md:80-85`
evidence: executed `git grep -n -F "settle repoints"` and `git grep -n -i -E "repoint|after the settle"` over the tree at `ebdbc9432` outside `agentory/threads`; read `agents/proofer.md:80-85`, `docs/checks/the-pull-request-check.md:225-227`
```

Why it matters: at step 7 of its *Order of work*, `agents/proofer.md:80-85` tells the proofer how to weigh each notice of a pin or a copy. It says that "a `to` that repeats a passage another file keeps after the settle" is a finding, and that "a named pin of a fact a reader acts on is no finding, since the settle repoints it". This build rewrote `docs/checks/the-pull-request-check.md:225-227` to say that the build repoints a pin of a fact and that a copy is one "once the operation is written".

The notice names only a test literal that the `from` holds and the `to` does not, read from the tests at the commit under review (`rule_changes.py#pins`). So at review a named pin of a fact is one that the build wrote the operation over and did not repoint. A proofer that acts on the definition writes no finding for it. The test then fails first at the orchestrator's broad run, after the rounds, which is the cost the notice exists to avoid.

The phase record says otherwise. `trail/phases/phase-2.md` *What this phase found* claims for row D12 that the search "found no place beyond *Scope* items 1 to 4 and `## Rule changes` that states the settle as the writer of a `to`". `agents/proofer.md:83-84` states the settle as the one that acts on the pin and on the copy, and the search did not print it. `frame/design.md` G10 names `agents/proofer.md` *Rules* as holding, and this sentence stands under *Order of work*.

The two searches above are a sample, since the fact has no one spelling. Each line they printed outside test docstrings and `docs/experiments/` was read. This sentence is the only one that names the settle as the party that acts on a pin or a copy.

```text
agents/proofer.md, step 7, lines 80-85:
   a copy is yours to weigh. A named pin that holds a rule's wording, by
   `docs/running/what-a-script-gates.md` *The checks*, is a finding, and so is a
   `to` that repeats a passage another file keeps once the operation is
   written. A named pin of a fact a reader acts on is a finding too: the
   build writes the operation in its own pull request and repoints the pin
   there. A finding you take from such a notice quotes the notice. Those
```

```iadd
verdict: fixed 235777b3a
answer: Applied as the paste-ready fix gives it to `agents/proofer.md` step 7: a copy is a finding once the operation is written, and a named pin of a fact is a finding too, the build repointing it in its own pull request. `test_the_proofer_weighs_a_named_pin_of_a_fact_as_the_builds` in `tests/text/test_settle_reads_before_it_removes.py` pins both sentences, seen red against the old definition with `agentic red --from ebdbc9432` over `agents/proofer.md` and the two other texts of that run. Run again after the last fix commit, `git grep -n -F "settle repoints"` prints the quoted `from` of operation `frame/design.md:190`, the round record, and the case's own absence assertion, and `git grep -n -i -E "repoint|after the settle"` outside `agentory/threads`, `tests` and `docs/experiments` prints `agents/proofer.md:85`, `docs/checks/the-pull-request-check.md:227` and three lines about the settle's removal of a directory (`docs/checks/the-unverified-record.md:9`, `docs/forms/the-inspection.md:122`, `skills/verify/scripts/unverified_check.py:219`), which stand because they name another act. The sentence of `trail/phases/phase-2.md` that says the search for row D12 found no place beyond *Scope* items 1 to 4 was false of its own commit, since this sentence of the proofer's stood outside it; I leave the record as it is and name it for the orchestrator's repair.
location: `tests/text/test_settle_reads_before_it_removes.py`
```

### 4. Step 4 of the settle gives two contrary instructions for a section where the code has moved past the latest decision

```iadd
severity: should
kind: unforeseen defect
location: `skills/settle/SKILL.md:236-243`
evidence: read `skills/settle/SKILL.md:236-243`, `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/frame/design.md:134`; executed `git grep -n -F "write what the code does" -- tests skills docs`
```

Why it matters: the rewritten step says "where an operation was not written, as in a design built before builds wrote them, or the code has moved past the decision, write the section as the latest decision states it". The next clause then says "where the code has moved past that decision, write what the code does". A settling session that meets a section the code has moved past is told both to write the latest decision and to write what the code does. Before this change the step gave one instruction for that case, what the code does, and `docs/checks/the-fold.md` *The fold, and what tells it from a deletion* still says "the section states what the code does".

Row A6 of `frame/design.md` has the session write the section in both cases and does not say what to write. The fix below keeps row A6 and every sentence `tests/text/test_settle_reads_before_it_removes.py` pins in the step. The `git grep` found no case that pins the clause the fix removes.

```text
skills/settle/SKILL.md, step 4, lines 236-243:
   a person names* says. A work item's build writes its design's operations
   into the section in its own pull request, so the section is read before
   it is written: where it states the group's latest decision as the code
   bears it out, leave it as it stands; where an operation was not written,
   as in a design built before builds wrote them, write the section as the
   latest decision states it, in the settling session's own words; where
   the code has moved past that decision, write what the code does. A short
```

```iadd
verdict: fixed 235777b3a
answer: Applied as the paste-ready fix gives it to step 4 of `skills/settle/SKILL.md`: the first clause now covers the operation not written, and the code having moved past the decision has its one instruction, `write what the code does`. `test_step_4_reads_each_section_before_it_writes_it` pins the removal of the contrary clause and keeps the sentence, seen red against the old step with `agentic red --from ebdbc9432` and failing on that assertion's own line. `git grep -n -F "write what the code does" -- tests skills docs` prints `skills/settle/SKILL.md:242` and the pin. Read of the range, after the last fix commit `f4012a0f3`: `bin/agentic range agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle --from ebdbc9432 --out <scratch>/range.txt` printed `wrote: <scratch>/range.txt, 1148 lines`, five hunks cut at the bound, and the four frame records not printed whole; I read the file to its last line, the hunks and `gaps.md` and `changelog.md` whole. The read shows no statement HEAD contradicts in a file I write: the changelog fragment and the closing memo hold at HEAD. The other places that state each reworded rule, a sample by `git grep -F` on `removes this section`, `settle repoints`, `write what the code does` and `.pending(|removed_by`, are listed in the answers above, and the part the sample did not reach is the spellings those words do not carry. Not finished: the `trail/phases/phase-2.md` sentence named under finding 3.
location: `tests/text/test_settle_reads_before_it_removes.py`
```

## Confirmations

What matched: the change does what the issue asks. The orchestrator's comment on #1970 holds the reading of *Asked* 1, which is the first *Done when* item. The design *Asked* 2 chooses, the build writing the edits with the change, is built. `skills/implement/SKILL.md:62` states it. `agentic settle --draft` leaves an operation the root holds. This work's own 13 operations stand in `docs/`: executed `bin/agentic settle --released-at HEAD` in `<scratch>/clone`, exit 0, and each line of this design, `frame/design.md:152` to `:207`, ends `from not found, to found`.

What matched: what worked before still works. A design whose operations no build wrote is drafted as before. `skills/settle/scripts/settle.py#reading` gives no `to` entry for a `remove`, so a `remove` is applied as before. The dry run's `facts` now calls the same `reading`. Executed: `bin/test tests/skills/test_settle.py tests/text/test_settle_reads_before_it_removes.py -q`, 234 passed, and `bin/test tests/skills/test_chain_check.py tests/skills/test_rules.py tests/skills/test_rule_changes.py -q`, 560 passed. Read: the plugin ships no reader of the draft's count line, since `git grep -n "already written"` outside the work item prints only the settle's own texts.

What matched: the diff touches no seam that a break would test. It splits no module, and it removes, moves or narrows no existing case. The pinned count line and the pinned heading of `GROUPS_HEADING` were rewritten to the new text. Commit `6599bf4c` removes an assertion from a case that `7b77b057` on this branch added. The new draft cases each hold a row of A7 to A11 that no other case holds, and `agentic layout --pairs` names no pair under `tests/skills/test_settle.py`.

What matched: the suite's label is honest. `gaps.md` `## Not verified` names the orchestrator for the broad run at the tip of each phase and makes no claim that the suite passed.

## Nits

| What differs | Location |
|---|---|
| Row D9 keeps the notice of pins because it reads "the design at the frame's commit, before the build writes the operation". `chain_check.py:1513-1528` reads the section a `remove` takes out from the working tree of the commit the check runs on, which is after the build. Finding 2 rests on that difference | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/frame/plan.md` *Alternatives considered* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad run (the full suite, the repository-wide lint and the typecheck) at the tip; this round ran the narrow modules alone | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/gaps.md` `## Not verified` | the orchestrator |
| The rule's first application by a builder, which only a later work item's build under the release that carries this work takes | `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/gaps.md` `## Not verified` | the builder of that work item, and its round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_settle.py tests/text/test_settle_reads_before_it_removes.py -q` in `<scratch>/clone` | exit 0, 234 passed |
| `bin/test tests/skills/test_chain_check.py tests/skills/test_rules.py tests/skills/test_rule_changes.py -q` in `<scratch>/clone` | exit 0, 560 passed |
| `bin/test tests/skills/test_tmp_proofer_1970.py -q -p no:xdist -s` in `<scratch>/clone`: the fixture `branch` of `tests/skills/test_chain_check.py`, with `tests/test_pinning.py` holding `PINNING`, `docs/policy.md` holding only `## Another`, and a design whose one operation is `remove` of `docs/policy.md` section `A section`, read through `planted` | 1 passed: no notice naming `tests/test_pinning.py`, and one notice at the design's line 7, "not read: the section `A section` of `docs/policy.md` that this `remove` takes out could not be read (no heading `A section`), so no pin in it is named" |
| `bin/agentic settle --released-at HEAD` in `<scratch>/clone` | exit 0; the 13 lines of this design each end `from not found, to found` |
| `bin/agentic rules --check` in `<scratch>/clone` | exit 0; `all 210 check lines in 74 rule files hold`, no line excused |
| `bin/agentic layout --pairs` in `<scratch>/clone` | exit 0; no pair names `tests/skills/test_settle.py` or `tests/text/test_settle_reads_before_it_removes.py` |
