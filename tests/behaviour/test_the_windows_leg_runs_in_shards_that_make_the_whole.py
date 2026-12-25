"""The Windows leg runs in shards whose union is the whole suite (#841).

The Windows leg runs in four shards (#841); ubuntu and macOS each run as
one job. macOS's whole suite finishes inside the slowest Windows shard, so a
shard of it would shorten no run (#1486).

`pytest-split` divides the suite by each case's duration, read from the
`.test_durations` the shard downloaded before its pytest line,
and every shard runs the group its matrix entry names. One job, `division`,
restores the newest cached file once for each run and hands it to every
shard as the artifact `division-durations` (#2136), so the shards of a run
divide by one file in the first attempt and in a rerun of one of them. Where
no cache matches, the file holds an empty object and `pytest-split` divides
by count, which unbalances the shards and drops no case. A shard that cannot
download the file fails. The file is measured on the
Windows leg and divides it alone, and no id carries the interpreter's path,
a key no other runner writes.
What decides whether a leg's union is the suite is the matrix itself: a
group named twice runs twice and a group named by no entry runs nowhere, and
nothing on the runner says so -- each shard passes. So the matrix is read
here, as `tests/workflows.py#load` parses it, and a matrix whose entries
would not be its jobs is refused: `include:` is the only key of the matrix
of each job that runs the suite, every entry of a sharded system is a shard
of that system's count `K` in `SHARDED`, its groups are exactly 1 to `K`
once each, every other entry carries no split, and the pytest line hands
the split to pytest, with `--dist worksteal` for a shard and for no other
leg (#2154).

Every run that runs the Windows leg measures the file as well (#931). Each
Windows entry carries `store`, the pytest line hands it to pytest after the
split, and pytest-split then writes that shard's own session to
`.test_durations`; a step uploads it as the shard's part, and the `durations` job unions the four parts through
`.github/scripts/durations_union.py` into the `test-durations` artifact. A
part nobody uploads, or one that is the union the shard was handed, makes a
union that is not the suite, so the cases below hold the entries, the line,
the step and the job to that shape, and `tests/github/test_durations_union.py`
drives the script over fixture parts.

The union is kept in `actions/cache`, not in the tree (#1486). A run that is
no pull request's saves it under a key of its own, and the `division` job
restores the newest key that shares its prefix; no file ages, because every
push to `main` writes a new one, and pytest-split prices only the cases it
collects. The cases below hold the save and the restore to one path and one
prefix.
"""

import json
import os
import re
import sys

import pytest
from conftest import COLLECTED_NODE_IDS, ROOT, posix_row_shell_or_skip
from workflows import bare, load, pytest_jobs

# No TARGET: its cases read every node id the suite collects, and hold the shards across .github/workflows/test.yml and .github/scripts/durations_union.py.


TEST = ".github/workflows/test.yml"
SUITE = os.path.join(ROOT, "tests")

# What a storing shard hands pytest, and the one system whose shards store:
# the file is the Windows leg's (#864 D, #874), so a part priced anywhere
# else would mix two systems' prices in one file.
STORE = "--store-durations --clean-durations"
STORING = "windows-latest"

# The union runs where the `pytest` job ran, which holds the Windows shards
# the parts come from: the script refuses a union with no part (#1822), so a
# run whose `pytest` job `version-only` skipped runs no `durations` job.
DURATIONS_IF = "${{ !cancelled() && needs.pytest.result != 'skipped' }}"

SPLIT = re.compile(r"--splits (\d+) --group (\d+)")

# Each sharded operating system and its count of shards. A system not named
# here runs the whole suite as one job and carries no split.
SHARDED = {"windows-latest": 4}


def job(name):
    """The `test.yml` job NAME, as `tests/workflows.py#load` reads it."""
    return load(TEST)["jobs"][name]


def entries_of(name, found):
    """The `include:` entries of FOUND, the `test.yml` job NAME, each one job.

    GitHub runs each entry as a job of its own only where `include:` is the
    matrix's only key: beside a base axis an entry is merged into the axis'
    combinations, and an `exclude:` takes combinations away, so three shards
    can become fewer jobs while every entry still reads as a shard. A matrix
    with another key is refused here, naming the job and the keys."""
    matrix = found["strategy"]["matrix"]
    assert list(matrix) == ["include"], (
        f"`{name}`: a `matrix:` key beside `include:` changes which jobs the "
        f"entries are: {sorted(matrix)}"
    )
    return matrix["include"]


def matrix_entries():
    """The `pytest` job's `include:` entries, where the shards stand."""
    return entries_of("pytest", job("pytest"))


def suite_entries():
    """`(job name, entry)` for each `include:` entry of every `test.yml` job
    that runs the suite: the legs stand in two jobs (#1516), and an entry of
    either is one job only where its matrix is `include:` alone."""
    jobs = pytest_jobs(load(TEST))
    assert jobs, "no job of test.yml runs pytest"
    return [(name, e) for name, found in jobs.items() for e in entries_of(name, found)]


def test_every_group_of_each_sharded_leg_runs_exactly_once():
    entries = matrix_entries()
    for system, k in SHARDED.items():
        legs = [e for e in entries if e.get("os") == system]
        found = [SPLIT.fullmatch(e.get("split", "")) for e in legs]
        assert legs and all(found), f"a {system} leg that is not a shard: {legs}"
        counts = {int(m.group(1)) for m in found}
        assert counts == {k}, (
            f"the {system} shards say {sorted(counts)} shards, and the leg has {k}"
        )
        groups = sorted(int(m.group(2)) for m in found)
        assert groups == list(range(1, k + 1)), (
            f"{system} groups {groups} of {k}: a group named twice runs twice, "
            "and one named by no entry runs nowhere"
        )
    # Every other entry of every job that runs the suite, those of
    # `pytest-wide` and `pytest-macos` among them, carries no split. Seen red
    # with a split added to the macOS entry (#1516).
    others = [(n, e) for n, e in suite_entries() if e.get("os") not in SHARDED]
    assert others and not any("split" in e for _, e in others), others


def test_the_pytest_line_hands_the_split_to_pytest():
    """The split, then the store (#931): pytest-split reads both, and the
    store is about the session the split leaves, so it follows it. Before
    them a shard, and no other leg, gets `--dist worksteal` (#2154): the
    expression is empty where the entry has no split, no pytest line names
    `--dist` outside it, and no matrix entry holds it, where it would
    lengthen the leg's job name."""
    runs = [
        bare(step["run"])
        for step in job("pytest")["steps"]
        if bare(step.get("run", "")).startswith("pytest ")
    ]
    assert len(runs) == 1, runs
    # The three matrix expressions the runner expands at the end of the pytest
    # line: the shard's `--dist`, the split, and the store after it.
    assert runs[0].endswith(
        " ${{ matrix.split && '--dist worksteal' }}"
        " ${{ matrix.split }} ${{ matrix.store }}"
    ), runs[0]
    assert runs[0].count("--dist") == 1, runs[0]
    # `pytest-wide` runs these steps too: its `--dist` is that expression's,
    # which its entries, with no split, expand to nothing.
    lines = [
        bare(step["run"])
        for found in pytest_jobs(load(TEST)).values()
        for step in found["steps"]
        if bare(step.get("run", "")).startswith("pytest ")
    ]
    rest = [
        run.replace("${{ matrix.split && '--dist worksteal' }}", "") for run in lines
    ]
    assert rest and not any("--dist" in run for run in rest), rest
    held = [e for _, e in suite_entries() if "--dist" in " ".join(map(str, e.values()))]
    assert not held, held


def test_the_windows_entries_store_and_the_other_entries_do_not():
    """S1 of work item 1791876667. A Windows entry without `store` leaves its
    group out of every union, and a `store` anywhere else prices the file on
    a second system. The entries of every job that runs the suite are read
    for the second (#1516): seen red with a `store` added to `pytest-wide`'s
    ubuntu entry."""
    entries = matrix_entries()
    windows = [e for e in entries if e.get("os") == STORING]
    assert windows, entries
    assert all(e.get("store") == STORE for e in windows), windows
    others = [(n, e) for n, e in suite_entries() if e.get("os") != STORING]
    assert others and not any("store" in e for _, e in others), others


def uploads(steps):
    """`(index, step)` of each of STEPS that uploads an artifact."""
    return [
        (i, step)
        for i, step in enumerate(steps)
        if step.get("uses", "").startswith("actions/upload-artifact@")
    ]


def test_the_upload_step_runs_always_and_only_where_store_is_set():
    """S1. `always()`: a shard with a red case still wrote its part, and
    without it the part is skipped. `matrix.store != ''`: anywhere else the
    file is the union the shard was handed, which the union reads as every id
    in two parts. `include-hidden-files`: the action skips a name starting with a
    dot, and uploads nothing. Seven days and `overwrite` (round 1's 🟡 1):
    re-running failed jobs re-runs the `durations` job, which reads every
    part again, so a part is kept as long as the union it makes, and the
    re-run shard's part replaces the one its first attempt uploaded."""
    steps = job("pytest")["steps"]
    (pytest_at,) = [
        i for i, step in enumerate(steps) if "pytest tests/" in step.get("run", "")
    ]
    found = uploads(steps)
    assert len(found) == 1, found
    at, step = found[0]
    assert at > pytest_at, "the part is uploaded before pytest wrote it"
    assert step.get("if") == "always() && matrix.store != ''", step
    fields = step.get("with", {})
    assert fields.get("path") == ".test_durations", fields
    assert fields.get("include-hidden-files") == "true", fields
    assert fields.get("name") == "test-durations-${{ strategy.job-index }}", fields
    assert fields.get("retention-days") == "7", fields
    assert fields.get("overwrite") == "true", fields


def union_step(steps):
    """`(index, options)` of the one of STEPS that runs the union script,
    its options being each `--name` word and the word after it. A `--name`
    with no value after it, such as a bare flag, is refused: paired off, it
    would be dropped as a last word or would shift every pair after it."""
    (at,) = [
        i for i, step in enumerate(steps) if "durations_union.py" in step.get("run", "")
    ]
    words = bare(steps[at]["run"]).split()
    assert words[:2] == ["python", ".github/scripts/durations_union.py"], words
    names, values = words[2::2], words[3::2]
    assert (
        len(names) == len(values)
        and all(name.startswith("--") for name in names)
        and not any(value.startswith("--") for value in values)
    ), f"the union step passes an option with no value after it: {words[2:]}"
    return at, dict(zip(names, values, strict=True))


def test_the_durations_job_needs_pytest_and_runs_where_pytest_ran_unless_cancelled():
    """S2. Without `needs: pytest` the job runs before any part exists; with
    `success()`, the default, one red case anywhere loses the run's reading.
    #1822: a run whose `pytest` job was skipped runs no `durations` job, since
    no part exists to union and the script refuses none.
    It downloads what the shards uploaded, unions as many parts as entries
    store, and uploads the union as `test-durations`, which the release
    table downloads. S3 of #1486: the union step's command is the parts, the
    count and the output, and nothing reads a file's age."""
    durations = job("durations")
    assert durations.get("needs") == "pytest", durations
    assert durations.get("if") == DURATIONS_IF, durations
    assert durations.get("runs-on") == "ubuntu-latest", durations
    steps = durations["steps"]
    (download,) = [
        step.get("with", {})
        for step in steps
        if step.get("uses", "").startswith("actions/download-artifact@")
    ]
    shard = uploads(job("pytest")["steps"])[0][1].get("with", {})
    pattern = download.get("pattern", "")
    assert pattern.endswith("-*") and shard["name"].startswith(pattern[:-1]), (
        pattern,
        shard["name"],
    )
    _, opts = union_step(steps)
    assert sorted(opts) == ["--count", "--out", "--parts"], (
        f"the union step passes {sorted(opts)}: a file's age is no input (#1486)"
    )
    stores = [e for e in matrix_entries() if "store" in e]
    assert opts["--count"] == str(len(stores)), (opts, len(stores))
    assert opts["--parts"] == download.get("path"), (opts, download)
    ((_, step),) = uploads(steps)
    out = step.get("with", {})
    assert out.get("name") == "test-durations", out
    assert out.get("path") == opts["--out"], (out, opts)
    assert out.get("include-hidden-files") == "true", out
    assert out.get("overwrite") == "true", (
        "a re-run attempt's union is refused under the name its first attempt uploaded"
    )


def cache_step(steps, action):
    """The one of STEPS that uses `actions/cache/<action>`."""
    (step,) = [
        step
        for step in steps
        if step.get("uses", "").startswith(f"actions/cache/{action}@")
    ]
    return step


# What a run that is no pull request's keeps its union for, and what a pull
# request's keeps it for: the release table downloads the tag's push run's
# union (#1486 S4).
RETENTION = "${{ github.event_name == 'pull_request' && 7 || 90 }}"


def test_a_run_that_is_no_pull_request_saves_the_union_and_the_division_job_restores_it():
    """S4 of #1486. The `durations` job saves the union it wrote to the
    cache on every run that is no pull request's, under a key of its own per
    attempt, since a key is immutable; a pull request's cache would reach no
    other pull request. The `division` job restores the newest key the save's
    prefix opens. Both steps name one path. The upload keeps a push run's
    union as long as the release table reads it."""
    steps = job("durations")["steps"]
    union_at, out = union_step(steps)
    save = cache_step(steps, "save")
    assert steps.index(save) > union_at, "the union is saved before it is written"
    # The condition the runner evaluates on the save step: a run that is no
    # pull request's, and a union file that exists.
    assert "github.event_name != 'pull_request'" in save.get("if", ""), save
    assert f"hashFiles('{out['--out']}') != ''" in save.get("if", ""), save
    ((_, upload),) = uploads(steps)
    assert upload["with"].get("retention-days") == RETENTION, upload

    restore = cache_step(job("division")["steps"], "restore")
    saved, restored = save["with"], restore["with"]
    assert saved.get("path") == restored.get("path") == out["--out"], (saved, restored)
    prefix = restored.get("restore-keys", "")
    assert prefix and saved.get("key", "").startswith(prefix), (saved, restored)
    # The expression in the save's key the runner expands per attempt, since
    # a cache key is immutable.
    assert "github.run_attempt" in saved["key"], saved


# The two ways a step restores a cache: the action whole, which also saves,
# and its restore half.
RESTORES = ("actions/cache@", "actions/cache/restore@")


def pytest_line_at(steps):
    """The index of the one of STEPS that runs pytest."""
    (at,) = [
        i
        for i, step in enumerate(steps)
        if bare(step.get("run", "")).startswith("pytest ")
    ]
    return at


def downloads(steps):
    """`(index, step)` of each of STEPS that downloads an artifact."""
    return [
        (i, step)
        for i, step in enumerate(steps)
        if step.get("uses", "").startswith("actions/download-artifact@")
    ]


def test_one_job_restores_the_file_and_each_split_shard_downloads_it():
    """S1 of #2136. Where each shard restored the cache itself, a cache saved
    between two shards' starts gave them two files, and a case fell between
    them under a passing `broad gate`. So one job of the workflow restores a
    cache, that job is `division`, it is one job and no matrix, it runs
    wherever `pytest` runs, `pytest` waits for it, and each split shard
    downloads what it uploads, into the directory the pytest line runs in,
    before that line."""
    jobs = load(TEST)["jobs"]
    restoring = [
        name
        for name, found in jobs.items()
        for step in found.get("steps", [])
        if step.get("uses", "").startswith(RESTORES)
    ]
    # `pytest-wide` runs the steps of `pytest` through the alias, so a restore
    # among them names both here.
    assert restoring == ["division"], restoring
    division, shards = jobs["division"], jobs["pytest"]
    assert "strategy" not in division and "name" not in division, division
    assert division.get("runs-on") == "ubuntu-latest", division
    assert division.get("needs") == "version-only", division.get("needs")
    assert division.get("if") == shards.get("if"), (division.get("if"), shards["if"])
    assert "division" in shards.get("needs", []), shards.get("needs")
    ((_, upload),) = uploads(division["steps"])
    assert "if" not in upload, upload
    assert division["steps"].index(cache_step(division["steps"], "restore")) < (
        division["steps"].index(upload)
    ), "the file is uploaded before it is restored"
    ((at, download),) = downloads(shards["steps"])
    assert download.get("with") == {"name": upload["with"]["name"]}, (
        f"the shard downloads something else, or into another directory: {download}"
    )
    assert at < pytest_line_at(shards["steps"]), "downloaded after the split"


def test_a_shard_rerun_alone_finds_the_first_attempts_file():
    """S2 of #2136. A rerun of one shard does not rerun `division`, so the
    name it downloads by is the one the first attempt uploaded under, with no
    attempt number or other expression in it. A rerun of the whole run runs
    `division` again, which overwrites. The name stays outside the pattern
    the `durations` job downloads the shards' parts by, or the union reads
    the file as a part."""
    ((_, upload),) = uploads(job("division")["steps"])
    fields = upload["with"]
    assert "${{" not in fields.get("name", "${{"), fields
    assert fields.get("overwrite") == "true", fields
    assert fields.get("path") == ".test_durations", fields
    assert fields.get("include-hidden-files") == "true", fields
    assert fields.get("if-no-files-found") == "error", fields
    assert fields.get("retention-days") == "7", fields
    ((_, parts),) = downloads(job("durations")["steps"])
    pattern = parts["with"]["pattern"]
    assert not fields["name"].startswith(pattern.rstrip("*")), (fields, pattern)


def test_a_shard_that_cannot_download_the_file_fails_before_its_pytest_line():
    """S3 of #2136. The download's one condition is that the entry has a
    split, and nothing lets it fail quietly, so a shard with no file stops
    there and runs no case under a division the other shards do not share.
    `pytest` keeps a status function in its `if:`, so a failed `division`
    fails the shards rather than skipping the job."""
    shards = job("pytest")
    ((_, download),) = downloads(shards["steps"])
    assert download.get("if") == "matrix.split != ''", download
    assert "continue-on-error" not in download, download
    assert "continue-on-error" not in shards, shards
    assert shards.get("if") == (
        "${{ !cancelled() && needs.version-only.outputs.skip != 'true' }}"
    ), shards.get("if")


@pytest.mark.parametrize(
    "restored",
    [None, '{"tests/test_a.py::test_one": 1.5}'],
    ids=["no-cache", "restored"],
)
def test_the_division_job_hands_over_an_empty_object_where_nothing_was_restored(
    restored, tmp_path
):
    """S4 of #2136. No cache matches, it was evicted, or the service answers
    nothing: the job still passes and uploads an empty object, which
    pytest-split reads as no file, so every shard divides by count and no
    case is dropped. A restored file is left as it is. The case runs the
    job's own script between the restore and the upload."""
    run = posix_row_shell_or_skip()
    steps = job("division")["steps"]
    restore = cache_step(steps, "restore")
    assert "fail-on-cache-miss" not in restore.get("with", {}), restore
    ((upload_at, _),) = uploads(steps)
    (write,) = [
        step for step in steps[steps.index(restore) + 1 : upload_at] if "run" in step
    ]
    assert "if" not in write, write
    path = tmp_path / ".test_durations"
    if restored is not None:
        path.write_text(restored, encoding="utf-8")
    done = run(
        write["run"],
        cwd=tmp_path,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert done.returncode == 0, done.stderr
    found = json.loads(path.read_text(encoding="utf-8"))
    assert found == json.loads(restored or "{}"), found


def collects_the_suite(args, invocation_dir, rootdir):
    """True when an invocation collected the whole suite under node ids the
    durations file can be read against: the root is the repository's, so ids
    start `tests/`, and a path it collected (`config.args`, which pytest
    fills with the invocation directory when none was named) is the
    repository or its `tests` directory."""
    if os.path.realpath(rootdir) != os.path.realpath(ROOT):
        return False
    whole = {os.path.realpath(ROOT), os.path.realpath(SUITE)}
    for arg in args:
        if os.path.realpath(os.path.join(str(invocation_dir), str(arg))) in whole:
            return True
    return False


def test_only_the_suite_or_the_repository_is_the_whole_collection():
    assert collects_the_suite(["tests"], ROOT, ROOT)
    assert collects_the_suite(["tests/"], ROOT, ROOT)
    assert collects_the_suite([ROOT], ROOT, ROOT)
    assert collects_the_suite([SUITE], SUITE, ROOT)
    module = os.path.join("tests", "behaviour", os.path.basename(__file__))
    assert not collects_the_suite([module], ROOT, ROOT)
    assert not collects_the_suite([module + "::test_x"], ROOT, ROOT)
    assert not collects_the_suite([SUITE], SUITE, SUITE)


def test_no_collected_id_carries_the_interpreters_path(request):
    """An id holding `sys.executable` is a key no other runner writes, so a
    union measured on one runner leaves it unpriced on a runner whose
    interpreter stands elsewhere."""
    config = request.config
    if not collects_the_suite(
        config.args, config.invocation_params.dir, config.rootpath
    ):
        pytest.skip(
            "the suite was not collected; run `bin/test tests -q -k "
            "test_no_collected_id_carries_the_interpreters_path`"
        )
    collected = getattr(request.session, COLLECTED_NODE_IDS)
    bad = [node for node in collected if sys.executable in node]
    assert not bad, f"{len(bad)} collected ids carry {sys.executable}: {bad[:3]}"
