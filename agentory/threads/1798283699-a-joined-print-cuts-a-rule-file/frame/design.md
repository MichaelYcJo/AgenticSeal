# Design: 1798283699-a-joined-print-cuts-a-rule-file

The tree as read at `ea0f5840d6c0af707d144facd63f0d168b0560e3`.

## Scope

In:

1. **The core holds the rule, once.** `skills/core/SKILL.md` *The first value: efficient development through the AICD process* gains one paragraph, directly after the one opening **A document is cut by who opens it and at which step**, that states H1. The result is rows S1 to S4.
2. **The two copies leave.** The sentence of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 1, that asks for a call of its own for each file goes, and so do the words of the opening of `skills/code-review/SKILL.md` that ask the same. When each file is opened stays stated where it stands. The result is row S5.
3. **A session whose context does not hold the core is told to print it before any supporting file.** Such a session is one into which the hook printed no core: no `agentory/` root stood when it started, the plugin was installed after it started, or its environment holds `OWLERY_CHAIN`. The skills by which a session takes up work of the process, `implement`, `code-review` and `settle`, say so in the opening of their `SKILL.md`, which the Skill tool puts whole into the context with no shell. `skills/implement/orchestration.md` says so too, since the two copies of item 2 also served a session that opens that file by its path. H2 gives the places and the order, and `frame/grounding.md` F14 says why each other skill holds none. The results are rows S6 and S8.
4. **The texts that ask for reads in one call say what they mean.** Contract rule 10 of `skills/agent-contract/SKILL.md` and the paragraph of `skills/implement/framing.md` *Rules* opening **Bound each call, not the reading.** ask that independent reads go out in one message of several calls, as H3 gives. As they stand, "one call" can be taken for one shell command that joins the files, which H1 forbids. The result is row S7.

Out:

- **A hook, a command or a setting that keeps the output from being cut.** `frame/plan.md` *Alternatives considered* A2 weighs them.
- **Any text that asks a party to read less.** H1 asks for the same text in more commands.
- **The size limit on a supporting file**, `docs/layout/the-record-layout.md` *The size a reader takes whole*, and its check. It says how long a file may be, not how files are printed.
- **Contract rules 23 and 24.** Rule 23 governs every long output and rule 24 the form of a search and a section read. Neither says whether files share a command.

### Cases left out

| The issue's words | Case left out | What the tree gives in it once the work is built | Why it is left out | What handling it would take | Decision |
|---|---|---|---|---|---|
| "which a session and an agent hold before they open the first supporting file" | A session that does not hold the core is sent straight to a file of the plugin by its path, by a text that is not the plugin's, such as the user's own instructions or a prompt. The case is the first command by which it opens one | The session can join that file with another and be shown only a preview. Where the file is one of H2's, it sends the session to the core before the next file. Where it is another file of the plugin, nothing does, until the session opens one of H2's | No text of the plugin stands in the context before that command. `frame/grounding.md` F15 shows such sessions: the user's instructions name the path of `skills/writing-style/SKILL.md` | For a session with no root or in a chain pane: a second output of the `SessionStart` hook there, with its condition, its text and its cases in `lib/core.py` and `hooks/core-start.py`, a second statement of the rule, and a cost in every session that does no work of the process. For a session older than the plugin's install, nothing: no hook of the plugin ran at its start | deferred 2026-12-26, nothing owed: only a text that is not the plugin's leads there, and no version of the plugin can put a rule before that first command without output in every session that does no work of the process. The state is as at the base, and the orchestrator wrote the exception into the issue |
| "State the rule once, where every party holds it before it opens its first file" | A session that does not hold the core and does work outside the process comes in by `writing-style`, `commit-pr-convention`, `verify`, `config` or `update`, and joins the supporting file that skill names with another rule file | The session can be shown only a preview of the joined output. Where it later takes up an issue, a review or a settle by its skill, item 3 has it open the core first | The core binds work run through the process and says that a session doing other work is not bound by it, so this session is no party. Each of these skills sends such a session to one supporting file at a step, and never to two together (`frame/grounding.md` F14) | The order of H2 in the opening of those `SKILL.md` files that send a session to a supporting file. Each session that writes a reply, a commit or a claim in a repository that did not opt in then opens the core, 8,709 bytes at the commit named above, against the decision `lib/core.py` states that such a session pays for no core | deferred 2026-12-26, nothing owed: the issue asks for every party, and the core says a session doing other work is none. Such a session is sent to one supporting file at a step, and opening the core for each reply or commit would cost more than the joined print it avoids. The orchestrator wrote the exception into the issue |
| "which a session and an agent hold before they open the first supporting file" | A session into which the hook printed no core comes in by `implement`, `code-review` or `settle`, and joins the core with the first supporting files although the opening asks for the core by itself | The session reads the core together with those files, and holds H1 from its next message on. In two of five sessions it did so, in commands of 28,369 and 28,521 bytes that were not cut. A joined print past 30,000 bytes would be cut | The opening asks and nothing enforces it | A mechanism that puts the core into the context when the skill loads, which repeats the core in each session the hook served | deferred 2026-12-26, nothing owed: no output was cut in the case, and a further wording could be told from chance only by many paid sessions. The orchestrator wrote the exception into the issue |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a session holds the rule at its start | Given a repository with an `agentory/` root and no `OWLERY_CHAIN`, when a session starts, is cleared or is compacted, then what the hook prints holds H1 | a run of the tree's `hooks/core-start.py`; a case that reads the core in the tree for each part of H1 |
| S2 an agent holds the rule before its first tool call | Given any of the four agents, when it is spawned, then the core it preloads holds H1 | `tests/text/test_every_agent_reads_the_contract.py`, which holds that each definition preloads the core, with the case of S1 |
| S3 the core is still printed | Given the changed core and a plugin root of `lib/core.py#ROOT_ROOM` characters, when the hook prints the core, then the whole output is shorter than `lib/core.py#CAP`, both for the plugin's own core and for a clone's, whose closing line also names the running plugin's root | `tests/lib/test_core.py`, its case on the harness's cap, for the plugin's own core; the builder's measure with `core.whole` and a root handed in, for a clone's |
| S4 a rule file is printed to its end | Given a session or an agent that holds the core and has several files to follow, when it opens them through the shell, then each is in a command of its own, several of which may go out in one message, and a file or a set of sections past 30,000 bytes is printed in parts to its end | the orchestrator's run on the real path in `frame/plan.md` *Phases*. The text asks and nothing enforces it: a party that joins two files all the same is shown a preview and the path of the saved output, as before the work |
| S5 one home | No other text of the plugin states that a file is printed in a call of its own | the search of `frame/plan.md` *Phases*, which prints nothing |
| S6 a session that opens the order inside a ticket without the core | Given a session whose context does not hold the core, when it has opened `skills/implement/orchestration.md`, then the text sends it to `skills/core/SKILL.md` before `skills/implement/bootstrap.md` and before `skills/implement/start-of-a-run.md` | a case that reads the order of the paths in the opening and in step 1. The words `AICD core from` and the core's path stay in step 1, which `tests/behaviour/test_chain_hooks_hardening.py` holds |
| S7 the batching rule and H1 agree | Contract rule 10 and the paragraph of `skills/implement/framing.md` on bounding ask for one message of several calls and nowhere for one call that opens several files | the second search of `frame/plan.md` *Phases*, which prints nothing |
| S8 a session that comes in by a skill without the core | Given a session into which the hook printed no core, when it takes up an issue, a review or a settle through the Skill tool, then the opening of the `SKILL.md` it receives sends it to `skills/core/SKILL.md` in a first command that opens nothing else, before any supporting file. The text asks and nothing enforces it, as in S4: a session that joins the core with its first supporting files holds H1 from its next message on (*Cases left out*). A session or an agent that already holds the core opens nothing for it | a case that reads the opening of each of the three `SKILL.md` files of H2 for the core's path before the path of the first supporting file it sends a session to; the orchestrator's second run on the real path in `frame/plan.md` *Phases* |

## User flow

The work changes no flow a user follows: it changes how a session and an agent print the files they open.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The core's rule has these parts. (a) A party that opens files through the shell prints each file whose rules it follows in a command of its own; a skill's file, a template and a policy document are among them, and so is a rule file of the session's repository or of the user; and the rule shows the two shapes of a joined print, two files given to one `cat` and two commands on one line. (b) It takes a whole file and the sections a step names alike, and shortens neither. (c) The reason: the shell shows 30,000 bytes of one command's output and saves a longer one to a file. (d) What is longer than that is printed in parts that each fit, to its end. (e) Such commands go out together in one message where none waits on another's output. The rule opens with a bold lead that says one command prints one rule file, as each rule of that section opens with one, and says nothing that asks for fewer or shorter reads | every session the hook prints the core into, and every agent, through its `skills:` list |
| H2 | A party whose context does not hold the text headed *The core* prints `skills/core/SKILL.md` in its next message, which holds that one command and nothing else, and reads the output before it opens another file, because the core says how each other file is opened. That reason stands once in each of the four files, in step 1 for (d). The places are four files. (a) The opening of `skills/implement/SKILL.md`, before its table and before it sends the orchestrator to `skills/implement/orchestration.md`. (b) The opening of `skills/code-review/SKILL.md`, before it sends a session to `skills/code-review/orchestration.md` and `skills/code-review/the-rounds.md`. (c) The opening of `skills/settle/SKILL.md`, before its first heading of the second level. (d) `skills/implement/orchestration.md`: in its opening, before it sends the orchestrator to `skills/implement/bootstrap.md`, and in step 1 of *Orchestrator: the order inside a ticket*, where the sentences on holding and opening the core stand before those on `skills/implement/start-of-a-run.md`. The condition is worded on the context holding the core and not on the hook's output alone, since an agent that opens (a) or (b) holds the core from its `skills:` list and no line of the hook; step 1, which only the orchestrator reads, keeps the hook's words `AICD core from`. No place states a part of H1 | the session that takes up an issue, a review or a settle; the crafter, the framer and the proofer, who open (a) or (b) and for whom the condition does not hold |
| H3 | In contract rule 10 and in the paragraph of `skills/implement/framing.md`, the unit that holds several independent reads is a *message*, and a *call* is one tool call. The paragraph's lead opens **Bound each message, not the reading.** and its default of about six reads is for each message. Rule 10 keeps that the cases of one test file run in one command, that the first read takes every file the spawn prompt or the handoff names, and that an edit-test loop is serial | every agent; the framer |

## Rule changes

The work changes no rule of the policy root: H1 to H3 stand in skills, and no document of `docs/` states them.

## Statements of a rewritten fact

### R1 each file is printed in a call of its own

*Scope* items 1 and 2 move this fact to the core.

```
git grep -nE 'in a call of|shell shows' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, "It prints each file in a call of its own" | `removed`, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| `skills/code-review/SKILL.md` *code-review, the issue and the code first, then the frame*, "A session orchestrating a review run opens" | `rewritten`: the words "each in a call of its own" leave, and H2 (b) enters |
| `docs/layout/the-record-layout.md` *The size a reader takes whole*, "A supporting file under `skills/`" | `stands`: it states how long a supporting file may be, and the bytes are that limit's own value |
| `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, "A supporting file under `skills/` fits what the shell shows" | `stands`: the file's size, not the command |
| `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, "The shell shows `BOUND` bytes of one command's output" | `stands`: the measured limit the check holds, unchanged |

### R2 independent reads go out in one call

*Scope* item 4 rewrites this fact.

```
git grep -nE 'in one call whatever|coordinate names in one call|Where one call can open|that one call\. An|Bound each call|Each call of the' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs*, "Open every file a coordinate names in one call" | `rewritten` |
| `skills/agent-contract/SKILL.md` *10 Batch independent reads and runs*, "Where one call can open every file the spawn prompt" | `rewritten` |
| `skills/implement/framing.md` *Rules*, "Bound each call, not the reading." | `rewritten` |
| `skills/implement/framing.md` *Rules*, "The files your spawn prompt names go out in one call" | `rewritten` |
| `skills/implement/framing.md` *Rules*, "Each call of the reading after that holds about six reads" | `rewritten` |
| `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, "for lead in (HANDLED, LATER," | `rewritten`: the lead it reads |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "Bound each call, not the reading." | `rewritten`: the lead it reads |
| `tests/text/test_the_handoff_before_round_one.py`, "rule = framer_rule(text," | `rewritten`: the lead it reads |

### R3 when a session with no core printed opens the core

*Scope* item 3 moves the act before the other files, and adds it to the openings of three skills.

```
git grep -nE 'AICD core from|holds the core|hold the core|opens .skills/core/SKILL.md|reads .skills/implement/(orchestration|bootstrap)' -- . ':!agentory/threads'
```

| Statement | The build |
|---|---|
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, "Before the first edit the orchestrator holds the core once" | `rewritten`: it moves to the front of step 1 |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, "Where no output opening `AICD core from` stands" | `rewritten`: it moves with the sentence before it |
| `skills/implement/SKILL.md` *implement, spec-driven implementation*, "The orchestrator reads `skills/implement/orchestration.md` before the first edit" | `rewritten`: the core comes first where the context does not hold it |
| `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, "The same step states how the orchestrator holds the core." | `stands`: step 1 still states it |
| `CLAUDE.md` *The core*, "A session whose context holds no output opening" | `stands`: it names no order against another file |
| `tests/behaviour/test_chain_hooks_hardening.py`, its two cases on how the orchestrator holds the core and its search of the hook's names | `stands`: they read step 1 for the hook's words and the core's path, which stay there |
| `tests/text/test_a_moved_rule_leaves_its_definition.py`, "lead = '**The orchestrator reads" | `stands`: the paragraph of `skills/implement/SKILL.md` keeps the opening words this case finds it by |
| `tests/behaviour/test_first_setup_asks_once.py`, "What holds the core's four rows in local mode" | `stands`: another fact, matched by the words alone |
| `lib/core.py`, `tests/hooks/test_core_start.py`, `tests/lib/test_core.py` and `tests/skills/test_payload_meter.py`, each line that spells `AICD core from` | `stands`: the hook's header, unchanged |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that asks for a call of its own for each of two files, with its reason | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | `skills/core/SKILL.md`, as H1 |
| The words "each in a call of its own" | `skills/code-review/SKILL.md` *code-review, the issue and the code first, then the frame* | `skills/core/SKILL.md`, as H1 |

Framed 2026-12-26 by framer, before the build.
