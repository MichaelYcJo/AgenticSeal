# Grounding: 1797893126-sentences-are-read-against-the-code

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Judgment is spent where meaning is the question, and a script answers the rest.** | A search for a fact's words is a command and answers exactly, and whether a printed sentence states the old fact is the builder's reading. So the frame adds no script that guesses the facts from the diff (F6) and leaves the list of facts to the builder (*Scope* item 1) |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Each agent judges its own target, independently of the others.** | The inspector's reads stay as they stand, and the builder's reads come before them and replace none (*Scope*, Out) |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A document is cut by who opens it and at which step** | The two reads stand in a file of their own that the builder opens at two steps and the orchestrator at two others, and every other text cites it (*Scope* item 1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against*, and `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes.** | The reads are rules a change adds, so `## Removes` of `frame/design.md` names what goes and why no mechanism can go, with what the inspector's reads caught against their cost (F1, F8) |
| `skills/agent-contract/SKILL.md` rule 19 | The search runs on each name and word a fact carries, and a sentence of a named moment stays (*Scope* item 1). What the rule leaves to this work is F5 |
| `skills/agent-contract/SKILL.md` rule 24, its item opening **A command whose whole output the step acts on stays whole.** | The list of a fact's statements is read whole, so the frame sets no bound on the lines a search prints (*Scope* item 1) |
| `skills/implement/SKILL.md` *Document layout*, the row whose first cell reads `docs/` | The build writes the policy root only for a row of `## Rule changes`, so a stale sentence the search finds in a document of the policy root that no row names is a gap of the frame (*Scope* item 1) |
| `agents/framer.md` *Rules*, the rule opening **A fix of a symptom is framed only after what produces the symptom is named.**, its first item | The producer stands in the repository (F2): the build closes with no read of what it wrote, and the frame changes that close. A read at the step before the inspection alone is the fix of the symptom, a row of *Alternatives dropped* |
| `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/plan.md` *Judgments of the run*, the row of 2026-12-21 opening "Which correction the person gave holds for the next run" | The owner's correction that the issue's change ends with no two sentences of the tree that disagree, which this work's own change is held to: each place F11 prints is rewritten or holds (*Scope* items 2 to 7) |

## Facts

`<root>` is the worktree's top. `<scratch>` is this framer's scratch directory. Each run
below was made on 2026-12-22 at the commit `frame/design.md` names, unless the row names
another commit.

- **F1 The sentences 0.67.0's inspector withheld on, `executed`.** The command was
  `grep -n -i -B1 -A12 withheld <id>/inspection.md` over the work items of 0.67.0
  under `agentory/threads/`. Four work items hold a `withheld` block, and each reason
  stood on a sentence of a document, a docstring, a test's name or `changelog.md`:
  - `1797839224-config-shows-each-keys-choices` (#2073), withheld at `484b496f1` and
    `1956d090c`: the template's preface, a skill's sentence, case docstrings and two
    test names still sent readers to the grammar table the build of phases 1 and 2 removed, and
    `changelog.md` named it; then the orchestrator's repair at `1956d090c` rewrote the
    template's head with a clause the `Pact signers` row contradicts, and
    `changelog.md` said three value tables were gone where one still stood.
  - `1797857754-pact-signers-is-the-fifth-refusing-key` (#2086), withheld at
    `4b2639c3c`: the orchestrator's build changed the count of refusing keys in the
    template alone, and the module docstring of `lib/config.py` and a case's docstring
    still counted four; a docstring the diff rewrote was contradicted by the head.
  - `1797839226-a-later-round-resumes-its-agent` (#2082), withheld at `b8f026909`: both
    READMEs still said every round's proofer starts cold, and the block says no round
    named them, the rounds' searches having read "spawn" and "fresh".
  - `1797837804-records-are-written-for-their-readers` (#2069), withheld at
    `0da42a2d5`: two sentences the build wrote said no builder opens
    `frame/grounding.md`, a docstring of `lib/items.py` still named a reading the
    change removed, and `changelog.md` named a line no check reads.
- **F2 What produces the sentences, read.** `skills/implement/SKILL.md` *A statement
  HEAD contradicts is fixed where the builder writes it, and named where it does not*
  opens with "A phase closes with no read of its range", the round that follows reading
  the phase's diff. #1926 took the phase's closing read out (its design at
  `v0.58.0:agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/design.md`,
  *Scope* item 2 and the row of its reading on the closing read): measured on owlery
  item `1796730553`, the read cost a phase 0.23M to 0.32M of weight, its whole range
  file with the six records, and caught one comment and two `changelog.md` sentences in
  one run and one `gaps.md` sentence in another; the search after it was followed by no
  edit in any of the four runs, and that design said contract rule 19 asks the search
  of every change. Where F1's blocks name the party of a sentence, they name a build's
  phase, the orchestrator's build or the orchestrator's repair, and no step of the
  tree reads a phase's sentences against the code or searches for the facts a phase
  changed.
- **F3 The fix pass's read, read.** `skills/implement/fix-pass.md` *The narrow set,
  then the read of the range* has the builder read its range whole against HEAD and
  then find the other places across the tree that state each rule its range reworded
  or removed, by `git grep` on its words and by its `check:` target. The search reaches
  a rule, and not a count, a name, a removed section or an old behaviour. The same
  section binds a repair an inspector's `withheld` verdict asks for, its range starting
  at the newest `inspection.md` block's `target:`, and
  `skills/code-review/orchestration.md`, the paragraph opening **Two commits after the
  build are the orchestrator's**, binds the orchestrator's fix after the last round.
- **F4 The inspector's reads, read.** `agents/inspector.md` *Order of work* step 3
  searches the tree for the words of each `## Removes` row's rule or behaviour, a
  sample, and step 4 reads each sentence the diff adds or rewrites outside the work
  item's directory against the code at HEAD, and `changelog.md` against HEAD and the
  issue. Step 3 samples each `executed` claim that is no test run, such as a search.
- **F5 What contract rule 19 leaves to this work, read.** The rule asks each commit to
  correct what stood on the old fact, by a search on each name and word the fact
  carries and by reading each sentence of the records that state the present. It
  names no step at which the whole change's facts are searched for, and no record of
  the search that a later party can run again, and its whole read reaches the records,
  so a sentence of the tree that states the old fact in other words is reached only by
  the search. It asks nothing of whether a sentence the change writes is true of the
  code at the moment it is written, and a universal that states a rule stays under it.
  #1926 took the phase's search out on the ground that the rule asks it of every change
  (F2), and F1's sentences stood after it.
- **F6 A script listing the words a diff removed, `executed`.** The probe
  `python3 <scratch>/test_tmp_removed_words.py <root>` took, for each work item of F1,
  the diff from its base to the commit the inspector withheld at, outside `agentory/`
  and `docs/experiments/`, counted as removed each word that its removed lines hold
  more often than its added lines, and ran `git grep -n -w -i -F` on each at that
  commit, leaving out the diff's added lines. It printed: #2073, 119 words and 71,732
  lines in 670 files, the template's preface and both test names not found; #2086, 1
  word ("four") and 348 lines in 140 files, both sentences found; #2082, 2 words and
  906 lines in 241 files, both READMEs not found; #2069, 1,561 words and 717,561 lines
  in 703 files, the `lib/items.py` docstring found among words such as "the" and "and".
- **F7 A search on a fact's subject, `executed`.** `git grep -c -i -w` at each commit
  of F1, outside `agentory/` and `docs/experiments/`: "grammar" at `484b496f1`, 119
  lines in 58 files; "four" or "fourth" at `4b2639c3c`, 411 lines in 150 files;
  "proofer" at `b8f026909`, 842 lines in 136 files, and "proofer" with "cold" on one
  line, 1 line, the README's; "cold" or "fresh" at `b8f026909`, 109 lines in 48 files;
  "operation" at `0da42a2d5`, 11 lines in 7 files. The name of what a fact is about
  finds a sentence that states the fact in other words, and its list runs to hundreds
  of lines.
- **F8 What the inspector's runs cost, `executed`.** The comments of #2073, #2086,
  #2082 and #2069 that hold the token totals, read with
  `gh issue view <N> --repo MichaelYcJo/AgenticSeal --json comments`: the inspector's
  runs read 15,060,002, 4,396,538, 12,622,173 and 19,288,180 cache tokens, in three,
  two, two and two runs.
- **F9 The edit hook, read.** `hooks/edit-leaves-copies.py` reads an `Edit` call on a
  work item's record and searches that work item's records alone for spans of the
  words the edit replaced. `agentory/follow-up.md` holds, for the repository owner, the
  row #1612 wrote, which sends the hook to the weighing of `skills/core/SKILL.md` *The
  rule a mechanism is kept against*.
- **F10 A count stated in other words, `executed`.** `git show c071edaad^:templates/setup/config.md` and
  `git show c071edaad^:lib/config.py`, the release branch before #2086's squash: the
  template's head said "with four exceptions", and the module docstring said "Every
  absent key but four has a default" and "`Mode` is the fourth"; #2086's inspection
  withheld where its build had changed the head alone.
- **F11 The places that state what this work changes, `executed`.** The command was
  `git grep -n -i -E 'no read of (its|a) range|makes no read|read of (a|its) range|reworded or removed|other places across the tree|census that steps|closing read|without (the )?read(ing)? (of )?its range' -- ':!agentory' ':!docs/experiments'`.
  Each line it printed:
  - `skills/implement/SKILL.md`, two lines of *A statement HEAD contradicts is fixed
    where the builder writes it, and named where it does not*: rewritten (*Scope* item
    2, `## Removes`), and one line of *3. The SDD file set*, the phase record's
    paragraph: rewritten (*Scope* item 2).
  - `skills/implement/fix-pass.md`, two lines of *The narrow set, then the read of the
    range*: rewritten (*Scope* item 3, `## Removes`).
  - `tests/text/test_a_moved_rule_leaves_its_definition.py`, two lines of
    `test_a_phase_closes_without_the_read_of_its_range`: rewritten (*Scope* item 7).
  - `skills/code-review/orchestration.md`, the paragraph opening **The fix pass then
    finds what the fixes left standing.**: it states the fix pass's read of its range
    and its sample across the tree, which the fix pass keeps, and holds.
  - `tests/skills/test_agentic.py`, the docstring saying that since #1926 a phase makes
    no read of its range: a phase still makes no read of its range under *Scope* item
    2, and it holds.
  - `tests/github/test_label_merged_on_release_branch.py` and `tests/lib/test_closing.py`
    match "closing read" for the closing readers of `lib/closing.py`, another fact, and
    hold.

  `git grep -n -F -e 'pr-body <item> --records' -e 'pr-body --records'` over the same
  paths prints the lines that state the orchestrator's run before the inspector's
  spawn and its order, in `docs/forms/the-inspection.md`,
  `docs/running/what-a-script-gates.md`, `skills/code-review/gate-to-pull-request.md`,
  `skills/code-review/orchestration.md`, `skills/code-review/pr-first-part.md`,
  `skills/code-review/scripts/pr_body.py` and three test files. A read of the fragment
  before that run makes none of them false, and each holds; the cases among them that
  pin a phrase of step 2 or of the repair's paragraph are *Scope* item 7's.
- **F12 No script reads a phase record's lines, `executed`.**
  `git grep -l -i -E 'seen red|phases/phase' -- lib skills/*/scripts hooks` lists
  `skills/code-review/scripts/run_path.py` and `skills/verify/scripts/gate_records.py`,
  which read a phase record's path and the plan's Status cell. So H1 adds a part no
  script reads.
- **F13 Where the rounds and the last phase stand, read.**
  `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step
  2: "The proofer's rounds follow the build's last phase". `agents/crafter.md` *Order
  of work*: step 6 commits and runs `agentic mutate`, step 7 runs the phase's set and
  then the `Fast checks` command, step 8 writes the phase record and commits the
  records.
- **F14 The checks of the tree a phase's commit meets, read.** `agentory/config.json`
  holds no `File length` key. `Document token ceiling` is `25000`, which
  `skills/settle/scripts/fold_check.py#past_ceiling` reports at the settle and which
  refuses no commit. `tests/behaviour/test_docs_line_wrap.py` holds the files of its
  `COVERED` list to 88 columns, `skills/implement/fix-pass.md` and
  `skills/code-review/gate-to-pull-request.md` among them, and refuses no file outside
  the list. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads each
  citation of a file's section across the tree and holds it to a heading or a bold
  lead that file has. `wc -c` (`executed`): `skills/implement/SKILL.md` 54,005 bytes,
  `skills/implement/fix-pass.md` 21,841, `agents/crafter.md` 12,968.
- **F15 The other open items of the release, `executed`.** `git worktree list` and
  `git -C <worktree> log` and `diff --stat` on each, and `gh issue view` of #2095,
  #2038 and #2076, on 2026-12-22. #2095's branch holds a frame and three commits of its
  build, which change `docs/running/the-agent-set.md` *What a spawn costs*,
  `docs/running/what-a-script-gates.md`, contract
  rule 24's item on a section read and `skills/implement/scripts/agentic.py`.
  `git for-each-ref --contains` of its frame commit lists its own branch alone. The
  worktrees of #2038 and #2076 hold their `routing.md` uncommitted and no commit past
  the release branch. #2038 asks that each text naming the table of `gaps.md`
  `## Not verified` or its cells state the blocks. #2076 asks that the parity set and
  each text and case naming it leave the plugin.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| The orchestrator searches for each fact of the whole change at one step before the preflight, and the builder's close is left as it stands | A stale sentence the search finds outside the records is rewritten after the last round, so the commit owes a verifying round or the inspector's confirmation of a fix no round read, and the builder of each later change still writes with no read | the fix of the symptom alone: the producer is the build's close (F2), and the builder's search at the last phase is read by the round the run spends anyway. Each later fix pass and repair searches its own range (F3), so a second search of the whole change reads what those searched |
| A script lists the words the diff removed and the places in the tree that still hold them, and the builder reads its list | The list runs from 348 to 717,561 lines and misses the READMEs, the preface and the test names that stated the old fact in other words (F6) | a reading guessed from words is too noisy to act on and finds none of the sentences that state a fact in other words, which `skills/core/SKILL.md` *The first value: efficient development through the AICD process* leaves to a party's reading |
| `hooks/edit-leaves-copies.py` widened to search the tree at each edit | A copy in other words, such as F10's count or F1's READMEs, holds none of the replaced spans and stays unnamed, and a `Write` call is never read | it finds only a verbatim span (F9, F10), and its weighing is the owner's row of `agentory/follow-up.md` |
| The phase's closing read of its whole range comes back, `agentic range` printing a phase's hunks and records | Each phase pays the range file with its records, 0.23M to 0.32M a phase on owlery, for a read #1926 found catching little (F2) | the two reads aim at the sentences and the facts F1's verdicts stood on, and the round still reads each hunk |
| Each phase makes the two reads for its own commits | A later phase changes code an earlier phase's sentence describes, and the earlier read stands on code that is gone, so the last phase reads it again | the last phase's read covers every phase's sentences against the code the build leaves, before the rounds that follow the last phase (F13) |
| The proofer's round searches for each changed fact | Each stale sentence it finds is a finding, which costs a fix pass and a verifying round | the builder rewrites the sentence in its own phase at the cost of the read alone, and the round then reads the rewrite |
| The read and the search are added to contract rule 19, for every agent | The framer, the proofer and the inspector pay the text on every spawn for a read only the party that writes code-describing sentences makes | the read belongs to the builder's steps, and the rule already asks the search of every writer (F5) |
| The orchestrator's read of the fragment is left out, the builder's reads covering `changelog.md` | A commit of the orchestrator's after the last builder's read, such as a records repair, leaves a sentence of the fragment HEAD contradicts for the inspection, as `1956d090c` did (F1) | the issue asks for it, the fragment is the record every pass and repair amends, and its read is one short file against the inspector's re-run (F8) |
| A repair is held by the sentence read alone, with no rule on the words it changes | A repair that adds a true clause passes, and one that adds a false clause is found only where the read reads it against every path | the issue asks for the rule, and the rule costs the repair nothing it would otherwise write |
| The two reads stand as a section of `skills/implement/SKILL.md` | The crafter opens that file by the parts `agents/crafter.md` step 1 names, and the orchestrator reads it whole before every work item's first edit, so the orchestrator pays the reads' text at a step that acts on none of it | a file of its own is opened by the two parties at the four steps that act on it, as the clause of `skills/core/SKILL.md` on a document cut by who opens it states |
| The last phase's account stands in the crafter's hand-back alone, as a fix pass's does | The hand-back reaches the orchestrator alone, so the round and the inspector cannot run the search again or see which words it took | a phase's record is the record the round and the inspector read (`docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*), and no script reads its lines (F12) |
| The inspector's step 4 read of each sentence the diff adds leaves, the builder's read standing in for it | A sentence the builder misread reaches the pull request with no party having read it against the code | the inspector is the change's independent judge, and the builder's read is a claim it reads (*Scope*, Out) |
| The rules are written under `docs/running/the-agent-set.md` *What each party writes, and when* | A reader looks for the reason beside the paragraphs on contract rule 19's search, under *One contract every agent receives, and one definition each* | the reads carry rule 19's search into named steps, and the paragraphs that give that search's reasons stand in that section |
