### Fixed

- **This repository's table of required checks names all three (#2162).** The table of the two rulesets, and the first box of the release checklist, gave `lint` and `release` and left out `broad gate`, the check that stands for the test suite. A person who set the rulesets up from the table would have let a pull request merge with a red suite. The rulesets on GitHub already required the three, so nothing about merging changes.
