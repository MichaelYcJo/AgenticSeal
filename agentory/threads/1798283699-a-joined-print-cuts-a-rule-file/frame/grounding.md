# Grounding: 1798283699-a-joined-print-cuts-a-rule-file

`<scratch>` is the framer's scratch directory, `<scratchpad>/1798283699-a-joined-print-cuts-a-rule-file/frame/`.

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* | The core holds what every party acts on. H1 is such a rule, since a session and each agent open files from their first command, so it may stand there (*Scope* item 1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | One source for a fact, so the two copies go (*Scope* item 2). A script holds only what it reads exactly, which rules out a hook that parses a shell command (`frame/plan.md` A2) |
| `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* | A change to the core and to `skills/implement/orchestration.md` owes a process row in `changelog.md`, which the phase writes |

## Facts

- F1, `executed`, `python3 -B <scratch>/test_tmp_cuts.py <2026-12-25 as epoch seconds>`. The probe read the transcripts of the three Owlery runs of #2173 and those of this repository changed since 2026-12-25. It counts each shell output the harness saved to a file whose command names two or more rule files (a Markdown file under `skills/`, `agents/`, `docs/` or `templates/`, or a contribution guide) and prints. The sort is by the command's words, so some counted commands print a rule file beside code or a search, and the counts are an estimate.

  | Party | Transcripts | Cut outputs of a command naming two or more rule files | Shell commands naming a rule file | `Read` calls on a rule file |
  |---|---|---|---|---|
  | session | 7 | 15 | 383 | 2 |
  | framer | 15 | 12 | 327 | 32 |
  | crafter | 19 | 6 | 542 | 27 |
  | proofer | 13 | 7 | 182 | 31 |
  | inspector | 14 | 4 | 115 | 21 |

  **Every kind of agent meets the defect**, and each opens rule files through the shell more often than with `Read`. The framer of this frame met it too: `cat` of a template and of `CONTRIBUTING.md` in one command came back as a preview.
- F2. What produces the symptom, in the repository: the rule stands at step 1 of `skills/implement/orchestration.md` and in the opening of `skills/code-review/SKILL.md`. Both address the orchestrating session, each for two files at one step, and it reads them only after it has opened the file they stand in. The other steps that open files do not say it, and no text says it to an agent.
- F3. A second producer in the repository: contract rule 10 says "Open every file a coordinate names in one call" and "Where one call can open every file the spawn prompt or the handoff names, the first read of those files is that one call". It uses "command" beside "call", and each agent holds it before its first tool call. `cat a b c` satisfies it as written. The dropped alternative on parallel `Read` calls in `agentory/threads/1797915869-independent-reads-take-one-call/frame/grounding.md` took the rule to mean parallel calls, so its words have two readings. That it caused a given joined command was not shown.
- F4. What stands outside the repository: the limit on what the shell shows, 30,000 bytes, measured on 2026-12-25 as `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` states. A longer output comes back as a preview of about 2 KB and the path of the saved file.
- F5, `executed`, `python3 -B` calling `core.whole` of `lib/core.py` on the tree's core with a plugin root of 200 characters, `ROOT_ROOM`, and the version `0.69.10`. The plugin's own core gives 8,963 characters and a clone's 9,018, against a cap of 10,000 that the output must stay under. The room is 1,036 and 981 characters. A draft that holds each part of H1 is 441 characters, so about 540 stay. In #2134's reading of the 25 newest commits to the core before 2026-12-22, the two largest growths were 398 and 376.
- F6. A session holds the core at its start through the `SessionStart` hook, whose matcher is `startup|clear|compact`, and each definition under `agents/` lists `core` first under `skills:`. Where the output would pass the cap, the hook's line sends the session to the core's file "before anything else".
- F7. `agent-contract` is preloaded by the four agents and not by a session, which opens it at step 1 of `skills/implement/orchestration.md`, after that file. The hook's closing line reaches sessions alone.
- F8, `executed`, `wc -c`. `skills/code-review/orchestration.md` and `skills/code-review/the-rounds.md` are 16,905 and 22,477 bytes; `skills/implement/bootstrap.md` and `skills/implement/start-of-a-run.md` are 12,945 and 22,523. Either pair joined passes 30,000, so a session that does not hold the core would be cut there once the copies left, without *Scope* item 3.
- F9. Files that pass 30,000 bytes by themselves: `templates/setup/config.md`, `skills/implement/SKILL.md`, `skills/code-review/SKILL.md`, `skills/settle/SKILL.md` and several documents of `docs/`. A command of its own is not enough for those, which is why H1 has part (d).
- F10. The plugin manifest documents no field that sets an environment variable of the session (`https://code.claude.com/docs/en/plugins-reference`, read on 2026-12-26), so the plugin cannot raise `BASH_MAX_OUTPUT_LENGTH` for its users through it.
- F11. A command's result that is cut already says so to the model: it opens `<persisted-output>`, gives the size and names the saved file.
- F12. The checks that read the texts the work changes are the `Fast checks` key of `agentory/config.json`, the line-wrap case of `tests/behaviour/test_docs_line_wrap.py`, `tests/text/test_no_passage_is_pasted_into_a_second_file.py`, and the cap's case in `tests/lib/test_core.py`.
- F13, `executed`, `python3 -B <scratch>/test_tmp_skill.py`, over the 900 newest session transcripts on 2026-12-26. The Skill tool put a body of `skills/settle/SKILL.md` of 32,641 bytes into a session whole, to its last line, so the shell's limit of 30,000 bytes does not cut a `SKILL.md` there. The transcripts read hold no such call of `implement`, so that body, about 60,000 bytes, was not seen there. The orchestrator's sessions at `50953d28f` answered it, `executed`: the body, 60,030 bytes, reached both sessions with no core printed whole, to its last line. H2 puts the order in the opening, before anything a cut at the end could take.
- F14. Which `SKILL.md` a session can come in by, and whether it sends that session to supporting files, read in each file:

  | Skill | Sends a session to | Holds the order of H2, and why |
  |---|---|---|
  | `implement` | `skills/implement/orchestration.md` and, through it, the other files of the run | yes: it is the entry for an issue and for first setup, where no root stands yet |
  | `code-review` | `skills/code-review/orchestration.md` and `skills/code-review/the-rounds.md` at one step | yes: it is the entry for a review |
  | `settle` | `skills/settle/local-mode.md`, `skills/settle/named-directories.md`, `skills/settle/rule-changes.md`, and sections of the policy documents with their designs | yes: it is the entry for a settle, which is work of the process in a repository with a root, and its session follows several rule files. It misses the core where the plugin was installed after the session started |
  | `verify` | a party outside a work item: `skills/verify/agentic-mutate.md`, one file. The orchestrator: `skills/verify/orchestration.md` and others, after step 1 of the order inside a ticket | no: the first does work outside the process, and the second already holds the core |
  | `writing-style` | `skills/writing-style/outside-the-review.md`, one file | no: it loads for a reply or a comment in any repository, and most such sessions do no work of the process |
  | `commit-pr-convention` | it cites sections at the act that needs one; a session outside a work item is sent to no set of files | no: as `writing-style`, for a commit |
  | `config` | one section of `templates/setup/config.md` | no: a person's command that opens one plugin file, and stops where no root stands |
  | `update` | no file whose rules it follows | no: it opens none |
  | `core`, `agent-contract` | not applicable | no: the first is the core, and the second reaches agents, which hold the core, and the orchestrator at step 1 |

- F15, `executed`, `python3 -B <scratch>/test_tmp_entry2.py` and `python3 -B <scratch>/test_tmp_owlery.py`, over the 400 newest session transcripts on 2026-12-26. Sessions that held no core and were sent to a plugin file by a path are those of the Owlery comparison of #1922 that ran without the process: the user's instructions name `skills/writing-style/SKILL.md` by its path. In one of them a command that joined that file with another came back cut. 130 transcripts are Owlery's role sessions. The files they opened by path stand in Owlery's own bundle or in Owlery's tree, not in the installed plugin, and 124 of the 130 hold the text of a core, so what they open is Owlery's to state. No session in the sample took up an issue, a review or a settle with this plugin and no core.
- F16, `executed`, the orchestrator's sessions on 2026-12-26, each on a copy of the branch's plugin at `f4d10bd42`. With the wording first built, one session with no core printed opened `skills/core/SKILL.md` third, in one command with a template and the repository's guide, and a later command of it that joined three templates with a rule file was cut; one session with the core and its crafter had no cut output. The wording was then changed in the copy to say that one command prints one rule file, to show the two shapes of a joined print, and to have the core printed in a message of its own with the reason. Of three sessions with no core printed, two did so and one joined the core with `skills/implement/orchestration.md` in a command that was not cut. In those three, and in two sessions with the core and their crafters, no joined print of rule files was cut; the two cut outputs were `templates/setup/config.md` by itself, longer than the limit, which each session then opened by its sections. Short files were still joined at times. H1 and H2 state the changed wording's parts. The runs on the wording as built, at `50953d28f`, are rows 1 and 2 of `gaps.md`. Two more sessions with no core printed took the openings of the other two skills on the same copy, one asked for a review and one for a settle's dry run: each printed the core in a message of one command first, and nothing was cut. The review session then printed each supporting file in a command of its own, and later parts of two files together in one command of 7,698 bytes; the settle session opened no supporting file after the core.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The rule stands in the contract | A session opens `skills/implement/orchestration.md` and another file in one command, and has not opened the contract yet | The first *Done when* item asks that a session holds the rule before its first supporting file (F7) |
| The rule stands in the line the hook prints | A framer joins a template and the contribution guide and is shown a preview | No agent receives the hook's output (F7), and agents meet the defect (F1). A second statement for them breaks the second *Done when* item |
| The rule is repeated at each step that opens files | A step added later leaves it out, and the copies drift | The issue forbids a second statement |
| A `PreToolUse` hook on the shell tool refuses a command that prints several rule files | It parses shell text: a loop, a variable or `agentic section` twice in one line is missed, and a joined print of two short files is refused though nothing would be cut | It decides on a guess from words, which `skills/core/SKILL.md` *The rule a mechanism is kept against* bars, and it would run on every shell command of every session |
| A `PostToolUse` hook notes a cut output that held rule files | The result already says that it was cut and where the whole stands (F11), so the note adds a line after the harm | It costs a process on every shell command and tells the model no new fact |
| A command that prints several files | One command's output is still cut at the same limit (F4) | It cannot do what is asked |
| The user raises `BASH_MAX_OUTPUT_LENGTH` | A user who has not set it meets the defect as before | The plugin cannot set it (F10), and first setup would ask the person one more question |
| The rule covers only the plugin's files | On owlery#1843 the cut command held the user's commit convention and the repository's test guide, and the session read parts of the convention again | It is the harm the issue describes, in a file that is not the plugin's |
| The rule covers every file, code among them | Three short modules of a slice cost three commands for nothing | Contract rule 23 covers an agent's long output of any kind, and the issue is about rule files |
| The hook prints a line that names the core into a session with no root or in a chain pane | Every session in every repository of a user who installed the plugin carries it, and one that is older than the install still gets none | `lib/core.py` keeps those sessions silent by a decision this issue does not reopen, and H2 reaches each session that takes up work of the process by its skill |
| Each `SKILL.md` that names a supporting file holds the order of H2 | A session that writes a one-line reply in a repository that never opted in opens the core first | The core binds no such session (F14) |
| *Scope* item 4 is left out, and rule 10 stays | An agent holds "in one call" in the contract and "a command of its own" in the core, and picks one | Two preloaded texts would contradict each other on the same act (F3) |
