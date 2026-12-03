# Implementation Plan: every committed screenshot has its link (#1730)

## Technical context

The tree as read at `9d0b33a2e`.

- `skills/code-review/scripts/pr_body.py`: composes the body, folds it under GitHub's limit and compares a body with the composition for `--check` and the body arm (`frame/design.md` G2, G3, G10).
- `skills/code-review/scripts/chain_check.py`, its body arm: compares the pull request's body through `pr_body.py#compared` at GitHub's merge ref (G2, G4).
- `lib/`: the shared readers that `pr_body.py` loads through `lib/sibling.py`, and the home of the new module (*Scope* item 1, G14).
- The texts of *Scope* item 5, listed by G11.
- Owlery's `pr-check/lib/shots.py`, the outside reader of H1 and H2 (G7, G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. `agentic pr-body` writes one link for each committed file from git's listing and history, and the existing body arm holds the body to that composition. | A body composed by a release before this work lacks the section, and the body arm of a later release refuses it (S9). The orchestrator runs `agentic pr-body` again, as it does today after any record changes. | chosen: the command that writes the body writes the links, so no party writes or counts one, and the arm that refuses a body other than the composition refuses a body that lacks one with no second reader (G2). It answers both forms the issue's *Done when* names, `agentic pr-body` and the chain check over the body, through one code path. |
| A2. The chain check counts the links of the body, as Owlery's check does, and the orchestrator writes them by hand into `pr.md` or `gaps.md`. | A party still writes 48 links by hand, and a miss is caught at the pull request instead of prevented. The count reads a fact the body arm already holds, so one body line meets two refusals, and the two readers can disagree on a body the composition does not give. | rejected: a second source for one fact (`skills/core/SKILL.md` *The rule a mechanism is kept against*). |
| A3. `agentic pr-body` refuses a body where the work item's `gaps.md` *Not done* lacks a link of a committed file, and copies the links from there, as Owlery's policy places them. | The orchestrator writes each link by hand and rewrites it at each retake. The command reads a link grammar out of a record a person writes, and the links stand inside the fold, where a reader who does not open it sees none. | rejected: it keeps the hand-written copy that missed (G9), and the owner's comment on #1730 asks for the tree as the source. |
| A4. Keep `agentic pr-body`'s rule that it composes no line but fixed ones, and have the orchestrator write the links in `pr.md`, the orchestrator's part. | The orchestrator writes and counts the links, which is the miss the issue records. | rejected. The premise that keeps the rest of the copy a copy holds: every other section copies a record's lines, and no record holds a link's text to copy (G1). The screenshots are files of the work item's directory, and a link is their one rendering in a body, so composing it reads a record and rewords none. |
| A5. The link names H3's commit, the newest commit of HEAD's history that changed the file. | G5's other shape, a work item whose directory the base already holds with the same content, names another commit at GitHub's merge ref than at the branch's head (S11). | chosen: it holds through the inspection's commit, a merge of the base and the merge ref (G5), so the run after a `cleared` inspection changes no link, and the commit holds the file as HEAD does, which Owlery's count asks. |
| A6. The link names HEAD. | Every commit after the body, the inspection's among them, changes every link, so the body arm refuses each body composed before the last records commit, and at GitHub's merge ref HEAD is a commit no branch keeps. | rejected. |
| A7. The link names the commit the inspection's `target:` line names. | The inspector's `--check` runs before its verdict exists, so the body it checks has no link, and the run after the verdict adds lines it did not check. | rejected. |
| A8. The body arm passes the pull request's head from the event payload, and the composition reads history from there, which also covers G5's other shape. | The arm gains an input, and the composition gains a parameter whose value differs between the arm and every other caller, for a shape the flow does not make (G6). | rejected. |
| A9. The newest commit that changed the file among the commits the base does not reach. | At GitHub's merge ref where the base holds the same content, git's simplification follows the base, which the range excludes, so no commit is named; a file whose last change the base already holds gets no commit at all. | rejected. |
| A10. The section stands after *Operational impact*, before the fold (H4). | A body whose images take a screen each puts the fold's summary further down the page. | chosen: the person who decides the merge reads what changed, what the work removes and what a deployer must not miss before the images, and sees every image without opening the fold. |
| A11. The section stands right after the changelog's. | Each image takes a screen, so `## Removes` and *Operational impact*, which `CONTRIBUTING.md` *What a change to a gate must carry* asks the body to show, stand below every image. | rejected. |
| A12. The section stands inside the fold, or folds under the limit like the other sections. | A reader who does not open the fold sees no image, and a folded section is replaced by a line that names its records, so the body links none of the files, and Owlery's count refuses it. | rejected. |
| A13. Where no file stands under `screenshots/`, nothing of the section stands (H4). | A reader cannot tell from the body that the command looked. | chosen: most work items commit no screenshot (G1), and a fixed line in every body would change the body of every work item, so every pull request whose gate record names an earlier release would fail the body arm (S9). |
| A14. A fixed line naming that the work item committed no screenshot, in every body. | As A13's chosen row states. | rejected. |
| A15. The alt text is the file's path under `screenshots/`, encoded as the link's path is (H1). | A file name outside ASCII reads encoded to a person where the image does not render. | chosen: the encoded text holds no `[`, `]`, `#`, `<` or space, so no file name can put a closing keyword, a `details` tag, a comment opener or a bracket on the line (S7), and Owlery's alt grammar reads it. |
| A16. The alt text is the file's name as it stands. | A file named with `fixes #12`, `<details>`, `<!--` or a bracket puts on the line what GitHub, the release's closer or Owlery's count reads, and the command then needs a refusal for a file's name. | rejected. |
| A17. Every blob git lists under `screenshots/` at any depth has its link (H2). | A file that is not an image renders as a broken image. | chosen: Owlery's count counts every file git carries there (G7), so a narrower set fails its count, and a set kept by extensions is a list of spellings that no script carries (`skills/core/SKILL.md` *The rule a mechanism is kept against*). |
| A18. Where git cannot list HEAD in the work item's checkout while a `screenshots/` stands on disk, the command names it on its `agentic pr-body:` line and writes no section (H5). | A run in local mode names the screenshots on every body it writes. | chosen: in local mode and outside a checkout no commit holds the files, so no link can be written, and the line says why the body shows none. It changes no exit code, as the inspection mark's own unreadable case does (G10). |
| A19. Refuse the body where git cannot list. | Every body of a local-mode work item with screenshots is refused, though nothing the orchestrator can commit there lets a link be written. | rejected. |
| A20. Say nothing where git cannot list. | A work item's screenshots go missing from the body with no line saying why. | rejected. |
| A21. A refusal of a link's line names the file by git's path, not encoded (H5). | none. | chosen: the issue asks that the refusal name each file, and an encoded path outside ASCII does not read as a file's name. |
| A22. The links' reader stands in a module of its own, `lib/screenshots.py` (*Scope* item 1). | none. | chosen: reading git's listing and history for a work item's files is a subject of its own (`agents/framer.md` *A new subject lives in a module of its own*), and `lib/` is where `pr_body.py` loads its shared readers from. |
| A23. The links' reader as units of `pr_body.py`. | The command that copies records gains a second subject, a reader of git's tree and history. | rejected. |
| A24. The heading's text and the text of the section's opening line, where the section names its source as the other sections do. | none. | left to the build: `--check` and the body arm compose them with the same code, Owlery's count reads only the links, and a person reads either wording. |
| A25. How the commit of each file is read: one `git log` per file or one walk of the history. | none. | left to the build: H3 states the commit each must give, and no reader sees the calls. |
| A26. Each further place outside the policy root that states the body's layout and that G11's search did not print. | none. | left to the build: the proofer reads the build's diff against the places the crafter names, in `trail/phases/phase-1.md` under `## What this phase found`. A further place inside the policy root reaches the framer as a gap. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 6; H1 to H5. The `check:` line of the `add` on `docs/forms/the-inspection.md` names `tests/lib/test_screenshots.py`, which this phase writes. | `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py -q`; `bin/test tests/text tests/behaviour -q`; `bin/agentic layout --check tests/lib/test_screenshots.py`; `uvx ruff check` and `uvx ruff format --check` on the files the phase touched. The run on the real path for the issue's *Done when*, with no stand-in: in a `git clone --no-local` of the local Owlery clone under the scratch directory, after `git fetch https://github.com/MichaelYcJo/owlery.git pull/518/head pull/537/head`, a detached merge commit made by `git merge --no-ff --no-edit` of #518's head into the merge base of that head and `v0.3.0` (G4, G8). There, this branch's `bin/agentic pr-body agentory/threads/1796009936-the-commits-show-what-the-inspection-reads --body <file>` writes a body whose section holds 48 links, and Owlery's `pr-check/lib/shots.py#count` at `40b6cea39` refuses nothing over it. The same body with the section's lines removed makes `bin/agentic pr-body … --check` exit 1 naming each of the 48 files, and makes this branch's `skills/code-review/scripts/chain_check.py --baseline <that merge base> --root <clone>`, with `GITHUB_HEAD_REF` naming #518's branch and `GITHUB_EVENT_PATH` naming a payload of that body, refuse a line of the body arm naming each of them; with a payload of the whole body, the arm refuses no line. The same `bin/agentic pr-body` at #537's head writes 18 links. | |

## Overlap with the release

Read on 2026-12-04, from the spawn prompt and each issue; no other item of the release had committed a frame.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1598 | This item's build extends `tests/skills/test_chain_check.py`, the body arm's cases, and `tests/skills/test_pr_body.py`. #1598 rewrites the inline section cuts of test modules, `tests/skills/test_chain_check.py` among them. | #1730 | The run's order in the milestone's description, read on 2026-12-04, starts #1598 once this item has merged. That order lets #1598's rewrite meet this item's cases in the file, inside the rounds #1598 spends anyway; the other order would put a rewrite of the file inside this item's rounds. |

#1822 (`.github/workflows/test.yml`), #1804 (`.github/scripts/publish_release_note.py`, `release_mark.py` and their cases under `tests/github/`), #1816 (`evals/scripts/noninferiority.py` and `tests/evals/`) and #1685 (a paragraph of `skills/implement/orchestration.md`) change no file this item changes, and none changes the body's composition or a check this item's change reads.

## Operational impact

- **Compatibility.** A pull request already open whose work item committed screenshots needs `agentic pr-body` run again once this release is installed, since its body lacks the section. A repository whose pull request check runs the release the gate record names refuses such a body when the record names an earlier release than the command that wrote the body, and the command's line naming both releases says so (S9). A work item with no screenshot composes the same body under both (S4). A body this release composes for an Owlery work item with screenshots holds the section beside the links that work item's `gaps.md` holds by Owlery's policy (G9).
- **Failure direction.** The change blocks more: a ready pull request whose body lacks a committed screenshot's link fails. A wrong deny falls on G5's other shape, which the flow does not make (S11), and on a body composed by another release (S9), which the command's line names. A wrong allow falls where git cannot list HEAD in the check's checkout, where the section is absent from the composition and the notice names it. The deny is the cheaper mistake here: its repair is one run of `agentic pr-body`, and an allowed miss is a body whose reader never sees the shots.
- **Prompt budget.** None: the change asks no person anything.
- **Platforms.** The build runs on macOS. Linux and Windows run the suite on the pull request's CI legs, which answer for paths git gives in another encoding and for a symbolic link checked out as a file on Windows.
- **What the gate reads.** It reads no form a person writes: git's listing of HEAD and git's history for each file. It names as not read nothing, and names a `screenshots/` git cannot list (H5). Whether a screenshot shows what the change touched is the proofer's and the person's.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
