# Design: 1797857752-command-output-is-read-short

The tree as read at `49dd3153a`.

## Scope

The issue's *Asked* 1, the measure, is taken in this frame (`frame/grounding.md`
*Facts* F1 to F7), and the change gives the short forms that measure shows.

In:

1. **A new contract rule, rule 24, in `skills/agent-contract/SKILL.md`**, after rule 23
   (H1). It gives every agent two short forms and keeps one class of command whole, and
   each form names what the step reads from it (*User scenarios & acceptance* rows
   *Search*, *Section* and *Whole*):
   - A search over more than one file prints paths before lines: `git grep -l`, or
     `git grep -c` where the count in each file is what the step reads. A later call
     prints the matching lines of only the files the step reads next.
   - A file is opened at the section its step names, from that heading's line to the
     next heading of the same or a higher level, found by the heading's words and never
     by a line range guessed past it. The shell prints it by a pattern range, and the
     `Read` tool takes it by offset and limit from a listing of the file's headings. A search's context lines (`-A`, `-B`, `-C`) are the search's own output and not a section read, so a file with no heading, such as code, is never read whole for them (round 1). A
     step that names a file and no section, or a file where the heading is not found, reads it
     whole.
   - A command whose whole output the step acts on stays whole. The rule names
     examples, not a list: a search whose every matching line the step judges, such as
     the list of a fact's statements that rules 12 and 19 ask for, the absence search of
     a keep file and a finding's `evidence:` command; a diff a round or an inspection
     reviews; a probe's figures; and a check's report whose every line is a verdict, such
     as `agentic mutate`'s line for each mutant.
2. **The contract's case pins rule 24's command forms.**
   `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins, in its table
   of facts by rule number, the forms an agent copies into a shell, as it does for rules
   1, 21, 22 and 23. Its docstring paragraph that lists the pinned facts names rule 24's
   too, and the build rewrites the paragraph's count of the facts so that it states none
   (contract rule 19).
3. **The framer's reading bound cites rule 24.** `skills/implement/framing.md`
   *Bound each call, not the reading.* keeps the bound of about six reads a call,
   `Read`'s paging and its citation of contract rule 23. Its sentence giving
   `sed -n '<a>,<b>p'` as the shell form becomes a citation of rule 24 (`## Removes`).
   `tests/text/test_the_handoff_before_round_one.py` asserts that the bound cites
   `rule 24` in place of asserting `sed -n` (`## Removes`).
4. **The other texts that tell the same parties how to read a search's or a file's
   output stay as they stand, and the build confirms at its close that each still
   agrees with rule 24.** Each is named here with the reason it agrees. A place that
   disagrees once the rule is written is rewritten in the same commit and named in the
   phase record (`frame/plan.md` A8):
   - `skills/verify/SKILL.md` *4. Each claim labelled executed, read or unverified*
     (`executed`: "read the full output") and *Procedure* step 3: every agent labels by
     them (contract rule 4). Each short form is a command that prints less, and its
     whole output is read, so the label still holds.
   - Contract rule 23, its item on a command whose output may pass what the harness
     shows inline: a short form's output that still passes it goes to the scratch file
     that item names. Rule 23's subject, a read outside the three directories, is not
     rule 24's.
   - Contract rule 10: the call that prints the chosen files' lines waits on the paths
     the first call printed, which is the dependent call rule 10 lets go out serially.
   - Contract rules 12 and 19, `skills/code-review/SKILL.md` (the finding's
     `git grep -n -F '<the fact's words>'` command), `skills/implement/fix-pass.md`
     (the `git grep` of a fix pass's sample), `agents/inspector.md` (the search for a
     `## Removes` row's words and the `git -C <root> grep -n -F` of `changelog.md`),
     and `skills/implement/framing.md` (the checklist's search for another place that
     states what the work changes, and *A search you write into a cell is run before
     the cell states its result.*): each step judges every matching line, which is
     rule 24's search kept whole.
   - `skills/verify/SKILL.md` *An absence claim is only as good as the search behind
     it*: its search's whole output is compared with a keep file.
   - `skills/verify/agentic-mutate.md` (each mutant's file holds the cases' whole
     output): the reader opens it for the failing case and its line.
   - `agents/crafter.md` *Order of work* steps 1 and 5, and
     `skills/implement/framing.md` *Order of work* step 1: they name sections and read
     a file whole where the heading is not found, which is rule 24's section form.
5. **A rule change** (`## Rule changes`): the policy root states why every agent reads
   a command's output this way.

Out:

- **A short form for a narrow test run.** Test runs were 2 % and 3 % of command
  output in the two samples, and a failing run's output was mostly lines its step reads
  (F5). `skills/verify/SKILL.md` *Capture once, filter locally* stands as it is.
- **A script that prints less** (the issue's *Asked* 3). The plugin's scripts printed a
  line for each verdict and a summary line in the samples, under 1 % of command output
  (F6). No script changes.
- **The orchestrator's reading.** The measure read the agents' transcripts and no
  session's (F1), and the contract binds agents. The orchestrator's texts on reading a
  log or a search stand.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| Search | Given an agent spawned under the release that carries this work, when its step asks where words stand across more than one file, then it prints the paths, or the count in each file, before any line, and then prints the lines of only the files it reads next | the contract's case pins rule 24's search forms in `skills/agent-contract/SKILL.md` as the tree holds it |
| Section | Given a step that names a section of a file, when the agent opens the file, then it prints from that heading to the next heading of the same or a higher level; given a step that names the file and no section, or a heading that is not found, it reads the file whole | the contract's case pins rule 24's section form |
| Whole | Given a step that judges every matching line of a search, reviews a diff, reads a probe's figures or reads a check's verdict lines, when it runs the command, then it reads the whole output, and no step loses a line it acted on (*Done when* 2) | the proofer reads each short form of rule 24 for what the step reads from it |
| One reading | Given the framer at its reading bound, when it opens part of a large file, then the bound sends it to rule 24 and states no second shell form | `tests/text/test_the_handoff_before_round_one.py` asserts the bound cites `rule 24` |
| Older builds | Given a record or a prompt that cites a contract rule by number, when it is read after the change, then each existing number still names its rule, since rule 24 is new and no number moves | the contract's case reads the numbering without a gap or a repeat |
| The share after the change | Given the first work items routed after the release that carries this work, when their agents' transcripts are read by the method F1 states, then the share of command output and the total tool output of each role are set beside the issue's figures and F1's, as context and not as a threshold (*Done when* 1) | the repository owner's reading after the release (`frame/plan.md` *Phases*) |

## User flow

The work changes no flow a user follows: it changes how agents read a command's
output.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | Contract rule 24, numbered after rule 23 by `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraph opening **The contract's rule numbers are stable.** Its body holds the search forms `git grep -l` and `git grep -c`, the section form for the shell and for `Read` (Scope item 1), and the class of command kept whole. A text outside the contract cites it as `contract rule 24`, and the contract and `agents/` cite it as `rule 24` | every agent spawned under the release; `skills/implement/framing.md` *Bound each call, not the reading.*; the contract's case, which pins the forms |

## Rule changes

| Rule | Document |
|---|---|
| Every agent prints a search over more than one file as paths before lines, opens a file at the section its step names, and keeps whole the output its step acts on whole, because in #2081's measure of 2026-12-21 command output was most of what each role read and most of it was search lines and printed files | `docs/running/the-agent-set.md`, the heading *What a spawn costs* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence that gives `sed -n '<a>,<b>p'` as the framer's shell form for part of a large file | `skills/implement/framing.md` *Rules*, the paragraph opening **Bound each call, not the reading.** | Contract rule 24's section form, which the bound cites (Scope item 3) |
| The assertion that the bound holds `sed -n` | `tests/text/test_the_handoff_before_round_one.py#test_the_framers_definition_carries_its_opening` | The behaviour it held, a shell command the framer types for part of a large file, is held by the contract's case pinning rule 24's section form, and by the same test asserting the bound cites `rule 24` |

No other rule goes. Contract rules 10, 12, 19 and 23 and `skills/verify/SKILL.md` *4.
Each claim labelled executed, read or unverified* each answer a question rule 24 does
not: batching calls, the method that makes a list whole, the search for what stood on an
old fact, a read outside the three directories, and what a label claims. Rule 24 costs
its bytes in every agent's payload on every spawn. Against that, the line searches over
more than one file printed 1,647,970 characters in one milestone's agents, and the paths
alone would have printed 79,254 (F3).

Framed 2026-12-21 by framer, before the build.
