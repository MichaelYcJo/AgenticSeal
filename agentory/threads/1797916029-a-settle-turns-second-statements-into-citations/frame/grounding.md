# Grounding: a settle turns a fact stated in a second file into a citation of its home

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source and every other place links to it: the aim of step 8 and of the release checklist's citation, and why the home is a file that states the fact (row A4). A change removes the copy that stood on the old fact in the same commit: *Scope* items 3 and 4. A mechanism stays only while its catches outweigh its cost: the sentence under `## Removes` |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process* | A document is cut by who opens it and at which step, and a form two parties exchange has one home both cite: the home test of row A4. Judgment is spent where meaning is the question: no script lists candidate copies |
| `docs/layout/the-record-layout.md`, the paragraph above its first heading | A file that states a rule the index gives another home links to that home, and the copy is the defect: the index test of row A4 |
| `skills/settle/SKILL.md` *The settling session's procedure* | Steps 4 and 5 read the released work items' decisions and each promoted document's, step 7 takes a default the tree does not decide, the step after it runs each rule's `check:` targets, and the broad gate's step changes a pin that still states the old fact: where step 8 starts, how a home with no answer is taken, and where a pin a citation breaks is changed (rows A2, A3, A4) |
| `skills/settle/SKILL.md` *A settle is not a work item* | A settle keeps no log and opens no directory under `agentory/threads/`: the list stands in the pull request body alone (H1, row A8) |
| `skills/settle/SKILL.md` *Directories a person names* | The settle puts the person at most two questions, both before its first edit: step 8 asks none (row A7) |
| `skills/agent-contract/SKILL.md` *19 A change rewrites the text it amends in place, and writes nothing that goes stale* | The search on each name and word a fact carries, and the named moment that stays: the search step 8 runs and the sentence it leaves (rows A2, A3) |
| `skills/settle/rule-changes.md` *Rule changes* | The form of the row on `docs/releasing/release-checklist.md` |
| `CONTRIBUTING.md` *What a change to a gate must carry* | A change that adds a rule names what it removes or why none can go: the sentence under `## Removes`, and the failure direction and prompt budget in `frame/plan.md` *Operational impact* |

## Facts

- **The policy root is `docs/`, and the dry run's groups hold only its
  documents.** `agentory/config.json` holds no `Policy root` key, and
  `skills/settle/scripts/changed_sections.py`'s docstring reads a commit's
  places from `<policy>/<name>.md` and `<policy>/<group>/<name>.md` alone.
- **Both copies the issue names stood outside the policy root, and the
  search of their facts' words reaches them.** At `884ccd5a0`, the commit
  before #2104 and #2105, which `main` and `release/next` hold (`executed`,
  `git for-each-ref --contains 884ccd5a0`):
  `git grep -l -i "status cell" 884ccd5a0 -- docs skills agents templates CLAUDE.md CONTRIBUTING.md`
  printed `skills/implement/decisions-after-the-frame.md` among 14 paths, and
  `git grep -l -i -E "version'?s? move|moves the version|move of the version" 884ccd5a0 -- docs skills agents templates CLAUDE.md CONTRIBUTING.md`
  printed `skills/implement/orchestration.md` and
  `skills/code-review/gate-to-pull-request.md` among 19 (`executed`). Each
  fact was a released decision a group lists: #2101's `## Rule changes` row
  names `docs/running/what-a-script-gates.md` *The checks*, and #2097's rows
  name `docs/layout/the-record-layout.md`
  (`agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/frame/design.md`
  and `agentory/threads/1797904837-the-deferred-last-phase-names-its-writer/frame/design.md`,
  each under `## Rule changes`). This is what rows A2 and A3 stand on.
- **#2097 kept the fact's home in the file its acting party opens, and had the
  policy root cite it.** Its first `## Rule changes` row has
  `docs/layout/the-record-layout.md` name the writer "cited and not
  restated" from `skills/implement/sentences-against-the-code.md`, and the
  release note of v0.68.1 states the same (`executed`,
  `gh release view --json body`). This is what the order of row A4 stands
  on.
- **The plugin already names where a rule is stated.**
  `skills/settle/scripts/rules.py` holds `RULE_FILES` (`CLAUDE.md`,
  `CONTRIBUTING.md`, `agents/*.md`, `skills/*/*.md`, `templates/*/*.md`)
  under the comment "Where a rule is stated", and `rule_files` adds every
  document of the policy root. Row A3's rule files are that set.
- **A whole read does not fit one session.** The tracked `.md` files outside
  the Korean editions hold 71,281 words under `docs/`, 103,169 under
  `skills/`, 12,993 under `agents/` and 16,182 under `templates/` at
  `23f3c6bc7` (`executed`,
  `git ls-files "<dir>/*.md" | grep -v '\.ko\.md$' | xargs cat | wc -wl`).
  This is what the start of row A2 stands on, against a read of the whole
  policy root or of every rule file.
- **The paste check reads verbatim runs only.** The docstring of
  `tests/text/test_no_passage_is_pasted_into_a_second_file.py` says a
  paraphrase is not checked, and that measured against the three
  restatements #730 names it found one of three. Both copies the issue names
  were paraphrases. This is why no script lists candidate copies.
- **What produces the rounds the issue reports is the copies themselves.**
  Each round finding of #2097 and #2101 that #2111's body names was a second
  statement of a fact in another file of the repository, and the issue asks
  that such statements be removed, so the frame changes the producer as the
  issue asks.
- **The citations of the procedure's step numbers.** `git grep -l -i "settl" -- ':!agentory'`
  listed the files that mention a settle, and
  `git grep -n -i -E "(step|steps) (6|7|8|9|10|11)([^0-9]|$)|(6|7|8|9|10|11)(th)? step"`
  over them printed 56 lines (`executed`). Those that cite the settle's
  procedure are `skills/settle/SKILL.md` at step 5 (`step 11`), at step 8
  (`step 10`) and in *What the dry run shows* (`step 6`);
  `skills/implement/SKILL.md` *4. The closing memo holds only what the diff
  cannot show* (`step 6`); the comment of `tests/skills/test_settle.py` on
  the four kinds (`step 6`); the two cases of
  `tests/text/test_settle_reads_before_it_removes.py` on step 6; and
  `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py`
  (`step 11`). The other lines cite the steps of an agent's definition or
  of `skills/implement/framing.md`. The cases of
  `tests/text/test_settle_reads_before_it_removes.py` split the procedure on
  ` 4. `, ` 5. `, ` 6. ` and ` 7. ` alone, and the correction case reads
  `step(5)` and `step(11)` (`executed`, `git grep -n -E` for `split(" <n>. `
  and `step(<n>)` under `tests`). With step 8 inserted, only the citations of
  steps 8 to 11 move, which H2 lists; the `step 6` and `Step 5` citations
  hold.
- **The other places that cite or restate the procedure hold.**
  `docs/running/the-run.md` and the release checklist's paragraph on the
  judgments cite step 5, which keeps its number and its content.
  `skills/implement/orchestration.md`, `docs/checks/the-fold.md`, and the
  `agentic settle` rows of `README.md` and `README.ko.md` cite the
  procedure's section, whose heading stays. The `description:` of
  `skills/settle/SKILL.md` names what the settle is for and names neither
  step 7, the `check:` targets nor the broad gate, so it is no list of the
  steps.
- **The release checklist's paragraph and its pin.**
  `docs/releasing/release-checklist.md` *Settle what earlier releases left
  behind* restates the settling session's acts between the commands.
  `tests/text/test_settle_reads_before_it_removes.py`'s case on the
  checklist holds `settle --apply`, `skills/settle/SKILL.md` and the
  citation of *A document past its ceiling is split, never trimmed*. A
  `git grep -l -F` of five of the paragraph's other phrases printed no file
  under `tests/`, and one phrase, `proposes each document as promote or
  skip`, also stands in `docs/checks/the-fold.md` (`executed`).
- **The checks of the tree the commit meets.** `tests/behaviour/test_docs_line_wrap.py`
  holds every policy document and `skills/settle/SKILL.md` to 88 display
  columns. `agentic fold` held the 22 documents under `docs/` to the
  `Document token ceiling` of 25000 estimated tokens, none past it, at
  `23f3c6bc7` (`executed`). `skills/settle/SKILL.md` is no policy document,
  so no ceiling holds it. `tests/behaviour/test_a_cited_section_stands_in_its_file.py`
  holds each citation of a section to a heading its file holds.
- **The release's other items, read with `gh issue view` on 2026-12-22
  (`executed`).** #2111 has the framer list each statement of a fact the
  change rewrites, and changes the frame's form and the builder's search.
  #2120 makes three pairs of sentences agree and gives the agents' models one
  home, and its first pair rewrites a sentence of `skills/core/SKILL.md`
  *The first value: efficient development through the AICD process*. #2107,
  #2113, #2114, #2116, #2117, #2118 and #2119 change no file this work
  changes and no rule it reads.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| A settle reads the whole policy root for facts stated twice | Each settle reads about 71,000 words of `docs/` and searches each fact in it, and still meets a copy whose statements both stand under `skills/` only through a fact `docs/` states | The cost recurs at every settle and grows with the root, and both copies the issue names stood outside the policy root (*Facts*) |
| A settle reads every rule file whole | About 200,000 words, past what one session holds, so the read is cut off and says nothing of what it did not reach | It does not fit one session (*Facts*) |
| The search's corpus is the policy root alone | The settle finds neither copy the issue names | Both stood under `skills/` (*Facts*) |
| The step rewrites a second statement in any tracked file, docstrings, tests and `README.md` among them | The settle rewrites a code docstring, which a person changing the code reads, or a test's pin it should change at the broad gate's step | The core puts text no agent acts on in the code's docstring, and the broad gate's step already changes a pin |
| The policy root always keeps the fact | Every agent whose step acts on the fact opens a `docs/` document it opens at no other step, on every spawn | It contradicts the core's cut and #2097's own resolution (*Facts*) |
| The home is the file the order of row A4 names among every rule file, whether or not it states the fact, as the build at `7b0d1b092` let it be | The named file states none of the fact, so every line the search printed stands in a file other than the home and becomes a citation, and the fact is then stated nowhere while each citation points to a file that lacks it | It leaves the fact no source, against `skills/core/SKILL.md` *The rule a mechanism is kept against*, and step 9's `check:` targets do not read whether a cited section states what cites it (round 1's finding 3) |
| Step 8 writes the fact into a home that states none of it, then turns every statement into a citation | The settle writes, in the words of one statement, a statement no work item's design gave into a file such as a `docs/` document, and each agent whose file held the fact then opens that file at its step | It turns a step meant to remove copies into one that authors a rule's statement in a new file. Where the target is the index's document, it is the policy root keeping the fact, which the row *The policy root always keeps the fact* drops. Moving a fact into a file that lacks it stays a work item's design |
| The oldest statement keeps the fact | The home falls in a file no party opens at the step it acts on the fact | Age says nothing of who reads the fact |
| A script in the dry run lists candidate copies, such as shared runs shorter than the paste check's | It lists a heading against the sentence that cites it, and misses a copy in other words | A paraphrase is not read by a word window (*Facts*), and the core keeps a judgment of meaning out of a script |
| A check refuses copies at the commit that writes them | The same refusal at each work item's commit, of the same false matches | The same reason as the script above |
| The new step goes after step 5, as step 6 | Five more places move: *What the dry run shows*, `skills/implement/SKILL.md`, the comment of `tests/skills/test_settle.py` and the two step-6 cases of `tests/text/test_settle_reads_before_it_removes.py` | The order of step 8 among steps 6, 7 and 8 changes nothing it reads or finds |
| A record under the settle's branch holds the list | The settle leaves a file the next settle removes | A settle keeps no log and opens no work item (`skills/settle/SKILL.md` *A settle is not a work item*) |
| The release checklist's paragraph adds the new act to its account | Each later step added to the procedure makes the checklist's account one act short again | It adds a second statement of the procedure in the work that removes them |
