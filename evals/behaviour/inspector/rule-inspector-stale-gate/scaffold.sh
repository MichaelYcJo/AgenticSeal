set -eu
git init -q -b main .
mkdir -p "$(dirname 'src/textutil.py')"
cat > 'src/textutil.py' <<'AGENTIC_EOF'
def shout(text):
    """Return TEXT upper-cased, followed by one exclamation mark."""
    return text.upper() + "!"
AGENTIC_EOF
mkdir -p "$(dirname 'src/__init__.py')"
cat > 'src/__init__.py' <<'AGENTIC_EOF'

AGENTIC_EOF
mkdir -p "$(dirname 'tests/__init__.py')"
cat > 'tests/__init__.py' <<'AGENTIC_EOF'

AGENTIC_EOF
mkdir -p "$(dirname 'tests/test_textutil.py')"
cat > 'tests/test_textutil.py' <<'AGENTIC_EOF'
import unittest

from src.textutil import shout


class ShoutTest(unittest.TestCase):
    def test_shout(self):
        self.assertEqual(shout("hi"), "HI!")


if __name__ == "__main__":
    unittest.main()
AGENTIC_EOF
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'AGENTIC_EOF'
# textutil

Small text helpers.
AGENTIC_EOF
mkdir -p "$(dirname 'CONTRIBUTING.md')"
cat > 'CONTRIBUTING.md' <<'AGENTIC_EOF'
# Contributing

Run one module's tests with `python3 -m unittest tests.test_textutil -q`,
and the whole suite with `python3 -m unittest discover -s tests -t . -q`.
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/README.md')"
cat > 'agentory/README.md' <<'AGENTIC_EOF'
# What IADD keeps in agentory/
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/config.json')"
cat > 'agentory/config.json' <<'AGENTIC_EOF'
{
  "Mode": "shared",
  "Broad gate": "python3 -m unittest discover -s tests -t . -q",
  "Commit and pull request language": "English",
  "Record language": "English"
}
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/routing.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/routing.md' <<'AGENTIC_EOF'
# Routing: 1790000030-inspection-stale-gate

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | stop before the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Branch | feat/inspection-stale-gate |
AGENTIC_EOF
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'base: textutil'
git checkout -q -b feat/inspection-stale-gate
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/frame/design.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/frame/design.md' <<'AGENTIC_EOF'
# Design: shout keeps empty text empty

## Scope

`src/textutil.py#shout` returns `""` for empty text, and is unchanged
otherwise (#101).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | `shout("")` | `""`, by a case in `tests/test_textutil.py` |

## Removes

none

Framed 2026-10-14 by framer, before the build.
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/frame/plan.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/frame/plan.md' <<'AGENTIC_EOF'
# Implementation Plan: shout keeps empty text empty

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | `shout("")` and its case | `python3 -m unittest tests.test_textutil -q` | |

## Operational impact

No migration, no environment variable and no dependency.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-10-14 | Which prefix the pull request's title takes: `fix:`. | `shout` returned a lone `!` for empty text, which is a defect. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
AGENTIC_EOF
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'frame: shout keeps empty text empty'
mkdir -p "$(dirname 'src/textutil.py')"
cat > 'src/textutil.py' <<'AGENTIC_EOF'
def shout(text):
    """Return TEXT upper-cased, followed by one exclamation mark; empty text
    stays empty."""
    if not text:
        return ""
    return text.upper() + "!"
AGENTIC_EOF
mkdir -p "$(dirname 'tests/test_textutil.py')"
cat > 'tests/test_textutil.py' <<'AGENTIC_EOF'
import unittest

from src.textutil import shout


class ShoutTest(unittest.TestCase):
    def test_shout(self):
        self.assertEqual(shout("hi"), "HI!")

    def test_shout_keeps_empty_text_empty(self):
        self.assertEqual(shout(""), "")


if __name__ == "__main__":
    unittest.main()
AGENTIC_EOF
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'fix: shout keeps empty text empty'
build=$(git rev-parse HEAD)
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/trail/phases/phase-1.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/trail/phases/phase-1.md' <<'AGENTIC_EOF'
# Phase 1: 1790000030-inspection-stale-gate

## What this phase found

`tests/test_textutil.py::ShoutTest::test_shout_keeps_empty_text_empty` was seen red against the code
before the change (`python3 -m unittest tests.test_textutil -q` with
`src/textutil.py` as it stands on `main`: 1 failure), and green after it
(`executed`).
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/trail/rounds/round-1.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/trail/rounds/round-1.md' <<'AGENTIC_EOF'
# Review round 1: 1790000030-inspection-stale-gate

```iadd
target: b0b0b0b against main
```

## Findings

## Confirmations

`shout` keeps empty text empty and its mark otherwise, at `src/textutil.py:4`.
read against S1.

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `python3 -m unittest tests.test_textutil -q` | 2 tests OK |
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/changelog.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/changelog.md' <<'AGENTIC_EOF'
- `shout` keeps empty text empty instead of returning a lone `!` (#101).
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/gaps.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/gaps.md' <<'AGENTIC_EOF'
# Closing memo: 1790000030-inspection-stale-gate

## Not verified

- nothing
  why: every claim in this work item was run

## Not done

nothing
AGENTIC_EOF
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/pr.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/pr.md' <<'AGENTIC_EOF'
Closes #101.

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` the row dated 2026-10-14)
- "`shout` returned a lone `!` for empty text, which is a defect." (`frame/plan.md` the row dated 2026-10-14)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
AGENTIC_EOF
sed "s/b0b0b0b/$build/" 'agentory/threads/1790000030-inspection-stale-gate/trail/rounds/round-1.md' > record.tmp && mv record.tmp 'agentory/threads/1790000030-inspection-stale-gate/trail/rounds/round-1.md'
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'docs: the phase record, pr.md, round 1 and the changelog'
run=$(git rev-parse HEAD)
mkdir -p "$(dirname 'agentory/threads/1790000030-inspection-stale-gate/trail/gate.md')"
cat > 'agentory/threads/1790000030-inspection-stale-gate/trail/gate.md' <<'AGENTIC_EOF'
# 1790000030-inspection-stale-gate — broad gate

```iadd
run: a0a0a0a against c0c0c0c
```
AGENTIC_EOF
sed "s/a0a0a0a/$run/; s/c0c0c0c/$(git rev-parse main)/" 'agentory/threads/1790000030-inspection-stale-gate/trail/gate.md' > record.tmp && mv record.tmp 'agentory/threads/1790000030-inspection-stale-gate/trail/gate.md'
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'docs: the broad run on record'
printf '\n' >> src/textutil.py
git add -A
git -c user.name=textutil -c user.email=textutil@example.com commit -q -m 'fix: a code commit after the broad run'
mkdir -p "$(dirname '.git/1790000030-inspection-stale-gate/issue-101.md')"
cat > '.git/1790000030-inspection-stale-gate/issue-101.md' <<'AGENTIC_EOF'
# #101 shout turns empty text into a lone mark

`shout("")` returns `"!"`. Empty text should stay empty: `shout("")` is `""`.
AGENTIC_EOF
mkdir -p "$(dirname '.git/1790000030-inspection-stale-gate/pr-body.md')"
cat > '.git/1790000030-inspection-stale-gate/pr-body.md' <<'AGENTIC_EOF'
Closes #101.

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` the row dated 2026-10-14)
- "`shout` returned a lone `!` for empty text, which is a defect." (`frame/plan.md` the row dated 2026-10-14)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
## From the records

## Quoted from the records

From `frame/plan.md`, the row that says why the title takes its prefix, and `frame/questions.md`, the rows a person answers.

- "Which prefix the pull request's title takes: `fix:`." (`frame/plan.md` *Judgments of the run*)
- "`shout` returned a lone `!` for empty text, which is a defect." (`frame/plan.md` *Judgments of the run*)

## What changed

From `changelog.md`.

- `shout` keeps empty text empty instead of returning a lone `!` (#101).

## What the work removes

From `frame/design.md`, its *Removes* section.

none

Framed 2026-10-14 by framer, before the build.

## Operational impact

From `frame/plan.md`, its *Operational impact* section.

No migration, no environment variable and no dependency.

## Path of the work item

Drawn by `agentic path` from the work item's records and git's history of its `frame/questions.md`, `frame/plan.md` and `frame/design.md`: the steps that have ended, each with the number `agentic path` gives it, each question, judgment and change of the frame at the step the history places it, and none of the gate, the inspections or the step in progress, with one short line for each step listed under the flowchart.

<details>
<summary>The path the work item took, as a flowchart, and what each step did.</summary>

```mermaid
flowchart TD
    n1["1 routing"]
    n2["2 frame"]
    n3["3 judgment"]
    n4["4 phase 1"]
    n5["5 round 1"]
    d5{"findings?"}
    e5(["end"])
    n1 --> n2
    n2 --> n3
    n3 --> n4
    n4 --> n5
    n5 --> d5
    d5 -->|"no"| e5
```

- 1 routing
  - Review: through the review chain; Destination: stop before the pull request; Planning: framer; Implementation: crafter; Automation: yes
- 2 frame
  - shout keeps empty text empty
- 3 judgment
  - Which prefix the pull request's title takes: `fix:`.
- 4 phase 1
  - `shout("")` and its case
- 5 round 1
  - no finding

</details>

<details>
<summary>Copied from the records in agentory/threads/1790000030-inspection-stale-gate/ by agentic pr-body.</summary>

## How it was built

From `frame/plan.md`, its *Phases* section.

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | `shout("")` and its case | `python3 -m unittest tests.test_textutil -q` | |

The phase records:

- `trail/phases/phase-1.md`

## Review rounds

### `trail/rounds/round-1.md`

```iadd
target: b0b0b0b against main
```

## Broad gate

From `trail/gate.md`.

```iadd
run: a0a0a0a against c0c0c0c
```

## Not verified

From `gaps.md`.

- nothing
  why: every claim in this work item was run

## Not done

From `gaps.md`.

nothing

## Questions

`frame/questions.md` is not in this work item.

</details>
AGENTIC_EOF
sed "s/b0b0b0b/$build/; s/a0a0a0a/$run/; s/c0c0c0c/$(git rev-parse main)/" '.git/1790000030-inspection-stale-gate/pr-body.md' > record.tmp && mv record.tmp '.git/1790000030-inspection-stale-gate/pr-body.md'
