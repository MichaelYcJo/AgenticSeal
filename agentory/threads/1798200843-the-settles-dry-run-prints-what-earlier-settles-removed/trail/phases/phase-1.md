# Phase 1: 1798200843-the-settles-dry-run-prints-what-earlier-settles-removed

## What this phase found

The frame held: nothing in it was found false of the tree, and no departure was taken.

Choices taken, each judged against `frame/design.md` H1 and H2:

- Gap filled, read by the settling session: on the order of the count lines, `no release tag` is no release. A document whose rows stand only there sorts as one with none. H1 orders by "the most releases" and by "the fewest" and says where the label stands on a line, not whether it counts for the order.
- Left to the build (names and shapes): `earlier_counts.py` holds `documents`, `count_lines` and `named`. `count_lines` takes `(cell, tag, rows)`, and `earlier_judgments` returns each member with the tag beside the release sentence. Read by no other program.
- Left to the build (sentences): the rows have a heading of their own, `EARLIER_ROWS_HEADING`, since the counts' heading says how rows are counted. A value no row names has ``no row read names `<value>` `` after the rows and before H3's line. Beside `--apply` and `--from` together, the `--earlier-rows` refusal is the one said. Read by a person.
- `--earlier-rows` runs the whole survey and prints one section of it, so S12's refusals and exit codes are the dry run's own. Read by the settling session, which waits the time of a dry run for it.
- S3 measured at `7d05d32ad`: the dry run printed 54,277 bytes, under the 60,000 of the row. The counts add about 2 KB to the other sections.

For phase 2: the statements of R1 in the documents and `skills/settle/SKILL.md` still state the old output. `git grep -n -E 'all-earlier|two newest|earlier settles|EARLIER_WINDOW' -- ':!agentory/threads' ':!tests' ':!skills/settle/scripts'` named no file the R1 table does not list. The heading constants of `settle.py` are `EARLIER_HEADING` (counts) and `EARLIER_ROWS_HEADING` (rows).

The settle cases were seen red against the script as the frame's commit holds it:

```
bin/agentic red --from 5006bf4c5 --tests "uv run --no-project tests/run_tests.py -q -p no:xdist tests/skills/test_settle.py -k 'counts or earlier_rows or local_mode_reads_the_earlier'" skills/settle/scripts/settle.py
agentic red: red (exit 1 with the paths as 5006bf4c5 holds them, exit 0 at HEAD ca1311e47; 0 of 1 paths did not stand at 5006bf4c5, and 0 files of HEAD's were taken out; 6.9s)
```

The new module's units, each seen red under a break (`earlier_counts.py` did not stand before, so its cases are shown this way):

```
bin/agentic mutate skills/settle/scripts/earlier_counts.py --replace 'if any(c.isspace() for c in span):' 'if False:' --replace 'path = INSIDE_RE.split(span, maxsplit=1)[0]' 'path = span' --replace 'if path.endswith(".md"):' 'if path:' --replace 'return list(dict.fromkeys(found))' 'return found' --replace 'return tuple(int(n) for n in tag[1:].split("."))' 'return tag' --replace 'releases[tag] = releases.get(tag, 0) + rows' 'releases[tag] = rows' --replace 'path is None,' 'False,' --replace '-len([tag for tag in releases if tag is not None]),' '-len(releases),' --replace '-sum(releases.values()),' '0,' --replace 'path or "",' '"",' --replace 'noun = "row" if total == 1 else "rows"' 'noun = "rows"' --replace 'if None in releases:' 'if False:' --replace 'if None in wanted:' 'if False:' --replace 'values = list(dict.fromkeys(v for v in wanted if v is not None))' 'values = [v for v in wanted if v is not None]' --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_earlier_counts.py"
agentic mutate: 14 mutants, 14 red, 0 SURVIVED, 0 with no verdict (2.6s)
```

Mutation claim for `settle.py`, the seams among them: the calls `skills/settle/scripts/settle.py#report` makes to `count_lines` and `skills/settle/scripts/settle.py#report_earlier_rows` makes to `named`, each held by `tests/skills/test_settle.py`:

```
bin/agentic mutate skills/settle/scripts/settle.py --replace 'for line in sibling.load(EARLIER).count_lines(counted):' 'for line in []:' --replace 'kept, missed = sibling.load(EARLIER).named(groups, wanted)' 'kept, missed = groups, []' --replace 'for _id, _released, tag, _removed, held in members' 'for _id, _released, tag, _removed, held in members[1:]' --replace '        write_not_read(unread, write)
        counted = [' '        counted = [' --replace '    write_not_read(unread, write)
    for against, members in kept:' '    for against, members in kept:' --replace '        write_older(older, write)
    note, listed' '    note, listed' --replace '    write_older(older, write)
    return 0' '    return 0' --replace 'elif None in wanted and not groups:' 'elif False:' --replace 'if missed:' 'if False:' --replace 'if args.earlier_rows and args.apply:' 'if False:' --replace 'if args.earlier_rows and args.named:' 'if False:' --replace 'return report_earlier_rows(found, args.earlier_rows, out=sys.stdout)' 'pass' --replace '        tag = None
        if adding is None:' '        tag = "v9.9.9"
        if adding is None:' --tests "uv run --no-project tests/run_tests.py -q -x -p no:xdist tests/skills/test_settle.py"
agentic mutate: 13 mutants, 13 red, 0 SURVIVED, 0 with no verdict (107.0s)
```

The phase boundary ran one command, over the row's two files, the test files that read `settle.py` through an import of `test_settle`, `test_agentic.py`, and the tree-wide files:

```
uv run --no-project tests/run_tests.py -q tests/skills/test_settle.py tests/skills/test_earlier_counts.py tests/skills/test_agentic.py tests/skills/test_stamp.py tests/skills/test_chain_check.py tests/skills/test_broad_gate.py tests/skills/test_pact_check.py tests/skills/test_test_layout.py tests/skills/test_session_cost.py tests/skills/test_pr_wait.py tests/skills/test_gate_compare.py tests/github/test_close_issues_on_release.py tests/github/test_dist_branch.py tests/github/test_plugin_directory_check.py tests/github/test_publish_release_note.py tests/github/test_release_mark.py tests/github/test_tag_release.py tests/evals/test_noninferiority.py tests/text tests/behaviour
```
