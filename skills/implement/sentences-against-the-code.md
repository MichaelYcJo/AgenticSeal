# implement, the sentences read against the code

The builder opens this file at three steps: in a phase whose *Delivers* cell
cites a fact of the frame's `## Statements of a rewritten fact`, at *The
statements the frame lists* (`agents/crafter.md` *Order of work*, step 5,
and `skills/implement/SKILL.md` *2. Implement test-first, and let each rule
name its test*); at the close of the plan's last phase (`agents/crafter.md`
*Order of work*, step 6, and the same section of `skills/implement/SKILL.md`);
and in each fix pass (`skills/implement/fix-pass.md` *The narrow set, then the
read of the range*). The orchestrator opens it at step 2 of
`skills/implement/orchestration.md` *Orchestrator: the order inside a
ticket*, where it reads `changelog.md`, where it repairs a `withheld`
reason (`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*), and where it defers the last rows of
`frame/plan.md` *Phases* after the phase before them closed with neither
read.

The plan's last phase is the phase of the last row of `frame/plan.md`
*Phases* whose Status cell does not read `deferred #N`, as the rows stand
when the builder is spawned for it: a row the run defers to an issue is no
later row. Its two reads cover the work item's own commits, every phase's,
against the code at HEAD. The builder writes the work item's `changelog.md`
before the two reads, and the first read takes it as the working tree holds
it, since the fragment reaches the branch in the phase's records commit
after the runs (`skills/implement/SKILL.md` *A phase's records reach the
branch in one commit, after the phase's runs*). The builder makes the reads
before the phase's runs and commits each correction outside the work item's
directory, so that the runs and the command of the `Fast checks` key read
the corrections. It makes them so whether the spawn is the phase's first or
resumes a phase that stopped before its close. A phase that a later row
follows makes neither read.

Where the orchestrator defers the last rows of *Phases* after the phase
before them closed with neither read, the orchestrator makes the two reads
over the work item's commits as the builder, before the round that reads
them, or, where no round runs, before the preflight. The orchestrator, as the
builder that closes the build, also writes the work item's `changelog.md` in
that case, at the same moment and before the two reads, so that the first read
takes it as the working tree holds it. The fragment states what the phases that
closed ship, and nothing of the deferred rows, and a `changelog.md` that
already stands is rewritten in place to that. With it the orchestrator writes
the `### Process changes` table where `docs/layout/the-record-layout.md` *A
change writes fragments, never a shared file* asks for one. Where
`frame/plan.md` *Operational impact* names a version move, the orchestrator
makes it in the commit that adds the fragment, or, where the branch already
holds the fragment without the move, in the commit that rewrites it. That
commit is one of the build's, and no commit after the build.

A work item whose last phase closed under a release that held no such reads
owes none for that phase, and each later fix pass makes both reads over its
range.

`git log --first-parent --no-merges -p <start>..HEAD` prints the work item's
own commits and no merge of the base, `<start>` being the parent of the work
item's first commit on its branch.

## The statements the frame lists

**The builder of the phase whose *Delivers* cell cites a fact rewrites the
statements the frame lists of it.** The facts are those of `frame/design.md`
`## Statements of a rewritten fact` that the cell cites by `R<n>`. The builder
rewrites each statement the fact's table marks `rewritten`, takes out each it
marks `removed`, and reads each it marks `stands` against what the phase
wrote. A `stands` statement that still states the old fact is rewritten,
named or written as a gap by where it stands, as the bullets of *Each fact the
change removed or changed* give such a sentence. It is also a *no* of the
frame, written in `trail/phases/phase-N.md` under `## What this phase found`,
as `skills/implement/SKILL.md` *The frame is judged before it is built to*
states.
check: tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py

## The sentences the change wrote

**The builder reads each sentence its change added or rewrote against what
the sentence describes at HEAD.** The sentences are those outside the work
item's directory, in a document, a definition, a docstring, a comment, a
message or a test's name, and each sentence of the work item's
`changelog.md`. In a fix pass they are the sentences the hunks of its range
add or rewrite. What a sentence describes is the code of each path it
describes, and the text that states a rule it restates. A sentence that
states a universal, such as one saying only, each, every, any or none, or
that states a count, is read against every path or member it covers. A
sentence HEAD contradicts is rewritten where the builder writes it, and
named where it does not, as `skills/implement/SKILL.md` *A statement HEAD
contradicts is fixed where the builder writes it, and named where it does
not* states.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py

## Each fact the change removed or changed

**The builder searches the tree for each fact its change removed or
changed, and rewrites each sentence that still states the old fact.** A fact
is such as a count, a name, a path, a value, a heading, a section, a
behaviour or a rule. The builder lists the facts from its diff and from the
frame's `## Removes`, `## Rule changes`, `## Statements of a rewritten fact`
and *Scope*, and which facts the list holds is the builder's reading. In a fix
pass the facts are those its range removed or changed.

For each fact the builder runs the search of contract rule 19 on each name
and word the fact carries, from the repository's top. The name of what the
fact is about is among them, such as the party, the file, the key or the
command, and so are the words of a rule's `check:` target. The search prints
the paths first, and the builder reads every line of the list, as contract
rule 24 keeps such a list whole. The list is a sample (contract rule 12),
since a sentence that states the fact in none of its names or words is
printed by no search.

Each sentence the search prints that still states the old fact is rewritten
in the same change, by where it stands:

- in a file the builder writes, the builder rewrites it there;
- in a frame line or `routing.md` that the builder does not write, it is
  named, as `skills/implement/SKILL.md` *A statement HEAD contradicts is
  fixed where the builder writes it, and named where it does not* states;
- in a document of the policy root that no row of the frame's
  `## Rule changes` names, it is a gap of the frame, filled and written as
  `skills/implement/SKILL.md` *The frame is judged before it is built to*
  states.

A sentence that states a named moment, such as another work item's records
or a dated document, stays, as contract rule 19 states. A change that
removed or changed no fact runs no search, and its account says in one
sentence that the change removed or changed no fact.

**The account of the search stands where the next party reads it.** In the
plan's last phase it stands in `trail/phases/phase-N.md` under
`## What this phase found`. For each fact the builder searched for, it holds
the search commands as typed in one fenced block, then one line for each
place the search printed that the build leaves standing, naming the place's
path and the reason it stands. A place the build rewrote is not named, since
the phase's commits show it, and neither is a place the frame's table names as
`stands` that the build left as its row says. The round reads the account as a
claim, and the inspector samples a search claim in it (`agents/inspector.md`
step 3). A fix pass writes it into the account of its read of the range
(`skills/implement/fix-pass.md` *The narrow set, then the read of the
range*). The orchestrator that makes the reads after deferring the last
rows writes it into the `trail/phases/phase-N.md` of the last phase that
closed, under the same heading.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py
