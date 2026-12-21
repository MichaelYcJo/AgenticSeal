---
name: legacy-parity
description: |
  Behavior-equivalence methodology for legacy migrations: a three-way judgment
  between policy, the original code and the new code, with the original's
  behavior preserved by default.
  Use when: a project declares a migration config (agentory/parity.json), porting or
  reviewing ported behavior, judging divergence from a legacy original.
---

# legacy-parity, the original is the fallback authority

Extends `implement` and `code-review` when the work is a migration, the same
behavior rebuilt on different technology, in a repository that declares
`agentory/parity.json`. Each agent below opens this file by its own
definition:

- the tracer, to find and trace the original, by *The migration config*,
  *What the original sends* and *The original's coordinates*;
- the framer, for the list *The original's coordinates* has its
  `frame/design.md` hold;
- the crafter, before it judges anything;
- the proofer, to compare the change with the original by *Parity review*
  and record it as *Recording the comparison* states;
- the inspector, to do the same under `straight to the PR`.

The session that orchestrates the work has no definition and opens the file
too: where `skills/implement/orchestration.md` *What the answer writes* sends
it to *Recording the comparison*, and to ask the user where no original
resolves (*The migration config*).

## Premise

**Preserve the original's behavior.** A migration is not a redesign: a safer
design or a more consistent API is never grounds to diverge. An original that
looks wrong is reported, and changing it is the planner's call.

## The migration config

A migrating repository declares itself in `agentory/parity.json`, written from
`templates/setup/parity.json`, which holds its keys, and commits it where the
root is `<repo>/agentory/`; in local mode nothing under the root is committed.
The file's presence is the declaration: it turns on the three-way judgment
below and lets the tracer fetch what the original does, and deleting it
makes the project greenfield again. A byte order mark an editor wrote at
its head reads, as it does in `config.json`.

`Original repo` and `Module` name the original and the path within it, or
`whole repo`. `Baseline commit` holds the SHA the original's coordinates
refer to and nothing else, and the parity arm of `chain_check.py` compares
each `original:` line with it. `Policy root` names the directory the
repository keeps its ratified policy in, such as `docs/`, or `none`.
`Coordinate-trust exceptions` lists the paths whose recorded coordinates need
re-verification before they can be trusted, each an object holding `Path`,
`Why it needs re-verification` and `Noticed`; empty is the normal state, and
an entry arrives when someone finds a coordinate that moved without anybody
noticing. `Scope notes` says what the migration does and does not cover
where the original repo alone does not show it, such as endpoints ported in a
later phase or behaviour left behind with the decision recorded under the
policy root.

A machine-local checkout path
never goes in it: it lives in `~/.claude/agentic/parity-paths.json`, one JSON
object from the origin remote URL to the checkout path, so worktrees and
second checkouts resolve to one entry.

The original resolves in this order: the recorded path, a sibling directory of
the current repository, then a check by `git remote -v` against the declared
original. Where none resolves, the session that orchestrates the work asks
the user and records the answer, and a reader that cannot ask, such as an
agent, returns `original not found` with what it tried. A comparison against
a guessed original proves nothing.
check: tests/text/test_review_axes.py

## Three-way judgment

Where policy, the original and the new code diverge:

| Situation | Follow |
|---|---|
| Policy explicitly covers the divergence, and it holds up | **Policy**. Grounds means a quotable sentence with its source; "the document probably said so" is not grounds |
| Policy silent | **The original**, exactly |
| Grounds exist but look wrong | Neither silently: the party that meets it records both texts side by side and names the question as one a person answers, the framer as a row of `frame/questions.md` and any other agent in its hand-back |

Inherit before raising a product decision: where policy is silent and the
original already does the thing, follow it and mark it decided, since only a
rule in neither place needs a planner.

## What the original sends

Where storage, query conditions and response assembly disagree inside the
original, its behavior is what it sends the client. Trace from the endpoint to
the finished response; a mid-layer condition that never changes the response
is reported as such and needs no reproduction. Read the original's history: a
later fix is its intent, and cloning the version before it preserves nothing.

## The original's coordinates

A work item's design cites the original's coordinates for the clauses in
scope. For each entry point the work ports, those coordinates are the
original's output surface, listed item by item in `frame/design.md`
`## The original's output surface`: each response field, each query axis (a
parameter or a filter the original accepts) and each error code the
original sends, or their equivalents for an original that is not a service.
Each item carries its coordinate at the baseline, read from the entry point
forward to what it sends (*What the original sends*). The framer writes the
list. Where the original does not resolve for the framer, that section
says `original not found` with what was tried, and no list stands in for
one.

A comparison starts at the original's entry point and opens the list's
coordinates there. An item the original sends and the list lacks is then met
by the walk, and it is a finding on the frame, located in `frame/design.md`
and, where the port lacks it too with no grounds for leaving it out, in the
port as well (*Parity review*).
The builder pins with a test each behaviour of the original that a
comparison settled. A suspect coordinate is opened
at the baseline: `git show <baseline>:<path>`.
check: tests/text/test_review_axes.py

## Replacement annotation

Every ported entry point states, where its API docs render (the handler
docstring, say), **what it replaces**: the original's method, path and
function. That line declares the default, the original's business logic, so a
divergence grounded in policy is listed right below it. A 1:N split names the
branch each new handler took, an N:1 merge lists every original, a partial
port states what it left behind, and an addition reads `none (new)` with its
grounding clause.

## Parity review

`code-review` runs as usual with one change of frame: stage 1 compares against
the original, from its entry point and through the coordinates the design
cites, and not only the written design, across the same comparison axes. A
verdict is one of four words, lowercase, at the start of its line, and no
other label is written:

```
differs     no grounds: align with the original
grounded    differs with grounds: quote them and confirm intent
equivalent  a different implementation, the same observable behavior
unread      the original or the policy was not found: never a pass
```

check: tests/text/test_the_record_is_written_in_words.py

The proofer's stage 1 walks the original's output surface item by item, from
the original's entry point forward to the port, and opens the design's list
at each item (*The original's coordinates*). It does not read from the port
back, which finds only what the port has. An item the original sends and the
port does not is `differs` by default, and `grounded` only where the grounds
quote a policy clause with its source for leaving it out, as *Three-way
judgment* asks of every divergence. An item the original sends that the
design's list and the port both lack is one finding, with the verdict an
item the port does not send takes. Its `location:` names `frame/design.md`,
and where the verdict is `differs`, the port's entry point beside it, since
that fix adds the item to both. Each item walked stands in the round
record, as a finding or as a line of its `## Confirmations` naming the item
and both coordinates. The next round opens the list and those lines
(`skills/code-review/SKILL.md` *Earlier rounds*), and re-derives the verdict,
not the enumeration. Under `straight to the PR` the inspector walks the
original's surface the same way, and its record stays the `original:` line
*Recording the comparison* gives it.
check: tests/text/test_review_axes.py

## Recording the comparison

The comparison is recorded in the tree, by the party that compared, once
coordinates were opened, behavior read and verdicts given; the tracer and
the crafter record none. Where the pull request changes a path outside `docs/`
and `agentory/`, the record is an `original:` line naming the migration config's
`Baseline commit`, and where it lands follows the routing answer:

| The declaration says | Who writes the `original:` line, and where |
|---|---|
| through the review chain | the proofer, in the round block of each round record |
| straight to the PR | the inspector, in the verdict block each of its runs appends to `inspection.md` |

The pull-request check reads that line (`docs/forms/the-round-record.md` *The
round record*). A proofer that could not resolve the original writes no line
and raises an `unread` finding, and an inspector that could not compare writes a
`withheld` verdict naming it (`agents/inspector.md`). A line for work nobody
compared turns
*nobody checked* into *someone checked and it was fine*.
check: tests/text/test_review_axes.py
