# Phase 1: 1797915867-the-resume-threshold-leaves

## What this phase found

The frame holds against the tree. The build made one choice the frame did not name: the paragraph opening "A fix pass also takes a fresh spawn" now opens "A fix pass takes a fresh spawn", because "also" stood on the threshold as the other case. The one sentence that cited the two paragraphs (the fold's return to a fix pass) now cites that paragraph alone, and its pin follows. The choice is judged against `skills/agent-contract/SKILL.md` rule 19.

The case `tests/text/test_the_rules_have_one_owner.py#test_the_fix_pass_reads_the_implementers_context_before_it_resumes` is renamed to `test_the_fix_pass_resumes_the_implementer_and_names_its_records`, since its name stated the removed read. The case in `tests/text/test_a_later_round_resumes_its_agent.py` named `..._and_under_which_threshold` is now `test_the_rule_names_who_is_resumed`, and `test_no_context_threshold_stands_before_a_resume` is new. The assertion that the measuring document names all three resumes left with that sentence.

Seen red, after commit 5fa27de67:

```
agentic red --from 99bd91edf --tests "bin/test tests/text/test_a_later_round_resumes_its_agent.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist" skills/code-review/orchestration.md docs/running/measuring-a-run.md
agentic red: red (exit 1 with the paths as 99bd91edf holds them, exit 0 at HEAD 5fa27de67; 0 of 2 paths did not stand at 99bd91edf, and 0 files of HEAD's were taken out; 0.9s)
```

No unit adds behaviour. The seams are the pins the change removed or moved in `tests/text/test_a_later_round_resumes_its_agent.py` (who is resumed, "no context threshold", "the word spawn") and `tests/text/test_the_rules_have_one_owner.py` (the fix pass's case). Each mutant below was run with `-x` over those two files and failed them: the read, a largest-context sentence, a threshold bullet and a reworded lead in the orchestration section; the removed gating clause and the old read sentence in the cost document.

```
agentic mutate skills/code-review/orchestration.md (four --replace pairs)
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (1.2s)
agentic mutate docs/running/measuring-a-run.md (two --replace pairs)
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

*Done when* 1: the `git grep` of the plan's *Verified by* cell printed no line at 5fa27de67 (exit 1).

Runs: at 5fa27de67 with the records uncommitted, `bin/test tests/text tests/skills tests/behaviour/test_chain_hooks_hardening.py -q` gave 4553 passed, 1 skipped, and the `Fast checks` key's command exited 0. `bin/test tests -q`, which the spawn prompt asked for and contract rules 2 and 3 withhold from this agent, was run at 5fa27de67 with the records uncommitted: 9276 passed, 29 skipped, 1 failed, the failure being the case that asks for `gaps.md` before it was written. It is not the broad run.

The account of the search for the facts the change removed or changed (the threshold's value, the read before a resume, the column it read, the "also" paragraph, the cost document's list of three resumes):

```
git grep -n -i -e '806,241' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'cost --segments' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'largest context' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'context. column' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'fix pass also takes' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'resume threshold' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e "fix pass's threshold" -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'before it resumes' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -e 'resumes the implementer' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -i -E 'threshold' -- CONTRIBUTING.md skills/verify/scripts/session_cost.py
```

- `README.md`, `README.ko.md` (`cost --segments`): the command table, which describes the command and no resume.
- `docs/running/measuring-a-run.md`, `skills/verify/scripts/session_cost.py`, `tests/skills/test_session_cost.py` (`largest context`): the measurement stays.
- `tests/text/test_a_later_round_resumes_its_agent.py`: the new case's absence assertions.
- `agents/proofer.md`, `docs/running/the-run.md`, `skills/code-review/SKILL.md`, `skills/code-review/gate-to-pull-request.md`, `skills/code-review/orchestration.md`, `skills/implement/SKILL.md`, `skills/implement/decisions-after-the-frame.md` and the tests that name the section heading or the paragraph's opening words (`resumes the implementer`): the resume stands.
- `CONTRIBUTING.md`, `skills/verify/scripts/session_cost.py` (`threshold`): the test-layout and idle-share thresholds, which are other facts.
