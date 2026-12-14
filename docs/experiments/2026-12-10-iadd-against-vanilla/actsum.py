"""actsum.py: active and test minutes for each side of #1940, summed over a side's sessions and sub-agents.

Run from the scratch directory that holds the run directories (van<n>, lean<n>, iadd<n>,
crV2, crA2). Each transcript is read by active.py, where a spawn counts as a wait and the
sub-agent's own time comes from its own transcript."""

import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def transcript(run_json):
    sid = _json(run_json)["session_id"]
    return glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))[0]


def transcripts(run_dir, names):
    mains = [transcript(os.path.join(run_dir, name)) for name in names]
    subs = [
        s for m in mains for s in glob.glob(m[: -len(".jsonl")] + "/subagents/*.jsonl")
    ]
    return mains + subs


def side_files(run_dir):
    if os.path.basename(run_dir).startswith("lean"):
        names = ["design.json", "build.json", "review.json", "fix.json"]
        names += [
            os.path.basename(f) for f in glob.glob(os.path.join(run_dir, "*.cut.json"))
        ]
    else:
        names = ["run.json"]
    return transcripts(run_dir, names)


def minutes(paths):
    args = [f"x{i}={p}" for i, p in enumerate(sorted(set(paths)))]
    out = subprocess.run(
        [sys.executable, os.path.join(HERE, "active.py"), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout
    active = tests = 0.0
    for line in out.splitlines()[2:]:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0].startswith("x"):
            tests += float(cells[3])
            active += float(cells[7])
    return active, tests


# exempt from entry_point: a measurement script a person runs by hand over transcripts, not a shipped entry point
if __name__ == "__main__":
    for run_dir in sys.argv[1:]:
        a, t = minutes(side_files(run_dir))
        print(f"{os.path.basename(run_dir)}: active {a:.0f} min, tests {t:.0f} min")
