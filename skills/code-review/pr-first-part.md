# code-review, the pull request body's first part

The orchestrator opens this file once `inspection.md` reading `cleared` is
committed and before it writes `pr.md`, and again before it rewrites a quote
of `pr.md`. Step 2 of `skills/implement/orchestration.md` *Orchestrator: the
order inside a ticket* names it at the place of `pr.md`, and
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request* names it where it has `pr.md` written.

## Orchestrator: the pull request body's first part

**The pull request body's first part is the work item's `pr.md`, opened by
its `pr.<lang>.md` where the two language keys differ, as the paragraph on
`pr.<lang>.md` below says. The orchestrator writes `pr.md` for every work
item at the moment `skills/implement/orchestration.md` *Orchestrator: the
order inside a ticket*, step 2, gives: once `inspection.md` reading `cleared`
is committed, as a report of the result.**
No review round reads `pr.md` or `pr.<lang>.md`, and no inspection reads
either: the files may follow the verdict's commit, and `agentic pr-body` reads
each quote of `pr.md` against the record its path names. Where `routing.md`'s
`Destination` row reads `stop before the pull request`, the orchestrator
writes and commits `pr.md` after the verdict as for a pull request, and a
person's row is read in `frame/questions.md` on the branch handed back.
`pr.md` holds these lines and no other quote:

- the `Closes` and `Part of` lines;
- for each row of `frame/grounding.md` `## Alternatives dropped` that holds a
  judgment of the framer left standing against the orchestrator, after the
  exchange at the spawn or after a decision the framer rejected: the
  `Approach` cell, then the `Why dropped` cell;
- where the orchestrator wrote the two language keys as a default, the
  sentence of `routing.md` *Why this way* that says so;
- the attribution line.

**`agentic pr-body` composes the quotes of two kinds of row, so `pr.md`
holds neither.** It writes them as a section of their own under the line
`skills/code-review/scripts/pr_body.py#HEADING` holds, after the
inspection mark and before the changelog's section, outside every fold and
never folded. The first kind is the orchestrator's row of `frame/plan.md`
*Judgments of the run* that says why the title takes its prefix, found by
its `Judgment` cell opening with `Which prefix the pull request's title
takes:`, the spelling `templates/records/sdd-plan.md` gives
(`lib/body_quotes.py#PREFIX_OPEN`): its `Judgment` cell, then its `Grounds`
cell. The second kind is each row of `frame/questions.md` whose `Who can
answer` cell reads `a person`: its `Question` cell, then its `Default until
answered` cell, or its `Status` cell once the row is answered. Each cell is
one line in the quote's form, with the coordinate of its row. The command
refuses a plan with no such row or with two, and an empty quoted cell, and
it names a `Who can answer` cell that is none of the three values as not
read and quotes nothing of its row. The orchestrator writes the row before
it runs `agentic pr-body --records`, and the command refuses the body
where the row is not in that spelling.

What the work removes and what a deployer must not miss are no quote of
`pr.md`: `agentic pr-body` copies `## Removes` of `frame/design.md` and
*Operational impact* of `frame/plan.md`, each whole, above the fold. `pr.md`
writes no link to a screenshot the work item committed under `screenshots/`,
because `agentic pr-body` writes one for each file git carries there at HEAD,
after those two sections and above the fold. `pr.md`
quotes no sentence of `changelog.md`, because `agentic pr-body` writes the
fragment whole under the line `skills/code-review/scripts/pr_body.py#HEADING`
holds, above the fold, so the reader meets it there and a fix to a changelog
sentence touches no `pr.md`. Nor does `pr.md` name the test files the newest
run block of `trail/gate.md` names on its `on-base:` and `on-base-by-hand:`
lines: `agentic pr-body` composes that naming, above the fold, after the
changelog's section. A quote is one line in one spelling,
``- "<the sentence>" (`<path>` <coordinate>)``, where `<path>` is the
record's path under the work item's directory and `<coordinate>` the
heading, row, finding or line that holds the sentence, and `agentic pr-body`
refuses a quote whose words, with runs of whitespace collapsed, do not
stand in the file its path names
(`skills/code-review/scripts/pr_body.py#first_part`). The orchestrator
opens that record when it writes the quote. `pr.md` holds no sentence of
the orchestrator's own account: no sentence frames a quote or joins two,
and no heading or bold lead-in of the orchestrator's stands in it. A quote
of a table row is two quote lines from that row, the cell that names what
was decided first, with no sentence joining them.
The orchestrator writes each row of *Judgments of the run* with a
`Judgment` cell that names the question the judgment answers, then its
answer, as `templates/records/sdd-plan.md` asks, and the row that says why
the title takes its prefix with the spelling above. The broad run's
printed figures, a CI run taken after the build and the run's comparison
table stand in no record that `pr.md` quotes, so none stands in `pr.md`:
the copy carries `trail/gate.md`'s `run:` line, and the table goes to the flow log's
comment alone (`skills/verify/orchestration.md` *Measure the run, and
feed the flow log*).

**Where `config.json`'s `Commit and pull request language` and `Record
language` keys name different languages, the orchestrator writes
`pr.<lang>.md` beside `pr.md` and commits the two together.** It holds
sentences rendered in `Commit and pull request language`, each followed by
its coordinate in the shape a quote of `pr.md` carries one. First comes the
sentence that opens each list item of the work item's `changelog.md`, in
the fragment's order. Then comes each line of the quotes' section that
`agentic pr-body` composes, in the section's order, with the coordinate the
line carries. Then comes each quote of `pr.md`, in `pr.md`'s order, with
the coordinate the quote carries in `pr.md`. It holds nothing else. It
renders no other sentence of the fragment, which stands whole in `Record
language` under the line `skills/code-review/scripts/pr_body.py#HEADING`
holds, above the fold, and neither of the two frame sections the copy
carries. It holds no `Closes`, `Part of` or attribution line,
which `pr.md` already holds in that language, and no sentence of the
orchestrator's own. `<lang>` is the orchestrator's spelling for the file's
own language, the commit language, such as `ko`. `agentic pr-body` writes it
above `pr.md`, so the body opens in the team's language. Where the two keys
name one language, no `pr.<lang>.md` is written.

**Where a fix pass or a fold changes a sentence that `pr.md` quotes or that
`pr.<lang>.md` renders after the orchestrator has committed them, the
orchestrator rewrites the quote and each rendering that stood on it, and
commits them before it runs `agentic pr-body` again.** A quote of `pr.md`
whose sentence changed is rewritten where `agentic pr-body` refuses it, or
earlier where a hand-back names it, or where the plugin's `PostToolUse` hook,
`hooks/edit-leaves-copies.py`, or `agentic replace` names it after the edit of its source.
