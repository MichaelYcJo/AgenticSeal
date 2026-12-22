### Fixed

- **A work item whose last phases are deferred now has a named writer for its changelog fragment (#2097).** Where the orchestrator hands the last phases to an issue after the phase before them closed, the orchestrator writes `changelog.md`, its `### Process changes` table and the version's move where one is owed. It writes the fragment before its two reads, and the fragment states only what the closed phases ship. `skills/implement/sentences-against-the-code.md` states this. The list of writers in `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file* cites it, and the sentences on the version's move in `skills/implement/orchestration.md` and on the fragment's writer in `skills/code-review/gate-to-pull-request.md` cite that list.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | Where the last phases are deferred after the phase before them closed, the orchestrator writes the changelog fragment, its process table and the version's move | no phase that ran was the last when its crafter was spawned, so no sentence named who writes them | #2097 |
