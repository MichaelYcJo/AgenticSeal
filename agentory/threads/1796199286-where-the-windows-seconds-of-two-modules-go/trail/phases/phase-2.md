# Phase 2: 1796199286-where-the-windows-seconds-of-two-modules-go

## What this phase found

### The answer in short

Both modules spend most of their Windows seconds in the cases' `call` phases, 83.3% of the total for `tests/skills/test_chain_check.py` and 76.5% for `tests/skills/test_settle.py` in the median run. Neither explanation of the issue is the main cause. A fixture build charged to the first case that asks for it is real (explanation 1), and it is 7.2% and 12.4% of the two totals. Time outside any phase (explanation 2) is zero by construction of the artifact. The `call` seconds follow the number of processes a case starts: for each of the three runs and each module, the cases that start no process cost 2.0 s or less together, and the fitted price of one counted process is 0.056 s to 0.082 s. In `test_chain_check.py` the 19 cases of `Test_records` are the exception that carries the most, 77.3 s in the median run with 306 counted processes, because each of them runs the check as a process of its own and what that process starts is counted nowhere. The 60 s threshold of `CONTRIBUTING.md` *The test layout* keeps reading the `test-durations` artifact, which is the one of the two outputs that holds a module's total (D5). Three issues are drafted under *Issue drafts*, and none is opened (Q1 is open).

### The frame, judged

- Every `chosen` row and handover was kept as stated. H1 held with the addition phase 1 filled, `fixtures[].children`, which this phase reads for the processes of each fixture.
- **G3 held for the two modules and not for the whole suite.** Run 46835309197 holds 6,319 cases in its union and each run with the aid holds 6,406. The two modules hold 322 and 189 cases in all four unions, so their totals compare case for case. The 87 further cases of the runs with the aid were not traced to a file. A6 compares the modules, and the whole-union totals below are context.
- **G5 holds for its logs and not for these runs.** The six cases of the issue stood in run 45307666454 as `setup` lines of 2.4 s to 3.6 s. In these three runs the largest case of the six costs 0.6 s in all (table below), which fits another case of the same worker having paid the build first.
- **A gap of the frame filled: H3's worker time.** H3 asks for the worker time between the end of one phase and the start of the next where the next is the module's. The record's `start` and `stop` cannot give it. In 32% to 67% of a shard's lines `start` equals `stop` while `duration` is positive (`start_equals_stop_with_duration` against `lines` in `checks.py`'s `idle` lines), so the gap between two lines is not a time. The reading gives instead, for each shard, the sum over its workers of each worker's span from its first start to its last stop, less the sum of its phases' durations, which does not use the equal pairs. It is a figure of the whole shard, and the frame's per-module figure is not given. The reader is the proofer, through `checks.py`'s `idle` lines.
- **A choice left to the build, L3.** The commands are the four scripts under *The commands*. Their text stands in this record, so a reader saves each to a file and runs the line beside it.
- **A choice the frame names nowhere.** H3's *copies* are function-scoped fixtures whose code copies a directory a wider fixture built. I read each fixture of the two modules and took these: for `test_chain_check.py`, `branch`, `two_declarations`, `item`, `bodied`, `undeclared` and the conftest's `repo`, each `shutil.copytree` of a module or session fixture's directory; for `test_settle.py`, `shared_repo`, `tree_copy`, `answered_tree`, `local_repo` and `noted`, each `a_copy` or `copytree` of a module fixture's directory. `removals` and `one_removal` return a module fixture's directory with no copy, and `drawn` writes a tree of its own, so all three stand in *other fixtures*. The list is the `copies` set at the head of `shares.py`.
- **Q1 stays open.** The issues are drafted below and opened nowhere.

### The three runs, and how a failing case was read (A5)

Each run is attempt 1 of a `workflow_dispatch` of `tests` on this branch (`gaps.md` *Not verified*, the closed row).

| Name here | Run | Commit | Conclusion | Failed case |
|---|---|---|---|---|
| r1 | 46843193536 | `be683effb` | failure | `tests/skills/test_stamp.py::Test_queue_for_written_inspection::test_a_stamps_file_named_for_the_commit_is_no_note_for_it`, group 4 |
| r2 | 46845377483 | `3c2920536` | failure | the same case, group 4 |
| r3 | 46845393763 | `3c2920536` | success | none |

The failure is the flake #1778 names. In r1 and r2 its `call` phase has the outcome `failed`, and the record and the union still hold all 6,406 cases (the `A2` lines below), so each run serves the reading and none was replaced. The base run is 46835309197, attempt 2 (`gh run view 46835309197 --json attempt`), at `d78da8a14`.

### The commands

Everything below is printed by these commands over the runs as `gh run download` writes them. Nothing was edited by hand. `<runs>` is a directory of my own under the scratchpad, and `<scripts>` the directory the four scripts are saved in.

```
gh run download 46843193536 -D <runs>/r1 -n test-durations -n phase-clock-1 -n phase-clock-2 -n phase-clock-3 -n phase-clock-4
gh run download 46845377483 -D <runs>/r2 -n test-durations -n phase-clock-1 -n phase-clock-2 -n phase-clock-3 -n phase-clock-4
gh run download 46845393763 -D <runs>/r3 -n test-durations -n phase-clock-1 -n phase-clock-2 -n phase-clock-3 -n phase-clock-4
gh run download 46835309197 -D <runs>/base -n test-durations
python3 -I <scripts>/shares.py <runs> r1 r2 r3 > shares.out
python3 -I <scripts>/median.py < shares.out
python3 -I <scripts>/checks.py <runs> <runs>/base/.test_durations r1 r2 r3
gh run view <run id> --json jobs --jq '.jobs[] | select(.name|test("windows";"i")) | [.databaseId,.name,.conclusion] | @tsv'
gh api repos/{owner}/{repo}/actions/jobs/<job id>/logs > <job id>.log
python3 -I <scripts>/fiftieth.py <job id>.log ...
python3 -I <scripts>/union.py <runs> r1 r2 r3
```

`shares.py`, which prints the shares of H3 and the processes of each share by program, for each run and module:

```python
"""shares.py RUNS_DIR RUN [RUN ...]: the shares of H3, for each module and run.

RUNS_DIR holds one directory for each run, as `gh run download` writes it:
phase-clock-1 to phase-clock-4, each with phase-clock.jsonl, and
test-durations/.test_durations. Prints one JSON object for each run and module.
"""

import json
import sys
from collections import Counter
from pathlib import Path

MODULES = {
    "tests/skills/test_chain_check.py": {
        "copies": {"branch", "two_declarations", "item", "bodied", "undeclared", "repo"},
    },
    "tests/skills/test_settle.py": {
        "copies": {"shared_repo", "tree_copy", "answered_tree", "local_repo", "noted"},
    },
}


def load(root):
    union = json.loads((root / "test-durations" / ".test_durations").read_text())
    lines = []
    for n in "1234":
        for text in (root / f"phase-clock-{n}" / "phase-clock.jsonl").read_text().splitlines():
            lines.append(json.loads(text))
    return union, lines


def shares(union, lines, module):
    prefix = module + "::"
    copies = MODULES[module]["copies"]
    mine = [d for d in lines if d["nodeid"].startswith(prefix)]
    total = sum(v for k, v in union.items() if k.startswith(prefix))
    out = {"module": module, "cases_in_union": sum(1 for k in union if k.startswith(prefix)), "total": total}
    s = dict(builds=0.0, copies=0.0, other_fixtures=0.0, setup_outside_fixtures=0.0, call=0.0, teardown=0.0)
    built = {}
    copied = {}
    procs = {k: Counter() for k in s}
    for d in mine:
        if d["when"] == "setup":
            inner = 0.0
            inner_procs = Counter()
            for f in d["fixtures"]:
                g = f["children"].get("git", 0)
                inner += f["seconds"]
                inner_procs.update(f["children"])
                if f["scope"] != "function":
                    kind = "builds"
                    b = built.setdefault(f["name"], [0, 0.0, 0, f["scope"]])
                    b[0] += 1
                    b[1] += f["seconds"]
                    b[2] += g
                elif f["name"] in copies:
                    kind = "copies"
                    b = copied.setdefault(f["name"], [0, 0.0, 0])
                    b[0] += 1
                    b[1] += f["seconds"]
                    b[2] += g
                else:
                    kind = "other_fixtures"
                s[kind] += f["seconds"]
                procs[kind].update(f["children"])
            s["setup_outside_fixtures"] += d["duration"] - inner
            procs["setup_outside_fixtures"].update(Counter(d["children"]) - inner_procs)
        else:
            s[d["when"]] += d["duration"]
            procs[d["when"]].update(d["children"])
    phases = sum(d["duration"] for d in mine)
    s["outside_a_phase"] = total - phases
    out["shares"] = s
    out["phases_sum"] = phases
    out["builds_by_fixture"] = {k: dict(count=v[0], seconds=v[1], git=v[2], scope=v[3]) for k, v in sorted(built.items())}
    out["copies_by_fixture"] = {k: dict(count=v[0], seconds=v[1], git=v[2]) for k, v in sorted(copied.items())}
    out["processes_by_share"] = {k: dict(v) for k, v in procs.items()}
    out["cases_in_record"] = len({d["nodeid"] for d in mine})
    return out


if __name__ == "__main__":
    root = Path(sys.argv[1])
    for run in sys.argv[2:]:
        union, lines = load(root / run)
        for module in MODULES:
            print(json.dumps({"run": run, **shares(union, lines, module)}))
```

`median.py`, which reads `shares.py`'s lines and prints each share for the three runs, its median, and its part of the median run (the run whose module total is the median):

```python
"""median.py < shares.py's output: for each module, each share of each run in seconds and
as a part of the run's total, then the median of the three runs, and the part of the median
run (the run whose total is the median) that D7 reads."""

import json
import statistics
import sys

rows = [json.loads(line) for line in sys.stdin]
for module in sorted({r["module"] for r in rows}):
    mine = [r for r in rows if r["module"] == module]
    median_total = statistics.median(r["total"] for r in mine)
    median_run = next(r for r in mine if r["total"] == median_total)
    print(module, "totals", [round(r["total"], 1) for r in mine], "median", round(median_total, 1), "median run", median_run["run"])
    for share in mine[0]["shares"]:
        values = [r["shares"][share] for r in mine]
        print("  %-24s" % share, [round(v, 2) for v in values], "median %.2f" % statistics.median(values),
              "median run %.2f = %.1f%%" % (median_run["shares"][share], 100 * median_run["shares"][share] / median_run["total"]))
```

`checks.py`, which prints the base totals, the suite totals, A2, A4, the idle time of each shard, the five slowest setups, the fit of `call` seconds on processes, the ten slowest cases and the six cases of G5:

```python
"""checks.py RUNS_DIR BASE_DURATIONS RUN [RUN ...]: A2, A4, A6,
the worker time outside a phase of each shard, the six cases of G5 and each module's ten slowest cases and five slowest setups, over runs as
`gh run download` writes them. Prints JSON, one object for each kind and run.
"""

import json
import sys
from pathlib import Path

MODULES = ("tests/skills/test_chain_check.py", "tests/skills/test_settle.py")
SIX = [
    "Test_body::test_names_the_body_as_not_read_with_no_payload",
    "Test_broad_gate::test_accepts_the_last_run_block_as_the_newest",
    "Test_check_lines_in::test_reads_no_check_line_in_a_from",
    "Test_pins_and_copies_in::test_names_a_test_and_a_document_it_cannot_open_as_not_read",
    "Test_body::test_refuses_the_mark_where_the_row_gives_none[the key absent]",
    "Test_main::test_refuses_a_last_records_fixed_finding_owing_a_verifying_round",
]


def load(root):
    union = json.loads((root / "test-durations" / ".test_durations").read_text())
    lines = []
    for n in "1234":
        for text in (root / f"phase-clock-{n}" / "phase-clock.jsonl").read_text().splitlines():
            lines.append({**json.loads(text), "shard": n})
    return union, lines


def by_case(lines):
    cases = {}
    for d in lines:
        cases.setdefault(d["nodeid"], {})[d["when"]] = d
    return cases


def phases(c):
    return {w: [round(c[w]["duration"], 2), sum(c[w]["children"].values())] for w in ("setup", "call", "teardown") if w in c}


def main(root, base, runs):
    base_union = json.loads(Path(base).read_text())
    for module in MODULES:
        p = module + "::"
        total = sum(v for k, v in base_union.items() if k.startswith(p))
        print(json.dumps({"kind": "base", "module": module, "total": round(total, 2), "cases": sum(1 for k in base_union if k.startswith(p))}))
    print(json.dumps({"kind": "base", "module": "the whole union", "total": round(sum(base_union.values()), 1), "cases": len(base_union)}))
    for run in runs:
        union, lines = load(Path(root) / run)
        cases = by_case(lines)
        print(json.dumps({"kind": "suite", "run": run, "union_total": round(sum(union.values()), 1), "cases_with_outcome_failed": sorted({d["nodeid"] for d in lines if d["outcome"] == "failed"})}))
        diffs = {k: union[k] - sum(c[w]["duration"] for w in c) for k, c in cases.items() if k in union}
        worst = max(diffs, key=lambda k: abs(diffs[k]))
        print(json.dumps({
            "kind": "A2", "run": run, "cases_in_record": len(cases), "cases_in_union": len(union),
            "in_record_not_in_union": sorted(k for k in cases if k not in union)[:3],
            "in_union_not_in_record": len([k for k in union if k not in cases]),
            "largest_diff": [worst, diffs[worst]], "over_0.01": sum(1 for v in diffs.values() if abs(v) > 0.01),
        }))
        for n in "1234":
            shard = [d for d in lines if d["shard"] == n]
            workers = {}
            for d in shard:
                workers.setdefault(d["worker"], []).append(d)
            span = sum(max(d["stop"] for d in v) - min(d["start"] for d in v) for v in workers.values())
            busy = sum(d["duration"] for d in shard)
            print(json.dumps({"kind": "idle", "run": run, "shard": n, "worker_span_s": round(span, 1), "phases_s": round(busy, 1), "outside_a_phase_s": round(span - busy, 1), "start_equals_stop_with_duration": sum(1 for d in shard if d["start"] == d["stop"] and d["duration"] > 0), "lines": len(shard)}))
        for module in MODULES:
            p = module + "::"
            mine = [d for d in lines if d["nodeid"].startswith(p)]
            # A4: each build of a fixture wider than a case counted once, then every build counted.
            builds = {}
            for d in mine:
                if d["when"] == "setup":
                    for f in d["fixtures"]:
                        if f["scope"] != "function":
                            builds.setdefault(f["name"], []).append(f["children"].get("git", 0))
            every = sum(d["children"].get("git", 0) for d in mine)
            once = every - sum(sum(v) - max(v) for v in builds.values())
            print(json.dumps({"kind": "A4", "run": run, "module": module, "git_every_build_counted": every, "git_each_build_once": once}))
            slow = sorted(((sum(c[w]["duration"] for w in c), k) for k, c in cases.items() if k.startswith(p)), reverse=True)[:10]
            tops = sorted((d["duration"], d["nodeid"], d["fixtures"]) for d in mine if d["when"] == "setup")[-5:][::-1]
            calls = [d for d in mine if d["when"] == "call"]
            xs = [sum(d["children"].values()) for d in calls]
            ys = [d["duration"] for d in calls]
            mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
            sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            sxx = sum((x - mx) ** 2 for x in xs)
            syy = sum((y - my) ** 2 for y in ys)
            python = [d for d in calls if d["children"].get("python", 0) > 0]
            rest = [d for d in calls if d["children"].get("python", 0) == 0]
            rx = [sum(d["children"].values()) for d in rest]
            ry = [d["duration"] for d in rest]
            rmx, rmy = sum(rx) / len(rx), sum(ry) / len(ry)
            rslope = sum((x - rmx) * (y - rmy) for x, y in zip(rx, ry)) / sum((x - rmx) ** 2 for x in rx)
            classes = {}
            for d in calls:
                row = classes.setdefault(d["nodeid"].split("::")[1] if d["nodeid"].count("::") > 1 else "(module)", [0, 0.0, 0])
                row[0] += 1
                row[1] += d["duration"]
                row[2] += sum(d["children"].values())
            print(json.dumps({
                "kind": "call", "run": run, "module": module,
                "programs": {p: sum(d["children"].get(p, 0) for d in calls) for p in sorted({p for d in calls for p in d["children"]})},
                "fit_seconds_per_process": round(sxy / sxx, 4), "fit_intercept_s": round(my - sxy / sxx * mx, 4), "r": round(sxy / (sxx * syy) ** 0.5, 2),
                "cases_with_no_process": sum(1 for x in xs if x == 0), "no_process_call_s": round(sum(y for x, y in zip(xs, ys) if x == 0), 1),
                "cases_not_running_python": len(rest), "their_call_s": round(sum(ry), 1), "their_processes": sum(rx),
                "their_fit_seconds_per_process": round(rslope, 4), "their_mean_call_s": round(rmy, 3),
                "cases_running_python": len(python), "their_call_s_python": round(sum(d["duration"] for d in python), 1),
                "classes": [[k, v[0], round(v[1], 1), v[2]] for k, v in sorted(classes.items(), key=lambda kv: -kv[1][1])[:4]],
            }))
            print(json.dumps({"kind": "setups", "run": run, "module": module, "outcomes": sorted({d["outcome"] for d in mine}), "cases": [[k.split("::", 1)[1][:70], round(t, 2), [[f["name"], f["scope"], round(f["seconds"], 2)] for f in fx if f["seconds"] > 0.05]] for t, k, fx in tops]}))
            print(json.dumps({"kind": "slowest", "run": run, "module": module, "cases": [[k.split("::", 1)[1], round(t, 2), phases(cases[k])] for t, k in slow]}))
        six = {}
        for s in SIX:
            for k in cases:
                if k.startswith(MODULES[0] + "::") and k.endswith("::" + s):
                    six[s] = [phases(cases[k]), [[f["name"], f["scope"], round(f["seconds"], 2)] for f in cases[k]["setup"]["fixtures"] if f["seconds"] > 0.05]]
        print(json.dumps({"kind": "six", "run": run, "cases": six}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
```

`fiftieth.py`, which reads a job's log:

```python
"""fiftieth.py LOG [LOG ...]: for each job log, the 50th line of its `slowest 50 durations`
table, the seconds of its pytest session, and how many of the table's lines name either module."""

import re
import sys

for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read().splitlines()
    start = next(i for i, line in enumerate(text) if "slowest 50 durations" in line)
    rows = [line for line in text[start + 1 :] if re.match(r"\S+ \d+\.\d+s (setup|call|teardown) ", line)]
    session = next(re.search(r" in ([\d.]+)s \(", line).group(1) for line in text if re.search(r"(passed|failed).* in [\d.]+s \(", line))
    modules = sum(1 for row in rows if "test_chain_check.py" in row or "test_settle.py" in row)
    print(path.split("/")[-1], "table lines", len(rows), "50th", " ".join(rows[49].split()[1:3]), "session_s", session, "module lines", modules)
```

`union.py`, which prints what the union holds for the `Test_records::` entries, for the rest of `test_chain_check.py` and for `test_settle.py`, the sums the later-run checks of the issue drafts read:

```python
"""union.py RUNS_DIR RUN [RUN ...]: for each run, the seconds the `test-durations` union
holds for the `Test_records::` entries of tests/skills/test_chain_check.py, for the module's
other entries, and for the whole of tests/skills/test_settle.py."""

import json
import sys
from pathlib import Path

CHAIN = "tests/skills/test_chain_check.py::"
SETTLE = "tests/skills/test_settle.py::"
for run in sys.argv[2:]:
    union = json.loads((Path(sys.argv[1]) / run / "test-durations" / ".test_durations").read_text())
    records = sum(v for k, v in union.items() if k.startswith(CHAIN + "Test_records::"))
    chain = sum(v for k, v in union.items() if k.startswith(CHAIN))
    rest = {k for k in union if k.startswith(CHAIN) and not k.startswith(CHAIN + "Test_records::")}
    settle = sum(v for k, v in union.items() if k.startswith(SETTLE))
    print(run, "Test_records %.2f" % records, "chain_check_without_it %.2f" % (chain - records), "cases %d" % len(rest), "settle %.2f" % settle)
```

### The reading (H3)

A module's total is the sum of its cases' seconds in the run's `test-durations` union, as the issue and `CONTRIBUTING.md` *The test layout* count it (D4). The shares are over the same cases, from H1's record. **Executed**: `median.py < shares.out`.

`tests/skills/test_chain_check.py`, 322 cases in each union, seconds and a part of the module's total:

| Share | r1 | r2 | r3 | Median of the three | Median run (r2) |
|---|---|---|---|---|---|
| total | 264.7 | 301.2 | 353.3 | 301.2 | 301.2 |
| builds | 18.30 | 21.67 | 19.54 | 19.54 | 21.67 = 7.2% |
| copies | 16.74 | 25.72 | 26.77 | 25.72 | 25.72 = 8.5% |
| other fixtures | 1.12 | 2.70 | 1.68 | 1.68 | 2.70 = 0.9% |
| setup outside any fixture | 0.17 | 0.17 | 0.22 | 0.17 | 0.17 = 0.1% |
| the cases' own work (`call`) | 228.28 | 250.86 | 304.93 | 250.86 | 250.86 = 83.3% |
| teardown | 0.10 | 0.10 | 0.12 | 0.10 | 0.10 = 0.0% |
| outside a phase | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 = 0.0% |

`tests/skills/test_settle.py`, 189 cases in each union:

| Share | r1 | r2 | r3 | Median of the three | Median run (r1) |
|---|---|---|---|---|---|
| total | 69.2 | 67.6 | 78.0 | 69.2 | 69.2 |
| builds | 8.61 | 5.26 | 5.23 | 5.26 | 8.61 = 12.4% |
| copies | 6.69 | 4.26 | 5.24 | 5.24 | 6.69 = 9.7% |
| other fixtures | 0.61 | 0.91 | 0.58 | 0.61 | 0.61 = 0.9% |
| setup outside any fixture | 0.14 | 0.15 | 0.18 | 0.15 | 0.14 = 0.2% |
| the cases' own work (`call`) | 52.95 | 56.85 | 66.64 | 56.85 | 52.95 = 76.5% |
| teardown | 0.21 | 0.16 | 0.17 | 0.17 | 0.21 = 0.3% |
| outside a phase | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 = 0.0% |

Each module is above the 60 s of the threshold in all three runs, and the run with the lowest total, `test_settle.py` in r2, reads 67.6 s. By D7 (a fifth or more of the total in the median run), `call` is the one large share of each module. Builds and copies are not large in either module, by the median run and by the median of the three alike. The median across the three runs gives the same list.

**Builds and copies by fixture in the median run.** The other two runs' tables are the `builds_by_fixture` and `copies_by_fixture` of `shares.out`. A build is counted once for each worker that ran a case asking for it, so a fixture's count is the number of workers that ran such a case. The count column is that number and the process column is the `git` processes the builds started.

`test_chain_check.py`, r2:

| Fixture | Scope | Builds | Seconds | `git` |
|---|---|---|---|---|
| `_branch_template` | module | 5 | 9.92 | 25 |
| `_item_template` | module | 3 | 3.15 | 12 |
| `_bodied_template` | module | 3 | 3.13 | 36 |
| `_undeclared_template` | module | 4 | 1.85 | 28 |
| `_repo_template` | session | 2 | 0.83 | 8 |
| `forked` | module | 1 | 0.75 | 14 |
| `_two_declarations` | module | 1 | 0.73 | 7 |
| `settle` | module | 1 | 0.67 | 8 |
| `joined`, `plain`, `tmp_path_factory` | module, module, session | 1 each | 0.35, 0.29, 0.00 | 4, 4, 0 |

| Copy fixture | Copies | Seconds |
|---|---|---|
| `branch` | 88 | 17.93 |
| `item` | 17 | 5.67 |
| `bodied` | 8 | 1.00 |
| `undeclared` | 22 | 0.60 |
| `repo` | 10 | 0.31 |
| `two_declarations` | 2 | 0.21 |

`test_settle.py`, r1:

| Fixture | Scope | Builds | Seconds | `git` |
|---|---|---|---|---|
| `_removals_world` | module | 2 | 2.56 | 16 |
| `_tree_world` | module | 3 | 1.81 | 15 |
| `_local_world` | module | 3 | 1.43 | 18 |
| `_shared_world` | module | 3 | 1.34 | 18 |
| `two_designs` | module | 1 | 0.61 | 6 |
| `_noted_world`, `plain`, `_one_removal_world`, `_gh_stub` | module | 1 each | 0.38, 0.25, 0.24, 0.00 | 4, 4, 2, 0 |

| Copy fixture | Copies | Seconds |
|---|---|---|
| `shared_repo` | 60 | 3.64 |
| `local_repo` | 30 | 1.15 |
| `answered_tree` | 16 | 0.82 |
| `noted` | 12 | 0.58 |
| `tree_copy` | 4 | 0.50 |

A build charged to the first case on a worker is real. The five slowest setups of each module in the three runs (the `setups` lines of `checks.py`) hold `_branch_template` at 3.78 s on one case in r2, at 1.9 s on two in r1, and `_removals_world` at 1.62 s for settle in r1. A single copy of `branch` or `item` also reaches 2.1 s to 3.1 s (r2) and `bodied` 2.6 s (r3), against means of 0.1 s to 0.3 s, so the copies' tail is as long as the builds'. The seconds of all builds sum to under a seventh of either module.

**Child processes of each share, by program** (`processes_by_share` of `shares.py`, the same in all three runs for the `call` phases):

| Module | Builds | Copies, other fixtures, setup outside fixtures, teardown | `call` |
|---|---|---|---|
| `test_chain_check.py` | `git` 174, 146, 146 (r1, r2, r3) | none | `git` 3,010, `python` 26, `gh.cmd` 6 |
| `test_settle.py` | `git` 83, 58, 58 | none | `git` 845, `python` 6, `gh.cmd` 2, `cmd` 1 |

The counts are `subprocess.Popen` children of the test process by the base name of the program. A process the check or the settle command starts in turn is counted nowhere, and neither is one started through `os.system` or asyncio (L1 of `phase-1.md`).

**Time outside a phase (H3's beside-the-total figure).** The artifact holds no time outside a phase for either module: `outside_a_phase` is 0.00 in all six cells, and A2 below says why. The worker time between phases is given for each shard of the three runs by the `idle` lines of `checks.py`: the workers' spans less the phases' durations is 0.7 s to 6.1 s of 214 s to 536 s of worker span in a shard, 0.2% to 1.1%. That time covers the whole shard, so no part of it is assigned to a module.

### A2: the artifact explained

**Executed**: the `A2` lines of `checks.py`. In each of the three runs the union holds 6,406 cases and the records hold 6,406, with no case in one and not in the other. A case's seconds in the union equal the sum of its three phases in the record: the largest difference is 0.0 s in each run and 0 cases differ by more than 0.01 s. So the artifact adds a case's phases and nothing else, which is G4 read back from the data, and its per-case seconds cannot hold time outside a phase. The artifact and the `--durations=50` table disagree because the table prints single phases and only the 50 slowest of a job.

**The 50th line of each Windows job's table**, executed with `fiftieth.py` on the logs of the 16 jobs (`session_s` is the seconds of the job's pytest session):

| Run | Group 1 | Group 2 | Group 3 | Group 4 |
|---|---|---|---|---|
| r1 (46843193536) | 0.89 s, session 67.14 s | 1.01 s, 69.14 s | 1.68 s, 110.40 s | 1.61 s, 105.10 s |
| r2 (46845377483) | 1.25 s, 83.71 s | 1.99 s, 112.34 s | 1.83 s, 97.26 s | 1.35 s, 93.47 s |
| r3 (46845393763) | 2.38 s, 151.00 s | 2.43 s, 123.98 s | 1.77 s, 93.66 s | 1.61 s, 97.72 s |
| base (46835309197) | 1.64 s, 100.79 s | 1.63 s, 100.09 s | 1.65 s, 106.53 s | 1.73 s, 114.46 s |

Every job prints exactly 50 lines, the 50th between 0.89 s and 2.43 s. A phase under that does not appear. The table lines that name either module are between 0 and 39 in a job. So the table shows part of a module by design and cannot sum it, and the largest `call` of each of the six cases of the issue (0.42 s) is below every job's 50th line.

**Which of the two the threshold reads.** The artifact, by D5. It is the one output that holds every phase of every case and so a module's total, and the table holds at most 50 phases of a job. The module's builds and copies are inside the artifact's figure as `tests/conftest.py` counts them (G9), and by the tables above they are 16% to 22% of the two modules' totals together, so reading the `call` phases alone would drop that part and leave 83% and 77% of the totals. The sentence of `CONTRIBUTING.md` *The test layout* stays as it reads.

### A4: the issue's process counts

**Executed**: the `A4` lines of `checks.py`, for the `git` processes counted over the module's phases.

| Module | Issue | Each build counted once, r1 / r2 / r3 | Every build counted, r1 / r2 / r3 |
|---|---|---|---|
| `test_chain_check.py` | 1,704 | 3,079 / 3,079 / 3,079 | 3,184 / 3,156 / 3,156 |
| `test_settle.py` | 917 | 886 / 886 / 886 | 928 / 903 / 903 |

For `test_settle.py` the count is within 3.4% of the issue's. For `test_chain_check.py` it is 1.8 times the issue's, and the module holds 322 cases here against the 253 of the issue's tree (G2, G3), which is 9.6 processes a case against 6.7. The rest of the difference is not explained. The issue's count is #1604's, taken locally with no xdist by a method this phase did not open, and the aid counts every `Popen` of a program named `git`. The row stays in `gaps.md` *Not verified*.

### A6: the aid's cost

**Executed**: the `base` and `suite` lines of `checks.py`, against run 46835309197.

| | r1 | r2 | r3 | Median | Spread (max less min) | Base run | Median less base |
|---|---|---|---|---|---|---|---|
| `test_chain_check.py` | 264.7 | 301.2 | 353.3 | 301.2 | 88.6 | 300.2 | +1.0 |
| `test_settle.py` | 69.2 | 67.6 | 78.0 | 69.2 | 10.4 | 86.7 | -17.5 |
| the whole union | 1,084.2 | 1,280.0 | 1,545.4 | 1,280.0 | 461.2 | 1,304.8 | -24.8 |

The median run of `test_chain_check.py` is 1.0 s above the base run, 1.1% of the 88.6 s the three runs spread over. `test_settle.py` and the whole union read below the base run. So no cost of the aid shows against the leg's own spread, and a share is not read off a total the aid moved. The comparison is of three runs with the aid against one run without it, so it cannot show a cost smaller than the spread, and the whole-union row is over different case counts (above).

### The six cases of G5, and each module's ten slowest cases

**Executed**: the `six` and `slowest` lines of `checks.py`. The six cases of `test_chain_check.py`, seconds of setup / call (counted processes) / teardown, in r1, r2 and r3:

| Case | r1 | r2 | r3 |
|---|---|---|---|
| `Test_body::test_names_the_body_as_not_read_with_no_payload` | 0.00 / 0.00 (0) / 0.00 | 0.00 / 0.00 (0) / 0.00 | 0.00 / 0.00 (0) / 0.00 |
| `Test_broad_gate::test_accepts_the_last_run_block_as_the_newest` | 0.00 / 0.17 (5) / 0.00 | 0.00 / 0.25 (5) / 0.00 | 0.00 / 0.31 (5) / 0.00 |
| `Test_check_lines_in::test_reads_no_check_line_in_a_from` | 0.00 / 0.07 (2) / 0.00 | 0.00 / 0.09 (2) / 0.00 | 0.00 / 0.12 (2) / 0.00 |
| `Test_pins_and_copies_in::test_names_a_test_and_a_document_it_cannot_open_as_not_read` | 0.10 / 0.13 (3) / 0.00 | 0.12 / 0.42 (3) / 0.00 | 0.11 / 0.24 (3) / 0.00 |
| `Test_body::test_refuses_the_mark_where_the_row_gives_none[the key absent]` | 0.05 / 0.07 (2) / 0.00 | 0.06 / 0.10 (2) / 0.00 | 0.08 / 0.12 (2) / 0.00 |
| `Test_main::test_refuses_a_last_records_fixed_finding_owing_a_verifying_round` | 0.00 / 0.21 (6) / 0.00 | 0.00 / 0.29 (6) / 0.00 | 0.00 / 0.39 (6) / 0.00 |

The process counts equal the issue's for five of the six (0, 5, 2, 3, 2), and the last starts 6 here where the issue says 2. The seconds do not equal the issue's. G5 puts the issue's 2.4 s to 3.6 s in these cases' `setup` lines, and here the six cost 0.6 s or less in all. That fits a build of a module fixture charged to the case that came first on its worker in run 45307666454, which is explanation 1, and costs a case nothing when another case pays it. This phase did not run the issue's tree, so the fit is read from G5 and these runs.

The ten slowest cases of the median run, seconds of setup / call (counted processes); teardown is 0.00 in each. `test_chain_check.py`, r2:

| Case | Total | Setup | Call |
|---|---|---|---|
| `Test_rule_changes_read::test_refuses_the_spec_of_a_framer_drawn_frame_the_same_way` | 8.04 | 2.13 (a `branch` copy) | 5.90 (15) |
| `Test_records::test_prints_the_owed_confirmation_on_a_draft_and_as_a_notice_inspecting` | 7.51 | 0.16 | 7.35 (16) |
| `Test_records::test_reads_tests_by_the_keys_globs_and_names_a_member_it_did_not_read` | 6.81 | 0.26 | 6.55 (16) |
| `Test_records::test_names_the_confirmation_owed_until_the_newest_block_holds_it[no verdict block]` | 6.68 | 1.77 | 4.90 (18) |
| `Test_follows_inspection::test_refuses_a_merge_of_three_parents_naming_the_count` | 6.48 | 3.07 (an `item` copy) | 3.41 (18) |
| `Test_rule_changes_read::test_accepts_a_spec_another_pull_requests_squash_carried_unread` | 6.14 | 0.10 | 6.04 (44) |
| `Test_records::test_names_the_confirmation_owed_until_the_newest_block_holds_it[no line]` | 6.11 | 0.83 | 5.27 (15) |
| `Test_records::test_counts_the_branchs_own_commits_across_a_merge_of_the_base` | 4.81 | 0.24 | 4.58 (21) |
| `Test_main::test_refuses_a_merge_resolved_by_hand_after_the_inspection_alone` | 4.78 | 0.09 | 4.69 (17) |
| `Test_records::test_refuses_a_rejected_finding_of_the_last_record_as_before` | 4.78 | 0.15 | 4.63 (18) |

`test_settle.py`, r1:

| Case | Total | Setup | Call |
|---|---|---|---|
| `Test_main::test_asks_git_each_read_once_in_a_run` | 2.61 | 0.08 | 2.53 (45) |
| `Test_main::test_from_lists_every_document_of_a_named_directory_in_gits_order` | 1.94 | 0.09 | 1.84 (30) |
| `Test_main::test_all_earlier_reads_the_plans_of_every_removing_commit` | 1.91 | 1.63 (a `_removals_world` build) | 0.28 (7) |
| `Test_main::test_apply_keeps_a_directory_its_published_note_does_not_carry` | 1.89 | 0.03 | 1.86 (29) |
| `Test_main::test_two_specs_on_one_sentence_are_one_group_in_merge_order` | 1.79 | 0.03 | 1.76 (28) |
| `Test_main::test_draft_writes_each_operation_in_merge_order_and_names_what_it_missed` | 1.61 | 0.02 | 1.58 (23) |
| `Test_module::test_merge_order_of_local_specs_refuses_a_history_git_did_not_print` | 1.60 | 1.40 (a `shared_repo` copy) | 0.20 (5) |
| `Test_report::test_the_git_calls_do_not_grow_with_the_plans_read` | 1.52 | 0.94 (a `_removals_world` build) | 0.58 (12) |
| `Test_apply::test_shared_mode_asks_gh_for_no_note_it_cannot_read` | 1.25 | 0.03 | 1.22 (20) |
| `Test_main::test_local_specs_are_listed_in_the_order_their_pull_requests_merged` | 1.22 | 0.11 | 1.11 (13) |

The lists differ from run to run (the three `slowest` lines of each module), as the cases that carry a build or a slow copy move with the split. What stays is that each of the ten slowest cases of `test_chain_check.py` in r1 and in r2 starts 15 to 58 counted processes in its `call`.

### Where the `call` seconds go (D7's large share)

**Executed**: the `call` lines of `checks.py`.

- **The cases that start no process cost almost nothing.** `test_chain_check.py` has 107 such cases and `test_settle.py` 50, together 1.4 s to 2.0 s and 1.1 s to 1.8 s in the three runs.
- **The cases' `call` seconds follow the counted processes.** A least-squares line of a case's `call` seconds on its counted processes gives 0.0645, 0.0663 and 0.0824 s a process for `test_chain_check.py` (r1, r2, r3; correlation 0.68, 0.66, 0.75) and 0.0599, 0.0559 and 0.0668 for `test_settle.py` (0.96, 0.78, 0.85). That is the price of a process start on the Windows leg, with whatever else a case does in step with it.
- **Two groups in `test_chain_check.py` are priced differently.** 23 cases start a `python` process. They cost 81.9, 82.2 and 88.0 s in the three runs, 27.3% of the median run's total, and are 19 cases of `Test_records`, 2 of `Test_module`, 1 of `Test_main` and 1 of `Test_parity_readers`. The 19 of `Test_records` run the check as `python chain_check.py` through `entry` in `tests/skills/test_chain_check.py` (read: each of that class's ten test functions calls `entry`); the other four start `python` by other calls, which this phase did not read. The 19 of `Test_records` alone cost 75.5, 77.3 and 82.1 s, 4.1 s a case and 0.25 s for each process counted in them, against 0.5 s to 0.7 s a case and 0.058 s a process for the other 299 cases (their line gives 0.0557, 0.0578 and 0.0739 s). The `python` process starts the check, and the check starts its own `git` processes, which the aid does not count. This record cannot split the 4.1 s into the interpreter's start, the check's own processes and the case's own `git` commands.
- **`test_settle.py` fits the line best.** Its 182 cases that start no `python` process cost 51.9, 55.8 and 65.4 s for 844 counted processes (0.060, 0.056, 0.067 s a process). The one case that starts a `cmd` process, `Test_module::test_the_command_is_reachable_by_the_name_a_document_gives_it`, cost 0.31 s in r1 and 3.59 s and 3.35 s in r2 and r3 for the same process, so a single process start on the leg varies tenfold between runs.

### Recommendations (A3)

D7 names `call` of each module as the large share, so there are two recommendations, and the first is two changes. The seconds saved are the median run's: r2 for `test_chain_check.py`, r1 for `test_settle.py`. No change is recommended for the builds (7.2% and 12.4%) or the copies (8.5% and 9.7%), which D7 does not call large. A build is counted once for each worker, so a leg with fewer workers would build less, and that is a different change from the module's code. The drafts below carry the figures.

1. **`test_chain_check.py`, `call`, the 19 cases of `Test_records`: run the check in the case's own process only where the case needs a process, and measure the rest.** The median run charges them 77.3 s, 25.7% of the module's total (r1: 28.5%, r3: 23.2%). The ceiling of the saving is 66.4 s, which is their cost less 19 cases at the 0.573 s the module's other 303 cases cost on average in `call`. The floor is not given by this record, since the interpreter's start, the check's own `git` processes and the case's own `git` commands are not split.
2. **`test_chain_check.py`, `call`, the other 299 cases: start fewer `git` processes.** They cost 168.7 s in the median run, 56.0% of the total, for 2,716 counted processes at a fitted 0.0578 s. Each 100 processes the cases and the check start less saves about 5.8 s in the median run, and 5.6 s to 7.4 s over the three.
3. **`test_settle.py`, `call`: start fewer `git` processes.** The 182 cases that start no `python` process cost 51.9 s in the median run (r1), 75.0% of the total, for 844 processes at a fitted 0.060 s. Each 100 processes fewer saves about 6.0 s in the median run, and 5.6 s to 6.7 s over the three. `Test_main`'s 84 cases carry 28.3 s of it with 465 processes.

A later run shows the saving of each from the union alone, so no aid is needed: the sum of the entries with the case's prefix in the `test-durations` artifact of a `workflow_dispatch` run or of the newest push run on `main`, read as the issue drafts say. An entry holds a case's setup, call and teardown, so each draft's later-run baseline is a union sum, which `union.py` prints for the three runs, and not the `call` seconds above it.

### Issue drafts (H5)

Opening them waits for a person (Q1 of `frame/questions.md`).

**Draft 1**

Title: `perf: the 19 Test_records cases of test_chain_check.py run the check as a process of their own and cost 4.1 s each on the Windows leg`

Body:

> `tests/skills/test_chain_check.py` takes 301.2 s on the Windows leg in the median of three runs of #1605's measurement (264.7 s, 301.2 s and 353.3 s), and 250.9 s of it is the cases' own work. The 19 cases of `Test_records` take 77.3 s of that, 25.7% of the module's total (23.2% to 28.5% over the three runs), for 306 counted processes. That is 4.1 s a case and 0.25 s for each process counted in them, against 0.57 s a case and 0.058 s a process for the module's other cases.
>
> Each of the 19 runs the check as `python chain_check.py` through `entry`, after `small_pass` and `confirming` have run about 15 `git` commands, commits among them, on a copy of the module's branch. The process the case starts is counted, and the `git` processes the check then starts are not, so the measurement cannot say what the 4.1 s is made of.
>
> The change has two steps. First, time one case on the Windows leg in three parts: the `git` commands that build the state, the interpreter's start, and the check's own `git` processes, by `GIT_TRACE2_PERF` or a `git` shim on `PATH`. Then, for the cases whose point is the check's decision and not the process boundary, call `chain.main` in process as the module's other cases do, and keep one or two cases that run `entry`.
>
> The saving is at most 66.4 s of the median run, which is the cases' cost less 19 cases at the module's average of 0.573 s. The measurement gives no lower bound.
>
> A later run shows it: the sum of the `tests/skills/test_chain_check.py::Test_records::` entries in the `test-durations` artifact of a `workflow_dispatch` run of `tests`, against 83.9 s here (81.0 s, 83.9 s and 87.6 s over the three runs). An entry of the artifact holds a case's setup and teardown beside its `call`, so this sum is not the 77.3 s of `call` above. The command is `python3 -I -c` over `.test_durations` as `gh run download <run id> -n test-durations` writes it.

**Draft 2**

Title: `perf: the 299 other cases of test_chain_check.py spend 169 s on the Windows leg, in step with the git processes they start`

Body:

> In the median of #1605's three runs, the 299 cases of `tests/skills/test_chain_check.py` that do not run the check as a process of their own cost 168.7 s of `call`, 56.0% of the module's 301.2 s total, for 2,716 counted `git` processes. A least-squares line of a case's seconds on its processes gives 0.0578 s a process (0.0557 s to 0.0739 s over the three runs), and the 107 cases that start no process cost 1.4 s together.
>
> The change is to start fewer `git` processes, in the cases' setup of state and in what `chain.main` reads: `Test_main`'s 63 cases start 1,334 of them for 70.5 s (r2). #1603 cut one run's count from 105 to 39 and the module's count did not move, so the next cut is of the cases' own commits and of the reads one run repeats, which a count by `git` subcommand would name first.
>
> Each 100 processes fewer saves about 5.8 s in the median run, 5.6 s to 7.4 s over the three. The measurement does not say how many can go.
>
> A later run shows it by the union alone: the module's total in the `test-durations` artifact less the `Test_records::` entries, against 217.4 s here (183.7 s, 217.4 s and 265.7 s over the three runs). That figure holds the 303 cases outside `Test_records`, the four other cases that start `python` among them, and each case's setup and teardown beside its `call`, so it is not the 168.7 s of `call` above.

**Draft 3**

Title: `perf: test_settle.py spends 52 s of its 69 s on the Windows leg in the git processes its cases start`

Body:

> In the median of #1605's three runs, `tests/skills/test_settle.py` takes 69.2 s (67.6 s to 78.0 s). Its cases' own work is 52.95 s of that in the median run, 76.5% of the total, and the 182 cases that start no `python` process cost 51.9 s for 844 counted `git` processes, a fitted 0.060 s each (0.056 s to 0.067 s over the three runs). The 50 cases that start no process cost 1.1 s together. `Test_main`'s 84 cases carry 28.3 s of it with 465 processes, and `test_asks_git_each_read_once_in_a_run` alone starts 45 for 2.5 s.
>
> The change is to start fewer `git` processes in `settle`'s reads and in the cases' setup of state. Each 100 processes fewer saves about 6.0 s in the median run, 5.6 s to 6.7 s over the three. The measurement does not say how many can go. A `cmd` process of `test_the_command_is_reachable_by_the_name_a_document_gives_it` cost 0.31 s in one run and 3.35 s to 3.59 s in the other two, so a floor on one process of the leg moves tenfold between runs, and a saving of seconds under that spread needs the three-run median.
>
> A later run shows it by the union alone: the module's total in the `test-durations` artifact, against 69.2 s here (the median of 69.2 s, 67.6 s and 78.0 s).

### The removal (A7) and the checks of the phase

The removal list of `phase-1.md` was taken whole, in `5a7dd7cc5`: `tests/phase_clock.py` is deleted, `tests/conftest.py` and `tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py` are restored to their text at `7a86a7be3` with `git checkout 7a86a7be3 --`, and the `env:` key, the comment above it and the upload step of `.github/workflows/test.yml` went with the same restore. No case is written new, because the commit only removes and restores, and the cases that prove the restored files are the ones the base already holds (*The narrow command still has to be able to fail*).

- **Executed**: `git grep -n phase_clock -- . ':!agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go'` printed nothing (exit 1).
- **Executed**: `git diff --name-only 7a86a7be3 -- . ':!agentory/threads/1796199286-where-the-windows-seconds-of-two-modules-go'` printed `.github/workflows/test.yml` and nothing else, and `git diff 7a86a7be3 -- .github/workflows/test.yml | grep '^[+-]' | grep -v '^+++\|^---' | grep -v '^+ *#'` printed nothing, so the file's diff changes comment lines alone (A7). The release branch has not been merged into this one since `7a86a7be3`.
- **Executed**: `bin/test tests/behaviour tests/text tests/skills/test_deferral_check.py tests/test_workflows.py tests/test_conftest.py tests/test_censuses.py tests/test_run_tests.py -q` after the removal: 1444 passed, 16 skipped, 0 failed. The two failures of the same set at phase 1's close, the case the aid made two upload steps and the overview case, pass: the first because its file is the base's text again, the second since `gaps.md` stands.
- **Executed**: the comment of A8, in `.github/workflows/test.yml` above the Windows entries, states each fact of H4: the sum of setup, call and teardown with the 600 s exclusion, a build for each worker that runs a case asking for it, and the `--durations=50` table of single phases. The workflow's text changes by comment lines only, so no leg, step or command runs differently. **Read** for the claim about pytest-split 0.11.0: it is G4's, and this phase did not open the wheel again.
- **Not run**: `actionlint` is not installed on this machine, and the change is comment lines. `ruff` has nothing to check, since no Python file differs from the base.
- **Mutation**: no unit of this phase adds behaviour, so no `agentic mutate` run is owed.
