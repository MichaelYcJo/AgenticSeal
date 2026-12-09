# Design: a Rule changes operation whose from matches only the start of a line

## Grounding

The tree as read at `47f179673`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/checks/the-fold.md` *The fold, and what tells it from a deletion* | Within a group, the latest design that states a rule decides it, and an earlier operation it restates is superseded and not applied. This is the sentence the settling session follows when it drops the earlier `to` (G1), and the operation under *Rule changes* amends it. |
| `skills/settle/SKILL.md` *The settling session's procedure* | Step 2 runs the dry run at every settle, and step 4 writes each section as its group's latest decision and takes out an operation the latest one restates. *Scope* item 4 amends step 4, and the naming goes into the dry run because step 2 runs it at every settle (`plan.md` *Alternatives considered*). |
| `skills/settle/rule-changes.md` *Rule changes* | A `from` is the text as the design's framer read it, and it is located with runs of whitespace collapsed. The new reading locates each `from` the same way (*Scope* item 1). |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | The new line is a report that refuses nothing. The dry run and the draft keep their exit codes, and whether two `to`s can both stand is the settling session's judgment. |

**G1, the producer, `executed`.** A scratch repository was built from the issue's description: `docs/rules.md` has a section `The rule` that ends in the line `check: a.py`. Two designs were committed in this order. `1700000001-earlier` changes `check: a.py` to `check: a.py b.py`, and `1700000002-later` changes `check: a.py` to `check: a.py c.py`. `python3 -I skills/settle/scripts/settle.py --root <repo> --released-at HEAD` lists both operations in one group as `from found, to not found`, and no line of its output connects the two. `--draft` printed `placed 2 of 2 operations in docs/`, exited 0, and wrote `check: a.py c.py b.py`. So the draft keeps what the earlier `to` added. What drops `b.py` is step 4 of the settle, which reads the later `to` as the group's latest decision and takes the earlier operation out as superseded. The producer therefore lies in the repository: the settle's rule, and a dry run that does not say the later `from` quotes what the earlier one quotes. The probe repository is `<scratchpad>/1796827007-rule-change-from-matches-a-line-start/framer/issue-repo/`.

**G2, `read`, with the search `executed`.** The issue names `lib/rule_changes.py#apply_op`, but the function stands in `skills/settle/scripts/rule_changes.py`. It places one operation in the text it is handed, and it keeps no record of what an earlier operation wrote. `git grep -n "apply_op"` at the commit read lists `skills/settle/scripts/settle.py` as its one caller outside tests, in the draft.

**G3, how often a `from` covers only part of a line, `executed`.** `test_tmp_from_shapes.py`, in the scratch directory, ran over a `git clone --no-local` of the tree. For each of the seven commits that `git log --diff-filter=D -- 'agentory/threads/*/frame/design.md'` lists, it read the designs that commit removed and their merge order (`rule_changes.py#order`). It then located each `change` and each `remove` with a `from` in the policy document as the commit's parent held it. That gave 222 operations. 188 were located; of those, 41 cover whole lines, and 147 begin or end inside a line. That is 78%, and most of them are one sentence of a wrapped paragraph or one cell of a table row. Read literally, the issue's first *Done when* names those 147.

**G4, two `from`s that quote one text, `executed`.** The build's reading, `rule_changes.py#same_text` at `7a2358ae2`, was run over each of G3's seven settles: `python3 -I skills/settle/scripts/settle.py --root <clone> --released-at HEAD` from a `git clone --no-local` of the branch, with `<clone>` a second clone checked out at the settle's parent, and `test_tmp_same_text_pairs.py`, which reads the same groups through `settle.py#survey` and calls `same_text` on each two operations of a group. It names seven pairs of work items, from seven pairs of operations, whose `from`s match overlapping characters of the pre-settle document. All seven are in the settle `8b937562f`, and the other six settles give none. The probe outputs are under `<scratchpad>/1796827007-rule-change-from-matches-a-line-start/framer-2/`. The first frame's probe, `test_tmp_original_overlap.py`, listed ten pairs that touch one physical line without sharing characters. It stopped at the first earlier operation it met on the same line and skipped a `from` its section held more than once, so ten is a lower bound. Each of those ten changes a different cell of one table row, or a different sentence of one line, so they are independent edits. Three of the seven pairs stand on `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, among `1796098499-a-new-subject-lives-in-its-own-module`, `1796125880-a-failure-only-under-load-is-not-new` and `1796268559-the-checks-clone-the-release-that-composed-the-records`. The first and the third `from` quote the sentence that opens with `` `agentic gate --record <item>` appends there``, and the second quotes its tail. The first `to` adds a `grew:` line, the third adds a `plugin:` line without that line, and the second adds the `failing in one run of two` lines. `git show 8b937562f:docs/checks/the-pull-request-check.md` holds all three (`read`), so that settle merged them by hand. This is the issue's case in prose.

**G5, `executed`.** `test_tmp_overlap.py` replayed each release's draft and kept track of the text each placement wrote. A later `from` that lands on only part of such text was found 22 times in 222. Most of these are a later design editing one sentence of text that an earlier design added, quoted from the earlier `to`. Those are restatements that the settle is right to read as the latest decision.

**G6, structural assumption, `read`.** In `skills/settle/scripts/settle.py`, the reading that builds each group has the group's operations in merge order and the working tree's text of each place. The draft reads the groups the dry run built. The dry run prints each group's operations, then its `unordered:` lines. A line computed with the groups therefore reaches both outputs without a second reading.

**G7, `executed`.** `agentory/config.json` has no `File length` key, so no check of the tree limits `skills/settle/scripts/settle.py`, which `wc -l` gives as 2311 lines. `Document token ceiling` is 25000, and `wc -w docs/checks/the-fold.md` gives 2146 words. The rule change adds one sentence to that document.

**G8, `executed`.** `git grep -n -i "restates\|superseded"` at the commit read lists these settle texts that state the superseded rule: `docs/checks/the-fold.md` (twice), `skills/settle/SKILL.md` (step 4 and step 11), `skills/settle/draft.md` (twice) and the docstring of `skills/settle/scripts/settle.py`. *Scope* item 4, item 5 and the *Rule changes* operation amend step 4, the judgment paragraph of `skills/settle/draft.md` and the-fold's sentence. The other places stay as they are. Step 11 lists the superseded operations, and a pair named on a `same text:` line holds none. The draft paragraph of the-fold, the `What it prints` paragraph of `skills/settle/draft.md` (which *Scope* item 5 extends) and the docstring all say that the draft writes a superseded operation, which is still true. `git grep -n "same text:"` prints nothing, so the label is new.

**G9, `executed`.** `test_tmp_own_rule_change.py` read this design through `rule_changes.parse` and got one `change` with no error and no unread line. `apply_op` placed it in `docs/checks/the-fold.md` as it stands.

## Scope

1. In `skills/settle/scripts/rule_changes.py`, beside `unordered`, a reading over one group's operations in merge order. It gives each pair of operations, from two work items, whose `from`s match overlapping text of the working tree's document. An operation takes part where it has a `from`: a `change`, or a `remove` with a `from`. Each `from` is found with `pattern` in the lines its place spans, the same lines the dry run's `from found` reads. Every occurrence counts, and two matches overlap where they share at least one character of the document. The pair carries the line where the shared text begins.
2. `skills/settle/scripts/settle.py`: the reading that builds each group adds item 1's pairs. The dry run prints one H1 line for each pair under its group, and `--draft` prints the same lines (*User scenarios & acceptance*). Neither changes an exit code or anything it writes. The module docstring's paragraphs *The dry run is the timeline* and *`--draft` writes the released operations as they are written* say what is printed.
3. The *Rule changes* operation below amends `docs/checks/the-fold.md`. The settle writes it into the policy root.
4. `skills/settle/SKILL.md`, step 4 of *The settling session's procedure*: an operation named on a `same text:` line restates nothing of the earlier one. The section keeps what each `to` adds, and where the two cannot both stand, the code decides between them, as it decides where the code has moved past a decision.
5. `skills/settle/draft.md` *What `--draft` writes*: the bullet *What it prints* names the `same text:` lines, and the paragraph on what the settling session judges names them beside what an earlier operation it restates leaves standing.
6. `skills/settle/rule-changes.md` *Rule changes*, in the bullet on `from`: a framer who changes text that another pending design's `from` also quotes, and who means to replace what that design's `to` writes, quotes that `to`. Otherwise the settle names the two operations and keeps what each adds.

Out of scope:

- `apply_op` and its placement are unchanged. A `from` that equals neither a whole line nor a whole paragraph is named only where another work item's `from` quotes the same text. G3 measured the literal reading at 147 of 188 past operations, and `frame/questions.md` Q1 asks whether the narrowing holds.
- The pull request check (`skills/code-review/scripts/chain_check.py`) is unchanged (`plan.md` *Alternatives considered*).
- A `from` that is stale against text an earlier settle has already written. No operation of the release quotes that text, so no pair names it. Only Q1's literal reading would name it.
- Two operations of one design are not compared with each other. One design is one decision, written together by one framer.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| The issue's case | Given two released designs whose `change` operations both have `from: check: a.py` on one section, the earlier with `to: check: a.py b.py` and the later with `to: check: a.py c.py`. When `agentic settle` runs, its group prints one H1 line naming the earlier work item, the later one and the line of `check: a.py`. When `agentic settle --draft` runs, it prints the same line, still writes `check: a.py c.py b.py`, and exits 0. | a case of the settle's suite over a git history, and the run on the real path in `plan.md` *Phases* |
| A later design that restates the earlier one | Given the later `from` quotes the earlier `to` (`check: a.py b.py`), which the working tree does not hold. The dry run prints no `same text:` line, and the group lists both operations as it does today. | a case of the settle's suite |
| One line, no shared text | Given two operations of two work items that change different cells of one table row, or different sentences of one line, so their `from`s share no character. No `same text:` line is printed. | a case of item 1's reading |
| One design's two operations | Given one design with two operations whose `from`s overlap. No `same text:` line is printed. | a case of item 1's reading |
| An operation with no `from`, or one not found | An `add`, a `remove` with no `from`, or an operation whose `from` its place does not hold in the working tree, takes part in no pair. A place missing from the working tree gives no pair. | a case of item 1's reading |
| A `from` the section holds twice | Each occurrence is read, and a pair is named where any occurrence overlaps the other operation's match. The draft still prints this operation as `not placed`, as it does today. | a case of item 1's reading |
| An unordered pair | Given two overlapping operations whose commits no ancestry orders. The group prints its `unordered:` line and the `same text:` line, which names the two in the order the group lists them. | a case of the settle's suite |
| Local mode | Given a local `agentory/` root. The groups read the same way, and the same lines are printed. | a case of the settle's suite |
| Older designs and older plugins | Designs are read in the same grammar, and nothing a design holds changes. A settle run with a plugin from before this work prints no `same text:` line and otherwise prints what it prints today. | read: no form of a design changes |
| The settle keeps what each `to` adds | The settling session, at step 4, writes a section that holds both the earlier and the later `to`'s additions for each pair named on a `same text:` line. Where the two cannot both stand, the code decides. | a case reading `skills/settle/SKILL.md` in the tree before the merge, then the settle after the release (`plan.md` *Phases*) |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | One output line for each pair of *Scope* item 1. In the dry run it stands under its group, after the group's operations. In `--draft` it stands before the output's last two lines, which stay the count and the sentence that sends the session to step 4. The line opens `same text: `, names the earlier work item and then the later one in the group's merge order, and names `<file>:<line>`, the line of the working tree's document where the text both `from`s match begins. Its other words are the build's to write. | the settling session at step 4 of `skills/settle/SKILL.md`, which cites the line by its opening `same text:`; the owner, who reviews the settle's pull request |

## Rule changes

- change
  file: docs/checks/the-fold.md
  section: The fold, and what tells it from a deletion
  from: Within a group the latest design that states a rule decides it, and an earlier operation it restates is superseded: it is settled with the group and not applied.
  to: Within a group the latest design that states a rule decides it, and an earlier operation it restates is superseded: it is settled with the group and not applied. A later operation whose `from` quotes text that an earlier operation of another work item also quotes restates nothing of it, because both framers read the section before either was settled. `settle` names the two on a `same text:` line, in its dry run and in its draft, and the section keeps what each `to` adds, the code deciding where the two cannot both stand.

## Removes

- nothing
  why: the work adds one report line and one rule sentence, and it takes no reading out of the settle. The dry run's `from found` and `to found` still answer whether a text is in the section now, which the new line does not answer. No existing mechanism names two operations that quote one text: G1 shows that the dry run's output does not connect them, and G4 shows that in this tree a settling session merged such a pair by hand. So no mechanism is replaced.

Framed 2026-12-09 by framer, before the build.
