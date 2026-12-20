# Phase 1: 1797777084-crafter-opens-its-step

## What this phase found

In the commands below, `<scratch>` is the crafter's scratch directory of this phase, `<transcripts>` and `<session>` are what `frame/design.md` *Grounding* defines them as, and `<Owlery's sessions>` and `<the 71>` are the files `docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit.md` *Method* defines.

**The frame holds for this phase.** H2, H3, S6 and *Scope* items 4 and 5 of `frame/design.md` were built as stated, judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*. H2's command form, `probe.py <path>...`, runs as H2 states, and the option below adds to it without changing it.

**G2 and G4 of `frame/design.md` count characters where they say bytes.** The framer's probes measured a string result by `len` and a result in blocks by the length of its JSON text. The probe of H2 counts UTF-8 bytes. Over the same 49 whole reads of `frame/design.md` among Owlery's 71 crafters, a probe of this phase (`test_tmp_chars.py` under `<scratch>`) counted 1,588,744 characters, G4's figure, and 1,700,857 bytes, the H2 probe's. The figures of G1, the medians of G4, and each count of reads agree with the H2 probe's run exactly. The document reports bytes and states the difference under *Results*. The reader is the orchestrator, for a correction row or a departure, as `skills/implement/SKILL.md` *A statement HEAD contradicts is fixed where the builder writes it, and named where it does not* states.

**Gap filled: S6 names a transcript with a compaction among its givens and gives it no outcome.** The probe reads such a transcript, prints its figures, and names each turn after which a compaction fell, both in the crafters' table and under the crafter's own heading. A compaction is the harness's `system` entry of the subtype `compact_boundary`. A first build also read the compact summary entry, and the mutation run below showed the two signals held one turn twice, so the probe reads the boundary alone. This follows A15 of `frame/plan.md`, which picks a frame whose transcript holds no compaction before its hand-back and so needs to see one. The readers are the proofer of the round that reads this phase and the orchestrator at S5's run.

**Choices taken from `frame/plan.md` row A20**, whose reader is the reader of H2:

- The crafters' table prints the turns, the largest context and the cache-read tokens both to the first hand-back and over the whole transcript. G1 states figures over the whole transcript and G16 to the first hand-back, and S5 compares with G16.
- The first hand-back is the first `SubagentHandback` call. The first edit is the first `Edit`, `Write`, `MultiEdit` or `NotebookEdit` call wherever it writes, as G1's probe counted it. A transcript with no edit or no hand-back gives its last turn's figures, and the text says so.
- `--since <date>` leaves out a crafter transcript whose first stamp falls before the date and prints how many it left out. G4 selects Owlery's crafters by that date. A session directory's transcripts of other agents are passed over and counted. A transcript named by its path whose `.meta.json` names another agent is named under `## Not read` with exit 2, since H2 makes each path a crafter's.
- Over more than one crafter the probe prints the medians G4 reports and the bytes summed by file, the work item's directory written `<item>`.
- Shell results are summed by tool, not split by command. A `Read` path is the installed copy under `plugins/cache/<marketplace>/<plugin>/<version>/`, the tree's copy under a root the transcript names (each `cwd`, the directory above the records root in a path a call names, each `git -C` directory, and the parent of a root that ends in `/.git`), and otherwise outside the tree.
- The line `Skills loaded from:` under each crafter's heading names the plugin directory each preload's base directory stands in: `installed <version>` for the cache, the directory itself otherwise. This is the check H4 asks before the reading is taken.
- The test file is `tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py`. `CONTRIBUTING.md` *The test layout* puts the parent directory's name before the stem where another tracked module shares it, and `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/probe.py` does.
- The document shows the six crafters as a table and the rest as sentences.

**What phase 2 needs.** S5's run reads the crafter's transcript with `python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py <the transcript>`. The H2 probe's reading of #2049 phase 1, the crafter G16 names, prints 120 turns, 24,613,398 cache-read tokens and a largest context of 304,317 to the first hand-back, a first edit at turn 26 at a context of 152,593, and 283,801 bytes of tool results before that edit.

**The H2 probe's run on the real path**, at `69c8df083`, for the issue's *Asked* item 1, read against G1, G2 and G4. `git diff --stat 69c8df083 3f0f561b9` over the probe prints nothing, so the probe that ran is the one the phase closes on.

```
python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py <transcripts>/<session>
| 1,961,040 | | 228 | all | | |
```

```
xargs python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py < <the 71>
| 20,275,130 | | 2034 | all | | |
```

```
xargs python3 docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py --since 2026-12-11 < <Owlery's sessions>
| 22,869,337 | | 2246 | all | | |
```

Each exited 0. The second gives the 71 crafters G4 read, by their transcript ids in the framer's output. The third read 80 crafters: the nine beyond the 71 have first stamps from 2026-12-20T14:47Z to 15:09Z, after the framer's reading.

**Mutation claims.** The new cases were each shown red by a break of the unit they hold, as contract rule 15 allows for a unit the change adds. The first run, at `eccfda522`, broke the first-edit and hand-back guards, the before-the-edit cut, the byte count, the whole-or-part test, the longest-root choice, each root source, the cache and plugin-directory readings, the crafter type test, the text join, the compaction reading, the to-the-hand-back figures, each refusal, the session's passing over of other agents, `--since`, the exit code, the `<item>` sum, the transcript label and the bad-line count. Mutant 16, the `compact_boundary` condition, survived, because the compact summary entry marked the same turn; the gap above says what changed.

```
bin/agentic mutate docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py --replace 'if block.get("name") in EDITS and first_edit is None:' 'if block.get("name") in EDITS:' --replace 'if block.get("name") == HANDBACK and handback is None:' 'if block.get("name") == HANDBACK:' --replace 'turn >= first_edit' 'turn > first_edit' --replace 'size = len(_text_of(block.get("content")).encode("utf-8"))' 'size = len(_text_of(block.get("content")))' --replace 'whole = "offset" not in given and "limit" not in given' 'whole = "limit" not in given' --replace 'whole = "offset" not in given and "limit" not in given' 'whole = "offset" not in given' --replace 'return path[len(max(under, key=len)) + 1 :], TREE' 'return path[len(min(under, key=len)) + 1 :], TREE' --replace 'roots.add(root[: -len("/.git")])' 'pass' --replace 'roots.add(next(part for part in found if part).rstrip("/"))' 'pass' --replace 'roots.add(entry["cwd"].rstrip("/"))' 'pass' --replace 'return f"installed {cached.group(2)}"' 'return base' --replace 'return re.sub(r"/skills/[^/]+/?$", "", base)' 'return base' --replace 'return kind == CRAFTER or kind.endswith(":" + CRAFTER)' 'return kind.endswith(":" + CRAFTER)' --replace 'return "\n".join(' 'return "".join(' --replace 'if len(usages) not in compactions:' 'if True:' --replace 'entry.get("type") == "system" and entry.get("subtype") == "compact_boundary"' 'False' --replace 'end = handback or len(usages)' 'end = len(usages)' --replace 'edit = first_edit or len(usages)' 'edit = len(usages)' --replace '"largest to hand-back": max(contexts[:end]),' '"largest to hand-back": max(contexts),' --replace '"cache to hand-back": sum(cache[:end]),' '"cache to hand-back": sum(cache),' --replace 'raise Unreadable("it holds no assistant turn")' 'pass' --replace 'raise Unreadable("its `.meta.json` holds no object")' 'pass' --replace 'raise Unreadable("no `.meta.json` stands beside it")' 'pass' --replace 'if not given and _another_agents(path):' 'if False:' --replace 'if args.since and reading["first stamp"][:10] < args.since:' 'if False:' --replace 'return 2' 'return 0' --replace 'THREAD.sub(r"\1" + ROOT_NAME + "/threads/<item>/", file),' 'file,' --replace 'return f"{os.path.basename(os.path.dirname(parent))[:8]}/{stem}"' 'return stem' --replace 'bad += 1
                continue' 'continue' --tests "bin/test tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py -q -x -p no:xdist" --out "<scratch>/mutants-probe"
agentic mutate: 29 mutants, 28 red, 1 SURVIVED, 0 with no verdict (10.0s)
```

The second run, at `69c8df083`, broke the boundary reading alone and the notes the probe prints of a compaction, of an unread line and of the sum.

```
bin/agentic mutate docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py --replace 'if entry.get("type") == "system" and entry.get("subtype") == "compact_boundary":' 'if False:' --replace 'if reading["compactions"]:' 'if False:' --replace 'if reading["bad lines"]:' 'if False:' --replace 'if len(readings) > 1:
        print("\n## Every crafter read' 'if False:
        print("\n## Every crafter read' --tests "bin/test tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py -q -x -p no:xdist" --out "<scratch>/mutants-probe-2"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (2.2s)
```

The third run, at `3f0f561b9`, shows red each case that asserts something is not counted or not printed, with only the guard it names removed: the cut at the first edit (made `>` and removed), the medians and the sum printed for one crafter, `## Not read` printed with nothing unread, the crafters' table printed with no crafter, and an unread transcript printed as a crafter. The failing lines, read in each mutant's file under `<scratch>/mutants-probe-3`, are the share rows that the edit's own results change, the `Medians` line, the exit code, the `No crafter transcript was read.` line and the printing of a reading that is not one.

```
bin/agentic mutate docs/experiments/2026-12-20-what-a-crafter-opens-before-its-first-edit/probe.py --replace 'if turn is None or (first_edit is not None and turn >= first_edit):' 'if turn is None or (first_edit is not None and turn > first_edit):' --replace 'if turn is None or (first_edit is not None and turn >= first_edit):' 'if turn is None:' --replace '    if len(readings) > 1:

        def median' '    if len(readings) > 0:

        def median' --replace 'if len(readings) > 1:
        print("\n## Every crafter read' 'if len(readings) > 0:
        print("\n## Every crafter read' --replace 'if not_read:' 'if True:' --replace 'if readings:' 'if True:' --replace 'not_read.append((path, str(problem)))
            continue' 'not_read.append((path, str(problem)))
            reading = {"label": os.path.basename(path)}' --tests "bin/test tests/docs/test_2026_12_20_what_a_crafter_opens_before_its_first_edit_probe.py -q -x -p no:xdist" --out "<scratch>/mutants-probe-3"
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (3.2s)
```

The change touches no seam of the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* that names them: it adds a module and its test file and moves or removes nothing.

**The phase boundary set.** This phase is not the plan's last, so the set is the wide one of the *Phase boundary* row of `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, under the commands the phase's *Verified by* cell names. The first run of `bin/test tests/text tests/behaviour -q`, at `3f0f561b9`, failed `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview` on this work item, which had no `gaps.md` before this phase closed. The runs below are over the tree this commit leaves, at `3f0f561b9` with this commit's records in the working tree, and each exited 0. The `Fast checks` key's command ran last, once over the tree.

```
bin/test tests/docs -q
38 passed in 5.70s
```

```
bin/test tests/text tests/behaviour -q
2298 passed, 26 skipped, 1 warning in 24.73s
```

```
uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check
agentic rules: all 233 check lines in 83 rule files hold.
```
