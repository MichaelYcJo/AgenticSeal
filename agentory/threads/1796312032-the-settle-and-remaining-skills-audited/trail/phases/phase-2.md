# Phase 2: 1796312032-the-settle-and-remaining-skills-audited

## What this phase found

**The frame held for this phase.** Each sentence F13 to F21 quotes stood at `192711651` as quoted. The lines G6 lists stood as G6 says, and the case of S6 read the first paragraphs as G7 says (read). Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**The two bold leads *Scope* item 2 names were rewritten without their signs** (A14 of `frame/plan.md` *Alternatives considered*, and the paragraph under its *Phases* that has phase 2 rebuild the choice; the words are the build's, L1):

- `skills/writing-style/SKILL.md` *완전한 문장으로 쓴다*: the lead now reads **압축체, 명사 나열, 전보문을 쓰지 않는다.** Commas take the middle dots' place, as for every other list of items in the file.
- `skills/writing-style/SKILL.md` *은어와 압축 한자어를 풀어쓴다*: the lead now reads **새는 것은 낱말이 아니라 추상 한자어 명사화라는 한 부류다.** The dash introduced the name of the class, so the name now stands inside the sentence as what the class is.

Each lead keeps its opening words. `git grep -n -e '압축체' -e '새는 것은 낱말이' -- . ':!agentory/threads'` printed only the two leads where they stand, so no file cites either (executed at `cd935d4d5`, the rebuild's commit).

**Lines G6 lists that match no kind *Scope* item 2 names were left as they stand (L3).** `frame/plan.md` *Alternatives considered*, L3, leaves the build to find these lines. *Scope* item 2 has each one named here and left as it stands:

| Line at `ec69b308d` | Why it matches no kind |
|---|---|
| `skills/writing-style/SKILL.md:28`, the header row `\| 글 \| 파일명·행번호 \| 이유 \|` | A column header labels a column. It states no rule and no reason, and it is no column that shows a bad or a literal form |
| `skills/writing-style/SKILL.md:240`, the `좋음` cell `the inspector's inspection · the proofer's round record · the crafter's labels` | A cell of a column that shows good forms. It states no rule and no reason, and only the columns headed `나쁨` and `직역` are named as kept |

**Readings the build took of kinds the frame names.** Each is the build's reading of *Scope* item 2 and H2:

- `skills/writing-style/SKILL.md:223`, the header `나쁨 (분류·기법)`, is read as a cell of the column headed `나쁨`, so it keeps its sign.
- The blockquote at `skills/writing-style/SKILL.md:132` was read as a sentence in the file's own voice and not as a bold lead, so it was rewritten. It opens with `>`, and `tests/behaviour/test_a_cited_section_stands_in_its_file.py#sections` takes as a lead only bold that opens a paragraph or a list item. Its two dashes enclosed an inserted phrase, the form that *영어를 옮길 때는 구조를 버리고 뜻만 가져온다* rule ① names.
- Where a dash followed a bold lead that opens a list item, as in *용어는 실물을 확인하고 고른다* and *스스로 점검하는 법*, the bold text stands as spelt. A colon or a comma now stands after it.
- The kept lines are fenced blocks (`skills/writing-style/SKILL.md` lines 69, 91 to 93, 149 and 150, 172 to 175, and 206 to 210, the circled numbers among them), and the signs inside code spans at lines 83 and 146. Each is a kept kind of *Scope* item 2.

After the build, `git grep -n -e '—' -e '→' -e '·' -e '↔' -e '「' -e '」' -- 'skills/writing-style/*.md'` printed exactly the lines named in the two lists above (executed at `cd935d4d5`).

**F13: the case of G3 reads each citation the phase wrote.** A probe, `test_tmp_citations.py` in the builder's scratch directory, ran `tests/behaviour/test_a_cited_section_stands_in_its_file.py#cited_in` and `#resolves` over the two files at the working tree that `54fada9d5` committed. It listed 18 citations, and each one resolved (executed). 15 of them are this phase's, the citations F13, F14, F15 and F17 wrote. The other three cite `skills/implement/SKILL.md`, `skills/core/SKILL.md` and `skills/code-review/orchestration.md` and stood before the phase. At `192711651` none of those citations stood in a spelling the case reads, since a corner bracket is no italic. The citation *먼저 무엇을 쓰는 글인지 정한다* would dangle against the old heading. The case's fixture `test_a_renamed_heading_leaves_its_citation_dangling` is what shows the case can fail (read). The opening of `skills/writing-style/outside-the-review.md` names five sections of the other file, so it now holds them as a list, each item the path and the heading, because the case reads only an italic that follows its path.

**Wording choices taken from L1** (`frame/plan.md` *Alternatives considered*, L1; the reader is the round that reads the phase):

- F14: "표에 있는 다른 글의 문체를" counts nothing. The second sentence cites `skills/writing-style/SKILL.md` *먼저 무엇을 쓰는 글인지 정한다* for its table.
- F15: the `PR 본문` row's reason cell and item 1 of *스스로 점검하는 법* each say that they hold for "직접 짓는 본문", and that `skills/writing-style/outside-the-review.md` *PR 본문에만 해당하는 것* governs a work item's body. The row's label and its `쓰지 않는다` stand.
- F16: the old reason went. In its place the build wrote a reason of its own: both endings belong to speech, so in writing they read one step less formal. A sentence also says that the rule holds for every text of the table, a conversation among them. That reason is the build's claim. No text of the tree stated a reason for the rule beyond the sentence F16 removed, and the round reads it.
- F17: the exception follows the list of *확신의 정도를 문장에 담는다* as its own paragraph. The lead of the blockquote in *다른 팀에 답할 때* now says that the section follows the exception that section states.
- F18: the lead reads **이 규칙은 어떤 검사도 지키지 않는다.**
- F21: the English form stands at the end of *다른 팀에 답할 때*, after its example. It is a Korean sentence that carries the bullet's two English examples, as A3 gives the language of what the build writes outside the English section. Each other part of the two bullets was already a rule of the section it repeated: the addressee and the correction line, the premises left unquestioned, the option not argued down, and each point of the conversation bullet. So nothing else moved.
- *Scope* item 2: a list of items now takes commas. A dash between two clauses now takes a period. Under the Korean rule ④ of the file, the label of a list item now takes a colon. The arrows of *확신의 정도를 문장에 담는다* and the English bullet **Hedge only what you did not verify.** are now verbs. The arrows and dots of the example in *은어와 압축 한자어를 풀어쓴다* are now "A 대신 B" pairs.

**The renames of H1 are renames and add no behaviour, so no case was written and no mutation run is owed** (`skills/verify/SKILL.md` *The narrow command still has to be able to fail*, the row for names or places only). Census at `ec69b308d`: `git grep -n -e '먼저 —' -e '구성 규칙 —' -e '이전 →' -e '리뷰·PR·리포트' -e '무엇을 쓰는 글인가' -- . ':!agentory/threads'` printed nothing and exited 1. `git grep -n -e '먼저 무엇을 쓰는 글인지 정한다' -e '바뀌기 전과 후를' -e '글의 문체와 구성' -- . ':!agentory/threads'` printed the three headings and the citations of the first (executed). The code spans `## 먼저` and `## 구성 규칙` still name the first two headings, and the case of S6 passed. Each other change of the phase is prose (the *Prose only* row).

**No case reads words this phase rewrote (*Scope* item 5).** `tests/text/test_the_rules_have_one_owner.py` holds two strings absent from `skills/writing-style/outside-the-review.md` and holds it to name `## Removes` and `## Operational impact`, all in *PR 본문에만 해당하는 것*, which the phase did not change. `tests/behaviour/test_chain_hooks_hardening.py` reads the frontmatter for `NOT for:` and `commit-pr-convention`, which stand. No case was changed (executed, below).

**No keep file line was added, changed or removed.** The phase has no keep file, and `frame/keep-1.txt` reads no file of `skills/writing-style/`.

**The runs (executed at `ec69b308d`; the same runs at `54fada9d5` and at `cd935d4d5`, the rebuild's commit, gave the same counts).**

- `bin/test tests/text tests/behaviour -q`: 1081 passed, 19 skipped. The case of S6, `tests/text/test_a_language_section_of_writing_style_opens_alone.py`, and the case of S1 are among them.
- `bin/test <files> -q` over the files `git grep -l -e 'writing-style' -- tests ':!tests/text' ':!tests/behaviour'` lists, `tests/censuses.py` and `tests/skills/test_payload_meter.py`: `tests/censuses.py` is a module that collects no case (`bin/test tests/censuses.py --co -q` printed "no tests collected"). It was run through `tests/test_censuses.py`, which imports it, together with the meter's 46 cases: 271 passed.
- The run of `tests/behaviour` printed the warning phase 1 names, on `skills/code-review/SKILL.md:387`. That file belongs to the part on `skills/code-review/`, so this phase left it.
- S3 holds for this phase's diff: `git diff 192711651 HEAD -- skills/writing-style | grep '^+' | grep -nE '#[0-9]+'` printed nothing and exited 1 (executed).
