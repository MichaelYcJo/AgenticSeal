# Closing memo: 1796339293-every-committed-screenshot-has-its-link

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate at the branch's HEAD: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2). The build ran `tests/lib/test_screenshots.py`, `tests/skills/test_pr_body.py`, `tests/skills/test_chain_check.py`, `tests/evals/test_rule_cases.py`, `tests/text` and `tests/behaviour`, and linted and formatted the files it changed | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, through `agentic gate` |
| The cases on Linux and Windows. The build ran on macOS alone. Paths git gives in another encoding, and a symbolic link checked out as a file on Windows (`tests/lib/test_screenshots.py`'s listing case with a link, which skips where the platform allows no symbolic link), are held by no run until the pull request's legs | the pull request's `pytest (ubuntu-latest)` and `pytest (windows-latest)` legs, read by the orchestrator |
| The rule changes of `frame/design.md` `## Rule changes` on `docs/forms/the-inspection.md`, `docs/checks/the-pull-request-check.md`, `docs/running/what-a-script-gates.md` and `docs/layout/the-record-layout.md`: the build changes no document of the policy root, and `check:` lines name `tests/lib/test_screenshots.py` and `tests/skills/test_pr_body.py`, which hold the rule | the settle after the release, `skills/settle/SKILL.md` |

## Not done

The links' section stands for work items of a repository that follows Owlery's policy of writing each link in `gaps.md` `## Not done`: the body holds each link twice, once in the section and once in the fold's copy, and Owlery's count passes it (`frame/design.md` *Scope*, out of scope). Whether Owlery's policy still asks for the links in `gaps.md` is Owlery's to weigh, so the build changes nothing there.

Two mutants of `lib/screenshots.py` stayed green and are equivalent to the code. Dropping the guard `if not gitcmd.inside(here, top): return None` of `_top` leaves the listing the same, because git itself refuses a pathspec outside the repository and the listing then reads as one git cannot give; the guard stays for a Windows run, where `os.path.relpath` raises for a path on another drive, which no case here reaches. Dropping the word `HEAD` from `git log -1 --format=%H HEAD -- <path>` leaves the commit the same, since `HEAD` is `git log`'s default; it stays so the command reads as `frame/design.md` H3 states it.
