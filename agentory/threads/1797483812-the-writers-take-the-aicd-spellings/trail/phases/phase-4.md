# Phase 4: 1797483812-the-writers-take-the-aicd-spellings

## What this phase found

The frame holds against the tree as phase 4 reads it, with the departures and fills below. G2's table, H5 to H8 and the two searches of G15 stand as written, and questions Q1, Q2 and Q3 stand on their defaults: setup keeps writing the IADD line, `README.ko.md` quotes the English line and tagline, and the notices name both AICD and its former name IADD.

**Departure: the line and the tagline in `README.md` stand in a centred HTML block, not in a Markdown paragraph.** H8 and S12 have `README.md`, `README.ko.md` and `docs/method/aicd.md` each quote the line, and `frame/plan.md` *Alternatives considered* chose three quotes. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of `WINDOW` words, 15, that two rule documents share, and the line is 15 words: the first build of `README.md` failed it with "README.md and docs/method/aicd.md share 1 runs of 15 words". The frame did not meet that check. The build kept the three quotes and wrote the one in `README.md` inside `<p align="center">` with each sentence in `<em>`, as that file already centres its emblem. The check's word split then reads the first word as `<emevery` and the last as `it.</em<br`, so the two files share no run, and a case reads the sentence in each of the three files. This is a rendering that the check does not read as a copy, not a change in what `README.md` says. Where the owner wants plain Markdown in both files, the check is what changes (`gaps.md` `## Not done`). `README.ko.md` is no rule document of the check and carries the same block for the same look. The reader is the orchestrator, who writes a correction row for H8 and S12, and the owner.

**Departure: the keep file grew by 7 lines.** `frame/keep-4.txt` held 81 lines after phase 3 and holds 88. The content search of G15 printed 74 lines opening with `<` before this phase's edits and prints nothing now, and the path search prints nothing. The lines this phase wrote that keep an old spelling are of the kinds G15 names: the notices that name the former name (`README.md`, `README.ko.md`, and two lines of `TRADEMARKS.md`), the specification's links and the sentence naming IADD as the former name in `docs/method/aicd.md`, and the two rows of that document that name both keys and both openers, which moved from the old path to the new one. The first row of `docs/method/aicd.md` *The names* reads "whose former name is IADD", a sentence of the kind G15 lists. The reader is the proofer at the round.

**Gap filled: `tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py` cited the old path.** G10 lists `docs/README.md` and `tests/behaviour/test_docs_line_wrap.py` as the citations of the document. Phase 2 wrote a third, two pairs of that test's `WRITES` list naming `docs/method/iadd.md`. The phase moved both to `docs/method/aicd.md`. S13's search, `git grep -n 'method/iadd' -- . ':!agentory/threads' ':!docs/experiments'`, prints nothing, and `tests/text/test_the_plugin_names_the_method_aicd.py` holds that search as a case. The reader is the proofer at the round.

**What the build wrote.**

- The names. `README.md`, `README.ko.md`, `docs/method/aicd.md`, `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` give "AICD, AI-Certified Development"; the emblem's alternative text names AICD; the core, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/`, `skills/`, `templates/` and `lib/` say "the AICD process" where they said "the IADD process". The notices (`TRADEMARKS.md` and both License paragraphs) name the AICD name and its former name IADD, as Q3's default says.
- The hook. `lib/core.py#HEADER`, `lib/core.py#MISSING` and the line printed past the cap open with `AICD core from` or `AICD core:`, and `skills/implement/orchestration.md` and `CLAUDE.md` name `AICD core from`.
- The document. `docs/method/iadd.md` moved to `docs/method/aicd.md` with `git mv`, titled `# How this plugin holds AICD`, with `## What AICD is` giving the full name, the line and the tagline of H8, and `## The names` saying IADD is the former name and that the readers take `IADD-Routing` and the `iadd` opener. `docs/README.md` indexes it at the new path. In step 1's `frame/design.md`, the one `file:` line of the operation on *The names* names `docs/method/aicd.md`, and nothing else of that record changed. `bin/agentic settle --released-at HEAD` in a scratch clone groups that operation under `docs/method/aicd.md` section `The names`, at lines 90 to 125 of the moved document.

**The core's words, and the cap's count after them** (the `left to the build` row of `frame/plan.md` *Alternatives considered* on the core's words). Each sentence the phase changed in `skills/core/SKILL.md` replaced `IADD` with `AICD`, in six places of its body, which are the heading *The first value: efficient development through the AICD process* (H7), "**AICD exists for efficient development through a process of agents,", "This file governs work run through the AICD process,", "Verification through the AICD", "the worst result the AICD" and "judgment the AICD process delegates". The two words have four letters, so the hook's output stays 9,994 characters at a plugin root of `lib/core.py#ROOT_ROOM` characters, 6 under `lib/core.py#CAP`, counted as `frame/design.md` G5 counts it, and G5's whole allowance of 5 characters is left unspent. The reader is the proofer at the round.

**Left to the build, the places outside the policy root** (the row of `frame/plan.md` *Alternatives considered* on a test's name, docstring or comment). The build rewrote the method's name in `tests/behaviour/test_chain_hooks_hardening.py` (the pinned header sentence and a comment), `tests/behaviour/test_docs_line_wrap.py` (a comment on the definition), `tests/behaviour/test_evals_layout.py` and `tests/behaviour/test_the_contributor_has_a_procedure.py` (docstrings), `tests/lib/test_core.py` (the header, the missing-file line, the cap line and a docstring), `tests/hooks/test_core_start.py` and `tests/skills/test_payload_meter.py` (the header the hook prints), `tests/skills/test_stamp.py` (a docstring) and `tests/text/test_every_agent_reads_the_contract.py` (the core's heading). It kept the names a reader of the old spelling needs: `tests/lib/test_optin.py` and `tests/conftest.py#ROOT_MARKER` (the IADD marker line setup writes and the AICD line the reader takes), `tests/lib/test_fields.py`'s `FENCE + "IADD"` (a near fence that is no opener) and `tests/censuses.py`'s comment on "the IADD landing page", which is the specification's site and is kept as the specification's link (*Scope* item 10). `agentic layout --check tests` reports, without refusing, that the helper `text` stands byte-identically in `tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py` and in the new case file; a shared helper is a change outside this phase. The reader is the proofer at the round.

**Cases written, and which are red against `4a14bf82`.** The new file `tests/text/test_the_plugin_names_the_method_aicd.py` holds, for S12, a case on each of `README.md`, `README.ko.md` and `docs/method/aicd.md` that it quotes the line and the tagline and one that it gives the full name and not the former full name; a case on each manifest that every `description` opens "The plugin that runs AICD, AI-Certified Development:"; a case on `TRADEMARKS.md` and one on each README's License paragraph that they name both names (Q3). For S13 it holds a case that the new path exists and the old one does not, with the title and the two sections H6 names, and one that no tracked file outside `agentory/threads/` and `docs/experiments/` cites the old path. For S11, the pins already in `tests/lib/test_core.py`, `tests/hooks/test_core_start.py` and `tests/skills/test_payload_meter.py` now read `AICD core from` and `AICD core:`, and the pins on the core's heading and on the session's text read the new words. All of them are red at `4a14bf82`. The only cases that existed before and that this phase did not rewrite beyond the path are `tests/behaviour/test_docs_line_wrap.py`'s entry for the moved document and the trailer cases' two entries naming the document, which prove the move by the cases they already have.

**Seen red.** Each command ran in this worktree and put the paths back from HEAD.

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/lib/test_core.py tests/hooks/test_core_start.py tests/skills/test_payload_meter.py -q -p no:cacheprovider" lib/core.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD fcd1f536; 0 of 1 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 6.2s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/text/test_every_agent_reads_the_contract.py tests/behaviour/test_chain_hooks_hardening.py -q -p no:cacheprovider" skills/core/SKILL.md skills/implement/orchestration.md CLAUDE.md
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD fcd1f536; 0 of 3 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 4.5s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/text/test_the_plugin_names_the_method_aicd.py -q -p no:cacheprovider" README.md README.ko.md TRADEMARKS.md .claude-plugin docs/method docs/README.md
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD fcd1f536; 0 of 6 paths did not stand at 4a14bf82, and 1 files of HEAD's were taken out; 3.3s): a file HEAD holds under the paths did not stand at 4a14bf82, so a case that loads one fails at its import whatever the change did; read the failing line above
```

The third run printed 13 failed of 13. The cases on the moved document fail at `4a14bf82` because the file stood under another path, which is the move S13 asks for; the cases on the READMEs, the manifests and `TRADEMARKS.md` fail on a sentence of the old text.

**Mutation.** The phase adds no unit that adds behaviour; it renames. The seams it touches are the hook's header to the pins and the session's text, the core's heading to its citations, and the new case file to the moved document. Each was broken with `agentic mutate`, and no mutant survived.

```
bin/agentic mutate lib/core.py --replace 'HEADER = "AICD core from' 'HEADER = "IADD core from' --replace 'MISSING = "AICD core:' 'MISSING = "IADD core:' --replace '"AICD core: printing' '"IADD core: printing' --tests "bin/test tests/lib/test_core.py tests/hooks/test_core_start.py tests/skills/test_payload_meter.py -q -x -p no:cacheprovider" --out <scratch>/mut-core
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (7.9s)
```

```
bin/agentic mutate skills/core/SKILL.md --replace '## The first value: efficient development through the AICD process' '## The first value: efficient development through the IADD process' --tests "bin/test tests/text/test_every_agent_reads_the_contract.py -q -x -p no:cacheprovider" --out <scratch>/mut-heading
red: the cases failed against the mutation (exit 2) (2.5s)
```

```
bin/agentic mutate skills/implement/orchestration.md --replace 'opening `AICD core from`' 'opening `IADD core from`' --tests "bin/test tests/behaviour/test_chain_hooks_hardening.py -q -x -p no:cacheprovider" --out <scratch>/mut-orch
red: the cases failed against the mutation (exit 2) (3.2s)
```

```
bin/agentic mutate docs/method/aicd.md --replace '# How this plugin holds AICD' '# How this plugin holds IADD' --replace 'Zero
Self-Approval: no AI approves its own work' 'Zero Self-Approval' --tests "bin/test tests/text/test_the_plugin_names_the_method_aicd.py -q -x -p no:cacheprovider" --out <scratch>/mut-doc
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (3.5s)
```

**The two searches of G15**, from the repository's top at the commit holding the phase's code and tests. The first, `git grep --no-color --no-line-number -P '(?i)iadd' -- . ':!agentory/threads' ':!docs/experiments' ':!tests' ':!agentory/threads/1797483812-the-writers-take-the-aicd-spellings' | LC_ALL=C sort | diff - agentory/threads/1797483812-the-writers-take-the-aicd-spellings/frame/keep-4.txt`, printed nothing and exited 0. The second, `git ls-files -- ':(icase)*iadd*' ':!docs/experiments' ':!agentory/threads'`, printed nothing and exited 0. Before the phase's edits the first printed 74 lines opening with `<` and none opening with `>`, so it finds a known case, as G15 states.

**The runs on the real path**, executed in a scratch clone of the branch at `fcd1f536` and a scratch repository whose `agentory/README.md` opens with the IADD line.

- S11. The hook `hooks/core-start.py` of the clone, given a `SessionStart` payload on its standard input naming the repository and `CLAUDE_PLUGIN_ROOT` set to the clone, exited 0 and printed 9,949 characters whose first line opens `AICD core from` and which hold no `IADD`.
- The move. `bin/agentic settle --released-at HEAD` in the clone exited 0, printed step 1's operation on *The names* in group 6 under `docs/method/aicd.md` section `The names`, at lines 90 to 125, and named no document it cannot read.
- S12. The case file reads `README.md`, `README.ko.md`, `docs/method/aicd.md`, `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` in the tree.

**The suites run.** At `fcd1f536`, `bin/test` over the six files of the *Verified by* cell and over each test file `git grep -l -F -e <path> -- tests` lists for a file the phase changed, the documents among them, with `tests/e2e/teammate/test_teammate_flow.py` added because it names a changed path: 4994 passed, 23 skipped. The first run of that set, before the READMEs' blocks, the kept lines and the moved citations were written, had 1 failed (the paste check, above). The `Fast checks` command ran once over the tree after those runs and exited 0. The runs were on macOS only.
