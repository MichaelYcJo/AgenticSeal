# Contributing to agentic

## Opening a pull request

**A contributor bases the branch on `release/next`, not on `main`.**
GitHub offers `main` by default, and for everything except a release that
default is the wrong one here. Work collects on `release/next`, the one
release branch, which carries no version number, and `main` moves once per
release; `docs/releasing/branch-and-release.md` *Work accumulates on a
release branch* holds the reasoning, and this section is the part a
contributor needs.

The contributor sets `release/next` as the base when opening the pull
request: the base is the left-hand dropdown on the compare page. For a
pull request already open against `main`, the **Edit** button beside its
title changes the base without closing anything.

**Why a wrong base is refused with a message about a version.** A pull request
into `main` is a release here, so the checks that run there are a release's
checks, and one of them asks for `.claude-plugin/plugin.json` to move. A
contribution is not a release and must not touch that file. Changing the base
instead takes the refusal with it.

**The contributor opens the pull request when the work is done, and opens it
ready.** Every push to an open pull request into `release/next` runs the
suite on Linux and Windows, and a branch with no pull request runs nothing.
The one pull request into `release/next` that runs no suite is the
maintainer's that moves the version alone (*Running the checks*).
macOS and Python 3.14 run on the release pull request into `main`. So the
branch is pushed as often as the contributor likes, and the pull request
opens once nothing is left to push. `skills/code-review/dispatch-and-opening.md`
*Orchestrator: the pull request opens once the work item is cleared* owns the order
a maintainer's run follows.

### What a contribution is asked for

- A branch cut from `release/next`, and a pull request based on it.
- `bin/test tests/<file> -q` on each module the change touched, and
  `bin/test tests/text tests/behaviour -q`, which hold the tree-wide files
  *The test layout* names. CI runs the rest on Linux and Windows, and macOS
  and Python 3.14 run on the release pull request.
- **A change to a gate carries a higher bar**: a test seen failing before the
  fix, a stated failure direction, a prompt budget, and honesty about the
  platforms the contributor could not test. *What a change to a gate must
  carry* below is the whole of it, and it covers anything under `lib/` or
  `.github/workflows/`.
- The house rules below. Two of them catch most changes: both READMEs move
  together, and examples use `example.com` and `/Users/x/` rather than any
  real domain, path or handle.

### What a contribution is not asked for

This repository runs the AICD process on itself: work items under
`agentory/threads/`, review rounds, a version that moves once per release. **A
contribution is asked for none of it.** The version step and the release
check belong to a release and exit early on any base but `main`. The others run on
every pull request, and they pass for a different reason: they ask nothing
of a branch that declared nothing. Those are the review-chain check and the
issue-claim report. The suite reads one fact
about the rule files: a `check:` target the change renamed or removed fails
it, naming the file, the line and the heading, and `bin/agentic rules --check`
gives the same answer before the push. Each row below gives its own reason,
and a maintainer adding a CI step reads the row rather than this sentence.

| A contribution does not write | Why no check asks for it |
|---|---|
| a `routing.md`, `frame/design.md` or `frame/plan.md` under `agentory/threads/` | Nothing in CI reads them. They route a maintainer's own session |
| a review round record | *a declared review chain has the round record it claimed* passes with a notice when no declaration names the branch |
| a `changelog.md` fragment | No CI step reads it. The release note is built from a maintainer's fragments when the release is tagged |
| a `gaps.md`, or a row inside one | No CI step reads it. It is a maintainer's closing memo for their own work item |
| a new version in `.claude-plugin/plugin.json` | *a change to what ships must move the version* exits 0 unless the base is `main` |
| an issue number in the description | the issue-claim step reports what it finds and never fails; an empty description is a description |

## Running the checks

The suite's packages are the requirements `tests/requirements.txt` lists,
the one place each is named and each pin's version is chosen: `pytest`,
`pytest-xdist`, and three packages pinned to one version each, one parser,
`markdown-it-py`, one renderer, `cmarkgfm`, and one YAML parser, `PyYAML`.
The parser is the CommonMark oracle the readers under `lib/` are checked
against. The renderer is
GitHub's own, cmark-gfm, and the table walker in `lib/tables.py` is checked
against what it renders. The YAML parser is how `tests/workflows.py` reads a
workflow file for the cases that read a job, a step or a key, and an eval
case's `case.yaml` and a grader's front matter for the cases that read their
fields. Every package there is test-only: the gates themselves are
stdlib-only Python and import nothing the suite installs. `bin/test`
acquires them once: it builds a virtualenv at `.venv` on the first call
and reuses it afterwards, so only the first call pays for an environment.
It works from any directory in the repository or a worktree of it, and it
prints the interpreter it used.

```bash
bin/test tests/skills/test_session_cost.py -q   # one module: the form to type
bin/test                                 # everything, in parallel: the orchestrator's broad run
uvx ruff check . && uvx ruff format .    # the linter and formatter CI holds the tree to
```

On Windows, set `AGENTIC_TEST_POSIX_SHELL` to the absolute path of Git Bash's
`bash.exe` to run the cases that ask `tests/conftest.py#posix_row_shell_or_skip`
for a POSIX shell, as the Windows legs of `.github/workflows/test.yml` do;
those cases skip without it.

Both forms run under `-n auto` unless the command line passes its own `-n`,
`-p no:xdist` or `--pdb`, and the runner installs `pytest-xdist` into a
`.venv` that lacks it, and each pinned package into one that lacks that
version. What the whole run costs is a figure with a
date and a machine, recorded in the work item that measured it, not here.

**A contributor names a module.** The full suite is the orchestrator's, run
once the build and any review rounds have ended, beside the inspector's
spawn, and contract rule 2 in `skills/agent-contract/SKILL.md` forbids it to every
agent. A cheap runner
does not widen that rule. What it makes cheap is `bin/test tests/<file> -q`,
and that is the form a segment types.

**Python 3.12 is the supported floor**, held as `FLOOR` in `lib/launch.py`
so this sentence and the code state one number. `bin/agentic` runs its script
through that launcher, which refuses an older interpreter with one sentence
before the script is read, and hands each subcommand's script to the
interpreter it held. `bin/test` starts on
whatever `python3` it finds, because its runner is what gets past an old one:
it builds its virtualenv with an interpreter at that floor or newer, refuses a
`.venv` it finds below it, and where it finds neither `uv` nor such an
interpreter it says which to install. What runs before any floor is checked
(the scripts `hooks/hooks.json`'s commands run, `lib/launch.py`,
`bin/test`'s runner, and every module one of them loads in its own process)
runs on whatever `python3` starts it.
`ruff.toml` lints that code at the version its `per-file-target-version`
names. `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` derives
the set and holds every file of it to that table, and
`tests/censuses.py#floor_syntax` refuses in it the syntax
`ast` rejects at that version and the two constructs ruff pushes toward above
it, `zip(..., strict=)` and `datetime.UTC`. Nothing runs that code at that
version, so a standard-library module or an annotation only a newer `python3`
has, as `tomllib` or `str | None` in a signature, passes both.

The fallback runs the suite without writing a `.venv` into the tree, and it
resolves and installs its environment on every call, close to sixty
seconds each. A contributor using it checks `python3 -V` first, since
nothing here holds the floor for it: macOS ships 3.9 under that name, and a
version manager points it wherever it was last told.

```bash
uvx --with-requirements tests/requirements.txt python3 -m pytest tests/ -q
# or: pip install -r tests/requirements.txt && python3 -m pytest tests/
```

CI runs these jobs: lint (`ruff check` and `ruff format --check`);
`version-only`, which runs on a pull request into a release branch whose
event payload counts one changed file and reports a skip where that file is
`.claude-plugin/plugin.json`, the pull request that moves the version, whose
tree the release pull request runs again on every leg; `division`, which
restores the durations union the cache holds and hands it to the Windows
shards, on every run whose `pytest` job runs; `pytest`,
the suite on ubuntu and Windows at the floor stated above, Windows in four
shards that `pytest-split` divides by the durations union `division` hands
them, each shard running under `--dist worksteal` so that a worker out of
cases takes some of another's,
and ubuntu as one job, on every run but one on which `version-only` reported
a skip; `pytest-wide`, the suite on ubuntu at Python 3.14, and
`pytest-macos`, the suite on macOS at the floor, each as one job, on every
run but a pull request into a release branch and a dispatch that did not ask
for them at a branch not under `release/`, so a contribution's pull request
skips them and the release pull request into `main` runs them; `durations`,
which unions what the Windows shards measured, on every run whose `pytest`
job ran, and, on a run that is no pull request's, saves the union to the
cache; `broad gate`, one check of one name with no matrix value that passes
where lint and every leg it waits for that ran passed and each of those legs
that was skipped was one the run may skip, a version move's skipped legs and
a skipped `pytest-wide` as above among them, and fails on such a leg that
failed, timed out, was cancelled or was taken by no runner, on every run, a
cancelled one among them; it does not wait for `pytest-macos` or read its
result; it is the check this repository's
`Test runner` key names and the rulesets require;
`release-report`, which on a pull request into `main` only prints the
release table against the last release tag, with each preload's and each
document's change since an older release tag beside it, and fails nothing;
and the hygiene workflow that guards releases. A change to any gate needs a
test that fails without it, as the counterfeit rule below says.

**A dispatch runs macOS and Python 3.14 when asked.** The `tests` workflow takes
the input `wide`, a boolean that is off by default, and
`gh workflow run test.yml --ref <branch> -f wide=true` runs macOS and ubuntu
at Python 3.14 beside the other legs. The orchestrator passes it where an open
row of the work item's `gaps.md` waits on macOS or Python 3.14, or where one of
those two legs failed on the branch's last run that ran them, and dispatches
without it in every other case. A dispatch at a branch under `release/` runs
both legs without it.

**A slow case is named, and each leg has a budget.** A case whose call runs
longer than `SLOW_CASE_S` in `tests/conftest.py` is named with its seconds in
the run's terminal summary, locally as in CI, and nothing fails for it: a
loaded machine moves a call by four times, so a time reading is a report.
The contributor who sees a case named makes it cheaper, splits it, or samples
what it walks. The report reads a case's call only: time spent building a
fixture in setup is the module's, and the release table's row for each test
file is where that shows. Each `pytest` leg in `test.yml` carries a
`timeout-minutes`, and the comment beside the values states the rule they
are set by.

The durations union lives in `actions/cache`, never in the tree, and
nothing refreshes it by hand. Every `tests` run that runs the Windows leg
measures it: each Windows shard runs with `--store-durations
--clean-durations` and uploads the part it wrote, and the `durations` job
unions the parts, writes each shard's measured seconds and their spread to
its summary, and uploads the union as the `test-durations` artifact. On a
run that is no pull request's, a push to `main` among them, the job also
saves the union to the cache under a key starting `test-durations-`. The
`division` job of a later run restores the newest such key once and uploads
it as the artifact `division-durations`, which each Windows shard downloads
before it divides, in the first attempt and in a rerun, so the shards of one
run divide by one file. A shard that cannot download it fails.
`.gitignore` names `.test_durations`, so
a restored or downloaded copy is never committed. Where no cache matches,
or the cache was evicted, every shard splits by count: the shards come out
unbalanced, no case is dropped, and a shard past its leg's `timeout` fails. The
union is measured on the Windows leg and divides that leg alone, and no
collected id carries the interpreter's path, a key no other runner writes,
which `test_no_collected_id_carries_the_interpreters_path` holds.

**The suite runs with `gh` logged out, on a contributor's machine as on
CI.** CI's pytest jobs have no token, so `tests/conftest.py` makes the same
true locally when it is imported: it points `GH_CONFIG_DIR` at an empty
directory, removes `GITHUB_TOKEN` and `GITHUB_ENTERPRISE_TOKEN`, and sets
`GH_TOKEN` and `GH_ENTERPRISE_TOKEN` to a value no server accepts, because
without a token variable, `gh` reads the login it keeps in the OS keyring. A
case that falls through its stubs onto a live `gh` then fails where it runs,
instead of passing on a machine that happens to be logged in and failing
only on CI after the branch was cleared. A case that needs `gh` stubs it. The
conftest also removes every variable whose name starts with `GITHUB_`, so a
case sees under a pull request's CI run what it sees everywhere else, and a
case that needs one sets it with `monkeypatch.setenv`. One question is
stubbed for every case: `chain_check.py` asks `gh pr view --json isDraft`
where no event payload exists and `--inspecting` is not given, so the
conftest puts a `gh` first on PATH that finds no pull request, which the
check reads as *unknown*, not as ready, and passes every other call to the
`gh` behind it. A case that means
a draft or a ready pull request says so with `gh_answers`.

Two steps of the hygiene workflow ship to user repositories as well, as
`templates/setup/hygiene.yml`: the chain check and the mode check. The
template runs them from a clone of this repository at the release the gate
record of the pull request's work item names, which a step of the template
alone, `skills/code-review/scripts/checks_release.py`, reads and clones; where
no record names one, they run from the release the user installed when
`agentic pr-checks install` wrote the file. So a change to either of them
here reaches a user's pull requests once their session gates its work with
a release that carries it, and the template has to keep telling the same
story as the workflow. Every step
passes a pull request that declares nothing, and
`tests/e2e/teammate/test_teammate_flow.py` runs each one to hold that.

The broad runs come once, at the end. The `verify` skill's scope rule applies
to work on this repository too: narrow runs while the work is still being
edited, everything once the build and any review rounds have ended, and
nothing edited between that run and the pull request.

## The test layout

**Each shipped module has one test file, and the file names its module
once.** The file is `tests/<area>/test_<stem>.py`. The area is the first
directory of the module's path with a leading dot dropped, so the file for
`lib/optin.py` is `tests/lib/test_optin.py` and the file for a
script under `.github/` stands in `tests/github/`; a module under `tests/`
keeps its file at `tests/`. The stem is the module's file
name without `.py`, with each hyphen written as an underscore, and where two
shipped modules share a stem, the parent directory's name goes before it.
The first assignment after the file's imports is
`TARGET = "<tracked path>"`. A file whose cases run an `agentic` subcommand names
the script that subcommand runs. The file holds one class per public top-level
function of the module, `Test_<name>`, with the name spelt as the code spells
it, and a class or a private function of the module may have a class too.
Each such class holds a case named `test_accepts_<what>` for good input and
one named `test_refuses_<what>` for bad input. What the module does as a
whole goes in `Test_module`. A flow across modules lives under
`tests/e2e/<flow>/`: its `TARGET` names the command or hook the flow starts
from, and each of its classes is a scenario that keeps the same two cases.
A file whose cases each read the text of one and the same tracked file that
is not a test file, such as a document, a template, a workflow or a config
file, and run no shipped code as their subject, names that file as
`TARGET`, and its name and classes are free. A helper two test files use is
defined once, in `tests/conftest.py` or in one of the two files, which the
other imports by its name. Each module file ends with
`test_census = census_case(TARGET)`, which runs every census in
`tests/censuses.py` over its module, and a line a census flags on purpose
carries `# exempt from <census>: <why>` on its own line above it, where the
census reads it and refuses it once it excuses nothing.
`bin/agentic layout --check` refuses a file that declares `TARGET` and breaks
this, and lists the files that declare none. A contributor writing a case
first reads its class and the pairs `bin/agentic layout --pairs` names in it.
Each pair the report prints carries its reason in its class's docstring: one
sentence stating the input its two cases differ by where they call the
function alike, such as the world a fixture or a monkeypatch builds.
Where the two read one input, the sentence says so and names the fact
each holds, and the pair counts toward the threshold below.
check: tests/skills/test_test_layout.py tests/test_censuses.py

**A test file takes the repository root from `tests/conftest.py`.** A test
file imports `ROOT` from `tests/conftest.py` and joins every other path under
it. It does not take a directory from its own `__file__`, because that
directory is right only at the depth the file stands at. No two Python files
under `tests/` share a file name: `tests/conftest.py` puts every directory
under `tests/` that holds a test file on `sys.path`, so two files of one name
import as one module.
check: tests/behaviour/test_a_test_file_takes_the_root_from_the_conftest.py

**A case stands in the file of what it holds, and a file that declares no
`TARGET` says why.** What a case holds is read from the case whole, never
from its file's name. A case that calls a function of one module, directly
or through a loader, or runs the `agentic` subcommand or the script that one
module is, and asserts on what that call returned, printed, raised or
wrote, stands in that module's file. The module is a shipped one, or a
module under `tests/` that is not a test file, such as
`tests/gfm_table_oracle.py`. A case whose subject is the source of such a
module under `tests/` stands in that module's file too. A case that uses
one only to read another file, as a case reading a workflow through
`tests/workflows.py` does, holds that other file. A case that stands in a
module's file goes in the class of the function it calls, or in
`Test_module`, and keeps its name. A case that reads a document only to
build that call's input is still the module's. A case that holds a
document's sentence against a value it takes from a module is not, because
what it asserts is the document's text. A case has no one file in the
layout where it walks this repository's tree or a whole directory of it,
lists its tracked files, or runs a check over its root; where it holds one
rule across the text of several files; or where it holds one property
across several modules, shipped or under `tests/`. A file that holds such a
case, or whose cases read different files, declares no `TARGET`. Its first
line after the imports, where `TARGET = "..."` would stand, gives the
ground in words, as the line
`# No TARGET: its cases walk every rule file of the tree.` does. No script
reads that line. Such a file stands in `tests/behaviour/` or in
`tests/text/`, which together hold every file that declares none.
The files that declare no `TARGET`, wherever they stand, are this
repository's tree-wide files, which `skills/verify/SKILL.md` *Scope: cheap
and often, broad and once* runs in the broad run and at each phase boundary
its *Phase boundary* row gives them to.

**A module's old cases get one verdict each when the module is rebuilt.**
The contributor rebuilding a module reads its functions first and lists the
classes its file must have. Then each old case that exercises the module is
placed in its class as it stands, merged into a case of the class that
already covers it, cut, or rewritten. A case whose assertion reads a
document's prose stays where it is, and so does a case whose rows pin how
another module reads a shape, until the module it pins is rebuilt. A case is
cut only where the mutation table shows that every mutation it kills is
killed by another case, or where the behaviour it guarded has left the tree.

**A module's tests are written anew from the code when its old files cost
past the threshold.** The threshold is 60 seconds of the module's old files in
the `test-durations` artifact of the newest push run on `main`, which
`gh run download <run id> -n test-durations -D <dir>` writes to
`<dir>/.test_durations`, or a pair `bin/agentic layout --pairs` names inside one of
the module's classes whose docstring states no input its two cases differ
by. A pair whose class states that input is two cases a reader has judged
distinct, so it is no ground to write the module's tests anew. Every other
module's old cases are placed and merged.
A module written anew takes its accepting and refusing cases from reading
the code, one class per function, and its old cases are read for their
inputs.

**A rewritten module builds its world once and reads a command without
git.** Its fixture repositories are built once, in a module-scoped fixture.
A case that writes into them takes a copy, and the copy is the reset; where
no case writes more than a marker keyed by a session id, each case makes its
own session id, and that is the reset. A case about how a command is read
runs neither real git nor a real shell; the real-git cases that stay are the
ones showing that the reading and git agree. A case samples one input of
each kind where the mutation table shows the sample kills what enumerating
the whole input space killed. These bind the rewrite and nothing in CI: the
seconds the record states are read by the release table, not by a gate.

**A rebuilt module's record carries its move check or its mutation table,
and one line per removed case.** The contributor writes it into the phase
record of the work item that rebuilt the module, in four parts:

- the move check, `bin/agentic layout --moved <base> --from <old file>...
  --to <new file>...`, with its command and its last line. One run covers
  a group, the modules of one shipped directory or a smaller group rebuilt
  together, and names every old file the group's cases came from after
  `--from` and every new file the group wrote after `--to`; an old file
  that keeps cases for a later group stands in both lists. It passes where
  every condition `skills/verify/scripts/test_layout.py`'s docstring
  states for `--moved` holds. Where it exits 0, the group's cases were
  only moved and the record has no mutation table. Where it exits 1, each
  module of the group carries the mutation table, and so does a module
  written anew. A failing case that stands in a file declaring no `TARGET`
  counts for the shipped module whose function it calls as its subject.
  Where it calls no shipped module as its subject, as a check across files
  or a case reading prose does, it counts for every definition of a name
  its line names that the working tree's reading reaches, in each file
  that holds one, less any definition the base's reading also reaches in
  the same file and as written. Those definitions' decision points carry
  the mutants: each branch of a function, each entry of a collection the
  case reads, and, for any other definition, the value it binds, an
  import's module among them; they run against the cases whose lines send
  them there and no others. A module's mutants sit at the decision points
  where a case accepts or refuses, one or two per class and one more for
  each further decision point a function holds, so their count follows
  the module's classes. They run against the new file in one
  `bin/agentic mutate` call with `-x` in its tests command. The old files'
  column runs only for a mutant the new file lets survive: where the old
  files miss it too, the table names an old gap, and where they kill it,
  the new file gets a case seen red on that mutant;
- the module's cases and seconds before and after, from
  `bin/test <files> -q` on the machine that built it;
- the real-git cases kept, each named;
- one line per old case cut or rewritten: its name, what it guarded, and the
  case or tree fact that holds it now; and the names of the cases left
  where they stand because they read prose, or because they wait for the
  module they pin, with that module named.

## What a change to a gate must carry

The gates decide whether someone's pull request or run goes ahead, so a
change to one is judged by what it does when it is wrong, and a change that
adds any mechanism by what it takes away:

- **A test seen red.** The contributor writes the test against the unfixed
  code and watches it fail before fixing anything. A test that has never
  failed proves nothing (this repository's own `verify` skill calls that a
  counterfeit mark).
- **A stated failure direction.** The pull request says whether the change
  makes the gate block more or allow more, and why that direction is the
  cheaper mistake here. A wrong deny stops a correct pull request or run
  until someone repairs the gate; a wrong allow lets through what the gate
  was there to stop. A deny that fires on *every* invocation in some
  environment is an outage, not a cost.
- **A prompt budget.** The pull request says how many times the change puts
  a question in front of a person, per session, and what each one costs when
  nobody is at the keyboard. Asking a person is the most expensive step
  `skills/core/SKILL.md` *The first value: efficient development through the
  AICD process* names, so an interruption is a price paid against
  that value rather than a neutral design choice. A change that adds one says why
  nothing cheaper reaches the same guarantee: a value read from a file, a
  default assumed in writing, a refusal the agent makes on its own. Where a
  question really is the only answer, it belongs in the batch asked before
  the first edit, never at minute thirty.
- **Platform honesty.** Process inspection (`ps`, `lsof`, `/proc`) behaves
  differently across macOS, Linux, and Windows. The contributor names in the
  pull request each platform they could not test, rather than assuming it.
- **What it removes.** A pull request that adds a mechanism (a gate, a
  checker, a hook, a CI step, a rule) names the existing one it removes, or
  says why none can go, and with either answer what that one caught against
  what it costs. `skills/core/SKILL.md` *The rule a mechanism is kept
  against* is why.
  For a work item, what goes is listed under its `frame/design.md`'s
  `## Removes`, which the review reads against the diff;
  `docs/running/the-agent-set.md` *What each party writes, and when* is the
  rule. A contribution with no frame lists it in the pull request body.
- **What it reads.** A pull request that adds or changes a gate names the
  form the gate reads, what the gate names as a line it did not read, and
  the agent and the step that judge the meaning of the same text. The gate
  names a line as not read only within the scope where it reads that form,
  and each edge of that scope carries a case: a name given where the gate
  does not read the form tells its reader to respell a line nothing reads.
  `skills/core/SKILL.md` *The rule a mechanism is kept against* is why: a
  script holds a gate only on a fact it reads exactly, and whether a line
  spelt otherwise meant the label is the reading agent's judgment.
- **A gap only work with no work item passes through is not a weakness.** A
  gate guards the work a work item owns. A change that
  would be routed `direct`, such as a formatter run, a dependency bump
  or an identifier renamed across files by `sed`, is outside that work, so
  where only such a change passes through a gap in that kind of gate, the
  pull request does not close the gap.

A work item's frame holds these answers: the failure direction, the prompt
budget, the platforms not tested and what the gate reads stand in
`frame/plan.md` *Operational impact*, and what the change removes in
`frame/design.md` `## Removes`. `agentic pr-body` copies both sections into
the pull request body. A contribution writes no frame (*What a contribution
is not asked for*), so its pull request body states the answers itself.

The prompt budget and what a change removes are the two a passing suite
cannot report on: nothing counts interruptions, and nothing weighs a
mechanism's catches against its cost. Both are answered in the pull request
body, by that copy or in the contribution's own words, or they are not
answered. `skills/implement/start-of-a-run.md`
*Orchestrator: what needs a person is asked in one batch, before the first
edit* holds the reasoning the budget is drawn against: the cost of a
question is not its difficulty, it is when it arrives.

## House rules

- **A change writes a fragment, never a shared registry.** Which file a
  change writes its changelog entry into is `docs/layout/the-record-layout.md`
  *A change writes fragments, never a shared file*. No branch writes the
  release notes: the tag's workflow builds them from the fragments, as
  `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* says.

- **No real identifiers.** Examples, fixtures, and docs use `example.com`
  and `/Users/x/` only. The `real_identifiers` census in `tests/censuses.py`
  enforces it in CI, and a contributor extends its allowlist deliberately,
  never to make a test pass.
  The rule is held this hard because a real domain, path or organisation
  name inlined into an example is the leak that forces a rewrite of the
  repository's history.
- **Every file read or written names its encoding.** An `open`,
  `read_text`, `write_text` or text-mode `subprocess` call with no
  `encoding=` takes the locale's, which is cp1252 on the Windows leg and
  UTF-8 everywhere else, so that leg is the only one that sees it. The call
  names `encoding="utf-8"`. Every entry point, a tracked `.py` with a
  `__main__` block, also opens its first such block with the answer
  `lib/console.py#STREAMS` holds, as the call `console.to_utf8()` or
  as a loop over its literal pairs in the one form
  `tests/censuses.py#loop_pairs` reads. The `encoding` and `entry_point`
  censuses in `tests/censuses.py` enforce both over every tracked `.py`, and a
  contributor exempts a line deliberately, never to make a test pass. A
  `python3 -c` line in a skill or a workflow is outside their reach, so its
  writer names the encoding there.
- **A path is joined one part at a time.** `os.path.join` keeps a `/` inside
  an argument and writes `\` between the arguments on Windows, so
  `os.path.join(item, "trail/gate.md")` mixes the two there. Windows opens
  that path, and a case that compares it as a string fails on the Windows
  leg alone. A path held as one string with `/` is joined as
  `*NAME.split("/")`. The `slash_in_join` census in `tests/censuses.py`
  enforces it over every tracked `.py`. It reads a string, an f-string or a
  constant the file itself assigns a string. A constant imported from
  another module, or one built from other constants, is outside its reach,
  and its writer splits it there.
- **Functional files are English-only.** Skills, agents, scripts, and commands
  load into model context, where a translated mirror would drift. Korean
  belongs in human-facing docs (`README.ko.md`). The `writing-style` skill
  is the deliberate exception: its per-language sections are independent
  norms, not mirrors.
- **Both READMEs move together, and so does every document with a `.ko.md`
  edition.** They need not be literal translations, but they must tell the
  same story about what exists. The outline is checked:
  `tests/behaviour/test_both_editions_carry_the_same_folds.py` reads every
  tracked `X.ko.md` beside an `X.md`, wherever it stands, the READMEs among
  them, and requires the same sequence of heading levels.
- **The plugin's hooks write nothing outside the repository.**
  `hooks/hooks.json` registers a `Stop` entry that runs
  `skills/verify/scripts/stamp.py --stop`, which draws the inspector's
  stamp at the end of the main session's turn, a second `Stop` entry that
  runs `hooks/wait-for-spawned-agents.py`, which refuses the end of a turn
  where Claude Code reports nobody attends the session and one of the
  plugin's agents still runs (#1927), a `SessionStart` entry
  that runs `hooks/core-start.py`, which prints the core into a session
  whose repository holds an `agentory/` root, a `PreToolUse` entry matched
  to `AskUserQuestion` that runs `hooks/ask-under-automation.py`, which
  refuses a question while the work item checked out where it is asked
  does not read `Automation` `no`, its `inspection.md` is not cleared at
  HEAD, and the question does not state why it goes to a person, and
  likewise, for a session whose mark stands, while another worktree of the
  clone holds such a work item whose `routing.md` the orchestrator
  answered, a `PreToolUse` entry matched to `Agent` that runs
  `hooks/spawn-marks-orchestrator.py`, which marks the session that spawns
  one of the plugin's agents with an empty file under the common git
  directory, prints that session's context once, at the call that makes the
  mark, and refuses nothing, and a
  `PostToolUse` entry matched to `Edit` that runs
  `hooks/edit-leaves-copies.py`, which names the places in a work item's
  records that still hold the words an edit of one of them replaced.
  The plugin directory refuses a plugin that registers a command hook
  (#1376), and the owner chose on 2026-11-08 to ship such hooks until a
  listing is possible (#1430), filed #1608 for the `PreToolUse` one, and
  filed #1612, whose frame chose the `PostToolUse` one. Each
  command is `python3 <script> || py -3 <script> || exit 0`, with the
  script named under `${CLAUDE_PLUGIN_ROOT}`: shebangs and exec bits do not
  exist on Windows, and `python3` is the one name its official installer
  does not create. The `py -3` half runs where the `python3` half exits
  non-zero, and the closing `exit 0` makes the command exit 0 whatever
  happens, so no hook returns the exit 2 that keeps a turn going. The
  `PreToolUse` hook refuses a call through the deny it prints, and the
  session goes on after it; the second `Stop` hook keeps a turn going
  through the refusal it prints, while its command still exits 0. None
  reaches a
  network; `README.md` *What runs on your machine* names the commands and
  steps that do, what each reaches, what it sends and when. Anything that
  would send repository contents, paths, or prompts is not on the table.

## Cutting a release

`docs/releasing/branch-and-release.md` holds it: where a branch is cut from, **which
merge method each direction takes** (they are not interchangeable), the two
things that carry the version, how the release note is built from the
changelog fragments, and
which issues a release closes. A maintainer reads it before merging anything,
not after.

## Proposing a new gate or skill

A proposal opens an issue first, describing the failure it prevents and what
a false positive would cost. The plugin's value is that its always-on surface
stays small: a new always-loaded rule has to earn its place against
[the context-file study](https://arxiv.org/abs/2602.11988) the README cites.
Skills that load on demand are a much easier case to make than anything
added to the core, which every agent and every session in a repository
with an `agentory/` root loads. The core also has a fixed room:
`tests/lib/test_core.py#test_the_trees_core_stays_under_the_harness_cap`
holds the hook's whole output under `lib/core.py#CAP` at a plugin root of
`lib/core.py#ROOT_ROOM` characters. So a sentence added to the core fits in
what that case leaves, or the change removes as many characters as it adds.
