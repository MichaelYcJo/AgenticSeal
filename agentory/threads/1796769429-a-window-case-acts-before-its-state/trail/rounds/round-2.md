# Review round 2: 1796769429-a-window-case-acts-before-its-state

```iadd
target: 0f0ae8f91, fixes d444fe807..0f0ae8f91
```

This round verifies the fix pass of round 1. The range `d444fe807..0f0ae8f91` holds three commits. `daeb047f8` changes `skills/code-review/when-a-case-acts.md` and `tests/text/test_a_moved_rule_leaves_its_definition.py`. `f624585f5` rewrites one row of `gaps.md`. `0f0ae8f91` commits round 1's record with its two close blocks. The range holds no merge of the base. The round stayed inside that diff for the code. It read the records a later step acts on at `0f0ae8f91`, each to its end: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md` and `changelog.md`.

Carried, not re-established: round 1's coordinates for H1, S1, S2, S5 and S6, the two definitions' step 4 sentences, and the operation of `## Rule changes`. The fix diff touches none of them, so no verdict on them is re-derived here. Round 1's `evidence: executed` lines were run again at the target, and they are in `## Probes`.

## Findings

None.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the close claimed that the first reading now names the issue's "still" instance and that a case pins it. `skills/code-review/when-a-case-acts.md:27-30` now reads "A press on a control before the program drew it, enabled it and let it stand still, a keystroke before the editor measured its lines, an act before a chain of earlier acts came to rest". So the issue's "an element drawn, enabled and still; a chain rested" stands whole, as S3 promises. The class of the finding is each instance the issue's first *Done when* item names, so the round checked every one of them against the file. The first reading has drawn, enabled, still and a chain rested. The second has a deadline shorter than the harness's bound and a span of time, at `:33-38`. The third has git, a file and a socket, at `:39-41`. None is missing. The old wording "drew or enabled" stands nowhere outside round 1's record, so no other statement of the instance was left behind (executed, `git grep` in `## Probes`). `tests/text/test_a_moved_rule_leaves_its_definition.py:1094-1097` asserts "enabled it and let it stand still" in the file. That phrase stands in no other assertion of the case, so taking it out of the file fails this assertion alone. The close's mutant ("enabled it and let it") reads red by that. Read for the red, executed for the pass.

```iadd
confirms: round-1#2
```
What holds: the close claimed that the third reading now gives its reason for failing on a slower machine. `skills/code-review/when-a-case-acts.md:42-44` reads "On a fast machine the program has finished before the case reads, so the read finds the result. On a slower one the read lands while the program is still mid-act." The class of the finding is a reason for each reading, as *Scope* item 1 and S4 promise. The first reading gives its reason at `:31-32` ("one step behind"), the second at `:36-38` ("On a slower one the state arrives after the deadline"), and the third now at `:42-44`. All three readings carry one. The new sentences agree with the class paragraph at `:17-21`: the program is ahead of the case on the agents' machine, and the case gets ahead of the program on a slower runner. The sentence that follows, on a read between the program's own two steps, still stands at `:44-46`, so the fix took nothing out of the reading. `tests/text/test_a_moved_rule_leaves_its_definition.py:1098-1100` asserts "the read lands while the program is still mid-act". The finding said no case was owed for this, and the assertion holds a fact S4 states, so it is no case without a fact. Read, and executed for the pass.

What matched: the fix did not break the checks that read the file. The paste check, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, passes, so the new wording shares no run of words with either definition. The S6 case passes, so neither definition states a reading. The ruff check and the format check of the changed test file exit 0. Executed.

What matched: the `gaps.md` row that `f624585f5` rewrites, at `gaps.md:9`. Its old sentence "no round has read the file" was false after round 1, and the fix pass replaced it rather than writing a second sentence beside it. The new row says that round 1 read the file and that its two findings are fixed in `daeb047f8`, and it names the proofer of the verifying round and the inspector as who answers. This round has now read the fix. The row stays open for the inspector, who reads the file against the issue's second *Done when* item, and that is what its reader acts on. No row of `## Not verified` left without the word `closed`. Read.

What matched: the records a later step acts on, read at the target. Nothing in the fix diff contradicts a sentence of `frame/design.md` *Scope*, S1 to S6, H1, `## Rule changes` or `## Removes`. Nothing contradicts `frame/plan.md` *Phases*, *Operational impact* or *Judgments of the run*, the rows of `frame/questions.md`, or `changelog.md`. The changelog describes the three forms without listing the first form's instances, so the restored "still" leaves it true. Read.

What matched: the long line the fix pass left. `skills/code-review/when-a-case-acts.md:30` runs to 94 characters, and every other line of the file wraps at 76 or fewer (executed, `awk` in `## Probes`). No check reads the file's line width: it is not on the list of `tests/behaviour/test_docs_line_wrap.py` (`frame/design.md` G8, A16), and `agentory/config.json` declares no `File length` key. A model reads the paragraph the same way either way, so the line changes nothing a reader does and is no finding. Whoever next edits the reading can rewrap it there.

The round leaves nothing open. What comes due next is the orchestrator's runs on the real path and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at the target: the full suite, the repository-wide lint and the typecheck. Contract rule 2 keeps it from this round, and `gaps.md` labels it unverified, which is honest: the fix pass ran `tests/text` and `tests/behaviour` and the ruff checks of the changed test file, not the whole suite | `agentory/threads/1796769429-a-window-case-acts-before-its-state/gaps.md:7` | the orchestrator |
| Whether the whole file reads as guidance with its reason and names no list of the calls a harness spells a wait or a press with. This round read the fixed lines for it, and found that the fix adds no such call. The whole-file reading against the issue's second *Done when* item stays the inspector's, as the row names | `agentory/threads/1796769429-a-window-case-acts-before-its-state/gaps.md:9` | the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_the_record_is_written_in_words.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q` | 109 passed, 1 warning, exit 0. The warning names `skills/code-review/SKILL.md:397`, a file the diff does not touch |
| `uvx ruff check tests/text/test_a_moved_rule_leaves_its_definition.py` and `uvx ruff format --check` on the same file | exit 0 and exit 0 |
| `git grep -n -w -F still -- skills/code-review/when-a-case-acts.md agents/proofer.md agents/inspector.md`, round 1's search for finding 1 | `when-a-case-acts.md:28` (the restored instance), `when-a-case-acts.md:44` (the new third reading's reason), and `agents/proofer.md:172`, outside step 4 |
| `git grep -n -i -E "slower\|one step behind\|fast machine" -- skills/code-review/when-a-case-acts.md`, round 1's search for finding 2 with "fast machine" added | `:17`, `:19`, `:32`, `:36`, `:42`, `:43`; the third reading now prints at `:42-43` |
| `git grep -n -F 'drew or enabled' -- ':!agentory/threads/1796769429-a-window-case-acts-before-its-state/trail'` | no line, exit 1 |
| `awk 'length>76{print FNR": "length}' skills/code-review/when-a-case-acts.md` | `30: 94`, and no other line |
