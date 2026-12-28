### Fixed

- **After the inspector holds a work item back, no further inspection starts while something only the owner can answer is still open (#2191).** Before, the orchestrator repaired what it could and could start the inspector again with the owner's question unanswered. That inspection could not clear, and in one kept run it cost USD 2.82 with its broad gate. The orchestrator now sorts each reason of the verdict first. It repairs what a change, a run or a restart within the issue's words answers, and it never puts a defect to the owner as a choice. It writes one open row in `frame/questions.md` for each reason that waits, and puts those reasons to the owner together. A run that may ask nobody ends the work item there and names each question in its report. The owner's answer is written below the verdict block as an `Answered` line and into the row, and the inspector reads it as the owner's decision, so an answered reason is not held against the change again. A question the inspector finds beside a defect is now one of the reasons of a `withheld` verdict, so it reaches the owner before the next inspection and not in it. The first inspection runs as before, also while a question is open. No script or hook enforces the hold: an orchestrator that does not follow the rule spends one inspection, as before.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-28 | The reasons of a verdict are sorted before any is repaired, and no inspection after the first starts while one waits on the owner | a run started an inspection that could not clear while the owner's question was open | https://github.com/MichaelYcJo/AgenticSeal/issues/2191 |
