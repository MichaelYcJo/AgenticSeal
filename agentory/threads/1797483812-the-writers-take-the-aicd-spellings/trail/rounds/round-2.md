# Review round 2: 1797483812-the-writers-take-the-aicd-spellings

```aicd
target: 3ebf7de3, fixes 972d1176..3ebf7de3
```

This round verifies the fix pass of round 1. The range holds three commits: the orchestrator's correction row for `round-1#1` (5f40aff8), the fix (b68caf5e) and round 1's record with its close (3ebf7de3). It holds no merge of the base.

This round carried round 1's coordinates and did not establish them again: the four facts round 1 carried from the frame (`frame/design.md` G1, G6, G10 and G13), round 1's list of the seams of the build's diff, and its reading that every reader of the target takes both openers. It re-ran round 1's probe of the pinned reader and its search, and reached every verdict below at the target.

Two claims of the close differ from what this round found. Neither is a finding, because the close is a record no later step acts on. The close claims that `skills/implement/scripts/agentic.py:1731-1741` shows that `agentic pr-checks` reports the pin. Those lines are `follows_no_record`, and the report that names the pin is `skills/implement/scripts/agentic.py:2050-2054`, so the claim holds at that coordinate. The close also says the README took "a workflow that holds the step and is pinned to a release before v0.62.0", because a pin before the step's release holds no step. `templates/setup/hygiene.yml:24` still has round 1's words, "A workflow pinned to a release before v0.62.0 holds the step". That sentence is false for a pin before v0.50.0, the first release that holds the step (`git tag --contains 303a6c09`). The fix below covers that sentence too.

## Findings

### 1. `templates/setup/config.md` still says a workflow that follows the record needs nothing at an update, and a workflow pinned before v0.62.0 follows no record this release writes

```aicd
severity: should
kind: unforeseen defect
location: `templates/setup/config.md:828-835`, `templates/setup/config.md:891-900`, `templates/setup/hygiene.yml:24-31`
evidence: executed `python3 test_tmp_pinned_reader.py <clone> <old>` from the round's scratch directory, where `<old>` holds `git archive 76b971d2 lib skills/code-review/scripts`; executed `git grep -n -i -e 'follows the record' -e 'nothing else to move' -e 'needs no such act' -- templates docs skills README.md README.ko.md CONTRIBUTING.md`; executed `git grep -n "FIELDS.OPENER\|OPENERS" v0.50.0 -- skills/code-review/scripts/checks_release.py`; read `templates/setup/config.md:828-835`, `templates/setup/config.md:891-900`, `skills/config/SKILL.md:128-131`, `skills/implement/scripts/agentic.py:1411-1416`, `templates/setup/hygiene.yml:20-31`
reopens: round-1#1
```

Why the close does not hold: the fix repaired the four places round 1 named, and each now states the break. Round 1's search was a sample, and the same fact stands in other words in `templates/setup/config.md`, which the fix did not reach. That fact is "a workflow that holds the record step runs from the release the record names, so it needs nothing at an update". The fix pass re-ran round 1's search as it owed, and the search does not match these sentences. The defect therefore still stands, in another file.

Why it matters: `skills/config/SKILL.md:128-131` has `/agentic:config` point a person at `templates/setup/config.md` *File length* for the `File length` key, and its `Small change` bullet points at *Small change*. Two sentences there tell that person that a workflow which follows the record needs nothing:

- `templates/setup/config.md:828-835` says "A repository whose `.github/workflows/hygiene.yml` follows the record sets the key with nothing else to move", and its one exception is a workflow written before the step's release.
- `templates/setup/config.md:894-895` says "A workflow that follows the record runs the release that wrote the record, so it needs no such act."

`skills/implement/scripts/agentic.py:1411-1416` defines a workflow that follows the record as one whose text holds `checks_release.py`, and every workflow written from v0.50.0 holds it. The step in a workflow pinned from v0.50.0 to v0.61.1 keeps only a fence whose line is exactly the `iadd` opener (`v0.50.0:skills/code-review/scripts/checks_release.py:226`, and `76b971d2` at the same line). This round's probe wrote a run block with the target's `lib/fields.py#assemble` and read it with the 0.61.1 `checks_release.py#_plugin_line`. The reader returned "`trail/gate.md` holds no `iadd` block", which names no release. The 0.61.1 `chain_check.py#round_read` refused the target's round template as "no round block". So such a workflow runs its pin, and the pin refuses every round record of this release. Someone who sets either key and believes these sentences leaves that workflow as it is, and their next ready pull request fails.

`templates/setup/hygiene.yml:30-31` states the same fact ("a workflow that follows the record runs that release"). It is two lines below the exception the fix added, so a reader there meets the exception first. Line 24 is the universal the opening paragraph names. A person reads either line in an installed copy, which is pinned to v0.63.0 or later and holds both statements, so neither line alone misleads anyone. The fix covers both because they state the fact.

The search on the evidence line is a sample of the words that state the fact, and a sentence in other words escapes it. It printed the three places above and `skills/implement/scripts/agentic.py:1413`. That line is a code comment that defines the step's meaning, and only the next person to edit the code reads it, so the fix leaves it. Whether `agentic pr-checks` should name such a pin stays under `## Not judged`. Three records follow the fix, and the fix pass owes their lines too: the break item of `changelog.md` and the S15 row of `gaps.md` *Not verified* each list the texts that state the break, and so does the correction row of `frame/plan.md` dated 2026-12-17 that opens with `frame/design.md` *Scope* item 2. The correction row is the orchestrator's to extend.

```markdown
templates/setup/config.md, the paragraph opening "**A repository whose
`.github/workflows/hygiene.yml` follows the record sets", whole:

**A repository whose `.github/workflows/hygiene.yml` follows the record sets
the key with nothing else to move.** Its checks run from the release the gate
record of the pull request's work item names, the release that wrote the
key's lines. A workflow written before the release that carries that step
runs its pin whatever a record names. So does a workflow pinned to a release
before v0.62.0: its step reads only a run block opened with `iadd`, so it
follows no record this release writes
(`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request*). A check from an earlier release reads no limit and refuses a
`trail/gate.md` whose run block holds a `grew:` line, so either repository
runs `agentic pr-checks remove` and then `agentic pr-checks install` and
commits the file first, once.

templates/setup/config.md, in the paragraph opening "**A repository whose
`.github/workflows/hygiene.yml` follows no record and", the sentence
"A workflow that follows the record runs the release that wrote the record,
so it needs no such act." becomes:

A workflow that follows the record runs the release that wrote the record,
so it needs no such act. One pinned to a release before v0.62.0 holds the
step and still follows none of this release's records, whose blocks open
with `aicd` (`docs/checks/the-pull-request-check.md` *What the check reads
at the pull request*).

templates/setup/hygiene.yml, header line 24, "# A workflow pinned to a
release before v0.62.0 holds the step, but reads" becomes:

# A workflow that holds the step and is pinned to a release before v0.62.0
# reads

and its lines 30-31, "and a workflow that follows the record runs
# that release." become:

# release that carries the key, and a workflow that follows the record and
# is pinned to v0.62.0 or later runs that release.
```

```aicd
verdict: fixed c2c65975
answer: read the paste-ready fix as a claim against `skills/implement/scripts/agentic.py:1411-1416` and the frame, and applied it in my own words where it failed. Two changes: it says "a workflow pinned to a release before v0.62.0 holds the step", which is false of a pin before v0.50.0, so `templates/setup/config.md` says "whose step, where it has one, reads only a run block opened with `iadd`" and `templates/setup/hygiene.yml` line 24 now reads "A workflow that holds the step and is pinned to a release before v0.62.0"; and the second config sentence names the pin as the exception to "needs no such act" and cites `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*, with no copy of its words. The hygiene lines 30-31 take the fix's wording, "a workflow that follows the record and is pinned to v0.62.0 or later runs that release". The fix adds no unit and writes no count or universal. Commit c2c65975 only wraps two lines of the first fix commit 7385acd7 that the docs line-wrap case refused. `gaps.md`'s S15 row and `changelog.md`'s break item name the two sections of `templates/setup/config.md`, and `frame/keep-4.txt` is regenerated from the G15 search, whose diff against the file at c2c65975 prints nothing. Evidence search `git grep -n -i -e 'follows the record' -e 'nothing else to move' -e 'needs no such act' -- templates docs skills README.md README.ko.md CONTRIBUTING.md` after c2c65975 prints `skills/implement/scripts/agentic.py:1413`, a code comment that defines the step's meaning, which the finding leaves; `templates/setup/config.md:828-829`, the sentence now followed by the exception at 832-836; `templates/setup/config.md:898-899`, now followed by the pin's exception; and `templates/setup/hygiene.yml:30`, now qualified by the pin. The search is a sample of words, and a sentence in other words escapes it. Runs at c2c65975: `bin/test` over each test file `git grep -l -F` lists for `templates/setup/config.md` and `templates/setup/hygiene.yml`, with `tests/skills/test_checks_release.py`, the docs line-wrap case and the paste-check case, gave 2469 passed, 23 skipped; the `Fast checks` command exited 0. No mutation run: the fix changes a template's prose and comments and adds no behaviour. Round 1's fix and its close name the four places of that round, and this fix adds the two sections; the close block of round-1#1 stands as it was written.
location: `templates/setup/config.md:828-839`, `templates/setup/config.md:897-907`, `templates/setup/hygiene.yml:24-33`
```

## Confirmations

What matched: the fix keeps the change doing what the issue's step 2 asks. It moves no writer back, it leaves every link to `spec/iadd.md` where it was, and it states the break the move causes, as the issue's two-step order expects of a writer that moves. Read at `README.md:110-125`, `README.ko.md:114-128`, `docs/checks/the-pull-request-check.md:310-324` and `templates/setup/hygiene.yml:13-28`.

What matched: what worked before still works. The fix changes prose and comments only. No case of the tree pins the sentence it took out of `docs/checks/the-pull-request-check.md`, "the `aicd` fence and the `iadd` fence", or the README words it changed: `git grep -n -e 'fence and the' -e 'nothing you maintain' -e 'keeps both fences' -e '옮길 줄'` printed no line under `tests/` (executed). The new statements match the code. `v0.62.0:skills/code-review/scripts/checks_release.py:226` takes both of `lib/fields.py#OPENERS`, `76b971d2` at the same line takes the `iadd` opener alone, and `skills/implement/scripts/agentic.py:2050-2054` prints the pin the README says `agentic pr-checks` names (read). The probe below shows the refusal the four texts describe (executed).

What matched: the fix diff touches no seam. It wires in no call and removes, moves or narrows no case's assertion, so it owes no break, and this round ran none (read, the diff of 972d1176..3ebf7de3).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `agentic pr-checks` should name a workflow pinned to a release before v0.62.0, as `follows_no_record` names one with no record step. Carried from round 1; the fix made the README say the report names the pin, which it does | `skills/implement/scripts/agentic.py:1730-1741`, `skills/implement/scripts/agentic.py:2050-2054` | the orchestrator |
| Whether Owlery reads a spelling this release moves, the hook's header `IADD core from` or the routing trailer, in its own repository. Carried from round 1 | MichaelYcJo/owlery#1405 | the orchestrator |
| The broad gate over the target, the full suite and the repository-wide lint, labelled `unverified` by the build | `gaps.md` *Not verified* | the orchestrator |
| The cases on the platforms of `.github/workflows/test.yml` other than macOS | `.github/workflows/test.yml` | CI, read by the orchestrator |
| The behaviour suites with the changed graders, and their new baseline | `evals/behaviour/proofer/`, `evals/behaviour/inspector/` | the owner |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_pinned_reader.py <clone> <old>`, first run, where `<clone>` is this round's clone at the target and `<old>` the 0.61.1 tree from `git archive 76b971d2 lib skills/code-review/scripts` | the probe's own input was wrong: the target's `assemble` refused `plugin: v0.63.0`, since the value takes no `v`. Nothing was read |
| the same probe, its value corrected to `0.63.0` and run again | the target's `assemble` wrote a run block opened with `aicd`. The 0.61.1 `checks_release.py#_plugin_line` returned no version and "`trail/gate.md` holds no `iadd` block". The 0.61.1 `chain_check.py#round_read` over the target's `templates/records/sdd-round.md` returned the one error "no round block: since #1198 a round record's fields stand in `iadd` blocks" |
| `git grep -n -e 'nothing you maintain' -e 'nobody$' -e 'keeps what that$' -- README.md README.ko.md templates docs skills`, round 1's search | `README.md:112`, now ending in the exceptions; `docs/checks/the-pull-request-check.md:311`, followed by the fence exception; `templates/setup/hygiene.yml:19`, followed by both exceptions; and lines of other subjects |
| `git grep -n -i -e 'follows the record' -e 'nothing else to move' -e 'needs no such act' -- templates docs skills README.md README.ko.md CONTRIBUTING.md` | `skills/implement/scripts/agentic.py:1413`, `templates/setup/config.md:828`, `:829`, `:894`, `:895`, `templates/setup/hygiene.yml:30` |
