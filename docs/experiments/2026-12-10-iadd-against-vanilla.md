# Does the IADD process make the code that merges better than one vanilla session, at what it costs?

> **Note, 2026-12-15 (#1980).** From this date the folder's scripts
> (`run.sh`, `lean.sh`, `resume.sh` and `review.sh`) start each Claude Code
> session through `run-claude.sh`. It sets `CLAUDE_CODE_TMPDIR` to the
> `tmp` directory inside the run's own directory, which moves the session's
> own directories there and not its scratchpad: Claude Code gives a
> `claude -p` session no scratchpad, and an agent the session spawns took
> the starting session's scratchpad from the working directory's path, when
> that path held a component named `scratchpad`. So `run-claude.sh` refuses
> to start a session from a folder inside a directory named `scratchpad`,
> and a person copies the folder outside every scratchpad before a run. The
> runs this record and
> `2026-12-14-iadd-after-the-record-and-party-changes.md` report were
> started without either. A run started from a folder inside the starting
> session's scratchpad took that scratchpad, so two runs of one frame
> started there met in one scratch leaf. The *Method* below stays as
> measured.

Measured 2026-12-10 on Claude Code 2.1.335 with `claude-opus-5-5`, on two
issues of the Owlery repository, for #1922. The orchestrator of #1917 made
the runs and wrote this record from their transcripts and the blind
reviews. The issue holds each result as a comment, and the scripts stand
beside this file in `2026-12-10-iadd-against-vanilla/`.

## Question

Does a work item run through this plugin (framer, crafter, proofer,
inspector, orchestrator, records) give code that merges with fewer defects
than one Claude Code session with no plugin given the same issue, and is
the difference worth what it costs? No reading answers it: the plugin's
own rule keeps a mechanism only while what it caught outweighs what it
costs, and until this run nobody had applied that rule to the process as a
whole, against the session it replaces.

## What it established

1. **Neither side won on the code.**
   - On owlery#1044 (large, part 1), vanilla's code would merge as it is,
     and IADD's needed work. IADD's daemon cases no longer tested the
     wiring between the daemon and the functions split out of it. Four
     deliberate miswirings applied together passed all 1,147 listed tests.
   - On owlery#1130 (small), IADD's code would merge as it is, and
     vanilla's would not. Its language reading proposed Korean or Italian
     for an English repository whose subjects are terse.
2. **IADD cost 14 to 17 times as much as vanilla, and took 8 to 16 times
   its active time.** In dollars, owlery#1130 cost USD 34.84 against
   2.06. In weight, owlery#1044 cost 16.12M for IADD's sub-agents alone,
   against vanilla's 1.14M. Waiting on a loaded machine does not explain
   the gap: active time leaves out waits and background idle, and it is
   still 57 minutes against 7.
3. **The framer decided both outcomes.**
   - On owlery#1130, its alternatives weighed against concrete failure
     cases rejected the three readings vanilla fell into: counting letters
     across subjects, reading bodies, and a word list.
   - On owlery#1044, its plan sorted the daemon's commit cases as cut.
     Every build given that frame removed them: IADD's original crafter,
     the IADD crafter of 2026-12-10 and a vanilla session given the frame.
     The one build without a frame kept them.
4. **The proofer and the inspector changed neither outcome.**
   - They check the build against the frame, so a frame error passes
     through them.
   - On owlery#1044, the proofer's two findings were both a frame sentence
     the build contradicted. The inspector withheld twice on whether a
     record's sentence about the mutation run said more than the run
     showed.
   - The mutation run took out 33 guards inside the new decision module and
     none of the wiring.
5. **Half of what review rounds find is about records.** Over Owlery's 35
   surviving round records (49 findings), the findings fall in these kinds:

   | Kind | Share |
   |---|---|
   | `acted-on record` | 49% |
   | `unforeseen defect` | 24% |
   | `promise not shown` | 18% |

   37% stand in records alone. Five of the six `must` findings stand in
   code.
6. **The crafter alone costs 2.3 times a vanilla session given the same
   frame, for a diff of the same size.** Owlery item `1796730553`
   phase 1:
   - IADD crafter: 4.86M and 172 calls.
   - Vanilla session: 2.12M and 80 calls.

   The difference is reading and searching code (90 calls against 42),
   records (28 against 2), edits (17 against 5) and mutation (9 against
   0). The tests and the typecheck took about the same number of calls on
   both sides.
7. **A design weighed against failure cases, a build, one review against
   the issue and the code, and a fix pass came out best or near best on
   both issues, at about a fifth of IADD's cost.** That is the lean side.
   On owlery#1044 its review found the same class of wiring gaps that
   IADD's chain cleared, and its result merges as is. On owlery#1130 its
   result was close to IADD's, broader in the cases it handles and weaker
   in the tests that pin its git call. It cost USD 7.58 and 13.66 against
   IADD's 34.84 on owlery#1130, and against vanilla's 2.06 and 3.73.
8. **A headless IADD orchestrator ends its turn after spawning in the
   background.** Under `claude -p` the process then exits. Its owlery#1130
   run stopped after the frame, and `claude -p --resume` carried it to the
   inspector's verdict (`resume.sh`).

## Method

- **Start.** Each run starts in a fresh clone of Owlery with no remote, at
  the issue's base: `7ec7c12f` for owlery#1130 and `174d592f` for
  owlery#1044. No run reads another branch, pushes or opens a pull
  request. The issue's text is a file (`setup*.sh`).
- **Common settings.** Every side runs `claude -p <prompt> --model
  claude-opus-5-5 --settings
  '{"enabledPlugins":{"agentic@agenticseal":false}}' --output-format json`
  with no permission bypass, under the person's own settings (`run.sh`,
  `lean.sh`).
- **Sides.**
  - *vanilla*: one session with no plugin, which implements, tests,
    typechecks and commits (`prompt-vanilla*.txt`).
  - *IADD*: `--plugin-dir` set to a clone of `release/next` at
    `8ef23ec1d`. The orchestrator works under `agentic` to the inspector's
    verdict, with no pull request (`prompt-iadd-1130.txt`).
  - For owlery#1044 the IADD side is the original run of 2026-12-08, the
    eight sub-agents of session `6191ef1e` that worked item `1796730553`,
    under that day's plugin. Its orchestrator ran a whole milestone, so its
    own share is not counted.
  - *Crafter only*: Owlery item `1796730553` phase 1 from its frame commit
    `2ad9bcba`. The IADD crafter spawned by an orchestrator is A1, and a
    vanilla session given the frame is V1 (`crafter_measure.py`).
- **Measures.**
  - USD as `claude -p` reports it.
  - Weight: input 1, output 5, cache write 1.25, cache read 0.1, as #1917
    reads it (`measure.py`).
  - Steps by party (`timeline.py`).
  - Active time apart from tests, waits and background idle (`active.py`).
- **Quality.**
  - Each side's diff outside `agentory/` is committed as one commit
    `change for #N` on the base, in two repositories X and Y. The sides are
    assigned at random and the mapping is sealed until the review is in.
  - One general agent (Opus), told nothing of how either side worked,
    judges the issue's scope, preserved behaviour, the tests (a revert
    check and deliberate breakage of the seams) and defects by severity,
    and says which would merge. Its prompt stands on #1922.
- **Finding kinds.** Every round record ever added on Owlery's `main` and on
  the release branch of its 0.6.0 release, read on 2026-12-10 for each
  finding's `kind:` and `location:`.
- **Restoring.** Nothing to restore. Every run is in a scratch clone.

## Results

| | #1130 vanilla | #1130 IADD | #1044 vanilla | #1044 IADD |
|---|---|---|---|---|
| Active time | ~4 min | ~59 min | ~7 min | ~57 min |
| Wall time | 5 min | 74 min (with a resume gap) | 12 min | 88 min |
| Weight | 0.60M | 8.57M | 1.14M | 16.12M (sub-agents only) |
| USD | 2.06 | 34.84 | 3.73 | not separable |
| Code changed | 4 files +181 −6 | 5 files +375 −7 | 4 files +451 −141 | 7 files +689 −308 |
| Blind review | does not merge | merges as is | merges as is | needs work |

IADD by step, active minutes with wall minutes in parentheses:

| Step | #1130 | #1044 |
|---|---|---|
| framer | 10 (10) | 16 (15), plus three Explore agents it spawned against contract rule 6, 3.47M |
| crafter | 23 (45, about 16 of it waiting on background runs) | 23 (49, about 17 waiting) |
| framer fold | 4 (3) | 2 (2) |
| proofer | 7 (7) | 6 (9) |
| inspector | 8 (8) | 11 (14) |

The blind reviews, in short:

- **owlery#1044.**
  - Vanilla kept the daemon's wiring cases, and each of four miswirings
    failed a test. It moved one directory read past an `await` (a nit).
  - IADD's split was the more exact one, keeping every read in its order.
    Its deleted cases left the four miswirings uncaught.
- **owlery#1130.**
  - Vanilla's reading by short common words gives a terse English subject
    no vote, and "per" and "el" match other languages. A signature line is
    read as a subject, no `--encoding` is passed, and two of the
    reviewer's mutations survived.
  - IADD reads by script, passes `--no-show-signature` and
    `--encoding=UTF-8`, reads the plan's own commit, and all 13 mutations
    failed a test.

**The lean side.** Four sessions with no plugin (`lean.sh`):
1. A design that weighs alternatives against concrete failure cases, and says for every test it removes or moves what protects that behaviour afterwards.
2. A build that follows the design.
3. One review against the issue and the code, not the design: does the change do what the issue asks, does what worked still work, and do the tests protect it, by a revert check and deliberate breakage of the seams the diff touches.
4. A fix pass over that review.

Both lean runs hit a usage limit once. The cut step was resumed in its own session with `--resume`, and both parts of its cost are counted.

| | #1130 lean | #1044 lean |
|---|---|---|
| USD by step | design 1.67, build 1.92, review 3.03, fix 0.97 | design 2.67, build 6.82, review 2.71, fix 1.45 |
| USD in all | 7.58 | 13.66 |
| Code changed | 4 files +231 −8 | 8 files +612 −190 |
| What its own review found | 2 `should fix`: non-Latin scripts outside CJK proposed English; no test held the window of commits read | 3 `should fix`, all wiring: two directories at the commit, the archived lookup in `changeRoute`, and a folder of no work item in `routeAsked`, each wireable wrongly with no failing test; plus one `after a split` gap |
| Blind review | against IADD: neither merges as is, and IADD's would merge sooner | against vanilla: **lean's merges as is**; vanilla's needs a fix |

- **#1130, lean against IADD.**
  - IADD's tests pin its git call tightly: 18 of 20 mutations caught, and one survivor is an equivalent mutant.
  - Lean covers more real cases: bot commits are left out, words inside backticks are ignored, and Russian, Arabic and Hindi repositories are read. But it proposes one language for a script that several languages share (Ukrainian is proposed Russian), and its subject-only, encoding and signature flags are unpinned: 15 of 20 mutations caught.
- **#1044, lean against vanilla.**
  - Lean kept a running-daemon case for every seam it moved into injected reads, and every miswiring the reviewer made in it was caught.
  - Vanilla deleted the only daemon check of the archived-item lookup, so that miswiring is caught by no test.
  - Both moved the directory read after git: lean documented it, vanilla did not.
  - Four seams were caught on neither side (close, `whyNoRun`, the day, `routeHeld`), and no diff removed a case for them.

**The reviewers disagree.**
- The first #1130 review called IADD's result mergeable as is. The second asked for bot handling and Cyrillic.
- The first #1044 review called vanilla's result mergeable as is. The second found the archived-lookup gap.

One reviewer's verdict is a sample, not a measurement.

## What it did not establish

- **The sample is small.** It is two issues, one run a side and one
  reviewer of the same model family. A second run of the same side was
  not taken, so the spread within a side is unknown.
- **owlery#1044's IADD side is an earlier plugin on a loaded machine.**
  Time is compared as active time for that reason. The session's
  `SessionStart` output names plugin 0.52.0. Releases 0.53.0 and 0.54.0,
  #1918 and #1916 stand between it and `8ef23ec1d`.
- **Vanilla could not read the `after a split` table owlery#1044 cites.**
  It stands on another branch, and the clone had no remote. The original
  IADD run could read it.
- **The value of the records over time is not measured.** That value is a
  later session not asking again, and a person reading why. It needs
  months of runs, not two.
- **Whether the plugin's own agents, changed, reach the lean side's
  result.** The lean side replaced every agent with a plain session, so it
  is a target and not a verdict on the plugin. The agents' changes are
  #1923 to #1927, and the benchmark is run again after them.
- **Reviewer variance.** Each pair had one blind reviewer, and two
  reviewers of the same result disagreed twice. A later sample should give
  each pair two reviewers.
