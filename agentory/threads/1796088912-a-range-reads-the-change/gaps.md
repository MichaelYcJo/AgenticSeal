# Closing memo: 1796088912-a-range-reads-the-change

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, at the tree after the review rounds (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, by `skills/agent-contract/SKILL.md` rule 2 and `skills/verify/orchestration.md` *The broad gate* |

## Not done

**The `git diff -W` the command reads still joins nearby units under a person's `diff.interHunkContext`.** The module docstring of `skills/implement/scripts/range_read.py`, under "Edge cases", said git's joining of nearby hunks is switched off, so no configuration can put text into what the command prints. The `-U0` calls pass `--inter-hunk-context=0`, and the `-W` call of `_prose` does not. The read of this phase's range met that sentence, and the bullet now says what the code does. In a repository made under the crafter's scratch directory, with three functions of nine lines and a change in the first and the third, `git diff -W` printed two hunks, and `git -c diff.interHunkContext=20 diff -W` printed one hunk, `@@ -1,30 +1,30 @@`, that holds the unchanged second function (executed). The script takes the `-W` hunk that holds a change as that change's unit, so under that configuration the unchanged function prints as part of the changed one's unit. The cut of this work bounds what that adds to the bound's lines on either side of each change. It was not fixed here: design *Scope* item 10 keeps the git commands and options the command runs out of this work. The repair is `--inter-hunk-context=0` on the `-W` call and a case under `HOSTILE`'s `diff.interHunkContext` with two changed units around an unchanged one, and the orchestrator decides whether it goes to an issue.
