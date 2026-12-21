# Grounding: 1797857752-command-output-is-read-short

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A document is cut by who opens it and at which step** | A party pays for each byte it reads, on every spawn. This is why the measure counts what each agent read, and why the new rule's own bytes, paid by every spawn, are weighed in `## Removes` of `frame/design.md` |
| `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*, the paragraphs opening **A rule that would need a per-role exception is not universal.** and **The contract's rule numbers are stable.** | Every measured role searches across files and opens sections of files, so the forms are shared and stand in the contract, not in four definitions (`frame/plan.md` A1). The new rule takes number 24, the next after the highest used (H1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A rule is a mechanism kept on what it catches against what it costs, which `## Removes` of `frame/design.md` states. A fact has one source, so the framer's bound cites rule 24 and holds no second shell form (*Scope* item 3) |
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes.** | A change that adds a rule names the one it removes or says why none can go, with what each catches against what it costs (`## Removes` of `frame/design.md`) |
| `agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named.*, its third item | The producer (F8) is the agents' reading under texts that give no short form, which is what the issue asks to change. So the frame changes those texts as the issue asks, and owes no narrowing row |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path.*, its paragraph on a promise a later act first applies | *Done when* 1 is read on the first work items after the release, which no session can run before the pull request. The phase's cell names the reading before the merge, the act and its party (`frame/plan.md` *Phases*) |
| `skills/agent-contract/SKILL.md` rule 19, its second paragraph | The contract case's docstring paragraph that counts its pinned facts states no count once it names rule 24's (*Scope* item 2) |

## Facts

The measure. `<transcripts-A>` is the subagents directory of the session that ran this
milestone's agents. `<transcripts-B>` is the subagents directory of the session that ran
#2065 to #2068. `<scratch>` is this framer's scratch directory. Each probe was run once
with `python3 -I` on 2026-12-21. The probe files stay in `<scratch>`, and the method is
stated here so that a later reader can run it again.

- **F1 Method and share, `executed`.** The command was
  `python3 -I <scratch>/test_tmp_measure2.py <transcripts-A> ad8336fce45d7dc82`. The
  second argument leaves out this framer's own transcript. The probe counts the
  characters of the text of each tool result, once for each tool-use id, because a
  transcript repeats a message across lines. Command output is the `Bash` tool's
  results. Sample A holds 20 agents of #2069, #2073, #2075 and #2082: 3 framers, 8
  crafters, 4 proofers and 5 inspectors. Command output was 5,094,211 of the 7,613,949
  characters of tool output (67 %). By role it was framer 942,714 of 984,205 (96 %),
  crafter 2,208,910 of 3,260,842 (68 %), proofer 1,117,886 of 1,890,535 (59 %), and
  inspector 824,701 of 1,478,367 (56 %). By agent it ran from 29 % (the inspector of
  #2075) to 99 % (the framer of #2069). The same probe on `<transcripts-B>` covered 26
  agents of #2065 to #2068, and command output was 6,067,056 of 9,654,141 (63 %).
- **F2 Which commands make up the share, `executed`.** The command is F1's. A command
  counts once, under the first kind its words match, in this order: a test run, ruff, a
  print joined with a search, a search, `git diff`, `show` or `log`, a file print
  (`sed -n`, `cat`, `head`, `tail`, `awk`), a plugin script. In sample A file prints
  were 40 % of command output (409 calls, 2,059,840 characters) and searches 37 % (713
  calls, 1,878,711). `git diff`, `show` and `log` were 11 % (124 calls, 583,001), and a
  print joined with a search 8 % (108 calls, 415,959). Test runs were 2 % (97 calls,
  80,047), ruff 1 % (50 calls, 44,578), and the plugin's scripts called alone 0.2 % (10
  calls, 8,446). In sample B file prints were 43 %, searches 31 %, `git` 13 %, joined
  prints 7 % and test runs 3 %.
- **F3 Searches over more than one file, `executed`.** The command is F1's. In sample
  A, line searches whose output named two or more paths were 487 calls and 1,647,970
  characters, which is 32 % of command output. The distinct paths they printed come to
  79,254 characters, 5 % of that output. Of the 4,238 paths they printed, 2,193 (52 %)
  were named by a later call of the same agent. In sample B the figures were 510 calls,
  1,612,068 characters, paths 75,625 characters (5 %), and 49 % named later. The command
  `python3 -I <scratch>/test_tmp_detail.py <transcripts-A> ad8336fce45d7dc82` counted 84
  searches with context lines (`-A`, `-B`, `-C`), 228,269 characters.
- **F4 File prints, `executed`.** The command was
  `python3 -I <scratch>/test_tmp_prints.py <transcripts-A> ad8336fce45d7dc82`. It reads
  the commands of sample A that hold no search, so its totals differ from F2's kinds. A
  whole file printed by `cat` made 112 calls and 755,184 characters. Of them, work item
  records were 47 calls and 443,961 characters, and guides or policy documents were 20
  calls and 194,357. Ranges by line number made 274 calls and 1,434,828 characters.
  Fifteen of them, of 150 lines or more of a guide, came to 199,975 characters. The framers of #2069 and #2082 printed ranges of
  `skills/implement/SKILL.md` that ran over sections `skills/implement/framing.md`
  *Order of work* step 1 does not name. One was `sed -n '175,480p'`, which runs over
  *2. Implement test-first, and let each rule name its test* whole. The other was
  `sed -n 60,157p`, which is *Document layout*. Both commands were printed by
  `python3 -I <scratch>/test_tmp_top.py <transcripts-A> ad8336fce45d7dc82 print 12`.
  Whether each framer's own work needed those sections is not shown. This framer
  printed *Document layout* at the same step too.
- **F5 Test runs, `executed`.** The command is F1's. In sample A, 61 passing runs printed
  52,815 characters. Of that, 12 % stood in lines naming a count passed or failed, an
  error, an assertion or an exit code. 36 failing runs printed 27,232 characters, 56 %
  in such lines. In sample B the passing runs were 13 % such lines and the failing runs
  62 %.
- **F6 The plugin's scripts, `executed`.** The command was
  `python3 -I <scratch>/test_tmp_samples.py <transcripts-A> ad8336fce45d7dc82 '<pattern>' <n>`,
  with patterns for `agentic rules --check`, `agentic red` or `agentic mutate`,
  `chain_check` and `agentic settle`. `agentic rules --check` printed one line,
  `agentic rules: all 235 check lines in 83 rule files hold.`, and
  `agentic layout --check tests` printed one line. `agentic mutate` printed a baseline
  line, a line for each mutant and a summary line, and each line is a verdict its
  reader acts on.
- **F7 How much of each kind the agent acted on, a floor, `executed`.** The command was
  `python3 -I <scratch>/test_tmp_acted.py <transcripts-A> ad8336fce45d7dc82`. A line of
  output of 30 characters or more counts as acted on where a 24-character window, taken
  a third of the way into it, appears in the same agent's later text, thinking or tool
  input. A line read for a judgment and never quoted is missed, so each figure is a
  floor. File prints were 9 %, searches 12 %, joined prints 12 %, `git` 13 %, test runs
  19 %, ruff 32 %, and the `Read` tool 6 %. A file printed through the shell is acted on
  no differently from one opened with `Read`. So the lever is how much a command prints,
  not which tool prints it. A reading of the share alone can also fall where agents move
  from shell prints to `Read` with no byte saved, which is why *Done when* 1 is read
  with each role's total tool output beside the share.
- **F8 What produces the share, read.** The texts the measured agents read give no short
  form for a search over more than one file. `skills/implement/framing.md` *Bound each
  call, not the reading.* gives a range by line numbers, `sed -n '<a>,<b>p'`, for part
  of a file. `skills/verify/SKILL.md` *4. Each claim labelled executed, read or
  unverified* defines `executed` as "read the full output". The agents chose each
  command under those texts, which the issue asks to change.
- **F9 The limits of the measure.** The figures are characters and not tokens. A command
  joined from several parts counts once under one kind, so the split by kind is a
  classification of the words and not of each part's output. The figures for #2067's two
  crafters on F1's method are 93 % and 72 %, where the issue states 79 % and 48 % and
  does not state its method. The two are read side by side as context, which is how
  *Done when* 1 reads them.

The tree.

- **F10 The contract's numbering and its case, read.** The contract's highest rule is 23,
  and `docs/running/the-agent-set.md` *One contract every agent receives, and one
  definition each* lists 8, 16 and 20 as retired. So the next rule is 24.
  `tests/text/test_the_agent_contract_holds_the_universal_rules.py` reads the numbering
  without a gap or a repeat, and it pins, by rule number, the command forms an agent
  copies into a shell (rules 1, 21, 22 and 23). Its docstring paragraph opening "Four
  facts are pinned" lists them.
- **F11 The framer's bound and its case, read.** `tests/text/test_the_handoff_before_round_one.py`
  asserts that `skills/implement/framing.md` *Bound each call, not the reading.* holds
  `rule 10` and `sed -n`. `tests/text/test_a_moved_rule_leaves_its_definition.py` pins
  the bound's opening words alone, which the work keeps.
- **F12 Checks of the tree on the files the work writes.** `tests/behaviour/test_docs_line_wrap.py`
  holds `skills/agent-contract/SKILL.md` to 88 display columns (read). `wc -c` gave
  24,025 bytes for the contract and 25,478 for `docs/running/the-agent-set.md`
  (`executed`). `skills/settle/scripts/fold_check.py` estimates a token as two bytes, so
  the document is about 12,739 tokens against the `Document token ceiling` of 25,000 in
  `agentory/config.json` (read).
- **F13 The texts that tell the same parties how to read these outputs, `executed`, a
  sample.** The command was
  `git grep -n -i -E "git grep|grep -[a-zA-Z]|sed -n|read (the|that|it|this) (file )?whole|file whole|whole output|full output|by range|at the section|prints? (every|each) (matching )?line" -- agents 'skills/*.md' docs/running docs/forms templates/records CONTRIBUTING.md`,
  run at the tree's commit. Contract rules 10, 12, 19 and 23 were read beside it. Each
  line it printed for an agent's reading is named in *Scope* item 4 of
  `frame/design.md`, or is the sentence *Scope* item 3 rewrites. The lines left are
  these. `CONTRIBUTING.md` names a hook's output cap. `docs/running/the-broad-gate.md`
  and `skills/implement/framing.md` *Each fact of the checklist is stated, or left to
  the build in so many words* name checks that read the whole tree.
  `docs/running/the-agent-set.md` gives the reasons of rules 19 and 23.
  `skills/code-review/file-length.md` counts a round's notice lines. None of those tells
  a party how to read a command's output. The other lines are the orchestrator's or the
  settling session's: `skills/code-review/gate-to-pull-request.md` (the gate's log
  read whole), `skills/implement/decisions-after-the-frame.md`,
  `skills/implement/orchestration.md` and `skills/settle/rule-changes.md`. Rule 24
  does not reach those parties (*Scope*, *Out*). The search is a sample under contract
  rule 12: a sentence that states the same in other words escapes it, and
  `frame/plan.md` A8 leaves each further place to the build.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The short forms in each agent's definition, at the step that searches or opens a file | Four definitions state one form, and a later change rewrites one of them and leaves three | The forms hold for every measured role, so they are shared (A1) |
| The short forms in `skills/verify/SKILL.md` *The cost of a run that repeats* | No agent's definition opens that section at a step, and `agents/crafter.md` names the sections of that file it opens, which leave it out, so no party reads the forms where it acts | The contract is preloaded at every spawn (A1) |
| The forms added to contract rule 23 or rule 10 | Rule 23's subject is a read outside the three directories, and rule 10's is fewer round trips, while the paths-first search adds a call. A reader of either rule meets two aims in one heading | One subject, one rule (A1, A7) |
| Rule 23's item on a long output folded into rule 24, replacing the item | The item exists because the harness saves a long result outside the three directories (`docs/running/the-agent-set.md`, the paragraph opening **Contract rule 23 keeps an agent's shell commands off a path a person must approve**). Moved, it leaves that cause apart from its rule | The premise that keeps it was checked: its subject is the path outside the directories (A7) |
| A short form for a narrow test run: `-q`, `--tb=line`, the summary line and the failing cases | Test runs were 2 % and 3 % of command output, and a failing run's output was 56 % and 62 % lines its step reads (F5). The rule's bytes in every spawn would outweigh what it saves | The measure does not show it, and the issue asks for a form only where the measure shows one (A2) |
| A cut of each search line or of each output, such as `| head -N` or `cut -c1-200` | A step that judges each matching line loses a line, or the end of one, and *Done when* 2 fails | It loses lines a step acted on (A3) |
| A plugin command that prints a section of a file by its heading | A new script to keep, with cases and a reader, for what a pattern range of `sed` and `Read`'s offset already do | No catch record could outweigh the cost (A2) |
| `agentic cost` reports the output of each family of command, for *Done when* 1 | `skills/verify/scripts/session_cost.py` gains a reading kept for one issue's measure, with cases, in a 3,841-line module | F1 states the method, and a probe reruns it (A9) |
| The framer's bound keeps `sed -n '<a>,<b>p'` beside rule 24 | The framer reads two shell forms for part of a file, by line numbers and by heading, and the owner's condition that the change not say two things fails | One source for the fact (A4) |
