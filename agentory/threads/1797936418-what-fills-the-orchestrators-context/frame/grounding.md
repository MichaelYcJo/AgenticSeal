# Grounding: what fills the orchestrator's context (#2133)

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A rule or a mechanism stays only while what it catches outweighs its cost, so the first row of `frame/plan.md` *Alternatives considered* builds none before the owner weighs the measure |
| `docs/experiments/README.md` | The document's name, its five sections and their order, in *Scope* item 1 and row S1 of `frame/design.md` |
| `docs/README.md`, the sentence on `docs/experiments/` under its tables | The directory is no policy, so `## Rule changes` holds no row |
| `skills/code-review/orchestration.md`, the paragraph opening **An orchestrator whose context has compacted works from the round record** | A compacted orchestrator opens the records again, which is the cost E8 of `frame/design.md` names for an earlier compaction |

## Facts

`<transcript>` is the session's own `.jsonl` on the measuring machine, session `f006e174-dcf3-4dc9-a2b9-7165cde8b533`. `<scratch>` is the framer's scratch directory of contract rule 17.

1. **The run of the measure.** `executed` on 2026-12-22: `python3 -I <scratch>/test_tmp_probe.py <transcript> 2026-12-22T09:54:59`, exit 0, output kept as `<scratch>/probe.txt`. E1 to E6 of `frame/design.md` *Scope* are read off it.
2. **What produces the growth.** The harness sends the whole history with each call, which stands outside the repository. The run adds the bytes E4 splits. The issue asks to cut that history, so no second change of a producer is owed.
3. **The transcript records each request.** `executed` by the probe: every counted call has an `api-request` line that names the messages sent, by hash. Some messages' text stands only in the transcript's own `user` lines, and the probe takes it from there. After that, no growth between two calls was left without a piece.
4. **The price weights.** `executed` on 2026-12-22: the transcript's `cost-state` line gives a cost and token counts for each model. Weights 5 for output, 0.05 for cache read, 1.25 for a five-minute write and 2 for an hour's write reproduce it for `claude-opus-5-5` at 4 dollars a million input tokens, 133.4694254 against 133.46942540000023. The session's own writes are all an hour's. How the owner's plan counts a cache read against its limit is `unverified`, and the owner answers it.
5. **The limit outside the repository on E6's sizes.** The harness compacted the session at 469,154 and 468,331 tokens, by its two `compact_boundary` lines. Its documentation at `code.claude.com/docs/en/env-vars`, read on 2026-12-22, gives `CLAUDE_CODE_AUTO_COMPACT_WINDOW` a smallest value of 100,000 and says a `settings.json` can set it under `env`. No file of the tree names the variable (`executed`, `git grep`). No session was run under it.
6. **Step 7 of `agents/inspector.md` *Order of work* reads "Return the file's text" as the report**, which is what puts E5's inspector repeats in the context.
7. **What the tree holds for an experiment.** Documents of `docs/experiments/` stand beside a directory of the same name with their `probe.py`, and `tests/docs/` holds a test file for each such probe. The suite's command is `bin/test tests/docs -q`.
8. **The checks that read the new files.** The `Fast checks` key of `agentory/config.json` lints and formats `probe.py` and reads the test layout. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads each `*.md` under `docs/`. The framer's script is neither linted nor formatted.
9. **`agentic cost` does not split a context by kind.** It reads totals and the largest context of a segment, in `skills/verify/scripts/session_cost.py`.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| Build the inspectors' shorter hand-back on the default | An orchestrator that needs a withhold's grounds opens the file it no longer holds, and the owner finds a definition changed before deciding | It saves at most 2.0 % of one window's priced tokens, and the issue gives the decision to the owner. Offered in Q1 |
| Compact at 250,000 as the plugin's advice or a hook | A run loses what it read four more times, at a cost nobody measured | The size is the person's setting, outside the plugin (fact 5). Offered in Q1 |
| A session for each work item | Each new session reads its rules again and holds about 131,000 tokens at its first spawn, as this one did, which is what a compaction leaves | It sheds no more than an earlier compaction, and loses the view over items that run side by side |
| Name fewer files for the orchestrator to read | A step is taken without its text, and a round or a withhold follows | The owner's standing rule in `frame/design.md` *Scope*, *Out* |
| The probe as an option of `agentic cost` | The command gains a reading that one experiment uses, over transcript lines the harness may change | Fact 9, and `agents/framer.md` *A new subject lives in a module of its own* |
