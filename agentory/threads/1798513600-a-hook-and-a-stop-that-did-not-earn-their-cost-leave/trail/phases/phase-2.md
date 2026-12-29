# Phase 2: 1798513600-a-hook-and-a-stop-that-did-not-earn-their-cost-leave

## What this phase found

### Departures, gaps and choices

- **Two pins the frame's `## Removes` does not list.** The search of R2 prints neither line. `tests/text/test_a_later_round_resumes_its_agent.py` held the sentence of `skills/code-review/orchestration.md` that resumed a fix pass after a fold, and the assertion went with that sentence. `tests/text/test_a_moved_rule_leaves_its_definition.py` held the removed fold paragraph's citation of `agents/framer.md` *A removal is named once, at the frame*, and that assertion went too. Judged against `frame/design.md` *Scope* item 4.
- **`## Rule changes` row 2.** `docs/running/the-agent-set.md` now states the decision in one added sentence, "A fix that needs a new part is no such case by itself.", and `test_a_gap_and_a_handover_the_build_could_not_keep_are_written_into_the_frame` holds it.
- **The second bold sentence of `skills/code-review/orchestration.md`** opens "On the crafter's hand-back, and at the end of its own pass", as R2 asks of it.
- **The section order of `skills/implement/fix-pass.md`.** The case on the class section now holds it between the reading of a paste-ready fix and the narrow set. Its assertion that the class paragraph cites the removed stop is gone.

The new assertion and the changed order, seen red with the two documents as phase 1 and the frame's correction left them:

```
bin/agentic red --from 72e64fa1f --tests "bin/test tests/text/test_the_rules_have_one_owner.py tests/text/test_review_axes.py -q -p no:xdist -k 'gap_and_a_handover or owes_the_class'" docs/running/the-agent-set.md skills/implement/fix-pass.md
agentic red: red (exit 1 with the paths as 72e64fa1f holds them, exit 0 at HEAD ad3cadb4c; 0 of 2 paths did not stand at 72e64fa1f, and 0 files of HEAD's were taken out; 0.7s)
```

The change is rule text and the pins on it, so it adds no unit and touches no call that `agentic mutate` could break.

### The search for each fact the change removed or changed

The facts: the wait and its fold are gone, a coordinate names a unit of code only in a `## Removes` row, the sentence on searching the work item's directory is gone, the hook is gone, and the answered rows left the follow-up list. The list is a sample.

```
git grep -n -i -E 'waits? for (the|a) fold|unit a fix needs|needs a unit|unit (that )?(the|no) frame|open for (the|a) fold|UNIT_STOP|defines a unit|what a unit is' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'PostToolUse|edit-leaves-copies|edit_leaves_copies' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -F -e 'searches the work item' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -F -e 'two places' -- . ':!agentory/threads' ':!docs/experiments'
git grep -l -i -F -e 'for the fold' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -E '#(1612|1613|1614|1615|1623|1632|1633|1659|1631|1751|1786|1787)' -- . ':!agentory/threads' ':!docs/experiments' ':!tests'
git grep -n -i -E 'fix pass.*(wait|stop)|(wait|stop)s?.*fix pass' -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'
```

The first and second commands print nothing.

- `tests/text/test_the_rules_have_one_owner.py` (searches the work item): the comment is on the paragraph opening **A commit that changes a statement reaches every statement of the fact**, which stands.
- The files `two places` prints: each counts places other than the two a coordinate named a unit in, such as the two records roots.
- `tests/text/test_a_document_has_room_for_the_next_fold.py` (for the fold): the fold of a settle into a policy document.
- `docs/checks/the-pull-request-check.md`, `docs/running/the-agent-set.md` and `lib/stale_copies.py` (the issue numbers): each states where a rule or a mechanism came from, and none names a row of `agentory/follow-up.md` as holding the question.
- `docs/running/what-a-script-gates.md`, `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`, `skills/code-review/the-rounds.md`, `skills/implement/fix-pass.md` and `skills/implement/orchestration.md` (fix pass with wait or stop): each states a stop or a wait other than one for a part the frame does not name, such as the stop at a chain's third finding.

Cases that drive another program: none
