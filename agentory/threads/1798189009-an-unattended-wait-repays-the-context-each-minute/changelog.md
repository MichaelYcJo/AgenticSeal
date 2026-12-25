### Changed

- **A session nobody attends now waits for the plugin's agents without a model call each minute (#2148).** The orchestrator spawns each agent in a foreground call, which returns at the hand-back. A spawn during which the run has a step of its own to take still runs in the background. For an agent in the background, such as a resumed one, the `Stop` hook's refusal gives one command that ends when an agent hands back, or after 540 seconds. To give that command, the hook reads the transcript of each of the plugin's running agents. Where it cannot read one, it asks for a wait of a minute at most, as before. A failed broad gate no longer stops the inspector in such a session, and the orchestrator acts on the failure once the inspector hands back. A session a person attends behaves as before.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | An unattended orchestrator spawns the plugin's agents in a foreground call and stops no inspector beside a failed gate | each poll of a background agent paid for the orchestrator's whole context again | #2148 |
