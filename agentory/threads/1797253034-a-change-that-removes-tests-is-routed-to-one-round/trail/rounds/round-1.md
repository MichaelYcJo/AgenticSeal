# Review round 1: 1797253034-a-change-that-removes-tests-is-routed-to-one-round

```iadd
target: a527a0258 against release/next
```

This is a finding round over the whole build, `99a5f12ed..a527a0258`. The range holds five commits: the routing commit `b16c39a2f`, the frame at `9dfd5129`, the orchestrator's reading at `cebe8695`, the build at `321d01d2` and the phase's close at `a527a0258`. The round read issue #1969 and `routing.md` first. It then read the diff of `skills/implement/orchestration.md` and `tests/behaviour/test_waiver_decided_at_start.py`, together with the text the new paragraph calls on: the **Review** bullet and the paragraph opening **A route is raised when the work outgrows it** of *Under agentic*, the paragraph opening **A decision made after the frame is committed stands as a correction row**, `agents/inspector.md` step 4, `agents/framer.md` on `## Removes`, `templates/records/sdd-design.md` and `docs/running/the-agent-set.md` on the no-change block. Only after that did it read `frame/plan.md` (*Judgments of the run* first, which holds the spawn reading's row and no correction row), `frame/design.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each whole at the target. No earlier round exists, so nothing is carried from one. The repository declares no `agentory/parity.json`, no `Pact` key and no `File length` key. The diff adds no case that drives a window or a process it does not own. The round worked in a `git clone --no-local` of the branch's worktree at `<scratch>/clone`, where `<scratch>` is this round's scratch directory, with the worktree's `.venv` copied in as contract rule 22 states.

The crafter's account was read as claims. In `trail/phases/phase-1.md:7` the crafter claimed that adding the reading inside the paragraph opening **A route is raised when the work outgrows it** "would have broken the pinned paragraph". The round found otherwise. `tests/behaviour/test_waiver_decided_at_start.py:804-814` asserts four substrings with `in raised`, and sentences added inside the paragraph remove none of them. The departure that claim grounds changes no behaviour (nit 1 below), so the claim is reported here and grounds no finding. The `agentic mutate` claim at `trail/phases/phase-1.md:11-16` is that three mutants were red. It holds by reading: each mutant deletes a sentence that the new case asserts as a substring.

One timing gap stands in the frame and the build alike, and no reader acts wrongly on it. An orchestrator can draw the frame itself (`Planning` `the session`) and have a crafter build it, the combination the row *`crafter` building with no frame* of *Under agentic* allows. Such an orchestrator makes no "own first edit of the build", so the paragraph names no first moment for its reading (`skills/implement/orchestration.md:933-934`). The fallback sentence at `skills/implement/orchestration.md:935-936` still takes the reading before the first round, which is what the issue asks.

## Findings

### 1. A `## Removes` table that holds only a `nothing` row has the orchestrator write a route row, which S4 says it does not, and no case holds S4

```iadd
severity: should
kind: promise not shown
location: `skills/implement/orchestration.md:936-944`, `tests/behaviour/test_waiver_decided_at_start.py:835`, `agentory/threads/1797253034-a-change-that-removes-tests-is-routed-to-one-round/changelog.md:3`
evidence: executed `git grep -n -F 'no-change block' -- skills/implement/orchestration.md tests/behaviour/test_waiver_decided_at_start.py agentory/threads/1797253034-a-change-that-removes-tests-is-routed-to-one-round/changelog.md`, `git grep -n -F 'The reading leaves one row' -- skills tests`, `git grep -n -F "first cell reads \`nothing\`" -- skills tests agentory/threads/1797253034-a-change-that-removes-tests-is-routed-to-one-round`; read `agentory/threads/1797253034-a-change-that-removes-tests-is-routed-to-one-round/frame/design.md:85`, `agentory/threads/1797253034-a-change-that-removes-tests-is-routed-to-one-round/frame/design.md:33`
```

Why it matters: `frame/design.md` S4 (line 85) promises two things. Where `## Removes` holds the no-change block, no route row is written. The same holds where the section holds "only a row that names no removal, such as one whose first cell reads `nothing` as earlier frames wrote it (G4)". G4 (line 33) counts three earlier frames that wrote such a row, so framers do write that form. The paragraph at `skills/implement/orchestration.md:928-950` keeps only the first part. It sorts the rows three ways: a row that removes a test, a row that "removes something else", and the no-change block. A `| nothing |` row is none of the three. The next sentence, "The reading leaves one row of `frame/plan.md` *Judgments of the run*" (line 943), has no condition. An orchestrator acting on it writes a "kept" row for a frame that removes nothing, and the settle groups that row with the real raises (G7). The same sentence also reads against the no-change clause two lines above it, so a reader of the paragraph has two answers for a frame that removes nothing.

No case holds S4's second part. The case's one assertion on S4 is `tests/behaviour/test_waiver_decided_at_start.py:835`. The search for "first cell reads `nothing`" over `skills` and `tests` printed nothing. The changelog line (line 3) states the build's version, "other rows keep it, and the no-change block writes no row", and becomes the release note.

The three searches on the `evidence:` line printed `skills/implement/orchestration.md:939` and `:943`, `tests/behaviour/test_waiver_decided_at_start.py:835` and `changelog.md:3`, and in the frame only G4 and S4. A search on these words is a sample under contract rules 12 and 19, because a statement of the same fact in other words escapes it. The snippet below covers each place the searches printed. The new assertions owe a seen-red run, which belongs to the fix pass.

```text
skills/implement/orchestration.md, from the start of line 936 to "no second
one:" on line 944, becomes the text below; the rest of line 944, from "its
`Judgment` cell asks whether", follows it unchanged, rewrapped to the file's
width:

reading takes it before that round or before it ends the rounds. A row that
removes, moves or narrows an existing test raises the route to the review
chain with the default of three; a row that removes something else, such as a
rule sentence or a copy, keeps it. The no-change block, and a table that holds
only a row naming no removal, such as one whose first cell reads `nothing`,
raise nothing and write no row. A frame with no `## Removes` section is a gap
of the frame, as `skills/implement/SKILL.md` *The frame is judged before it is
built to* defines one, filled before the build, and the reading is taken once
the section stands. A reading of a section that names a removal leaves one row
of `frame/plan.md` *Judgments of the run*, the raise's row and no second one:
```

```python
# tests/behaviour/test_waiver_decided_at_start.py, in
# test_a_route_of_fewer_rounds_is_read_against_the_removes_before_a_round,
# in place of line 835:
    assert "The no-change block, and a table that holds" in raised
    assert "first cell reads `nothing`, raise nothing and write no row" in raised
    assert "A reading of a section that names a removal leaves one row" in raised
```

```text
changelog.md, line 3: "other rows keep it, and the no-change block writes no
row" becomes "other rows that name a removal keep it, and the no-change block
or a table holding only a row that names no removal writes no row".
```

```iadd
verdict: fixed dc366677a
answer: The paragraph now says that the no-change block, and a table holding only a row naming no removal such as one whose first cell reads `nothing`, raise nothing and write no row, and that a reading of a section that names a removal leaves the one row. The case asserts the three new phrases, and each was shown red by `agentic mutate` over `skills/implement/orchestration.md` (3 mutants, 3 red, 0 SURVIVED). The changelog line now says the same. The evidence searches were run again after the fix commit: `git grep -n -F 'The reading leaves one row' -- skills tests` prints nothing; the `no-change block` search prints the case's assertion at line 835 and the changelog line 3, both now stating the table form, and the paragraph's own line is wrapped across two lines so the search does not match it; the `first cell reads nothing` search prints the paragraph, the case's assertion, the frame's G4 and S4 and this record, which state the same fact. No other place states the unconditional row.
```

## Confirmations

What matched: the change does what #1969 asks. For an item whose *Why this way* gives one review or `straight to the PR`, the paragraph at `skills/implement/orchestration.md:928-950` has the orchestrator read `## Removes` before the first round. A row that removes, moves or narrows an existing test raises the route to the default of three. Any other row keeps the route and leaves a row of *Judgments of the run* saying why. The case `test_a_route_of_fewer_rounds_is_read_against_the_removes_before_a_round` holds it. The reading is reached at the step where owlery#1133 missed it, through the citation at `skills/implement/orchestration.md:400-403` (read).

What matched: what worked before still works. Each of the 28 test modules that read `skills/implement/orchestration.md` passed in the clone, 903 cases, the cases of the raise paragraph and of `agents/inspector.md` step 4 among them (executed, `## Probes`). The sentence the diff extends at `skills/implement/orchestration.md:400` keeps every word it held.

What matched: the diff splits no module, and it removes, moves or narrows no test. Its one changed line of `skills/implement/orchestration.md` extends a sentence, and the test file only gains lines (`git diff --stat 99a5f12ed..a527a0258`, executed). So the change touches no seam a round breaks. The new case covers a paragraph that no other case of its group reads. The test file declares no `TARGET`, so no duplicate pair applies (`grep -n '^TARGET'`, executed).

## Nits

| What differs | Location |
|---|---|
| *Scope* item 1 says the paragraph opening **A route is raised when the work outgrows it** "gains the reading", and *Scope* item 3 says the case fails where the reading "is taken out of the paragraph". The build put the reading in a paragraph of its own after that paragraph (`skills/implement/orchestration.md:928`), and the case finds it by its own opening. The citation at `:400-403` and H1's `Judged against` cell name the paragraph opening **A route is raised when the work outgrows it**. The plugin's texts already cite a paragraph by its bold opening for an unbolded paragraph that follows it: `skills/implement/fold-and-reframe.md:41-44` names the paragraph opening **A decision made after the frame is committed** (`skills/implement/orchestration.md:120`) for the list that stands in the next paragraph (`:143`, the list at `:158-163`). So no reader is sent elsewhere | `frame/design.md` *Scope* item 1 |
| The `chosen` row says "The route's reading against `## Removes` stands in the paragraph opening **A route is raised when the work outgrows it**", and the row on the pinned sentences says "A reader meets the diff's raise and the frame's raise in one paragraph". The target holds them in two adjacent paragraphs, as the nit above states | `frame/plan.md` *Alternatives considered* |
| *Scope* item 2 says the reading at the spawn cites the paragraph "and states none of its rule". The sentence at `skills/implement/orchestration.md:400-403` also states which items the reading binds, and it adds that the reading is no proposal to the framer, which no other place states | `frame/design.md` *Scope* item 2 |
| H1 says the route row is "written and committed before the first round". The paragraph says the reading leaves one row and names no moment for its commit. H1's readers, the inspector at step 4 and the settle, read the row at HEAD after the rounds | `frame/design.md` *Data & interfaces* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the lint and the typecheck of the whole repository, which the build labelled `unverified` and gave to the orchestrator in `gaps.md` `## Not verified`; the label is honest | the `Broad gate` key of `agentory/config.json` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`, in `<scratch>/clone` at `a527a0258` | 51 passed |
| `git grep -ln "implement\", \"orchestration.md\"\|implement/orchestration.md" -- tests > <scratch>/list.txt && bin/test $(cat <scratch>/list.txt) -q`, in `<scratch>/clone` at `a527a0258` | 28 modules, 903 passed |
