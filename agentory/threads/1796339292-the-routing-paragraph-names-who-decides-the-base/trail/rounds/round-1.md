# Review round 1: 1796339292-the-routing-paragraph-names-who-decides-the-base

```iadd
target: 4d7fd4a1e against origin/release/next
```

The round reviewed the whole branch against `origin/release/next` at `f8d890656`, its merge base: the routing commit `8531f383c`, the frame commits `66e6e4765` and `00f8bcc34`, the build commit `a81a8411d` and the phase record commit `4d7fd4a1e`. It worked in a `git clone --no-local` of the worktree checked out at `4d7fd4a1e`. No earlier round exists, so the round carried no fact and re-established every one. It read the work item's records whole at the target: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. No `pr.md` stands yet, and none is owed before the rounds end. No `agentory/parity.json` is declared. Issue #1685 was read with `gh issue view 1685`.

The code diff is `skills/implement/orchestration.md`: the opening sentence of the paragraph in *Orchestrator: how the work is routed* (lines 592 to 594) and the citation of it in step 1 of *Orchestrator: the order inside a ticket* (lines 22 to 26).

## Findings

### 1. The new opening sentence makes the release branch the source of the base, which a repository that keeps no release branch lacks, and restates the default the chosen row says it does not restate

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:592-594`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/frame/design.md:20`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/changelog.md:3`
evidence: executed `git grep -n -F 'release branch the repository keeps'` at `4d7fd4a1e`, which printed `skills/implement/orchestration.md:593`, `frame/design.md:20` and `changelog.md:3`; read `skills/implement/orchestration.md:592-614`, `skills/implement/routing-question.md:126-130`, `README.md:157-160`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/frame/plan.md:13`
```

Why it matters: the sentence now reads "The orchestrator decides which branch the pull request lands on, from the release branch the repository keeps, and puts no question about it to the person." Scenario S1 of `frame/design.md` is a session that reads this sentence alone. The sentence tells that session that the base comes from a release branch the repository keeps. The plugin runs in repositories that keep none: `skills/implement/routing-question.md:126-130` puts question 3 "only where the request's pull requests go into a branch other than the repository's default branch" and says "Where they go into the default branch, it is not put", and `README.md:157-158` opens "Where the request's pull requests go into a release branch rather than `main`". In such a repository the sentence names a source that does not exist. An orchestrator that acts on it looks for a release branch to base on, and the sentence gives it no branch to take where it finds none. Before this change the opening sentence named no source at all, so this reading is new with the diff.

The phrase also goes against the plan's own fixed decision. The `chosen` row of `frame/plan.md` *Alternatives considered* (line 13) says "the later sentences already state the default and when `main` is taken, so the sentence adds the actor and nothing the paragraph states again". The phrase "from the release branch the repository keeps" states the default a second time: lines 611 and 612 of the same paragraph say "The release branch is the default." *Scope* item 1 of `frame/design.md` (line 20) asks for the phrase, so the build kept the *Scope* item and the frame contradicts its own `chosen` row. The fix that keeps the `chosen` row drops the phrase. The actor and the refusal to ask, which are what #1685 and S1 ask for, stay.

Issue #1685's *Done when* line reads "from the release branch the work item stands in". With the phrase dropped, the paragraph still gives the release branch as the default at lines 611 and 612, so a repository that keeps one bases there as the line asks. Dropping the phrase does not settle what a repository that keeps no release branch bases on: that sentence presupposes a release branch as well. That sentence stood before the diff and is outside *Scope*, so this finding does not ask the fix pass to change it, and `## Not judged` holds it.

The search above prints three statements of the phrase. It is a sample under contract rules 12 and 19, since a statement in other words escapes it. The snippet covers `skills/implement/orchestration.md:592-594`. The fix pass owes the same change at `changelog.md:3`, where "from the release branch the repository keeps" goes. *Scope* item 1 at `frame/design.md:20` is the framer's to fold, by the same cut.

```markdown
**The orchestrator decides which branch the pull request lands on, and
puts no question about it to the person.** A pull request into the release
branch is not a release: its
```

```iadd
verdict: fixed 9c0cb1e72
answer: The session, which drew this frame, folded *Scope* item 1 of `frame/design.md` by the same cut in 95a535ee0, and 9c0cb1e72 applies the snippet to `skills/implement/orchestration.md` and drops the phrase from `changelog.md:3`. `git grep -n -F 'release branch the repository keeps'`, run again at 9c0cb1e72 outside `trail/rounds/`, prints nothing; inside, it prints this record's own finding alone. `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` prints line 23, the citation, and line 592, the paragraph, so S2 holds. The round's *Not judged* row on a repository that keeps no release branch stands outside this item's *Scope* and stood before the diff; it goes to `gaps.md` `## Not done` with its answerer. Closing read: `bin/agentic range --from 4d7fd4a1e --fix-pass --out <scratchpad>/1796339292-the-routing-paragraph-names-who-decides-the-base/fix-1.txt agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base` wrote 145 lines, the hunks of `changelog.md`, `frame/design.md`, `trail/rounds/round-1.md` and `skills/implement/orchestration.md`, then `gaps.md` and `changelog.md` whole; read whole, HEAD contradicts none of them. Narrow set at 9c0cb1e72: `uv run --no-project tests/run_tests.py tests/text -q` 391 passed.
```

## Confirmations

What matched: *Scope* item 2 and S2. `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md`, run at `4d7fd4a1e`, printed line 23, the citation in step 1, and line 592, the paragraph's opening. The citation's words "**The orchestrator decides which branch the pull request lands on**" are the paragraph's opening words. The phase record's claim that the citation's verb moved ("which it decides as the paragraph … states") holds at `skills/implement/orchestration.md:22-26`: step 1's subject is the orchestrator, so "it" names the party the paragraph names. Executed.

What matched: *Scope* item 1, as to the actor and the question. The new opening sentence at `skills/implement/orchestration.md:592-594` names the orchestrator and says it puts no question about the base to the person. That agrees with G1, which this round re-read: the paragraph's later sentences give the choice of `main` to the orchestrator (`skills/implement/orchestration.md:611-615`). It also agrees with G2: no question of `skills/implement/routing-question.md` asks the base. Question 1 asks the mode, question 2 the boxes and question 3 the merge (`skills/implement/routing-question.md:57-149`). Read.

What matched: the `## Removes` row. The removed sentence "Which branch the pull request lands on is decided with the routing question." is gone from the tree outside the records. `git grep -n -i -e 'decided with the routing' -e 'which branch the pull request lands on'` at `4d7fd4a1e` printed the two new lines of `skills/implement/orchestration.md` and three lines of other work items' records, `agentory/threads/1795849898-body-decision-with-its-question/frame/plan.md:60` and `agentory/threads/1796312030-the-implement-skill-audited/frame/design.md:64` and `:85`. Those records were written before this branch and cite the paragraph by its old opening words. Each is a record of a released work item, its frame dated to the commit its framer read, and the settle removes it, so none is a statement this diff owed a change. No case under `tests/` or `evals/` held the old words at the base or holds them at the target. Executed.

What matched: the class of contract rule 12, which the prompt asked of this round. The class is a sentence of text the plugin ships that leads a session to put the base to the person. The method is a search on the fact's words: every line under `skills`, `agents`, `templates`, `docs`, `hooks`, `lib`, `bin`, `.github`, `README.md`, `README.ko.md` and `CONTRIBUTING.md`, the `*.py` files among them, that sets `base` or `branch` within 80 characters of `ask`, `question`, `batch` or `person`, with `rebase`, `database`, `codebase` and the merge of the base filtered out, plus every line naming the release branch outside `docs/releasing`, and the Korean README searched for `브랜치` or `베이스` beside `묻`, `질문`, `정하` or `고르`. Each printed line was read. None states that the base is asked. The lines that tie a branch to a question are question 3's condition (`skills/implement/routing-question.md:126-130`, `README.md:157-160`), which puts the merge question by where the pull requests go and does not ask where they go, the release milestone question (`skills/implement/orchestration.md:425-437`, `docs/releasing/issues-and-milestones.md:84-92`), which asks the release's number, and `.github/PULL_REQUEST_TEMPLATE.md` and `CONTRIBUTING.md:5-16`, which tell an outside contributor the base to set and ask nothing. The list is a sample, since a statement of the fact in other words escapes the search. The part it did not reach is the prose of the shipped texts that names neither `base` nor `branch` near a question word. Executed.

What matched: the `## Not verified` row of `gaps.md`. The broad gate is labelled as not run, with the orchestrator as its answerer, and the phase record names only the narrow run, `uv run --no-project tests/run_tests.py tests/text tests/skills -q`, as executed. The label is honest. The round did not re-run the narrow suites: the diff changes no code and no case, and the frame rejected a text case with its grounds (`frame/plan.md:14`). Read.

What matched: `frame/plan.md` *Overlap with the release*. Its claim that none of the release's other items changes `skills/implement/orchestration.md` holds for the branches that stand. `git diff --name-only origin/release/next...<branch>` for the #1822, #1730, #1804 and #1816 branches printed no `skills/implement/orchestration.md`. No branch for #1598 stands. Executed.

What matched: *Operational impact* reads "None", and the change is to no gate under `lib/` or `.github/workflows/`, which is where `.github/PULL_REQUEST_TEMPLATE.md` and `CONTRIBUTING.md` *What a change to a gate must carry* ask a pull request for its failure direction and its prompt budget. The change adds no question for a person. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Where the pull request of a repository that keeps no release branch lands. "The release branch is the default." presupposes a release branch, and the paragraph gives such a repository no base. The sentence stood before this diff, and *Scope*'s *Out* keeps the paragraph's later sentences out of the work. Whether it is a separate issue is a judgment the round cannot make for the run | `skills/implement/orchestration.md:611-612` | the orchestrator |
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check | the tree at `4d7fd4a1e` | the orchestrator, before the inspector |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `4d7fd4a1e` | exit 0; lines 23 and 592 |
| `git grep -n -i -e 'decided with the routing' -e 'which branch the pull request lands on'` at `4d7fd4a1e` and at `f8d890656` | at the target, the two new lines of `skills/implement/orchestration.md` and three lines of earlier work items' records; at the base, the same records and the old lines 23, 24 and 592 |
| `git grep -n -F 'release branch the repository keeps'` at `4d7fd4a1e` | `skills/implement/orchestration.md:593`, `frame/design.md:20`, `changelog.md:3` |
| `git diff --name-only origin/release/next...<branch>` for the #1822, #1730, #1804 and #1816 branches | no branch changes `skills/implement/orchestration.md` |
