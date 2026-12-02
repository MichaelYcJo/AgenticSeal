# Design: a fold resumes or spawns the framer (#1786)

## Grounding

The tree as read at `bf9f3d7e3`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Replacing the resume is weighed with keeping it (D2 to D4 of `frame/plan.md`), and the rule that replaces it carries no new mark, count or check (D6, D7) |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | The work's subject is the plugin's orchestration text, not the policy root, so the rules it changes go to `## Rule changes`, and G10 shows the policy root states none of them |
| `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* | The fix pass keeps its bound; D3 weighs that bound's method for the framer and drops it |

Each fact below is labelled `executed` or `read`. A transcript is named by the session directory and the agent file under the harness's project directory for this repository, never by a user path.

- **G1** (read). `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The orchestrator writes its row before it sends a decision**, says the orchestrator resumes the work item's framer while that session still exists, as a fix pass resumes the implementer, and otherwise spawns a fresh framer and hands it the decisions and the commit at which the frame was last written, and that the resuming message and the spawn prompt each name `skills/implement/fold-and-reframe.md`. The paragraph's lead, *and commits the fold before the spawn or the resume*, speaks of the next crafter's spawn or fix-pass resume, not of the framer. `docs/running/the-run.md` cites the paragraph by its opening words, **The orchestrator writes its row before it sends a decision**, for what a row of *Judgments of the run* states.
- **G2** (read). `skills/implement/fold-and-reframe.md` opens with a framer "spawned or resumed for the fold", says in *You have two routes back* that "the orchestrator resumes you, or spawns you again", and says what a framer "spawned fresh for a fold" reads: the three frame files, the coordinates the decisions cite, the diff since the frame's commit over the paths the decisions name, and not `agents/framer.md` *Order of work* steps 4 and 5. Every fold, resumed or fresh, reads the three frame files whole by the same paragraph.
- **G3** (read). `agents/framer.md` *Rules*, the rule opening **Before you answer a decision to fold or a `regression:` routed to you**, ends "whether you were spawned or resumed". The rule above it, **An orchestrator's reading of the frame is answered in one exchange**, is the reading at the spawn, which `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* sends "to the framer in one message".
- **G4** (executed, `git show -s 5daa931ff`). The fix pass's bound of 806,241 tokens is the largest context a fresh implementer reached in the 0.22.0 run, which #945 measured. Its premise, as `skills/code-review/orchestration.md` states it, is that a resumed implementer's context "already holds the files it wrote, the tests it ran and the grounds it recorded".
- **G5** (executed, `python3 -I <scratch>/test_tmp_resumes2.py` and `test_tmp_cachesplit.py` over each transcript, each summing `input_tokens + cache_creation_input_tokens + cache_read_input_tokens` per assistant message counted once, and splitting a transcript at each message that opens "The coordinator sent a message"). Five framer transcripts on this machine were resumed for folds. The count below is each call's context as `agentic cost` counts it.

  | Work item (issue), transcript | Framing, last call | Folds | Calls per fold | Fold's first call | Context summed per fold | Cache write at the fold's first call |
  |---|---|---|---|---|---|---|
  | `1796125880-a-failure-only-under-load-is-not-new` (#1716), `4846c1cd-733f-4312-a469-f4b55dbffb85/subagents/agent-a4c0a5d588217ab38.jsonl` | 251,096 | 5 | 5 to 20 | 256,228 to 351,173 | 1,768,014 to 6,457,763 | 238,066 to 324,785 |
  | `1796138982-the-definitions-trimmed-against-the-measured-run` (#1748), `678c44d7-61f3-49ad-b966-65f20c0e57be/subagents/agent-a625a774c5f881469.jsonl` | 220,830 | 1 | 8 | 228,774 | 1,970,313 | 228,770 |
  | `1795946400-clean-base-merge-keeps-inspection` (#1689), `d2e6f2ef-3078-4e08-8e73-b9f9d474f0ca/subagents/agent-addc84eda2dd248e2.jsonl` | 241,996 | 2 | 9 and 19 | 248,723 and 318,345 | 2,917,953 and 5,495,495 | 224,904 and 300,296 |
  | `1795849901-number-read-at-cut` (#1671), `6e100166-c24e-4300-afaa-e25154c9c569/subagents/agent-affed43c3e631edd0.jsonl` | 364,317 | 3, after the exchange of G7 | 6 to 22 | 389,499 to 457,624 | 2,762,256 to 9,777,736 | 371,450 to 433,805 |
  | `1795841830-find-leftovers-before-a-round` (#1659), `4f710f21-0975-492a-9d37-d00272bccae9/subagents/agent-a92ec2ea1e26791f7.jsonl` | 210,333 | 5 | 3 to 22 | 215,906 to 327,434 | 987,266 to 5,287,699 | 197,859 to 309,387 |

  At the first call of each of the 16 folds, the cache read was 26,384 tokens or fewer, so the harness wrote the carried context to the cache again at the write price. Measured on 2026-12-02.
- **G6** (executed, `bin/agentic cost` from a `git clone --no-local` under the scratch directory, and the same probe). One framer was spawned fresh for a fold: `4fb1a82a-4292-4d62-aac1-672d072f4edb/subagents/agent-ab153a8cbf36f8355.jsonl`, the fold of a round 4 finding into work item `1795849900-merge-owes-what-it-can-catch` (#1583). It ran 17 calls over 2.9 minutes, first call 45,460, last call 106,382, context summed 1,512,414, of which 82,565 was cache write over the whole fold. Its first call matches the first call of each framing in G5, 45,672 to 50,364.
- **G7** (executed, the probe of G5). The one reading exchange read, #1671's, came straight after its framing: 6 calls, cache write 5,127 and cache read 364,315 at its first call, so the cache still held the framing's context.
- **G8** (executed, `grep -rl` for the work item's id and for its fold commit over the harness's project directories on this machine). The transcripts of #1751's framer and orchestrator are not on this machine, so the framer's hand-backs the issue's second *Asked* item names cannot be read here. What the tree holds of the folds: the fold commits on `origin/perf/1751-a-crafter-pays-for-the-size-of-the-files-it-reads` (`a911e9387`, `a075b24cb`, `153ca181a`, `ffc55db12`, `ca9529071`, `b126532e2`, `5c3a39446`), each changing 1 to 17 lines of a frame file by `git show --stat`, each with its *Judgments of the run* row naming the decision's coordinates; and the owner's first comment on the issue, which names the two folds that skipped the whole read and the statements G4, G15 and H3 of that frame that the build, not a fold, found wrong. D2 says why the rule does not turn on the hand-backs.
- **G9** (executed, from the top level at `bf9f3d7e3`). `git grep --no-color --no-line-number -e "resumes the work item's framer" -e "spawned or resumed" -e "resumes you, or spawns you" -e "framer is resumed or spawned" -- skills agents tests docs templates evals README.md README.ko.md CONTRIBUTING.md` prints five lines and exits 0: `agents/framer.md` (*Scope* item 3), `skills/implement/fold-and-reframe.md` twice (*Scope* item 2), `skills/implement/orchestration.md` once (*Scope* item 1), and `tests/text/test_the_rules_have_one_owner.py`, the docstring of `test_the_framer_folds_a_decision_it_is_sent` (*Scope* item 4). A wider `git grep -n -i` on `framer` with `resum` over the same paths printed no other rule text: `skills/code-review/orchestration.md` speaks of resuming the fix pass, which holds as it stands.
- **G10** (executed, `grep -rn -i resum docs/`). No document of the policy root says whether a fold resumes or spawns the framer. `docs/running/measuring-a-run.md` *A segment's reading carries the largest context any one of its turns read* speaks of the implementer's fix pass, and `docs/running/the-agent-set.md` says the framer folds a later decision, which both hold as they stand.
- **G11** (read). Checks over the whole tree that this work's files meet: `tests/behaviour/test_docs_line_wrap.py` holds `agents/framer.md`, `skills/implement/orchestration.md` and `skills/implement/fold-and-reframe.md` to 88 display columns; `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a run of 15 words shared by two rule documents; `tests/behaviour/test_every_tracked_file_meets_every_census.py` refuses a real user path or domain in any tracked file, records included; `tests/behaviour/test_a_cited_section_stands_in_its_file.py` refuses a cited section a file does not hold. No check holds the length of a file the work grows.

## Scope

In:

1. **Every fold is a fresh framer spawn.** In `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the sentences G1 quotes on resuming the framer are rewritten in place: the orchestrator spawns a fresh framer for each fold, whether or not the session that framed still exists, and hands it the decisions and the commit at which the frame was last written, naming `skills/implement/fold-and-reframe.md` for it to open before it answers. The rule states its grounds and the dated readings they stand on, as row A1 gives them. The paragraph keeps its opening words, which `docs/running/the-run.md` cites (G1).
2. **The fold file speaks to a framer spawned for the fold.** `skills/implement/fold-and-reframe.md` loses "or resumed" from its opening and "resumes you, or" from *You have two routes back* (G2), and the sentence that names what a framer spawned fresh reads holds for every fold. The citation `agents/framer.md` *Order of work* steps 4 and 5 stays, which `tests/text/test_the_rules_have_one_owner.py` reads.
3. **The framer's definition says the same.** In `agents/framer.md`, the rule G3 names loses "whether you were spawned or resumed", since a fold and a `regression:` both reach the framer as a spawn. The rule on the reading at the spawn stays as it stands (Out, below).
4. **The case that reads the fold rule says the fold is a spawn.** The docstring of `test_the_framer_folds_a_decision_it_is_sent` in `tests/text/test_the_rules_have_one_owner.py`, which says the framer "is resumed or spawned again", is rewritten, and cases that read the files in the tree hold rows A1 to A3.
5. **The first run that folds three times or more is read after the release.** The issue's second *Done when* item cannot be met inside this pull request, because no run after the change exists before it merges. A row of `agentory/follow-up.md` *Schedulable items with nowhere else to go*, as H1 states it, carries it, as #1751 carried its own later reading.

Out:

- **The reading at the spawn.** It stays a message to the framer that framed, as D5 of `frame/plan.md` decides.
- **The review chain's regression route.** `skills/code-review/orchestration.md` *A regression is routed by comparing the fix with the frame* already spawns the framer again (G2), so nothing there changes.
- **The fix pass's bound.** The implementer's resume stands on a premise a fold lacks (G4, D3), and the issue asks about folds alone.
- **The model a fold runs on.** D8 of `frame/plan.md` weighs it and leaves the model to the same choice that sets it for every party.
- **A new agent type for folds.** D9 of `frame/plan.md`.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. The rule says spawn, with its grounds | Given the tree's `skills/implement/orchestration.md`. Then *Orchestrator: the order inside a ticket* says the orchestrator spawns a fresh framer for each fold and resumes none, and states its grounds: a resumed framer pays the context its framing left at every call of a fold and, after a build phase, writes it to the cache again at the fold's first call, citing the readings of G5 and the issue's with their date; a fresh framer starts from its definition and reads the frame, which every fold reads whole anyway, so a resume keeps nothing a fold reads that a fresh spawn lacks; and what a fresh fold gives up, the framer's reading outside the frame, stands in *Grounding* and *Alternatives considered*, or is a gap of the frame the fold names | a case reading the file in the tree |
| A2. The fold file and the definition agree | Given the tree's `skills/implement/fold-and-reframe.md` and `agents/framer.md`. Then neither says a framer may be resumed for a fold, and the fold file names what a framer spawned for a fold reads | the search of phase 1's *Verified by* cell, and a case reading both files in the tree |
| A3. The later reading has a home | Given the tree's `agentory/follow-up.md`. Then *Schedulable items with nowhere else to go* holds the row H1 states, answered by the repository owner | the round's read of the row against H1; a case would fail on the day the owner answers the row and removes it |
| A4. A fold in a run after the change | Given a run on the tree after the change whose orchestrator sends a decision to fold. When it obtains the fold. Then it spawns a framer with the decisions, the frame's last commit and the fold file named, and sends no message to the framer that framed | the orchestrator's next fold on the changed tree; the row of H1 reads the first run that folds three times or more |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The row of `agentory/follow-up.md` *Schedulable items with nowhere else to go*. It asks whether the first run after the release that carries #1786 that folds three times or more holds less context per fold than the resumed folds did. It names the readings to take for each fold's framer transcript, by `agentic cost` on that transcript: the calls, the first and last call's context of the `context` line, the context summed over the calls as input plus cache write plus cache read of the tokens block, and the cache write of the first call. It names what they are compared with: the issue's table for #1751's framer (first calls 252,565 to 387,291, context summed per fold 1,169,161 to 2,500,478) and G5 and G6 of this design, dated 2026-12-02. It says the reading is posted as a comment on #1786, beside the issue's table, and that a fresh fold whose summed context is not below the resumed folds' sends the rule of *Scope* item 1 to the weighing of `skills/core/SKILL.md` *The rule a mechanism is kept against*. Its *Who must answer* cell reads `the repository owner` | the repository owner, and the orchestrator of the run that folds three times or more |

## Rule changes

- nothing
  why: no document of the policy root says whether a fold resumes or spawns the framer (G10); the rule stands in `skills/implement/orchestration.md`, which the work rewrites in place.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The resume of the framer for a fold, while its session exists | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The orchestrator writes its row before it sends a decision** | the fresh spawn the same sentences already state for a framer whose session is gone, now for every fold (*Scope* item 1) |
| "or resumed" and "resumes you, or" | `skills/implement/fold-and-reframe.md` *implement, the framer's fold and reframe* and its paragraph **You have two routes back** | nothing: no fold resumes the framer (*Scope* item 2) |
| "whether you were spawned or resumed" | `agents/framer.md` *Rules* | nothing, for the same reason (*Scope* item 3) |
| The docstring's "resumed or spawned again" | `tests/text/test_the_rules_have_one_owner.py#test_the_framer_folds_a_decision_it_is_sent` | the docstring's rewrite (*Scope* item 4) |

The work adds no mechanism: the rule it writes replaces the resume clause in the same sentences, and adds no count, mark, check or command.

Framed 2026-12-02 by framer, before the build.
