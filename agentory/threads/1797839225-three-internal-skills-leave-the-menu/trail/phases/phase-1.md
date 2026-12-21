# Phase 1: 1797839225-three-internal-skills-leave-the-menu

## What this phase found

**The frame holds, read against HEAD `6555acab1` before the build.** The frontmatter of the three skills held `name` and `description` alone, and the agents' `skills:` lists name `core` and `agent-contract` only, as `frame/design.md` *Grounding* states. `frame/questions.md` holds no open row, and `agentory/follow-up.md` holds no row this work is the prerequisite of. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**A choice taken from a `left to the build` row: the case stands in `tests/behaviour/test_chain_hooks_hardening.py`.** The file already holds `skill_groups` and the case that refuses `disable-model-invocation: true` on a preloaded skill, so the new case sits with its group, `test_the_skills_only_the_parties_open_stay_out_of_the_menu_and_loadable`, parametrized over the three names. Only this repository's suite runs it, so no other program and no later phase breaks on the file. Judged against `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, *A new test starts from its group*.

**The new case was shown red by mutation, one mutant for each skill and one for the second guard.** Each mutant replaced `user-invocable: false` with `user-invocable: true` in one skill's frontmatter, and a last one added `disable-model-invocation: true` to `skills/verify/SKILL.md`; each run stopped on the case for that skill.

```
agentic mutate skills/verify/SKILL.md --replace "user-invocable: false" "user-invocable: true" --tests "bin/test tests/behaviour/test_chain_hooks_hardening.py -x -k skills_only_the_parties -p no:xdist"
FAILED tests/behaviour/test_chain_hooks_hardening.py::test_the_skills_only_the_parties_open_stay_out_of_the_menu_and_loadable[verify]
```

**The broad file's other case, `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, fails until `gaps.md` stands**, so it failed on the run before this commit and passes with it.

**S1 and S2 are unrun by the build.** Each starts a headless session, which the orchestrator takes, and each is a row of `gaps.md` `## Not verified`. The `Fast checks` command exited 0 over the tree; the `agentic rules --check` line `skills/agent-contract/SKILL.md:343 ... not read` is the file's, and no line this phase wrote.
