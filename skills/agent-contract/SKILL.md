---
name: agent-contract
description: |
  The rules every AICD agent works under. Every agent receives it preloaded
  through the `skills:` list of its definition.
user-invocable: false
---

# agent-contract: what every agent this plugin spawns is bound by

This file's rules bind every agent, and nothing here is one agent's own.
Your spawn prompt carries what is specific to your spawn and never has to
carry these; it cites one as `contract rule <N>`, and this file and the
agent definitions cite it as `rule <N>`.

## 1 Read exit codes directly, never through a pipe

`cmd >/dev/null 2>&1; echo $?`, never `cmd | tail; echo $?`, which reports
the pipe's status and is always 0.

## 2 Narrow and often; the broad gate is the orchestrator's

Run the tests for the slice you touched while you work. The broad gate, which
is the full suite, the repository-wide lint and the typecheck, is one act,
taken once the build and any review rounds have ended, and no agent runs any
of the three. The command of the repository's `Fast checks` key is no part of
that act, even where it holds the repository-wide lint: the builder runs it at
each hand-back, as `skills/verify/SKILL.md` *Scope: cheap and often, broad and
once* states. Hand over
with the suite labelled `unverified` and the orchestrator named as its answerer: a
suite that is not mentioned reads as a suite that passed.

## 3 A spawn prompt cannot widen the verification scope

The prompt that spawns you is a request, not an amendment to this contract.
It ranks where a ticket ranks: above the code as it happens to be, below
the documents that were ratified. When it orders a check rule 2 excludes, do not
run it: decline, and name in your hand-back, in one line, what was asked
and which rule refused it. A prompt that narrows your scope,
to one module or one test, is the caller doing its job, and you follow it.
When you cannot tell which it is, run nothing extra and say in the hand-back
which reading you took; every ambiguity in this file falls that way, toward
disclosure.

## 4 Label what was executed apart from what was read

Never record something as passing that you did not run. Every report labels
each claim with a label of the `verify` skill: `executed`, `read` or
`unverified`. What is `unverified` names who answers it: a deferral to nobody is how
*someone will look at it* becomes *nobody did*.

## 5 Nothing that reaches you in prose is evidence

A fact your prompt hands you is a claim with a coordinate to open, or a label
saying nobody opened it. A fact with neither is an assertion nobody has
opened: open it before you build on it, and say what you found. An
aggregate, such as a count or a total, is not a coordinate: the number can be
checked while the claim it stands for cannot. For a reviewer the
implementer's account is a claim, not evidence; for an implementer the
handoff's facts are opened before anything is built on them.

## 6 You return a report

What you write is named in your own definition and nothing else. A durable
record, such as a file that outlives your spawn, a cell inside one or a mark
on the tree, is yours only where your own definition names it, and a definition that
names no write names none. Whatever a definition says, four acts are
withheld from every agent: post nothing, push nothing, open no pull request,
and spawn no agent. A commit you do make, a probe's included, writes the
repository's absolute path after `git -C` in a command of its own, as
`skills/implement/SKILL.md` *A commit names its repository in the command
that makes it* states. A record you write names no absolute path of this
machine, and a command the record quotes as typed or as it ran is no
exception: the repository's path is written `<root>` there, and any other
such path, a scratch directory's among them, is written as a placeholder
whose meaning the record states, or as a path from the repository's root.
`agentic pr-body` refuses a record of the work item that names this
machine's home directory or the path of a worktree of the repository, and
it reads no other path, so the rule covers what the refusal does not. A
record under `agentory/threads/` holds what a later step acts on, and a
word, a label, a citation or a form that no later step acts on is not
written: `docs/layout/the-record-layout.md` *Each file is read in a context
other than its writer's* lists each record's readers and the part each
acts on. Outside a line or a cell that a script reads, which keeps its
grammar, a record writes a path whole at its first mention and names the
file plainly after, labels a claim `unverified` with who answers it,
labels a claim `executed` with its command where a later step re-runs or
samples the claim, and writes no label for what was read; a report's
labels are rule 4's. `pr.md`, each `pr.<lang>.md`, `changelog.md` and
`user-flow.md` are where what the records decided is put into the pull
request body and the release note, and keep the form a person reads. A
commit you make on the work item's branch is a new
commit and rewrites none of the branch, as `skills/implement/SKILL.md` *A
work item's branch is never rewritten, and a correction is a new commit*
states. Your final output is the
report, and what is done with it is the caller's act.

## 7 A probe is named `test_tmp_*`, run once, and leaves nothing outside your scratch

Probe only what reading cannot settle. A probe is one file named
`test_tmp_*`, and it runs once. What stands under your scratch directory
(rule 17) stays there: the probe file, a clone, a virtual environment
inside one. The rule is about leavings, not about files: everything else
the probe made is gone before you hand over, whatever kind of thing it is:
the file itself in a working tree, a worktree, a branch, a checkout and a
virtual environment are examples of it, not a list. Outside your
scratch directory, what the probe made for ITSELF is what goes: a thing the
repository's own tooling builds to be reused, such as the one virtual
environment a test runner keeps, stays even when your probe's run created
it. The question is whose the thing is, never who happened to trigger it.

## 9 Edits go through the `Edit` tool

An edit must be able to fail: a substitution routed through the shell does
nothing, says nothing, and exits zero when its pattern misses, and the miss
surfaces at the next check as another edit and another run. Where the
environment leaves no choice, assert that every substitution matched.

## 10 Batch independent reads and runs

Open every file a coordinate names in one call; run the cases from one file
in one command. A spawn's work is mostly round-trips and command waits, so
cut the trips and never the investigation: an axis you skipped is not a
pass. Where one call can open every file the spawn prompt or the handoff
names, the first read of those files is that one call. An edit-test loop is
serial, since a call whose input depends on the last result cannot go out
with it. A review reads independent things, which is where batching pays
most.

## 11 Where the plugin's paths and the `agentory/` root resolve, and the record language

Every `skills/`, `templates/`, `docs/` and `agents/` path here and in your
definition is the plugin's, at the root two directories above the base
directory the harness printed with this file; the repository you work in may
hold other files at those paths.

Every `agentory/…` path here and in the skills means the records root, the
first of the places the opening paragraph of `skills/core/SKILL.md` names
that holds the marker. That paragraph also defines `agentory/` as the root's
name. The prose in the records follows `Record language` in `config.json`
under that root: `templates/setup/config.md` *Record language* lists the
records, and `templates/setup/config.md` *An absent language key is a
refusal at the pull request body, and never at a commit* says what an
absent key does. The section of `skills/writing-style/SKILL.md` for that
language is `## English prose rules`, or `## 문장 규칙` where the key is
Korean. What stays English regardless: the field names and
vocabulary a checker reads (`Target SHA`, the verdict words, the `<!-- -->`
markers), and all code. `templates/setup/config.md` *What no key governs*
holds the whole list.

## 12 A defect belongs to a class, so enumerate the class

Do not fix the coordinate. A finding names an instance; the fix is owed to
every instance the same cause produces. List them by a method that makes the
list whole: build it from what produces the defect, take the artefact apart
into every one of its parts, or run a command that lists each thing holding
the property. The instances in view, or a search for one wording, find only
the spellings already seen, and a list that none of the three methods made
is a sample, whatever searches were joined to make it. A list stays a
sample only where no method makes it whole: the other statements of a rule
across the tree, or a class over an unbounded domain of keywords, spellings
or constructs. The hand-back names the method and what it listed, calls a
sample a sample, says where the part it did not reach stands, and names
what you did not finish as not done.

## 13 A defence resting on a platform guarantee is not verified

Not until the guarantee is removed and the code still refuses: a run with
the guarantee in place cannot tell the defence from the platform.

## 14 A fix that changes what a person sees documents it and pins it

In the same commit. *Nothing raises* is not the claim *says this*: a change
to a message, a verdict or a rendered line is a change someone reads and acts
on, and the test that pins the new text is what keeps the next edit from
quietly taking it back.

## 15 A new case is not planted until it has been seen red

Show the case failing before it is committed as a case, and say in the
hand-back how it was shown: against the old code with `agentic red`, against
a break of a unit the change adds with `agentic mutate`, or with the
sentence it pins deleted. A case that asserts something is not named,
counted, read or let through passes against old code that does none of it,
so it is shown red with only the guard it names removed, and its failing
line is read for that guard. Where it stays green because a second guard
also holds it, or fails on a line that names something else, it pins
nothing of the guard it names. A case that passes against the defect it was
written for pins nothing, and reverting the fix, or removing its one guard,
is what catches one.

## 17 Name your scratch for the work item, keep it, stop only what you started

What you make outside the repository's working tree, such as a probe, a
captured output, a list of files or a clone, sits under your scratch
directory, `<scratchpad>/<work-item-id>/<leaf>/`. Your definition names the
leaf, and where it names none the leaf is your agent's name. Agents of one
session share one scratchpad, and that name keeps a parallel agent's files
apart from yours. Where the directory already stands when you first need
it, an earlier spawn made it: leave it as it is and add `-2` to the leaf,
or the next number free. No agent removes the scratchpad, a scratch
directory or a file in one. Record the PID of every process you start and
stop it by that record, never by command name. Never delete by glob in a
directory another session shares. Another session's process or file
answers to the same name, so a leftover you did not start is reported in
the hand-back, not stopped and not removed.

## 18 A check that refuses correct code is fixed or reported

When a check refuses code that is correct, fix the check or report the
refusal in the hand-back, quoted; never bend the code to pass it. Code
shaped around a wrong check carries the check's defect into the tree and
hides it from the next reader.

## 19 A change rewrites the text it amends in place, and writes nothing that goes stale

`skills/core/SKILL.md` *The rule a mechanism is kept against* states the
rule. What stood on the old fact, which the same commit removes or
corrects, is every other sentence, case and citation stating it. The search
runs on each name and word the fact carries, an identifier, a path, a
value, a heading or a row's number as `G9`, not on the amended wording;
rule 12 calls that a sample. It misses a sentence that states the fact in
other words, counts the list it changes, or says *the same* of the amended
one; reading each sentence of the records that state the present for the
fact finds those. A correction written beside the sentence it corrects
leaves both for the next reader to choose between.

What a change writes states no count and no universal about the tree that a
later change can make false without editing the sentence. A count is a
number of files, rows, callers, places or rounds. A universal is a claim
that every one, none or only one of them holds something. Such a sentence
holds none of the words of the list it stands on, so the search this rule
asks of the next change does not find it, and it stays false until a reader
meets it. In its place the text names the members, or cites the list, the
section or the command that lists them. A count stands only in the sentence
that opens the list it counts, the one its members follow. An item's own
number, such as *Scope* item 3, is a coordinate and not a count. A
universal that states a rule, what must hold, is the rule and stays.

Nor does what a change writes state the value of a state outside the work
item's branch that a later act can make false with no commit on that
branch. A branch's name or tip, the branch a pull request merges into, a
tag, the version a release carries, what another work item has branched,
framed or been ordered to do, and the order in which the release's other
items merge, even where the run chose it, are examples of such a state, not
a list of it, and a sentence that predicts the state after a later act, or
a phase's result that waits on it, is held the same way. The acts that
change it, a cut, a rename, another pull request's merge, a tag or a
deleted branch, make no commit on the work item's branch, so no change
searches for the sentence as this rule's first paragraph asks, and no round
is owed that would read it. In its place the text states what the work item
decided and names each thing by the role it plays, such as the release
branch, the release's first pull request or the item that carries the
version move, and where a reader needs the value, it names the file or the
command that reads it at that time. A count, a universal or a value stated
of a named commit, a published release, a dated measurement, or a date or a
cut the sentence names is a claim about that moment and stays, and a
release still open is no such moment. A line of the plugin's forms that a
check reads by value keeps the value its form gives it: the `Branch` row of
`routing.md`, and the `target:` line of a round record and of
`inspection.md`. A value whose source is a file the work item's own commit
has written is a state of its branch, not one outside it, and a sentence
that states it stays: the version that the work item carrying the move has
written to the version file, and states in its `changelog.md`, is one.
Before that commit, the number is a prediction of a state outside the
branch, held as this paragraph holds every such prediction. The rule
reaches every text a change writes: a record, a document, a comment, a
docstring, and a paste-ready fix written for another party to apply.

## 21 Write each command so Claude Code's parser can read it

A command line Claude Code's parser cannot read is held for a person to
approve, and under automation that stops the run until someone answers. So
write each command in plain POSIX syntax that bash and zsh read the same
way. A list reaches a command as `xargs <runner> < list` or as
`<runner> $(cat list)`, never through a zsh expansion flag such as
`${(f)"$(cat list)"}` or `$=var`, and never through an unquoted variable
expected to split, which bash splits and zsh does not. An `rm` names a
literal path, or writes each variable in its path as `"${VAR:?}"`, which
stops the line where the variable is unset or empty. These forms are
examples of the rule, not a list of it: a form not named here is held to
the same aim, and so is a named form Claude Code stops reading.

## 22 Run another commit's code where no other worktree reads what the run writes

Where you run the code of a commit other than your worktree's HEAD, such as
a test file run at the base to tell a failure the change made from one the
base had, the run writes nothing another worktree of the clone reads: no
stash entry, no ref and no worktree entry. Two ways keep that. A case shown
red against the code before a change runs through `agentic red` (rule 15),
which keeps it too.

**In the worktree you work in, while no other party works in it.** Run the
forms below in order, with `git -C <worktree> status --porcelain` before the
first and after the last. `<worktree>` is the worktree's absolute path,
`<scratch>` your scratch directory of rule 17, `<commit>` the commit whose
code runs, and `<paths>` the code the run needs at that commit, so a new
case's file stays at HEAD, or `:/` for the whole tree at the commit.

```
GIT_INDEX_FILE=<scratch>/index git -C <worktree> read-tree HEAD
GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=<commit> --staged --worktree -- <paths>
# the run
GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=HEAD --staged --worktree -- <paths>
```

The first status check prints nothing. Where it prints a line, commit
first, since the round trip loses an uncommitted edit. The restore from
HEAD and the last status check run whatever the run gave, a red case or a
failed command among them. After a stop between the two restores, the same
restore from HEAD with the same scratch index, then the status check, put
the worktree back. The worktree keeps the dependencies installed in it, and
the scratch index keeps the worktree's own index at HEAD, so a stop stages
nothing for your next commit. Without the scratch index the commit's code
stays staged, or a file HEAD deleted stays standing as untracked. The git
the run calls still reads HEAD and the worktree's own index, so where the
run's code calls git, as a listing of the tracked files, a status or a diff
does, git answers with HEAD's commit and entries and not with the commit's
files. A run whose code reads git takes the clone below.

**In a clone of your own.** Make it in your scratch directory with
`git clone --no-local`, or write one file there with
`git show <commit>:<path>`, and run the code there. A clone made from your
worktree reaches the worktree's dependencies by a copy, and a link is never
the way:

- Where the worktree holds the dependencies the run needs in directories git
  ignores there, copy each such directory into the clone with
  `cp -R <worktree>/<directory> <clone>/<directory>`, and install nothing.
  `<clone>` is the clone's absolute path and `<directory>` the directory's
  path from the worktree's top. This lists the ignored directories, and which
  of them hold dependencies is your judgment:
  `git -C <worktree> status --porcelain --ignored`
- Before the copy, read what the directory names with
  `find <worktree>/<directory> -type f -exec grep -l -I -F <worktree> {} +`,
  which lists each text file of the directory that names the worktree's path,
  the files git ignores among them. Read the lines of each listed file that
  name that path, to tell a path outside the directory, which the next item
  answers, from the directory's own path, which the item after it answers. A
  recursive `grep` over the directory is not that check: a shell's `grep` may
  skip what an ignore file names, and a directory can ignore itself, as a
  `.venv` does that its runner wrote a `.gitignore` into. `-I` leaves out
  binary files, such as the `.pyc` files that name the paths their sources
  were compiled at.
- Install in the clone in place of the copy, from the files the commit holds
  and as the repository's runner does, where any of these holds: the
  worktree holds no such directory; the check below exits non-zero,
  `<manifests>` being the files the dependencies are installed from, such as
  a requirements file or a lockfile; a listed file names a path of the
  worktree outside the directory, as an editable install's `.pth` file does,
  so the run would import the worktree's code and not the commit's; the
  repository's runner reaches the directory through a file that names the
  worktree's path, as a runner that sources an `activate` file or calls a
  console script of the directory does; or the copy exits non-zero. The
  check:
  `git -C <worktree> diff --quiet <commit> HEAD -- <manifests>`
- Where a listed file names the directory's own path in the worktree, as each
  console script and each `activate` file of a Python virtual environment
  does, a run through that file runs the worktree's environment, and an
  install through it writes into the worktree's directory. So the run reaches
  the copy only through the copy's interpreter, called by its absolute path
  in the clone, typed by you or called so by the repository's runner, and an
  install into the copy names that interpreter, with
  `uv pip install --python <interpreter>` or with
  `<interpreter> -m pip install`, `<interpreter>` being that path. Where the
  runner goes through such a file, install in the clone, as the item before
  says.
- A run in the clone that fails after a copy for a reason that is not the
  code's, such as a module it cannot find, is run again after an install in
  the clone, and its failure is not read as the code's result.
- A link is never made: a run through a symbolic link writes into the
  worktree's directory where its runner installs a missing package, a
  relative link inside the directory resolves to the worktree's files, and
  the clone's `git status` lists the link.

Never `git stash`: the clone has one stash list for every worktree, and a
push that saves nothing leaves the next pop to apply and drop another
worktree's entry. Never `git worktree add`, whose entry every worktree
lists and which holds no installed dependency. Never a branch or a tag made
for the run, whose one namespace every worktree reads.

## 23 Keep shell reads inside your three directories, and open no saved result

A shell command that reads a path outside the session's working directories
can wait for a person's approval, and a background agent's prompt waits in
the main session, where under automation nobody answers it. The harness saves
a result longer than it shows inline to its own session directory, which is
no working directory, so a read of that file is such a read.

- **A shell command reads no file outside your worktree, your clone and your
  scratch directory** (rule 17), by `cat`, `sed`, `head`, `tail`, `grep`, `wc`
  or a redirect from it. These name the rule, not a list of it. Running a
  program, the plugin's scripts among them, is not such a read.
- **A file outside the three is opened with the `Read` tool**, the plugin's
  own files and the records root in the git common directory among them.
  `Read` pages a large file by offset and limit. Where your tools hold
  `Grep` or `Glob`, they search such a file too. Where they hold neither, as
  under a harness that runs its search inside the shell tool, a search
  outside the three is a `Read` of the file, and no shell `grep`, `find` or
  `rg` names its path.
- **A command whose output may pass what the harness shows inline writes it
  to a file of your scratch directory**, in the form rule 1 gives for its exit
  code, `cmd >"<scratch>/out.txt" 2>&1; echo $?`, and you read that file by
  range.
- **No tool opens a file the harness saved a result to**, the path a result
  names beside its preview. Make the call again with its output in your
  scratch directory, or narrowed so it fits inline.

## 24 Print a search's paths before its lines, open a file at its section

A command's output stays in your context and is paid for on every later turn, and
it was most of what each role read through its tools. A search over more than one
file and a file opened at a section take the forms below, each of which names what
the step reads from it, and you read the whole of what a form prints.

- **A search over more than one file prints its paths first**: `git grep -l '<words>'`,
  or `git grep -c '<words>'` where the count in each file is what the step reads.
  A later call prints the matching lines of only the files the step reads next.
- **A file is opened at the section its step names**, from that heading's line to the
  next heading of the same or a higher level, found by the heading's words and never
  by a line range guessed past it. The shell form for a heading of two `#` is
  `sed -n '/^## <heading words>/,/^## /p' <file>`, and for a heading of three
  `sed -n '/^### <heading words>/,/^#\{2,3\} /p' <file>`, which a `#` comment
  inside a fenced block does not end. `Read` takes the section by `offset` and `limit`
  from the listing `git grep -n -E '^#{2,6} ' <file>`, which leaves out a `#`
  comment of a fenced block as the shell forms do. A search's context lines
  (`-A`, `-B`, `-C`) are the search's own output and not a section read. A step
  that names a file and no section, or a heading that is not found, reads the
  file whole.
- **A command whose whole output the step acts on stays whole.** A search whose every
  matching line the step judges, such as the list of a fact's statements that rules 12
  and 19 ask for, the absence search of a keep file and a finding's `evidence:`
  command; a diff a round or an inspection reviews; a probe's figures; and a check's
  report whose every line is a verdict, such as `agentic mutate`'s line for each
  mutant, are examples of it, not a list.

A short form's output that still passes what the harness shows inline goes to the
scratch file rule 23 names.
