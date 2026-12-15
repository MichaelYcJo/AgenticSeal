# Implementation Plan: IADD is defined twice (#1657)

## Technical context

The tree as read at `f0ad3b7a`.

- `docs/method/iadd.md`: its title, its opening paragraph, and the rows `IADD` and the `iadd` block of *The names* are the sentences the work changes (`frame/design.md` G6). The plan assumes that no file of the tree cites a heading of the document (G8), and that the specification cites the document by its path (G5).
- `docs/README.md` *docs/method/*: the group's paragraph and the row of `docs/method/iadd.md` (G7).
- The checks that read the two files: the line width of `tests/behaviour/test_docs_line_wrap.py`, the cited sections of `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, the domains of `tests/censuses.py`, and `agentic fold`'s index in `tests/behaviour/test_this_repository_passes_its_own_checks.py` (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Change nothing in the tree, and close the issue with the *Done when* as `frame/design.md` *Scope* item 7 leaves it | The document still opens "This document defines IADD" and still calls the `iadd` block the method's (G6). The owner has meanwhile set `spec/iadd.md` of `MichaelYcJo/iadd-workflows` as the method's source definition and taken the record forms out of it (G3, G5). A reader then meets two definitions of IADD that disagree on what the method holds, which is the issue's own title. | rejected |
| Remove `docs/method/iadd.md`, and point `docs/README.md` at the specification in its place | The plugin's names (`agentic`, `agentory/`, the answer `agentic`, `IADD-Routing:`, the `iadd` block), the source of each principle in this plugin's files, the plugin's Korean names and the owner of each record's form lose their one home in the plugin, since the specification took the product identifiers and the record forms out (G3). The specification's *8. Products* table, which cites this path as the plugin's own definition (G5), then points at nothing. | rejected |
| Keep the document as this plugin's account of how it holds IADD, and name the specification as where IADD is defined, with the plugin's stance on it (*Scope* items 1 to 5) | The specification moves to another repository or path, and the opening's citation of it leads nowhere. No check reads that citation (G9), so a reader finds it. The cost is one sentence to re-point, and no rule stands on it. | chosen: the premise that keeps the document is checked. The specification holds none of the plugin's own names or record forms (G3, G5), and it cites the document by its path (G5). The three sentences that claimed the definition are the only part the specification now owns (G6, G8). |
| Name in the document the specification's version, or the commit of the specification it was last checked against, as the first and second comments asked | The specification carries no version (G3). A commit pin states an agreement with a repository this one does not hold, and the specification changes with no commit here, so the pin goes on claiming a check nobody repeats. `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps nothing beside the tree to stay in step with it, and the third comment retired the pin as a requirement (G1). | rejected |
| Map each principle of the document to the specification's numbered principles, and list where the plugin departs from it | The numbering and the wording are another repository's and change with no commit here, so the map and the list go stale with nothing in this repository to show it. The specification asks nothing of the plugin (G3, G5), so a list of departures states gaps against a text that sets no requirement. The third comment retired both as requirements and left the choice to the plugin (G1). | rejected |
| Move the document to a new path that names the plugin's account, such as a file of its own under `docs/method/` | The specification's *8. Products* table, in both editions, cites `docs/method/iadd.md` (G5, H1), and this repository cannot change that table. | rejected |
| Pin the new sentences of the document with a case | No case reads the document's text today beyond its line width (G9). The document governs nothing and no agent acts on it (`docs/README.md` *docs/method/*), so a case on its spelling guards no behaviour. It would fail on a rewording that keeps the meaning, which `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* says a script must not do. The round reads the meaning (S1 to S3). | rejected |
| The wording of the title, of the opening paragraph, of the two rows of *The names* and of the paragraph and row of `docs/README.md` *docs/method/*, within `frame/design.md` *Scope* items 1 to 4; and whether the specification is cited as a link or as its repository and path | | left to the build: no reader breaks on either way. No file of the tree cites the title or a heading of the document (G8), and the specification cites its path and not its title (G5). A link to `github.com` passes the census, and no check reads a citation under `spec/` (G9). |
| Each further place outside the policy root that says this plugin's document defines IADD, or that a record form of this plugin is the method's, beyond the places G8's searches printed | | left to the build: the proofer of the round reads each place the build found and what it took for it, in `trail/phases/phase-1.md` under `## What this phase found`. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The plugin's IADD document says it is the plugin's account of how it holds IADD and names the specification in `MichaelYcJo/iadd-workflows` as where IADD is defined, and the index of `docs/` says the same. *Scope* items 1 to 5; H1. | The repository's `Fast checks` command from `agentory/config.json`. `uv run --no-project tests/run_tests.py -q tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/test_censuses.py tests/behaviour/test_this_repository_passes_its_own_checks.py`. `git grep -n -e "This document defines IADD" -e "the method this document defines" -e "and so the method's" -e "set beside another tool's" -- . ':!agentory/threads/1797320445-iadd-is-defined-twice'` prints no line; at `f0ad3b7a` it printed the four lines `frame/design.md` *Scope* items 1, 2, 3 and 4 change, and nothing else. It is a sample, since a claim reworded or wrapped across lines escapes it. For the *Done when* item that the specification has a place and both tools cite it, on this plugin's side, and for S1 to S3: the build reads `docs/method/iadd.md` and `docs/README.md` *docs/method/* at HEAD and quotes the title, the opening paragraph, the two rows and the index's paragraph and row in `trail/phases/phase-1.md`. For S4: `git diff --name-status` of the phase shows `docs/method/iadd.md` modified and not renamed. | eb1c6e75 |

## Overlap with the release

Read on 2026-12-15: the release's other work items are #2005, #1691, #1554 and #1872. `git worktree list` showed each branch at the release branch's tip of that day, so none had a committed frame, and what follows is read from each issue.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1691 | Its *Done when* writes its choice in a `docs/architecture.md`, which this repository does not hold. Where its frame places that document in `docs/`, `agentic fold` asks for a row of the index, so both items change `docs/README.md`, in different groups. Its option (c) changes the plugin's routing step, and `docs/method/iadd.md` cites `skills/implement/routing-question.md` *Question 1, the mode* and `skills/implement/orchestration.md` *Under agentic*. | #1657 | This work is a change of two documents with one phase and no run outside the machine, so it is likelier to clear first. #1691 asks for a run on this machine's Owlery. Merging later, #1691 merges the release branch, keeps both groups' rows of `docs/README.md`, and re-points any citation in `docs/method/iadd.md` of a heading it renames, which `tests/behaviour/test_a_cited_section_stands_in_its_file.py` names where it is missed. |
| #1872 | Where its frame adds a document to `docs/`, such as one for the renderer it chooses, it adds a row to `docs/README.md`, in another group than *docs/method/*. | #1657 | The smaller diff merges first, and the later item's merge of the release branch keeps both rows. |

#2005 changes `agents/inspector.md` step 4 and a case, and #1554 the framer's and the proofer's reading and the behaviour suite, by their issues. Neither changes a file this work changes or reads a fact it changes, so neither meets this work.

## Operational impact

None. The work changes two documents and no code, and this pull request does not carry the release's version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back, uncommitted on `f0ad3b7a`: *Scope* item 7 takes each *Done when* item of #1657 as the owner's comments of 2026-11-28 leave it, and items 1 to 4 give this plugin's citation of the specification. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-15 | Is the route raised against `## Removes`? Kept at one review. | The three rows `The claim that this document defines IADD`, `The claim that the iadd block, a record form, is the method's` and `The owner setting this plugin's definition beside another tool's` each remove a sentence of a document, and the section says no case, check or test is removed, moved or narrowed. | `skills/implement/orchestration.md` *Under agentic*, the paragraph opening **A route is raised when the work outgrows it** |
| 2026-12-15 | Which prefix the pull request's title takes: `docs:`. | The change rewrites two documents no agent acts on, so that the plugin's IADD document names the specification as where IADD is defined, and no behaviour, check or rule changes. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
