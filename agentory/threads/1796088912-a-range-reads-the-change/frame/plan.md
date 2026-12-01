# Implementation Plan: a range reads the change, not the declaration around it (#1705)

## Technical context

The tree as read at `2d70b948`.

The work builds on these files. What the plan needs to be true of them is design *Grounding* F5, F7, F9 and F10, and this section restates none of it.

- `skills/implement/scripts/range_read.py`: the command, which draws each printed hunk's span itself (design F9).
- `skills/implement/scripts/agentic.py`: the table that gives `range` its help line.
- `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*: the builder's rule on the read of the range, under a bold lead other files cite (design F7).
- `tests/skills/test_range_read.py`: the cases of the command, which run its entry in process against repositories they build (design F10).
- `tests/text/test_a_moved_rule_leaves_its_definition.py`: the cases that read the builder's rule in the tree (design F7).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A cap on the context: the widening of each hunk, to its paragraph and to the unit `git diff -W` gives, is cut at a number of lines on either side of the hunk's own lines, and the command names the number and each cut | a function longer than the bound prints without its first lines where the change stands far below them, so the builder opens the path for the function's name | chosen: it bounds every hunk whatever the file's language and whether or not the file has units or blank lines (design F1, F2), it needs no file from a repository, and it reads nothing but what git printed and HEAD's lines (design *Scope* item 1) |
| A diff driver the repository declares, a `diff=` attribute in `.gitattributes` | the attribute names a driver and the pattern stands in git's configuration, which no commit carries, so each clone and each CI machine sets it by hand or prints the widening as before (design F4). A file with no unit, and a function of thousands of lines, stay unbounded (design F2), and the command has no bound to name | rejected |
| A function-name pattern the plugin ships and passes to git for each language | the plugin carries a list of the spellings that open a unit, one for each language a repository may hold, which `skills/core/SKILL.md` *The rule a mechanism is kept against* refuses a script, and a language it lacks prints the widening as before | rejected |
| The bound cuts the widening and keeps it: a paragraph or a unit that fits within the bound prints whole | the script keeps the code that draws paragraphs and reads `git diff -W` | chosen. The premise that keeps the structure, checked: a cut widening never prints more lines than the same number of plain context lines would, since it is the smaller of the two on each side, and where a unit fits the reader sees where it ends. In design F3 the widening of 54.7% of this repository's hunks, and of 30.3% of the cited repository's, fits within 40 lines whole |
| The widening is replaced: every hunk prints with a fixed number of context lines, as `git diff -U<n>` prints it, and the script draws no paragraph and reads no `-W` | a ten-line function prints with its neighbours on both sides, and a changed sentence of a document prints with the paragraphs around its own, so the common hunk costs more lines than in the tree and the reader no longer sees where the unit ends | rejected |
| The cut is counted on each side of the hunk's own lines, and one number serves both sides | a hunk near the top of a long unit prints the bound's lines below it and fewer above | chosen: the lines nearest a change are the ones that say what it belongs to, a case's name and docstring among them, and a hunk's printed size is then at most its own lines and twice the bound, whatever the unit |
| A unit longer than a threshold prints with a small fixed context in its place, three lines as git's default, and a unit under the threshold prints whole | two numbers, and a hunk in a class of thousands of lines prints three lines on either side, so the case's name and docstring that `skills/implement/SKILL.md` has the builder read against the change are in the file nowhere. It printed fewer lines in design F3's run, 259,528 against 491,747 at 40 lines for the cited repository | rejected |
| A unit prints whole where it reaches no further than the bound on either side, and the paragraph alone otherwise | the same loss inside a large class, where the paragraph is a few lines of a method's body, and a paragraph with no blank line is still unbounded without a second rule (design F2). It printed 430,539 lines at a bound of 100 in design F3's run, near the chosen rule's count at 40 | rejected |
| A cap on the lines one path or one range prints | every changed line prints (design *Scope* item 1), so a range that adds a long file passes any such cap, or the cap cuts changed lines | rejected |
| The bound is 40 lines | a function whose change stands more than 40 lines below its first line prints without its name | chosen: in design F3 it cuts the lines printed beyond the changed ones by 59% for the cited repository, from 811,475 to 331,955, and by 46% for this one, from 808,560 to 437,576, while the widening of more than half of this repository's hunks still prints whole. For the cited repository the cut is 70% at 20 lines, where fewer than one hunk in five keeps its widening whole, and 42% at 100 lines. `frame/questions.md` Q1 holds what a later measurement would change |
| The bound holds a `.md` path too | a table of a document longer than the bound prints cut, where the tree prints it whole | chosen: the widening with no bound is one defect with three instances, the unit, the paragraph of a path that is not `.md` and the paragraph of a `.md` path, and design F2 shows the second at 8,983 lines. One rule then states what a hunk prints with, and the mark tells the reader of a cut table that rows were kept out |
| The bound holds only a path that is not `.md` | a `.md` file with no blank line for thousands of lines, a generated table for one, prints whole, and the texts state two rules for one widening | rejected |
| The number of lines stands once in the texts the plugin ships, in `skills/implement/scripts/range_read.py`, and every other text names the bound by the line of the file that states it | a reader of `skills/implement/SKILL.md` learns the number only from a range file | chosen: a number written in the skill and in the script is one value in two places, and a later change to it edits one. The builder reads the file's second line before any hunk (design *Data & interfaces* H1) |
| The file names the bound once, on its second line, and each cut on the header of the hunk it cut | a reader who opens the file in the middle sees a mark and scrolls up for the number | chosen: the issue asks that the range name the bound it used, a line of each path's head would state one number once for each path, and the mark stands where the reader meets the cut |
| The builder opens the path at HEAD for the lines the bound kept out only where it cannot tell without them what a printed statement says or which unit it belongs to, and those lines are outside the closed set of the builder's rule | a builder opens no path and misses a statement above the cut that the change made false | chosen: a rule that sent the builder to every cut hunk's unit would restore the read the issue removes, and a statement outside the printed lines is one the range did not change, which the rule gives to the `git grep` of the words the range reworded (design *Scope* item 3) |
| One phase | one crafter changes the script, its cases, the builder's rule and the case that reads it in one range | chosen: `skills/core/SKILL.md` *The rule a mechanism is kept against* has a change rewrite, in the same commit, the texts that stood on the old fact, and the issue asks for the texts in the same change |
| Two phases, the command and then the texts | between the phases the builder's rule says a hunk prints with its whole unit while the command cuts it | rejected |
| The spelling of the file's second line, of the mark, of the summary's line, and of the two rewritten head lines, beyond what design *Data & interfaces* H1 and H2 have each say and beyond the three spellings the search of phase 1 names | the readers are builders, which read a line for what it says, and the cases that hold the lines are written in the same phase against the spelling the build chose | left to the build |
| Whether the mark also says on which side the hunk was cut, how many lines were kept out, or the line of HEAD where the paragraph or unit starts | a builder that needs a line the bound kept out opens the path at the hunk's own lines, which the header gives in each case | left to the build |
| Where the summary's new line stands among the lines of standard output | the builder quotes every line the command printed, and no program reads their order | left to the build |
| Which test modules hold the new cases, and whether a case of the tree is rewritten or a new one stands beside it | the suite's commands in *Phases* run the modules the phase changed, and each row of design *User scenarios & acceptance* names what a case holds and not where | left to the build |
| The wording of the rewritten paragraph of `skills/implement/SKILL.md` under its lead, of the docstrings and of the two help texts, beyond what design *Scope* items 2 and 3 have them say | no program reads the words, and the case under `tests/text/` holds the facts and not the sentences | left to the build |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | design *Scope* items 1 to 4, and *Data & interfaces* H1 and H2. Item 5 is the settle's, from design *Rule changes* | The suite is pytest under `bin/test` (`CONTRIBUTING.md` *Running the checks*): `bin/test <test files> -q` for each test file the phase changed and each that reads a path it changed, and `bin/test tests/text tests/behaviour -q` for the tree-wide files. The search under this table prints no line and exits 1. The first *Done when* line of the issue: the run on the real path under this table, which the build takes, since it spawns no agent and needs no other platform. The second *Done when* line: the case of design row A11, which reads `skills/implement/SKILL.md` in the tree, the search, and the builder's read of each place design F5 lists | `fe3b8b97` |

**The search of phase 1.** It runs from the repository's top level, and it has no keep file, since it is to print no line. Design F8 holds its run at the commit this plan reads and the *Scope* item that rewrites each line it printed there. The three spellings state the widening with no bound, so no rewritten line holds one of them.

```
git grep --no-color --no-line-number -e 'paragraph or unit around it' -e 'each hunk widened to its paragraph at HEAD <==' -e 'each hunk with its paragraph at HEAD <==' -- . ':!agentory/threads/1796088912-a-range-reads-the-change'
```

**The run on the real path of phase 1.** The crafter makes a `git clone --no-local` of the worktree at the phase's last commit under its scratch directory. In the clone it commits a change of one line of `tests/skills/test_session_cost.py`, a file of 7,348 lines at the commit this plan reads, the line standing inside a case and further than the bound from both ends of the class that holds the case. From the clone's top level it runs `bin/agentic range agentory/threads/1796088912-a-range-reads-the-change --from HEAD~1 --out <a file under the scratch directory>`. The promise holds where the command exits 0, the file's second line states the bound, the part of the file for that path holds the changed line and no line further from it than the bound, the hunk's header carries the mark, and standard output states the bound and one cut hunk. The hand-back quotes the command, its output and the path's part of the file.

## Overlap with the release

The other items were read on 2026-12-01: each one's issue, and for #1703 its branch at `f4ef08df`, which held its `routing.md` and no committed frame. #1721 had no branch.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1703, a review round reads the plan's promises | Its issue names `agents/proofer.md` and the files of `skills/code-review/`, which this work leaves alone (design *Scope* item 6), so the issue names no file both rewrite. Where its frame comes to change `skills/implement/SKILL.md`, the two meet in that file, this work in the one paragraph of design *Scope* item 3. Both may state a change to `docs/running/what-a-script-gates.md` *The checks*, each in its own design, and the settle writes that section in merge order | #1705 | The milestone's description starts this item first (design F11), its diff is the smaller, and it adds no check that reads the whole tree, so a merge of the release branch into #1703's branch brings it one paragraph and one script that #1703's rounds do not review |
| #1721, a fix pass keeps what the code it replaces caught | Its issue names `skills/implement/fix-pass.md` and the paste-ready rules of `skills/code-review/SKILL.md`. This work changes neither: `skills/implement/fix-pass.md` cites the lead of the builder's rule, which stays as it is spelt (design F7) | #1705 | Its issue orders it after #1703, which this item precedes |

## Operational impact

The work adds no migration, no environment variable, no dependency and no argument, and the command's exits stay. A builder in a repository that takes the release reads a shorter range file whose second line and hunk headers are those of design *Data & interfaces* H1. This pull request carries no version move (design *Scope* item 11).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-01 | Which prefix the pull request's title takes: `fix:` | The command already printed each hunk with the text around it, and the defect is that the widening had no bound, so a one-line change printed thousands of lines; the work bounds what exists and adds no command, and the issue's title carries `fix:` | `~/.claude/skills/commit-pr-convention/SKILL.md` *커밋 메시지*, the prefix table |
