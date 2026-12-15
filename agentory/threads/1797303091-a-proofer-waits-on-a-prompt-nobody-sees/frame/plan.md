# Implementation Plan: a proofer waits on a prompt nobody sees (#1982)

## Technical context

The tree as read at `ead72190`.

- `skills/agent-contract/SKILL.md`, which every agent preloads. Its rules are numbered, and a new rule takes the next number (`frame/design.md` H1). Its size is `frame/design.md` G10.
- `skills/implement/framing.md` *Rules*, the paragraph **Bound each call, not the reading.**, the one text that offers a shell read of a file wherever it stands (`frame/design.md` G7).
- `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, which holds the contract's numbering and pins its copied spellings (`frame/design.md` G9).
- `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, which the operation of `frame/design.md` `## Rule changes` adds to.
- The harness behaviour the plan stands on is documented and not probed: `frame/design.md` G1 to G4.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A rule of the contract, rule 23, that keeps an agent's shell reads inside its worktree, its clone and its scratch directory, sends a long output to the scratch directory, and opens no file the harness saved a result to (`frame/design.md` H2) | An agent that does not foresee a long output still gets a saved result, and makes the call twice. An agent that ignores the rule still waits, as one that ignores any rule of the contract does | chosen: it stops the read in every permission mode, since the read never happens (`frame/design.md` G3). Every agent runs shell commands and receives saved results (`frame/design.md` G6), so the rule is the contract's |
| The rule tells the agent to open a saved result with the `Read` tool, never with a shell command, and saves the second call | In Manual mode a file-tool read outside the working directories prompts, and with `permissions.blockReadsOutsideWorkingDirectories` on the docs do not list the session's directory among the files kept readable (`frame/design.md` G3). The wait returns in those sessions | rejected |
| The rule stands in `agents/proofer.md` alone, where the stall happened | The crafter, the framer, the inspector and the tracer run the same commands and get the same saved results (`frame/design.md` G6), and wait the same way | rejected |
| Keep rule 17 as the contract's one rule on scratch and add the reads to it | Rule 17 says where what an agent makes goes and how it names it. A rule on where an agent reads gives it a second subject, and a spawn prompt that narrows rule 17 would narrow both | rejected: the premise that would keep the structure, that rule 17 already governs reads, does not hold. Its text names what an agent makes outside the tree and nothing it reads |
| Keep rule 21, which already says a command held for a person stops the run, and add the reads to it | Rule 21's subject is how a command is written so the parser reads it, and its pinned forms are syntax. A read through the `Read` tool and a saved result are no command syntax | rejected: the premise that would keep the structure, one subject per rule, holds only with a rule of its own |
| A `PreToolUse` hook on `Bash`, `Read` and `Grep` that refuses a call whose input names a path under the session's directory | The hook reads a command string for a path. A path reached through a variable, a `cd`, a glob or a substitution passes unread. The saved file's place is documented only as "the session directory" (`frame/design.md` G2), so the hook would read an undocumented place. It covers no other row of `frame/design.md` G6, and it runs on every shell call of every session that loads the plugin | rejected |
| A `PermissionRequest` hook that denies any prompt of a plugin agent where `CLAUDE_CODE_SESSION_ATTENDED` reads `0` (`frame/design.md` G11) | The docs do not say whether the hook fires for a background agent's prompt shown in the main session, or whether its payload names the agent (`frame/design.md` G4). Whether #1938's session was attended is not shown (`frame/questions.md` Q1), and in an attended session the hook would not fire, which may be the incident's case. It also takes the approval away from a person who does watch | rejected |
| A setting: `<config dir>` in `permissions.additionalDirectories`, or a larger `bashOutputMaxChars` so fewer results are saved | Both are the user's settings, and the plugin ships none of them. A directory in repository settings does not count for the block (`frame/design.md` G3). A larger inline ceiling still saves what passes it, and spends context on each long result | rejected |
| The orchestrator keeps typing "write a long output to a file in your scratch directory" into each spawn prompt, as its spawn of this framer on 2026-12-15 did | A rule kept only in whoever last wrote a spawn prompt goes missing without a trace (`docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*), and a spawn whose writer forgets the line leaves the agent to the read | rejected |
| An eval case under `evals/behaviour/` that plants a long output and grades the agent's next call | A standing case costs a model run each time the evals run. The orchestrator's run on the real path (phase 1, *Verified by*) holds the promise once for this release | rejected |
| Rule 23's title and its wording within `frame/design.md` H2 | none | left to the build: every citation names the rule by its number (H1), so no other person, program or later phase reads its title or its wording |
| Which spellings of rule 23 the `FACTS` entry pins, and the docstring's words for it | none | left to the build: the case alone reads the pin, so no other program or later phase breaks on either choice |
| Where in the paragraph **Bound each call, not the reading.** the narrowed shell form stands | none | left to the build: no reader cites the paragraph's sentences, only its opening and its `sed -n` and `rule 10` (`frame/design.md` G7) |
| Each further place outside `docs/` that offers a shell read of a file wherever it stands, or tells an agent to open a saved result, which the searches of `frame/design.md` G5 and G7 did not print | the place keeps telling an agent to make the read rule 23 forbids | left to the build: the searches are a sample, and the proofer of round 1 stands on what the build took, reading each place the build met and what it did there in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The agents' contract gains a rule that keeps each read inside the worktree, the clone and the scratch directory, sends a long output to the scratch directory, and opens no file the harness saved a result to; the framer's guide and the policy say the same. `frame/design.md` *Scope* items 1 to 4; H1, H2 | `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_the_handoff_before_round_one.py tests/text/test_every_agent_reads_the_contract.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_docs_line_wrap.py -q`, with each further case the build finds that reads `skills/agent-contract/SKILL.md`, `skills/implement/framing.md` or `docs/running/the-agent-set.md`; `bin/agentic rules --check`; `uvx ruff check tests/text/test_the_agent_contract_holds_the_universal_rules.py && uvx ruff format --check tests/text/test_the_agent_contract_holds_the_universal_rules.py`. The issue's *Done when*, that the agent's texts keep it from the read: the case of *Scope* item 3, reading the contract in the tree (`frame/design.md` S1). That the agent does not make the read: a run on the real path that spawns an agent, so the orchestrator takes it. A session whose plugin directory is a clone of the branch spawns one agent of the plugin in the background, under the same permission mode as the run, with a task whose command prints more than 30,000 characters, such as `git log -p` over the release's last ten commits. Its transcript is read for `frame/design.md` S2 and S3 | cc7acde2 |

## Overlap with the release

Read on 2026-12-15. Each branch of the release's other items stood at the release branch's tip, with no frame committed, and the spawn named each item's files.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1981 | `skills/agent-contract/SKILL.md`, where #1981 may change rule 2's sentence on what a builder runs. Where it also adds a rule, both items take number 23, and `tests/text/test_the_agent_contract_holds_the_universal_rules.py` refuses the repeat on the merged tree | #1982 | This work's diff is a new section and three sentences, likelier to clear first. A rule #1981 adds after it takes the next free number, and #1981's rounds read the merged contract anyway. Merged the other way, this work renumbers by H1 and re-points the citations of *Scope* items 2 to 4 |

#1978, #1979, #1980, #1983, #1985, #1986 and #1987 change files this work does not change, and none reads the contract's numbering, `skills/implement/framing.md` or `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, so none meets this work.

## Operational impact

- **No migration, no setting, no dependency.** An agent spawned under this release receives rule 23 through its `skills:` list. An agent spawned under an older release has no rule 23, and a spawn prompt that cites it there cites nothing (`frame/design.md` S5).
- **Failure direction.** The rule makes an agent do more, never less: a wrong application costs one call made twice, and a missed application costs the wait it was written for.
- **Prompt budget.** The change puts no question in front of a person. It removes the prompts that a shell read of a saved result, or of a plugin file outside the working directories, could raise.
- **Platforms.** The rule is text and names no platform. The run on the real path runs on macOS, so Linux and Windows go unrun.
- **What it reads.** No script reads the rule. The agent reading it judges whether an output may be long.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1982 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15, committed with this row. Asked 1 is design G1 to G4; Asked 2 is *Scope* item 1 and H2; the *Done when* instance, an agent's read of its own saved output, is scenario S3 and phase 1's run on the real path, which the orchestrator takes because it spawns an agent. `frame/questions.md` Q1 stays open on its default, the frame as written. `## Removes` holds the no-change block, so the route's one review stands. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
