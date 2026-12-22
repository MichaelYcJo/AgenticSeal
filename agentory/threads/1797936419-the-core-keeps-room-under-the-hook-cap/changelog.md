### Changed

- **The core keeps room under the hook's cap (#2134).** `skills/core/SKILL.md` no longer says how a settle improves the guidance from the recorded judgments. Its paragraph on judgments ends at "The guidance improves from that record, not from memory." Step 5 of `skills/settle/SKILL.md` *The settling session's procedure* now states the method, so a settling session reads it at the step that uses it. Where a kind of judgment had no source document, the step says where the new one goes, and the settle's pull request names it. At a plugin root of 200 characters the hook's output from this core was measured at 278 characters under the cap on 2026-12-22.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | How the guidance improves from the record of judgments is stated in step 5 of the settle's procedure, and the core keeps only the principle | the hook's output stood 7 characters under the cap, and the settle acts on the method at one step whose file is already open | https://github.com/MichaelYcJo/AgenticSeal/issues/2134#issuecomment-7947896794 |
