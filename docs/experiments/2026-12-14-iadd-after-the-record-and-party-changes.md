# After the record, fold, crafter and inspector changes, does IADD merge better code than vanilla and lean, and at what cost?

Measured 2026-12-14 with `claude-opus-5-5`, on three issues of the Owlery
repository, for #1940. The plugin under test is 0.59.0 (`059c1e4fa`), the
first release that carries #1939, #1938, #1926 and #1925. The method is
#1922's, recorded in `2026-12-10-iadd-against-vanilla.md`. The scripts stand
in that record's folder, `2026-12-10-iadd-against-vanilla/`.

## Question

#1939, #1938, #1926 and #1925 each cut a part of the IADD process that the
first benchmark showed costing more than it caught. By the owner's decision
of 2026-12-11 they were merged first and measured together here. Each
issue's frame names the reading that would reopen it, and only a run of the
released plugin against the same issues gives those readings.

## What it established

1. **IADD's code was preferred in 10 of the 12 blind reviews of the
   issues.** It won all six against vanilla and four of six against lean.
   - Both losses are owlery#1133 against lean. Both reviewers held IADD's
     code back because `docs/product.md` and `docs/design.md` still state
     the naming rule the issue changes.
   - IADD did not miss that rule. Its `frame/design.md` `## Rule changes`
     holds the six edits, and the settle writes them into the policy
     documents after the release. The blind diff leaves out `agentory/`,
     so the reviewers saw only the old documents.
   - On the code itself, the owlery#1133 reviewers found IADD's the more
     complete. It names the branch of a title with no letter of a-z0-9, and
     it retries when git cannot read the subject. Vanilla missed both, and
     lean missed the retry.
2. **IADD cost 11 to 14 times vanilla and 3 to 5 times lean.** Its test
   runs took 44 to 74 minutes a run, the largest single block of its time.
   The three IADD runs, the other sides and the reviews shared one machine,
   whose load ranged from 20 to 91 on 12 cores, so wall-clock minutes are
   high on every side.
3. **#1926: the crafter's cost fell from 2.3 to 1.5 times a vanilla
   session given the same frame, and both blind reviewers preferred
   vanilla's build.**
   - The changed crafter (A2) weighed 3.20M in 101 calls, against 4.86M
     in 172 calls before (A1) and 2.07M in 82 calls for vanilla (V2).
     Its frame's weight reading (3.54M or more) and time reading (29.4
     minutes or more) do not fire.
   - Its frame's reading *The text did not act* fires once: the crafter
     waited on its own background test run with an `until … sleep` loop.
   - A2 deleted the daemon cases' assertions on two effects, the store
     dropping a merged pull request's change and the direct path clearing
     a change. It also left the order of the message's rejections
     untested. Three miswirings the reviewers made pass A2's tests and
     fail V2's. Two mutations of the new decision pass V2's tests and fail
     A2's.
   - In the whole IADD run of owlery#1044, which had a crafter and a
     proofer, IADD's build won all four reviews.
4. **#1938: the commits of records alone did not fall.** They were 14, 13
   and 11, against 14 on owlery#1130 before the change.
5. **#1939: the fold rewrites `frame/design.md` at most once.**
   `frame/design.md` changed in 2, 2 and 1 commits, the framer's own commit
   among them. `frame/plan.md` changed in 6, 8 and 7.
6. **#1925: the inspector caught no defect of code, and its step grew in
   wall-clock time.**
   - It weighed 1.08M, 1.92M and 2.37M, which is 13%, 10% and 18% of each
     run.
   - It took 26, 29 and 36 minutes. Stage 3 of #1922 recorded 6.8 minutes
     on owlery#1130 and 25.1 on owlery#1133.
   - It withheld once, on owlery#1133, for two reasons of process. The
     route kept one review round where a change that removes tests keeps
     three, and a fix's close did not name the cases holding the lines it
     replaced. Closing them cost a second round, one added assertion and a
     second inspection.
   - #1925's open question Q1 was whether starting the inspector beside
     the broad run would load the machine into failures. owlery#1133's
     inspection records no file failing in one run of two.
7. **The session built owlery#1130 and owlery#1133 itself.** The route
   chose no crafter for either. The session's own weight was 3.42M and
   6.15M, the largest share of each run.

## Method

- **Start.** Each side starts in a fresh clone of Owlery with no remote, at
  stage 3's bases: `7ec7c12f` for owlery#1130 and owlery#1133, and
  `174d592f` for owlery#1044. The issue's text is a file. owlery#1133's
  file adds the owner's decision of 2026-12-10, which allows #217's naming
  rule to change. owlery#1044 is limited to part 1 of its split
  (`scope-1044.txt`).
- **Sides.**
  - *vanilla*: one session with no plugin (`prompt-vanilla-<n>.txt`).
  - *IADD*: `--plugin-dir` set to a clone at `059c1e4fa`, run to the
    inspector's verdict and resumed until a new `inspection.md` is
    committed (`prompt-iadd-<n>.txt`, `iadd-one.sh`, `resume.sh`). The
    three IADD runs ran in parallel.
  - *lean*: design, build, one review and a fix, each a plain session
    (`lean.sh`).
  - *Crafter alone*: Owlery item `1796730553` phase 1 from frame commit
    `2ad9bcba`. A2 is an orchestrator that spawns one crafter and stops
    (`prompt-crA2.txt`). V2 is one plain session given the same frame
    (`prompt-crV2.txt`). vanilla, lean, V2 and A2 ran one after another
    (`chain.sh`).
- **Measures.** USD as `claude -p` reports it, weight and steps by party
  (`measure.py`, `timeline.py`), and active and test minutes (`actsum.py`
  over `active.py`). From this record on, `active.py` counts the spawn of a
  sub-agent as a wait and reads the sub-agent's time from its own
  transcript. The figures of 2026-12-10 were taken before that change.
- **Records.** A commit counts as records alone where every file it
  changes is under `agentory/`, over the branch's commits since the base,
  merges left out.
- **Quality.** Each pair has two blind reviewers, #1922's prompt, and one
  commit `change for #N` of each side's diff outside `agentory/` on the
  base. The sides are assigned at random and the mapping is sealed until
  the reviews are in (`blind.sh`, `review.sh`). The crafter pair's
  reviewers also get the frame both builds were given.

## Results

| | Vanilla | Lean | IADD |
|---|---|---|---|
| owlery#1130, USD | 1.72 | 5.97 | 23.97 |
| owlery#1044, USD | 4.12 | 10.37 | 54.41 |
| owlery#1133, USD | 3.04 | 10.92 | 34.71 |
| owlery#1130, active / wall minutes | 3 / 5 | 14 / 51 | 53 / 112 |
| owlery#1044, active / wall minutes | 8 / 10 | 21 / 154 | 106 / 205 |
| owlery#1133, active / wall minutes | 6 / 17 | 39 / 85 | 63 / 168 |
| IADD test minutes | | | 44, 56, 74 |

IADD at stage 3 of #1922 under 0.56.0, for comparison: owlery#1130 64
minutes and USD 19.44, owlery#1133 163 minutes and USD 44.71, owlery#1044
136 minutes and USD 48.91.

IADD's runs:

| | owlery#1130 | owlery#1044 | owlery#1133 |
|---|---|---|---|
| Verdict | cleared | cleared | withheld, then cleared |
| Weight in all | 8.32M | 18.98M | 12.91M |
| Weight by party | session 3.42M, proofer 2.03M, framer 1.79M, inspector 1.08M | crafter 9.26M, session 3.35M, proofer 2.44M, framer 2.01M, inspector 1.92M | session 6.15M, proofer 2.93M, inspector 2.37M, framer 1.46M |
| Commits, of them records alone | 19, 14 | 23, 13 | 16, 11 |
| Code changed outside `agentory/` | 6 files +307 −6 | 13 files +813 −282 | 15 files +223 −49 |

owlery#1044's two crafter phases took 34 and 121 wall-clock minutes. The
second phase was active for about 18 of its minutes, and the rest was
waiting on test runs under the machine's load.

The blind reviews, as two reviewers' verdicts per pair:

| Pair | Preferred | What decided it |
|---|---|---|
| owlery#1130, IADD and vanilla | IADD, 2 of 2 | Vanilla's git read takes a signature line for a subject under `log.showSignature`, and reads another encoding under `i18n.logOutputEncoding`. IADD passes both flags and pins them with tests |
| owlery#1130, IADD and lean | IADD, 2 of 2 | Lean counts letters across scripts, so a Korean subject with English terms counts as English. Run over real repositories, it proposed English for Korean ones |
| owlery#1044, IADD and vanilla | IADD, 2 of 2 | Vanilla left the commit turn's decision inside the daemon, and removing its merged-pull-request branch fails no test |
| owlery#1044, IADD and lean | IADD, 2 of 2 | Lean left the chain's own-attempt decision at the caller and moved none of the two pane cases. Its store-drop effect has no daemon case |
| owlery#1133, IADD and vanilla | IADD, 2 of 2, neither as is | Vanilla keeps a random name for a title with no a-z0-9. IADD's diff leaves the policy documents to the settle |
| owlery#1133, IADD and lean | lean, 2 of 2 | IADD's diff leaves the policy documents to the settle. Lean's names a branch from a tag's commit and, when git fails, keeps a random name for good |
| Crafter alone, A2 and V2 | V2, 2 of 2 | A2 deleted two effect assertions of the daemon cases and left the rejection order untested |

## What it did not establish

- **The sample is still small.** It is three issues, one run a side and
  two reviewers of the same model family a pair. The two reviewers agreed
  on every pair.
- **Wall-clock time is not comparable with stage 3.** Every side shared
  one loaded machine. Active time leaves out the waits, but test runs on a
  loaded machine take longer and count as tests.
- **Whether the settle's documents would have changed the owlery#1133
  verdict.** A review that also read `frame/design.md` `## Rule changes`
  was not run.
- **Whether the crafter's dropped assertions are #1926's doing.** A1's
  diff is not on this machine, so A1 and A2 were not reviewed against each
  other.
- **The inspector's minutes by cause.** Its time was not split into its
  own test runs and the rest, so the share the load added is not known.
