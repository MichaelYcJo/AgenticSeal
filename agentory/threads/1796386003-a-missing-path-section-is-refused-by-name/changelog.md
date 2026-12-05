### Fixed

- **A pull request body that lacks the whole path section is refused in one short line (#1841).** `agentic pr-body --check` and the pull request's check named every line of a missing `## Path of the work item` section, so for a work item with several rounds the refusal ran to thousands of characters and hid that the section was missing. The refusal now names the section by its heading at the body's line where it belongs; a body whose section differs in one drawn line is still refused naming that line.
