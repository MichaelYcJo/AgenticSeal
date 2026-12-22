# Review round 1: 1797918242-a-long-crafter-hands-over-at-a-commit

```aicd
target: f67998acf against release/next
```

The diff is read against the merge base 23f3c6bc7, from which the branch was cut. In the commands below, `<transcripts>` is the directory of this repository's session transcripts that the document's own command line names, `<scratch>` is this round's scratch directory, and `<items>` is the six work items' directory names that the document's command line lists.

## Findings

### 1. The probe counts a commit in a probe repository, a `git grep` for the word, and prose as the crafter's commit, so the median start and the next-commit figures move

```aicd
severity: should
kind: unforeseen defect
location: `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py:89-93`, `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py`, `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md:22-30`, `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md:44-69`, `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md:76-82`, `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md:138-146`, `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/changelog.md:3`
evidence: executed `python3 -I <scratch>/test_tmp_commits.py <transcripts> 1797893000 <items>`, `python3 -I <scratch>/test_tmp_strict.py <transcripts> 1797893000 <items>`, `git grep -n -E '2\.61|0\.30 M|3\.2 %|2\.1 %|139,166|808,086|268,239|Three crafters|three crafters|5\.50 M|0\.20 M|peaks at 225' -- docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/`
```

Why it matters: the owner answers Q1 of `frame/questions.md` from these figures, and the issue's comment and the release note carry them. `_is_commit` (`probe.py:89-93`) takes a call as a commit wherever a Bash command holds the word `git` and, later on the same stretch without `|`, `;`, `&` or a newline, the word `commit`. The round listed every call it matches for the eight crafters. Seven crafters' matches are all real commits in their worktrees. Crafter aad58b1a (#2101) has thirteen matches, and seven of them are no commit of the work:

- call 13 and call 46 commit in a probe repository the same command made with `git init -q test_tmp_amb` and `git init` of `test_tmp_hex`;
- call 16, 39, 47 and 55 match prose in a command's text, such as "git reads as no commit or as more than one";
- call 53 matches a `git grep` whose pattern holds the word.

So the probe reads aad58b1a's first commit at call 13 and not at call 20. Its `Write` at call 15 then falls after the "first commit", and it is left out of the starts. Its hand-back at 250,000 falls at call 53, which is a `git grep`. With the stricter reading of `test_tmp_strict.py` (a `git commit` or `git -C <path> commit` that runs as a command, in a command that runs no `git init`), the figures become these, against what the document states:

| Figure | Document | Stricter reading |
|---|---|---|
| Starts taken, item 2 | 3, median 139,166 / 808,086 / 268,239 | 4, median 136,629 / 958,378 / 297,682 |
| Next commit, median start, 225 k | +2.78 M, -0.47 M | +2.23 M, -0.58 M |
| Next commit, median start, 250 k | +2.61 M, -0.30 M, three crafters | +2.82 M, -0.12 M, two crafters |
| Next commit, lowest start, 250 k | +4.68 M, +0.04 M | +4.83 M, +0.20 M |
| Two calls after the notice, median start, 250 k | +5.50 M, -0.20 M | +5.09 M, -0.30 M |

Not every figure moves: E1, E3, E4 and the first table stand. Item 6 says the saving "peaks at 225,000", and item 9 says it peaks there "under both hand-back points". Under the stricter reading the saving at the next commit peaks at 250,000. Item 9's ground for the threshold changes with it, though 250,000 still has the smallest priced loss of that column. No case in the test file holds the defect: every `COMMIT` step the cases write is a real `git -C repo commit`.

The `git grep` above prints the statements of these figures: the document's lines 26-27, 45-49, 52-55, 62, 68, 79-80 and 143-145, and `changelog.md:3`. A search on figures is a sample, so the fix pass reads items 2, 5, 6, 7 and 9 and both tables whole after its re-run. The same search prints `frame/design.md:7`, `:17`, `:21`, `:22`, `:24` and `:37`, `frame/plan.md:7` and `frame/questions.md:12`, which the orchestrator rewrites by `skills/implement/decisions-after-the-frame.md`. The comment on #2114 that holds the table is the orchestrator's to correct. `frame/grounding.md` R1 records the framer's dated run and stays as it is.

The fix replaces how `_is_commit` decides. The replaced regex handles `git commit`, `git -C <path> commit`, and `git` with any option before `commit`, such as `git -c key=value commit`. The snippet keeps all three forms. It refuses a `commit` that is an argument of another subcommand, a `commit` in prose that does not follow `git` and its options directly, and a commit in a repository the same command inits. Prose that does hold `git commit`, and a probe repository entered by a separate command without `git init` in it, still read as a commit. The class closes only where the commit's repository is the worktree the spawn prompt names, and the fix pass owes that limit either as code or as a sentence of *What it did not establish*. This round's listing found no such case in the eight crafters.

```python
COMMIT = re.compile(r"(?:^|[\s;&|(])git(?:\s+(?:-[Cc]\s+\S+|--\S+))*\s+commit\b")


def _is_commit(c):
    """A call whose Bash command runs `git commit`, in a repository the same
    command did not make with `git init`, as a probe's repository is made."""
    return any(
        n == "Bash"
        and COMMIT.search(i.get("command", ""))
        and "git init" not in i.get("command", "")
        for n, i in c["tools"]
    )
```

The case below goes in `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py` under `Test_main`. Against the tree it prints `| 250 | 1 (1) | [2] |`:

```python
    def test_refuses_a_probe_repository_and_a_grep_as_a_commit(self, tmp_path):
        """M3: a commit in a repository the same command inits, and a
        `git grep` for the word, are no hand-back point past the threshold."""
        probe_repo = ("Bash", {"command": "git init -q r && cd r && git commit -q --allow-empty -m a"})
        grep = ("Bash", {"command": "git grep -n 'commit' -- docs"})
        root = _crafter(tmp_path, 50, (60, EDIT), 260, (270, probe_repo), (275, grep), 280)
        done = _run(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 0 (0) | [] |")
```

```aicd
verdict: fixed 1055f596f
answer: `_is_commit` now takes `git commit` behind `-C`, `-c`, `--git-dir`, `--work-tree` and other options, quoted option values included, after a start, space, `;`, `&`, `|`, `(` or `/`, in a command that runs no `git init` with the same options; written inline in the function body, not as the paste's module-level `COMMIT`, which would be a unit the frame does not name. The replaced regex handled: plain, `-c`, `-C` with a quoted path, `--no-pager`, `--git-dir`, a path to `git` and `&&` chains, each kept and held by `test_accepts_each_form_of_a_commit_as_the_hand_back_point` (seen red against the replaced line for `--git-dir`, and against breaks of the new line otherwise); dropped as no commit of the work: `commit` as an argument of another subcommand (`git grep`), `commit-tree`, prose and a quoted `git commit` (the quote also drops `sh -c "git commit"` and a backtick substitution), and a command that runs `git init`, held by `test_refuses_a_probe_repository_and_a_grep_as_a_commit`. A repository entered without `git init` still counts: two calls of one crafter (a7a7f19e, calls 23 and 24) commit in a scratch clone, so the round's listing that found none missed them; the document states this under *What it did not establish*. The nine-figure re-run and the matches of the eight crafters were read. Mutants: the prefix break survived before the quoted-grep case was added and is red with it; the other breaks of the new lines were red. The evidence `git grep` run again after the fixes prints, in the document, new figures only (the notice column's 0.30 M and 2.1 %, the 275 row), and the frame, grounding and plan lines that the orchestrator rewrites or that record the framer's dated run; `changelog.md` prints none.
```

### 2. The hand-back at the next commit falls at the call that gives the notice, where M3 and S3 have it fall only at a later call

```aicd
severity: must
kind: promise not shown
location: `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py:166-173`, `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py:149-158`, `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays.md:109-113`
evidence: executed `python3 -I <scratch>/test_tmp_commits.py <transcripts> 1797893000 <items>`; read `docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py:166-173`, `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py:149-158`
```

Why it matters: row S3 of `frame/design.md` promises that the hand-back falls where M3 says. M3, and the document's *Method* at line 111, say the hand-back falls at "the first later call that holds a `git commit`" after the call that gives the notice. That is also when the issue's mechanism could act. The hook reads the usage after a call's tool runs, so a commit in the call that crosses the threshold is made before the crafter can see any notice. In `_simulate`, `noticed = i` and `due = ... _is_commit(c)` are computed for the same `i` (`probe.py:168-172`). A call that crosses the threshold and holds a commit therefore hands back at once.

The case `test_refuses_to_keep_the_shed_context_past_a_compaction` pins this. Its step `(260, COMMIT)` is both the notice and the hand-back, and its `+0.15 M` holds only because of it. Part C of `test_tmp_commits.py` reran the probe with the hand-back at a later call only, and `_is_commit` left as the tree has it. At 250,000 on the median start, the next-commit saving reads +1.90 M and -0.37 M priced, not +2.61 M and -0.30 M. On the lowest start it reads +3.67 M and -0.06 M, not +4.68 M and +0.04 M, so the one cell of that column that showed a priced gain at the threshold turns into a loss. At 200,000 it reads 6 handovers, not 7. The two-calls-after-the-notice tables do not change.

The figures the fix moves are the statements finding 1 lists, and its `git grep` lists them. Neither run of this round combined the two fixes. The fix pass reruns the probe once with both and rewrites the document's items 2 and 5 to 9 and both tables from that run. The orchestrator rewrites the frame's E statements and Q1, and the issue's comment, from the same output.

```python
            due = noticed is not None and (
                (i > noticed and _is_commit(c)) if at_commit else i >= noticed + GRACE
            )
```

In the test file, the case that pins the same-call hand-back moves its commit to a later call. Its saving is then 210,000 shed less the 50,000 start:

```python
    def test_refuses_to_keep_the_shed_context_past_a_compaction(self, tmp_path):
        """S3: one handover sheds 210k; after the run's own compaction the
        simulated crafter holds the run's context again, so only the calls
        before it save."""
        root = _crafter(
            tmp_path, 50, (60, EDIT), 260, (270, COMMIT), 280, COMPACTION, 100, 110
        )
        done = _run(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert "| +0.16 M " in _row(done.stdout, "F4", 250)

    def test_refuses_a_commit_in_the_call_that_gives_the_notice(self, tmp_path):
        """M3: the call that first passes the threshold commits, and no later
        call does, so no hand-back falls."""
        root = _crafter(tmp_path, 50, (60, EDIT), (260, COMMIT), 270, 280)
        done = _run(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 0 (0) | [] |")
```

```aicd
verdict: fixed 1055f596f
answer: the next-commit hand-back falls only where `i > noticed`, as M3 and S3 state; the two-calls-after tables keep their rule. `test_refuses_a_commit_in_the_call_that_gives_the_notice` holds it (red with the guard removed), and the compaction case's commit moved to a later call. The probe ran once with both fixes and the document's items 2, 5, 6, 7, 9, both tables, *Method*, *What it did not establish* and `changelog.md` were rewritten from that output.
```

## Confirmations

What matched: the issue's *Done when* 1 is met at the target. The comment on #2114 that `gh issue view 2114 --comments` printed holds the threshold of 250,000 tokens and the measure, read against the document. Finding 1 and finding 2 move some of its figures.

What matched: what worked before still works. `git diff --name-status 23f3c6bc7 f67998acf` lists only added files: the work item's records, the document, `probe.py` and its test file. No existing file changes, and `bin/agentic layout --pairs` names no pair in the new test file.

What matched: the diff touches no seam. The probe imports nothing of the tree, and the test file reaches it only through its command line, so no break was owed.

What matched: the probe reproduces the document at the target. The probe run as the document's *Method* gives, over `<transcripts>` with the oldest mtime 1797893000, ended 0 and printed every figure of items 1 to 9 and both tables as the document states them.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the issue's *Done when* 2 may go unbuilt. The issue asks for the hook, the hand-back's list and the orchestrator's step, and the frame ends the work at the measure by Q1's default, whose priced-loss figures findings 1 and 2 move | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/frame/questions.md` Q1 | the owner, through the orchestrator |
| The full suite, the repository-wide lint and the typecheck over the branch, `unverified` | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/gaps.md` *Not verified* | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py <transcripts> 1797893000 <items>`, in the clone at f67998acf | exit 0. 25 agents, 1,797 calls, 290,127,361 context summed; every table and figure the document states, printed as it states them |
| `python3 -I <scratch>/test_tmp_commits.py <transcripts> 1797893000 <items>` | exit 0. Part A: every `_is_commit` match of the eight crafters, with aad58b1a's calls 13 and 46 in a repository the command inits. Part B: with those two refused, 4 starts and F4 at 250 reads +2.27 M, -0.38 M. Part C: with the hand-back at a later call only, F4 at 250 reads +1.90 M, -0.37 M and F5 at 250 reads +3.67 M, -0.06 M |
| `python3 -I <scratch>/test_tmp_strict.py <transcripts> 1797893000 <items>` | exit 0. aad58b1a's first commit at call 20; 4 starts; F4 at 250 reads 2 (2), +2.82 M, -0.12 M; F6 at 250 reads +5.09 M, -0.30 M |
| a listing, in the clone, of each `hook_additional_context` line that names `hooks/edit-leaves-copies.py` in the agentic framers' transcripts under `<transcripts>` since mtime 1797800000 | framer a0161393 two lines under 2.1.353 and framer a534c304 one under 2.1.354 at the measure's time, as item 10 states. Later framers, a proofer and a crafter of this release's run hold more |

The round reached stage 1 before it opened the records, and carried no fact from an earlier round, since this is the first. The spawn prompt said `trail/phases/phase-1.md` names the transcript directory and the mtime. The record names the mtime 1797893000 and names no directory. The round took `<transcripts>` from the document's *Method*. Item 10 of the document rests on a read outside the probe, over the wider mtime 1797800000 of `frame/grounding.md` R4. The document's *Method* does not give that read, so a reader who reruns item 10 with the stated window finds one notice in one framer. The fact holds, and no reader acting on it would build wrongly, so this is no finding. The phase record's mutation claim, nine mutants and none surviving, holds as a claim. Finding 2's case shows that the claimed mutant of "the commit as the hand-back point" was killed by a case that pins the same-call hand-back.
