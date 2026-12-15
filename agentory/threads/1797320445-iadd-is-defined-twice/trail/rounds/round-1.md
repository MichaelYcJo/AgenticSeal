# Review round 1: 1797320445-iadd-is-defined-twice

```iadd
target: 5451579b against release/next
```

This is the work item's first round, so it carries no fact from an earlier round. Every answer below was reached at `5451579b`, with the base read at `f0ad3b7a`.

## Findings

No finding. The round read the issue with its three owner comments of 2026-11-28, the diff of `docs/method/iadd.md` and `docs/README.md`, both documents whole at the target, and the specification the new opening cites, `spec/iadd.md` of `MichaelYcJo/iadd-workflows` at `b3088b9b`, fetched into the round's scratch directory with `gh api`.

The comment of `tests/behaviour/test_docs_line_wrap.py:222`, "The IADD definition (#1651), written wrapped and in at birth.", still names the document by its old title. It labels the entry by what #1651 wrote. A person who edits that list reads it, and no party acts on it at a step, so the round opens no finding on it (`skills/code-review/SKILL.md` *The record*, the bullet on a case that holds no fact the frame states).

## Confirmations

What matched: the change does what the issue asks, as the owner's comments leave it. The third comment leaves the plugin's description of its relation to IADD to the plugin. The third *Done when* line asks that both tools cite the specification. At the target, `docs/method/iadd.md:1-10` titles the document "How this plugin holds IADD", says that IADD is defined by `spec/iadd.md` of `MichaelYcJo/iadd-workflows`, and says that the specification binds nothing here. `docs/method/iadd.md:98` names IADD as "the method the specification defines". `docs/method/iadd.md:108` calls the `iadd` block "a record form of this plugin", which matches the specification's *8. Products* row for `agentic`, read in the fetched `spec/iadd.md`. Executed: `gh api repos/MichaelYcJo/iadd-workflows/contents/spec --jq '.[].path'` printed `spec/iadd.md` and `spec/iadd.ko.md`, so the cited path exists. Executed: `git grep -n -i -E "IADD definition|defines IADD|this document defines|method this document|docs/method/iadd|iadd-workflows|the method's|definition of IADD|IADD is defined" -- ':!agentory/threads'` and `git grep -n -E "IADD ?정의|정의.*IADD|IADD.*정의"` printed no sentence outside the diff's own lines that says this plugin defines IADD. Beside those lines they printed `README.md:29` ("It is the method's name"), which the specification's *7. Names* bears out, the site's domain in `.claude-plugin/plugin.json`, `README.md`, `README.ko.md` and `tests/censuses.py`, and the test comment named under `## Findings`. These searches are a sample, since a claim worded otherwise escapes them. Read: the sections that stayed, *What IADD is*, *The principles*, *The names*, the Korean names and *The record forms*, read whole at the target. None of them says the document defines IADD, and none contradicts the specification's *1. What IADD is*, *4. The principles* or *7. Names*.

What matched: what worked before still works. The diff changes two documents and no code. The path `docs/method/iadd.md` stands, which the specification's *8. Products* table cites. No heading the tree cites was renamed: `git grep` for the old title printed only the test comment above. Read: `tests/behaviour/test_docs_line_wrap.py:43` sets the limit at 88 columns. Executed: `awk 'length>80'` over both files printed no line the diff adds outside a table row. Among the prose lines it printed only `docs/method/iadd.md:71`, at 87 columns, which the diff does not touch.

What matched: the diff touches no seam of the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names them. It moves no unit, and it removes, moves or narrows no case, so no break is owed. The path promise S4 is held by the `COVERED` entry of `tests/behaviour/test_docs_line_wrap.py:223`: `test_prose_stays_within_the_wrap_limit` opens the file and fails where it is gone (read at `tests/behaviour/test_docs_line_wrap.py:271-274`). Promises S1 to S3 are held by reading, as `frame/plan.md` *Alternatives considered* chooses, on the ground of `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest*. This round read each of them at the target.

## Nits

| What differs | Location |
|---|---|
| S4's *Verifiable how* names `tests/behaviour/test_this_repository_passes_its_own_checks.py` *Test_agentic_fold* as the case that holds the path. `agentic fold` refuses an index row that names no document (`skills/settle/scripts/fold_check.py:217-227`). A move that also changes the index row passes it, so it does not hold S4. The case that fails on any loss of the file is the `COVERED` entry of `tests/behaviour/test_docs_line_wrap.py:223`. | `agentory/threads/1797320445-iadd-is-defined-twice/frame/design.md` *User scenarios & acceptance* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (full suite, repository-wide lint, typecheck) at the branch head, labelled `unverified` in `gaps.md` `## Not verified`, which is an honest label: the round ran none of the three | `agentory/threads/1797320445-iadd-is-defined-twice/gaps.md` *Not verified* | the orchestrator |

## Probes

| Command | Result |
|---|---|

No probe and no break ran. Reading settled each question, and the diff touches no seam.
