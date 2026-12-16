# Design: IADD is defined twice (#1657)

## Grounding

The tree as read at `f0ad3b7a`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout* | The work's subject is the text of two documents of the policy root, `docs/method/iadd.md` and `docs/README.md`. So its build edits them directly in its pull request, and `## Rule changes` holds no operation for the settle. |
| `docs/README.md` *docs/method/* | `docs/method/iadd.md` governs nothing, and no agent acts on it: a person opens it to learn what IADD is. The change reaches a person who reads the document and no agent's behaviour. So the phase is verified by reading the document and by the suites that read its file, and by no new case (`frame/plan.md` *Alternatives considered*). |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Nothing is kept beside the tree to stay in step with it. The document therefore records no version of the specification, no commit it was checked against, and no copy or numbering of the specification's text, since each would have to follow a repository this one does not hold (`frame/plan.md` *Alternatives considered*). |

G1. executed: `gh issue view 1657 --json body,comments` on 2026-12-15. The body's *Done when* holds four items: the two definitions and the table of what agrees and differs stand in this issue; the owner has decided each difference; the merged specification has a place and both tools cite it; Owlery moves its records folder from `seal/` to `iadd/`. Three comments of the owner follow, all of 2026-11-28. The first names `MichaelYcJo/owlery#353` as the one place of the comparison and the decisions, names `MichaelYcJo/iadd-workflows` `spec/` as the specification's place, and calls the fourth item out of date. The second says the specification holds IADD's principles alone, that the record forms left it, and that it carries no version. The third says the specification asks nothing of the plugin, and that the earlier lists of what `docs/method/iadd.md` must state no longer stand: the version followed, the mapping and the commit last checked. It leaves how the plugin describes its relation to IADD to the plugin.

G2. executed: `gh issue view 353 -R MichaelYcJo/owlery --json body,comments` on 2026-12-15. The issue is closed. Its comment of 2026-11-28T08:16:43Z, *Step A, decided by the owner on 2026-11-28*, holds the comparison of Owlery's `docs/iadd.md` and this plugin's `docs/method/iadd.md` row by row, with the owner's decision on each row. Its *Next* paragraph gives Owlery's own document a work item in that repository, and names this issue as this plugin's side.

G3. executed: `gh issue view 5 -R MichaelYcJo/iadd-workflows --json body,comments` and `gh pr view 5 -R MichaelYcJo/iadd-workflows --json number,state,mergedAt,mergeCommit` on 2026-12-15. The pull request merged on 2026-11-28T09:15:51Z. Its body takes the record forms out of the specification, the `iadd` block among them, and says each product defines its own records in its own documents. It takes the product identifiers out of the specification's names, among them `agentory/`, the `iadd` block and `IADD-Routing:`. It removes the specification's section on versions, and says a change to the specification asks no product to change.

G4. executed: `gh pr view 360 -R MichaelYcJo/owlery --json number,title,state,mergedAt` on 2026-12-15. The pull request merged on 2026-11-28T07:50:28Z, titled "chore: this repository's records move to agentory/ and its check to inspection at 0.2.0". So Owlery's records moved to `agentory/`, and not to `iadd/` as the fourth *Done when* item says.

G5. executed: a `git clone --no-local` of `MichaelYcJo/iadd-workflows` in the framer's scratch directory on 2026-12-15, at `b3088b9`, which `git for-each-ref --contains` lists there on `refs/heads/main`. `spec/iadd.md` opens "This document is the source definition of IADD". Its *8. Products* table gives `agentic`'s own definition as `docs/method/iadd.md` and the record forms stated in its `docs/forms/`. `grep -n "docs/method/iadd.md"` printed the same path in the table of `spec/iadd.ko.md`. The same section says the specification is a source to consult and not a checklist a product is checked against. Its *7. Names* table holds neither the `iadd` block nor `IADD-Routing:`.

G6. read: `docs/method/iadd.md`. Three of its sentences say that this plugin's document defines the method, or that one of the plugin's records belongs to the method. The title is "The IADD definition", and the opening paragraph begins "This document defines IADD". In *The names*, the row `IADD` reads "the method this document defines", and the row of the `iadd` block ends "a record form, and so the method's". These sentences are what makes IADD defined twice, now that G5's specification is the method's source definition. They stand in this repository, and they are what the issue asks to change. The document's other sections state the plugin's own process, the source of each principle in this plugin's files, the plugin's names and Korean names, and the owner of each record's form.

G7. read: `docs/README.md` *docs/method/*. The group's paragraph opens "A person who wants to know what IADD is opens this, and so does the owner when this plugin's definition is set beside another tool's". The row of `docs/method/iadd.md` says the file answers "what IADD is, the principles it stands on and the source of each". That comparison was made in G2, and the specification places both products under it and not beside each other (G3).

G8. executed at `f0ad3b7a`, for each other place that states the plugin defines IADD or cites the document. `git grep -n "method/iadd"` printed three places: `docs/README.md` (*Scope* item 4), the list of `tests/behaviour/test_docs_line_wrap.py` (G9), and a phase record of the work item `1797303090`, which speaks of the broad gate and holds as it stands. Then `git grep -n -i -e "IADD is " -e "the method's" -e "method this" -e "defines IADD" -e "IADD's definition" -e "definition of IADD" -e "IADD specification" -e "specification of IADD" -- ':!agentory/threads' ':!agentory/follow-up.md'` ran, with its lines under `docs/experiments/` left unread, since that directory holds measurements and no policy. It printed these lines:
- `README.md`: "It is the method's name". This holds, since IADD is the method's name in G5's specification too.
- `docs/README.md`: the group paragraph of G7 (*Scope* item 4).
- `docs/method/iadd.md`: the opening paragraph and the rows `IADD` and the `iadd` block (*Scope* items 1 to 3). The sentence "IADD is Independent AI-Driven Development" and the lead "IADD is the method, and a product only expresses it", with the next sentence's "the method's name", hold, since G5's *1. What IADD is* and *7. Names* state the same.
- `skills/implement/scripts/agentic.py`: a comment on a compression method, which is unrelated.

`git grep -n -i "IADD definition"` printed the title of G6 and a comment of `tests/behaviour/test_docs_line_wrap.py`, "The IADD definition (#1651), written wrapped and in at birth". The comment states what #1651 wrote and holds as it stands. No file of the tree cites a heading of `docs/method/iadd.md`. `README.md` and `README.ko.md` say the plugin runs IADD and link the site built from the specification, and neither says the plugin defines IADD. These searches are a sample, and the row on further places in `frame/plan.md` *Alternatives considered* leaves the rest.

G9. read: `tests/behaviour/test_docs_line_wrap.py` holds `docs/method/iadd.md` in its list, with `LIMIT = 88` columns for each prose line. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads a citation of a section only where the path's first segment is a top-level entry of this repository. Executed `ls -d spec` printed that no top-level `spec` stands here, so a citation of the specification's own `spec/iadd.md` is not read by it, while the document's citations of this plugin's sections stay read. `tests/censuses.py` *ALLOWED_DOMAINS* holds `github.com`, so a link to the specification's repository passes the census. `tests/behaviour/test_this_repository_passes_its_own_checks.py` *Test_agentic_fold* runs `agentic fold` over this repository and asserts that the index `docs/README.md` names every document of the policy root.

## Scope

1. `docs/method/iadd.md`: the title and the opening paragraph say that the document is this plugin's account of how it holds IADD, and not the definition of IADD. The opening names where IADD is defined: the specification, `spec/iadd.md` of `MichaelYcJo/iadd-workflows`. It states the plugin's relation to that specification as the plugin's own stance: the plugin takes from the specification what serves it, and the specification binds nothing in this plugin, which keeps its rules in the files each principle names. The opening keeps its sentences that the document governs nothing and that each principle's named file is the rule (S1).
2. `docs/method/iadd.md` *The names*: the row `IADD` names the method as the one the specification defines, and keeps its sentence on *the IADD process* (S1).
3. `docs/method/iadd.md` *The names*: the row of the `iadd` block says the block is a record form of this plugin, whose form `docs/forms/the-round-record.md` *The round record* owns, and no longer calls it the method's. No sentence of the document says that a record form is the method's (S2).
4. `docs/README.md` *docs/method/*: the group's paragraph and the row of `docs/method/iadd.md` describe the document as this plugin's account of how it holds IADD, and name where the method is defined. The paragraph's clause on the owner setting this plugin's definition beside another tool's goes. The paragraph's sentence that no agent acts on the document, with its reason, stays (S3).
5. The document's path stays `docs/method/iadd.md` (H1). Every section other than those items 1 to 3 change stays as it stands: *What IADD is* after its opening paragraph, *The principles*, the other rows of *The names*, the Korean names, and *The record forms*. They state the plugin's own process, sources and names, and the specification gives no reason to change them (G5, G6).
6. Out of scope, each for its reason:
   - Aligning the principles to the specification's wording or numbering, and listing where the plugin departs from it. The third comment retired both as requirements (G1), and `frame/plan.md` *Alternatives considered* weighs and drops each as the plugin's choice.
   - `README.md`, `README.ko.md` and `.claude-plugin/plugin.json`. They say the plugin runs IADD and link the site built from the specification, and nowhere say the plugin defines it (G8).
   - Owlery's own document, and anything in `MichaelYcJo/iadd-workflows`. Each belongs to its own repository, and the specification already names this document by its path (G2, G5).
7. The issue's *Done when*, as the owner's comments of 2026-11-28 leave it (G1):
   - "Both definitions are written, and the table of what agrees and what differs stands in this issue": the table stands in `MichaelYcJo/owlery#353`, which the first comment names as its one place (G2). Nothing of it is left for this repository.
   - "The owner has decided each difference": done in the same comment of `MichaelYcJo/owlery#353`, and amended by `MichaelYcJo/iadd-workflows#5` (G2, G3). Nothing is left.
   - "The merged IADD specification has a place, chosen then, and both tools cite it": the place is `MichaelYcJo/iadd-workflows` `spec/` (G1, G5). This plugin's citation of it is items 1, 2 and 4, in the form the third comment leaves to the plugin. Owlery's citation is Owlery's own work item (G2), outside this repository.
   - "Owlery's own repository moves its records folder from `seal/` to `iadd/`": retired by the first comment, since Owlery moved its records to `agentory/` in `MichaelYcJo/owlery#360` (G4). It is Owlery's, and nothing is left for this repository.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 one definition of IADD | Given a person who opens `docs/method/iadd.md` to learn what IADD is, when they read its title, its opening paragraph and the row `IADD` of *The names*, then they read that IADD is defined by the specification `spec/iadd.md` of `MichaelYcJo/iadd-workflows`, that this document is the plugin's account of how it holds IADD, and that the plugin takes from the specification what serves it. No sentence of the document says the document defines IADD. | the build reads the title, the opening paragraph and the row at HEAD and quotes them in `trail/phases/phase-1.md`; the review round reads the whole document for a sentence that still claims the definition |
| S2 the plugin's records are the plugin's | Given the same person, when they read the row of the `iadd` block, then it calls the block a record form of this plugin and names `docs/forms/the-round-record.md` *The round record* as the owner of its form, and no sentence of the document calls a record form the method's. | the build quotes the row at HEAD in `trail/phases/phase-1.md`; the round reads the document |
| S3 the index says the same | Given a person who reads `docs/README.md` *docs/method/*, when they read the group's paragraph and the row of `docs/method/iadd.md`, then both describe the document as the plugin's account of how it holds IADD, and the paragraph no longer sends the owner there to set the plugin's definition beside another tool's. | the build quotes both at HEAD in `trail/phases/phase-1.md`; the round reads them |
| S4 the specification's citation still leads here | Given a reader of the specification's *8. Products* table, which cites this document by its path (G5), when they follow the path after the merge, then the file stands there. | `tests/behaviour/test_this_repository_passes_its_own_checks.py` *Test_agentic_fold*, which asserts that the index names every document (G9); the build's `git diff --name-status` of the phase shows no rename |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The document's path stays `docs/method/iadd.md`. | the *8. Products* table of `spec/iadd.md` and `spec/iadd.ko.md` in `MichaelYcJo/iadd-workflows`, which cites the path (G5); the row of `docs/README.md` *docs/method/* |

## Rule changes

- nothing
  why: The work item's subject is the text of two documents of the policy root, `docs/method/iadd.md` and `docs/README.md`, so its build edits them directly in its own pull request, as `skills/implement/SKILL.md` *Document layout* states, and no operation waits for the settle.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The claim that this document defines IADD | `docs/method/iadd.md` *The IADD definition*, its opening paragraph, and *The names*, the row `IADD` | The method's source definition is `spec/iadd.md` of `MichaelYcJo/iadd-workflows`, which the owner set (G1, G5). The document names it in the claim's place (*Scope* items 1 and 2). |
| The claim that the `iadd` block, a record form, is the method's | `docs/method/iadd.md` *The names*, the row of the `iadd` block | The record forms left the specification, and each product defines its own (G3). The block's form stays owned by `docs/forms/the-round-record.md` *The round record* (*Scope* item 3). |
| The owner setting this plugin's definition beside another tool's, as a reason to open the group | `docs/README.md` *docs/method/*, the group's paragraph | The comparison was made and decided in `MichaelYcJo/owlery#353` (G2), and the products stand under the specification and not beside each other (G3), so no reader opens the group for it. |

The work adds no mechanism, and removes, moves or narrows no case, check or test.

Framed 2026-12-15 by framer, before the build.
