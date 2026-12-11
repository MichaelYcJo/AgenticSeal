# Questions for the planner: agentic red misreads a case-only directory and a silent git (#1948)

The tree answered these judgments that #1948 left open, and they are not reopened here:

- What `agentic red` reads to judge a name HEAD holds: the first row of `plan.md` *Alternatives considered*, on `frame/design.md` G1 to G4.
- Whether that reading covers the Unicode normalization case that round 3 of #1926 did not probe: `frame/design.md` G3.
- How every path of `main` keeps exit 1 for `not red` alone: the row of `plan.md` *Alternatives considered* that opens **One exit for every ending of `main`**, on `frame/design.md` G5 to G7.

| # | Summary | Question | Who can answer | Options & what each implies | Default until answered | Status |
|---|---|---|---|---|---|---|
| Q1 | Whether the identity reading tells HEAD's entry on Windows | Does `os.lstat` give a file and a directory on NTFS a device and an inode that identify the entry, so that a name differing in case alone from HEAD's entry reads as HEAD's there (`frame/design.md` G14)? No probe could run: no machine of this run is a Windows one, and the pull request's Windows legs of CI run only after the pull request opens | a person | **identity everywhere**: the frame as written; where the Windows legs fail on the folding cases, the failure comes back as a finding on the pull request. **a fallback on Windows**: a work item of its own adds a reading for Windows, and this one ships with the cases there marked as not run | **identity everywhere** | open |
