### Changed

- **Every fold spawns a fresh framer (#1786).** The orchestrator resumed the framer that wrote the frame for each later fold, while that session still existed. A resumed framer carries the context its framing left into every call of a fold, and after a build phase that context is written to the cache again at the fold's first call. The orchestrator now spawns a fresh framer for each fold and hands it the decisions, the commit at which the frame was last written and `skills/implement/fold-and-reframe.md`. Every fold reads the frame whole, so a resume keeps nothing a fold reads that the spawn lacks, and a fact a fold needs that the frame does not hold is read again or named as a gap of the frame. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states the rule and its grounds, and `skills/implement/fold-and-reframe.md` and `agents/framer.md` no longer offer the framer a resume. The reading of the frame at the spawn stays one message to the framer that framed.
- **The first run after the release that folds three times or more is read per fold.** A row of `agentory/follow-up.md` asks the repository owner whether that run's folds hold less context than the resumed folds measured for #1786 on 2026-12-02, read with `agentic cost` on each fold's framer transcript, with the cache write and the cache read taken apart.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-02 | The orchestrator spawns a fresh framer for each fold and resumes none, and the fold file and the framer's definition no longer offer the framer a resume | A resumed framer carried its framing's context into every call of a fold and wrote it to the cache again after each build phase, while every fold reads the frame whole either way | https://github.com/MichaelYcJo/AgenticSeal/issues/1786 |
