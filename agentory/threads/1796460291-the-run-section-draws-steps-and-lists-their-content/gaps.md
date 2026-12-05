# Closing memo: the run section draws its steps and lists their content (#1852, #1847)

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check over the tree after phase 3 | the orchestrator, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places the broad run |
| Phase 1's suites on Ubuntu and Windows: phase 1 ran them on macOS alone, `lib/frame_parts.py` and its `git cat-file --batch` and `git diff-tree -p -U0` commands among them | the orchestrator, through the pull request's runs of `.github/workflows/test.yml` |
| Phase 2's suites on Ubuntu and Windows: phase 2 ran them on macOS alone | the orchestrator, through the pull request's runs of `.github/workflows/test.yml` |
| Phase 3's suites on Ubuntu and Windows: phase 3 ran them on macOS alone | the orchestrator, through the pull request's runs of `.github/workflows/test.yml` |
| closed `#1852`'s first *Done when* item read in the pull request body over #1842's work item. At `7f9a02fc2` the body `agentic pr-body` wrote there folded `## Path of the work item` to its heading and one line, since the section was the body's longest. The framer's fold at `8d944f296` decided the body folds the section last (`frame/design.md` H4, `frame/plan.md` A9), and phase 3 built it | phase 3's run at `a4ba5f92e`, from the top of a worktree of `pull/1849/head` (`d54b5ba5f`) in a clone under the scratch directory: `bin/agentic pr-body agentory/threads/1796386002-the-path-tells-questions-choices-and-work --body <scratch file> --base 1debcd120` exited 0 and printed ``agentic pr-body: folded `## Review rounds` so the body stays within GitHub's 65,536 characters; each folded section names the record that holds it``. The body holds `## Path of the work item` whole: 29 nodes, each a number and a kind alone, and a list of 29 items whose lines each stand in `bin/agentic path`'s list in the same order. No line ends in `...`, and no subject of a commit that changed that work item's `frame/design.md` stands in it. `--check` of that body exited 0 (`trail/phases/phase-3.md`). The page is the next row's |
| #1852's first and fourth *Done when* items on GitHub's page: the flowchart and the list as GitHub draws them | the person `frame/questions.md` Q1 names, on the pull request's page |
| #1847's rule in the policy root: `## Rule changes` written into the policy documents | the settling session, at the settle after the release that carries this work; before the merge, the round that reads `## Rule changes` holds each operation against the build |

## Not done

nothing
