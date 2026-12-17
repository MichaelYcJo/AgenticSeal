# Design: the readers take the AICD spellings

## Grounding

The tree as read at `76b971d2`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate on "a line of the plugin's own forms in the one spelling the form gives it", and "No script carries a list of the spellings a label is written in". A reader that takes two exact spellings of one line contradicts that wording, so *Scope* item 3 rewrites the sentence and question Q1 lets the owner overturn it |
| `docs/running/what-a-script-gates.md` *Which gate a script holds* | The policy's own statement of the same rule, "A script gates a closed form, in one spelling". It is changed by the first operation of `## Rule changes` |
| `docs/forms/the-round-record.md` *The round record* | The form owns the grammar of the `iadd` block, its opener among it, so the opener's second spelling is written there and nowhere else. The other documents keep naming the form "the `iadd` block", a name that covers both openers once the form says so |
| `docs/checks/the-routing-check.md` *At the pull request* | States which trailer the pull request's check judges; its sentence on the check's read changes, and its sentence on what a session writes stays (*Scope* item 8) |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | Its paragraph on the check a workflow pins says "a release keeps what that script reads: ... the `iadd` fence". That binds the writers. This work moves no writer, so the paragraph holds as it stands, and it stands on the path of #2017's second step |
| `skills/implement/SKILL.md` *Document layout* | This work item's subject is the code, so each sentence of the policy root it changes is an operation of `## Rule changes` that its build writes into `docs/` in its own pull request |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The work changes what two gates read, so `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and the form each gate reads |
| `docs/README.md` *docs/method/* and the paragraph under *docs/layout/* | `docs/experiments/` is "dated scratch documents and is no policy", which the edge of *Scope* item 8 on the experiment's script stands on |

**G1. The list of readers, and the method that makes it whole** (executed). Every reader of a block or a trailer holds the spelling it reads, or a name bound to it, so a command that lists each file holding either lists every reader. Four commands at `76b971d2` built the list, each run from the repository's top:

- `git ls-files | grep -v '^agentory/' | grep -vE '\.md$'`, then `grep -l -i iadd` over that list. It printed the files that name the spelling in any case, code, workflows, scripts and generated eval files among them.
- `git grep -n -E '\bINFO\b|fields\.INFO|FENCE|OPENER'` and `git grep -n -E 'chain_check\.TRAILER|KEYS\b'` outside `agentory/`. They list each reader that reaches a spelling through a name bound to it and not through the literal.
- `git grep -n -I -E 'Routing' -- '*.py' '*.yml' '*.sh' '*.json'` outside `tests/` and `agentory/`. It finds a trailer reader that builds the key from parts.
- `git grep -n -E 'assemble\(|FIELDS\.read|fields\.read\('` outside `tests/` and `agentory/`. It lists each caller of the block reader and the block writer.

What they listed, sorted by what each file does with the spelling:

| File | What it does with the spelling | This work |
|---|---|---|
| `lib/fields.py` | the one reader of the blocks: a block opens with a line equal to its opener, three backticks and `iadd`, and a fence whose info string's first word, case folded, is `iadd` is named as not read. Its `assemble` writes every block a command writes, with the same opener | *Scope* item 1 |
| `skills/code-review/scripts/checks_release.py` | finds the last run block of `trail/gate.md` by comparing each fence line with `lib/fields.py`'s opener, and reads the block's `plugin:` line | *Scope* item 2 |
| `skills/code-review/scripts/chain_check.py` | reads every block through `lib/fields.py`; reads the routing trailer of the pull request's own commits under the one key `IADD-Routing` | *Scope* items 2 and 5 |
| `skills/settle/scripts/no_item_commits.py` | reads the routing trailer under the keys `IADD-Routing` and `Seal-Routing`, for the settle's listing | *Scope* item 6 |
| `skills/settle/scripts/settle.py` | reads trailers only through `no_item_commits.py`, and prints a heading naming the keys it reads | *Scope* item 6 |
| `skills/code-review/scripts/pr_body.py`, `skills/code-review/scripts/run_path.py`, `skills/verify/scripts/stamp.py`, `skills/verify/scripts/gate_file.py`, `skills/implement/scripts/close_blocks.py`, `lib/gaps.py`, `lib/finding_chain.py`, `.github/scripts/release_mark.py` | read blocks through `lib/fields.py`, directly or through `chain_check.py`; `gate_file.py` and `close_blocks.py` write through `assemble` | no change of their own (G3) |
| `evals/scripts/behaviour.py`, `evals/scripts/rule_cases.py`, and the graders `rule_cases.py` writes under `evals/behaviour/` | match a block's opener with a pattern of their own, in the record an agent of the same tree writes | out (*Scope* item 8, Q2) |
| `docs/experiments/2026-12-10-iadd-against-vanilla/records.py` | reads the records of a dated measurement | out (*Scope* item 8, Q2) |
| `templates/setup/hygiene.yml` | runs `chain_check.py`; a comment states which commits the check judges | *Scope* item 7 |
| `skills/implement/scripts/agentic.py` | its messages say a local-mode session's commits carry no `IADD-Routing` trailer, which is what a writer does | holds (G10) |
| `lib/optin.py`, `lib/core.py`, `lib/owl_chain.py`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | name the method: the root's marker, the core's header line, descriptions | out (*Scope* item 8, Q3) |
| `evals/behaviour/*/*/scaffold.sh`, files under `tests/` | write fixtures, or are cases | cases change where *Scope* items 1 to 7 change a message they pin |

A spelling that reaches a reader as data from outside the tree, such as a record of a project that runs the plugin, is what the readers read, and no file of the tree holds it.

**G2. `IADD-Built-By` has no reader and no writer in this repository** (executed). `git grep -n -I -i 'built-by'` printed nothing at `76b971d2`, and `git log --all --oneline -S'Built-By'` and `-S'Built-by'` printed nothing. MichaelYcJo/owlery#1405, read with `gh issue view 1405 -R MichaelYcJo/owlery` on 2026-12-17, says Owlery's daemon writes it and Owlery's `pr-check` reads it. So no reader of this plugin takes either spelling of it, and this work builds nothing for it.

**G3. Every block reader of the plugin reaches the blocks through `lib/fields.py`** (read, from the commands of G1). Each caller of `read` and `assemble` that the fourth command lists is in `lib/fields.py`, `chain_check.py`, `pr_body.py`, `run_path.py`, `stamp.py`, `gate_file.py` and `close_blocks.py`. `lib/fields.py`'s docstring names `gate_copy.py` and `lib/gaps.py` as loading it, and `lib/finding_chain.py`'s docstring says it reads what `chain_check.py`'s reader hands it. The one search for the opener outside `lib/fields.py` is `checks_release.py`'s comparison with `FIELDS.OPENER`. This is the structural assumption *Scope* items 1 and 2 stand on: a change of the grammar in `lib/fields.py` reaches every block reader but the eval graders and `checks_release.py`.

**G4. The routing trailer's readers** (read). `chain_check.py` holds the key `IADD-Routing` in one constant and reads the pull request's own commits `base..HEAD` with git's trailer parser, judging only a commit its author committed. `no_item_commits.py` reads a range of released history under the keys `IADD-Routing` and `Seal-Routing`. The settle reaches trailers only through it.

**G5. How git's trailer parser matches a key** (executed). In a scratch repository, under `<scratch>` (this framer's scratch directory), two commits carried `aicd-routing: 1-x` with `IADD-Routing: no work item`, and `AICD-Routing: no work item`. Then `git log --format='%s|%(trailers:key=IADD-Routing,key=AICD-Routing,separator=%x1e)|'` printed `aicd-routing: 1-x` and `IADD-Routing: no work item` for the first, and `AICD-Routing: no work item` for the second. That was git 2.54.0. So git matches a key case-folded, takes more than one `key=`, and prints each trailer with its key as the commit holds it. A reader asking for the keys with their values can quote the line as carried.

**G6. No file of the tree holds the AICD spellings** (executed). `git grep -n -i aicd` printed nothing at `76b971d2`. So no record, fixture or text of the tree changes its meaning when the readers take `aicd` and `AICD-Routing`. A fence opened with `aicd` is, at that commit, an ordinary fence of prose that no reader names.

**G7. The eval graders read what an agent of the same tree writes** (read). `evals/scripts/rule_cases.py` writes each grader under `evals/behaviour/`, and the grader matches the block the proofer or the inspector of the same tree writes from `templates/records/sdd-round.md` and `templates/records/sdd-inspection.md`, whose blocks open with `iadd`. `evals/scripts/noninferiority.py#differ` refuses to compare against a baseline whose suite tree differs and says "a changed suite needs a new baseline", which `tests/evals/test_noninferiority.py` pins. So a grader changed here changes the proofer's and the inspector's suites and costs a new baseline, while no agent of this tree writes an `aicd` block for the grader to meet.

**G8. The precedent of #1651** (read). `git show v0.40.0:agentory/threads/1795798115-the-plugin-is-named-for-the-seal/frame/plan.md` shows that the rename from `Seal-Routing` to `IADD-Routing` moved `chain_check.py`'s key at once, since the check reads only the pull request's own commits. The settle's reader kept `Seal-Routing` beside `IADD-Routing`, since it reads released history, as `no_item_commits.py` does at `76b971d2`. No release from v0.40.0 on writes `Seal-Routing`, so `chain_check.py` takes no third key.

**G9. The method's name in the root's marker and the core's header** (read). `lib/optin.py#MARKER` is `# What IADD keeps in agentory/`, the first line every records root's `README.md` opens with and the line by which the plugin tells an opted-in repository. `lib/core.py#HEADER` opens `IADD core from`, the line the session-start hook prints and a session looks for. Neither is a trailer or a block, so neither is one of the readers #2017's step 1 names.

**G10. The texts that state a spelling, and which of them this work changes** (executed, then read). `git grep -n -I -E 'IADD-Routing|Seal-Routing' -- ':!agentory' '*.md'` and `git grep -n -I -E '`iadd`|```iadd|iadd block' -- ':!agentory' '*.md'` ran at `76b971d2`. Each line they printed was read in its paragraph and sorted by one test: does it state what a reader takes, what a party writes, or only name the form?

- **States what a reader takes, so this work changes it.** In the policy root: `docs/forms/the-round-record.md` *The round record*, the sentence defining the opener; `docs/method/iadd.md` *The names*, the row of the `iadd` block; `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, its two sentences naming the trailers the check reads; `docs/checks/the-routing-check.md` *At the pull request*, the sentence on which commits fail; `docs/running/the-review-and-parity-arms.md` *The declaration, and where the check went* and *Parity arm*, each row on how a commit's trailer is judged; `docs/running/what-a-script-gates.md` *Which gate a script holds* and *The checks*, the rule of one spelling and the row of `chain_check.py`. Each is an operation of `## Rule changes`. Outside it: `skills/settle/SKILL.md`, the bullet of *What the dry run shows* on the commits that add no work item, and the sentence of *The settling session's procedure* on what that section lists (*Scope* item 6); `templates/setup/hygiene.yml`, the comment of the review-chain step (*Scope* item 7); `skills/core/SKILL.md` (*Scope* item 3).
- **States what a party writes, so it holds, since this work moves no writer.** These are `docs/checks/the-fold.md`, `docs/releasing/branch-and-release.md`, `docs/releasing/release-checklist.md`, `docs/layout/one-root-by-lifetime.md` and its `.ko.md` edition, `docs/method/iadd.md` (its route line and its row of `IADD-Routing:`), and `docs/checks/the-routing-check.md`'s sentences on what a session writes and on a session that writes nothing. They also include `docs/forms/the-inspection.md`, `docs/forms/the-round-record.md`'s sentence on the round's first block, `docs/layout/the-record-layout.md`'s sentence on what a template holds, `docs/checks/the-pull-request-check.md`'s sentences on what `agentic gate --record` appends and what a release keeps, `skills/commit-pr-convention/SKILL.md`, `skills/implement/routing-question.md`, `skills/settle/SKILL.md`'s sentence on the settle's own commits, `skills/code-review/SKILL.md` *The record*, `skills/code-review/gate-to-pull-request.md`'s repair of a near opener, `skills/implement/fix-pass.md`, `skills/writing-style/SKILL.md`, and `templates/records/sdd-round.md` and `templates/records/sdd-inspection.md`.
- **Names the form "the `iadd` block", so it holds, since the form's definition covers both openers.** These are `agents/inspector.md`, `docs/checks/the-pull-request-check.md`'s paragraph on the round record, `docs/forms/the-round-record.md`'s sentence on a nit, `docs/layout/the-record-layout.md`'s two other sentences, `docs/running/what-a-script-gates.md`'s other rows, `skills/code-review/SKILL.md`'s sentence on a nit, `skills/verify/failing-on-base.md`, `skills/verify/orchestration.md`, `skills/writing-style/outside-the-review.md`, and `templates/setup/config.md`'s list of what stays English.
- **Generated graders** under `evals/behaviour/`, out with the generator (G7).

The same test sorts the comments and docstrings of the code files of G1. Those in a file *Scope* items 1, 2, 5 and 6 change are the build's to rewrite with the reader. Those in `agentic.py`, `lib/blocks.py`, `close_blocks.py`, `gate_file.py`, `pr_body.py` and `release_mark.py` state a writer or name the form, and hold. Only `docs/layout/one-root-by-lifetime.md` among the changed or held documents has a `.ko.md` edition in `docs/README.md`, and this work does not change it.

**G11. What a check of the tree holds a phase's commit to** (read). `agentory/config.json` holds no `File length` key, so no check limits a file this work grows. Its `Document token ceiling` key is read by `skills/settle/scripts/fold_check.py`, whose docstring says a document past it is reported and never failed. The `Fast checks` key is `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`. `bin/agentic rules --check` reads the check lines of the policy root's rules, which the operations below leave as they stand. At the pull request `chain_check.py` reads this design's `## Rule changes` through `skills/settle/scripts/rule_changes.py`, and holds each `to` to standing in its section once the build has written it (`skills/implement/SKILL.md` *Document layout*).

## Scope

**In.** Step 1 of #2017: every script and check of this plugin that reads a routing trailer or a record's block takes both spellings, and the settle reads both. The owner fixed this edge in the batch of 2026-12-17, as `routing.md` *Why this way* states.

1. `lib/fields.py` reads a block opened by three backticks and `aicd` as it reads one opened by three backticks and `iadd`, and names a fence near either opener, as H1 states. Its writer keeps writing `iadd`, as H2 states. Its messages and docstring follow H4.
2. `skills/code-review/scripts/checks_release.py` finds the last run block of `trail/gate.md` whichever opener it carries (H1), and its messages follow H4. Through *Scope* item 1, every other block reader G3 names reads an `aicd` block with no change of its own. `chain_check.py`'s messages on blocks follow H4, which leaves each one that names the form as it stands.
3. `skills/core/SKILL.md` *The rule a mechanism is kept against*: the three sentences quoted below become the three after them, with no other edit to the section. The first operation of `## Rule changes` makes the policy's statement of the rule say the same. Question Q1 lets the owner overturn both. The sentences as they stand:
   > A script holds a gate only on a fact it reads exactly: an exit code, a parser's result, or a line of the plugin's own forms in the one spelling the form gives it. It names as not read a line or a file that looks like one of its form's and is not one, and decides nothing on it. No script carries a list of the spellings a label is written in: whether such a line meant the label is the judgment of the agent that reads the text.

   The sentences as the build writes them:
   > A script holds a gate only on a fact it reads exactly: an exit code, a parser's result, or a line of the plugin's own forms in a spelling the form gives it. A form gives a line more than one spelling only across a rename of the line, so that a record or a commit is read alike whichever spelling its writer used. It names as not read a line or a file that looks like one of its form's and is not one, and decides nothing on it. No script reads a label in a spelling its form does not give: whether such a line meant the label is the judgment of the agent that reads the text.
4. The policy root states the block's second opener: the operations of `## Rule changes` on `docs/forms/the-round-record.md`, `docs/method/iadd.md` and `docs/running/what-a-script-gates.md` *Which gate a script holds*.
5. `skills/code-review/scripts/chain_check.py` reads the routing trailer of the pull request's own commits under `IADD-Routing` and `AICD-Routing`, as H3 states, and judges a value alike under either key. Its messages and docstring follow H4.
6. `skills/settle/scripts/no_item_commits.py` reads `AICD-Routing` beside `IADD-Routing` and `Seal-Routing` (H3). `skills/settle/scripts/settle.py`'s printed heading of the commits that add no work item, and its docstring, name the three keys. `skills/settle/SKILL.md` names `AICD-Routing` in the two places G10 lists: the bullet of *What the dry run shows* on the commits that add no work item, and the sentence of *The settling session's procedure* on what that section lists, where a commit carrying `AICD-Routing: no work item` stands beside the two kinds of trailer it names.
7. The policy root states the trailer's second key: the operations of `## Rule changes` on `docs/checks/the-pull-request-check.md`, `docs/checks/the-routing-check.md`, `docs/running/the-review-and-parity-arms.md` and `docs/running/what-a-script-gates.md` *The checks*. `templates/setup/hygiene.yml`'s comment on the review-chain step names both keys where it says which commits the check judges.

**Out, and why.**

8. Each of these stays as it stands:
   - **Every writer** keeps the IADD spellings: `lib/fields.py#assemble`, the templates, `skills/commit-pr-convention/SKILL.md`, and each text G10 sorts as stating what a party writes. #2017's second step moves them after a release carries this one, as the issue orders.
   - **The method's name** stays in the skills, agents, templates, `README.md` and `.claude-plugin/`, and `docs/method/iadd.md` is not moved. These are #2017's second step.
   - **The line moving links from `spec/iadd.md` to `spec/aicd.md`** is not built here. `routing.md` *Why this way* gives the reason: no `spec/aicd.md` stands to link to.
   - **No record already written is rewritten**, under `agentory/` or anywhere else, and the commits of the history keep their trailers.
   - **`IADD-Built-By` and `AICD-Built-By`**: no reader of this plugin reads either (G2).
   - **`chain_check.py` does not read `Seal-Routing`** (G8).
   - **The eval graders and the dated experiment's reader** (G7, `docs/README.md`) stay, by the default of Q2.
   - **The root's marker and the core's header** (G9) stay, by the default of Q3.
   - **Owlery** is not changed. It moves its own readers in MichaelYcJo/owlery#1405.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A round record in the new opener | Given a round record whose round block, finding blocks, close blocks and confirmation blocks each open with three backticks and `aicd`, when `chain_check.py` reads the work item, then it reads the same fields and gives the same exit code and the same lines as for the same record with `iadd` openers | a case of the suite holding `chain_check.py`; phase 1's run on the real path |
| S2. Both openers in one record | Given a record holding blocks of both openers, when a reader reads it, then it reads every block. A second round block refuses as a second round block whichever opener each carries | cases of the suites holding `lib/fields.py` and `chain_check.py` |
| S3. An inspection in the new opener | Given an `inspection.md` whose verdict block opens with `aicd`, when `chain_check.py`'s inspection arm, `agentic stamp` and `agentic pr-body` read it, then each reads the verdict as it reads one in an `iadd` block | a case for the inspection arm; the others reach the same reader (G3) |
| S4. A gate record in the new opener | Given a `trail/gate.md` whose last run block opens with `aicd`, when `checks_release.py` reads it, then it reads that block's `plugin:` line. When `agentic gate --record` appends a run below it, the appended block opens with `iadd`, and the readers read both runs | cases of the suites holding `checks_release.py` and `gate_file.py`; phase 1's run on the real path |
| S5. A fence near an opener | Given a fence whose info string's first word, case folded, is `iadd` or `aicd` and whose line is neither opener, such as `AICD`, `aicd notes` or a tilde fence, when `lib/fields.py` reads it, then the fence is named as not read and its lines are no fields. The notice quotes the line as written and names both openers, and the exit code is unchanged | cases of the suite holding `lib/fields.py`, each with the line it pins |
| S6. A closes file in the new opener | Given a closes file whose blocks open with `aicd`, when `agentic close` reads it, then it closes the findings as it does for `iadd` blocks, and the close blocks it writes open with `iadd` | a case of the suite holding `close_blocks.py` |
| S7. The old spelling | Given any record whose blocks open with `iadd`, and any commit carrying `IADD-Routing` or, for the settle, `Seal-Routing`, when a reader reads it, then it reads it as at `76b971d2` | the existing cases of each changed reader stay green |
| S8. An older release's reader | Given a record or a commit this release's commands and templates write, when a check pinned to a release older than this one reads it, then it reads it, because no writer moves (H2, *Scope* item 8) | the case that pins the opener `assemble` writes (H2) |
| S9. A commit routed under the new key | Given a pull request in a repository whose root is shared, whose own commit, committed by its author, carries `AICD-Routing: <id>`: where a declaration the check judges names `<id>`, the check passes the commit; where none does, a ready pull request fails, and the message quotes the trailer line as the commit carries it. A key in another case, such as `aicd-routing:`, is read as git's parser reads it (G5) | cases marked `routing-trailer-at-the-pull-request`; phase 2's run on the real path |
| S10. No work item under the new key | Given an own commit carrying `AICD-Routing: no work item`, when the check reads it, then it prints the commit as it prints one carrying `IADD-Routing: no work item`, quoting the line as carried | a case marked `routing-trailer-at-the-pull-request` |
| S11. A local root | Given a root under the common git directory and a commit carrying `AICD-Routing: <id>`, when the check reads it, then it prints the trailer and judges nothing, as for `IADD-Routing` | a case of the suite holding `chain_check.py` |
| S12. Both keys on one commit | Given one commit carrying both keys, when the check reads it, then it judges each value | a case of the suite holding `chain_check.py` |
| S13. A commit someone else committed | Given a commit carrying `AICD-Routing: <id>` whose committer email differs from its author email, when the check reads it, then it does not judge it, as for `IADD-Routing` | a case of the suite holding `chain_check.py` |
| S14. The settle's listing | Given released commits that add no work item's file, when `agentic settle`'s dry run lists them, then a commit carrying `AICD-Routing: <id>` is not listed. A commit carrying `AICD-Routing: no work item` is listed with that line as carried. A commit carrying a work item's trailer under one key and `no work item` under another is not listed | cases of the suites holding `no_item_commits.py` and `settle.py`; phase 2's run on the real path |
| S15. `IADD-Built-By` | No reader of this plugin reads `IADD-Built-By` or `AICD-Built-By`, so there is nothing to accept (G2) | `git grep -n -I -i 'built-by'` prints nothing at phase 2's close, as it printed nothing at `76b971d2` |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | A record's block opens with a line that is exactly three backticks then `iadd`, or exactly three backticks then `aicd`. Every reader of the plugin reads the two alike, by the rest of the grammar `lib/fields.py` states, and `checks_release.py`'s last run block is the last block of either opener. A fence whose info string's first word, case folded, is `iadd` or `aicd`, and whose line is neither opener, is no block: it is named at its line as not read, and it changes no exit code | the writers of records outside this plugin, Owlery's among them (MichaelYcJo/owlery#1405); #2017's second step; phase 2, whose messages follow the same form |
| H2 | Every block a command of this plugin writes opens with three backticks and `iadd`, as `lib/fields.py#assemble` writes it for `agentic gate --record` and `agentic close`. `lib/fields.py` states the opener it writes once, apart from the openers its reader takes, so a change of what it writes is an edit of that one statement and takes nothing from the reader | #2017's second step, which moves the writer; a check pinned to an older release, which reads only `iadd` |
| H3 | The routing trailer is read under the keys `IADD-Routing` and `AICD-Routing` by `chain_check.py`, and under those two and `Seal-Routing` by `no_item_commits.py`. Each reader asks git's trailer parser, so a key matches as git matches it, case-folded (G5). A value means the same under any key: `no work item`, or a work item's id | a session's commits and Owlery's, whose writers move in #2017's second step and MichaelYcJo/owlery#1405; the settling session |
| H4 | What a reader's message says of a spelling. A message that quotes a line, a fence or a trailer quotes it as the record or the commit holds it. A message that states which openers or which keys a reader takes names both spellings. A message that names the block by its form's name, "an `iadd` block", keeps that name, which the form's definition stretches over both openers. A message that names the trailer by its key without quoting a commit's line names both keys | a person who reads a refusal or a notice and corrects the record or the commit; phase 2, whose trailer messages follow it |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: Which gate a script holds
  from: **A script gates a closed form, in one spelling; a judgment of meaning
    belongs to the agent that already reads the text, at a named step.**
  to: **A script gates a closed form, in the spellings the form gives it; a judgment of meaning
    belongs to the agent that already reads the text, at a named step.**
- change
  file: docs/running/what-a-script-gates.md
  section: Which gate a script holds
  from: such as a field inside an `iadd` block or the header `| Pact | Clause | Hash |`. A line spelt otherwise is
  to: such as a field inside an `iadd` block or the header `| Pact | Clause | Hash |`. A form gives a line more than one spelling only across a rename of the line, as the opener of an `iadd` block (`docs/forms/the-round-record.md` *The round record*) and the key of the routing trailer (`docs/checks/the-routing-check.md` *At the pull request*) are given, so that a record or a commit is read alike whichever spelling its writer used. A line spelt otherwise is
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the branch's commits and `IADD-Routing` trailers
  to: the branch's commits and their `IADD-Routing` and `AICD-Routing` trailers
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: An `iadd` block is a fenced block opened by a line of three backticks and `iadd`, with nothing before or after them, outside every other fence.
  to: An `iadd` block is a fenced block opened by a line of three backticks and `iadd`, or of three backticks and `aicd`, with nothing before or after them, outside every other fence. The readers take the two openers alike, `aicd` being the spelling of the method's new name, AICD, and a command that writes a block writes `iadd`.
- change
  file: docs/method/aicd.md
  section: The names
  from: a fenced block whose info string is `iadd`, the form of every block a script reads fields in
  to: a fenced block whose info string is `iadd` or `aicd`, the form of every block a script reads fields in
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: the `IADD-Routing` trailers of the pull request's
    own commits
  to: the `IADD-Routing` and `AICD-Routing` trailers of the pull request's
    own commits
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: **On every pull request, the check reads the `IADD-Routing` trailer of
    each of its own commits,
  to: **On every pull request, the check reads the `IADD-Routing` or `AICD-Routing` trailer of
    each of its own commits,
- change
  file: docs/checks/the-routing-check.md
  section: At the pull request
  from: carries a `IADD-Routing`
    trailer naming a work item that no declaration it judges names
  to: carries an `IADD-Routing` or `AICD-Routing`
    trailer naming a work item that no declaration it judges names
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: each commit's `IADD-Routing` trailer is judged
  to: each commit's `IADD-Routing` or `AICD-Routing` trailer is judged
- change
  file: docs/running/the-review-and-parity-arms.md
  section: Parity arm
  from: each commit's `IADD-Routing` trailer is judged
  to: each commit's `IADD-Routing` or `AICD-Routing` trailer is judged
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: names a fence whose info string is `iadd` and whose line is not the opener as not read
  to: names a fence whose info string is `iadd` or `aicd` and whose line is neither opener as not read
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: names each fence whose info string's first word, case folded, is `iadd` and whose opener is not the block's
  to: names each fence whose info string's first word, case folded, is `iadd` or `aicd` and whose line is neither of the block's openers

## Removes

- nothing
  why: the work widens what two readers take and changes the words of their messages, and it removes no reader, rule, check or case. Each case that pins a message *Scope* items 1, 2, 5 and 6 change is rewritten to the new words and asserts no less than it did.

Framed 2026-12-17 by framer, before the build.
