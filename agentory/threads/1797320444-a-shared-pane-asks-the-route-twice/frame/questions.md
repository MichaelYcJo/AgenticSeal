# Questions for the planner: the plugin asks the route where Owlery's chain command already asks it in the same pane

The tree answered these judgments the issue left open, and nobody reopens them:

- Whether Owlery's side already answers part of the issue: it does, with option (b) in both of Owlery's heads (`frame/design.md` G2, G3, G4).
- Which of the three options the plugin takes: (c), at the `SessionStart` hook, beside Owlery's (b) (`frame/plan.md` *Alternatives considered*, the first three rows).
- Whether the plugin changes at all once (b) stands: it does (`frame/plan.md` *Alternatives considered*, the row that keeps the hook as it is).
- Whether the direct-route pane is reached by the plugin's change: it is not, and Owlery's direct head holds it (`frame/design.md` G7, *Scope* Out).
- Whether the plugin's other hooks step aside too: they do not (`frame/plan.md` *Alternatives considered*, the row on every hook).
- How the orchestrator takes the real-pane check: `frame/plan.md` *The real-pane check*.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Where the plugin writes its choice among the options | The issue's second *Done when* line asks for the choice in `docs/architecture.md`. That line was copied from owlery#455, whose repository holds such a file, and Owlery's copy already writes Owlery's choice (`frame/design.md` G4). This repository holds no `docs/architecture.md`, and its index names none. Should the plugin's choice stand in the section that says what the opt-in turns on, as framed, or in a document of that name? The tree cannot answer it: whether this plugin keeps an architecture document is what the product should be, and no probe reads that. | a person | **The opt-in section**: the rule of `frame/design.md` `## Rule changes` stands in both editions of `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself*, with the choice and its grounds, and no new document is made. **A new architecture document**: the build also makes `docs/architecture.md` and its `.ko.md` edition with the choice, adds their row to `docs/README.md`, and the opt-in section cites it; a later frame decides what else the document holds. **Owlery's document too**: the plugin's rule stays as framed, and the orchestrator files on Owlery that its `docs/architecture.md` add that the plugin took (c) beside (b). | **The opt-in section** | answered 2026-12-17 by the repository owner: **The opt-in section** |
