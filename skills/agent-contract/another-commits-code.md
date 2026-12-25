# Running another commit's code

An agent, or the orchestrator, opens this file before its first run of another
commit's code, and before its first run of the repository's code in a clone,
whoever made the clone. Contract rule 22 holds what such a run never writes and
never uses.

**In the worktree you work in, while no other party works in it.** Run the
forms below in order, with `git -C <worktree> status --porcelain` before the
first and after the last. `<worktree>` is the worktree's absolute path,
`<scratch>` your scratch directory of contract rule 17, `<commit>` the commit
whose code runs, and `<paths>` the code the run needs at that commit, so a
new case's file stays at HEAD, or `:/` for the whole tree at the commit.

```
GIT_INDEX_FILE=<scratch>/index git -C <worktree> read-tree HEAD
GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=<commit> --staged --worktree -- <paths>
# the run
GIT_INDEX_FILE=<scratch>/index git -C <worktree> restore --source=HEAD --staged --worktree -- <paths>
```

The first status check prints nothing. Where it prints a line, commit
first, since the round trip loses an uncommitted edit. The restore from
HEAD and the last status check run whatever the run gave, a red case or a
failed command among them. After a stop between the two restores, the same
restore from HEAD with the same scratch index, then the status check, put
the worktree back. The worktree keeps the dependencies installed in it, and
the scratch index keeps the worktree's own index at HEAD, so a stop stages
nothing for your next commit. Without the scratch index the commit's code
stays staged, or a file HEAD deleted stays standing as untracked. The git
the run calls still reads HEAD and the worktree's own index, so where the
run's code calls git, as a listing of the tracked files, a status or a diff
does, git answers with HEAD's commit and entries and not with the commit's
files. A run whose code reads git takes the clone below.

**In a clone of your own.** Make it in your scratch directory with
`git clone --no-local`, or write one file there with
`git show <commit>:<path>`, and run the code there. A clone made from your
worktree reaches the worktree's dependencies by a copy, and a link is never
the way:

- Where the worktree holds the dependencies the run needs in directories git
  ignores there, copy each such directory into the clone with
  `cp -R <worktree>/<directory> <clone>/<directory>`, and install nothing.
  `<clone>` is the clone's absolute path and `<directory>` the directory's
  path from the worktree's top. This lists the ignored directories, and which
  of them hold dependencies is your judgment:
  `git -C <worktree> status --porcelain --ignored`
- Before the copy, read what the directory names with
  `find <worktree>/<directory> -type f -exec grep -l -I -F <worktree> {} +`,
  which lists each text file of the directory that names the worktree's path,
  the files git ignores among them. Read the lines of each listed file that
  name that path, to tell a path outside the directory, which the next item
  answers, from the directory's own path, which the item after it answers. A
  recursive `grep` over the directory is not that check: a shell's `grep` may
  skip what an ignore file names, and a directory can ignore itself, as a
  `.venv` does that its runner wrote a `.gitignore` into. `-I` leaves out
  binary files, such as the `.pyc` files that name the paths their sources
  were compiled at.
- Install in the clone in place of the copy, from the files the commit holds
  and as the repository's runner does, where any of these holds: the
  worktree holds no such directory; the check below exits non-zero,
  `<manifests>` being the files the dependencies are installed from, such as
  a requirements file or a lockfile; a listed file names a path of the
  worktree outside the directory, as an editable install's `.pth` file does,
  so the run would import the worktree's code and not the commit's; the
  repository's runner reaches the directory through a file that names the
  worktree's path, as a runner that sources an `activate` file or calls a
  console script of the directory does; or the copy exits non-zero.
  The check:
  `git -C <worktree> diff --quiet <commit> HEAD -- <manifests>`
- Where a listed file names the directory's own path in the worktree, as each
  console script and each `activate` file of a Python virtual environment
  does, a run through that file runs the worktree's environment, and an
  install through it writes into the worktree's directory. So the run reaches
  the copy only through the copy's interpreter, called by its absolute path
  in the clone, typed by you or called so by the repository's runner, and an
  install into the copy names that interpreter, with
  `uv pip install --python <interpreter>` or with
  `<interpreter> -m pip install`, `<interpreter>` being that path. Where the
  runner goes through such a file, install in the clone, as the item before
  says.
- A run in the clone that fails after a copy for a reason that is not the
  code's, such as a module it cannot find, is run again after an install in
  the clone, and its failure is not read as the code's result.
