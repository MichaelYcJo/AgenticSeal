### Fixed

- **A party that runs code in a clone of its own reaches the worktree's dependencies by a copy and installs nothing (#1883).** Contract rule 22 said a clone holds no installed dependency, so a proofer's round and an inspector's `seen red` re-run each built an environment in a clone of its own, 21 seconds for one module's first run in this repository against about a second with the copy. The rule now has the party copy each ignored directory of the worktree that holds the dependencies, with `cp -R <worktree>/<directory> <clone>/<directory>`, and install in the clone only where `git -C <worktree> diff --quiet <commit> HEAD -- <manifests>` exits non-zero, where the worktree holds no such directory, where the directory names the worktree's own code, or where the copy exits non-zero. A run that fails after a copy for a reason that is not the code's is run again after an install and is not read as the code's result. A link is never made: a run through it installs into the worktree's directory. The proofer's rule to make a `uv` venv in its clone now applies only where contract rule 22 copies no dependency directory.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-08 | Contract rule 22's paragraph on a clone states the copy of the worktree's dependency directories and the cases that fall back to an install; `agents/proofer.md` makes its own `uv` venv only where that rule copies none | every round and inspection that took a clone paid a build for dependencies the worktree already held | https://github.com/MichaelYcJo/AgenticSeal/issues/1883 |
