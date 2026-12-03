# Review round 2: 1796312032-the-settle-and-remaining-skills-audited

```iadd
target: f25a85515, fixes e637ab761..f25a85515
```

This is the verifying round over round 1's fix. The range from round 1's
target `e637ab761` to `f25a85515` holds round 1's record (`bb8af43a6`), the
fold of round 1's two decisions into the frame (`132911f9d`), the fix
(`6ec15d6d9`) and the fix pass's close blocks (`f25a85515`). The range holds
no merge, and `8452f2ae7`, the release branch's tip the spawn names, is an
ancestor of the target (`git merge-base --is-ancestor`, exit 0, executed).
The round worked in a `git clone --no-local` of the branch worktree. The
code it reviewed is the fix's diff of `skills/writing-style/SKILL.md`,
`skills/writing-style/outside-the-review.md` and
`skills/legacy-parity/SKILL.md`. It read the fold's diff of the three files
of `frame/` and the fix's diff of `changelog.md` as records a later step
acts on.

The round read `routing.md`, `frame/design.md`, `frame/plan.md`,
`frame/questions.md`, `gaps.md` and `changelog.md` whole at the target, the
three phase records, and `trail/rounds/round-1.md` with its close blocks.

Carried from round 1, not established again: its confirmations of phases 1
to 3 over the rows F1 to F36, H1, H2 and S2 to S7, since the fix changed
none of the files those confirmations read beyond the three files named
above; where `skills/implement/orchestration.md` sends the orchestrating
session to `skills/legacy-parity/SKILL.md`, which G15 now gives and this
round opened at `skills/implement/orchestration.md:581-584`, under the
heading *What the answer writes* at `:498` with no heading between. The fix
pass's counts are claims this round did not run: `bin/test tests/text
tests/behaviour -q` at `6ec15d6d9` (1081 passed, 19 skipped) and the other
files the rows of phases 2 and 3 list (2711 passed). The narrower runs
under `## Probes` are what the round ran.

The fix replaces no mechanism, is of no race, carries no mutation run, and
neither finding of round 1 holds a `recurs:` line, so none of the lists
`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*
has a fix owe applies to either close. Each close was read against the
class its finding names, as *Confirmations* states.

The fold's sentences were read against the target. F17's and F33's last
cells, A4's failure scenario, the rows A13 and A13b, the paragraph of
*Phases* on the fix pass, the bullet of *Operational impact* on the English
section, the H2 exception for the lead of *다른 팀에 답할 때*, the sentence
G15 gained and the line of `frame/questions.md` on A13 to A13b each state
what the target holds. The fix pass's runs that *Phases* asks for are the
claims carried above.

The rows of `gaps.md` `## Not verified` name the broad gate at the commits
of phases 1 to 3 and the sentences phases 1 to 3 rewrote, and no row names
the fix's commit or its sentences. The broad run is the orchestrator's at
HEAD whatever commit a row names, and the row on what an agent writes under
a rewritten text is answered by the owner's choice that no eval comparison
runs for #1772, so no reader of those rows acts otherwise for the fix. The
round opens no finding for it (`gaps.md`, `## Not verified`).

The fix adds and changes no case, so no case is weighed under
`skills/code-review/SKILL.md` *The record*, and no `seen red` claim stands
to read.

## Findings

None.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the English rule at `skills/writing-style/SKILL.md:334-339`
keeps its lead **Hedge only what you did not verify.** as H2 has it, names a
reply to another team as its one exception, which words even what the
writer verified as observed, and cites
`skills/writing-style/outside-the-review.md` *다른 팀에 답할 때* for the
reason and the English form. The Korean rule at
`skills/writing-style/SKILL.md:118-120` names the same exception and cites
the same section. The lead of that section at
`skills/writing-style/outside-the-review.md:84` names both rules and no
longer says it overrides the sentence rules. The paragraph on a reply in
English at `:103-107` gives the source before the claim, the verified
conclusion worded as observed ("from what we can see, a request that sets
both flags is rejected"), the closing act, and the bare assertion it is not
written as. Item 8 of *스스로 점검하는 법* at `:362` stands as F17 keeps it.
So the writer of an English reply meets one reading in the rule, in the
section's lead and in its English paragraph, which is what F17's last cell
and A13 state (read).

The finding's own search, `git grep -n -F -e '관측 종결어미' -e 'Hedge only'
-e '확신의 정도' -- . ':!agentory/threads'`, run again at the target, printed
`skills/writing-style/SKILL.md:112`, `:118`, `:334` and `:362` and
`skills/writing-style/outside-the-review.md:84`, as the close's answer
lists them (executed). The bullet at `outside-the-review.md:87`, which the
finding also named, gives the Korean endings and a reason that holds in any
language, and the English paragraph now carries that reason's English form,
so it reads one way. The search is a sample under contract rules 12 and 19,
since a statement in other words escapes it. The statements that a section
adds and never replaces, the `description` at
`skills/writing-style/SKILL.md:7-8`, item 0 at `:353` and the opening of
`outside-the-review.md` at `:16-17`, stand as F17 keeps them, and the
exception now stands in the rule of each language they defer to. Both new
citations resolve through the case of G3, as the probe under `## Probes`
printed. The sentence of `changelog.md` on the exception names the rule of
each language and the English form, which the target holds (read).

```iadd
confirms: round-1#2
```
What holds: the opening of `skills/legacy-parity/SKILL.md:15-30` now says
"Each agent below opens this file by its own definition:", keeps the five
items as they read, and adds a paragraph after the list naming the session
that orchestrates the work, which has no definition and opens the file
where `skills/implement/orchestration.md` *What the answer writes* sends it
to *Recording the comparison* and to ask the user where no original
resolves. That matches F33's last cell as the fold left it. No sentence of
the opening says that a list holds every party, so the session that reviews
a migration at a person's request through `skills/code-review/SKILL.md:29`,
which the finding also named and the fix did not add, is left out by no
closed list (read).

The fix took its own wording in place of the paste-ready paragraph. The
close's reason holds: the paste-ready paragraph ended in a colon after the
session's clauses, so the five items under it would have read as continuing
the session's sentence. The fix keeps the colon on the agents' sentence and
gives the session a paragraph of its own (read).

The class was searched again: `git grep -n -i -E` for "each party", "every
party", "opens this file", "is read by", "이 파일을 연" and "caller" over the
files of G1 printed the agents' sentence of
`skills/legacy-parity/SKILL.md:15`, the reader sentence of
`skills/commit-pr-convention/SKILL.md:14`, which names whoever writes a
commit, a pull request or a branch name, the opening sentences of the
supporting files of `skills/settle/`, which each name who opens the file and
at which step, `skills/parity-setup/SKILL.md:17`, and lines on other
facts. None states a closed list of a file's readers (executed). The search
is a sample under contract rules 12 and 19. The citation of *What the
answer writes* resolves, as the probe printed. The sentence of
`changelog.md` on `legacy-parity` names the agents by their definitions and
the session beside them, which the target holds (read).

What matched: the fix's added lines in `skills/` hold no em dash, arrow or
middle dot, and the command of G5 printed nothing and exited 1 (executed).
`git diff --stat e637ab761 f25a85515 -- agents skills/core
skills/agent-contract` printed nothing, so S7 holds for the fix (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate, the full suite, the repository-wide lint and the typecheck at the target; the round ran the modules under `## Probes` alone (contract rule 2) | the target | the orchestrator, at its broad run, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| What an agent or a session writes under the sentences the fix rewrote; no run starts one for this work | `gaps.md` `## Not verified` | the repository owner, as `gaps.md` names for the sentences of phases 2 and 3 |

The round leaves nothing open. What comes due is the orchestrator's runs on
the real path, then its broad run, in the order
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket* gives them, and the inspector's spawn after them.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_a_language_section_of_writing_style_opens_alone.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py tests/text/test_the_rules_have_one_owner.py -q` at the target | 232 passed, 1 warning, exit 0; the warning names `skills/code-review/SKILL.md:387`, a file of the other part, as round 1 found it |
| `bin/test tests/skills/test_payload_meter.py -q`, the one module of `git grep -l -e 'writing-style' -e 'legacy-parity' -- tests ':!tests/text' ':!tests/behaviour'` outside `tests/censuses.py` and `tests/skills/test_chain_check.py` | 46 passed, exit 0 |
| `test_tmp_citations.py` in the round's clone, which calls `cited_in` and `resolves` of `tests/behaviour/test_a_cited_section_stands_in_its_file.py` over the three fixed files, run once with pytest | printed `skills/writing-style/SKILL.md` 119 and 338 citing *다른 팀에 답할 때*, `skills/writing-style/outside-the-review.md` 84 citing *Hedge only what you did not verify.*, and `skills/legacy-parity/SKILL.md` 28 citing *What the answer writes*, each read and each resolving; 1 passed |
| `bin/agentic rules --check` | exit 0 |
| The command of G5 | printed nothing, exit 1 |
