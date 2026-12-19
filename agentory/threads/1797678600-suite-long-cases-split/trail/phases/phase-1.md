# Phase 1: 1797678600-suite-long-cases-split

## What this phase found

The case on the git commands of an ordering was seen red against the module before the change, which asks git one command for each pair of commits:

```
bin/agentic red --from 111cd3fa6 --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist tests/lib/test_record_history.py -k three_commands" lib/record_history.py
agentic red: red (exit 1 with the paths as 111cd3fa6 holds them, exit 0 at HEAD 744192a30; 0 of 1 paths did not stand at 111cd3fa6, and 0 files of HEAD's were taken out; 3.0s)
```

The new unit `lib/record_history.py#_ancestry` and the three seams where `ordered`, `follows` and `unheld` call it were each broken under `tests/lib/test_record_history.py`. Seven mutants, one call: the rule that a commit outside the listing is held, the resolved name's commit, the walk kept inside the listing, a name that resolves to none, and the order of the two commits at `ordered`, `follows` and `unheld`. The second survived at first, because a name read as a commit sent the whole reading back to asking each pair, which answers as before, so the case on the git commands of an ordering was given a name that resolves to no commit, in `6fa42e47c`, and the mutant was run again:

```
bin/agentic mutate lib/record_history.py --replace ... (7 pairs) --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist -x tests/lib/test_record_history.py"
agentic mutate: 7 mutants, 6 red, 1 SURVIVED, 0 with no verdict (47.3s)
```

```
bin/agentic mutate lib/record_history.py --replace "out[name] = fields[0] if found else None" "out[name] = fields[0]" --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist -x tests/lib/test_record_history.py"
red: the cases failed against the mutation (exit 1) (13.2s)
```

Two mutants of `_ancestry` were not run, because each leaves every answer as it was and changes only how much git lists: the common commit not taken out of the listing, and `common` left unset where one commit is named. A third was not run for the same reason: a pair outside the names asked of git as `_holds` asks it, which no caller reaches, since each passes the names it then asks about.

`tests/lib/test_record_history.py`'s case `test_refuses_a_commit_git_gave_no_answer_about` broke `gitcmd.is_ancestor`, which the module no longer calls where the reading answers, so it now breaks `gitcmd.git`, which both the reading and `_holds` call. It was seen red with `_holds` reading a command that gave no answer as held:

```
bin/agentic mutate lib/record_history.py --replace "    except gitcmd.Failed:\n        return False" "    except gitcmd.Failed:\n        return True" --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist tests/lib/test_record_history.py -k git_gave_no_answer"
red: the cases failed against the mutation (exit 1) (1.0s)
```

The census sweep, now a case per file, was seen red with every census reporting a line over every file, and its guard with the listing empty:

```
bin/agentic mutate tests/censuses.py --replace "    return [line for census in CENSUSES for line in census(rel, root)]" "    return [line for census in CENSUSES for line in census(rel, root)] or ['broken']" --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist -x tests/behaviour/test_every_tracked_file_meets_every_census.py"
red: the cases failed against the mutation (exit 1) (13.0s)
```

```
bin/agentic mutate tests/behaviour/test_every_tracked_file_meets_every_census.py --replace "    return tracked, [rel for rel in tracked if rel not in declared]" "    return [], []" --tests ".venv/bin/python -m pytest -q -p no:cacheprovider -p no:xdist tests/behaviour/test_every_tracked_file_meets_every_census.py -k git_lists"
red: the cases failed against the mutation (exit 1) (2.0s)
```

The suites of the phase, at `6fa42e47c`:

```
.venv/bin/python -m pytest -q -p no:cacheprovider -n 10 tests/lib/test_record_history.py tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/behaviour/test_every_tracked_file_meets_every_census.py
1075 passed in 55.72s
```

The slowest case of `tests/skills/test_run_path.py` took 5.53 s run alone after the change, against 19.70 s before it, on the same machine on 2026-12-19, and made 45 `rev-list`, 36 `merge-base --octopus` and 45 `cat-file --batch-check` calls in place of 646 `merge-base --is-ancestor`. The census sweep took 3.48 s over 631 cases on 10 workers, against one case of 62.86 s in the suite before the change.
