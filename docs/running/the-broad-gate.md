# The broad gate

Narrow and often, broad once. The full suite, the repository-wide lint and
the typecheck are a **single act**, taken once the build and any review
rounds have ended, at the place `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* gives it, and before the pull
request opens. This document says who takes it, what it runs, and what it is
allowed to say.

**Where `agentory/config.json` names a check in `Test runner`, a CI check takes the
broad gate, and the orchestrator takes no broad run.** The key names a check of the
repository's pull request workflow that runs what the `Broad gate` key's command runs,
and that check passing on the pull request's head is the broad gate's evidence. `agentic
pr-wait` and `agentic pr-merge` read it there, and the base branch's ruleset holds a
person's merge where it requires the check. So no `trail/gate.md` is written, the pull
request check's broad gate arm asks for none, the inspector reads none, and a merge of
the base owes no broad run, since the check runs again at the merge's push. A local run
that records its timing beside a CI run of the same suite cost 17 of the inspector's 88
withhold grounds from `v0.60.0` to 2026-12-19 (#2064). A repository whose key reads
`local`, which an absent key reads as, keeps the recorded run the rest of this document
states. `templates/setup/config.md` *Test runner* gives the key's form.
check: tests/skills/test_chain_check.py tests/skills/test_pr_wait.py

## One act, one owner, and the owner is the orchestrator

**A prohibition needs a holder, and the holder is the orchestrator.** No
agent runs the broad gate. The orchestrator runs
`agentic gate --base <base> --record <item>` at the place
`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*
gives it, with no other run of the suite and no build beside it, and spawns
the inspector at the same commit, which waits for the run to end, reads that record
before its verdict and runs nothing broad. A run inside an agent would be a second run
of a suite the orchestrator takes once, and a prohibition with no holder is one every
reader reasons past.

The run judges nothing. `agentic gate` runs the repository's broad command,
reports what the commands said, and writes the work item's `trail/gate.md`;
the inspector's own verdict, which follows the run, is a separate file
(`docs/forms/the-inspection.md` *The inspection*). A run that judges is a run
whose verdict nobody can separate from its measurement.
check: tests/text/test_broad_gate_rule.py

**What the run prints says only whether it passed, and it draws nothing.**
Its stdout opens `BROAD GATE PASSED` or `BROAD GATE FAILED` over the branch,
the tree and the base it measured; a passing run prints its panel's rows as
text under that line, the same bytes on a terminal as on a pipe, and writes
no values file and no drawing. The verdict word `cleared` is the inspector's,
and the stamp is queued from that verdict by the inspector, in either mode
(`docs/checks/the-stamp.md` *The stamp*), so a green suite is never read as
a cleared work item.
check: tests/skills/test_broad_gate.py tests/skills/test_gate_report.py

**The command the `Fast checks` key names is no part of the broad
gate, and the builder runs it at each hand-back.** A repository names
in that key the checks of its broad command that read the whole tree
in seconds, such as its formatter's and its linter's. A failure there
that the broad run shows first costs a fix pass and a second broad run.
The builder that made it repairs it in seconds. So the builder runs the
key's command over the tree before a phase's closing commit and before
a fix pass hands back, as `skills/verify/SKILL.md` *Scope: cheap and
often, broad and once* states. The broad run still runs its own whole
command, whatever that run showed, since a later commit or a merge of
the base can change what it reads. `templates/setup/config.md` *Fast
checks* gives the key's form.
check: tests/text/test_broad_gate_rule.py

Where a rule every agent is bound by lives, and where one agent's own rule
lives, is `docs/running/the-agent-set.md` *One contract every agent receives, and
one definition each*. How an agent's handover labels the suite it did not run is
`skills/agent-contract/SKILL.md` rule 2.

**A suite whose record says a pytest session at `HEAD` did not pass
has not passed, whatever the command's exit.** A session passed where its
record holds an `end` line whose `stopped` is an empty list and whose
exit is 0 or 5. That exit is the one pytest's run loop gave, and what
runs after the loop can change the command's exit and not that one. So
an exit of 0 from the command does not say that nothing the session ran
failed. Where a stop chose that code, as a test that calls
`pytest.exit()` with a return code of 0 or `os._exit(0)` does, it does
not say that the session ran every test it collected either. A run
passed on that exit would append a run block to `trail/gate.md`, and the
inspector would clear a suite that failed or that nobody finished. So
the gate reads the pass off its own recorder's record. It counts a session as
stopped part-way where its record holds no `end` line, where that
line's `stopped` is not an empty list, or where its exit is not 0, 1
or 5, as it does at the base. It counts a session as red where that
line's `stopped` is an empty list and its exit is 1. Where any session
of the command's run at `HEAD` reads either way, the run fails and
appends no run block to `trail/gate.md`, unless that run's record holds
a failing file and the command's second run at `HEAD`, which the gate
takes for that reason, passes by the same reading and by its exit, and
its record shows each file the first run failed passing, or that second
run counts no session that stopped part-way and each file it failed is one
the gate records as failing at the base (*What the gate runs*). Where the
command exited 0, its failure form says so first, and the failing files and
the count of sessions that stopped follow as on any failing suite. One kind
of stop stays out of the record's reach: a stop raised before the recorder
writes a session's first line. `templates/setup/config.md` *What the gate reads when a
test fails* names the acts after the run loop that can turn the
command's exit into 0, and says how the gate reads a run with that stop.
check: tests/skills/test_broad_gate.py tests/skills/test_gate_record.py

## What the gate runs

**The gate and CI ask about the same range, and the base is resolved once.**
A local branch name and the remote-tracking ref CI reads are two different
commits whenever the local one is behind, so a gate that resolves its base
differently from the workflow reports on a range nobody will be judged
against. The base becomes a resolved commit plus the ref it came from before
any check runs, and after that point the raw argument is read nowhere. The
order is `<base>@{upstream}`, the upstream the checkout declares, then
`origin/<base>`, the remote-tracking spelling the workflow uses literally,
then the ref as given (`skills/verify/scripts/gate_base.py#resolve_base`).
check: tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py

**A configured command that breaks the criterion is refused before anything
runs.** The key naming the repository's broad command is read by the gate and
by nobody else until the gate runs, so a value that cannot do what the key
promises would otherwise be discovered at the one moment the run was
supposed to save. The refusal names the form, quotes the value, and shows
the key rewritten: exit 2, nothing run, the shape an absent key already
takes. The criterion for choosing a value has one owner, the template that
documents the key, and it is three rules rather than an example.
check: tests/skills/test_gate_key.py

**The gate that measures a tree is the copy that tree ships, and its report
says which copy measured it.** A gate found on PATH is the installed plugin's,
so a branch that changed the gate would be measured by the copy that predated
the change. CI runs the checkout's scripts, and the gate exists to say what
CI will say, so where the gated root carries
`skills/verify/scripts/broad_gate.py` and that file is not the running one by
realpath, the running copy hands it the whole argument vector before judging
anything. Its exit code is the run's, and a flag only the tree's copy knows
still reaches it. A repository that ships no gate, which is every repository
that installs the plugin, runs the installed copy. The symmetric cost, a tree
that breaks an arm and passes itself, is named rather than dismissed: one
stderr line names the running copy's path and reads `tree <version>` or
`plugin <version>`, the panel's `gate` row reads `tree <version>` wherever
the copy that ran is not byte for byte the copy invoked, or where the tree's
copy ran with no invoked copy named to compare against (invoked directly, or
redirected by an installed copy that names none), and the pull request asks
the same scripts again. The row prints nowhere else, because over a tree
whose gate the branch did not change it says nothing a reader acts on.
check: tests/skills/test_gate_copy.py tests/skills/test_broad_gate.py

**Where the shell is `cmd.exe`, a command name that starts in a directory
with `/` is refused, and the refusal names its `\` spelling.** The gate
rewrites no part of the command. A value repaired on its way to the shell
leaves the file still wrong, and a model of `cmd.exe`'s reading good
enough to repair it is a second shell inside the gate. Why `cmd.exe` fails
on such a name, which words the gate reads as command names, what it names
as not read, and how a key that runs under both shells is spelt have one
owner, `templates/setup/config.md` *Broad gate*.
check: tests/skills/test_gate_key.py

**The gate names each file the change grew past the `File length`
key's `guide`, in its report and in the run block it records, and
refuses nothing for it.** The chain arm's output is kept in a file, so
a notice printed only there would not reach the orchestrator or the
pull request. The gate therefore reads `lib/file_length.py`'s reading
itself, the one the pull request's check prints, and has no arm of its
own for a file past the `limit`. `templates/setup/config.md`
*File length* states which lines it prints, the `grew:` line it records
and what fails the run.
check: tests/skills/test_broad_gate.py tests/skills/test_gate_report.py

**A file that fails at `HEAD` is run again at `HEAD`, in the whole
command, before anything is compared with the base.** The run at the base
and the run at `HEAD` meet different load on the machine, so a comparison
with the base alone would send the work back for a failure the tree does
not give again. A file one run fails and the other's record holds passing
reads `failing in one run of two` and goes no further; only a failure both
runs give, or one the other run cannot show passing, is compared with the
base, which still tells a failure it already had from one the branch
brought. `templates/setup/config.md` *What the gate reads when a test
fails* is the one home of the rest: why the second run is the whole
command, which word each file reads, when the suite passes on that run,
what a failed run records, and what the runs cost.
check: tests/skills/test_broad_gate.py tests/skills/test_gate_compare.py

**A run that failed only in test files that fail at the base's code is recorded, and its
run block names each such file.** A file that fails at the base cannot pass at any
commit of the work item, so a gate that records no run over it leaves a repository with
one such file unable to clear an inspection. The gate records the run and exits 0 where
each file the command's second run at `HEAD` failed reads `failing on base too` from the
record of the gate's own run at the base, or is one the orchestrator named with
`--on-base-by-hand` after it ran the file at the base's code itself, and each other file
the first run failed reads `failing in one run of two`. A file reads `failing on base
too` only where the base's record holds failing each case a run at `HEAD` failed in it,
a case being the part of a node id the gate's recorder wrote that follows its file,
compared inside the file the record places by its path. So a case the branch broke or
added in a file the base already fails keeps the file from that word, and the gate's
report names the case. A command whose run left no record is recorded only over the
files named by hand. The run block names the files the base's record holds failing on an
`on-base:` line and the files named by hand on an `on-base-by-hand:` line, so a reader
tells what a record showed from what a party claimed. The gate judges neither line. The
inspector reads both before its verdict, at step 5 of `agents/inspector.md`, and
`agentic pr-body` names the files in the pull request body. A file that reads `new`, a
file that reads `new?` and is not named, another arm that fails and a session that
stopped part-way each fail the run and append no run block.
check: tests/skills/test_broad_gate.py tests/skills/test_gate_file.py tests/skills/test_gate_compare.py

**The gate refuses a record of the work item that the record's own reader refuses before
the inspector reads it.** An inspection that withholds on such a record comes after the
build and the rounds have ended, and costs a repair and a second inspection, though a
script reads each of these facts exactly. `skills/verify/scripts/gate_records.py` runs
as an arm of the preflight and of the broad run, over each work item the chain arm
judges. It refuses a `gaps.md` that the reader in `lib/gaps.py` reads as of the old
form, as `unread` or as holding no block; a `frame/plan.md` whose `## Phases` table
the reader of `agentic path` refuses; a phase whose `trail/phases/phase-N.md`
stands while its Status cell is empty; under an `Implementation` row reading
`crafter`, a phase whose Status cell names a commit while no such record stands;
and, under an `Implementation` row reading `crafter`, a work item that holds no
frame: no `frame/design.md`, no `frame/plan.md`, or a plan whose `## Phases`
table holds no phase row. Whether an open row is truly of the kind its
`answerer:` value spells, and whether its `closure:` value says more than its run
or its record showed, are judgments of meaning on records that only describe the
run, and no verdict is withheld on them: the inspector withholds on the change
alone (#2066). The
orchestrator runs the preflight at the commit each spawn of the inspector audits, the
spawn after a repair of the records alone among them, so the arm has read the records
before every audit, and the inspector runs no arm itself.
check: tests/skills/test_gate_records.py tests/behaviour/test_the_inspector_inspects.py

**An open row of a memo says in its `answerer:` value which kind of row it
is, in an opening the form gives, and the gate refuses an open row whose
value holds no opening, one spelt `before the preflight`, and one whose
coordinate does not resolve.** Whether an open row may stand through the
inspection turns on its kind, and while the answer was prose in a table cell
only the inspector could read that, after the
build and the rounds had ended: 26 of the 88 grounds its verdicts withheld
on between `v0.60.0` and 2026-12-19 were rows of the memo
(`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`).
`agentic open-row` writes the opening from the kind and the
coordinate it is given, and refuses a coordinate that does not resolve,
and `skills/implement/SKILL.md` *4. The closing memo holds only what
the diff cannot show* gives the kinds. The records arm reads the
`answerer:` value of each open row through `lib/answerer.py`. `a later act,
phase <N>` resolves where the `## Phases` table of `frame/plan.md` holds
phase `<N>`, and `the pull request checks` where a file stands at the path
the value names. A person's item stands in `frame/questions.md` alone, so no
open row of the memo names a person, and the gate refuses a value that opens
`a person` as one that holds none of the openings. The arm reads no memo
of a work item it does not judge, and `agentic unverified`, `agentic pr-body` and
`agentic settle` do not read the opening. A memo of the form before the
blocks meets a refusal at the gate of a work item in flight, and at the
settle, which keeps its directory until its rows are rewritten.
check: tests/lib/test_answerer.py tests/skills/test_gate_records.py tests/skills/test_open_row.py

**A closed row of a memo says in its `closure:` value what closed it, in
an opening the form gives, and the gate refuses a closed row whose value
holds no opening, a run's commit that neither the branch nor the base's
own copy of the row accounts for, and a record's path where no file
stands.** Before the openings, the answer was prose that the
orchestrator wrote by hand after its run, so the first party to read
whether it named a command and a commit was the inspector: 5 of the 26
grounds on a row of the memo that its verdicts withheld on between
`v0.60.0` and 2026-12-19 were closed rows
(`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`),
and 2 of the 5 were a cell that named no command or no commit.
`skills/implement/SKILL.md` *A closed row's `closure:` line names
exactly what closed the item* gives the openings. `agentic close-row`
writes each opening: from the run it takes, from the commit it is given
for a run taken before, or from the record it is given. The records arm
reads the `closure:` value of each closed row through
`lib/closed_row.py`. `` ran `<command>` at `<commit>` `` resolves where
git reads `<commit>` as one commit that is HEAD or that HEAD descends
from, and `` recorded in `<path>` `` where a file other than the memo
stands at the path under the work item's directory. A run's commit that
does not resolve so is not refused where a commit HEAD shares with the
base holds the work item's `gaps.md` with a closed row of the same
`item:` value and the same `closure:` value, since the pull request that
brought the row there was judged on it. That is how the row of an
earlier part stands once its commits left the branch's history. The arm
reads that copy through `lib/earlier_part.py`, a copy with a line the
memo's reader refuses holds nothing, and the base's tip is not read. The
arm reads nothing after the opening's colon.
check: tests/lib/test_closed_row.py tests/lib/test_earlier_part.py tests/skills/test_close_row.py tests/skills/test_gate_records.py

## What the runner owes the person who typed it

**A repository ships a command that runs its own suite, and it is cheap the
second time.** A documented incantation that resolves and installs its
environment on every call is not a missing command, it is an expensive one.
The environment is built once and reused; the first call pays for it and
every call after it pays for interpreter startup and nothing else.
check: tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py tests/test_run_tests.py

**Every failure the runner has is a sentence, never a traceback.** The
awkward one is the environment it cannot write: the refusal that was supposed
to name the floor would be replaced by a stack trace about a directory, which
tells the reader about the directory rather than about the thing they typed.
A read-only environment directory is the operator's; the runner says what it
could not do, names the path and what it means for `git status`, and carries
on.
check: tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py tests/test_run_tests.py

**The runner runs the suite in parallel by default, in every environment it
builds or adopts, and the caller's own choice wins.** A runner that withheld
`-n auto` where the environment lacked `pytest-xdist` would make one command
mean three things in one repository, serial on one checkout, parallel on
another and `unrecognized arguments: -n` in a fresh worktree, while CI runs
the same suite `-n auto` on three platforms. So a build installs
`pytest-xdist` beside `pytest`, and an adopted environment without it takes
one install step, found by the filesystem so that a warm call still reaches
no builder. A missing speed-up is repaired rather than refused, because the
suite is correct without it: an install that fails is one sentence naming the
remedy, then a serial run with pytest's exit code. `-n auto` is withheld
where the caller already decided: any spelling of `-n` or `--numprocesses`,
`-p no:xdist`, or `--pdb`.
check: tests/test_run_tests.py

**A sweep that walks a git listing judges what remains instead of stopping
at the first tracked file the disk lacks, and a case whose verdict needs the
whole corpus says so.** A tree can hold tracked files the disk does not
have, a removal nothing has staged yet. So a count line reading
`N passed, M skipped` with reasons naming paths is that state rather than
something to debug; one appears when the tree is mid-edit somewhere a check
like that reads, under `docs/`, `skills/`, `templates/`, `tests/` or a
shipped `.py`.
check: tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py tests/test_conftest.py

## A check that cannot fail is not a check

**A check named for a property has to be able to observe that property.** A
check and its own case that each hold their own copy of what the check looks
for, such as a set of search phrases or a range, drift into checking
different things. The thing the check is named for becomes a value both the
check and its case read.

**A document that its own work item's fixes disproved is corrected in the
same work item.** A docstring naming a class the command does not refuse, and
an argument whose grounds the fixes removed, are both statements a reader
acts on, and the run that disproved them is the only run that knows. A
correction made later is made by somebody who has to rediscover why, and a
correction never made is a false statement with a checker's authority behind
it.
