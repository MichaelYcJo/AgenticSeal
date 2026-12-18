# Review round 1: 1797553874-a-graph-index-narrows-the-reading

```aicd
target: 986bd3d1 against 6f79913f
```

In this record `<dir>` is `agentory/threads/1797553874-a-graph-index-narrows-the-reading`. `<pilots>` is the orchestrator's scratch directory for this work item, which holds both pilots' side files and traces. `<cwd>` is the case's working directory inside a kept eval run, `<tmp>/e-*/home/cwd`, the clone the case prompt names. `<tmp>` is the system's temporary directory, `<round-scratch>` this round's scratch directory, and `<W>` is `dacd5b74`, as `frame/design.md` *Data & interfaces* defines it. This is the first round, so no fact is carried from an earlier round, and every fact below was read or run in this round. The range holds a merge of the base, `986bd3d1`. `git show 986bd3d1` prints no resolution diff, so this round reviewed the branch's own commits and held the records against the merged tree.

## Findings

### 1. The run stops with no reading on a sandbox rule that the pilots' own traces contradict, and the records offer only two ways for a third run on that rule

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797553874-a-graph-index-narrows-the-reading/changelog.md:3`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/frame/plan.md:71`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/trail/phases/phase-2.md:16`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/trail/phases/phase-2.md:20`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/gaps.md:14`
evidence: executed `python3 <round-scratch>/list_calls.py <pilots>`, which prints each shell call of both pilot traces with the tail of its result; `git show 48d035aa:.github/scripts/run_tests.py | grep -n "could not build the virtualenv"` (line 507); `git grep -n -F -e 'only from the plugin tree' -e 'system directory' -e 'directory of the system' -e 'Two ways are open' -e 'Neither way' -e 'runs neither' -e 'does not run a command installed' 986bd3d1 -- <dir>`; read `<pilots>/pilot-proofer.raw/traces/000.jsonl:18`, `:59-60`, `<pilots>/pilot2-proofer.raw/traces/000.jsonl:30-31`, `:34-35`
```

Why it matters: the issue's *Done when* accepts two results. The work item delivers neither of them. It stops after two pilots and gives no reading, so the answer to stage 1's first question, whether the change does what the issue asks, is no. The stop and its account rest on one stated rule of the eval's sandbox. The correction row at `frame/plan.md:71` gives it as the answer to G11: "the eval's OS sandbox runs a session's commands only from the plugin tree and the system's directories". The changelog repeats the rule, and the release note publishes the changelog. The changelog then says a third attempt needs one of two things: "either the eval runner places it inside the plugin tree it extracts, or the owner allows an install into a system directory". The owner reads that sentence when deciding whether to fund a third attempt and how. The next framer of #1554 reads it as the list of places the tool can stand. Both options it names cost more than the one it leaves out: a change to `evals/scripts/noninferiority.py`, or a write into a system directory of the owner's machine.

The pilots' traces contradict the rule. In both pilots the proofer ran `timeout <n> bin/test ...` in `<cwd>` (pilot 1 trace line 59, pilot 2 trace line 34). Each result prints "bin/test could not build the virtualenv at `<cwd>`/.venv" (lines 60 and 35). That message comes from `.github/scripts/run_tests.py:507` at the case's recorded commit `48d035aa`, and `bin/test` runs that script with `exec python3`. So inside the same sandbox a `#!/usr/bin/env sh` script under `<cwd>` ran. `<cwd>` is the case's clone, not the plugin tree and not a system directory. The `code-review-graph` entry point that pilot 2 saw refused is also a `#!/bin/sh` script. So the sandbox does not refuse every command outside the plugin tree and the system's directories. What the pilots show is narrower: it refused `exec` under `<tmp>/crg-1797553874` (pilot 2, `operation not permitted: code-review-graph`).

Pilot 1 shows less than the records say of it. Its call was `code-review-graph status >/dev/null 2>&1; echo $?`, which printed `127` alone (trace line 18). The correction row's own grounds say it "named no cause". `phase-2.md:16` still states the result as shown: "the sandboxed session's shell does not run a command installed under the scratch directory". Exit 127 is what a shell gives both for a command not found and for the refusal pilot 2 printed, so pilot 1 does not tell the two apart. The changelog says "the session's scratch directory" for this location. The tool stood in the orchestrator's scratch directory, which is a different session from the eval's sandboxed session.

One place the records do not name is the clone that the scaffold writes. The scaffold runs as the user, outside the sandbox, and already builds `.code-review-graph/` there. Commands under `<cwd>` ran in both pilots. Whether the tool runs from there was not tried, and this round cannot try it without a paid run (`## Not judged`). The records should therefore state what was shown and present the two ways as candidates, not as the whole list. Whether a third pilot within the approved spend is taken before the pull request is the orchestrator's decision, named in `## Not judged`. Only 3.47 USD of the approved pilot and two sides has been spent.

The `git grep` above prints `changelog.md:3`, `frame/plan.md:71`, `gaps.md:14`, `phase-2.md:16`, `phase-2.md:20` and `phase-2.md:23`. It searches on the fact's words, so it is a sample: a statement of the same fact in other words escapes it. Commit `71020e76`'s message states the same rule, and no fix reaches a commit message. `pr.md` is not yet written. When the orchestrator writes it after the inspection, it should state the rule as the snippet below states it. The changelog and the plan's correction row are the records a later step acts on. `gaps.md` *Not done* and the phase record are not, and the snippet reaches them too, so no record of the work item states the old rule.

```markdown
<!-- changelog.md:3, replacing from "Both times the eval's OS sandbox stopped it:" through "or the owner allows an install into a system directory." -->
Both times the command did not run inside the eval's OS sandbox. Pilot 1 had the tool in the orchestrator's scratch directory: the call printed exit 127 with its output discarded, so it shows no cause. Pilot 2 had the tool under the system's temporary directory, and the sandbox refused it with `operation not permitted`. In the same pilots a shell script in the case's own clone, `bin/test`, did run, so the sandbox does not refuse every command outside the plugin tree. Before the run can measure anything, the command has to stand where the sandbox lets the session run it. Places not yet tried include the case's clone, where the scaffold already builds the index, the plugin tree the eval runner extracts, which needs a change to the runner, and a system directory, which is the owner's to allow.

<!-- frame/plan.md *Judgments of the run*, a new row below the row of 2026-12-18 that answers G11; its Judgment cell: -->
Which frame statement this corrects: the row of 2026-12-18 above, its words "the sandboxed session's shell runs neither, since the eval's OS sandbox runs a session's commands only from the plugin tree and the system's directories". What holds in their place: pilot 2 shows the sandbox refuses `exec` of the tool under `<tmp>/crg-1797553874`. Pilot 1's exit 127, its output discarded, shows no cause. Both pilots ran `bin/test`, a shell script in the case's clone, inside the same sandbox, so commands outside the plugin tree and the system's directories are not all refused. Whether the tool runs from the case's clone is not shown.

<!-- trail/phases/phase-2.md:16, replacing from "A command whose file stands outside the plugin tree" to the end of the paragraph -->
Pilot 2's call was refused at `exec`, as it printed. Pilot 1's call printed `127` with its output sent to `/dev/null`, so it does not tell a refusal from a PATH miss. In both pilots `bin/test`, a shell script in the case's clone, ran inside the same sandbox (trace lines 59-60 and 34-35), so the sandbox does not refuse every command outside the plugin tree. G11 is answered for `<tmp>/crg-1797553874` and not for `<scratch>`.

<!-- trail/phases/phase-2.md:20, replacing "Two ways are open, and each is outside this frame:" -->
Three places are candidates, none tried:

<!-- trail/phases/phase-2.md, a first bullet under that line -->
- **The scaffold places the tool inside the case's clone,** in a directory git ignores there, such as beside the index it already builds, and the side's PATH names it. Commands under the clone ran in both pilots. The scaffold's line is phase 1's lever, so this needs no change to `evals/scripts/noninferiority.py`.

<!-- gaps.md:14, replacing the bullet -->
- No placement that lets the eval's sandbox run the command was tried beyond the two pilots' directories. The case's clone, the plugin tree the runner extracts (a change to `evals/scripts/noninferiority.py`) and a system directory (the owner's to allow) are candidates (`trail/phases/phase-2.md`).
```

```aicd
verdict: fixed 18294c59
answer: took the round's reading and went past it. A third pilot placed the tool where the round named a candidate, inside the case's clone, and the sandbox ran it, so the correction row of `frame/plan.md` *Judgments of the run* that rewrites H2 and H3 states what the pilots showed of the sandbox in the round's words and takes that placement. Phase 1 was built again at `1e6bc1ba`, both sides ran, and H5 read outcome B. `changelog.md`, `gaps.md` and `trail/phases/phase-2.md` now state the run and its reading, and no record states the old rule; the nits on `count_calls.py`'s bare `127`, the `<python>` placeholder, "The issue stays open" and *Overlap with the release* were taken in the same commit.
location: `agentory/threads/1797553874-a-graph-index-narrows-the-reading/frame/plan.md`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/trail/phases/phase-2.md`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/changelog.md`, `agentory/threads/1797553874-a-graph-index-narrows-the-reading/gaps.md`
```

## Confirmations

What matched: whether what worked before still works. In the worktree at `986bd3d1`, `git diff --quiet 6f79913f 986bd3d1 -- . ':!<dir>'` exited 0, so no file outside the work item's records differs from the base. `git diff --quiet dacd5b74 71020e76 -- agents/proofer.md evals/behaviour/proofer` exited 0, so the restore commit alone puts the definition and the eight scaffolds back to their bytes at `<W>`, and baselines recorded at the suite's tree keep pairing (executed).

What matched: whether the tests protect the change. The net diff against the base changes only `<dir>`, which no test imports or runs, so it touches no seam that `skills/verify/SKILL.md` *The narrow command still has to be able to fail* names, and no break is owed (executed, `git diff --stat 6f79913f 986bd3d1`). The commits `60083386` and `71020e76` add and remove the same lines, which `git diff --quiet` above shows (executed).

The pilots measured the sentence the frame states. Both side files record the preload hash `04602922…` for `agents/proofer.md`, and `git show 60083386:agents/proofer.md | shasum -a 256` prints the same hash. H1's words, whitespace folded, stand in that file (executed, a `python3` comparison against `frame/design.md:94`). Each side file reads `partial` false, one run, `error` null, at 1.73 and 1.74 USD (executed, `python3` over `<pilots>/pilot-proofer.json` and `<pilots>/pilot2-proofer.json`).

The suite's label is honest. Neither phase record claims the full suite passed: each reports its narrow set as the narrow set, and `gaps.md:8` gives the broad run to the orchestrator.

## Nits

| What differs | Location |
|---|---|
| H4 counts as refused or missing only a call that printed a command-not-found message, a refusal of the sandbox or `No graph found` (`frame/design.md:97`). Pilot 1's call printed `127` alone, yet the row counts it "refused or missing 1", because `count_calls.py`'s `BAD` pattern also matches `^127$`. The row does quote the bare `127`, so no reader is misled about what printed. | `agentory/threads/1797553874-a-graph-index-narrows-the-reading/gaps.md:7` |
| H4 asks the row to write this machine's paths as `<root>` and the frame's placeholders, `<python>` among them (`frame/design.md:90`, `:97`). The row writes the install's interpreter as its absolute path under Homebrew's prefix on this machine, where `<python>` stands in the frame. | `agentory/threads/1797553874-a-graph-index-narrows-the-reading/gaps.md:7` |
| "The issue stays open" states #1554's state at a later time. An act with no commit on this branch can change that state. The work decided `Part of #1554` (H7), and that is the sentence that holds. | `agentory/threads/1797553874-a-graph-index-narrows-the-reading/changelog.md:3` |
| *Overlap with the release* says the release's settle changes `docs/` and the released work items' directories. At the target, the settle `6f79913f` also changed `skills/implement/orchestration.md`, which the routing and the correction rows of this work item cite. Its new clause, on a question whose default leaves the issue's *Done when*, does not reach this item, since Q1 and Q2 are answered by the owner. | `agentory/threads/1797553874-a-graph-index-narrows-the-reading/frame/plan.md:60` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether pilot 1's exit 127 was a refusal by the sandbox or a PATH miss. Its output went to `/dev/null`, and no run this round may take reaches the eval's sandbox. | `<pilots>/pilot-proofer.raw/traces/000.jsonl:18` | the orchestrator |
| Whether `code-review-graph`, placed by the scaffold in a directory of the case's clone that git ignores, runs inside the eval's sandbox. Finding 1 names it as a candidate, and only a paid pilot shows it. | `<dir>/trail/phases/phase-2.md:20` | the orchestrator |
| Whether the run takes a third pilot under the approved spend before the pull request, or the pull request carries the no-reading result as it stands. The plan's row "No paid run beyond H3's" and the correction row's stop are the orchestrator's calls on spend. This round judged the stop's stated ground and not the call. | `<dir>/frame/plan.md:47`, `:71` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `python3 <round-scratch>/list_calls.py <pilots>`, a script in this round's scratch directory that prints each shell call of both pilot traces with its result's tail | 63 calls printed. Pilot 1: `code-review-graph status` printed `127`; `timeout 300 bin/test ...` in `<cwd>` printed run_tests.py's virtualenv message. Pilot 2: `code-review-graph status` printed `(eval):1: operation not permitted: code-review-graph` and `exit 127`; `timeout 500 bin/test ...` in `<cwd>` printed the same virtualenv message. |
| `python3 <pilots>/count_calls.py <pilots>/pilot-proofer.raw/traces --show`, and the same over `pilot2-proofer.raw` | Each pilot: `status=1 impact_or_query_answered=0 refused_or_missing=1 other_subcommand=0`, as `gaps.md:7` reports. |
