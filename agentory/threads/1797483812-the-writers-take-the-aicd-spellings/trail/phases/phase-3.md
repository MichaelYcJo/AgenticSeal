# Phase 3: 1797483812-the-writers-take-the-aicd-spellings

## What this phase found

The frame holds against the tree as phase 3 reads it. G6 (`lib/optin.py` is the one reader of the root's marker, and setup is its one writer) and H4 stand as written, and the passage the first unsettled design added to `docs/layout/one-root-by-lifetime.md` *The opt-in signal is the root itself* (the `OWLERY_CHAIN` paragraph) stays as it stands. Question Q1 stands on its default, **Read both, write IADD**.

**What the build wrote.** `lib/optin.py#MARKER` stays the line first setup writes, and `lib/optin.py#MARKERS` is the tuple of the lines a root's `README.md` may open with: `MARKER` and the line `# What AICD keeps in agentory/`. `_opens_with_marker` compares the first line, its line end taken off, with `in MARKERS`, so the whole-line comparison of S10 is the comparison S9 had. The read's bound is the longest marker's length plus two, which is the old bound since the two lines have one length. The texts that state the reader were rewritten: the opening paragraph of `skills/core/SKILL.md`, `skills/implement/SKILL.md` *Document layout*, the marker's paragraph of `templates/setup/agentory-README.md` and its copy `agentory/README.md` (the two files stay byte-identical), and `docs/layout/one-root-by-lifetime.md` with its `.ko.md` edition. The template's first line and `tests/conftest.py#ROOT_MARKER` are unchanged, so first setup writes the IADD line (S9).

**The core's words, and the cap's count after them (the `left to the build` row of `frame/plan.md` *Alternatives considered* on the core's opening paragraph).** The hook's output is 9,994 characters at a plugin root of `lib/core.py#ROOT_ROOM` characters, 6 under `lib/core.py#CAP`, before and after, counted as `frame/design.md` G5 counts it. Two sentences changed, and each is quoted as it now stands.

- "The first of them that is a directory whose `README.md` opens with a marker of `lib/optin.py#MARKERS` is the root." It read "opens with the marker `lib/optin.py#MARKER`", and `MARKERS` is the constant the reader compares with.
- "...says an `agentory/` is the project's own or that its `README.md` does not open with a marker: that is the directory named `agentory`." It read "with the marker", which with two markers names one of them.

The two edits together add no character to the output, so the 5 characters G5 allows *Scope* items 5 and 7 together are all left for phase 4.

**Departure: a statement HEAD contradicted, in a test phase 1 left.** `tests/skills/test_broad_gate.py` pinned the record the broad gate writes as a block opening with three backticks and `iadd` in four cases. Phase 1 made the gate write `aicd`, and the file was outside the files phase 1's search listed, so four cases failed at `7c159e3d` and again in this phase's run of the files that name a path it changed. The four pins now read `aicd`, in a commit of their own. The reader is the proofer at the round.

**Left to the build, the places outside the policy root.** No test's name, docstring or comment under `tests/` named the marker's reader in words that this phase's change made false. `tests/lib/test_optin.py` keeps its cases on `MARKER`, which is the line setup writes. The keep file `frame/keep-4.txt` is unchanged: the lines this phase wrote hold no `iadd`, and the content search of `frame/design.md` G15 prints no `>` line after the phase. The reader is the proofer at the round.

**Cases written, and which of them are red against the old code.** `tests/lib/test_optin.py` holds, for S8, a case that `MARKERS` holds exactly the two lines and that a README opening with either, in LF, CRLF and no line end, is marked; a case that `home_at` finds a root opening with the AICD line at the shared and at the local place; and a case for each text that states the reader, that it cites `MARKERS`. For S10 it holds a case that seven lines near the AICD line (lower case, mixed case, on line two, longer, a space after, a byte order mark before, no slash) are no marker. For S9 it holds a case that the template's first line is the IADD line and `MARKER` is that line. `tests/hooks/test_core_start.py` holds a case that the hook prints the core for a root opening with the AICD line, and one that it prints nothing for the lower-case line and the line after a byte order mark. The cases that accept the AICD line, the hook's accepting case and the cases on the texts are red at `4a14bf82`. The S10 refusals and the S9 case pass against the old code, which refuses every such line and writes the IADD line, so each was shown red with only its guard broken (the mutation claims below).

**Seen red.** Each command ran in this worktree and put the paths back from HEAD.

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/lib/test_optin.py -q -p no:cacheprovider -k 'either_marker or near_the_aicd_marker or opening_with_the_aicd_marker'" lib/optin.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 46a0ed9e; 0 of 1 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 8.0s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/lib/test_optin.py -q -p no:cacheprovider -k 'cites_the_markers'" skills/core/SKILL.md skills/implement/SKILL.md templates/setup/agentory-README.md agentory/README.md docs/layout
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 46a0ed9e; 0 of 5 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 2.8s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/hooks/test_core_start.py -q -p no:cacheprovider -k 'aicd_marker'" lib/optin.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 1fd88413; 0 of 1 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 3.1s)
```

**Mutation.** The unit this phase adds behaviour to is `lib/optin.py#MARKERS` with the comparison that reads it, and its seams are the writer to the reader (the template's first line against `MARKER`) and the reader to the hook. The first call broke the comparison to a case-folded one, to a whitespace and byte-order-mark stripped one, then `MARKERS` to its first line alone, the AICD line's last slash, the read's bound, and the order of `MARKERS` with a stray entry, under the cases of `tests/lib/test_optin.py`, which fail on the S10 refusals and on the accepting cases. The second broke the template's first line to the AICD line, which `test_the_template_opens_with_the_iadd_line_that_a_release_before_this_one_reads` and the existing `test_the_template_opens_with_the_marker` fail on. The third broke the comparison to `== MARKER` and to a case-folded one under `tests/hooks/test_core_start.py`, the seam to the hook. No mutant survived.

```
bin/agentic mutate lib/optin.py --replace '.rstrip("\r") in MARKERS' '.rstrip("\r").lower() in [m.lower() for m in MARKERS]' --replace '.rstrip("\r") in MARKERS' '.strip().lstrip("\ufeff").strip() in MARKERS' --replace 'MARKERS = (MARKER, "# What AICD keeps in agentory/")' 'MARKERS = (MARKER,)' --replace '"# What AICD keeps in agentory/")' '"# What AICD keeps in agentory")' --replace 'max(map(len, MARKERS)) + 2' 'max(map(len, MARKERS)) - 5' --replace 'MARKERS = (MARKER, ' 'MARKERS = ("# What AICD keeps in agentory/", MARKER, "#", ' --tests "bin/test tests/lib/test_optin.py -q -x -p no:cacheprovider" --out <scratch>/mut-optin
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (10.0s)
```

```
bin/agentic mutate templates/setup/agentory-README.md --replace '# What IADD keeps in agentory/' '# What AICD keeps in agentory/' --tests "bin/test tests/lib/test_optin.py -q -x -p no:cacheprovider -k 'template'" --out <scratch>/mut-tpl
red: the cases failed against the mutation (exit 2) (13.2s)
```

```
bin/agentic mutate lib/optin.py --replace '.rstrip("\r") in MARKERS' '.rstrip("\r") == MARKER' --replace '.rstrip("\r") in MARKERS' '.rstrip("\r").lower() in [m.lower() for m in MARKERS]' --tests "bin/test tests/hooks/test_core_start.py -q -x -p no:cacheprovider" --out <scratch>/mut-hook
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (4.6s)
```

**The run on the real path** (S8, S10), executed in a scratch clone of the branch at `5d30ad44` and three scratch repositories whose `agentory/README.md` opens with the AICD line, with `# What aicd keeps in agentory/`, and with the IADD line. The hook `hooks/core-start.py` of the clone ran with a `SessionStart` payload on its standard input naming each repository and `CLAUDE_PLUGIN_ROOT` set to the clone. It printed the core for the AICD line (9,949 characters, first line opening `IADD core from`, which phase 4 moves) and for the IADD line (the same), and nothing for the lower-case line. All three exited 0. The first line still names IADD because the hook's header is phase 4's.

**The suites run.** At `5d30ad44`, `bin/test` over the five files of the *Verified by* cell and over each test file `git grep -l -F -e <path> -- tests` lists for a file the phase changed, the documents among them (52 files): 3093 passed. The first run, before the pins of `tests/skills/test_broad_gate.py` were rewritten, had 4 failed and 3089 passed. The `Fast checks` command ran once over the tree and exited 0. The runs were on macOS only.
