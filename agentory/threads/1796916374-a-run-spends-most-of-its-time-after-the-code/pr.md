Part of #1938

A round now writes a `What matched:` line only for a question of stage 1 it answered yes. A claim it checked and found to hold takes no line. A fix pass now runs the cases and test files its fixes changed, and leaves the files that read a changed path, and the tree-wide files, to the broad run wherever the `Broad gate` command runs their suite. `docs/experiments/2026-12-10-iadd-against-vanilla/records.py` measures what a run's records cost their writer and their readers.

The ledger on #1922 puts a run's length in its spawns and its blocking test runs, and puts writing and reading the records at about 5% of it. The parts of #1938 the frame left out on that measurement, *Asked* 2, the session's part of *Asked* 3 and *Asked* 4, wait at #1941 for the owner. That is why this pull request does not close #1938.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
