# Closing memo: 1796171342-a-work-item-with-no-round-is-timed

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the build's last commit | the orchestrator, who takes it as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it; the build ran the narrow sets of the phase's *Verified by* cell only (contract rule 2) |

## Not done

Nothing the frame named is left. Two statements stand by design and are not mine to rewrite in this phase:

- `docs/running/the-broad-gate.md` still says "after the review rounds settle" in its two sentences, and `README.md` and `README.ko.md` narrate the route through the review chain. The first is carried by `frame/design.md` `## Rule changes` for the settle, the second is `frame/design.md` *Scope* item 8.
- The `docs/running/the-broad-gate.md` sentences are quoted by the module docstring of `skills/verify/scripts/broad_gate.py` as what the document says: "Contract rule 2 and `docs/running/the-broad-gate.md` say the full suite ... are one run, taken once the build and any review rounds have ended". Until the settle writes the rule change, the document's words differ from the docstring's; the sense is the same.
