# Review round 2: 1797303090-the-gate-fails-on-format-after-a-hand-back

```iadd
target: 3190c53c, fixes 7d72c1a6..3190c53c
```

This is a verifying round. It read the record of round 1 first. Stage 1 then read issue #1981, the fix range `7d72c1a6..3190c53c` outside the records, and the texts the range points a builder to. The range holds the fix commit `b8f777ae` and two commits, `44746928` and `2699ca75`, that only rewrap lines of `templates/setup/config.md` *Fast checks*; their diffs move line breaks and change no word. Stage 2 then read the correction rows of `frame/plan.md` *Judgments of the run*, the frame, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`. One correction row stands, dated 2026-12-15, and it answers round 1 finding 2.

Facts carried from round 1 and not re-established here: no script reads the `Fast checks` key, and `lib/config.py` keeps no list of allowed keys. Round 1's probes of `bin/agentic layout --check tests` and `bin/agentic rules --check` also stand, because the fix range changes no test file's layout and no `check:` line. Every verdict below was reached at this round's target.

## Findings

### 1. The repair sentence of the verify skill sends a builder in any repository to this repository's `CONTRIBUTING.md` *The test layout*

```iadd
severity: must
kind: unforeseen defect
location: `skills/verify/SKILL.md:231-232`, `tests/text/test_broad_gate_rule.py:482`
evidence: executed `git grep -l 'CONTRIBUTING\|CLAUDE\.md' -- agents templates 'skills/**/*.md'` at `3190c53c`, `7d72c1a6` and `ead72190`; read `docs/layout/the-record-layout.md:229`, `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/frame/design.md:60`
regression: round-1#1
```

Why it matters: the unit is the repair sentence of `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, which the fix commit `b8f777ae` rewrote. The sentence now tells the builder to move the cases of a refused test class "as `CONTRIBUTING.md` *The test layout* asks". `docs/layout/the-record-layout.md:229` states the rule this breaks: shipped text an agent reads points only at documents the plugin ships. No skill document may name this repository's `CONTRIBUTING.md`. An agent reads a bare file name as a file of the repository it works in. So in a user's repository the citation names that repository's own guide, which has no section *The test layout*. The same paragraph of that document names the listing command and gives the reading to the proofer at stage 1. The command printed `skills/verify/SKILL.md` at the target and printed nothing at `7d72c1a6` or at the base, so the fix commit brought the citation in. Acceptance row A3 of `frame/design.md` says the builder "moves the cases as `CONTRIBUTING.md` *The test layout* asks", a sentence about this repository's builder; the fix copied that citation into a skill the plugin ships to every repository, and the defect came from that copy. The pin at `tests/text/test_broad_gate_rule.py:482` holds the citation, so the next edit that drops it fails the case. `git grep -n -F` on the citation's words over `agents`, `templates`, `skills`, `docs` and `tests`, with the shipped scripts left out, printed no other shipped text. It also printed `docs/releasing/release-checklist.md:225`, a document for a person of this repository, which may cite the guide. The search is a sample: a pointer to the guide in other words escapes it. The skill already calls the guide "the repository's contribution guide" at `skills/verify/SKILL.md:297`, and the fix below uses that phrase.

```markdown
the builder repairs the path, with the repository's formatter for a format
failure and by hand for a test class the layout check refuses, moving its
cases where the repository's contribution guide puts them. It commits the
repair as a new commit, runs the test files the repair changed under their
suite, and runs the command again until it exits 0. A
```

```python
        # tests/text/test_broad_gate_rule.py:482, in place of the citation's pin
        "moving its cases where the repository's contribution guide puts them",
```

```iadd
verdict: fixed 64a4ed5c
answer: Took the paste-ready text: the repair sentence of `skills/verify/SKILL.md` now says the builder moves the cases "where the repository's contribution guide puts them", and the pin at `tests/text/test_broad_gate_rule.py` holds that phrase in place of the citation. The rule's listing command, `git grep -l 'CONTRIBUTING\|CLAUDE\.md' -- agents templates 'skills/**/*.md'`, run after the fix commit at `64a4ed5c`, prints nothing (exit 1). Shown red with `agentic mutate`: the phrase replaced by "cases." in the skill fails the case at the new pin. The narrow set, the two test files, passed (39).
```

### 2. The template's *Fast checks* states the builder's handling of a chained value's unreached checks, a fact the verify skill already holds and the template's own pointer gives to the skill

```iadd
severity: should
kind: unforeseen defect
location: `templates/setup/config.md:539-541`, `tests/text/test_the_settings_have_a_front_door.py:143`
evidence: executed `git grep -n -e "runs none after" -e "each of the rest on its own" -- skills/verify/SKILL.md templates/setup/config.md tests/text` at `3190c53c`; read `templates/setup/config.md:560-564`
regression: round-1#2
```

Why it matters: the unit is the sentence that `b8f777ae` added to `templates/setup/config.md` *Fast checks*: "Where a value chains its checks with `&&` and one fails on a path the work item's branch did not change, the shell runs none after it, so the builder runs each of the rest on its own." The correction row of `frame/plan.md` *Judgments of the run* decides what the builder does: it runs each unreached check on its own and acts on each as H3 states. The row names no file for that decision. The fix wrote it twice, once in `skills/verify/SKILL.md:237-241` and once in the template, and the close of round 1 finding 2 says so. Each statement has its own pin, `tests/text/test_broad_gate_rule.py:485-486` and `tests/text/test_the_settings_have_a_front_door.py:143`. `skills/core/SKILL.md` *The rule a mechanism is kept against* says a fact has one source and every other place links to it. This is the same class of defect that round 1 finding 3 removed for the broad run's whole command. The template also contradicts itself. Its paragraph at `templates/setup/config.md:560-564` opens by saying what the builder does with the result is the verify skill's. So the next change to this handling has two sentences and two pins to find, and a search on one statement's words does not print the other, since the two are worded differently. The search above printed these two statements and their two pins, and no other. It is a sample, because a statement in other words escapes it. The fix keeps the skill's sentence and its pins as the one source and drops the template's sentence and its pin. The template's pointer paragraph already sends a reader to the skill.

```markdown
<!-- templates/setup/config.md *Fast checks*, the paragraph after the example -->
Its value is a JSON string holding one shell command line. The builder runs
the value as written, from the repository's top level, with its `Bash` tool.
The command passes at exit 0 and fails at any other code. An absent key, an
empty value and an absent `config.json` declare nothing, so the builder runs
nothing over the tree.
```

```python
# tests/text/test_the_settings_have_a_front_door.py:143: drop this fact from the tuple
        "the shell runs none after it, so the builder runs each of the rest on its own",
```

```iadd
verdict: fixed 64a4ed5c
answer: Took the paste-ready text: the template's sentence on the unreached checks of a chained value is dropped, and the skill's sentence stays as the one source with its two pins in `tests/text/test_broad_gate_rule.py`. The template's pin is dropped from `tests/text/test_the_settings_have_a_front_door.py`. No case holds the template's sentence now, by design, so no mutant of it can be red; the skill's sentence was shown red in round 1's pass and stays pinned. After the fix commit, `git grep -n -e "runs none after" -e "each of the rest on its own" -- skills/verify/SKILL.md templates/setup/config.md tests/text` prints only the skill's line and its pin.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the repair sentence at `skills/verify/SKILL.md:229-234` now sends a test class the layout check refuses to a repair by hand, which `agentic layout` needs because it has no fixing mode. The builder then runs the test files the repair changed under their suite, and only after that runs the command again. Both parts of A3 that round 1 found missing are written, and `tests/text/test_broad_gate_rule.py:481-483` pins them. The fix replaced no mechanism, fixed no race, and carries no `recurs:` line. Its `answer:` reports 0 survivors over 6 mutants of `agentic mutate`; that report is read as a claim, and each pin is a substring of the sentence it holds. The citation the same sentence brought in is finding 1. Read.

```iadd
confirms: round-1#2
```
What holds: `skills/verify/SKILL.md:236-240` has the builder run, each on its own, every check a `&&`-chained value never reached after a failure in a path the branch did not change. The builder acts on each as the paragraph states and names each run with its command and exit code. That is the correction row's answer, read against the target in place of H3's silence. `tests/text/test_broad_gate_rule.py:484-486` pins it. Followed through the paragraph, the case terminates. A check run on its own that fails in the builder's own path is repaired, and the command is run again. It fails again at the check outside the branch's paths, so the remaining checks are run on their own again. The template's restatement of the same handling is finding 2. Read.

```iadd
confirms: round-1#3
```
What holds: the fact that the broad run still runs its whole command is stated once, in `docs/running/the-broad-gate.md:47-49`, pinned at `tests/text/test_broad_gate_rule.py:507`. The template's paragraph at `templates/setup/config.md:560-564` cites that document's heading *One act, one owner, and the owner is the orchestrator*, which stands at `docs/running/the-broad-gate.md:10`. Round 1's evidence command, run again at the target, printed no other statement of this fact. It still printed statements of other facts that use the same words. Executed.

What matched: the fix range does what the issue asks of the parts it changes. A builder that meets a format or layout failure in its own path repairs it and runs the files it changed. After a failure outside its paths it still reads its own files through the unreached checks, which is the case #1981's *Done when* excludes. Read at `skills/verify/SKILL.md:229-240`.

What matched: what worked before still works. The range changes three texts and two test files. It changes no script, no key's reading and no test's layout, and the two rewrap commits change no word. Read in `git diff 7d72c1a6..3190c53c` and in `git show 44746928 2699ca75`.

What matched: the fix range touches no seam named by the seam row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It wires in no call, and it removes, moves or narrows no assertion; each pin it replaces is replaced by pins of the new sentences. So no break is owed. Read.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `uvx ruff check .`, `uvx ruff format --check .` and the full suite pass over the tree at the target. Contract rule 2 gives these to the broad gate | the target | the orchestrator, in the broad gate |
| Run (c) of phase 1's *Verified by* cell, a crafter spawned on this branch that names the run of H2 in its hand-back. Its row in `gaps.md` names the orchestrator, as the plan's cell does | `agentory/threads/1797303090-the-gate-fails-on-format-after-a-hand-back/gaps.md` | the orchestrator, on the real path |

## Probes

| Command | Result |
|---|---|
| `git grep -l 'CONTRIBUTING\|CLAUDE\.md' -- agents templates 'skills/**/*.md'`, from `<root>`, at the worktree's HEAD `3190c53c`, and with `7d72c1a6` and `ead72190` before the pathspec | `skills/verify/SKILL.md` at `3190c53c`; nothing at `7d72c1a6` or `ead72190` |
| `git grep -n -F "whole command" -- . ':!agentory/threads'`, from `<root>`, round 1 finding 3's evidence | of the fact that the broad run runs its whole command, only `tests/text/test_broad_gate_rule.py:507`, the pin of the gate document; the other lines state other facts |
| `git grep -n -e "runs none after" -e "each of the rest on its own" -- skills/verify/SKILL.md templates/setup/config.md tests/text`, from `<root>` | `skills/verify/SKILL.md:238`, `templates/setup/config.md:540-541`, `tests/text/test_broad_gate_rule.py:485`, `tests/text/test_the_settings_have_a_front_door.py:143` |
