# Phase 1: 1797320445-iadd-is-defined-twice

## What this phase found

The frame held as its tree statements stood at `f0ad3b7a`; no correction row exists, no `chosen` row or handover was unkeepable, and no departure from the frame was made. The phase edited the two documents of the policy root directly, as `frame/design.md` *Grounding* and `## Rule changes` state, and added no case, so no `seen red` or mutation claim stands: the document governs nothing and `frame/plan.md` *Alternatives considered* rejects a case that pins its spelling. A rename or a move is not part of the phase, so no seam of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* is touched.

Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*, judged against `frame/design.md` *Scope* items 1 to 4 and read by the proofer of the round:

- The specification is cited as a link to `https://github.com/MichaelYcJo/iadd-workflows` and by the path `spec/iadd.md`. `tests/censuses.py` *ALLOWED_DOMAINS* holds `github.com`, and no check reads a citation under `spec/`, so the suite passes it (the run below).
- The title is "How this plugin holds IADD". No file cites the title (`frame/design.md` G8, read again by `git grep -n -i -e "IADD definition"`), and the specification cites the path.
- `docs/README.md` *docs/method/* names the specification by its repository and not by a link.

Further places beyond G8's searches, a sample: `git grep -n -i -e "IADD definition" -e "defines IADD" -e "defined by this" -e "method's" -- . ':!agentory/threads' ':!docs/experiments'` printed `README.md` ("the method's name", which holds), the sentence "no product takes the method's name" of the same document, which holds, a comment of `tests/behaviour/test_docs_line_wrap.py` on what #1651 wrote, which holds, and unrelated uses of the word in `skills/verify/scripts/session_cost.py`, `tests/censuses.py`, `tests/skills/test_rules.py` and `tests/test_censuses.py`. No further place said that this plugin's document defines IADD or that a record form is the method's.

Scenarios, read at HEAD (`eb1c6e75`).

S1, the title and the opening paragraph of `docs/method/iadd.md`:

> # How this plugin holds IADD
>
> IADD is defined by the specification, `spec/iadd.md` of [`MichaelYcJo/iadd-workflows`](https://github.com/MichaelYcJo/iadd-workflows). This document is this plugin's account of how it holds IADD: the principles it stands on and the source of each, the names of its three layers and of its parts, and the document that owns the form of each record. The plugin takes from the specification what serves it, and the specification binds nothing here. This document governs nothing itself. Each principle names the file that states it, and that file is the rule.

The row `IADD` of *The names*: "the method the specification defines; *the IADD process* is what a product does with one issue, from the routing question to the final inspector's verdict".

S2, the row of the `iadd` block: "a fenced block whose info string is `iadd`, the form of every block a script reads fields in; a record form of this plugin, whose form `docs/forms/the-round-record.md` *The round record* owns". No sentence of the document calls a record form the method's.

S3, `docs/README.md` *docs/method/*:

> A person who wants to know how this plugin holds IADD opens this. IADD is defined by the specification of `MichaelYcJo/iadd-workflows`, which the document names. No agent acts on it: each principle it states names its source, and an agent reads the source.

The row: "how this plugin holds IADD, where IADD is defined, the principles the plugin stands on and the source of each, the names of its three layers and of its parts, and which document owns the form of each record of a work item".

S4: `git diff --name-status HEAD~1 HEAD` of the code commit printed `M docs/README.md` and `M docs/method/iadd.md`, no rename; the path of H1 stands.

Runs, each at `eb1c6e75`, exit read directly:

- the `Fast checks` command of `agentory/config.json` (`uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`): exit 0. `agentic rules` printed one `not read` line for `skills/agent-contract/SKILL.md:343`, a file this phase does not touch.
- `uv run --no-project tests/run_tests.py -q tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/test_censuses.py tests/behaviour/test_this_repository_passes_its_own_checks.py`: exit 0, `348 passed, 1 warning in 16.92s`; the warning is `skills/code-review/SKILL.md:503`, untouched.
- `git grep -n -e "This document defines IADD" -e "the method this document defines" -e "and so the method's" -e "set beside another tool's" -- . ':!agentory/threads/1797320445-iadd-is-defined-twice'`: exit 1, no line. A sample, as the plan says.

## The broad gate's failure at 611166c9

The broad gate failed at `611166c9` on `tests/text/test_no_passage_is_pasted_into_a_second_file.py::test_no_pair_of_rule_documents_shares_a_run`: the row of `docs/method/iadd.md` in `docs/README.md` *docs/method/* copied 18 words of the document's opening paragraph, and the narrow set of the phase did not include that case file. A gap of the phase, repaired in a new commit: the row now says "how this plugin holds IADD, and where the specification that defines IADD stands; the document's own sections list what else it holds", which keeps `frame/design.md` *Scope* item 4 (the index describes the document as the plugin's account and names where the method is defined) and copies no passage. Judged against `docs/layout/the-record-layout.md`, which the case's message cites.

Runs after the fix, exit read directly: `uv run --no-project tests/run_tests.py -q` over that case file, `tests/behaviour/test_docs_line_wrap.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py` and `tests/behaviour/test_this_repository_passes_its_own_checks.py` exited 0 with `128 passed, 1 warning`; the `Fast checks` command exited 0. The broad gate is not run here and stays the orchestrator's.
