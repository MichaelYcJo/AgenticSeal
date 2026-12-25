# Grounding: 1798208122-every-agent-carries-text-one-step-uses

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* | Each moved text goes to the step that uses it, each new file names its reader and step, and what no agent acts on goes to a document a person opens (H1 to H4) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A moved text leaves no copy, so the core keeps a citation of the new section and no short form of its cells |
| `skills/agent-contract/SKILL.md` rule 11 and rule 23 | How an agent reaches a new file: by the plugin's root, with `Read` |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* | Rule 22 keeps its number. What is true of every agent, the prohibitions, stays in the shared file |
| `docs/layout/the-record-layout.md` *The size a reader takes whole* | Each new file under `skills/` is held under 30,000 bytes from its first commit |

## Facts

| # | Fact | Shown by |
|---|---|---|
| F1 | What produces the room of about 150 characters and the load is the text itself. The hook's output for the tree's core as the plugin's own is 9,846 characters at a root of 200 characters. For a clone's core with both paths at 200 it is 10,058, past the cap. | executed on 2026-12-25: `core.whole` of `lib/core.py` on the tree's core |
| F2 | The *Held by* cells hold 945 characters. Rule 22 holds 6,005 of the contract's 26,019 bytes. The rule for a later inspection holds 5,399 and the reading of the local gate's record 3,040 of the 29,899 bytes of `agents/inspector.md`. | executed: a program that measured each part; `wc -c` |
| F3 | With the cut of H1 to H4 made, the core's output is 8,962 characters at the same root, 1,038 under the cap, and 9,174 for the clone. The core's sentence that names the new section takes about 85 characters, so a longer one can use up the 38 characters above the 1,000 of A1. | executed: the cut made by a program in a clone, then `core.whole` |
| F4 | The hook, run in that clone with the clone as the plugin's root, exits 0 and prints the core whole, its first line opening `AICD core from`. | executed: `hooks/core-start.py` with `CLAUDE_PLUGIN_ROOT` set to the clone |
| F5 | The sizes after that cut, in bytes: `skills/agent-contract/SKILL.md` 21,482, `agents/inspector.md` 21,821, `another-commits-code.md` 5,425, `later-inspection.md` 5,733, `gate-record.md` 3,271. A crafter, a proofer and a framer hold about 5,400 bytes less in their preloaded texts, and an inspector about 13,500. | executed: `wc -c` in the clone |
| F6 | The comparison of A10 over that cut printed the openings, the titles and the changed sentences H1 to H4 give, and nothing else. | executed: the program, with `fbbe725fc` as the old commit |
| F7 | The reading of the gate's record also serves an inspector whose prompt names no PID: after a merge of the base, after an answered question, or after a run that ended, it reads the record at once. The issue's "one whose prompt names a gate" is narrower than that. | `agents/inspector.md` step 5; `skills/code-review/broad-run.md` *Orchestrator: the broad run beside the inspector's spawn* |
| F8 | The placeholders `<root>`, `<base>` and `<item>`, and *Job* and the steps by number, are used in the two inspector's texts and defined in `agents/inspector.md`, which the inspector holds. | `agents/inspector.md` |
| F9 | A resumed inspector holds its definition from its first run, and its first run met no verdict block, so it has not opened the file of H3. | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* |
| F10 | The orchestrator opens the contract once before the first edit, so it has read rule 22 when `broad-run.md` cites it. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 1 |
| F11 | `skills/` and `docs/running/` ship with the plugin, so each new path stands in an installed copy. | executed: `git ls-tree --name-only origin/dist`; `.gitattributes` |
| F12 | The first round of #2155 found five rules that stood and that the reader's step did not reach: a reader the step's table left out, a file no step opened, a part opened after its act, citations that stopped short, and a policy sentence wider than the tree. H2's table by party, A8's resumed inspector and R3's stops at step 5 answer the same classes here. | `agentory/threads/1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads/trail/rounds/round-1.md` |

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Keep the *Held by* column in the core, as the frame of #2134 chose | The next sentence added to the core does not fit, and each spawn pays for cells no party acts on | #2134 weighed that an invariant with no word of what holds it reads as advice. The core keeps the word that a mechanism holds each and names where, and the owner's audit asks for the move |
| Put the column in `docs/checks/the-pull-request-check.md` | A person looks there for `agentic pr-wait`, `agentic pr-merge` and the ruleset, which that document does not cover | The question *which gate a script holds* is the other document's |
| Move the prohibitions of rule 22 with the forms | An agent that does not open the file types `git stash` in a shared clone, and another work's entry is lost | The harm falls on another worktree, so the rule stands where every agent has read it |
| Drop the scratch-index form, which none of 28 spawns used | A crafter that must run old code in its worktree writes its own form and leaves the old code staged | The issue asks that no rule be dropped, and in the file the form costs no spawn that does not open it |
| Name the file of the forms in rule 22 alone | A proofer acts on step 2 of its own order and meets the rule only from memory, as in F12 | The act is each party's own step, and one clause there names the file |
| Open `gate-record.md` only where the prompt names a PID, by the issue's words | An inspector after a merge of the base reads no record and clears a commit that no broad run took | F7 |
| Move step 4's sentences on an earlier block's `confirms:`, and step 5's on how a later run fills the tables | A later run takes steps 4 and 5 from the definition and has to join two texts at one act | They are read inside the act, a few hundred bytes each, and the issue names the two larger parts |
| Hold the room of 1,000 characters with a case | It is a lower cap, and refuses the sentences the room is for | The case on the cap stays, as #2134 decided |
| One file for both of the inspector's parts | A first inspection beside a local gate opens the rule for a later one, and the other way round | The two conditions are independent |
