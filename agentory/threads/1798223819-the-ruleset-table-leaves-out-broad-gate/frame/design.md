# Design: the ruleset table names every required check (#2162)

The tree as read at `38cd6d826`.

## Scope

In:

1. **The table.** In `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, both rows of the table of the two rulesets give `lint`, `release`, `broad gate` as the required checks, in the order GitHub's settings give them.
2. **The checklist.** `docs/releasing/release-checklist.md` *Before starting* says that the rulesets hold the `lint`, `broad gate` and `release` jobs.
3. **A case** in `tests/text/test_a_declaring_repository_takes_no_broad_run.py` that reads both.
4. **`changelog.md`**, with one entry.

Out: the rulesets themselves, which already require the three checks, and the paragraph under the table, which already names them.

### Cases left out

The frame leaves out no case the issue's words cover.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 A person sets the rulesets up from the table | Given the table, when they copy the required checks of either row, then the three checks are there | the case of *Scope* item 3; the read of both rulesets in `gaps.md` |
| S2 A person starts a release from the checklist | Given its first box, when they read which checks the rulesets hold, then it names the three, so the look is for no check a ruleset requires | the same case |

## User flow

The work changes no flow a user follows.

## Data & interfaces

The work has no handover.

## Rule changes

The work changes no rule: the documents state the rule the rulesets already enforce.

## Statements of a rewritten fact

### R1 which checks the rulesets require

*Scope* items 1 and 2.

```
git grep -n -E '`lint`' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments' ':!agentory/releases'
git grep -n -i -E 'required (status )?checks?|ruleset' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch*, "**Both rulesets require the `lint` and `broad gate` jobs" | stands: it names the three |
| `docs/releasing/release-checklist.md` *Before starting*, "The rulesets hold the `lint` and `release` jobs there" | rewritten |
| `docs/releasing/release-checklist.md` *The release pull request*, "jobs it needs have ended, so a watch started earlier can end with `lint` and" | stands: it says what a watch started too early ends with |
| `.github/workflows/test.yml`, "key of `agentory/config.json` names, and the one the rulesets require" | stands: it says so of `broad gate` |
| `CONTRIBUTING.md`, "`Test runner` key names and the rulesets require" | stands: it says so of `broad gate` |

## Removes

- nothing

Framed 2026-12-26 by the session, before the build.
