# Review round 2: 1796263783-the-settle-reads-earlier-roots-and-squash-routes

```iadd
target: 342591a38, fixes d6828c098..342591a38
```

This round verifies round 1's fix pass. The range is `d6828c098..342591a38`, holding no merge of the base. It holds the orchestrator's record commits `4ed6ee9a9`, `3009391fb` and `dacbfe286`, the fix pass's `46ea79385` and `45e5bbc03`, and the fold `342591a38`. The round read the code and test hunks of the range line by line. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md` whole at `342591a38`, and the range's hunks of both phase records. The probes ran in a `git clone --no-local` of this repository at `342591a38` in the round's scratch directory.

Carried from round 1 and not re-derived, since no check of theirs failed and the range does not touch them: where the listing, the range and `removing_commits` live, H1's composition, and the real-path runs of both phases. Every verdict below is this round's own.

## Findings

### 1. Neither half of the work item id shape is held by a case, so a reader that drops the dash or the digits passes every case

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_no_item_commits.py:128-141`, `tests/skills/test_settle.py:1969-1983`, `skills/settle/scripts/no_item_commits.py:48`, `skills/settle/scripts/settle.py:1263-1265`
evidence: executed `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q` with `[0-9][^/]*` in both regexes (234 passed) and with `[^/]*-[^/]+` in both (234 passed); executed `bin/test tests/skills/test_tmp_id_shape.py -q` under each of the two mutants and at the target (see *Probes*); read `frame/design.md:68`, `frame/plan.md:38`
regression: round-1#1
recurs: round-1#1
```

Why it matters: *Scope* item 1 of `frame/design.md:68` states the shape the fix put into both readers: "one or more digits, a dash, then one or more characters other than `/`". *Alternatives considered* row 22 chooses it for both readers. The fix pass added one refusal for each reader, and each uses the name `pool`. `pool` has neither digits nor a dash, so dropping either half of the shape still refuses it. The round ran both mutants over the two test files:

- With `[0-9][^/]*` in place of `[0-9]+-[^/]+` in `ITEM_FILE_RE` and in `removed_plan_re`, the dash is gone: 234 passed. Under that reader a project's own `docs/threads/2024/notes.md` reads as a work item's file.
- With `[^/]*-[^/]+`, the digits are gone: 234 passed. Under that reader a project's own `src/threads/thread-pool/worker.c` reads as a work item's file.

So a later edit that loosens either half brings back round 1's finding 1 for those names, and no case fails.

The unit is `removed_plan_re` in `skills/settle/scripts/settle.py`, which round 1's finding 1 also named (`settle.py:1262` at `d6828c098`), and `ITEM_FILE_RE`, which `adds_an_item_file` and `first_adding` in `no_item_commits.py` read. The frame says `<id>` is a work item's directory name, digits, a dash, then a slug (*Scope* item 1, row 22). The fix put that shape into both regexes. It pinned only a name that misses both halves, and the defect came from there. Claimed in the close block's `answer:`: "each narrowing is held by the refusals named". The two mutant runs above contradict that.

The fix pass also owes the docstring of the `test_settle.py` case, which names `pool` alone.

```python
# tests/skills/test_no_item_commits.py, the refusals of Test_adds_an_item_file
            "src/threads/pool/worker.c",
            "src/threads/2024/notes.md",
            "src/threads/thread-pool/worker.c",

# tests/skills/test_settle.py, Test_report
    @pytest.mark.parametrize("name", ["pool", "2024", "thread-pool"])
    def test_a_projects_own_threads_directory_is_no_removed_work_item(
        self, shared_repo, name
    ):
        """#1732 round 1, finding 1, and round 2, finding 1. A deleted
        `src/threads/<name>/frame/plan.md` whose NAME has no digits and no
        dash, digits and no dash, or a dash and no leading digits, is a
        project's file and no work item's plan: `removing_commits` and
        `deleted_plans` list none of it, so it opens no range. Seen red with
        each half of the id shape taken out of `removed_plan_re`."""
        plan = judgments_plan([("2026-10-01", "x", "y", "z")])
        committed(
            shared_repo,
            ("add the dir (#1)", {f"src/threads/{name}/frame/plan.md": plan}, None),
            ("drop the dir (#2)", {f"src/threads/{name}": None}, None),
        )
        assert settle.removing_commits(shared_repo, "main", set()) == []
        assert settle.deleted_plans(shared_repo, "main", set()) == []
```

Each new parameter is shown red against one mutant: `2024` against `[0-9][^/]*`, and `thread-pool` against `[^/]*-[^/]+`. The probe in *Probes* showed this for both readers.

```iadd
verdict: fixed f023bcc71
answer: Applied the paste-ready cases as written: the refusals `src/threads/2024/notes.md` and `src/threads/thread-pool/worker.c` in `Test_adds_an_item_file`, and the `name` parameters `pool`, `2024` and `thread-pool` of the `test_settle.py` case, whose docstring now names the three shapes. Each was shown red against its mutant with both regexes changed together (executed: `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q`): with `[0-9][^/]*` for `[0-9]+-[^/]+`, 2 failed, 236 passed, the failing lines being the `src/threads/2024/notes.md` refusal and the `[2024]` parameter; with `[^/]*-[^/]+`, 2 failed, 236 passed, the failing lines being the `src/threads/thread-pool/worker.c` refusal and the `[thread-pool]` parameter; at HEAD, 238 passed. Both mutants were put back with `git checkout` of `skills/` before the commit, and `uvx ruff check` and `uvx ruff format --check` over the two test files are clean. No mutation run of `agentic mutate` was made, and no mutant survives that the two hand-made ones above name. Each regex has its one case per half, so the `adding_plans` reader that shares `removed_plan_re` is held by the same `[2024]` and `[thread-pool]` parameters only through `deleted_plans`; no case reads `adding_plans` with those names.
```

### 2. The Windows leg the fix pass left `unverified` stands in `## Not done`, so `agentic unverified` counts no open item for it

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes/gaps.md:15`, `agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes/gaps.md:3-8`
evidence: executed `bin/agentic unverified agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes/gaps.md` (2 open, 0 closed, neither the Windows leg); read `gaps.md:15`, `skills/implement/SKILL.md` *4. The closing memo — only what the diff cannot show*
regression: round-1
```

Why it matters: `skills/implement/SKILL.md` *4. The closing memo* puts what was not verified in `## Not verified`, with who has to answer it. That table is read by a machine, so an item outside it reads as nothing open. The last bullet of `## Not done` ends: "The Windows leg itself was not run: `unverified`, the orchestrator answers it from the next `tests` run." `agentic unverified` reads two open rows at the target, and the Windows leg is neither. `agentic pr-body` copies the table, so the pull request body would not name the Windows leg either. When the orchestrator closes the two rows, the check reads zero open, though the record's own sentence says one item waits. The frame's *Verified by* cells name no Windows run. The fix pass made the case skip on Windows and wrote the leg's state as prose in `## Not done`, and the defect came from there. Round 1's fix pass named no finding for the Windows fix, so the `regression:` line names the round.

```markdown
## Not verified

| Item | Who must answer |
|---|---|
| ... the two rows as they stand ... |
| The Windows leg of `tests/skills/test_no_item_commits.py::Test_log_of::test_refuses_a_path_that_opens_like_a_commit_header`, which round 1's fix pass made skip where the machine cannot hold the path | the orchestrator, from the next `tests` run |
```

The bullet of `## Not done` keeps its account of the fix and drops its last sentence. The orchestrator then closes the row from run 47024428478, which it reads for `gaps.md`.

```iadd
verdict: fixed f023bcc71
location: `agentory/threads/1796263783-the-settle-reads-earlier-roots-and-squash-routes/gaps.md`
answer: The Windows leg is a row of `## Not verified`, open, with the orchestrator as who answers it from the next `tests` run, and the last sentence of the `## Not done` bullet that said so is removed. `bin/agentic unverified` over `gaps.md` now prints 3 open, 0 closed, the new row among them. I read the `## Not done` bullets against HEAD as well: the bullet on the mutants named `[^/]*` for `[^/]+` in `ITEM_FILE_RE`, which at HEAD has two such places, so it now says the first one, the records root's name; the slug's `[^/]+` is no equivalent mutant and is not claimed as one. The account of the closing read is in the hand-back.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the code of the close holds. `ITEM_FILE_RE` at `skills/settle/scripts/no_item_commits.py:48` and `removed_plan_re` at `skills/settle/scripts/settle.py:1263-1265` both hold `<id>` to `[0-9]+-[^/]+`, and both are read with `fullmatch`. The round re-ran the close's `executed` claim: with both regexes put back to `[^/]+`, the three new cases failed and 231 passed, and at the target 234 passed. The close's listing of the class holds. `git grep` on `WORK_ITEMS` over `skills` and `lib` at the target prints no other reader of a history path with a free first directory. `CITATION_RE` already holds `\d{6,}`, and the other readers resolve under a marked root's own `threads/`. Finding 1 above is the one part of the close that does not hold, its claim that the refusals hold each narrowing.

What matched: the fold `342591a38` against the code. *Scope* item 1, the out-of-scope item on `src/threads/1-x/`, row S18, and *Alternatives considered* rows 1 and 22 to 24 state what the two regexes do. The probe `test_tmp_id_shape.py` showed at the target that `src/threads/1-x/f.md` and `src/threads/1-x/frame/plan.md` read as a work item's, and that a top-level `threads/1-x/` reads as neither. The existing refusal `threads/1-a/routing.md` at `tests/skills/test_no_item_commits.py:133` holds the second half. The folding framer read it the same way. Round 1's finding and its close block say a project directory named like `1-x` "under a top-level `threads/`" still matches. The match is a `threads/` inside a top-level directory. Those sentences stand in a round record's prose, which no later step acts on, and the frame a later step acts on states it rightly, so the round opens no finding on them.

What matched: S18's three clauses each have a case: the `test_settle.py` case for the deletions' side, the `pool` refusal of `Test_adds_an_item_file` for the listing, and `Test_first_adding::test_refuses_a_projects_own_threads_directory_as_the_first_item` for the range of a first settle. The new cases were read against their groups. Each holds a reader no other case of its group holds: `adds_an_item_file`, `first_adding`, and `removing_commits` with `deleted_plans`.

What matched: the skip added to `Test_log_of::test_refuses_a_path_that_opens_like_a_commit_header` catches what phase 1's `test_a_path_opening_with_the_commit_marker_is_no_commit` catches at `tests/skills/test_settle.py:1915-1928`, with the same message. On this machine the case runs and passes, inside the 234 passed. Run 47024428478 at `dacbfe286` concluded `success` on every `pytest` and `lint` job, with `release-report` skipped. The case's `SKIPPED` line with `[Errno 22] Invalid argument` stands in the log of job 143973737400, the Windows group 3 (executed: `gh run view`). Job 143973737237, which the orchestrator's prompt named, is group 1, and its log holds no line for the case.

What matched: the changelog's new sentence, that a project's own `src/threads/pool/` is neither a deleted plan nor a work item's commit, holds at the target. `uvx ruff check` and `uvx ruff format --check` over the four changed Python files exit 0. `ITEM_FILE_RE`'s line is 88 characters, the `line-length` of `ruff.toml`.

What matched: the orchestrator's record commits. `3009391fb` replaces the machine's home paths and an Owlery `<commit>:<path>` cite in `frame/design.md`, `frame/plan.md` and both phase records. It changes no fact a later step acts on. The *Judgments of the run* row of `342591a38` names the fold, its grounds and the paragraph it was judged against.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over HEAD: the full suite, the repository-wide lint and the format check. The suite is `unverified` in this round. | `agentory/config.json` `Broad gate` | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The rows of `gaps.md` `## Not verified`, and the Windows leg of finding 2, against run 47024428478 | `gaps.md` | the orchestrator |

When both findings are closed, the orchestrator's runs on the real path come due, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_no_item_commits.py tests/skills/test_settle.py -q`, in the clone at `342591a38` | 234 passed |
| the same, with both regexes put back to `[^/]+` | 3 failed, 231 passed: the `src/threads/pool/worker.c` refusal, `Test_first_adding::test_refuses_a_projects_own_threads_directory_as_the_first_item`, and `Test_report::test_a_projects_own_threads_directory_is_no_removed_work_item` |
| the same, with `[0-9][^/]*` in both regexes | 234 passed |
| the same, with `[^/]*-[^/]+` in both regexes | 234 passed |
| `bin/test tests/skills/test_tmp_id_shape.py -q`, with `[^/]*-[^/]+` in both regexes | 2 failed, 5 passed: `thread-pool` is read as a work item by both readers |
| the same, with `[0-9][^/]*` in both regexes | 2 failed, 5 passed: `2024` is read as a work item by both readers |
| the same, at the target | 7 passed: `2024` and `thread-pool` are refused by both readers, a top-level `threads/1-x/` is no work item, and `src/threads/1-x/` is one |
| `bin/agentic unverified` over the work item's `gaps.md` | exit 0, 2 open, 0 closed |
