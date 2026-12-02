"""`skills/verify/scripts/gate_pieces.py`, one class per function. The module
holds what every part of the gate shares, and none of its units had a case of
its own in `tests/skills/test_broad_gate.py`: the gate's cases ran them
through `main` and `gate`."""

import pathlib

import conftest
from conftest import census_case, load_module

TARGET = "skills/verify/scripts/gate_pieces.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_pieces_under_test")


test_census = census_case(TARGET)
