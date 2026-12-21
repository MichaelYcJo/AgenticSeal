# Phase 1: 1797857752-command-output-is-read-short

## What this phase found

The frame held at HEAD for every row this phase builds. Each `chosen` row and handover was built as stated: rule 24 stands after rule 23 under H1, the contract's case pins its forms, the framer's bound cites it, and the policy root states it. No statement of `routing.md` or of a frame line was contradicted.

Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*, each read by the proofer against `skills/agent-contract/SKILL.md` and `frame/design.md` *Scope* item 1.

- **A10, the rule's heading and wording.** The heading is `## 24 Print a search's paths before its lines, open a file at its section`. The rule has three bullets, one for each row of *User scenarios & acceptance*: *Search*, *Section* and *Whole*. A last sentence sends a short form's long output to the scratch file rule 23 names.
- **A10, the pattern that ends a section in the shell form.** A heading of two `#` is read by `sed -n '/^## <heading words>/,/^## /p' <file>`, and a heading of three by `sed -n '/^### <heading words>/,/^#\{2,3\} /p' <file>`. The end pattern lists the levels from two up to the heading's own and never `#` alone. A `#` comment inside a fenced block of a section, as the one in rule 22's `the run` line, would otherwise end the section early, and the step would lose lines. I ran the second form over `### 2. Implement test-first, and let each rule name its test` of `skills/implement/SKILL.md` and over rule 22 of the contract on the machine's BSD `sed`, and both printed to the next heading. The form prints the next heading's line too, which the rule says by "to the next heading" and no step acts on.
- **A10, the `Grep` tool's paths mode.** The rule names none. The forms are shell commands and `Read`, the two an agent copies or calls the same way in each of the four measured roles, and the rule says nothing of a tool that a definition's `tools:` list may not hold.
- **A10, the description of the row in the contract's case.** The rule's entry in `FACTS` reads "the command forms an agent copies into a shell to print a search's paths or counts before its lines, and to open a file at a section, and the listing of a file's headings that `Read` takes its offset and limit from", with the four spellings `git grep -l '<words>'`, `git grep -c '<words>'`, the `sed -n` form for two `#`, and `git grep -n '^#' <file>`. The form for three `#` is not pinned, since it is the same pattern with its levels listed.

Gaps of the frame filled, each read by the proofer.

- The frame's *Rule changes* row names the document and no `check:` line, and `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test* has a rule the work states end with one. The policy-root paragraph ends with `check: tests/text/test_the_agent_contract_holds_the_universal_rules.py`, the case that pins rule 24's forms. The contract carries no check line of its own (`skills/settle/rule-changes.md` *A rule has one shape*).
- The one-line case of rule 22 became `test_each_form_of_a_command_rule_stands_whole_on_one_line`, parametrized over rules 22 and 24. A sed or `git grep` form wrapped across two lines runs as two commands, which is the fact the case holds for rule 22. `test_a_form_wrapped_across_two_lines_is_caught` stays on rule 22 alone.
- The paragraph of the case's docstring that counted its pinned facts begins "The facts below are pinned" and names rule 24's, so it states no count (contract rule 19).
- The policy-root paragraph is wrapped to 88 columns after its first write, in the second commit of the phase. `tests/behaviour/test_docs_line_wrap.py` read 94 columns on a line of the first.

Departure from the frame: none.

**A8: each text of `frame/design.md` *Scope* item 4 read against rule 24, and the places past F13's sample.** None disagrees, so none is rewritten. I read each at HEAD beside the rule.

- `skills/verify/SKILL.md` `executed` ("read the full output") and *Procedure* step 3 ("read the FULL output"). The output is the output of the command that was run, and rule 24's forms are commands that print less, so the label and the rule say one thing: run the short form, read what it printed.
- Contract rule 23's item on a long output stands. Rule 24 ends by sending a short form's output that still passes what the harness shows to that item, and rule 23's subject is a read outside the three directories.
- Contract rule 10 stands. The call that prints the chosen files' lines depends on the paths the first call printed, which is the serial call rule 10 allows.
- Contract rules 12 and 19, `skills/code-review/SKILL.md` (the finding's `git grep -n -F` command), `skills/implement/fix-pass.md` (the `git grep` of a fix pass's sample), `agents/inspector.md` and `skills/implement/framing.md` (the search for another place and the search written into a cell): each step judges every matching line, which is the class rule 24 names as whole.
- `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*: the search's whole output is compared with a keep file, a search kept whole.
- `skills/verify/agentic-mutate.md` (each mutant's file holds the cases' whole output): the reader opens the file for the failing case and its line, which is a section read of a file of its own.
- `agents/crafter.md` *Order of work* steps 1 and 5 and `skills/implement/framing.md` *Order of work* step 1: each names sections and reads the file whole where a heading is not found, which is rule 24's section form.

Places past F13's sample, found by a second search, a sample under contract rule 12: `git grep -n -i -E` over `agents`, `skills`, `docs/running`, `docs/forms` and `templates/records`, first for `\bgrep\b|\bsed\b|\bawk\b|\bcat\b|\| *(head|tail)|read (the )?(whole|entire|full|complete)|in full|whole log|full log|each line|every line|every matching|\bprints? ` and then for `line range|by range|line numbers|a range of|offset|paging|pages it|tail -|head -|-A [0-9]|-C [0-9]|context lines`, with the paths of the first printed before its lines. Of the places they printed that tell a party how to read a command's output, the ones not named above are these: `skills/verify/SKILL.md` *Capture once, filter locally* (`tail -8` of a test run's captured output), which the frame leaves as it stands (*Out*); `agents/inspector.md` and `agents/proofer.md` lines that read each line of a record or of `trail/gate.md`, which are reads of a file the step names whole; and `skills/code-review/gate-to-pull-request.md` and `skills/implement/orchestration.md`, which are the orchestrator's (*Out*). None disagrees with rule 24. The sample does not reach a sentence that states how to read output in other words than those, and no list makes the class whole.

Census of the places that state the shell form the framer's bound held: `git grep -n -F "sed -n"` over `agents` and `skills` printed the two forms of `skills/agent-contract/SKILL.md` (rule 24) and no line of `skills/implement/framing.md`, so no statement of a shell form for part of a file stands outside the contract. `agents` and `skills` are the paths searched, and the search is a sample under contract rule 12.

Seen red, rule 24's cases, against the files as `f71a017fb` holds them, with the new cases at HEAD:

```
bin/agentic red --from f71a017fb --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_the_handoff_before_round_one.py -q --tb=line -p no:xdist" skills/agent-contract/SKILL.md skills/implement/framing.md docs/running/the-agent-set.md
agentic red: red (exit 1 with the paths as f71a017fb holds them, exit 0 at HEAD 496a6b109; 0 of 3 paths did not stand at f71a017fb, and 0 files of HEAD's were taken out; 0.7s)
```

The failures are `test_each_section_holds_its_rule[24]`, each `test_deleting_a_pinned_phrase_is_caught[24-…]`, `test_each_form_of_a_command_rule_stands_whole_on_one_line[24]`, `test_no_pin_is_its_own_heading`, which finds no heading for 24, and `test_the_framers_definition_carries_its_opening`, whose failing line is `assert 'rule 24' in …`.

Mutation claim over the contract, two mutants in one call: the `sed -n` form wrapped across two lines (mutant 1), and `git grep -c '<words>'` replaced by words that hold no form (mutant 2). Mutant 1 fails in the one-line case on `assert ["`sed -n '/^... /p' <file>`"] == []`, the case that holds the form's line, and mutant 2 fails in the case that holds the form's words.

```
bin/agentic mutate skills/agent-contract/SKILL.md --replace "/^## /p' <file>`" "/^## /p'\n  <file>`" --replace "or `git grep -c '<words>'` where" "or the count where" --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -x -q --tb=line -p no:xdist" --out "<scratch>/mutants-contract"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

Seams touched, read by the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* and broken by the run above: the contract's numbering against `docs/running/the-agent-set.md` (rule 24 has a heading and the retired list holds no 24, which `test_the_sections_are_numbered_from_one_without_a_gap_or_a_repeat` reads), and the citation `contract rule 24` of `skills/implement/framing.md` (read by `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, which passes, and by the bound's case, red above). I broke neither a second time, since the cases on both sides ran in the suites below.

Suites run at `7527c7df9`, one command for the plan row's cases and one over the further files of `tests/text` and `tests/behaviour` that name a file the phase changes, listed by `git grep -l -E "agent-contract|framing\.md|the-agent-set|the-agent-contract" -- tests/text tests/behaviour`:

```
bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/text/test_the_handoff_before_round_one.py tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q
180 passed, 1 warning in 1.77s
```

The further files ran in one command through `xargs bin/test -q --tb=line < <the list>`: 715 passed and 2 failed before this phase's records, and 717 passed after them. `tests/behaviour/test_docs_line_wrap.py` named the 94-column line the second commit wraps. `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview` named this work item as having no `gaps.md`, which the closing commit writes. The warning is `skills/code-review/SKILL.md:516`, a file this phase does not change. `tests/skills/test_payload_meter.py` ran as the payload's case: 46 passed. The `Fast checks` command ran over the tree after those runs: ruff, the format check and `agentic layout --check tests` passed, and `agentic rules --check` printed `all 234 check lines in 83 rule files hold.` and a "not read" line at `skills/agent-contract/SKILL.md:355`, which stands in rule 22's text and which this phase does not write.

The contract grows from 24,025 bytes at `f71a017fb` to 25,878, 1,853 bytes in every spawn's payload. The suite over the whole tree, the repository-wide lint and the typecheck are the broad gate's, as `gaps.md` records.
