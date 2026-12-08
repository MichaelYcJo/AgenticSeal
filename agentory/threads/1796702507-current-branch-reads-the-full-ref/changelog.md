### Fixed

- **The branch the checks match against a declaration is read by its own name where a tag shares it (#1886).** `lib/routing.py#current_branch` read the branch with `git rev-parse --abbrev-ref HEAD`, which prints `heads/<name>` where a tag has the branch's name, so the pull request's check, the release check and the broad gate's `BROAD GATE PASSED` and `BROAD GATE FAILED` lines read a name no declaration holds. It now reads the full ref of `HEAD` and strips `refs/heads/`, as `own_declarations` does, and a detached HEAD still reads as no branch. A case of each caller pins it.
