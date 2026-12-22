# Questions for the planner: what fills the orchestrator's context (#2133)

Judgments the issue left open that the tree or the probe answered, so nobody reopens them:

- How a byte became tokens, and the prices: `frame/grounding.md` *Facts* 3 and 4.
- Whether one session for each work item sheds more: `frame/grounding.md` *Alternatives dropped*, the third row.
- Whether the probe extends `agentic cost`: `frame/grounding.md` *Facts* 9.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Which kind of bytes in the orchestrator's context is cut, if any | The orchestrator's window of the 0.69.0 run held 136.9 M tokens of context, 10.70 M priced. No single kind outside the orchestrator's own output holds more than a quarter of it. E6 and E8 of `frame/design.md` *Scope* give what each cut would save. The measure does not say what an earlier compaction costs in rounds or withholds, and no probe a subagent can run shows it, since it needs a whole run under that setting. The issue gives the choice to the owner. Is a kind cut, or does the work end at the measure? | a person | **End at the measure**: the frame as written, one phase; the document and its probe are kept and nothing a party acts on changes. **Compact earlier**: the owner sets `CLAUDE_CODE_AUTO_COMPACT_WINDOW` so that the harness compacts at about 250,000 tokens, for one run, and that run's rounds and withholds are read beside this one's. The replay expects 1,175 k priced tokens saved, 11.0 % of the window, and 32.3 % less context, for four more compactions. No file of the plugin changes, so the build stays as written. **Shorten the inspectors' hand-back**: a framer folds in a change to step 7 of `agents/inspector.md` *Order of work*, so that the report gives the path of `inspection.md`, the verdict, each reason and each note, and not the file's text. It saves at most 210 k priced tokens, 2.0 %, and an orchestrator that opens the file takes part of it back | **End at the measure**: the largest saving is not the plugin's to make and its cost was not measured, and the largest the plugin could make is 2.0 % | open |
