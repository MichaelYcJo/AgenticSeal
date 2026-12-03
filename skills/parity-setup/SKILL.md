---
name: parity-setup
description: Declare that this repo ports behavior from another codebase. Finds the original, records the baseline, and writes agentory/parity.json.
disable-model-invocation: true
---

# /agentic:parity-setup, turn on parity mode

The user runs this command, and the session running it writes
`agentory/parity.json`, whose presence is the declaration that this repository ports
behavior from another codebase. That turns on the three-way judgment between
policy, the original and the new code, with the original preserved where the
policy is silent, and lets the `tracer` agent fetch what the original does.

`skills/implement/bootstrap.md` *Orchestrator: Bootstrap*, step 3, asks this
question once, when the orchestrator first sets a repository up, and a yes
there runs the procedure below: the orchestrator reads this file and follows
it, because the frontmatter keeps the skill from being invoked by the model.
This command is for an answer given later, a layout that predates the
question, or an original that changes.

## Procedure

1. **Stop if it already exists.** If `agentory/parity.json` is present, show it and
   ask what should change instead of overwriting a declaration someone made.

2. **Find candidates for the original.** Do not ask the user to type a path
   from memory when the machine can propose one:
   - sibling directories of this repository that are git checkouts, because
     a port usually sits beside its original;
   - an upstream or fork relation in `git remote -v`;
   - repositories whose directory structure overlaps this one's.

   Present what was found with what each one is, and let the user pick or give
   a path. **Never guess.** A comparison against a guessed original proves
   nothing, which is worse than having no parity mode at all.

3. **Read the baseline.** `git -C <original> rev-parse HEAD`. This is the
   commit the original's coordinates will refer to, so record the SHA
   alone; the commit that writes the file dates it.

4. **Confirm the module.** A port often covers one directory of a larger
   original (`apps/foo`), not the whole repository. Ask where the original has
   an obvious multi-module layout.

5. **Policy root.** Read it from the tree: the directory where this repository
   already keeps ratified policy, such as `docs/`, or `none` where it keeps
   none. Never propose creating one.

6. **Write two files.**
   - `agentory/parity.json` from `templates/setup/parity.json`, whose keys
     `skills/legacy-parity/SKILL.md` *The migration config* states. Where the
     root is `<repo>/agentory/`, commit it. In local mode the root sits under the
     common git directory, where nothing is committed, so write it there and
     commit nothing. `Coordinate-trust exceptions` starts as an empty list.
   - `~/.claude/agentic/parity-paths.json`: the machine-local checkout path,
     keyed by this repository's origin remote URL so worktrees and second
     checkouts resolve to one entry, as one more key of the object where the
     file already holds others. **This never goes in `agentory/parity.json`**:
     it is wrong for every other machine.

7. **Show the result and say what changes now.** Name the `legacy-parity`
   skill, the `tracer` agent, and that divergence from the original now needs
   grounds rather than preference. Say the consequence the user meets first,
   too, which depends on where the root is and on whether the pull-request
   checks are installed. Where the root is `<repo>/agentory/` and
   `agentic pr-checks` reports the checks installed: from this file onward, a
   ready pull request that changes anything outside the document roots fails
   its check until the comparison with the original is recorded as an
   `original:` line, in each round record under `through the review chain`
   and in the inspector's `inspection.md` under `straight to the PR`
   (`skills/legacy-parity/SKILL.md` *Recording the comparison*). Under
   shared, records only, no workflow reads a round record, but `agentic gate`
   runs the same check: say that the `original:` line is still written, that
   the gate's preflight and broad run refuse a round record without it
   whatever the pull request's state, and that no workflow refuses it at the
   pull request.
   In local mode git carries neither `agentory/parity.json` nor a round record, so
   no check reads either: say that the line is still written, and that
   nothing refuses a record without it.

## What this does not decide

Whether the port is a good idea, what to port, or in what order. It records
which original, and which baseline commit of it, a later comparison reads.
