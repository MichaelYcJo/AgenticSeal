# Review round 1: 1797857752-command-output-is-read-short

```aicd
target: 80b526074 against 49dd3153a
```

In this record `<scratch>` is this round's scratch directory, and `<clone>`
is the round's clone of the branch at `80b526074`, made in that directory
with `git clone --no-local`. This is the first round, so no fact was carried
from an earlier round. Every verdict below was reached at the target.

The round read each of rule 24's short forms for what its step reads from
it, as *Done when* 2 asks. The two search forms name what the step reads:
the paths, or the count in each file. The section form names the section.
The class kept whole names the searches whose every line a step judges.
Four places fall short of that, and the findings below name them. The
opening sentence of the rule licenses cuts that no form names (finding 1).
The context-lines sentence sends a context search over code to a read of
each whole file (finding 2). One of the two shell forms is pinned by no
case (finding 3). The heading listing that `Read` takes its offset and limit
from lists a fenced `#` comment as a heading, so a section taken from it
ends early (finding 4).

The chain check's run over this record refused only the four open findings.
It printed no notice at a line of `frame/design.md` and no line for a
`File length` key, which `agentory/config.json` does not hold.

## Findings

### 1. Rule 24's opening sentence tells every agent to cut any command's output by a form of its own

```aicd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:411-413`, `skills/agent-contract/SKILL.md:425-426`
evidence: executed `git -C <clone> grep -n -i -e 'print less' -e 'prints less' -- agents skills docs templates agentory/threads/1797857752-command-output-is-read-short`; read `skills/agent-contract/SKILL.md:409-435`, `docs/running/the-agent-set.md:403-416`, `agentory/threads/1797857752-command-output-is-read-short/frame/design.md:12-31`, `agentory/threads/1797857752-command-output-is-read-short/frame/grounding.md:151`, `agents/proofer.md:28`
```

Why it matters: the rule opens with "Where your step acts on less than a
command prints, print less, and read the whole of what you print." The
sentence names no command and no form. It binds every agent on every spawn,
for every command it runs: a narrow test run, `gh issue view`, `git log`,
the chain check, and a file a step names with no section. An agent obeying
it decides what it will act on before it has seen the output, and cuts the
rest by a form it makes up, such as `| tail -20`.

That is the cut the frame dropped. `frame/grounding.md` `## Alternatives
dropped`, the row "A cut of each search line or of each output, such as
`| head -N` or `cut -c1-200`", drops it because it loses lines a step acted
on and fails *Done when* 2. *Done when* 2 asks that each short form name what
the step reads from it, and a cut made under this sentence names nothing.
`frame/design.md` *Scope* item 1 and H1 give the rule two forms and one
class kept whole, and neither holds this sentence. The policy root says the
same as the frame: `docs/running/the-agent-set.md:413-414` gives a narrow
test run and the plugin's scripts no form. So the policy root and the
contract say two different things about every command but a search and a
file read. The owner said on 2026-12-21 that the issue's change must not end
saying two things, and that no agent be told to read less where that risks
its work. The inspector may read this finding against *Done when* 2 as well.

The bullet's last sentence has the same reach. "A step that names a file
whole" can be read as a step that writes the word "whole". A step that names
a file and no section, as `agents/proofer.md` step 1 does with "Open
`skills/code-review/SKILL.md` and follow it", then falls under the opening
sentence, and the agent may read part of it.

The search above printed the opening sentence at one place,
`skills/agent-contract/SKILL.md:413`. A search on the sentence's words is a
sample under contract rules 12 and 19, since a statement in other words
escapes it. `frame/design.md:24` and the *Section* row at
`frame/design.md:94` state the fallback as "names the file whole". Those
two frame sentences are the orchestrator's to align once the contract's
wording is settled.

```markdown
A command's output stays in your context and is paid for on every later turn, and
it was most of what each role read through its tools. A search over more than one
file and a file opened at a section take the forms below, each of which names what
the step reads from it, and you read the whole of what a form prints.
```

In the second bullet, the last sentence becomes:

```markdown
  `-B`, `-C`) are a read of a section and take this form. A step that names a
  file and no section, or a heading that is not found, reads the file whole.
```

```aicd
verdict: fixed 970265317
answer: Rule 24's opening sentence now names the two forms it gives and says that each names what the step reads, in the round's words, and the second bullet ends "A step that names a file and no section, or a heading that is not found, reads the file whole." Search for other sentences telling a party to print less than its step acts on, `git grep -n -i -E "print less|prints less|read less|less than a command|acts on less|only the (first|last) [0-9]+ lines|first [0-9]+ lines|\| *(head|tail)" -- agents skills docs templates CONTRIBUTING.md ':!*.py' ':!*.ko.md'`, run after the fix commit: it prints a line of `docs/experiments/2026-12-10-iadd-against-vanilla/blind.sh` (an experiment's script, no agent reads it) and rule 1's `cmd | tail; echo $?` (the form rule 1 forbids), and no sentence of an agent's text. The search is a sample under contract rule 12, since a sentence in other words escapes it. The two frame sentences that say "names the file whole" (`frame/design.md` *Scope* item 1 and its *Section* row) are the orchestrator's to align, as the finding says.
```

### 2. A context search over a file with no headings, such as code, becomes a read of each whole file

```aicd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:424-426`, `agentory/threads/1797857752-command-output-is-read-short/frame/design.md:23-25`
evidence: executed `git -C <clone> grep -n -i -e 'context lines' -- agents skills docs templates agentory/threads/1797857752-command-output-is-read-short`, `wc -l skills/verify/scripts/session_cost.py` in `<clone>`; read `skills/agent-contract/SKILL.md:418-426`, `skills/code-review/SKILL.md:192-194`, `agentory/threads/1797857752-command-output-is-read-short/frame/grounding.md:51-52`
```

Why it matters: the contract says "A search's context lines (`-A`, `-B`,
`-C`) are a read of a section and take this form." The form finds a section
by its heading's words, and "a heading that is not found reads the file
whole". A Python or shell file has no heading in that sense, since its `#`
lines are comments. So `git grep -n -C3 'def close' -- lib/` becomes a read
of each matching file whole. `skills/verify/scripts/session_cost.py` alone
is 3,841 lines. That prints far more than the context search did, which is
the opposite of what the rule is for. `skills/code-review/SKILL.md:192-194`
has every round follow each call the change makes into an untouched file,
and that is the search a proofer takes.

The frame told the build to write this sentence: `frame/design.md:23-24`,
*Scope* item 1. Its measure counted 84 context searches
(`frame/grounding.md:51-52`) and did not split code from documents. So the
fix reaches the frame's sentence too. The search above printed the
sentence's statements at the contract and at `frame/design.md:23`. The
phase record and `frame/grounding.md` name context lines only as part of a
search or a count.

```markdown
  from the listing the next paragraph names. A search's context lines (`-A`, `-B`,
  `-C`) over a file with headings are a read of a section and take this form, and
  over a file with none, such as code, they stay a search's lines.
```

The same words go in place of the sentence at `frame/design.md:23-24`. The
first line of the snippet stands only where finding 4's fix is taken, and
otherwise keeps the listing's spelling as it is.

```aicd
verdict: fixed 970265317
answer: The context-lines sentence reads "A search's context lines (`-A`, `-B`, `-C`) are the search's own output and not a section read", the words the orchestrator wrote into `frame/design.md` *Scope* item 1. The phase record and the policy-root paragraph name context lines nowhere, so no other statement stands.
```

### 3. The shell form for a heading of three `#` is pinned by no case

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_the_agent_contract_holds_the_universal_rules.py:125-136`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:38-42`
evidence: executed in `<clone>` the break of the form's end pattern `/^#\{2,3\} /p` to `/^#/p` through the `Edit` tool, then `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q -p no:xdist` and `xargs bin/test -q -p no:xdist --tb=line < <scratch>/contract-readers.txt`, the list `git grep -l -F agent-contract -- tests/text tests/behaviour` printed, the edit restored after; read `agentory/threads/1797857752-command-output-is-read-short/frame/plan.md:22`, `agentory/threads/1797857752-command-output-is-read-short/frame/design.md:32-37`, `agentory/threads/1797857752-command-output-is-read-short/trail/phases/phase-1.md:10-12`
```

Why it matters: `frame/design.md` *Scope* item 2 has the contract's case pin
the forms an agent copies into a shell. The phase's *Verified by* cell in
`frame/plan.md:22` reads "the contract's case ... pins each of rule 24's
forms". The case's entry for rule 24 holds four spellings: the form for two
`#` is among them, and the form for three is not.

Claimed (`trail/phases/phase-1.md:12`): "The form for three `#` is not
pinned, since it is the same pattern with its levels listed." The form's end
pattern, `^#\{2,3\} `, is the part that differs. `trail/phases/phase-1.md:10`
names that part as what keeps a `#` comment inside a fenced block from
ending a section early, and losing the lines after it. The break put that
defect back: with `/^#/p` the form ends rule 22 at its `# the run` line. The
case passed 41 of 41 under the break, and the 17 test files that name the
contract passed 530 of 530. The docstring at lines 38 to 42 says rule 24's
forms for "a file's section from its heading" are pinned and stand whole on
one line, which holds for one of the two section forms.

```python
        (
            "`git grep -l '<words>'`",
            "`git grep -c '<words>'`",
            "`sed -n '/^## <heading words>/,/^## /p' <file>`",
            r"`sed -n '/^### <heading words>/,/^#\{2,3\} /p' <file>`",
            "`git grep -n '^#' <file>`",
        ),
```

The raw string keeps the two backslashes as the contract writes them, and the
precondition is that the contract's line keeps them too. Where finding 4's
fix changes the listing's spelling, the last line of this tuple takes that
spelling.

```aicd
verdict: fixed 970265317
answer: The entry of rule 24 in `FACTS` of `tests/text/test_the_agent_contract_holds_the_universal_rules.py` pins the form for three `#` as a raw string. Seen red with its end pattern broken to `/^#/p`, `agentic mutate skills/agent-contract/SKILL.md --replace "/^#\{2,3\} /p' <file>`" "/^#/p' <file>`" --replace "git grep -n -E '^#{2,6} ' <file>" "git grep -n '^#' <file>" --tests "bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -x -q --tb=line -p no:xdist"`, last line `agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)`; mutant 1 failed in `test_each_section_holds_its_rule[24]`. One sentence of `trail/phases/phase-1.md` states a present that HEAD no longer holds: "The form for three `#` is not pinned, since it is the same pattern with its levels listed", which was false of its own commit as the finding shows, and it stands as written.
```

### 4. The heading listing that `Read` takes a section from lists a fenced `#` comment as a heading

```aicd
severity: should
kind: unforeseen defect
location: `skills/agent-contract/SKILL.md:423-424`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py:134`, `agentory/threads/1797857752-command-output-is-read-short/changelog.md:3`
evidence: executed `sh <scratch>/test_tmp_sections.sh <clone>`, its item C; `git -C <clone> grep -n -F "'^#'" -- .`; read `skills/agent-contract/SKILL.md:284-382`, `agentory/threads/1797857752-command-output-is-read-short/trail/phases/phase-1.md:10`
```

Why it matters: the two shell forms end only at a line opening `## ` or
`### `, so a `#` comment inside a fenced block does not end them. The build
chose that pattern for that reason (`trail/phases/phase-1.md:10`). The
`Read` form takes its offset and limit from `git grep -n '^#' <file>`, which
lists every line that opens with `#`, so it lists such a comment between two
headings.

In the contract itself the listing prints `303:# the run` between `284:## 22`
and `382:## 23`. That line looks like a heading of the first level, which
ends any section. A section taken from the listing runs from line 284 to
line 302, which is 19 of rule 22's 98 lines. It loses the restore from HEAD
and the whole procedure for a clone, which a step running another commit's
code acts on. Rule 24 binds agents in a user's repository too, where the
markdown a framer opens by section often holds fenced shell blocks with
`#` comments. The search above printed the listing's spelling at the three
places this finding locates.

```markdown
  inside a fenced block does not end. `Read` takes the section by `offset` and `limit`
  from the listing `git grep -n -E '^#{2,6} ' <file>`, which leaves out a `#` comment
  of a fenced block as the shell forms do. A search's context lines (`-A`,
```

The spelling in the case becomes "`git grep -n -E '^#{2,6} ' <file>`", and
`changelog.md:3` takes the same spelling. A heading line inside a fenced
block, opening with `## `, is still listed, which is the limit the shell
forms have too. No shipped text holds one at the target.

```aicd
verdict: fixed 970265317
answer: The listing is `git grep -n -E '^#{2,6} ' <file>` in the rule, in the case's entry and in `changelog.md`. The search for each spelling of the listing, `git grep -n -E "grep -n (-E )?'\^#|\^#\{|\^#'" -- agents skills docs templates tests ':!*.ko.md'`, run after the fix commit, prints the rule's line and the case's line and no other, so the old spelling stands nowhere outside the records of other work items, `trail/phases/phase-1.md` line 12 and the round record. That line of the phase record names the old spelling as it was at its commit and stands as written. The search is a sample under contract rule 12.
```

## Confirmations

What matched: *Asked* 1, the measure first, is taken before the change, by a
method a later reader can run again, in `frame/grounding.md` F1 to F9 (read).

What matched: *Asked* 3 changes no script, and the ground holds. The scripts
the measure sampled print one line, or one verdict line for each mutant, and
were 0.2 % of command output (`frame/grounding.md:41-42`, `:72-79`, read).

What matched: what worked before still works. Rule numbers 1 to 23 keep
their headings and rule 24 is new, so no record citing a number reads
another rule. The framer's bound at `skills/implement/framing.md:292-300`
keeps its six-read bound, its citation of rule 10, `Read`'s paging and
its citation of rule 23 (read).

What matched: the case changed in `tests/text/test_the_handoff_before_round_one.py`
fails when the bound stops citing rule 24. The break took "as contract rule
24 states" out of the bound in `<clone>`, and the case failed on
`assert "rule 24" in rule` (executed, row 1 of `## Probes`).

What matched: the two shell forms print the section a step names on BSD
`sed`. The form for two `#` printed rule 22 of the contract to the next
`## ` heading, and the form for three printed *2. Able to fail* of
`skills/verify/SKILL.md` to the next heading of its level (executed, row 3
of `## Probes`).

What matched: rule 24 stands in the contract, the one place *Scope* item 1
and H1 give it, and the policy-root paragraph under *What a spawn costs*
cites it by the name H1 gives (read).

What matched: the new parameter of
`test_each_form_of_a_command_rule_stands_whole_on_one_line` holds a fact
that no other case of its group holds: that rule 24's pinned forms stand
whole on one line (read).

What matched: the suite is labelled honestly. `gaps.md:8` names the broad
run as the answerer of the full suite, the lint and the typecheck (read).

What matched: `frame/design.md` `## Removes` names what goes, and says why no
other rule goes, with what rule 24 costs against what the measure shows it
saves, as `CONTRIBUTING.md` *What a change to a gate must carry*, the item
**What it removes.**, asks of a change that adds a rule (read).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the two shell forms read the same under GNU `sed` on Linux and under the `sed` that Git for Windows ships. The round ran BSD `sed` alone, and no case runs either form. | `skills/agent-contract/SKILL.md:421-422` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| Break 1: in `<clone>`, "as contract rule 24 states" taken out of `skills/implement/framing.md:296-297` through the `Edit` tool, then `bin/test tests/text/test_the_handoff_before_round_one.py -q -p no:xdist`, the edit restored after | exit 1: `test_the_framers_definition_carries_its_opening` failed on `assert "rule 24" in rule`; 1 failed, 3 passed |
| Break 2: in `<clone>`, the end pattern of the form for three `#` at `skills/agent-contract/SKILL.md:422` changed from `/^#\{2,3\} /p` to `/^#/p` through the `Edit` tool, then `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q -p no:xdist` and `xargs bin/test -q -p no:xdist --tb=line < <scratch>/contract-readers.txt`, the edit restored after | exit 0 both: 41 passed, and 530 passed over the 17 files; no case failed on the break |
| `sh <scratch>/test_tmp_sections.sh <clone>`, a `test_tmp_*` probe run once | A: the form for two `#` printed 99 lines of rule 22, ending at the `## 23` heading. B: the form for three `#` printed *2. Able to fail* to `### 3. Bound to the tree`. C: `git grep -n '^#'` listed `303:# the run` between `284:## 22` and `382:## 23`. D: the form for three `#` named at a heading of four printed nothing. E: heading words holding an apostrophe, as rule 2's do, end the quoted pattern and the shell refuses the line. F: the form for two `#` ran past each `###` heading inside its section, as the rule says. |
