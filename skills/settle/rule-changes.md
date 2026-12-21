# settle, the rule-change form

Whoever writes or reviews a design's `## Rule changes` opens this file, and
so does the settling session before step 4 of `skills/settle/SKILL.md` *The
settling session's procedure*, where it reads each group's designs. It holds
the form of the section, the shape of a rule and its check line, and the
index each document is picked from.

## Rule changes

A design's `## Rule changes` states each rule its work adds, changes or
removes, and the work's build writes each into the policy root in its own
pull request (`skills/implement/SKILL.md` *Document layout*). The section
holds a table with the header `Rule` and `Document`, one row for each rule:

| Rule | Document |
|---|---|
| the decision in one sentence | `docs/forms/the-round-record.md`, the heading *The round record* |

- The `Rule` cell states the decision and holds no text of the document: the
  document holds the one copy of the text, which the build writes.
- The `Document` cell names the document, a `.md` file of the policy root,
  `agentory/config.json`'s `Policy root` key (`docs` when absent), or of one
  of its groups, `<policy root>/<name>.md` or
  `<policy root>/<group>/<name>.md`, picked from the index (*The index*
  below), and the heading the build writes the decision into, at any level.
  A new document has no heading yet, and the cell says it is new.
- A rule on a document whose row in the index names a `.ko.md` edition has
  its row name both editions, and the build writes both: a check line stays
  English in both. Whether the two editions state the same rule is review's
  to read: the proofer's at the design's review, and the owner's at the
  settle's pull request.
- A work that changes no rule writes no table: one sentence says so.
- No script reads the section. Whether a row states what the build wrote is
  the proofer's judgment at stage 2 of a round, which reads a row the diff
  does not hold as a departure from the frame. The settling session opens the
  section of each design the dry run lists (`skills/settle/SKILL.md` *The
  settling session's procedure*).

check: tests/text/test_settle_reads_before_it_removes.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py

## The no-change block

A section that holds nothing, `## Removes` and `## Not verified` among them,
may hold the no-change block alone: `- nothing` with the reason in its one
field `why:`, which the block may leave out. The reason is the proofer's to
read: no script uses it, so none refuses a block that lacks it. A first line
that opens like it and is not it, such as `nothing - <why>` or `- Nothing`, is
no block: the reader of `## Not verified` names the line as one it did not
read and takes it as prose.

## A rule has one shape

**A rule has one shape: the rule, its grounds, and, where a case holds it,
the line naming that case.** The text of a rule in a document opens with the
rule as one bold sentence and gives its grounds as prose. Where a case holds
the rule, the text ends with one check line, which stays English in every
edition. A rule no case holds carries no check line, and review reads it.

- A check line is a shown line of a rule file whose text, after any leading
  spaces, starts with `check: `, lowercase, one space after the colon.
- It names one or more targets separated by single spaces.
- A target is a file of the repository, an eval case directory
  `evals/behaviour/<agent>/<case>/` holding `case.yaml`, or a marker:
  lowercase letters, digits and hyphens, carried by at least one test as
  `@pytest.mark.rule("<marker>")`.
- A marker names the tests of a rule whose test drives a script that can
  refuse a commit or fail a required pull-request job. Every other rule names
  files.
- Only the exact shape above is read. A line that opens like a check line
  and is not one, the label in another case, under emphasis, behind
  Markdown block markup, with a space before the colon, in the plural or as
  the word `Enforced by`, is named at its line as not read and refused for
  nothing; whether it meant a check line is review's to judge.
- A check line is one line. A target wrapped onto the line below is not
  read, and nothing names it, since the line below is prose: a check line
  naming more targets than a wrapped line holds is written past the wrap.
- A check line is refused at its line for a value holding `::`, a comma or
  an em dash, a path that is no file of the repository, and a marker no
  test carries.

**A file every spawn preloads carries no check line.** That is each agent
definition, `agents/<name>.md`, and each skill its `skills:` list names,
such as `skills/agent-contract/SKILL.md`. Every spawn that preloads such a
file pays for each line in it, and no agent acts on one. A rule there that a
case holds is still held by it. A person changing such a rule finds most of
its cases by `git grep` on the file's name, such as `crafter.md` or
`agent-contract`, since a case often builds the path from its parts, and the
eval cases among them under `evals/behaviour/`. `agentic rules --check` reads
these files as it reads every rule file, and a suite case refuses a check
line in any of them.
check: tests/text/test_every_agent_reads_the_contract.py

**What this plugin checks, and what it does not.** It ships `agentic rules --check`
(`skills/settle/scripts/rules.py`), which reads every check line in a rule
file, refuses one the grammar refuses, wherever the line stands, and names
one it did not read. Whether a target really enforces its rule, whether a rule with
no check line has a case it should name, and whether two rules contradict
each other, it cannot read, and review reads them.

## The index

**`<policy root>/README.md` is the index: one table row per topic, naming
its file.** A row names its documents as backticked paths, a `.ko.md`
edition on its English edition's row. A framer picks each document from it.
A group of the policy root is a directory directly in it that a row names a
document of, as `<policy root>/<group>/<name>.md`; a directory no row names a
document of, and anything below a group, is not read. Where the index
exists, `agentic fold` refuses a document of the policy root or of one of its
groups that no row names, one named on two rows, and a row that names none.
A settling session that creates the policy root writes the index with it,
and after the removals `--apply` names the row each new document is owed.
check: tests/skills/test_fold_check.py
