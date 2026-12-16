# Review round 1: 1797320444-a-shared-pane-asks-the-route-twice

```iadd
target: 8b8d391b against origin/release/next
```

This is the first round, so no earlier record carries a coordinate into it. The round re-established on its own every fact it states, except these, which it carried from `frame/design.md` and did not open: G3's reading of Owlery's `pane-chain.ts`, G7's reading of Owlery's `hooks.ts`, G9's reading of this machine's Claude Code settings, G10's reading of the installed Owlery app, and G13's run of `hooks/ask-under-automation.py`. For G7 the round read Owlery's `docs/architecture.md` *What each session loads* in its place, and that section names the same three variables and the same panes.

## Findings

### 1. README.md, README.ko.md and SECURITY.md say the session-start hook reads one variable of the environment, and the hook reads two

```iadd
severity: should
kind: unforeseen defect
location: `README.md:413-415`, `README.ko.md:409-410`, `SECURITY.md:28-30`, `hooks/core-start.py:47`
evidence: read `hooks/core-start.py:47`, `hooks/core-start.py:48`, `lib/core.py:200`; executed `git grep -n -F "one variable" -- README.md README.ko.md SECURITY.md docs lib hooks`, `git grep -n -F "nothing else of the environment"`, `git grep -n "변수 하나만"`
```

Why it matters: `SECURITY.md` *What this project is, and where its risk actually sits* is where a person learns what each hook reads before it runs unasked in their session. The build added that the `SessionStart` hook's `OWLERY_CHAIN` is "the one variable of the environment it reads" (`SECURITY.md:30`). `README.md:414` says "the hook reads that one variable and nothing else of the environment", and `README.ko.md:410` says the same in Korean ("환경에서 이 변수 하나만 읽습니다"). The hook also reads `CLAUDE_PLUGIN_ROOT` from the environment at `hooks/core-start.py:47`, as it did before this change, so each of the three sentences tells a person something false about the hook's inputs. `frame/design.md` *Scope* item 4 asked that `SECURITY.md` name the variable among what the hook reads. It did not ask for a claim that the variable is the only one. The three `git grep` commands on the evidence line printed exactly these three lines. A search on these words is a sample under contract rules 12 and 19, and a sentence that states the same claim in other words would escape it. The round read every line the diff adds to the three files and found no other such sentence. The fix keeps the fact the frame asked for, that the hook reads the variable, and drops the claim that it is the only variable read. After the edit, rewrap each paragraph to 88 display columns, as `tests/behaviour/test_docs_line_wrap.py` requires.

```text
README.md, the `SessionStart` bullet of *What runs on your machine*:
  replace  "(#1691); the hook reads that one variable and nothing else of the
           environment."
  with     "(#1691)."

README.ko.md, the same bullet of *내 컴퓨터에서 도는 것*:
  replace  "이 변수는 Owlery 데스크톱 앱이 Owl Chain 을 싣는 칸에 두는 것이고(#1691), 훅은
           환경에서 이 변수 하나만 읽습니다."
  with     "이 변수는 Owlery 데스크톱 앱이 Owl Chain 을 싣는 칸에 두는 것입니다(#1691)."

SECURITY.md, the hooks bullet:
  replace  "`OWLERY_CHAIN`, the one variable of the environment it reads, the"
  with     "`OWLERY_CHAIN`, a variable of the environment it reads for that, the"
```

```iadd
verdict: fixed 08631924
answer: The three sentences are changed as the paste-ready fix gives them, read against `hooks/core-start.py:47`, which reads `CLAUDE_PLUGIN_ROOT` too: `README.md` and `README.ko.md` lose the clause that the hook reads one variable alone, and `SECURITY.md` now says `OWLERY_CHAIN` is a variable the hook reads for that, which keeps the fact the frame's Scope item 4 asked for. The evidence's three `git grep` commands print nothing after the fix. The sample for the same claim in other words was `git grep -n -i -e 'one variable' -e 'only variable' -e 'nothing else of the env' -e '변수 하나' -e 'only reads' -e 'reads only' -e 'reads that'` over `README.md`, `README.ko.md`, `SECURITY.md`, `docs`, `lib`, `hooks`, `tests/hooks`, `tests/lib` and this work item's files outside the round records. Its hits state no claim about what the hook reads, except `tests/lib/test_owl_chain.py:4`, whose sentence is about the module and is true. It is a sample, and a sentence in words none of those terms use is not found by it. `tests/behaviour/test_docs_line_wrap.py` gave 54 passed and the `Fast checks` command exited 0 after the fix.
```

## Confirmations

What matched: the change does what option (c) of the issue asks. `hooks/core-start.py:48` hands the process's environment to `lib/core.py#output`, `lib/core.py:200` returns nothing where `lib/owl_chain.py#holds` answers yes, and that check stands before the root check, so it holds whether or not the repository holds a root (read). Owlery's `docs/architecture.md` *What each session loads* says the daemon sets `OWLERY_CHAIN` in a pane that carries the Owl Chain and in no direct-route or shell pane (executed: `gh api repos/MichaelYcJo/owlery/contents/docs/architecture.md`, its lines 204 and 210 read). Whether a real pane then asks the route once is the first row of `## Not judged`.

What matched: what worked before still works. `lib/core.py#output` takes the environment as a third argument that defaults to `None`, and `None` holds no chain (`lib/owl_chain.py:29-30`). Its one caller in the tree is `hooks/core-start.py:48`, and `agentic payload` calls `lib/core.py#rendered` at `skills/verify/scripts/payload_meter.py:396`, which has no such argument (executed: `git grep -n "core.output\|\.output("` over the Python files). No other hook, skill or `agentic` command reads the variable (executed: `git grep -n "core-start\|OWLERY"` over `tests`, `evals`, `bin`, `lib`, `skills`, `agents` and `hooks`), which is scenario 4. A hook that cannot import `lib/owl_chain.py` raises inside `main`, and the `__main__` block at `hooks/core-start.py:68-72` turns the raise into exit 0 with nothing printed, which is scenario 8 (read). `ruff.toml:44` lints `lib/*.py` at `py39`, which covers the new module the hook now loads (read).

What matched: the tests protect the change. The round broke each of the two seams the diff touches, the hook handing the environment to `lib/core.py#output` and `output` asking `owl_chain.holds`, one at a time in its clone. A case failed against each break (`## Probes`).

What matched: the subject the frame placed in a module of its own, `lib/owl_chain.py` (*Scope* item 1), holds all of its logic there. `lib/core.py` and `hooks/core-start.py` only call it or hand it the environment (read: the diff of both files).

The new cases were read against their groups and against `agentic layout --pairs`, which names none of them. `tests/hooks/test_core_start.py::Test_main::test_accepts_a_session_whose_chain_variable_is_empty_or_absent` is the only case that runs the hook process with the variable present and empty. `tests/lib/test_owl_chain.py::Test_holds::test_accepts_the_process_environment_as_a_mapping` is the only case of `holds` that hands it `os.environ`. So each covers something its group does not already cover.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The issue's first *Done when* line on the real path: a chain pane with the plugin enabled asks the route once before the first edit, and the route it records is the one the daemon stores. The round's cases run the hook with a stand-in environment, so they show nothing about whether a real pane's hook receives `OWLERY_CHAIN`, or about whether Owlery's head holds a session that still invokes `skills/implement/SKILL.md` (G14). | `frame/plan.md` *The real-pane check*, runs 1 and 2; `gaps.md` `## Not verified`, its first two rows | the orchestrator, by runs 1 and 2; the repository owner, at the later act |
| The issue's second *Done when* line names `docs/architecture.md`, which this repository has never held (executed: `git log --oneline --all -- docs/architecture.md` printed nothing), and the line is copied from owlery#455, whose repository holds such a file. The build writes the choice and its grounds in both editions of `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself*, which matches the design's `to` text word for word once whitespace is normalized (executed). Whether that place answers the issue is `frame/questions.md` Q1, which is still `open`, with a person named as the one who answers it. | `frame/questions.md` Q1 | the orchestrator, who puts Q1 to the person |
| The full suite, the repository-wide lint and the typecheck. The phase record and `gaps.md` label them `unverified` and name the orchestrator, and that label is honest. | `gaps.md` `## Not verified`, its fourth row | the orchestrator, in the broad run |
| The hook's cases on Linux and Windows. | `gaps.md` `## Not verified`, its fifth row | the pull request's checks |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_owl_chain.py tests/lib/test_core.py tests/hooks/test_core_start.py -q -p no:xdist`, in `<clone>`, a `git clone --no-local` of the branch at `8b8d391b` in the round's scratch directory | 38 passed. This built the clone's own virtual environment and is the run the two breaks below compare against. |
| The same command, with `hooks/core-start.py:48` edited to `core.output(cwd, root)` through the `Edit` tool, then restored | 1 failed, 37 passed: `tests/hooks/test_core_start.py::Test_main::test_refuses_to_print_into_a_pane_that_carries_the_owl_chain` |
| The same command, with `lib/core.py:200` edited to `if False and owl_chain.holds(environ):` through the `Edit` tool, then restored | 2 failed, 36 passed: that case, and `tests/lib/test_core.py::Test_output::test_refuses_an_environment_that_holds_the_owl_chain` |
| `bin/agentic layout --pairs`, in `<clone>` | 214 pairs, none naming a case of `tests/lib/test_owl_chain.py`, `tests/lib/test_core.py` or `tests/hooks/test_core_start.py` |
