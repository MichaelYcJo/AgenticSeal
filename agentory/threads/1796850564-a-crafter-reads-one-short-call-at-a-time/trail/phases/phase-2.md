# Phase 2: 1796850564-a-crafter-reads-one-short-call-at-a-time

## What this phase found

**The frame holds against the tree at `754fc4a93`, except at the opening
read.** H3, H4's `PostToolBatch` entry, the lists of
`tests/behaviour/test_chain_hooks_hardening.py` and the places phase 1's
record named stand as the frame states them (read). The framer's probe log
of G9 shows a `PostToolBatch` payload holding `agent_type`, `agent_id`,
`cwd` and `tool_calls`, and the hooks reference
(`https://code.claude.com/docs/en/hooks.md` *PostToolBatch*, read) gives
each call's `tool_name`, `tool_input`, `tool_use_id` and `tool_response`.

**A departure: the files the frame's *Scope* items name go out in the call
after the records, not in the same call.** `frame/design.md` *Scope* item 4
and row *Opening read* ask for the files in the same call as the work
item's records, and the `chosen` row of `frame/plan.md` *Alternatives
considered* says "in its first read". A crafter learns which files the
*Scope* items name only by reading `frame/design.md`, which is one of those
records, and neither the handoff of `docs/running/the-run.md` nor the spawn
names the files. So the build cannot keep the row as stated. Step 2 of
`agents/crafter.md` *Order of work* now reads the records, with every
coordinate the handoff names, in one call, and then opens every file the
*Scope* items name that the tree holds in one call, before the crafter
searches the tree for any of them. G4's saving comes from folding the
searches for those files into one call, so the second call keeps it less
the one call. The step keeps every record it listed before.

**The choices of the `left to the build` row on the reads hook.** The row
reads "Where `hooks/crafter-reads-in-a-row.py` keeps its count between
batches, and how it tells a `Bash` command that only reads".

- The count is a file named for the crafter's `agent_id` under
  `<git-common-dir>/agentic-reads/`, holding one number. Each batch starts
  its own process, so the count has to stand outside it. The common git
  directory is where `CONTRIBUTING.md` *House rules* lets a hook write, and
  where H2's held files stand. A batch that ends the run removes the file.
  A crafter's last batch is its hand-back, which is no read, so a crafter
  that finishes leaves no file. Where the hook writes a count it also
  removes each count older than 7 days, the age H2 gives a held file, so a
  crafter stopped within a run leaves its file for 7 days at most.
- The row's ground is that no other person, program or later phase reads
  the count. It is false in one place. `frame/design.md` `## Rule changes`'
  second row, which the settle writes into
  `docs/running/what-a-script-gates.md` *The checks*, names what the hook
  reads and that it prints nothing, and names no `cwd`, no file it writes
  and no file it removes. *Scope* item 6 has the READMEs name each side
  effect outright, so the build names the count's directory there and in
  `SECURITY.md`. The `## Rule changes` row and `frame/plan.md` *Operational
  impact*'s *Compatibility* line, which names one Python process for each
  batch and no git process and no write, are the framer's to fold.
- A `Bash` command is a read where each part of it runs a program of
  `READERS`, git with a subcommand of `GIT_READERS` among them, with none of
  the arguments `WRITING` names, and where no redirection writes a file. The
  hook splits the line into shell words with `shlex` and its punctuation
  characters, at each newline and each joining operator. A redirection
  into `/dev/null` or onto another descriptor writes no file. A program
  named by a relative path, as `bin/test` is, is the repository's own and
  no read. A command that cannot be split into words, or holds none, is no
  read. `Read`, `Grep` and `Glob` calls are reads, and every other tool
  ends the run.
- The line reads: "Reads in a row: your last three calls each read one
  thing, each in a call of its own. Reads that do not wait on each other's
  results go out in one message, as `skills/agent-contract/SKILL.md` rule
  10 states." It cites the rule by the path and number the crafter knows it
  by, as `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한
  가지로만 읽히게 쓴다* asks.

**Choices the frame names nowhere, each the build's because no other
person, program or later phase breaks on it**
(`skills/implement/SKILL.md` *The frame is judged before it is built to*):

- No write follows a link, as `SECURITY.md` *What is in scope* asks. A link
  at `agentic-reads/` makes the hook print nothing. The crafter's own file
  is read as no count where it is a link, and is removed before each write,
  a link as a link. The new file then opens with `O_CREAT | O_EXCL`.
- An `agent_id` names a file only where it matches `NAMEABLE`, the form
  phase 1's hook takes. A relative `cwd` prints nothing, as in phase 1.
- A `tool_calls` that is no list of one call ends the run, as a batch of
  several calls does, and prints nothing.

**Each place outside the policy root that states the plugin's hook set**
(the second `left to the build` row of `frame/plan.md` *Alternatives
considered*). Found by
`git grep -n "crafter-output-held\|agentic-held\|crafter_output_held" -- . ':!agentory'`
and `git grep -n "PostToolUse\|PostToolBatch" -- . ':!agentory'` at
`057a0a885`, each hit read. The new hook stands beside the old one in each:

- `README.md` and `README.ko.md` *What runs on your machine*: a bullet for
  `PostToolBatch`, the hook among those whose lines reach the crafter's
  context, and the count's directory among the side effects.
- `CONTRIBUTING.md` *House rules* and `SECURITY.md` *What this project is,
  and where its risk actually sits*.
- `tests/behaviour/test_chain_hooks_hardening.py`: `HOOK_ENTRIES`,
  `HOOK_FILES`, its module docstring, the registration case's docstring with
  the list the removal undoes and its `git grep` line, and the network
  case's docstring.
- `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`
  `README_FACTS` and its case's docstring.
- `tests/hooks/test_core_start.py#command`'s docstring, which lists the case
  files that run their hooks through it.
- `skills/code-review/orchestration.md`, `lib/routing.py`,
  `lib/session_mark.py` and `hooks/ask-under-automation.py` name one hook
  each for what it does, and stand.
- `docs/running/what-a-script-gates.md` *The checks* is the policy root's,
  and its row reaches the settle through `frame/design.md` `## Rule
  changes`.

**Seen red.** Every case of `tests/hooks/test_crafter_reads_in_a_row.py`
ran before the hook and its entry existed, with `bin/test
tests/hooks/test_crafter_reads_in_a_row.py -q -p no:xdist`: 67 failed, 66
at the lookup of the `PostToolBatch` entry in `hooks/hooks.json`, which
names no guard, and the census on the missing file. The guards were then
shown red one at a time by `agentic mutate`, below. The changed cases of
the other files were run against `hooks/hooks.json`, `README.md`,
`README.ko.md` and `agents/crafter.md` at `057a0a885`, by contract rule
22's scratch index in this worktree, with `bin/test
tests/text/test_every_agent_reads_the_contract.py
tests/behaviour/test_chain_hooks_hardening.py
tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py -q -p
no:xdist -k "crafter_opens or registers or both_readmes_say"`: 3 failed.
The crafter case failed on step 2 reading no records in one call. The
registration case failed on the events, which lacked `PostToolBatch`. The
facts case failed on `PostToolBatch` missing from `README.md`. That loop
stops at its first missing fact, so a probe in the scratch directory read
each new fact in both editions' sections at `057a0a885` and at HEAD with
the case's own `flattened` and `section`: each of the three facts was
absent in each edition at `057a0a885` and present at HEAD. The second
assertion of the crafter case was shown red by `bin/agentic mutate
agents/crafter.md` deleting the sentence that opens the *Scope* files, and
its first by deleting "in one call" from the records' sentence: 2 mutants,
2 red. The new entry of `HOOK_FILES` was not run red alone. The
registration case stops at the events first, and `git ls-tree --name-only
057a0a885 hooks/` lists no `hooks/crafter-reads-in-a-row.py` (read).

**Mutation.** At `f1c773d72`, one call over the module: `bin/agentic
mutate hooks/crafter-reads-in-a-row.py --replace ... --tests "bin/test
tests/hooks/test_crafter_reads_in_a_row.py -q -x -p no:xdist"`, 43
mutants, 42 red, 1 survived. The mutants removed or flipped the
`agent_type` test, the `NAMEABLE` test, the absolute-`cwd` test, the batch
of one, each tool's verdict, the split's refusal and the empty line, each
test of a redirection, the `;` join, the check of each part, the
assignment skip, the empty part, the relative path, the basename, the
reader list, git's valued options and its bare form, each argument of
`WRITING` and its prefix, the link test on read and on the directory, the
number test, the removal before the write, the prune's comparison and
`AGE`, `RUN` and its comparison, the empty common directory test, the
removal at a run's end, the count's increment, the prune call, the line's
opening words, its event name and its citation, `Glob` and git's `log`.
The survivor is `O_EXCL`. The file is removed just before the open, so the
flag refuses only a link planted between the two calls, and no case
reaches that race. It stays, and `gaps.md` names it. Before the run, four
guards that no case could tell apart went out at `a42a6a492` and
`f1c773d72`: the type tests on `tool_calls` and on `command`, whose next
use raises on the same values; the here-document test, since a
here-document's lines are parts of their own; and `O_BINARY`, which a file
opened in text mode does not need.

**A missing command for the set.** The *Phase boundary* row reaches
`tests/skills/test_stamp.py`, which reads `hooks/hooks.json`, and
`tests/test_censuses.py`, neither of which the *Verified by* cell names.
Each ran under `bin/test`, the suite's one command, with `bin/test
tests/skills/test_stamp.py tests/test_censuses.py -q`. The cell names
`tests/hooks/<the module's case file>` alone. The other case files of
`tests/hooks/` run their hooks through `tests/hooks/test_core_start.py#command`,
which reads `hooks/hooks.json`, so the set ran `bin/test tests/hooks -q`.
The cell's three behaviour files and
`tests/text/test_every_agent_reads_the_contract.py` ran within `bin/test
tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *The
test layout* names.
