# Phase 1: 1796850564-a-crafter-reads-one-short-call-at-a-time

## What this phase found

**The frame holds against the tree at `a90587f16`.** H4's form, the lists
of `tests/behaviour/test_chain_hooks_hardening.py` and the places G13 names
stand as `frame/design.md` states them (read). One reader the frame does
not name broke on H4's second `PostToolUse` entry:
`tests/hooks/test_core_start.py#command` reads an event that holds more
than one entry by its matcher, and `tests/hooks/test_edit_leaves_copies.py#run`
named none. Its `run` now names `Edit`, and the docstring of `command`
names both `PostToolUse` entries and adds
`tests/hooks/test_edit_leaves_copies.py` and
`tests/hooks/test_crafter_output_held.py` to the case files it lists.

**Choices the frame names nowhere, each the build's because no other
person, program or later phase breaks on it** (`skills/implement/SKILL.md`
*The frame is judged before it is built to*):

- No write follows a link. `SECURITY.md` *What is in scope* names "any
  write that follows a link" as a security defect. The hook refuses a link
  at `agentic-held/` and at the crafter's directory, and opens the held
  file with `O_CREAT | O_EXCL`, which refuses a file or a link already at
  the path. The same flag keeps two calls from writing one file (row
  *Concurrent calls*).
- An `agent_id` or a `tool_use_id` names a file only where it matches
  `NAMEABLE`, the form `lib/session_mark.py#NAMEABLE` gives a
  `session_id`. A `tool_use_id` of `../../x` would otherwise write in the
  common git directory itself.
- A relative `cwd` passes the output whole: it would be read against the
  directory the harness started the hook in, not the crafter's.
- The held file's mode is `0o600`, since it holds whatever the crafter's
  command printed.
- A command "names the path of a held file" (row *A held file read again*)
  where its text holds `agentic-held`. The test reads words, so a read
  through a variable or a relative path from inside the directory is held
  again; a command that mentions the name for another reason passes whole,
  which costs only context.
- The 2,000 bytes are split as at most 1,000 for the first lines and the
  rest for the last lines, in whole lines. A line longer than its share is
  cut where a UTF-8 character begins. The line between the two parts reads
  `[<K> lines, <B> bytes, left out here; the file holds the whole output]`,
  `<K>` the newlines and `<B>` the bytes of the part left out. The crafter
  reads it, and the A/B reading counts only the first line (H1).
- `<N>` and the file are the UTF-8 bytes of `stdout` then `stderr`, with a
  character UTF-8 cannot encode written as `?`.
- Where the hook holds an output it also removes a crafter's directory left
  empty whose own last change is older than 7 days, so the age bounds the
  directories as well as the files. A directory is read for its age before
  its files are removed, because a removal changes it.
- The hook runs `lib/optin.py#repo_root` and `lib/optin.py#git_common_dir`
  for the common git directory, the reads `hooks/spawn-marks-orchestrator.py`
  makes, in place of H2's one `git rev-parse --git-common-dir` from the
  `cwd`. They name the same directory: a main worktree's `.git` is answered
  without a process, and a linked worktree's is asked of git from its top.
  The hook needs no records root: the `agent_type` test already confines it
  to the crafter.

**Each place outside the policy root that states the plugin's hook set,
beyond those G13 names** (the `left to the build` row of `frame/plan.md`
*Alternatives considered*). Found by
`git grep -n -l "edit-leaves-copies\|spawn-marks-orchestrator" -- . ':!agentory'`
and `git grep -n "PostToolUse" -- . ':!agentory'` at `a90587f16`, each hit
read:

- `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`
  `README_FACTS`, the facts each README edition's *What runs on your
  machine* names: it gains `hooks/crafter-output-held.py` and
  `<git-common-dir>/agentic-held/`, and its case's docstring names #1917.
- `tests/hooks/test_core_start.py#command`'s docstring, above.
- `tests/behaviour/test_chain_hooks_hardening.py`: its module docstring,
  the registration case's docstring with the list the removal undoes and
  its `git grep` line, and the network case's docstring each name the new
  hook.
- `skills/code-review/orchestration.md` *Orchestrator: the pull request
  opens once the work item is cleared* names "the plugin's `PostToolUse`
  hook, `hooks/edit-leaves-copies.py`", by its file, and stands.
- `docs/running/what-a-script-gates.md` *The checks* is the policy root's;
  its rows reach the settle through `frame/design.md` `## Rule changes`.
- `lib/routing.py`, `lib/session_mark.py` and
  `hooks/ask-under-automation.py` name one hook each for what it does, and
  stand.

The READMEs, `CONTRIBUTING.md` *House rules* and `SECURITY.md` *What this
project is, and where its risk actually sits* name the new hook by its
file, and each sentence that said "the `PostToolUse` hook" of
`hooks/edit-leaves-copies.py` now names that file or its matcher `Edit`.

**Seen red.** Every case of `tests/hooks/test_crafter_output_held.py` was
run before the hook existed, with `bin/test
tests/hooks/test_crafter_output_held.py -q -p no:xdist`: 37 failed, each at
the lookup of the `Bash` entry in `hooks/hooks.json`, which names no guard.
The guards of the cases that assert the output passes whole were then shown
red one at a time with `agentic mutate`, below. The new entries of
`HOOK_ENTRIES` and `HOOK_FILES` and the new `README_FACTS` were shown red
against `hooks/hooks.json`, `README.md` and `README.ko.md` at `a90587f16`,
by contract rule 22's scratch index in this worktree, with `bin/test
tests/behaviour/test_chain_hooks_hardening.py
tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q -k
"registers or both_readmes_say" -p no:xdist`: 2 failed, the first on the
entries list, which lacked `('PostToolUse', 'Bash')`, the second on the
fact `hooks/crafter-output-held.py` missing from `README.md`. The fact
`<git-common-dir>/agentic-held/` stands twice in each edition's section and
the loop stopped at the fact before it, so its own red was not shown.

**Mutation.** At `51fa62da7`, one call over the module:
`bin/agentic mutate hooks/crafter-output-held.py --replace ... --tests
"bin/test tests/hooks/test_crafter_output_held.py -q -x -p no:xdist"`, 30
mutants, 30 red, 0 survived. The mutants removed or flipped the
`agent_type` test, the `tool_name` test, each half of the command test, the
image test, `stderr` in the count, the threshold's comparison and value,
`KEPT`, `HEAD`, the `NAMEABLE` test, the absolute-`cwd` test, the empty
common directory test, the prune call, the emptied `stderr`, `AGE`, the
cutoff, the file and directory age tests, the link test, `O_EXCL`, the
whole-line budget, the character boundary, both counts of the line between
the parts, the newline before it, and the first line's words. Then each
guard of a case that asserts the output passes whole was mutated against
that case alone, with `--tests "bin/test
tests/hooks/test_crafter_output_held.py -q -p no:xdist -k <case>"`, and each
went red on its own case. The `tool-path` case stayed green with `NAMEABLE`
removed, since `a/b` fails at the open anyway; at `27e83fecc` it sends
`../../x`, which the open would reach, and went red. The redundant type
tests, whose removal no case could tell apart because the next line raises
on the same value, went out at `198c0df26` and `51fa62da7`; the one on
`command` stays, since a list answers `in` without raising, and the
`command-list` case holds it. `O_BINARY` changes nothing on this machine
and was not mutated; `gaps.md` `## Not verified` names the Windows run.

**For phase 2.** `hooks/hooks.json` now holds two `PostToolUse` entries,
so a case that runs one names its matcher; a `PostToolBatch` entry with no
matcher is read by `command(event="PostToolBatch")` as it stands. The case
file's classes follow `CONTRIBUTING.md` *The test layout*: `Test_main` with
`test_accepts_` and `test_refuses_` cases, which `bin/agentic layout`
refused otherwise.
