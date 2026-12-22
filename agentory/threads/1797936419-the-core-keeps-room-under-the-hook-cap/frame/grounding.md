# Grounding: the core keeps room under the hook cap

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* | *Scope* items 1 and 2: text that one party acts on, at a step that opens a file, stands in that file |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | no second hook entry, and one statement of the settle's method, not two |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | the table of invariants stays whole |
| `CONTRIBUTING.md` *Proposing a new gate or skill* | a sentence added to the core still fits in the room left or removes as much as it adds, so the work sets no new limit |

## Facts

- F1. The harness's cap stands at the value the code holds, and it is measured per output. `executed`, 2026-12-22, `curl -sSL https://code.claude.com/docs/en/hooks.md`: "A hook's `additionalContext`, `systemMessage`, and `initialUserMessage` strings, and its plain stdout, are capped at 10,000 characters"; "Claude Code measures each string on its own, even when several hooks run for the same event"; over the limit it saves the output to a file and gives "a preview of up to the first 2,000 characters". No session was started to measure it on the installed Claude Code 2.1.355.
- F2. The whole output is 9,992 characters at a plugin root of 200 characters: a first line of 252, the core's text of 9,363, a closing line of 375 and two line ends. The hook prints an output of at most 9,999, so 7 characters are left. `executed`, `core.whole` of `lib/core.py` called on the tree's core.
- F3. In this worktree, a clone of the plugin, a session receives no core at the 0.69.0 release: the closing line names the plugin's root there, and the output would be 10,008 characters at the 146-character root installed on this machine. `executed`, `hooks/core-start.py` of the installed plugin run with a payload naming this worktree printed the line `TOO_LONG`.
- F4. Which party acts on each paragraph of the core, and where. Sizes `executed`, in characters. The parties are the framer's reading of the paragraph, of the agents' definitions and of the files that cite it.

| Paragraph of the core | Size | Who acts on it, and at which step | Could that step open it elsewhere |
|---|---|---|---|
| the opening paragraph | 1,076 | every session, at its start, to know whether the core binds it; every party, at the first plugin path it resolves | its last 675 characters, on where `agentory/` stands, partly: contract rule 11 could hold them for the agents and the orchestrator, but a session doing only a config change or a commit under `commit-pr-convention` holds no contract |
| **AICD exists for efficient development** | 531 | every party, wherever it chooses between two designs | no: no one step and no one file |
| **Judgment is spent where meaning is the question** | 705 | every party that judges; the framer and the crafter where a script is proposed | no: as above |
| **Each agent judges its own target** | 735 | each agent, at the first record of another party it reads; every writer of a rule, for its last sentence | no: it precedes any file the agent opens |
| **A document is cut by who opens it** | 604 | the framer, the crafter, the orchestrator and the settling session, where they place text | no: the four share no file at that step |
| **A rule is guidance for a judgment** | 383 | the orchestrator and each agent, at every rule they read | no |
| **A judgment stands on a source document**, up to "nothing else has to remember it" | 484 | every party, at each judgment it records | no |
| the same paragraph, from "The guidance improves" | 326 | the settling session alone, at step 5 of its procedure | yes: `skills/settle/SKILL.md`, which that step is read from and which already states most of it |
| **Asking a person is the most expensive step** | 446 | the orchestrator, at the batch; the framer, at each row for a person | partly: the batch's rule is already cited by its home, and the reason it gives is weighed at any step |
| **Judgment is not licence to skip a party** and its table | 2,211 | the orchestrator at each close, the inspector at its verdict, and the framer and the crafter where a change touches the chain | no: files of several parties cite its rows by name, and it holds the invariants |
| *The rule a mechanism is kept against* | 1,720 | the framer, the crafter, the proofer, the inspector and the settling session, on each change | no: 426 of its characters, on what a script may hold a gate on, bind only a change to a script, but every party that writes or judges one needs them, and no file is opened by all of them |

- F5. How fast the core grew. `executed`, `core.whole` on the core of each of its 25 newest commits, 2026-11-09 to 2026-12-22, at the 200-character root. The output stood between 9,985 and 9,998 characters after each of the 8 commits since 2026-12-08. The two largest single growths were 398 and 376 characters, and each other growth was 243 or less.
- F6. With *Scope* item 1 made, the output is 9,722 characters, so 277 are left, and the output for this worktree at the root of F3 is 9,738. `executed`, `core.whole` on the cut text.
- F7. An agent receives the core through the `skills:` list of its definition, with no such cap, so the cut takes 270 characters from each spawn too. No agent acts on them.
- F8. The core's settle clause is stated in part by step 5 of `skills/settle/SKILL.md` *The settling session's procedure*. Step 5 does not state three things: reading a kind against what it caught, writing a source where there was none, and the owner's command.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Leave the core as it stands, so a change that crosses the cap carries its own cut | The next sentence longer than 7 characters turns CI red, and its author cuts the core's prose in a work item about something else, as #2120 did at the cost of a round's finding. A session in a longer clone path keeps receiving no core (F3) | F4 finds text no party acts on outside the settle, so the core holds bytes its own rule places elsewhere. Offered in Q1 |
| Move also the places of the records root from the opening paragraph into contract rule 11, for about 600 characters more | A session doing only a config change or a commit under `commit-pr-convention` holds no contract, so it would open a file of 26,019 bytes to find the root. Each file that cites the opening paragraph for the places changes | The room of F6 covers every growth of F5 but two, at a small part of the change. Offered in Q1 |
| Print the core from two `SessionStart` entries, each under its own cap | The room roughly doubles and no text moves, but the second entry is one more mechanism with its cases and its statements in `README.md`, and the documentation states no order in which the two parts arrive | The cap is the only thing that makes a sentence added to the core argue for its place, and every spawn pays for the core on each model call. Offered in Q1 |
| Have the hook print part of the core and name the rest | A session holds less of the core than an agent does, and the part left out is read only where the session obeys the line that names it | F4 finds one passage a session does not act on, and moving it costs the session nothing |
| Shorten the table of invariants by its column *Held by* | An invariant would stand with no word of what holds it, and a party could read it as advice | The owner's rule that the invariants are not weakened |
| Raise `CAP`, or lower `ROOT_ROOM` | The harness would cut the core to a preview of 2,000 characters | F1; and `lib/core.py` gives the longest root known as 141 characters, while the one read in F3 is 146 |
| Delete the settle's clause and write it nowhere | The three parts F8 names would be lost | They are rules a settle acts on |
