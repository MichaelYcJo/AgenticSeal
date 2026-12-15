# Phase 1: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

## What this phase found

The frame held against HEAD: rule 22 was the highest number in `skills/agent-contract/SKILL.md`, and the paragraph **Bound each call, not the reading.** stood as G7 reads it. No `chosen` row or handover was left unkept, and no gap of the frame was filled.

Choices taken from `left to the build` rows, read by the proofer of round 1:

- Rule 23's title is `Keep shell reads inside your three directories, and open no saved result`, because the first wording, 106 columns wide, failed `tests/behaviour/test_docs_line_wrap.py`'s limit of 88 on a heading. Judged against H1, which fixes the number and the `## 23 <title>` shape and leaves the title.
- `FACTS[23]` pins `Read`, `Grep` or `Glob` as one spelling and the redirect `cmd >"<scratch>/out.txt" 2>&1; echo $?`. Pinning `Read` alone passed its own deletion case, since the body names `Read` twice, so the pinned spelling is the three-tool phrase. Judged against `tests/text/test_the_agent_contract_holds_the_universal_rules.py`'s rule that a pin deleted is caught.
- The narrowed shell form stands in the paragraph's one sentence on the large file, ahead of the sentence that sends a file outside the three to `Read` and cites `contract rule 23`. The paragraph keeps `sed -n` and `rule 10`.

Each further place that offers a shell read or a saved result, searched by `git grep -E` of the backticked `wc -l`, `sed -n`, `cat`, `head`, `tail`, `less`, and of `tool-results`, `saved output`, `output too large` over `agents`, `skills`, `docs`, `templates` after the change: the hits are the paragraph this phase changed, the policy paragraph it wrote, `agents/framer.md` line 145 (a label's example, inside the repository) and comments of scripts under `skills/*/scripts/`. No other text offers a read the rule forbids. This is a sample, as the plan's row says.

`skills/implement/framing.md` is in the record layout's list of files whose change writes a process row, so `changelog.md` ends with `### Process changes`.

Seen red, rule 23's pins against the contract as the frame's commit held it:

```
bin/agentic red --from 69582c20 --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q -x -k each_section_holds" skills/agent-contract/SKILL.md
agentic red: red (exit 2 with the paths as 69582c20 holds them, exit 0 at HEAD cc7acde2; 0 of 1 paths did not stand at 69582c20, and 0 files of HEAD's were taken out; 1.6s)
```

Mutation claim: the run broke `skills/agent-contract/SKILL.md`'s rule 23 twice, once in the three-tool phrase and once in the redirect form, under the contract's case file.

```
bin/agentic mutate skills/agent-contract/SKILL.md --replace '`Read`, `Grep` or `Glob`' '`Read`' --replace 'cmd >"<scratch>/out.txt" 2>&1; echo $?' 'cmd; echo $?' --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q -x"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (2.1s)
```

Suite, narrow, at cc7acde2: the phase's *Verified by* set, `bin/test` over `test_the_agent_contract_holds_the_universal_rules.py`, `test_the_handoff_before_round_one.py`, `test_every_agent_reads_the_contract.py`, `test_a_moved_rule_leaves_its_definition.py` and `test_docs_line_wrap.py`, 162 passed; `bin/agentic rules --check` exit 0; `uvx ruff check` exit 0 and `uvx ruff format --check` on the case file clean. No further case reads the three changed documents beyond that set. The seam run is the paragraph above: the contract file is the one seam, between the contract and its case.
