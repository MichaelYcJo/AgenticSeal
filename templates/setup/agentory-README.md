# What IADD keeps in agentory/

This directory exists for AI sessions to hand work to each other. It is one
root laid out by lifetime: the rows that outlive a work item at the top, and
each work item whole under `agentory/threads/<work-item-id>/`, where it stays until
its release is settled. A work item's build writes the rules its
design's `## Rule changes` states into `docs/` in its own pull request. The settle
lists the sections the released work items' commits changed, the settling
session reads each against the released designs and the code and writes it
where it does not state their latest decision, and
`agentic settle --apply` removes each released directory whole whose record holds no
open row, whether or not it wrote a `frame/design.md`, and keeps one whose
version's published note, built from the fragments, does not carry its entry. A settle is not a work item and
opens no directory here.
`skills/settle/SKILL.md` is the procedure and `skills/settle/scripts/settle.py`
the command behind it. A work item's directory is safe to delete wholesale
**once its open rows have been moved out**, which *Export rules* below says
where to read: nothing that must survive is allowed to live only there.
`/agentic:config` shows each setting with its choices and changes it.

It lives at one of the places the opening paragraph of the plugin's
`skills/core/SKILL.md` names, and its presence there, with this file's first
line as it stands, is what opts the repository into the AICD
process. There is no config key. **Shared mode** keeps it in the tree and
commits it (gitignored files don't follow worktrees or other machines), so
every clone reads it and CI can check pull requests against it. **Local
mode** keeps the same root under the common git directory: every linked
worktree of the clone shares it, nothing under it is ever a commit
candidate, and no `.gitignore` line is needed. What local mode
gives up is CI, because the pull-request checks read committed files, and
any other machine, which starts empty.

**`agentic mode local` and `agentic mode shared` switch between the two.** Each
moves the root, stages the change and records the mode in `config.json`
beside this file, and leaves `.github/` alone; whoever ran the command
commits the change. Whether CI checks pull requests is a second answer:
`agentic pr-checks install` writes `.github/workflows/hygiene.yml` where this
root is in the tree, `agentic pr-checks remove` takes it out, and
`agentic pr-checks` says which is the case. `agentic mode` alone says where the root is and what that key claims,
and `agentic mode --check`, which the pull-request checks run, exits non-zero
when the two disagree. Nothing reads the key at runtime: the folder's
location is the only signal. The by-hand move asks git for both paths, so
the commands land the same from a subdirectory. From local to shared:
`mv "$(git rev-parse --git-common-dir)/agentory" "$(git rev-parse --show-toplevel)/agentory"`,
`git add "$(git rev-parse --show-toplevel)/agentory"` and a commit. From shared
to local: `git rm -r --cached "$(git rev-parse --show-toplevel)/agentory"`,
`mv "$(git rev-parse --show-toplevel)/agentory" "$(git rev-parse --git-common-dir)/agentory"`
and a commit of the removal.

**`agentic export` and `agentic import` are the way across between machines**, and
the only one there is: local mode's records reach no other clone by
themselves. `agentic export` zips this root alone; `agentic import` merges a zip
back and never overwrites a file, so a name already here keeps its bytes and
the incoming copy lands beside it as `<name>.incoming<ext>`. What sits
*beside* this root under the git directory is what must not travel: the
stamp's queue and refusal records, the throwaway opt-out, and
the last export's manifest at `agentic-last-export.json`. The export walks
this directory and nothing else, which is why the root has to be its own.

**The first line of this file is the marker.** `lib/optin.py#MARKER` holds
the same line, and `lib/optin.py#MARKERS` holds it and the line that names AICD in
its place, which every gate reads as it reads this one. Every gate passes over an
`agentory/` whose `README.md` opens with neither: such a directory is the
project's own, as a package named `agentory` has one. First setup that meets such a directory leaves it alone, and the
root goes under the git directory. The line is compared whole, with only its
line end taken off, so a space after it, a byte order mark before it or a
blank line above it makes it another line. The gates then read the root
under the git directory, where its `README.md` opens with a marker, and
read the repository as one that never opted in where none does. Leave the
line as it is.

**The throwaway opt-out is the file `.git/agentic-scratch`, and it cannot be
committed.** Where it exists, every gate reads the repository as one that
never opted in and says nothing. It is for a repository built to be thrown
away, such as a fixture made by hand to reproduce a gate decision. It lives
under the git directory because a marker committed in the tree would turn
the AICD process off in every clone.

## Export rules

`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows
before the broad run, and keep the records* states who moves the rows still open in a
work item's directory out of it, when, and where each one goes.

## Layout

```
agentory/
├── README.md            this file
├── config.json          what this repository says about itself, one key per
│                        item. `templates/setup/config.md` in the plugin
│                        documents every key and what an absent key means
├── parity.json          migration config, only where one is declared
├── pact.md              the pact, only in the repository that holds one
├── follow-up.md         schedulable items in a repository with no tracker
└── threads/<work-item-id>/  one work item, whole
    ├── routing.md         which way it was routed, written before the first edit
    ├── frame/design.md, frame/grounding.md, frame/plan.md, frame/questions.md
    ├── frame/keep-N.txt, frame/keep-N-paths.txt   the lines and paths
    │                      phase N's search is to print at that phase's close,
    │                      compared by diff
    ├── trail/phases/phase-N.md   what one build phase found
    ├── trail/rounds/round-N.md   target SHA, verdicts, paste-ready fixes, executed probes
    ├── trail/gate.md      the one broad run, at a SHA, against the base
    ├── changelog.md       this work item's entry in the next release's notes
    ├── gaps.md            the closing memo: what the diff cannot show
    ├── pr.md              the pull request body's first part, after
    │                      pr.<lang>.md where the two language keys differ;
    │                      written after the verdict, read by no inspection
    ├── pr.<lang>.md       the first part's opening in the commit language,
    │                      where the two language keys differ
    └── inspection.md      the inspector's verdict on the work, at a SHA
```

There is no task list here and no directory for one. `plan.md`'s Phases table
is where the work records how far it got, in a Status column whose closed value
is the commit that closed the phase: a past state someone can open, rather
than a tick anyone can type.

## What a record holds

**A record under `agentory/threads/` is written for the parties that read it,
in the form their definitions agree on, and holds no field, label, citation or
formatting that no later step acts on.** A person reads `docs/`, the pull
request body and the release note, and those are where what the records decided
is put into a form a person reads well. `pr.md`, each `pr.<lang>.md`,
`changelog.md` and `user-flow.md` are where that conversion is written, so
they keep the form a person reads; outside them, no part of a record under
`agentory/threads/` is written for a person. `skills/agent-contract/SKILL.md` rule 6
states the rule, and `docs/layout/the-record-layout.md` *Each file is
read in a context other than its writer's* lists each record's readers and the
part each acts on.
