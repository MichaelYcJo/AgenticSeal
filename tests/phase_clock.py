"""A measuring aid for #1605: the seconds of each phase of each case, split by
fixture, and the child processes each phase and each fixture started.

It is a pytest plugin that `tests/conftest.py` loads where the environment
variable `PHASE_CLOCK_OUT` names a file, and nowhere else. The work item that
adds it takes it out again, so nothing here is a mechanism the suite keeps.

The record is JSON Lines, one object for each report of a run's setup, call
or teardown phase, written by the process that holds the reports (the
controller under xdist, the one process otherwise):

    nodeid, when, worker, start, stop, duration, outcome,
    children   {program: count} for the phase,
    fixtures   [{name, scope, seconds, children}] for a setup, in the order
               each was built.

`start`, `stop` and `duration` are the report's own. A fixture's `seconds`
leave out the fixtures it requests as arguments, which pytest builds before
the hook runs, and the fixtures it requests by `getfixturevalue` inside its
own function, which are subtracted. A fixture already built for its scope
runs no hook, so it appears only in the setup that built it. `worker` is the
xdist worker's id, or `main` where there is none. A program is the base name
of the first word of what `subprocess.Popen` was handed, lowercased and
without `.exe`. A child started by `os.system`, `os.spawn*`, `os.fork` or
asyncio is not counted.
"""

import collections
import json
import os
import subprocess
import time

import pytest

OUT = "PHASE_CLOCK_OUT"

# The current phase's children, and the stack of fixtures whose function is
# running: a child counts for the innermost fixture and for the phase.
_phase = collections.Counter()
_stack = []
_built = []
_phases = {}


def _program(args):
    """The program NAME's base name, lowercased, without `.exe`."""
    if isinstance(args, (str, bytes, os.PathLike)):
        text = os.fsdecode(args).lstrip()
        if text[:1] in ("'", '"'):
            first = text[1:].split(text[0])[0]
        else:
            first = (text.split() or [""])[0]
    else:
        args = list(args)
        first = os.fsdecode(args[0]) if args else ""
    base = first.replace("\\", "/").rsplit("/", 1)[-1].lower()
    return base[:-4] if base.endswith(".exe") else base


_popen_init = subprocess.Popen.__init__


def _counting_init(self, args, *rest, **kwargs):
    name = _program(args)
    _phase[name] += 1
    if _stack:
        _stack[-1]["children"][name] += 1
    return _popen_init(self, args, *rest, **kwargs)


def pytest_configure(config):
    subprocess.Popen.__init__ = _counting_init


def pytest_unconfigure(config):
    subprocess.Popen.__init__ = _popen_init


@pytest.hookimpl(wrapper=True)
def pytest_fixture_setup(fixturedef, request):
    frame = {"children": collections.Counter(), "inner": 0.0}
    _stack.append(frame)
    start = time.perf_counter()
    try:
        return (yield)
    finally:
        elapsed = time.perf_counter() - start
        _stack.pop()
        if _stack:
            _stack[-1]["inner"] += elapsed
        _built.append(
            {
                "name": fixturedef.argname,
                "scope": fixturedef.scope,
                "seconds": elapsed - frame["inner"],
                "children": dict(frame["children"]),
            }
        )


def _phase_wrapper(when):
    @pytest.hookimpl(wrapper=True, tryfirst=True)
    def hook(item):
        _phase.clear()
        _built.clear()
        try:
            return (yield)
        finally:
            _phases[when] = (dict(_phase), list(_built))

    hook.__name__ = f"pytest_runtest_{when}"
    return hook


pytest_runtest_setup = _phase_wrapper("setup")
pytest_runtest_call = _phase_wrapper("call")
pytest_runtest_teardown = _phase_wrapper("teardown")


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    children, built = _phases.pop(call.when, ({}, []))
    worker = getattr(item.config, "workerinput", {}).get("workerid", "main")
    report.user_properties.append(
        (
            "phase_clock",
            {
                "worker": worker,
                "children": children,
                "fixtures": built if call.when == "setup" else [],
            },
        )
    )
    return report


def pytest_runtest_logreport(report):
    # Under xdist a worker's own call is the one that runs the hooks above;
    # the controller holds every report and is the one that writes.
    path = os.environ.get(OUT)
    if not path or os.environ.get("PYTEST_XDIST_WORKER"):
        return
    extra = {}
    for name, value in report.user_properties:
        if name == "phase_clock":
            extra = value
    row = {
        "nodeid": report.nodeid,
        "when": report.when,
        "worker": extra.get("worker", "main"),
        "start": report.start,
        "stop": report.stop,
        "duration": report.duration,
        "outcome": report.outcome,
        "children": extra.get("children", {}),
        "fixtures": extra.get("fixtures", []),
    }
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(row) + "\n")
