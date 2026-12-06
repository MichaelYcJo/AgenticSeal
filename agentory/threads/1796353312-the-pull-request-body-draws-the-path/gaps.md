# Closing memo: 1796353312-the-pull-request-body-draws-the-path

## Not verified

| Item | Who must answer |
|---|---|
| closed Whether GitHub's page or a Markdown preview draws the Mermaid form `agentic path --mermaid` prints as a flowchart, with its decisions, the answers on its edges and the marked step readable, where a label holds `#` in a reference such as `round-1#1`. The cases hold the block's text and the text form's real-path run stands for it | answered: #1852, in which the owner read the section of #1849's body on GitHub's page on 2026-12-05: the page draws the `<details>` section's Mermaid block as a flowchart, one tall column of narrow boxes whose sentences, cut at 80 characters, do not read; #1853 redrew the section |
| closed The `tests` workflow's Windows and Linux legs over the commits of both phases: `gh workflow run test.yml --ref feat/1805-a-pull-request-body-never-draws-its-path` made run 47270370830 at `abf75d441`, the branch with both phases, both fix passes and the merge of `release/next`; `gh run view 47270370830` reads `success`, with each `pytest` leg a success: the four Windows 3.12 groups, ubuntu 3.12, ubuntu 3.14 and macOS 3.12 | the orchestrator, executed 2026-12-04 |
| closed How GitHub's page draws the section the body now holds: a `<details>` of its own with a Mermaid block inside it, after the screenshots' links and above the body's fold. The cases hold the lines, and the real-path run read the file, not a page | answered: #1852, in which the owner read the section of #1849's body on GitHub's page on 2026-12-05: the page draws the `<details>` section's Mermaid block as a flowchart, one tall column of narrow boxes whose sentences, cut at 80 characters, do not read; #1853 redrew the section |
| closed The pull request's check run over a body with the section, at GitHub's merge ref in CI: the cases compose the section at a merge commit in a temporary repository (`test_accepts_the_same_drawing_after_the_gate_the_inspection_and_a_merge`) and call the body arm through `chain.body`, and no run was made in the workflow | answered: pull request #1838's hygiene `release` job (run 47272759432) at `20a81d1d2`, on GitHub's merge ref, passed over a body holding `## Path of the work item` with its `<details>` block and Mermaid fence |

## Not done

The broad gate was not run, as contract rule 2 gives it to the orchestrator. `docs/` was not edited: its operations are the settle's (`frame/design.md` `## Rule changes`). A shorter `refused:` line where a body lacks the whole section was not built: `_check` names a run of inserted lines in full, as it does for a missing mark or links, and the frame states no other form (`trail/phases/phase-2.md` *What this phase found*).
