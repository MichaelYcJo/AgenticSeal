# Closing memo: 1797303088-a-base-failing-case-leaves-no-broad-run

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate of the whole repository (the full suite, the repository-wide lint and the typecheck) over the branch after phase 3: each phase ran the suites of the files it touched, `tests/text`, `tests/behaviour`, and for phase 1 `tests/skills` and `tests/lib` once, and the lint, format, layout and rules checks | the orchestrator, by `agentic gate`, per `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| closed The run for the first half of the issue's *Done when* item: the inspector's verdict over a work item whose run block holds an `on-base:` line and over one whose block holds an `on-base-by-hand:` line | the orchestrator's runs of 2026-12-15, each a `claude -p` session with the plugin directory a clone of the branch at `8c27de73` spawning one `agentic:inspector`, over two fixture repositories the orchestrator built, each with a work item that adds `sub` to a module whose base already fails `tests/test_two.py`. With a pytest `Broad gate` key, the branch's gate exited 0 and wrote `on-base: \`tests/test_two.py\``. The inspector (session `605fada4`) ran the file at the base's code and at the audited commit, exit 1 at both on the same case, and wrote `Verdict: cleared`. With a key that starts no pytest (`sh scripts/check.sh`), the gate failed without a name and passed with `--on-base-by-hand tests/test_two.py`. A first inspector (session `3bb83f6e`) withheld on three reasons: the fixture lacked the *Judgments of the run* row and the `--keep-output` directory that `skills/verify/orchestration.md` *The broad gate* requires, and the fixture's open `gaps.md` row deferring the suite to the broad run. With the row and the directory written, a second (session `e0f25057`), which read the open suite row as answered by the gate's record, ran the command at the base, read `suite.txt`, and wrote `Verdict: cleared`. Neither withheld for `no broad run at HEAD` |
| `frame/questions.md` Q1: whether a command the gate cannot measure may be cleared on runs an agent took by hand. Phase 1 built the default, `By hand` (`--on-base-by-hand` and the `on-base-by-hand:` line) | a person, who can overturn it in one later change |

## Not done

Nothing of the frame's *Scope* is left. The `Broad gate` key's command order (`templates/setup/config.md` *What the gate reads when a test fails*) and the reading of a part after the runner are stated, and no script reads that part: it is the inspector's reading, as the frame has it.
