# Review round 1: 1797918243-a-record-edit-reports-stale-copies

```aicd
target: 28892de80 against release/next
```

This is the work item's first round, so no fact is carried from an earlier round. Every verdict below was reached at 28892de80 in a `git clone --no-local` of the branch. The range holds a merge of the release branch at b58d7278c. So the round reviewed the branch's own commits against b58d7278c and the merge's resolution, as `skills/code-review/merge-round.md` states. In the commands below, `<scratch>` is the round's scratch directory, and `<scratch>/clone` is the clone.

## Findings

### 1. After a replacement whose words still stand in another record, `agentic replace` says that no record holds them

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/scripts/record_replace.py:83-86`, `tests/skills/test_record_replace.py:141-148`, `agentory/threads/1797918243-a-record-edit-reports-stale-copies/frame/design.md:37`, `agentory/threads/1797918243-a-record-edit-reports-stale-copies/frame/design.md:60`
evidence: executed: `<scratch>/clone/.venv/bin/python <scratch>/test_tmp_round1.py`, its cases P2, P3 and P4, each running `<scratch>/clone/bin/agentic replace` on a fixture work item with stdin in the form of a quoted heredoc (the `## Probes` rows give each fixture); `git grep -n -E 'holds the words it replaced|no such record holds|says no record holds' -- .` at the target
```

Why it matters: when the look finds no place, the command prints `NONE`: "no record of the work item outside `trail/` and `inspection.md` holds the words it replaced". The look searched for less than that. It searched only for spans of six words or more, made from the changed words and the three words on each side of them in the edited record. It does not find a copy in other surrounding words (`lib/stale_copies.py:48`). The hook prints nothing when it finds no place. It makes no claim, so a miss stays a silence. The command turns the same miss into a statement that no copy is left. The orchestrator reads that line before it commits. It then stops looking for copies, which is the search contract rule 19 asks of it. The probe showed the line false three ways:

- P2: the old text `0.68.1` was replaced in `frame/design.md`. `frame/plan.md` still held `0.68.1` in another sentence, and the command said no record holds the words.
- P3: one word of a sentence was replaced, and the copy in `frame/plan.md` differed from it only by a comma after the span.
- P4: `frame/plan.md` held the whole old sentence word for word. The new text also stood earlier in the edited record. So the look took the words around the change from that earlier place, and the spans matched nothing. `frame/plan.md:15` chose that miss for the look, so the miss is no finding here. The line that calls it "no record holds" is.

Row A4 of `frame/design.md` states the line only for "a replacement whose words stand nowhere else". The code prints it whenever the look keeps no place, and the cases above are among those. H3 gave the line its words. So the frame told the build to print it, and H3 and A4 are rewritten with the fix. The case at `tests/skills/test_record_replace.py:141` compares stdout with the `NONE` constant. It follows any rewording, and it pins none of the wording's limits.

The search on the evidence line printed `skills/implement/scripts/record_replace.py:85`, A4 (`frame/design.md:37`), H3 (`frame/design.md:60`) and the `## Rule changes` row (`frame/design.md:66`). That row says the command names each place "by the look the `PostToolUse` hook's row reads with", which is what the look names, and the fix leaves it. A search on the line's words is a sample (contract rules 12 and 19), since a sentence that states the claim in other words escapes it. The snippet covers the constant, the case and the two frame rows. The fix pass owes the constant and the case. The orchestrator rewrites H3 and A4 in place, as `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* states.

```python
# skills/implement/scripts/record_replace.py
NONE = (
    "agentic replace: the look found no place in the records of the work item "
    "outside `trail/` and `inspection.md` that holds the replaced words with the "
    "words beside them; a copy in other words or beside other words is not "
    "looked for"
)

# tests/skills/test_record_replace.py, in place of
# test_accepts_and_says_no_record_holds_the_words
    def test_accepts_and_says_the_look_found_no_place(self, tmp_path, capsys):
        """A4: the line says what the look searched, and claims no more."""
        directory = item(tmp_path, {"frame/design.md": design_record(BEFORE)})
        code, out, err = run(
            capsys, directory / "frame" / "design.md", stdin_of(BEFORE, AFTER)
        )
        assert (code, err) == (0, "")
        assert out.split("\n")[1] == REPLACE.NONE, out
        assert "is not looked for" in REPLACE.NONE
        assert "no record" not in REPLACE.NONE
```

```text
frame/design.md, H3: "... or one line saying that the look found no place in the
records of the work item outside `trail/` and `inspection.md`, and that a copy in
other words or beside other words is not looked for."
frame/design.md, A4: "Given a replacement for which the look finds no place in the
work item's records outside `trail/` and `inspection.md`, when the command makes it,
then it exits 0 with H3's line saying the look found none and what it does not look
for."
```

```aicd
verdict: fixed 6968fa2f1
answer: `NONE` now says the look found no place that holds the replaced words with the words beside them, and that a copy in other words or beside other words is not looked for, as the paste-ready text and H3 as rewritten at 56942e3a2 have it; the script's docstring and `--help` text and `changelog.md` *Added* say the look's places, not each place. The case is renamed `test_accepts_and_says_the_look_found_no_place` and was red under `agentic red --from 56942e3a2` on the script; two mutants of the line were red, none survived. The evidence command still prints `frame/design.md` `## Rule changes`, which states what the look names, as the finding says, and `trail/phases/phase-2.md` line 26, which records the output of its own commit and is false of HEAD, where the line is the one above. `frame/design.md` H3 and A4 were rewritten by the orchestrator at 56942e3a2.
```

## Confirmations

What matched: apart from finding 1, the change does what the issue asks. `skills/implement/scripts/agentic.py:206-210` adds `replace` to the commands `agentic` runs. `skills/implement/scripts/record_replace.py:178-180` refuses an old text that does not stand at exactly one place, before anything is written. The command writes the record through `open_row.py#_replace` and then runs the hook's look, `lib/stale_copies.py#places`. Probe P1 ran the real path with a relative record path from the repository's top: it exited 0 and named `frame/plan.md` line 3 with its words. `skills/implement/decisions-after-the-frame.md:33-47` and `skills/code-review/pr-first-part.md:112-115` name the command. The hook's registration in `hooks/hooks.json` is not in the diff. The round's own list of the shipped sentences on a rewrite in place, `git grep -n -i -E 'rewrit[a-z]* [^.]{0,80}in place|in place[^.]{0,40}rewrit' -- agents skills docs templates CONTRIBUTING.md` (27 lines), finds no sentence that names a tool for the orchestrator's rewrite, apart from the one rewritten. The others cite that paragraph or name no tool, and `skills/implement/fold-and-reframe.md:37` is the framer's, which *Scope* *Out* keeps.

What matched: the hook works as it did before. The bodies of `_widened`, `_spans`, `_records` and `_read` moved into `lib/stale_copies.py` unchanged. `_places` moved as `_holding` and `_context` moved as `context`, and `hooks/edit-leaves-copies.py:56-62` builds the same opening line it built before. The link guard that stood in the hook's `main` is `lib/stale_copies.py#_linked` with the same paths checked, called from `read_as` before any record is opened. `read_as` returns None in each case where the old `_located` and guard returned None, a path whose part under the work item is empty among them.

What matched: the tests protect the seams the diff touches. Each of the four breaks in `## Probes` failed cases on the side of the seam it broke: the hook's call into `located`, the link guard in `read_as`, the command's call into `places`, and the check, before the write, that every record reads.

What matched: the merge's resolution of `tests/text/test_the_rules_have_one_owner.py` keeps both sides. `git show --cc 28892de80 -- tests/text/test_the_rules_have_one_owner.py` printed no hunk. `git diff b58d7278c 28892de80` of the file holds only the branch's three hunks, and `git diff 5aa3b94af 28892de80` of it holds only #2117's rename of the fix pass's case. In the merged tree, `git grep -n 'edit-leaves-copies'`, `git grep -n -i 'with `Edit`'` and `git grep -n 'agentic replace'` print nothing in the merged-in text that the branch's sentences contradict.

## Nits

| What differs | Location |
|---|---|
| Item 1 says the hook keeps "its guards", while the link guard that stood in the hook's `main` now stands in `lib/stale_copies.py#_linked`, where H1 places it | `agentory/threads/1797918243-a-record-edit-reports-stale-copies/frame/design.md` *Scope* |
| The `### Added` entry says the command "lists each place in the work item's records that still holds the words"; it lists the places the look finds, and a copy in other words is not among them (finding 1) | `agentory/threads/1797918243-a-record-edit-reports-stale-copies/changelog.md` *Added* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck), which `gaps.md` rows 1 and 3 leave open with honest labels. The round ran only the three modules of its breaks, and `ruff` was not on the clone's path | `agentory/threads/1797918243-a-record-edit-reports-stale-copies/gaps.md` *Not verified* | the orchestrator, at its broad run |
| The Windows legs of the hook's cases, of `tests/lib/test_stale_copies.py` and of `tests/skills/test_record_replace.py`, row A9's line-end case among them | `agentory/threads/1797918243-a-record-edit-reports-stale-copies/gaps.md` *Not verified* rows 2 and 4 | the pull request checks, `.github/workflows/test.yml` |
| The issue's *Done when* 2, the reading over the next milestone | `agentory/threads/1797918243-a-record-edit-reports-stale-copies/gaps.md` *Not verified* row 5 | the repository owner, as a later act |

## Probes

The probe file ran once, `<scratch>/clone/.venv/bin/python <scratch>/test_tmp_round1.py`. Each case built a repository under `<scratch>/fixtures/` whose `agentory/README.md` opens with the marker. Each ran `<scratch>/clone/bin/agentic replace <record>` with stdin `<old>\n<<< with >>>\n<new>\n`, as a quoted heredoc hands it. P5 is not raised as a finding. Nobody types `INSPECTION.md` in good faith, and the caller is the orchestrator, whose shell can write that file anyway, so the refusal guards no trust boundary.

| Command | Result |
|---|---|
| P1: `frame/design.md` and `frame/plan.md` each hold "The quote check refuses a line of pr.md whose words no longer stand in the file it names."; record `agentory/threads/<id>/frame/design.md`, relative, run from the repository's top; old `no longer stand`, new `do not stand` | exit 0; named `frame/plan.md` line 3 with "pr.md whose words no longer stand in the" |
| P2: design "The release carries version 0.68.1 in plugin.json once the move lands.", plan "- plugin.json moves to 0.68.1 in this item's commit."; old `0.68.1`, new `0.69.0` | exit 0; printed the `NONE` line, and `frame/plan.md` still held `0.68.1` |
| P3: design "The command refuses an empty old text.", plan "- The command refuses an empty old text, and exits 1."; old `empty`, new `blank` | exit 0; printed the `NONE` line |
| P4: design holds "The hook stays for Edit calls of the orchestrator." and then S, plan holds S, where S is "The look names each place in the records that still holds the words the edit replaced."; old `The look names each place in the records`, new `The hook stays for Edit` | exit 0; printed the `NONE` line while `frame/plan.md` held S word for word |
| P5: records `INSPECTION.md` (old `cleared`, new `withheld`) and `Trail/rounds/round-1.md` (old `some words`, new `other words`) on this machine's case-insensitive file system | both exit 0; the item's `inspection.md` then read "Verdict: withheld at abc", and the round record was rewritten. `read_as` compares `trail` and `inspection.md` case by case |
| P6: design `# Design\r\n\r\nfirst line\nsecond line\r\n`; old `first line\nsecond line`, new `one line` | exit 1, "the old text stands at 0 places", nothing written, as *Scope* *Out* states for mixed line ends |
| Break B1: `located = stale_copies.located(path)` made `located = None` in `hooks/edit-leaves-copies.py`, then `bin/test tests/hooks/test_edit_leaves_copies.py tests/lib/test_stale_copies.py tests/skills/test_record_replace.py -q -p no:xdist` | 12 failed (11 of the hook's `Test_main`, and `test_accepts_and_names_the_places_the_hook_names`), 54 passed |
| Break B2: the `_linked(item, inner)` test in `lib/stale_copies.py#read_as` made `False`, the same command | 4 failed: the hook's three link cases and `test_refuses_a_path_through_a_link`; 62 passed |
| Break B3: `holding = LOOK.places(item, rel, old, new)` made `holding = []` in `record_replace.py`, the same command | 3 failed: `test_accepts_one_place_writes_it_and_names_the_copy_left`, `test_accepts_and_names_the_places_the_hook_names`, `test_accepts_and_counts_the_places_over_the_limit` |
| Break B4: `for other in LOOK.records(item):` made `for other in []:` in `record_replace.py`, then `bin/test tests/skills/test_record_replace.py tests/lib/test_stale_copies.py -q -p no:xdist` | 1 failed, `test_refuses_a_record_that_is_not_utf8[frame/plan.md]`; each break restored, and `git status --porcelain` printed nothing |
| `bin/agentic rules --check`, for row A15 | exit 0, "all 237 check lines in 81 rule files hold" |
