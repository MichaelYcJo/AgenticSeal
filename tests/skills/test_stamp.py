"""`skills/verify/scripts/stamp.py`, one class per function.

Rebuilt from the code by #942's phase 5. The drawing's units are driven with
rows and cells in the process, and the command with its own `main`, so no
shell runs under them but the one case that runs the command a person types.
The values files are written under a case's own directory. Git runs where the
module asks git: the shared writer over one repository built once for the
module and copied for each case, where a second common directory stands for a
second clone of it, and the write-time writer over that repository and over
one local-mode repository built the same way.
"""

import ast
import collections
import io
import json
import math
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys

import conftest
import pytest
from conftest import (
    census_case,
    git,
    git_out,
    load_module,
    mark_root,
    write,
)
from conftest import commit_everything_as_e as commit
from test_settle import past_the_bound, unanswered

TARGET = "skills/verify/scripts/stamp.py"

ROOT = pathlib.Path(conftest.ROOT)
INSPECTION_TEMPLATE = ROOT / "templates" / "records" / "sdd-inspection.md"
ITEM_NAME = "1799000000-an-item"
ITEM_ID = "1799000000"
INSPECTION = f"agentory/threads/{ITEM_NAME}/inspection.md"
SIGNED = ("-c", "user.name=e", "-c", "user.email=e@example.com")

stamp = load_module(ROOT / TARGET, "stamp_under_test")
chain = stamp._chain_check()

SGR = re.compile(r"\x1b\[[0-9;]*m")
HALF_BLOCKS = ("▀", "▄")
EMPTY = (None, None, None, None)

# The wax seal's fifteen colours the owner approved on 2026-10-31 (#1174) and
# the title's red of `frames.py` (#832), written out so no case reads them
# from the module it checks: the outer edge's dark and its wax, the lip lit,
# dark and its gloss streak, the step ring's dark and lit, the pressed field
# and the drop shadow, then the six the little owl is drawn in.
EDGE_DARK, WAX, WAX_LIT, WAX_DARK, GLOSS = (
    (128, 12, 18),
    (204, 30, 34),
    (240, 92, 84),
    (172, 18, 24),
    (255, 172, 162),
)
STEP_DARK, STEP_LIT, FIELD, DROP = (
    (98, 8, 14),
    (226, 66, 60),
    (150, 16, 22),
    (84, 8, 12),
)
OUTLINE, PUPIL, BODY, BREAST, EYE, BEAK = (
    (90, 8, 12),
    (112, 16, 20),
    (160, 30, 34),
    (186, 38, 42),
    (222, 86, 78),
    (208, 68, 64),
)
FIFTEEN = (
    EDGE_DARK,
    WAX,
    WAX_LIT,
    WAX_DARK,
    GLOSS,
    STEP_DARK,
    STEP_LIT,
    FIELD,
    DROP,
    OUTLINE,
    PUPIL,
    BODY,
    BREAST,
    EYE,
    BEAK,
)
TITLE_RED = (196, 40, 44)
# The owl's letters and the colour each is drawn in, as #857 drew them and
# #1174 keeps them.
OWL_LETTERS = {
    "K": OUTLINE,
    "P": PUPIL,
    "R": BODY,
    "L": BREAST,
    "W": EYE,
    "Y": BEAK,
}
# The twin's letter for each colour: the frame's in lower case, the field
# `.`, and the owl's by the sprite's own letters.
LETTERS = {
    EDGE_DARK: "e",
    WAX: "w",
    WAX_LIT: "h",
    WAX_DARK: "d",
    GLOSS: "g",
    STEP_DARK: "s",
    STEP_LIT: "t",
    FIELD: ".",
    DROP: "y",
    **{colour: letter for letter, colour in OWL_LETTERS.items()},
}

# A panel in the gate's shape, with the result rows a real run carries.
ROWS = [
    ("CLEARED", ""),
    ("tree", "c46fd2d"),
    ("", "feat/12-a-branch"),
    ("base", "1e2bed9  origin/base"),
    None,
    ("suite", "✓ 768 passed · 1 skipped"),
    ("ledger", "✓ 187 ok · 0 drifted · 0 broken"),
    ("chain", "✓ exit 0"),
    ("rounds", "4"),
]
# A panel whose text the disc outgrows, and one that outgrows the disc: the
# shape the gate wrote from #666 to #717, which a pending file may still carry.
SMALL_ROWS = [("CLEARED", ""), ("tree", "aaa1111"), ("", "feat/x"), ("rounds", "2")]
TALL_ROWS = [
    ("CLEARED", ""),
    None,
    ("tree", "aaa1111a"),
    ("", "feat/12-the-branch-n..."),
    ("base", "bbb2222b"),
    ("", "origin/release/v1.2.3"),
    ("item", "#12 . 1799000000"),
    ("gate", "tree 1.2.3"),
    None,
    ("suite", "6621 passed, 11 skipped"),
    ("", "exit 0"),
    ("ledger", "3451 ok"),
    ("", "0 drifted . 0 broken"),
    ("chain", "exit 0"),
    None,
    ("workflow", "4 of 9 not answered"),
    None,
    ("rounds", "2"),
]

# The rows the owner's chosen reference was drawn over (`frames.py`'s `ROWS`
# behind the title row), and the reference itself: the little owl on the red
# wax seal the owner approved on 2026-10-31 (#1174), transcribed from its SGR
# stream by a script that read no line of `stamp.py`. That stream drew
# the disc alone, so the twin's text half is the one #832's reference gave.
# The twin's lines, and the disc's twenty-eight half-rows, each half its
# colour's letter and a space off the disc. The edge wobbles, so column 0 and
# the last half-row stay empty.
REFERENCE_ROWS = [
    ("CLEARED", ""),
    ("tree", "aaa1111a"),
    ("", "feat/12-the-branch-names-the-work-item"),
    ("base", "bbb2222b  origin/release/v1.2.3"),
    ("item", "#12 · 1799000000"),
    ("gate", "tree 1.2.3"),
    None,
    ("suite", "✓ 6621 passed · 11 skipped"),
    ("ledger", "✓ 3451 ok · 0 drifted · 0 broken"),
    ("chain", "✓ exit 0"),
    ("flow", "· 4 of 9 not answered"),
    ("rounds", "2"),
]
REFERENCE_TWIN = (
    "         wwwwwwwwww            CLEARED ------------------------------",
    "     wwwwghhhhhhhhhwwe",
    "    wwghhsss....ssswweee       tree    aaa1111a",
    "  wwghhs...KKKKKK...swwee              feat/12-the-branch-names-the-work-item",
    "  wghs..KRRWRRRRWRRK..twwee    base    bbb2222b  origin/release/v1.2.3",
    " whhs..KRWPPWRRWPPWRKy.tddee   item    #12 . 1799000000",
    " whh...KRRWWRYYRWWRRKy..ddde   gate    tree 1.2.3",
    " whs....KRLRLLLLRLRKy...tdde",
    " whhs...KRRLLRLLLRRKy..tddde   suite   + 6621 passed . 11 skipped",
    " whhs...WWyKYKKYKyWW...tdde    ledger  + 3451 ok . 0 drifted . 0 broken",
    "  wwwws..yyyyyyyyyyyytddde     chain   + exit 0",
    "   ewwwwt..........tddde       flow    . 4 of 9 not answered",
    "     ewwwddddttdddddde         rounds  2",
    "         eeeeeeeeee",
)
REFERENCE_DISC = (
    "           wwwwww           ",
    "         wwhhhhhhww         ",
    "       wwghhhhhhhhhww       ",
    "     wwgghhhhsshhhhwwe      ",
    "    wwghhsss....ssswwee     ",
    "    wghhs..........swwee    ",
    "   wghhs...KKKKKK...swwe    ",
    "  wghhs..KKRWRRWRKK..twwe   ",
    "  wghs..KRRWRRRRWRRK..twwe  ",
    "  whs..KRRWWRRRRWWRRK..tdde ",
    " whhs..KRWPPWRRWPPWRKy.tdde ",
    " whhs..KRWPPWRRWPPWRKy.tddde",
    " whh...KRRWWRYYRWWRRKy..ddde",
    " whs....KRRRRYYRRRRKyy..tdde",
    " whs....KRLRLLLLRLRKy...tdde",
    " whh....KRLLRLLRLLRKy...ddde",
    " whhs...KRRLLRLLLRRKy..tddde",
    " whhs....KRLLRLLLRKyy..tdde ",
    " whhs...WWyKYKKYKyWW...tdde ",
    " whwws..YYYYYYYYYYYYy.tddee ",
    "  wwwws..yyyyyyyyyyyytddde  ",
    "  wwwwwt............tddde   ",
    "   ewwwwt..........tddde    ",
    "   eewwwwttt....tttdddee    ",
    "     ewwwddddttdddddde      ",
    "      eeedddddddddeee       ",
    "         eeeeeeeeee         ",
    "                            ",
)


def owners_disc(sprite, x, y):
    """The colour of the disc's cell `(x, y)` by the owner's rule of
    2026-10-31 (#1174), rebuilt from the sprite alone. From the centre
    (13.5, 13.5), with `R` 13.5, `a` the angle (y downward, so 225 degrees is
    the upper left) and `lit` -1 at the upper left and +1 at the lower right:
    off the disc past the wobbling edge `R + 0.45 sin(3a + 0.7) + 0.25
    sin(5a + 2.1)`; the outer edge within one cell of it, dark where `lit`
    is over -0.2 and wax elsewhere; the lip past `R - 2.9`, its gloss streak
    between 200 and 250 degrees and `R - 1.9` and `R - 0.7`, else lit under
    -0.35, dark from 0.4, wax between; the step ring past `R - 3.7`, dark
    where `lit` is under 0; then the field. The sprite's sixteen lines stand
    six cells in from the disc's left and top edges; a field cell under one
    of its letters is that letter's colour in `OWL_LETTERS`, one whose
    up-left neighbour is under a letter is the drop shadow, and the rest are
    the field."""

    def letter(cx, cy):
        sx, sy = cx - 6, cy - 6
        return sprite[sy][sx] if 0 <= sx < 16 and 0 <= sy < 16 else "."

    r = 13.5
    dx, dy = x - 13.5, y - 13.5
    d = math.hypot(dx, dy)
    a = math.atan2(dy, dx)
    edge = r + 0.45 * math.sin(3 * a + 0.7) + 0.25 * math.sin(5 * a + 2.1)
    if d > edge:
        return None
    lit = (dx + dy) / (abs(dx) + abs(dy))
    if d > edge - 1:
        return EDGE_DARK if lit > -0.2 else WAX
    if d > r - 2.9:
        if 200 < math.degrees(a) % 360 < 250 and r - 1.9 < d < r - 0.7:
            return GLOSS
        return WAX_LIT if lit < -0.35 else WAX if lit < 0.4 else WAX_DARK
    if d > r - 3.7:
        return STEP_DARK if lit < 0 else STEP_LIT
    if letter(x, y) != ".":
        return OWL_LETTERS[letter(x, y)]
    return DROP if letter(x - 1, y - 1) != "." else FIELD


def owners_cell(top, bottom):
    """One cell of the disc as `frame/design.md` *Data & interfaces* of work item
    1791270164 writes it."""
    if top and bottom:
        return ("▀", top, bottom, None)
    if top:
        return ("▀", top, None, None)
    if bottom:
        return ("▄", bottom, None, None)
    return EMPTY


def strip_ansi(s):
    """S with every SGR taken out, the text a person reads."""
    return SGR.sub("", s)


def trimmed(cells):
    """CELLS without the blank cells at their end."""
    cells = list(cells)
    while cells and cells[-1][0] in (None, " ") and cells[-1][2] is None:
        cells.pop()
    return cells


def what_a_terminal_shows(line):
    """LINE as a terminal reads it: each character with the foreground, the
    background and the intensity the SGRs before it left set, `32` read as
    the terminal's own green."""
    fg = bg = weight = None
    shown = []
    for token in re.findall(r"\x1b\[[0-9;]*m|.", line):
        if not token.startswith("\x1b["):
            shown.append((token, fg, bg, weight))
            continue
        parts = token[2:-1].split(";")
        while parts:
            part = parts.pop(0)
            if part in ("38", "48"):
                rgb, parts = tuple(int(v) for v in parts[1:4]), parts[4:]
                fg, bg = (rgb, bg) if part == "38" else (fg, rgb)
            elif part == "0":
                fg = bg = weight = None
            elif part in ("1", "2"):
                weight = {"1": "bold", "2": "dim"}[part]
            elif part == "22":
                weight = None
            elif part in ("32", "39"):
                fg = "green" if part == "32" else None
            elif part == "49":
                bg = None
    return shown


def state_changes(cells):
    """How many SGRs `frame/design.md` S11 of work item 1791270164 says CELLS write,
    counted from the cells: one per cell whose foreground, background or
    style differs from what is set, a blank keeping the foreground and the
    style as set but not a background."""
    state, changes = (None, None, None), 0
    for char, fg, bg, style in cells:
        if char in (None, " "):
            fg, style = state[0], state[2]
        if (fg, bg, style) != state:
            changes += 1
            state = (fg, bg, style)
    return changes


def as_shown(cell):
    """CELL as `what_a_terminal_shows` reads it back."""
    char, fg, bg, style = cell
    colour = "green" if style == "green" else fg
    return (char, colour, bg, style if style in ("bold", "dim") else None)


def drawn(label, rows, disc=True):
    """One block of a `Stop` message: LABEL, then the block form of ROWS."""
    return "\n".join([label, *stamp.stamp(rows, disc=disc)])


def values(**changed):
    """A values file's dict in the shape the writers write, with CHANGED."""
    written = {
        "tree": "aaa1111",
        "base": "bbb2222",
        "from": "origin/base",
        "branch": "feat/x",
        "pr": "#12",
        "item": f"/x/agentory/threads/{ITEM_NAME}",
        "rows": SMALL_ROWS,
    }
    return {**written, **changed}


class Stream:
    """Just enough of a text stream for `pick_shape` to ask its two questions."""

    def __init__(self, encoding, tty):
        self.encoding = encoding
        self._tty = tty

    def isatty(self):
        return self._tty


class Raising(Stream):
    def isatty(self):
        raise ValueError("I/O operation on closed file")


# --- the module as a whole ------------------------------------------------------


class Test_module:
    def test_imports_nothing_outside_the_standard_library(self):
        """The disc and its sprite are stdlib-only (#832 S1): the gate, the
        plugin's `Stop` hook and the command load this file where nothing
        beyond the standard library is installed. `sibling` is
        `lib/sibling.py`, which ships beside it and imports the standard
        library alone (#1482)."""
        tree = ast.parse((ROOT / TARGET).read_text(encoding="utf-8"))
        names = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        } | {
            node.module.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module
        }
        assert names and names - {"sibling"} <= set(sys.stdlib_module_names), names

    def test_the_message_is_held_under_the_measured_limit_and_nothing_else(self):
        """The harness persists a message past 10,000 UTF-16 units (#717),
        and since #1376 nothing shares the message, so the limit is the
        default `admitted` and `fitted` hold it under."""
        assert stamp.MESSAGE_LIMIT == 10000
        for function in (stamp.admitted, stamp.fitted):
            default = function.__defaults__[-1]
            assert default == stamp.MESSAGE_LIMIT, function.__name__
        assert not hasattr(stamp, "MESSAGE_BUDGET")

    def test_the_sample_carries_every_row_a_cleared_inspection_draws(self):
        """`agentic stamp` with no arguments shows what a stamp draws, so its
        labels are `inspection_rows`' with every conditional row present, in
        order, and each value in the shape that function writes it."""
        rows = stamp.inspection_rows("c46fd2db", "feature", "1e2bed90", "1", "c46", 3)
        labels = [None if row is None else row[0] for row in rows]
        sample = [None if row is None else row[0] for row in stamp.SAMPLE_ROWS]
        assert (
            sample
            == labels
            == [
                "CLEARED",
                "tree",
                "",
                "base",
                "item",
                None,
                "gate",
                "rounds",
            ]
        )
        for row, given in zip(rows, stamp.SAMPLE_ROWS, strict=True):
            if row is not None:
                assert row[1].startswith("✓ ") == given[1].startswith("✓ ")

    def test_accepts_the_command_a_person_types_on_a_pipe(self):
        """`bin/agentic stamp` with stdout a pipe draws the twin: the form is
        asked of the stream before `__main__` reconfigures it."""
        wrapper = ROOT / "bin" / "agentic"
        command = (
            [os.environ.get("COMSPEC", "cmd.exe"), "/c", f"{wrapper}.cmd", "stamp"]
            if os.name == "nt"
            else [str(wrapper), "stamp"]
        )
        out = subprocess.run(
            command,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        assert out.returncode == 0, out.stderr
        assert out.stdout == "\n" + "\n".join(stamp.stamp(stamp.SAMPLE_ROWS, True)) + (
            "\n\n"
        )


# --- the disc ---------------------------------------------------------------------


class Test_read_sprite:
    def test_accepts_the_shipped_sprite_and_a_copy_saved_with_a_byte_order_mark(
        self, tmp_path
    ):
        """#857 S3 and #1174 S3: the little owl's sixteen lines of sixteen,
        centred on the disc."""
        path = ROOT / "skills" / "verify" / "scripts" / "stamp-mark.txt"
        lines = tuple(path.read_text(encoding="utf-8").split("\n")[:16])
        assert stamp.read_sprite(stamp.SPRITE_PATH) == lines
        assert stamp.read_sprite(str(path)) == lines
        assert os.path.samefile(stamp.SPRITE_PATH, path)
        assert (stamp.SPRITE_CELLS, stamp.SPRITE_OFFSET) == (16, 6)
        assert set("".join(lines)) == {".", *OWL_LETTERS}
        marked = tmp_path / "bom.txt"
        marked.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")
        assert stamp.read_sprite(str(marked)) == lines

    @pytest.mark.parametrize(
        ("change", "fault"),
        [
            (lambda lines: lines[:15], "15 lines"),
            (lambda lines: [lines[0] + ".", *lines[1:]], "line 1 is 17 characters"),
            (lambda lines: [lines[0][:-1] + "M", *lines[1:]], "line 1 carries 'M'"),
            (
                lambda lines: [lines[0], "K" + lines[1][1:], *lines[2:]],
                "line 2 draws column 1, outside the field",
            ),
            (
                lambda lines: [
                    *lines[:14],
                    lines[14][:14] + "K" + lines[14][15:],
                    *lines[15:],
                ],
                "line 15 column 15 casts its shadow outside the field",
            ),
        ],
        ids=[
            "short",
            "wide",
            "stray",
            "on-the-step-ring",
            "its-shadow-on-the-step-ring",
        ],
    )
    def test_refuses_a_sprite_of_another_shape_naming_the_fault(
        self, tmp_path, change, fault
    ):
        """#857 S3 and #1174 S3: the first fault, where a drawn cell at 9.92
        cells from the centre, the nearest a sprite cell comes to the step
        ring's inner edge at 9.8 from outside it, is refused, and so is one
        inside the field whose shadow would fall on the step ring."""
        broken = tmp_path / "broken.txt"
        broken.write_text(
            "\n".join(change(list(stamp.read_sprite(stamp.SPRITE_PATH)))) + "\n",
            encoding="utf-8",
        )
        with pytest.raises(ValueError) as refused:
            stamp.read_sprite(str(broken))
        assert str(refused.value) == (
            f"agentic stamp: the disc's mark sprite {broken} is not 16 lines of 16 "
            "characters over `.KPRLWY` with every drawn cell and its shadow "
            f"inside the disc's field ({fault}). Nothing was drawn."
        )


class Test_build:
    def test_accepts_every_cell_by_the_owners_rule_in_the_frames_counts(self):
        """#1174 S1: 28 x 28 cells, each one of fifteen colours or nothing;
        past 9.8 cells from the centre, the frame in the counts the approved
        picture shows, which no mark moves; and each cell the owner's rule's
        colour. The edge wobbles, so the wax leaves column 0 and the last
        half-row empty."""
        w, h, px = stamp.build()
        assert (w, h) == (28, 28)
        cells = [px(x, y) for y in range(h) for x in range(w)]
        ring = [
            px(x, y)
            for y in range(h)
            for x in range(w)
            if math.hypot(x - 13.5, y - 13.5) > 9.8
        ]
        frame = [
            ring.count(c)
            for c in (
                None,
                EDGE_DARK,
                WAX,
                WAX_LIT,
                WAX_DARK,
                GLOSS,
                STEP_DARK,
                STEP_LIT,
            )
        ]
        assert frame == [208, 46, 67, 50, 57, 8, 24, 24], frame
        assert sum(frame) == len(ring), frame
        assert set(cells) == {None, *FIFTEEN}
        sprite = stamp.read_sprite(stamp.SPRITE_PATH)
        for y in range(h):
            for x in range(w):
                assert px(x, y) == owners_disc(sprite, x, y), (x, y)

    def test_refuses_a_colour_off_the_grid(self):
        _w, _h, px = stamp.build()
        for x, y in ((-1, 0), (0, -1), (28, 14), (14, 28)):
            assert px(x, y) is None, (x, y)


class Test_disc_cell:
    def test_accepts_each_half_in_its_colour(self):
        assert stamp.disc_cell(FIELD, BREAST) == ("▀", FIELD, BREAST, None)
        assert stamp.disc_cell(FIELD, None) == ("▀", FIELD, None, None)
        assert stamp.disc_cell(None, BREAST) == ("▄", BREAST, None, None)

    def test_refuses_a_character_where_neither_half_is_on_the_disc(self):
        assert stamp.disc_cell(None, None) == EMPTY


class Test_disc_cells:
    def test_accepts_row_y_on_top_and_the_next_below(self):
        _w, _h, px = stamp.build()
        sprite = stamp.read_sprite(stamp.SPRITE_PATH)
        assert stamp.disc_cells(px, 28, 0) == [
            owners_cell(owners_disc(sprite, x, 0), owners_disc(sprite, x, 1))
            for x in range(28)
        ]

    def test_refuses_a_cell_past_the_last_half_row(self):
        _w, _h, px = stamp.build()
        assert stamp.disc_cells(px, 28, 28) == [EMPTY] * 28


# --- the two row writers ------------------------------------------------------------


class Test_colour_code:
    def test_accepts_a_triple_as_truecolour_on_either_ground(self):
        assert stamp.colour_code(38, (1, 2, 3)) == "38;2;1;2;3"
        assert stamp.colour_code(48, (1, 2, 3)) == "48;2;1;2;3"

    def test_refuses_a_colour_where_the_terminals_own_is_asked(self):
        assert stamp.colour_code(38, None) == "39"
        assert stamp.colour_code(48, None) == "49"


class Test_colour_row:
    def test_accepts_one_sgr_per_change_and_a_reset_only_at_the_end(self):
        """#832 S11: a code only where the next visible cell's foreground,
        background or style changes, no two side by side, no reset inside a
        line, and what a terminal shows is the cells, a blank painting
        nothing; read over the sample's lines with the disc and without."""
        rows = REFERENCE_ROWS
        lines = [*stamp.compose(rows).cells, *stamp.compose(rows, disc=False).cells]
        for cells in lines:
            line = stamp.colour_row(cells)
            body = line.removesuffix(stamp.RESET)
            assert not re.search(r"\x1b\[[0-9;]*m\x1b\[", line), line
            assert stamp.RESET not in body and line.endswith(stamp.RESET) == bool(
                SGR.search(body)
            ), line
            assert len(SGR.findall(body)) == state_changes(cells), line
            for code in SGR.findall(body):
                parts = re.sub(r"[34]8;2;\d+;\d+;\d+", "", code[2:-1]).split(";")
                parts = [part for part in parts if part]
                assert len(parts) == len(set(parts)), ("a part twice", code)
            shown = what_a_terminal_shows(body)
            assert len(shown) == len(cells)
            for cell, seen in zip(cells, shown, strict=True):
                if cell[0] in (None, " "):
                    assert seen[0] == " " and seen[2] is None, seen
                else:
                    assert seen == as_shown(cell), (seen, cell)

    @pytest.mark.parametrize("mark", ["✓", "·"])
    def test_refuses_to_take_a_marks_style_off_beside_the_disc(self, mark):
        """A `""` label is spaces, which keep the disc's colour set, so the
        mark is the first cell to change it: `32` with no `39` after it, and
        a dim `·` (round 1's 2 of #832)."""
        rows = [("CLEARED", ""), ("tree", "a"), None, ("x", "y"), ("", f"{mark} 3")]
        seen = 0
        for cells in stamp.compose(rows).cells:
            shown = what_a_terminal_shows(stamp.colour_row(cells))
            for cell, said in zip(cells, shown, strict=False):
                if cell[0] == mark:
                    seen += 1
                    assert any(c[1] in LETTERS for c in cells), "no disc on the row"
                    assert said == as_shown(cell), (said, cell)
        assert seen == 1

    def test_refuses_a_code_and_a_reset_on_a_line_of_blanks(self):
        assert stamp.colour_row([EMPTY, (" ", None, None, None)]) == "  "
        assert stamp.colour_row([]) == ""


class Test_letter_row:
    def test_accepts_the_discs_letters_and_the_text_in_ascii(self):
        assert stamp.KEY == LETTERS
        assert stamp.TWIN_ASCII == {"·": ".", "✓": "+", "─": "-", "→": ">"}
        cells = [
            ("▀", STEP_LIT, FIELD, None),
            ("▄", DROP, None, None),
            ("▀", BEAK, GLOSS, None),
            EMPTY,
            *stamp.text_cells("✓ 1 · 2 ─ →"),
        ]
        assert stamp.letter_row(cells) == "tyY + 1 . 2 - >"
        assert len(set(LETTERS.values())) == len(FIFTEEN) == len(LETTERS)

    @pytest.mark.parametrize("value", ["a▀b▄c", "▀", "▄ x"])
    def test_refuses_to_read_a_half_block_in_a_value_as_the_disc(self, value):
        """A branch may carry `▀`; it is text, written as itself (round 1's
        5 of #832, where the lookup raised `KeyError`)."""
        twin = stamp.stamp([("CLEARED", ""), ("tree", value)], shape=True)
        assert any(line.endswith(f"tree    {value}") for line in twin), twin


# --- the panel's text rules -----------------------------------------------------------


class Test_fit:
    def test_accepts_a_value_as_wide_as_the_panel_unchanged(self):
        value = "x" * stamp.PANEL_VALUE_WIDTH
        assert stamp.fit(value) == value
        assert stamp.fit(12) == "12"

    def test_refuses_a_longer_value_without_a_marker_on_the_cut_side(self):
        value = "feat/12-" + "y" * 50
        head = stamp.fit(value)
        tail = stamp.fit("origin/" + "z" * 50, keep="tail")
        assert head == value[:38] + "..." and len(head) == 41
        assert tail == "..." + ("z" * 50)[-38:]
        assert stamp.fit("abcdefgh", width=6) == "abc..."


class Test_wrapped:
    def test_accepts_a_list_on_continuation_rows_keeping_each_separator(self):
        pieces = ["#664", *(f", #{n}" for n in range(665, 676))]
        rows = stamp.wrapped("homes", pieces)
        assert rows[0][0] == "homes" and all(label == "" for label, _ in rows[1:])
        assert all(value.endswith(",") for _, value in rows[:-1]), rows
        assert all(len(value) <= stamp.PANEL_VALUE_WIDTH - 1 for _, value in rows)
        assert ", ".join(v.rstrip(",") for _, v in rows) == "".join(pieces)
        dots = stamp.wrapped("suite", ["✓ 1 passed", *[" · 12345 skipped"] * 3])
        assert dots[0][1].endswith(" ·") and not dots[1][1].startswith(" ")

    def test_refuses_to_hold_back_room_on_the_last_piece(self):
        """Two columns are held for a separator on every piece but the last,
        so a last piece that fits exactly stays on its row."""
        first = "a" * 20
        last = ", " + "b" * (stamp.PANEL_VALUE_WIDTH - 22)
        assert stamp.wrapped("x", [first, last]) == [("x", first + last)]
        wide = "w" * 60
        assert stamp.wrapped("x", [wide]) == [("x", stamp.fit(wide))]


class Test_item_value:
    def test_accepts_the_digits_before_the_first_dash(self, tmp_path):
        assert (
            stamp.item_value(str(tmp_path / "1790815615-the-inspection"))
            == "1790815615"
        )
        assert stamp.item_value("agentory/threads/1-a-b/") == "1"

    def test_refuses_to_cut_a_name_with_no_dash(self):
        assert stamp.item_value("plain") == "plain"
        assert stamp.item_value("-lead") == "-lead"


# --- the stamp's layout -------------------------------------------------------------


class Test_text_cells:
    def test_accepts_each_character_in_one_style_and_foreground(self):
        assert stamp.text_cells("ab", "dim", TITLE_RED) == [
            ("a", TITLE_RED, None, "dim"),
            ("b", TITLE_RED, None, "dim"),
        ]

    def test_refuses_a_style_or_a_colour_nobody_asked_for(self):
        assert stamp.text_cells("a") == [("a", None, None, None)]


class Test_text_lines:
    def test_accepts_a_red_title_a_rule_and_one_line_per_row(self):
        """#832 S3a: `CLEARED ` bold in the wax seal's red and thirty dim `─`, a
        blank line, then each label padded to seven and a space, dim, and
        each value in the terminal's own colours, a leading `✓ ` green and
        `· ` dim; a `""` label stands its value under the one above."""
        lines = stamp.text_lines(ROWS)
        title = [(ch, TITLE_RED, None, "bold") for ch in "CLEARED "]
        assert lines[0] == title + [("─", None, None, "dim")] * 30
        assert lines[1] == [] and len(lines) == 1 + len(ROWS)
        text = ["".join(c[0] for c in line) for line in lines]
        assert text[2:5] == [
            "tree    c46fd2d",
            "        feat/12-a-branch",
            "base    1e2bed9  origin/base",
        ]
        assert lines[2][:8] == [(c, None, None, "dim") for c in "tree    "]
        assert [c[3] for c in lines[6][8:10]] == ["green", None]
        assert stamp.text_lines([("x", "· a")])[0][8][3] == "dim"

    def test_accepts_the_notes_title_as_the_stamps_is_drawn(self):
        """H2: a note's first row, `("CLEARED AGAIN", "")`, is a title drawn
        as `CLEARED` is, bold in the title's red over the dim rule."""
        lines = stamp.text_lines([("CLEARED AGAIN", ""), ("tree", "c46fd2d")])
        title = [(ch, TITLE_RED, None, "bold") for ch in "CLEARED AGAIN "]
        assert lines[0] == title + [("─", None, None, "dim")] * 30
        assert lines[1] == [] and len(lines) == 3

    def test_refuses_a_title_a_mark_or_a_line_the_rows_do_not_ask_for(self):
        """Only the first row `("CLEARED", "")` is the title, whatever a value
        says; a mark is a mark only before a space; a `None` row is a blank
        line (round 1's 5 of #832)."""
        valued = stamp.text_lines([("CLEARED", "v1.2.3"), ("tree", "CLEARED")])
        assert "".join(c[0] for c in valued[0]) == "CLEARED v1.2.3"
        assert not any(c[1] or c[3] == "bold" for line in valued for c in line)
        for value in ("·x", "✓", "✓x"):
            (line,) = stamp.text_lines([("x", value)])
            assert [c[3] for c in line[8:]] == [None] * len(value), value
        assert stamp.text_lines([None, ("tree", "a")])[0] == []
        assert stamp.text_lines([]) == []


class Test_compose:
    @pytest.mark.parametrize(
        ("rows", "height", "top_disc", "top_text"),
        [(SMALL_ROWS, 14, 0, 4), (TALL_ROWS, 19, 2, 0), ([], 14, 0, 7)],
        ids=["text-under-the-disc", "text-over-the-disc", "no-text"],
    )
    def test_accepts_the_disc_left_of_the_text_each_centred(
        self, rows, height, top_disc, top_text
    ):
        """#832 S3: the disc at column 0, 28 columns and 14 lines, the text
        three columns right of it, each centred on the taller one's height,
        no background outside the circle, and no line past its last visible
        cell."""
        text = stamp.text_lines(rows)
        letter = stamp.compose(rows)
        sprite = stamp.read_sprite(stamp.SPRITE_PATH)
        assert (letter.height, letter.disc) == (height, (0, 2 * top_disc, 28, 28))
        for ln, line in enumerate(letter.cells):
            k, t = ln - top_disc, ln - top_text
            want = (
                [
                    owners_cell(
                        owners_disc(sprite, x, 2 * k),
                        owners_disc(sprite, x, 2 * k + 1),
                    )
                    for x in range(28)
                ]
                if 0 <= k < 14
                else [EMPTY] * 28
            )
            if 0 <= t < len(text) and text[t]:
                want += [EMPTY] * 3 + text[t]
            assert line == trimmed(want), ln
            assert all(c[2] is None for c in line if c[0] not in HALF_BLOCKS)
        assert letter.width == max(len(line) for line in letter.cells)

    def test_accepts_the_owners_reference_cell_for_cell(self):
        """#832 S1 to S4 and #1174 S2 against the pictures the owner chose: 14
        lines, the disc at column 0 and half-row 0, each half-cell the
        reference's colour, the owl's included, the twin its letters line for
        line, and the block form's text the twin's with the owner's
        characters in place."""
        letter = stamp.compose(REFERENCE_ROWS)
        assert (letter.height, letter.width, letter.disc) == (14, 77, (0, 0, 28, 28))
        assert stamp.stamp(REFERENCE_ROWS, shape=True) == list(REFERENCE_TWIN)
        colours = {letter: colour for colour, letter in LETTERS.items()} | {" ": None}
        for y, said in enumerate(REFERENCE_DISC):
            line = letter.cells[y // 2]
            for x, key in enumerate(said):
                char, fg, bg, _style = line[x] if x < len(line) else EMPTY
                top, bottom = (fg, bg) if char == "▀" else (bg, fg)
                assert (top if y % 2 == 0 else bottom) == colours[key], (x, y)
        ascii_ = str.maketrans(stamp.TWIN_ASCII)
        for line, twin in zip(stamp.stamp(REFERENCE_ROWS), REFERENCE_TWIN, strict=True):
            text = strip_ansi(line).translate(ascii_)
            assert len(text) == len(twin)
            assert all(a == b for a, b in zip(text, twin, strict=True) if a not in "▀▄")

    def test_refuses_the_disc_and_its_gap_where_no_disc_is_asked(self):
        """The rung `fitted` steps down to: the text block alone at column 0,
        as tall as itself, and the gap only beside a disc."""
        bare = stamp.compose(SMALL_ROWS, disc=False)
        assert bare.disc is None and bare.height == len(stamp.text_lines(SMALL_ROWS))
        assert bare.cells == [trimmed(line) for line in stamp.text_lines(SMALL_ROWS)]
        assert bare.cells[1] == [] and bare.cells[0][0] == (
            "C",
            TITLE_RED,
            None,
            "bold",
        )
        assert stamp.compose([], disc=False) == stamp.Letter([], 0, 0, None)


class Test_stamp:
    def test_accepts_the_widest_reference_panel_with_its_label_in_one_message(self):
        """#1174 S4: #30 found a code per cell 282 KB for one stamp; the
        wax seal's block over the widest reference panel, with its label, is
        5,725 UTF-16 units, measured 2026-10-31 where the relief disc's was
        5,959, and it fits the message limit."""
        name = "the-branch-names-the-work-item-it-carries"
        label = (
            f"CLEARED feat/12-{name} @ aaa1111a against origin/release/v1.2.3 @ "
            f"bbb2222b · #12 · 1799000000-{name}"
        )
        size = len(drawn(label, REFERENCE_ROWS).encode("utf-16-le")) // 2
        assert size <= stamp.MESSAGE_LIMIT, size

    def test_accepts_a_value_as_wide_as_the_panel_at_eighty_columns(self):
        """A value of exactly `PANEL_VALUE_WIDTH` under a seven-column label,
        beside the disc, makes the stamp's widest line 80 columns, whole, in
        both forms: the width is measured by drawing, not restated. One
        column more would run past an 80-column terminal."""
        width = stamp.PANEL_VALUE_WIDTH
        rows = [("CLEARED", ""), ("CI also", "x" * width)]
        for shape in (False, True):
            lines = [strip_ansi(line) for line in stamp.stamp(rows, shape)]
            widest = max(len(line) for line in lines)
            assert widest == 80, f"a value of {width} columns draws {widest}"
            assert any(line.endswith(" " + "x" * width) for line in lines), lines

    @pytest.mark.parametrize("disc", [True, False], ids=["with-its-disc", "no-disc"])
    def test_refuses_a_twin_of_another_size_or_with_a_code_or_a_half_block(self, disc):
        """S5: the twin is the block form's footprint, row for row, in ASCII."""
        rows = [*REFERENCE_ROWS, ("", "2 deferred → #56")]
        blocks = stamp.stamp(rows, disc=disc)
        letters = stamp.stamp(rows, shape=True, disc=disc)
        assert [len(SGR.sub("", b)) for b in blocks] == [len(t) for t in letters]
        assert all(line.isascii() for line in letters), letters
        assert "2 deferred > #56" in "\n".join(letters)
        assert any(SGR.search(line) for line in blocks)


# --- one hook message --------------------------------------------------------------


LABEL = "CLEARED feat/x @ aaa1111 against origin/base @ bbb2222 · #12 · 1799000000"


class Test_admitted:
    def test_accepts_the_oldest_blocks_that_fit_with_their_disc(self):
        """#717 and #853: a block with its disc where it fits; two that fit
        together with the blank line between; a newer one that does not fit
        beside the older waits, even where one after it would fit."""
        whole = drawn(LABEL, SMALL_ROWS)
        room = 2 * len(whole) + 2
        two = [(LABEL, SMALL_ROWS), (LABEL, SMALL_ROWS)]
        assert stamp.admitted(two, room) == [whole, whole]
        assert stamp.admitted(two, room - 1) == [whole]
        huge = (LABEL, SMALL_ROWS + [("", f"home-{k}") for k in range(60)])
        assert stamp.admitted([two[0], huge, two[0]], room) == [whole]
        assert stamp.admitted([(LABEL, SMALL_ROWS)], len(whole)) == [whole]

    def test_refuses_a_disc_to_a_note_where_the_disc_would_fit(self):
        """H2: a block marked as a note, a third item `False`, is drawn with
        no disc without being tried with one, beside a stamp that keeps its
        disc, oldest first."""
        whole, bare = drawn(LABEL, SMALL_ROWS), drawn(LABEL, SMALL_ROWS, False)
        note = (LABEL, SMALL_ROWS, False)
        assert stamp.admitted([note]) == [bare]
        assert stamp.admitted([(LABEL, SMALL_ROWS), note]) == [whole, bare]
        assert stamp.admitted([note, (LABEL, SMALL_ROWS)]) == [bare, whole]

    def test_refuses_a_disc_to_the_one_block_too_large_for_one(self):
        """The rung with no disc is for the oldest block alone, whatever its
        size, so the queue cannot stall; nothing is drawn for nothing."""
        whole, bare = drawn(LABEL, SMALL_ROWS), drawn(LABEL, SMALL_ROWS, False)
        assert stamp.admitted([(LABEL, SMALL_ROWS)], len(whole) - 1) == [bare]
        assert stamp.admitted([(LABEL, SMALL_ROWS)] * 2, 0) == [bare]
        assert stamp.admitted([], 0) == []

    def test_refuses_to_count_a_character_outside_the_bmp_as_one(self):
        """The harness counts UTF-16 units: fifty U+1D54F are a hundred, and a
        lone surrogate a values file carries is counted, not raised on."""
        label = LABEL + " " + "\U0001d54f" * 50
        whole, bare = drawn(label, SMALL_ROWS), drawn(label, SMALL_ROWS, False)
        assert stamp.admitted([(label, SMALL_ROWS)], len(whole) + 10) == [bare]
        assert stamp.admitted([(label, SMALL_ROWS)], len(whole) + 50) == [whole]
        lone = LABEL + "\ud800"
        assert stamp.admitted([(lone, SMALL_ROWS)]) == [drawn(lone, SMALL_ROWS)]

    def test_admitteds_docstring_fits_the_line_length(self):
        """S13 (#721). Round 3 of #717 reflowed one line of `admitted`'s
        docstring to 113 columns; no line of the docstring is wider than 79 as
        the source holds it, read from the source, because Python 3.13 strips
        a docstring's indent from `__doc__` and 3.12 keeps it."""
        import inspect

        source = inspect.getsource(stamp.admitted)
        doc = source.split('"""', 2)[1]
        wide = [line for line in source.splitlines() if line in doc and len(line) > 79]
        assert wide == [], wide


class Test_fitted:
    def test_accepts_the_admitted_blocks_joined_by_a_blank_line(self):
        whole = drawn(LABEL, SMALL_ROWS)
        two = [(LABEL, SMALL_ROWS)] * 2
        assert stamp.fitted(two, 2 * len(whole) + 2) == whole + "\n\n" + whole

    def test_refuses_a_line_where_nothing_is_pending(self):
        assert stamp.fitted([]) == ""


# --- the names a line says ------------------------------------------------------


class Test_cleared_names:
    @pytest.mark.parametrize(
        ("branch", "ref", "said"),
        [
            ("feat/x", "origin/base", "feat/x @ aaa1111 against origin/base @ bbb2222"),
            ("feat/x", "b", "feat/x @ aaa1111 against b @ bbb2222"),
        ],
    )
    def test_accepts_the_branch_and_the_ref_beside_their_commits(
        self, branch, ref, said
    ):
        assert stamp.cleared_names("aaa1111", "bbb2222", branch, ref) == said

    @pytest.mark.parametrize(
        ("branch", "ref", "said"),
        [
            (None, "origin/base", "aaa1111 against origin/base @ bbb2222"),
            ("feat/x", None, "feat/x @ aaa1111 against bbb2222"),
            ("feat/x", "bbb2222" + "0" * 33, "feat/x @ aaa1111 against bbb2222"),
        ],
        ids=["detached", "no-ref", "the-ref-is-the-commit"],
    )
    def test_refuses_to_print_a_part_twice_or_a_stray_at(self, branch, ref, said):
        names = stamp.cleared_names("aaa1111", "bbb2222", branch, ref)
        assert names == said and "None" not in names
        assert names.count("bbb2222") == 1


class Test_ref_is_commit:
    @pytest.mark.parametrize("ref", [None, "", "BBB2222", "bbb2222" + "0" * 33])
    def test_accepts_no_ref_or_a_hex_spelling_of_the_commit(self, ref):
        assert stamp.ref_is_commit(ref, "bbb2222")

    @pytest.mark.parametrize("ref", ["b", "bbb2", "bbb-x", "origin/base", "ccc2222"])
    def test_refuses_a_branch_whose_name_begins_the_commit(self, ref):
        assert not stamp.ref_is_commit(ref, "bbb2222")

    @pytest.mark.parametrize(
        ("ref", "commit", "same"),
        [
            ("bbb2", "bbb2222", False),
            ("bbb222", "bbb2222", False),
            ("bbb2222", "bbb2222", True),
            ("BBB2222", "bbb2222", True),
            ("bbb2222abc", "bbb2222", True),
            ("bbb2222" + "0" * 34, "bbb2222", False),
            ("cafe", "cafe123", False),
            ("deadbee", "deadbee", True),
            ("zzzzzzz", "zzzzzzz", False),
        ],
    )
    def test_answers_as_a_refusal_record_is_matched(self, tmp_path, ref, commit, same):
        """1795401822 S3: the base's ref and a refusal record's target are
        held to one rule of whether two spellings name one commit."""
        stamp.record_refusal(str(tmp_path), ITEM_ID, commit)
        assert stamp.ref_is_commit(ref, commit) is same
        assert stamp.refused_here(str(tmp_path), ITEM_ID, ref) is same


# --- which form -------------------------------------------------------------------


class Test_pick_shape:
    def test_accepts_the_blocks_on_a_utf8_terminal(self):
        assert stamp.pick_shape(Stream("UTF-8", tty=True)) is False

    @pytest.mark.parametrize(
        "stream",
        [Stream("cp949", tty=True), Stream("utf-8", tty=False), io.StringIO()],
        ids=["a-console-that-is-not-utf8", "a-pipe", "no-encoding"],
    )
    def test_refuses_the_blocks_anywhere_else(self, stream):
        assert stamp.pick_shape(stream) is True


class Test_is_utf8:
    @pytest.mark.parametrize("encoding", ["utf-8", "UTF-8", "utf8"])
    def test_accepts_any_spelling_of_utf8(self, encoding):
        assert stamp.is_utf8(Stream(encoding, tty=False))

    @pytest.mark.parametrize("encoding", ["cp949", "", None, "utf-16"])
    def test_refuses_another_encoding_or_none(self, encoding):
        assert not stamp.is_utf8(Stream(encoding, tty=True))


class Test_is_terminal:
    def test_accepts_a_tty_whatever_its_encoding(self):
        assert stamp.is_terminal(Stream("cp949", tty=True)) is True

    @pytest.mark.parametrize(
        "stream",
        [Stream("utf-8", tty=False), io.StringIO(), Raising("utf-8", tty=True)],
        ids=["a-pipe", "no-isatty-answer", "isatty-raises"],
    )
    def test_refuses_a_stream_nobody_is_looking_at(self, stream):
        assert stamp.is_terminal(stream) is False


# --- a stamp's values ---------------------------------------------------------------


class Test_values_dir:
    def test_accepts_one_directory_for_the_clone_under_its_common_dir(self, tmp_path):
        """#1376: the queue is keyed by the clone and by nothing else, so the
        function takes the common dir alone and names no level below it."""
        common = str(tmp_path)
        assert stamp.values_dir(common) == os.path.join(common, "agentic-stamp")

    def test_refuses_to_read_a_session_id_from_the_environment(self):
        """Nothing in the file reads an environment variable, the read the
        portal's credential hold names: every place it writes is passed in."""
        tree = ast.parse((ROOT / TARGET).read_text(encoding="utf-8"))
        reads = [
            ast.unparse(node)
            for node in ast.walk(tree)
            if isinstance(node, ast.Attribute)
            and node.attr in ("environ", "getenv", "environb")
        ]
        assert reads == [], reads
        assert not hasattr(stamp, "session_key")


class Test_drawn_path:
    def test_accepts_a_pending_name_as_its_drawn_name(self):
        assert stamp.drawn_path("/d/1-a.json") == "/d/1-a.drawn.json"

    def test_refuses_to_cut_a_name_that_is_not_pending(self):
        """A drawn name is pending by its suffix too, so naming it gives a
        name that does not exist, which `drawn_from` never hands a person."""
        for given, named in (
            ("/d/1-a.txt", "/d/1-a.txt.drawn.json"),
            ("/d/1-a.drawn.json", "/d/1-a.drawn.drawn.json"),
        ):
            assert stamp.drawn_path(given) == named


class Test_write_values:
    def test_accepts_the_values_under_a_name_that_sorts_oldest_first(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(), now=7, key="9-abc")
        assert path == str(tmp_path / "agentic-stamp" / "7-9-abc.json")
        assert json.loads(pathlib.Path(path).read_text(encoding="utf-8")) == json.loads(
            json.dumps(values())
        )
        assert os.listdir(os.path.dirname(path)) == ["7-9-abc.json"]

    def test_refuses_a_name_without_the_tree_where_no_key_is_given(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(tree="a/b"), now=3)
        assert path == str(tmp_path / "agentic-stamp" / "3-b.json")
        later = os.path.basename(stamp.write_values(str(tmp_path), {}))
        moment, _, tail = later.partition("-")
        assert tail == "tree.json" and int(moment) > 10**18, later

    def test_takes_a_later_moment_for_each_write_where_the_clock_reads_one_value(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.setattr(stamp.time, "time_ns", lambda: 5 * 10**18)
        first = stamp.write_values(str(tmp_path), values(), key="z-1")
        second = stamp.write_values(str(tmp_path), values(), key="a-2")
        third = stamp.write_values(str(tmp_path), values(), key="a-2")
        names = [os.path.basename(p) for p in (first, second, third)]
        assert names == sorted(names) and len(set(names)) == 3, names
        assert len(os.listdir(os.path.dirname(first))) == 3

    def test_takes_a_moment_later_than_every_standing_values_file(self, tmp_path):
        directory = tmp_path / "agentic-stamp"
        directory.mkdir()
        far = 9 * 10**18
        for name in (
            f"{far}-1-a.drawn.json",
            f"{far + 5}-x.json",
            f".{far + 50}-hidden.json",
            f"{far + 60}-other.tmp",
            f"{far + 70}.json",
            "notes-1.json",
        ):
            (directory / name).write_text("{}", encoding="utf-8")
        written = os.path.basename(stamp.write_values(str(tmp_path), {}))
        assert written == f"{far + 6}-tree.json"

    def test_writes_a_moment_its_caller_passes_as_given(self, tmp_path):
        directory = tmp_path / "agentic-stamp"
        directory.mkdir()
        (directory / "900-x.json").write_text("{}", encoding="utf-8")
        written = os.path.basename(
            stamp.write_values(str(tmp_path), {}, now=5, key="k")
        )
        assert written == "5-k.json"


class Test_read_values:
    @pytest.mark.parametrize(
        "scale", [None, 0.9, "large"], ids=["none", "an-older-gates", "a-word"]
    )
    def test_accepts_a_file_in_the_writers_shape_whatever_scale_it_carries(
        self, tmp_path, scale
    ):
        """S13 (#853): a `scale` a gate before #853 wrote decides nothing."""
        written = values(rows=ROWS) | ({} if scale is None else {"scale": scale})
        path = stamp.write_values(str(tmp_path), written)
        read = stamp.read_values(path)
        assert read["rows"] == ROWS and read["tree"] == "aaa1111"

    @pytest.mark.parametrize(
        ("text", "why"),
        [
            ("not json", "it is not JSON"),
            ("[1]", "it is not an object"),
            (json.dumps({"rows": "CLEARED"}), "`rows` is not a list"),
            (json.dumps({"rows": [["a", "b", "c"]]}), "`rows` is not a list"),
            (json.dumps({"rows": [["a", 1]]}), "`rows` is not a list"),
        ],
        ids=["not-json", "a-list", "rows-a-string", "a-row-of-three", "a-number"],
    )
    def test_refuses_a_file_out_of_shape_in_one_sentence(self, tmp_path, text, why):
        path = tmp_path / "1-a.json"
        path.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError) as refused:
            stamp.read_values(str(path))
        said = str(refused.value)
        assert said.startswith(f"agentic stamp: {path} is not a stamp's values file: ")
        assert why in said and said.endswith("Nothing was drawn."), said

    def test_refuses_a_file_that_cannot_be_read(self, tmp_path):
        missing = tmp_path / "gone.json"
        with pytest.raises(ValueError) as refused:
            stamp.read_values(str(missing))
        assert str(refused.value).startswith(
            f"agentic stamp: {missing} cannot be read ("
        )


class Test_pending:
    def test_accepts_the_undrawn_files_oldest_first(self, tmp_path, monkeypatch):
        """Oldest first whatever order the directory lists its names in: the
        listing is handed over newest first."""
        directory = stamp.values_dir(str(tmp_path))
        newer = stamp.write_values(str(tmp_path), values(), now=20)
        older = stamp.write_values(str(tmp_path), values(), now=10)
        listed = os.listdir
        monkeypatch.setattr(
            stamp.os, "listdir", lambda d: sorted(listed(d), reverse=True)
        )
        assert stamp.pending(directory) == [older, newer]

    def test_refuses_a_drawn_file_a_hidden_one_and_a_missing_directory(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(), now=1)
        directory = os.path.dirname(path)
        for name in (".2-a.json", ".3-a.tmp", "4-a.txt"):
            write(directory, name, "{}")
        stamp.claim(path)
        assert stamp.pending(directory) == []
        assert stamp.pending(str(tmp_path / "nowhere")) == []


class Test_claim:
    def test_accepts_a_pending_file_once_renamed_drawn(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(), now=1)
        assert stamp.claim(path) == stamp.drawn_path(path)
        assert not os.path.exists(path) and os.path.exists(stamp.drawn_path(path))

    def test_refuses_a_second_claim_of_one_file(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(), now=1)
        stamp.claim(path)
        assert stamp.claim(path) is None


class Test_label:
    def test_accepts_the_cleared_names_the_pull_request_and_the_work_item(self):
        assert stamp.label(values()) == (
            f"CLEARED feat/x @ aaa1111 against origin/base @ bbb2222 · #12 · {ITEM_NAME}"
        )

    def test_says_a_note_cleared_again_where_a_stamp_says_cleared(self):
        """H2: a note is a stamp's file with the note key, labelled as the
        stamp is, with `CLEARED AGAIN` where the stamp says `CLEARED`."""
        assert stamp.label(values(note=True)) == (
            "CLEARED AGAIN feat/x @ aaa1111 against origin/base @ bbb2222 "
            f"· #12 · {ITEM_NAME}"
        )

    def test_refuses_a_newer_label_to_a_file_an_older_gate_wrote(self):
        """A15: a file with no `branch` key, from before #666, keeps the label
        it always drew; `branch` present and null is a detached HEAD."""
        old = {k: v for k, v in values().items() if k not in ("branch", "pr")}
        assert stamp.label(old) == f"CLEARED aaa1111 against bbb2222 · {ITEM_NAME}"
        assert stamp.label(values(branch=None, pr=None, item=None)) == (
            "CLEARED aaa1111 against origin/base @ bbb2222"
        )


class Test_quote:
    def test_accepts_a_path_with_a_space_for_either_shell(self):
        assert stamp.quote("/a b/c.json", windows=False) == "'/a b/c.json'"
        assert stamp.quote("/a b/c.json", windows=True) == '"/a b/c.json"'

    def test_refuses_to_quote_a_path_a_posix_shell_reads_whole(self):
        assert stamp.quote("/a/c.json", windows=False) == "/a/c.json"

    def test_refuses_to_leave_a_metacharacter_to_cmd_exe(self):
        assert stamp.quote("a&b.py", windows=True) == '"a&b.py"'


# --- once per work item ---------------------------------------------------------


class Test_already_queued:
    def test_accepts_the_oldest_file_of_the_id_pending_or_drawn_and_names_its_tree(
        self, tmp_path
    ):
        path = stamp.write_values(
            str(tmp_path), {"tree": "abc1234"}, now=1, key="7-abc1234"
        )
        stamp.write_values(str(tmp_path), {"tree": "def5678"}, now=2, key="7-def5678")
        assert stamp.already_queued(str(tmp_path), "7") == "abc1234"
        stamp.claim(path)
        assert stamp.already_queued(str(tmp_path), "7") == "abc1234"

    def test_says_a_stamp_stands_with_no_head_where_its_file_names_none(self, tmp_path):
        """S7: a file that is not JSON, or one holding no `tree`, is a stamp
        whose head the records do not hold."""
        write(tmp_path / "agentic-stamp", "1-7-abc.json", "{not json")
        assert stamp.already_queued(str(tmp_path), "7") == stamp.NO_HEAD
        stamp.write_values(str(tmp_path), {}, now=2, key="8-abc")
        assert stamp.already_queued(str(tmp_path), "8") == stamp.NO_HEAD

    def test_refuses_another_id_an_older_gates_name_and_no_directory(self, tmp_path):
        """A file an earlier release left in a per-session directory under the
        clone's is not read, as `docs/checks/the-stamp.md` *The stamp*
        states."""
        assert stamp.already_queued(str(tmp_path), "7") is None
        stamp.write_values(str(tmp_path), {}, now=1, key="8-abc")
        stamp.write_values(str(tmp_path), {"tree": "7"}, now=2)
        write(tmp_path / "agentic-stamp", "a-file", "")
        write(tmp_path / "agentic-stamp" / "s-1", "3-7-abc.json", "{}")
        assert stamp.already_queued(str(tmp_path), "7") is None

    def test_reads_past_a_note_to_the_oldest_file_that_is_not_one(self, tmp_path):
        """S12: a note shares the work item's id and names the commit that
        cleared again, so the head is the stamp's file's, whichever is
        older."""
        common = str(tmp_path)
        stamp.write_values(common, {"tree": "ccc3333", "note": True}, 1, "7-ccc3333")
        stamp.write_values(common, {"tree": "aaa1111"}, now=2, key="7-aaa1111")
        stamp.write_values(common, {"tree": "bbb2222", "note": True}, 3, "7-bbb2222")
        assert stamp.already_queued(common, "7") == "aaa1111"

    def test_says_no_stamp_stands_where_only_notes_do(self, tmp_path):
        stamp.write_values(str(tmp_path), {"note": True}, now=1, key="7-bbb2222")
        assert stamp.already_queued(str(tmp_path), "7") is None


class Test_inspection_rows:
    def test_accepts_every_row_the_records_carry(self):
        assert stamp.inspection_rows("c46", "feat/x", "1e2", "1799", "c46", 2) == [
            ("CLEARED", ""),
            ("tree", "c46"),
            ("", "feat/x"),
            ("base", "1e2"),
            ("item", "1799"),
            None,
            ("gate", "✓ c46"),
            ("rounds", "2"),
        ]

    def test_refuses_a_row_whose_record_is_absent(self):
        rows = stamp.inspection_rows("c46", "", None, "1799", None, 0)
        assert rows == [
            ("CLEARED", ""),
            ("tree", "c46"),
            ("item", "1799"),
            None,
            ("rounds", "0"),
        ]
        base = "origin/" + "r" * 50
        assert stamp.inspection_rows("c", "", base, "1", None, 0)[2] == (
            "base",
            "..." + base[-38:],
        )


class Test_record_refusal:
    def test_accepts_an_empty_file_named_by_the_id_and_the_target(self, tmp_path):
        stamp.record_refusal(str(tmp_path), "1799", "deadbee")
        recorded = tmp_path / "agentic-stamp-refused" / "1799-deadbee"
        assert recorded.read_text(encoding="utf-8") == ""

    def test_refuses_to_raise_where_the_record_cannot_be_written(self, tmp_path):
        blocked = tmp_path / "a-file"
        blocked.write_text("", encoding="utf-8")
        stamp.record_refusal(str(blocked), "1799", "deadbee")
        assert blocked.read_text(encoding="utf-8") == ""


class Test_refused_here:
    @pytest.mark.parametrize("sha", ["deadbee", "deadbee0123", "DEADBEE"])
    def test_accepts_the_ids_record_of_the_same_commit(self, tmp_path, sha):
        stamp.record_refusal(str(tmp_path), ITEM_ID, "deadbee01")
        assert stamp.refused_here(str(tmp_path), ITEM_ID, sha)

    @pytest.mark.parametrize(
        ("recorded", "sha"),
        [
            (("1700000000", "deadbee"), "deadbee"),
            ((ITEM_ID, "deadbe"), "deadbee"),
            ((ITEM_ID, "deadbee"), "dea0bee"),
            (None, "deadbee"),
        ],
        ids=["another-item", "shorter-than-seven", "another-commit", "no-record"],
    )
    def test_refuses_a_record_of_anything_else(self, tmp_path, recorded, sha):
        if recorded:
            stamp.record_refusal(str(tmp_path), *recorded)
        assert not stamp.refused_here(str(tmp_path), ITEM_ID, sha)


# --- the stamp queued at a cleared inspection's commit, over real git -----------------

Item = collections.namedtuple("Item", "repo common target base")


def verdict_block(target, base, verdict="cleared"):
    """One verdict block, as the inspector appends it."""
    return f"```iadd\ntarget: {target} against {base}\nVerdict: {verdict}\n```\n"


def inspection_text(target, base, verdict="cleared", earlier=()):
    """An `inspection.md` in `templates/records/sdd-inspection.md`'s shape: a
    table for people, then a block per earlier run, each `(sha, verdict)`,
    then the newest run's."""
    runs = [verdict_block(sha, base, said) for sha, said in earlier]
    runs.append(verdict_block(target, base, verdict))
    return (
        "# an item — inspection\n\n## Claims re-run\n\n"
        "| Claim | Source | Command | Result |\n|---|---|---|---|\n\n" + "\n".join(runs)
    )


def routing_text(branch="feat/x"):
    """A `routing.md` naming BRANCH in its `Branch` row, or with none."""
    rows = (
        "| Axis | Answer |\n|---|---|\n| Review | through the review chain |\n"
        "| Destination | open the pull request |\n"
    )
    return rows + (f"| Branch | {branch} |\n" if branch else "")


def closing_records(item, target, base):
    """Two round records, a file in `trail/rounds/` that is not one, `trail/gate.md`
    naming TARGET, and `inspection.md` reading `cleared` over it."""
    write(item, "trail/rounds/round-1.md", "x\n")
    write(item, "trail/rounds/round-2.md", "x\n")
    write(item, "trail/rounds/notes.md", "x\n")
    write(item, "trail/gate.md", f"```iadd\nrun: {target} against {base}\n```\n")
    write(item, "inspection.md", inspection_text(target, base))


@pytest.fixture(scope="module")
def _shared(tmp_path_factory):
    """An opted-in repository whose branch `feat/x` ends at the commit of the
    work item's closing records, `inspection.md` reading `cleared` over the
    commit before it; built once, and copied for each case."""
    d = tmp_path_factory.mktemp("shared") / "repo"
    d.mkdir()
    git(d, "init", "-q", "-b", "main")
    write(d, "agentory/config.json", "{}\n")
    mark_root(d / "agentory")
    commit(d, "x")
    git(d, "switch", "-qc", "feat/x")
    write(d, "work.txt", "the work\n")
    commit(d, "the work")
    target, base = (
        git_out(d, "rev-parse", "--short", "HEAD"),
        git_out(d, "rev-parse", "--short", "main"),
    )
    closing_records(d / "agentory" / "threads" / ITEM_NAME, target, base)
    commit(d, "the closing records")
    return d, target, base


@pytest.fixture
def shared(tmp_path, _shared):
    """A copy of the shared repository under a directory whose name holds a
    space; its common dir is its `.git`."""
    template, target, base = _shared
    repo = tmp_path / "a checkout" / "repo"
    shutil.copytree(template, repo)
    return Item(repo, str(repo / ".git"), target, base)


def cleared_again(item, text, message="the inspection again"):
    """The work item's `inspection.md` rewritten to TEXT and committed."""
    write(item.repo, INSPECTION, text)
    commit(item.repo, message)


def amended(item, text):
    """The closing records' commit amended so its `inspection.md` reads TEXT,
    and so no commit before HEAD carries an inspection."""
    write(item.repo, INSPECTION, text)
    git(item.repo, "add", "-A")
    git(item.repo, *SIGNED, "commit", "--amend", "-qm", "the closing records")


def queued(common):
    """Every values file under COMMON, drawn or not."""
    found = []
    for directory, _dirs, names in os.walk(pathlib.Path(common) / "agentic-stamp"):
        found += [os.path.join(directory, n) for n in names if n.endswith(".json")]
    return sorted(found)


def stamped_again(head, target, note):
    """The line `--inspection` prints where the stamp stands at HEAD, the
    newest block cleared another commit, TARGET, and it queued the note in
    the values file NOTE, spelt out so a change to what the person reads
    changes the cases (H1)."""
    real = os.path.realpath(note)
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        f"already, at {head}, and this inspection cleared it again at {target}"
        f"; a note that it cleared again is queued in {real}; the plugin's "
        "`Stop` hook draws it at the end of the turn, and where none appears, "
        f"`agentic stamp --from {stamp.quote(real)}` draws it"
    )


def stamped_off_branch(head, target):
    """The line where the branch the clone holds does not hold TARGET."""
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        f"already, at {head}, and this inspection cleared it again at {target}"
        "; no note was queued, since feat/x does not hold that commit"
    )


def stamped_again_noted(head, target):
    """The line where that note is queued already."""
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        f"already, at {head}, and this inspection cleared it again at {target}"
        "; the note for that commit is queued already"
    )


def notes(common):
    """The values files under COMMON that mark themselves a note, oldest
    first, drawn or not."""
    return [
        path
        for path in queued(common)
        if json.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("note")
    ]


def stamped_same(head):
    """The line where the newest block cleared the stamped head itself."""
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        f"already, at {head}, which is the commit this inspection cleared"
    )


def stamped_no_head(target):
    """The line where the records name no head for the stamp."""
    return (
        f"agentic: no stamp was queued for {ITEM_ID}: its stamp is drawn "
        "already, and the records name no head for it; this inspection "
        f"cleared {target}"
    )


class Test_cleared_before:
    def test_accepts_a_cleared_at_an_earlier_commit_whatever_it_named(self, shared):
        """#975 round 5: the history counts a `cleared` whatever its target,
        resolvable or not, so a rewritten one counts in any clone."""
        amended(shared, inspection_text("deadbee", shared.base))
        write(shared.repo, "x.txt", "later\n")
        commit(shared.repo, "later")
        assert stamp.cleared_before(chain, str(shared.repo), INSPECTION) == "deadbee"

    def test_names_the_commit_the_oldest_counting_version_audited(self, shared):
        """S3: the stamp was drawn at the oldest `cleared` the history
        carries, so a later one does not move the head it names."""
        cleared_again(shared, inspection_text("cccdddd", shared.base))
        assert (
            stamp.cleared_before(chain, str(shared.repo), INSPECTION) == shared.target
        )

    def test_counts_the_head_commits_own_verdict_and_refuses_two_verdicts(self, shared):
        """It is asked at a write no commit carries yet, so HEAD's own
        `cleared` counts; a commit whose block holds two verdicts, or whose
        newest block does not read `cleared`, does not."""
        assert (
            stamp.cleared_before(chain, str(shared.repo), INSPECTION) == shared.target
        )
        two = "cleared\nVerdict: withheld reason: x"
        amended(shared, inspection_text(shared.target, shared.base, two))
        cleared_again(
            shared, inspection_text(shared.target, shared.base, "withheld reason: x")
        )
        write(shared.repo, "x.txt", "later\n")
        commit(shared.repo, "later")
        assert stamp.cleared_before(chain, str(shared.repo), INSPECTION) is None

    @pytest.mark.rule("refused-cleared-leaves-a-record")
    def test_skips_a_cleared_this_clone_recorded_refusing(self, shared):
        """#1027 S14: no gate stops a refused row from becoming history, so
        the history skips a `cleared` this clone recorded refusing, as the
        earlier blocks do; another clone's history still counts it."""
        write(shared.repo, "x.txt", "later\n")
        commit(shared.repo, "later")
        before = (chain, str(shared.repo), INSPECTION)
        said = stamp.cleared_before(*before, common=shared.common, ident=ITEM_ID)
        assert said == shared.target
        stamp.record_refusal(shared.common, ITEM_ID, shared.target)
        refused = stamp.cleared_before(*before, common=shared.common, ident=ITEM_ID)
        assert refused is None
        assert stamp.cleared_before(*before) == shared.target

    def test_refuses_a_repository_with_no_commit_and_counts_a_root_one(self, tmp_path):
        """An unborn branch has no history: `git log HEAD` exits 128 and the
        answer is no. A root commit carrying the verdict is history."""
        write(tmp_path, INSPECTION, inspection_text("deadbee", "main"))
        git(tmp_path, "init", "-q", "-b", "main")
        assert stamp.cleared_before(chain, str(tmp_path), INSPECTION) is None
        commit(tmp_path, "the root")
        assert stamp.cleared_before(chain, str(tmp_path), INSPECTION) == "deadbee"


# --- the stamp queued at a local-mode inspection's write ---------------------------


@pytest.fixture(scope="module")
def _local(tmp_path_factory):
    """A repository in local mode, its root under the git common dir, whose
    branch `feat/x` carries the audited commit, with the work item's
    `routing.md` naming the branch and its closing records; built once."""
    d = tmp_path_factory.mktemp("local") / "repo"
    d.mkdir()
    git(d, "init", "-q", "-b", "main")
    write(d, "README.md", "x\n")
    commit(d, "x")
    git(d, "switch", "-qc", "feat/x")
    write(d, "work.txt", "the work\n")
    target, base = commit(d, "the work")[:7], git_out(d, "rev-parse", "--short", "main")
    item = mark_root(d / ".git" / "agentory") / "threads" / ITEM_NAME
    closing_records(item, target, base)
    write(item, "routing.md", routing_text())
    return d, target, base


@pytest.fixture
def local(tmp_path, _local):
    template, target, base = _local
    repo = tmp_path / "repo"
    shutil.copytree(template, repo)
    return Item(repo, str(repo / ".git"), target, base)


def item_dir(item):
    return pathlib.Path(item.common) / "agentory" / "threads" / ITEM_NAME


def queue_local(item, name="inspection.md"):
    return stamp.queue_for_written_inspection(str(item_dir(item) / name))


def queue_written(item):
    """The writer over the shared root's `inspection.md`, as `--inspection`
    calls it."""
    return stamp.queue_for_written_inspection(str(item.repo / INSPECTION))


def uncommitted(item):
    """The shared repository with its closing records' commit undone and the
    records left on disk, the work item's `routing.md` naming `feat/x` beside
    them: the moment the inspector has written the inspection and runs
    `agentic stamp --inspection`, before anything commits it."""
    git(item.repo, "reset", "-q", "HEAD~1")
    write(item.repo, f"agentory/threads/{ITEM_NAME}/routing.md", routing_text())
    return item


def on_branch_commit(item):
    """One more commit on `feat/x`, which the fixture has checked out; its
    short SHA. A re-clear that queues a note is over a commit the work item's
    branch holds."""
    git(item.repo, *SIGNED, "commit", "--allow-empty", "-qm", "more work")
    return git_out(item.repo, "rev-parse", "--short", "HEAD")


def off_branch_commit(repo):
    """A commit on top of `main` that no branch holds; its short SHA."""
    tree = git_out(repo, "rev-parse", "main^{tree}")
    return git_out(repo, *SIGNED, "commit-tree", tree, "-p", "main", "-m", "off")[:7]


def _no_target(item):
    write(item_dir(item), "inspection.md", "# an item\n\nVerdict: cleared\n")


def _unresolved(item):
    write(item_dir(item), "inspection.md", inspection_text("dead0000", item.base))
    return "dead0000"


def _off_the_branch(item):
    off = off_branch_commit(item.repo)
    write(item_dir(item), "inspection.md", inspection_text(off, item.base))
    return off


def _no_routing(item):
    (item_dir(item) / "routing.md").unlink()


def _no_branch_row(item):
    write(item_dir(item), "routing.md", routing_text(None))


def _a_branch_gone(item):
    write(item_dir(item), "routing.md", routing_text("feat/merged"))


class Test__inspection_read:
    def test_accepts_the_newest_block_and_the_earlier_ones(self):
        text = inspection_text("ccc3333", "base1", earlier=[("aaa1111", "cleared")])
        newest, earlier = stamp._inspection_read(chain, text)
        assert stamp._target_of(chain, newest) == "ccc3333"
        assert [stamp._target_of(chain, b) for b in earlier] == ["aaa1111"]
        assert stamp._cleared_by(chain, newest) and stamp._cleared_by(chain, earlier[0])

    def test_refuses_a_text_the_reader_refuses_or_holding_no_block(self):
        """#1122: a line the pull request's reader refuses reads as no
        inspection, though a block above it reads."""
        for text in (
            inspection_text("ccc3333", "base1") + "\n````\n",
            inspection_text("ccc3333", "base1") + "\n<!-- a note -->\n",
            "| Target SHA | ccc3333 against base1 |\n\nVerdict: cleared\n",
        ):
            assert stamp._inspection_read(chain, text) == (None, [])


class Test__newest_run:
    def test_accepts_the_last_run_block(self):
        text = "```iadd\nrun: aaa1111 against bbb2222\n```\n\n"
        text += "```iadd\nrun: ccc3333 against bbb2222\n```\n"
        assert stamp._newest_run(chain, text) == "ccc3333"

    def test_refuses_no_text_no_block_and_a_text_the_reader_refuses(self):
        block = "```iadd\nrun: ccc3333 against bbb2222\n```\n"
        for text in (None, "", "| Broad gate | ccc3333 against bbb2222 |\n"):
            assert stamp._newest_run(chain, text) is None
        assert stamp._newest_run(chain, block + "<!-- a note -->\n") is None


class Test_queue_for_written_inspection:
    @pytest.mark.rule("stamp-drawn-once")
    def test_a_shared_mode_cleared_inspection_queues_one_stamp_at_its_write(
        self, shared
    ):
        """#1027 S13: the inspector's inspection under the shared root queues the
        work item's one values file, as local mode's does, in the clone's one
        values directory (#1376). A second run over the same verdict queues
        nothing, before the commit that carries it and after."""
        uncommitted(shared)
        said = queue_written(shared)
        (written,) = queued(shared.common)
        real = os.path.realpath(written)
        assert said == [
            stamp.QUEUED.format(id=ITEM_ID, path=real, command=stamp.quote(real))
        ]
        assert stamp.read_values(written)["rows"][:3] == [
            ("CLEARED", ""),
            ("tree", shared.target),
            ("", "feat/x"),
        ]
        assert os.path.dirname(written) == stamp.values_dir(shared.common)
        assert queue_written(shared) == [stamped_same(shared.target)]
        commit(shared.repo, "the closing records")
        assert queue_written(shared) == [stamped_same(shared.target)]
        assert queued(shared.common) == [written]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_shared_root_in_an_opted_out_repository_queues_nothing(self, shared):
        """`agentory/` under a worktree is the root only while the repository
        runs the IADD process; the throwaway marker takes it back."""
        uncommitted(shared)
        write(shared.common, "agentic-scratch", "")
        assert queue_written(shared) == [] and queued(shared.common) == []

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_shared_mode_cleared_already_in_the_history_queues_nothing(self, shared):
        """#1027 S13: a `cleared` HEAD's history carries was stamped where it
        was made, so a write of the inspection over it queues nothing, even in
        a clone holding no values file; and it says so, at the commit the
        history's `cleared` audited."""
        write(shared.repo, f"agentory/threads/{ITEM_NAME}/routing.md", routing_text())
        assert queue_written(shared) == [stamped_same(shared.target)]
        assert queued(shared.common) == []

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_shared_mode_cleared_again_names_the_head_the_history_drew_at(
        self, shared
    ):
        """S3: no values file, the history's `cleared` at A, and the file on
        disk clearing B: the line names A, the stamp's head, and B."""
        later = on_branch_commit(shared)
        write(shared.repo, f"agentory/threads/{ITEM_NAME}/routing.md", routing_text())
        write(shared.repo, INSPECTION, inspection_text(later, shared.base))
        said = queue_written(shared)
        (note,) = notes(shared.common)
        assert said == [stamped_again(shared.target, later, note)]
        assert queued(shared.common) == [note]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_cleared_again_names_the_first_values_files_head_and_queues_no_disc(
        self, local
    ):
        """S1: a stamp queued at A, then a later `cleared` at B: one line
        naming A and B, exit 0, no second stamp, and the note beside the
        stamp's file, which is as it was."""
        later = on_branch_commit(local)
        assert queue_local(local)
        (first,) = queued(local.common)
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(later, local.base, earlier=[(local.target, "cleared")]),
        )
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(local.target, later, note)]
        assert queued(local.common) == [first, note]

    @pytest.mark.rule("stamp-drawn-once")
    def test_an_earlier_block_names_the_oldest_one_this_clone_did_not_refuse(
        self, local
    ):
        """S2: no values file, two earlier blocks reading `cleared`, the
        first of which this clone recorded refusing: the stamp's head is the
        second's commit."""
        stamp.record_refusal(local.common, ITEM_ID, "aaa1111")
        earlier = [("aaa1111", "cleared"), ("bbb2222", "cleared")]
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=earlier),
        )
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again("bbb2222", local.target, note)]
        assert queued(local.common) == [note]

    @pytest.mark.rule("stamp-drawn-once")
    def test_an_earlier_block_names_the_first_of_two_the_clone_did_not_refuse(
        self, local
    ):
        """S2: two earlier blocks reading `cleared`, neither refused: the
        stamp was drawn at the first."""
        earlier = [("aaa1111", "cleared"), ("bbb2222", "cleared")]
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=earlier),
        )
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again("aaa1111", local.target, note)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_the_values_file_names_the_head_before_an_earlier_block_does(self, local):
        """The values file is the one record of what was drawn, so where it and
        an earlier block name different commits the line names the file's."""
        later = on_branch_commit(local)
        assert queue_local(local)
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(later, local.base, earlier=[("aaa1111", "cleared")]),
        )
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(local.target, later, note)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_longer_spelling_of_the_stamped_head_is_the_same_commit(self, local):
        """S5: the stamp's file spells the head in seven characters and the
        newest block spells it in forty; the line says it is one commit."""
        assert queue_local(local)
        whole = git_out(local.repo, "rev-parse", local.target)
        write(item_dir(local), "inspection.md", inspection_text(whole, local.base))
        assert queue_local(local) == [stamped_same(local.target)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_cleared_twice_at_one_commit_says_it_each_time_and_queues_no_note(
        self, local
    ):
        """S5: the same head again prints the line naming the stamped head
        and says it is that commit, and queues nothing beside the stamp."""
        assert queue_local(local)
        (first,) = queued(local.common)
        assert queue_local(local) == [stamped_same(local.target)]
        assert queue_local(local) == [stamped_same(local.target)]
        assert queued(local.common) == [first]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_cleared_again_queues_one_note_naming_the_stamp_and_the_new_commit(
        self, local
    ):
        """S4's file half and H2: the note is a values file under the same
        directory, named for the new commit, holding a stamp's keys and the
        key that marks it a note, with the rows that name the work item, the
        new commit and the stamped head, and its `tree` the new commit; the
        stamp's own file is as it was written."""
        later = on_branch_commit(local)
        assert queue_local(local)
        (first,) = queued(local.common)
        before = pathlib.Path(first).read_bytes()
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        queue_local(local)
        (note,) = notes(local.common)
        assert os.path.basename(note).endswith(f"-{ITEM_ID}-{later}.json")
        read = stamp.read_values(note)
        assert read["rows"] == [
            ("CLEARED AGAIN", ""),
            ("tree", later),
            ("stamped", local.target),
            ("item", ITEM_ID),
        ]
        assert read["note"] is True
        assert (read["tree"], read["base"], read["branch"]) == (
            later,
            local.base,
            "feat/x",
        )
        assert (read["from"], read["pr"]) == (None, None)
        assert read["item"] == os.path.realpath(item_dir(local))
        assert set(read) - set(stamp.read_values(first)) == {"note"}
        assert pathlib.Path(first).read_bytes() == before

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize("whole", [False, True], ids=["short", "whole"])
    @pytest.mark.parametrize("drawn", [False, True], ids=["pending", "drawn"])
    def test_a_second_run_over_one_commit_queues_no_second_note(
        self, local, whole, drawn
    ):
        """S6: the note for a commit is queued once, pending or drawn, and the
        line of the second run says so; a longer spelling of the same commit
        is the same commit."""
        assert queue_local(local)
        later = on_branch_commit(local)
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        queue_local(local)
        (note,) = notes(local.common)
        if drawn:
            stamp.claim(note)
        spelling = git_out(local.repo, "rev-parse", later) if whole else later
        write(item_dir(local), "inspection.md", inspection_text(spelling, local.base))
        assert queue_local(local) == [stamped_again_noted(local.target, spelling)]
        assert len(notes(local.common)) == 1
        assert len(queued(local.common)) == 2

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_third_clear_names_the_stamp_and_not_the_note_and_queues_its_own(
        self, local
    ):
        """S12: a stamp at A and a note at B stand, and a `cleared` at C: the
        line names A, and one note is queued for C."""
        later = on_branch_commit(local)
        third = on_branch_commit(local)
        assert queue_local(local)
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        queue_local(local)
        write(item_dir(local), "inspection.md", inspection_text(third, local.base))
        said = queue_local(local)
        note = notes(local.common)[-1]
        assert os.path.basename(note).endswith(f"-{ITEM_ID}-{third}.json")
        assert said == [stamped_again(local.target, third, note)]
        assert stamp.read_values(note)["rows"][2] == ("stamped", local.target)
        assert len(notes(local.common)) == 2

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_stamps_file_named_for_the_commit_is_no_note_for_it(
        self, local, monkeypatch
    ):
        """A values file that is not a note and is named for the commit
        cleared again stands for no note: the note is queued. The module's
        clock reads one value for every write and the commit cleared again
        has a name that sorts before the stamp's commit, so only the writer's
        own order of the moments keeps the plain file after the stamp."""
        monkeypatch.setattr(stamp.time, "time_ns", lambda: 5 * 10**18)
        later = on_branch_commit(local)
        while later >= local.target:
            later = on_branch_commit(local)
        assert queue_local(local)
        stamp.write_values(local.common, {"tree": later}, key=f"{ITEM_ID}-{later}")
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(local.target, later, note)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_re_clear_off_the_branch_queues_no_note_and_records_no_refusal(
        self, local
    ):
        """S13: a stamp at A, the branch the clone holds, and a `cleared` at a
        commit the branch does not hold: the line names A and says no note was
        queued, nothing is queued and no refusal is recorded; the same file
        over a commit the branch holds queues the note."""
        assert queue_local(local)
        (first,) = queued(local.common)
        off = off_branch_commit(local.repo)
        write(item_dir(local), "inspection.md", inspection_text(off, local.base))
        assert queue_local(local) == [stamped_off_branch(local.target, off)]
        assert queued(local.common) == [first]
        refused = pathlib.Path(local.common) / "agentic-stamp-refused"
        assert not refused.exists()
        on = on_branch_commit(local)
        write(item_dir(local), "inspection.md", inspection_text(on, local.base))
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(local.target, on, note)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_note_is_queued_where_the_clone_no_longer_holds_the_branch(self, local):
        """S13's other half: nothing can check the commit against a branch the
        clone does not hold, so the note is queued as before."""
        assert queue_local(local)
        later = on_branch_commit(local)
        _a_branch_gone(local)
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(local.target, later, note)]

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_note_names_no_branch_where_the_work_item_names_none(self, local):
        """The stamp's branch is the work item's `routing.md`'s, so a note
        for a work item without one carries none, and is still queued."""
        assert queue_local(local)
        (item_dir(local) / "routing.md").unlink()
        write(item_dir(local), "inspection.md", inspection_text("cccdddd", local.base))
        queue_local(local)
        (note,) = notes(local.common)
        assert stamp.read_values(note)["branch"] is None

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_stamp_whose_file_cannot_be_read_is_said_with_no_head(self, local):
        """S7: the stamp stands, the head cannot be read, the line says so and
        names the commit this inspection cleared, and nothing is queued."""
        name = f"1-{ITEM_ID}-x.json"
        write(pathlib.Path(local.common) / "agentic-stamp", name, "{")
        assert queue_local(local) == [stamped_no_head(local.target)]
        assert [os.path.basename(p) for p in queued(local.common)] == [name]

    @pytest.mark.rule("refused-cleared-leaves-a-record")
    def test_a_shared_mode_cleared_refused_then_committed_then_cleared_again_draws_once(
        self, shared
    ):
        """#1027 S14: a `cleared` over a commit `feat/x` does not hold queues
        nothing, records the refusal and says so; the stale row is committed,
        since no gate stops it any more, and the new audit appended below
        it draws the stamp once."""
        uncommitted(shared)
        off = off_branch_commit(shared.repo)
        write(shared.repo, INSPECTION, inspection_text(off, shared.base))
        assert queue_written(shared) == [
            f"agentic: no stamp was queued for {ITEM_ID}: the work item is not "
            f"cleared on feat/x, since its inspection.md names {off}, which "
            "feat/x does not hold; a new inspection at the head of feat/x draws it"
        ]
        refused = pathlib.Path(shared.common) / "agentic-stamp-refused"
        assert os.listdir(refused) == [f"{ITEM_ID}-{off}"]
        assert queued(shared.common) == []
        commit(shared.repo, "the stale row")
        write(
            shared.repo,
            INSPECTION,
            inspection_text(shared.target, shared.base, earlier=[(off, "cleared")]),
        )
        assert queue_written(shared)
        assert len(queued(shared.common)) == 1

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize("linked", [False, True], ids=["main checkout", "linked"])
    def test_a_local_mode_cleared_inspection_queues_one_stamp(
        self, local, tmp_path, linked
    ):
        """1792363231 S1: one values file under the common dir, the rows the
        shared writer builds from the same records, and the line it returns.
        The same where the branch is checked out in a linked worktree."""
        if linked:
            git(local.repo, "switch", "-q", "main")
            git(local.repo, "worktree", "add", "-q", str(tmp_path / "linked"), "feat/x")
        said = queue_local(local)
        (written,) = queued(local.common)
        real = os.path.realpath(written)
        assert os.path.basename(written).endswith(f"-{ITEM_ID}-{local.target}.json")
        assert said == [
            stamp.QUEUED.format(id=ITEM_ID, path=real, command=stamp.quote(real))
        ]
        read = stamp.read_values(written)
        assert read["rows"] == [
            ("CLEARED", ""),
            ("tree", local.target),
            ("", "feat/x"),
            ("base", local.base),
            ("item", ITEM_ID),
            None,
            ("gate", f"✓ {local.target}"),
            ("rounds", "2"),
        ]
        assert read["item"] == os.path.realpath(item_dir(local))
        assert (read["branch"], read["from"], read["pr"]) == ("feat/x", None, None)
        assert "session" not in read, "the queue names no session since #1376"

    @pytest.mark.rule("stamp-drawn-once")
    def test_accepts_a_new_inspection_after_withheld_with_no_rounds_and_an_unreadable_gate(
        self, local
    ):
        """1792363231 S3: an earlier `withheld` does not count; a work item
        with no `trail/rounds/` reads `0`, and a `trail/gate.md` that is not UTF-8
        is no row."""
        earlier = [("abc1234", "withheld reason: x")]
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=earlier),
        )
        shutil.rmtree(item_dir(local) / "trail" / "rounds")
        (item_dir(local) / "trail" / "gate.md").write_bytes(b"\xff\xfe")
        assert queue_local(local)
        (written,) = queued(local.common)
        rows = stamp.read_values(written)["rows"]
        assert rows[-2:] == [None, ("rounds", "0")]

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize(
        "verdict",
        [
            "withheld reason: the README is stale",
            "cleared\nVerdict: withheld reason: x",
        ],
        ids=["withheld", "two verdicts"],
    )
    def test_refuses_an_inspection_that_does_not_read_one_cleared(self, local, verdict):
        """1792363231 S2."""
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, verdict),
        )
        assert queue_local(local) == [] and queued(local.common) == []

    @pytest.mark.rule("record-comment-line-refused")
    def test_a_local_mode_inspection_holding_a_comment_line_queues_nothing(self, local):
        """S8 of #1012, for the inspection read from disk."""
        text = inspection_text(local.target, local.base)
        write(
            item_dir(local),
            "inspection.md",
            text.replace("```iadd", "<!-- a note -->\n\n```iadd"),
        )
        assert queue_local(local) == [] and queued(local.common) == []

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize("shape", ["as filed", "in blocks", "under the newest"])
    def test_an_inspection_holding_a_fence_nobody_closed_queues_nothing(
        self, local, shape
    ):
        """#1122, and #1198's scenario of that name: a `cleared` verdict, then
        a fence nobody closed, then a `withheld` one. A renderer hides all
        below the fence and the pull request's check refuses it, so the
        stamp queues nothing. The `as filed` shape is the inspection's shape
        before #1198. In blocks, the
        `withheld` block below is the newest and queues nothing on its own;
        so the third shape puts the fence under the newest block, `cleared`,
        where only the reader's refusal of the fence keeps the stamp from
        queueing, and that one is red against a reader without the
        refusal."""
        withheld = "withheld reason: the gate failed"
        cleared = inspection_text(local.target, local.base)
        text = {
            "as filed": (
                "# an item — inspection\n\n| Field | Value |\n|---|---|\n"
                f"| Target SHA | {local.target} against {local.base} |\n\n"
                "Verdict: cleared\n\n```\n\n"
                f"Verdict: {withheld}\n"
            ),
            "in blocks": cleared
            + "\n````\n\n"
            + verdict_block(local.target, local.base, withheld),
            "under the newest": cleared + "\n````\n\n" + f"Verdict: {withheld}\n",
        }[shape]
        write(item_dir(local), "inspection.md", text)
        assert queue_local(local) == [] and queued(local.common) == []

    @pytest.mark.rule("stamp-drawn-once")
    def test_a_local_mode_second_cleared_queues_nothing(self, local):
        """1792363231 S3, once per work item, and #1198's scenario *Drawn
        once*: an earlier block reading `cleared` was stamped at it, and a
        values file for the id, pending or drawn, in the clone's values
        directory, is a complete record in local mode. It queues no second
        stamp, and says the work item is stamped already."""
        earlier = [("bbb2222", "cleared")]
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=earlier),
        )
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again("bbb2222", local.target, note)]
        write(
            item_dir(local), "inspection.md", inspection_text(local.target, local.base)
        )
        assert queue_local(local)
        assert queue_local(local) == [stamped_same(local.target)]
        (first,) = [path for path in queued(local.common) if path != note]
        stamp.claim(first)
        assert queue_local(local) == [stamped_same(local.target)]
        assert queued(local.common) == sorted([stamp.drawn_path(first), note])

    @pytest.mark.rule("refused-cleared-leaves-a-record")
    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize(
        "given",
        [
            _no_target,
            _unresolved,
            _off_the_branch,
            _no_routing,
            _no_branch_row,
            _a_branch_gone,
        ],
        ids=[
            "no verdict block",
            "the target does not resolve",
            "the target is off the branch",
            "no routing.md",
            "no Branch row",
            "a branch the clone no longer holds",
        ],
    )
    def test_a_local_mode_inspection_off_its_branch_queues_nothing(self, local, given):
        """1792363231 S4 and S14: a verdict over a commit the work item's
        branch does not hold queues nothing; where the branch stands, the
        line says so and the refusal is recorded, and where no branch can be
        read, nothing is said or recorded."""
        named = given(local)
        said = queue_local(local)
        assert queued(local.common) == []
        refused = pathlib.Path(local.common) / "agentic-stamp-refused"
        if named:
            assert said == [
                f"agentic: no stamp was queued for {ITEM_ID}: the work item is not "
                f"cleared on feat/x, since its inspection.md names {named}, which "
                "feat/x does not hold; a new inspection at the head of feat/x "
                "draws it"
            ]
            assert os.listdir(refused) == [f"{ITEM_ID}-{named}"]
        else:
            assert said == [] and not refused.exists()

    @pytest.mark.rule("refused-cleared-leaves-a-record")
    def test_a_local_mode_cleared_refused_off_its_branch_then_cleared_again_draws_once(
        self, local
    ):
        """1792363231 S14: the new inspection appended below the refused run's
        `cleared` block queues one file, because this clone recorded refusing
        it."""
        off = _off_the_branch(local)
        assert queue_local(local)
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=[(off, "cleared")]),
        )
        assert queue_local(local)
        assert len(queued(local.common)) == 1

    @pytest.mark.rule("refused-cleared-leaves-a-record")
    @pytest.mark.parametrize(
        ("recorded", "earlier"),
        [
            (("1700000000", "deadbee"), "deadbee"),
            ((ITEM_ID, "deadbe"), "deadbee"),
            ((ITEM_ID, "deadbee"), "dea0bee"),
        ],
        ids=["another work item", "shorter than seven", "another commit"],
    )
    def test_a_refusal_record_skips_only_its_own_verdict(
        self, local, recorded, earlier
    ):
        """1792363231 S14, the reader half: the earlier block still counts as
        the stamp, so the line names it as the stamped head."""
        write(
            item_dir(local),
            "inspection.md",
            inspection_text(local.target, local.base, earlier=[(earlier, "cleared")]),
        )
        stamp.record_refusal(local.common, *recorded)
        said = queue_local(local)
        (note,) = notes(local.common)
        assert said == [stamped_again(earlier, local.target, note)]
        assert queued(local.common) == [note]

    @pytest.mark.rule("stamp-drawn-once")
    def test_refuses_a_root_not_in_force_and_a_file_that_is_not_the_inspection(
        self, local
    ):
        """1792363231 S5, the writer's half: an `inspection.md` under the common
        dir of a repository that also has `<repo>/agentory/` is under no root in
        force; the same text in another file of a local work item, or a work
        item's copy outside `agentory/threads/`, is no inspection."""
        notes = item_dir(local) / "notes.md"
        notes.write_text(
            (item_dir(local) / "inspection.md").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        assert queue_local(local, name="notes.md") == []
        elsewhere = pathlib.Path(local.common) / "agentory" / "notes" / ITEM_NAME
        shutil.copytree(item_dir(local), elsewhere)
        inspection = str(elsewhere / "inspection.md")
        assert stamp.queue_for_written_inspection(inspection) == []
        mark_root(local.repo / "agentory")
        assert queue_local(local) == []
        assert queued(local.common) == []


# --- the stamp drawn at the end of a turn (`--stop`) --------------------------------
#
# The queue is keyed by the clone, so a case names a clone and never a
# session. One opted-in
# repository is built for the module, and each case takes a copy, so the
# values files a case writes under the copy's git directory are its own.

# A panel as long as a real run's (#717), and one in the shape a gate wrote
# from #666 to #717, which a pending file may still carry.
FULL_ROWS = [
    ("CLEARED", ""),
    ("tree", "aaa1111a"),
    ("", "feat/12-the-branch-names-the-work-item..."),
    ("base", "bbb2222b  origin/release/v1.2.3"),
    ("item", "#12 · 1799000000"),
    ("gate", "tree 1.2.3"),
    None,
    ("suite", "✓ 6621 passed · 11 skipped"),
    ("ledger", "✓ 3451 ok · 0 drifted · 0 broken"),
    ("chain", "✓ exit 0"),
    ("CI also", "· 4 more steps"),
    ("rounds", "2"),
]
OLD_ROWS = [
    ("CLEARED", ""),
    None,
    ("tree", "aaa1111a"),
    ("", "feat/12-the-branch-n..."),
    ("base", "bbb2222b"),
    ("", "origin/release/v1.2.3"),
    ("item", "#12 . 1799000000"),
    None,
    ("suite", "6621 passed, 11 skipped"),
    ("chain", "exit 0"),
    None,
    ("rounds", "2"),
]
# The label `values()` draws under (#666).
WAITING = stamp.label(values())


def full_values(tree="aaa1111a"):
    """A values file as long as a real run's, label included."""
    name = "the-branch-names-the-work-item-it-carries"
    return values(
        rows=FULL_ROWS,
        tree=tree,
        base="bbb2222b",
        item=f"/x/agentory/threads/1799000000-{name}",
        branch=f"feat/12-{name}",
        **{"from": "origin/release/v1.2.3"},
    )


@pytest.fixture(scope="module")
def _opted_in(tmp_path_factory):
    """A repository with `agentory/` at its root and one commit, built once."""
    repo = tmp_path_factory.mktemp("stop-world") / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    write(repo, "agentory/config.json", "{}\n")
    mark_root(repo / "agentory")
    commit(repo, "x")
    return repo


@pytest.fixture
def opted(tmp_path, _opted_in):
    """This case's copy of the opted-in repository."""
    d = tmp_path / "repo"
    shutil.copytree(_opted_in, d)
    return d


def waiting(repo, now=None, **kw):
    """One values file under REPO's git directory; its path."""
    return stamp.write_values(str(repo / ".git"), values(**kw), now=now)


def stop_payload(cwd, **extra):
    """The JSON of a main session's `Stop` in CWD."""
    return json.dumps(
        {"hook_event_name": "Stop", "session_id": "s-1", "cwd": str(cwd), **extra}
    )


def message(stdout):
    """The `systemMessage` `--stop` printed."""
    return json.loads(stdout)["systemMessage"]


def a_malformed_sprite(directory, monkeypatch):
    """`SPRITE_PATH` pointed at the shipped sprite cut to its first line,
    under DIRECTORY; the sentence `read_sprite` refuses it with."""
    broken = directory / "stamp-mark.txt"
    first = (ROOT / "skills" / "verify" / "scripts" / "stamp-mark.txt").read_text(
        encoding="utf-8"
    )
    broken.write_text(first.split("\n")[0] + "\n", encoding="utf-8")
    monkeypatch.setattr(stamp, "SPRITE_PATH", str(broken))
    with pytest.raises(ValueError) as refused:
        stamp.read_sprite(str(broken))
    return str(refused.value)


class Test_toplevel:
    def test_accepts_a_subdirectory_as_its_repository(self, opted):
        (opted / "docs" / "deep").mkdir(parents=True)
        assert stamp.toplevel(str(opted / "docs" / "deep")) == str(opted)
        assert stamp.toplevel(str(opted)) == str(opted)

    def test_refuses_a_directory_outside_any_repository(self, tmp_path):
        outside = tmp_path / "outside"
        outside.mkdir()
        assert stamp.toplevel(str(outside)) == ""


class Test_drawings:
    def test_accepts_the_oldest_file_first_and_claims_what_it_draws(self, opted):
        second = waiting(opted, now=2, item="/x/agentory/threads/1799000001-another")
        first = waiting(opted, now=1)
        directory = os.path.dirname(first)
        labels = []
        while stamp.pending(directory):
            blocks = stamp.drawings(directory)
            assert blocks, "a pending file drew nothing"
            labels += [label for label, _rows in blocks]
        assert labels == [WAITING, WAITING.replace(ITEM_NAME, "1799000001-another")]
        assert os.path.exists(stamp.drawn_path(first))
        assert os.path.exists(stamp.drawn_path(second))

    def test_accepts_a_file_an_older_gate_wrote(self, opted):
        """A `scale` a gate before #853 wrote is read as nothing, and the rows
        a gate wrote from #666 to #717 are drawn as they stand (#832)."""
        old = {**full_values(), "rows": OLD_ROWS, "scale": 0.9}
        path = stamp.write_values(str(opted / ".git"), old)
        assert stamp.drawings(os.path.dirname(path)) == [(stamp.label(old), OLD_ROWS)]

    def test_accepts_a_note_as_a_block_with_no_disc(self, opted):
        """H2: the note's file is claimed as a stamp's is, and its block says
        it is drawn with no disc."""
        note = values(rows=NOTE_ROWS, note=True)
        path = stamp.write_values(str(opted / ".git"), note)
        directory = os.path.dirname(path)
        assert stamp.drawings(directory) == [(stamp.label(note), NOTE_ROWS, False)]
        assert os.path.exists(stamp.drawn_path(path))

    def test_draws_a_note_beside_a_malformed_sprite_where_a_stamp_waits(
        self, opted, tmp_path, monkeypatch
    ):
        """A note is drawn with no disc, so a sprite that does not draw is no
        reason to leave it pending, as it is for a stamp beside it."""
        a_malformed_sprite(tmp_path, monkeypatch)
        directory = str(opted / ".git")
        stamp.write_values(directory, values(), now=1)
        note = values(rows=NOTE_ROWS, note=True)
        path = stamp.write_values(directory, note, now=2)
        blocks = stamp.drawings(os.path.dirname(path))
        assert blocks == [(stamp.label(note), NOTE_ROWS, False)]
        assert os.path.exists(stamp.drawn_path(path))

    @pytest.mark.parametrize(
        "bad",
        ["not json", {"item": 5}, {"rows": [["CLEARED"]]}],
        ids=["not-json", "an-item-that-is-no-string", "a-row-that-does-not-draw"],
    )
    def test_refuses_to_claim_a_file_that_is_no_stamps_values(self, opted, bad):
        """Round 1's yellow 2 of #975: every block is built whole before its
        file is claimed, so a bad file after a good one is left where it is
        and takes nothing down."""
        good = waiting(opted, now=1)
        directory = os.path.dirname(good)
        bad_path = os.path.join(directory, "2-bad.json")
        with open(bad_path, "w", encoding="utf-8") as handle:
            handle.write(
                bad if isinstance(bad, str) else json.dumps({**values(), **bad})
            )
        assert stamp.drawings(directory) == [(WAITING, SMALL_ROWS)]
        assert stamp.pending(directory) == [bad_path]

    def test_refuses_to_claim_a_file_that_reads_and_labels_but_does_not_draw(
        self, opted, monkeypatch
    ):
        """Every file the module reads also draws, so the draw before the
        claim is faked to fail for one file's rows, to remove that guarantee
        (contract rule 13; #1017, round 3's s4). The file is the older one, so
        a message carrying one stamp would carry it. It is left pending, and
        the good one after it is drawn."""
        undrawable = [("tree", "does not draw")]
        real = stamp.stamp

        def drawing(rows, shape=False, disc=True):
            if list(rows) == undrawable:
                raise ValueError("these rows do not draw")
            return real(rows, shape=shape, disc=disc)

        monkeypatch.setattr(stamp, "stamp", drawing)
        bad = waiting(opted, now=1, rows=undrawable)
        good = waiting(opted, now=2)
        assert stamp.drawings(os.path.dirname(good)) == [(WAITING, SMALL_ROWS)]
        assert stamp.pending(os.path.dirname(good)) == [bad]

    def test_refuses_to_claim_what_one_message_does_not_carry(self, opted):
        """The owner's rule of 2026-10-02: a pair that does not fit one message
        with its discs draws the oldest, and the next stays pending."""
        rows = list(FULL_ROWS)
        late = full_values("ccc3333c")
        while len(drawn(stamp.label(full_values()), FULL_ROWS)) + 2 + len(
            drawn(stamp.label(late), rows)
        ) <= (stamp.MESSAGE_LIMIT):
            rows.append(("", f"home-{len(rows)}"))
        first = stamp.write_values(str(opted / ".git"), full_values(), now=1)
        second = stamp.write_values(str(opted / ".git"), {**late, "rows": rows}, now=2)
        blocks = stamp.drawings(os.path.dirname(first))
        assert blocks == [(stamp.label(full_values()), FULL_ROWS)]
        assert stamp.pending(os.path.dirname(first)) == [second]


NOTE_ROWS = [("CLEARED AGAIN", ""), ("tree", "bbb2222"), ("stamped", "aaa1111")]


class Test_drawn_at_stop:
    @pytest.mark.rule("stamp-drawn-once")
    def test_accepts_the_main_sessions_stop_and_draws_once(self, opted):
        """S3 and S4 of #400: `fitted`'s message, the label on its first line
        and the drawing with its disc under it; the file is claimed, and the
        next `Stop` draws nothing."""
        path = waiting(opted)
        text = stamp.drawn_at_stop(stop_payload(opted))
        assert text == stamp.fitted([(WAITING, SMALL_ROWS)])
        assert text == drawn(WAITING, SMALL_ROWS), "drawn without its disc"
        assert "\x1b[38;2;" in text, "the drawing lost colour"
        assert os.path.exists(stamp.drawn_path(path)) and not os.path.exists(path)
        assert stamp.drawn_at_stop(stop_payload(opted)) is None

    def test_accepts_a_turn_ending_in_a_subdirectory_or_a_linked_worktree(
        self, opted, tmp_path
    ):
        """The `cwd` is wherever the session last stood, and the file lives
        under the COMMON dir, so a subdirectory and a linked worktree of the
        clone both find it."""
        (opted / "docs" / "deep").mkdir(parents=True)
        waiting(opted)
        said = stamp.drawn_at_stop(stop_payload(opted / "docs" / "deep"))
        assert said.startswith(WAITING)
        tree = tmp_path / "tree"
        git(opted, "worktree", "add", "-q", str(tree))
        waiting(opted, item="/x/agentory/threads/1799000001-another")
        said = stamp.drawn_at_stop(stop_payload(tree))
        assert said.split("\n", 1)[0].endswith("1799000001-another")

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize(
        "session", ["s-1", "s-2", None], ids=["one", "another", "none"]
    )
    def test_accepts_the_stop_of_any_session_in_the_clone(self, opted, session):
        """#1376: the queue is keyed by the clone, so the stamp waiting there
        is drawn at the first main session's `Stop` in it, whatever session
        it names or whether it names one (`docs/checks/the-stamp.md` *The
        stamp* states the limit)."""
        waiting(opted)
        extra = {"session_id": session} if session else {}
        body = json.loads(stop_payload(opted))
        body.pop("session_id")
        said = stamp.drawn_at_stop(json.dumps({**body, **extra}))
        assert said and said.startswith(WAITING)

    @pytest.mark.parametrize(
        "payload",
        [
            {"agent_id": "a-1", "agent_type": "agentic:inspector"},
            {"hook_event_name": "SubagentStop", "agent_id": "a-1"},
            {"hook_event_name": "SubagentStop"},
        ],
        ids=["a-subagents-stop", "subagent-stop", "another-event"],
    )
    @pytest.mark.rule("stamp-drawn-once")
    def test_refuses_any_end_but_a_main_sessions_stop(self, opted, payload):
        """S5 and S6 of #400: a subagent's end carries the parent's session
        and differs by `agent_id` alone, so it draws nothing; nor does
        another event. The file stays."""
        path = waiting(opted)
        assert stamp.drawn_at_stop(stop_payload(opted, **payload)) is None
        assert stamp.pending(os.path.dirname(path)) == [path]

    @pytest.mark.rule("stamp-drawn-once")
    def test_refuses_a_cwd_outside_the_clone_the_stamp_waits_in(
        self, opted, tmp_path, monkeypatch
    ):
        """#1376: the clone is the payload's `cwd`'s, never the process's. A
        `Stop` in another opted-in clone, or outside any repository, draws
        nothing while the process stands in the clone a stamp waits in, and
        the file stays."""
        path = waiting(opted)
        other = tmp_path / "other"
        shutil.copytree(opted, other)
        for name in os.listdir(stamp.values_dir(str(other / ".git"))):
            os.remove(os.path.join(stamp.values_dir(str(other / ".git")), name))
        outside = tmp_path / "outside"
        outside.mkdir()
        monkeypatch.chdir(opted)
        assert stamp.drawn_at_stop(stop_payload(other)) is None
        assert stamp.drawn_at_stop(stop_payload(outside)) is None
        assert stamp.pending(os.path.dirname(path)) == [path]

    def test_refuses_a_repository_that_never_opted_in(self, opted):
        shutil.rmtree(opted / "agentory")
        path = waiting(opted)
        assert stamp.drawn_at_stop(stop_payload(opted)) is None
        assert os.path.exists(path), "a file was taken in a repository not opted in"

    def test_refuses_a_cwd_outside_any_repository_before_it_loads(
        self, tmp_path, monkeypatch
    ):
        outside = tmp_path / "outside"
        outside.mkdir()
        monkeypatch.setattr(stamp, "_optin", lambda: pytest.fail("loaded"))
        assert stamp.drawn_at_stop(stop_payload(outside)) is None

    @pytest.mark.parametrize("text", ["not json", "[]"], ids=["not-json", "a-list"])
    def test_refuses_a_payload_that_is_no_object(self, text):
        assert stamp.drawn_at_stop(text) is None

    def test_refuses_an_empty_directory_before_it_reads_the_opt_in(
        self, opted, monkeypatch
    ):
        """The hook fires at the end of every turn, so a clone with nothing
        pending returns before the opt-in is read."""
        real = stamp._optin()

        class Unread:
            git_common_dir = staticmethod(real.git_common_dir)

            @staticmethod
            def opted_in(top):
                pytest.fail("read")

        monkeypatch.setattr(stamp, "_optin", Unread)
        assert stamp.drawn_at_stop(stop_payload(opted)) is None

    @pytest.mark.rule("stamp-drawn-once")
    def test_draws_the_stamp_then_the_note_with_no_disc_in_one_message(self, local):
        """S8: the first stamp still pending when the second `--inspection`
        queued its note, so one `Stop` carries the stamp with its disc and
        the note after it with none, oldest first and under the limit; both
        files are claimed and the next `Stop` draws nothing."""
        later = on_branch_commit(local)
        assert queue_local(local)
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        queue_local(local)
        first, note = queued(local.common)
        had = [stamp.read_values(first), stamp.read_values(note)]
        text = stamp.drawn_at_stop(stop_payload(local.repo))
        assert text == (
            drawn(stamp.label(had[0]), had[0]["rows"])
            + "\n\n"
            + drawn(stamp.label(had[1]), had[1]["rows"], disc=False)
        )
        assert f"\n\nCLEARED AGAIN feat/x @ {later} " in text
        assert len(text) <= stamp.MESSAGE_LIMIT
        assert queued(local.common) == [stamp.drawn_path(first), stamp.drawn_path(note)]
        assert stamp.drawn_at_stop(stop_payload(local.repo)) is None

    def test_accepts_one_stamp_too_large_for_its_disc_drawn_alone_without_it(
        self, opted
    ):
        """A4's last rung of #717: a stamp that does not fit the limit with
        its disc by itself is drawn alone, with no disc, and the next waits."""
        label = stamp.label(full_values())
        homes = []
        while len(drawn(label, FULL_ROWS + homes)) <= stamp.MESSAGE_LIMIT:
            homes.append(("", f"home-{len(homes)}"))
        big = {**full_values(), "rows": FULL_ROWS + homes}
        stamp.write_values(str(opted / ".git"), big, now=1)
        after = stamp.write_values(str(opted / ".git"), full_values("ccc3333c"), now=2)
        text = stamp.drawn_at_stop(stop_payload(opted))
        assert text == drawn(label, big["rows"], disc=False)
        assert os.path.exists(after)
        later = stamp.drawn_at_stop(stop_payload(opted))
        assert later == drawn(stamp.label(full_values("ccc3333c")), FULL_ROWS)
        assert len(later) <= stamp.MESSAGE_LIMIT


# --- the plugin's `Stop` hook ---------------------------------------------------------

VARIABLE = "${CLAUDE_PLUGIN_ROOT}"


def stop_command():
    """The `python3` half of the stamp's `Stop` command in `hooks/hooks.json`, as
    words: `python3` read as this interpreter, and `${CLAUDE_PLUGIN_ROOT}` as
    this tree. The registration itself is held by
    `tests/behaviour/test_chain_hooks_hardening.py`."""
    with open(ROOT / "hooks" / "hooks.json", encoding="utf-8") as f:
        (entry,) = [
            e
            for e in json.load(f)["hooks"]["Stop"]
            if "skills/verify/scripts/stamp.py" in e["hooks"][0]["command"]
        ]
    (hook,) = entry["hooks"]
    words = shlex.split(hook["command"].split(" || ")[0])
    assert words[0] == "python3", words
    return [sys.executable] + [w.replace(VARIABLE, str(ROOT)) for w in words[1:]]


def run_stop(text, env=None):
    """The plugin's `Stop` command run as the harness runs it, TEXT on stdin."""
    return subprocess.run(
        stop_command(),
        input=text.encode("utf-8"),
        capture_output=True,
        timeout=60,
        env={**os.environ, **(env or {})},
    )


# --- a person's command -------------------------------------------------------------


class Test_drawn_from:
    def test_accepts_a_file_drawn_once_and_claimed(self, tmp_path):
        path = stamp.write_values(str(tmp_path), values(rows=ROWS))
        assert stamp.drawn_from(path, True) == stamp.stamp(ROWS, True)
        assert not os.path.exists(path) and os.path.exists(stamp.drawn_path(path))

    def test_draws_a_note_with_no_disc_as_stop_does(self, tmp_path):
        """H2: `--from` draws a file with the note key without its disc."""
        path = stamp.write_values(str(tmp_path), values(rows=NOTE_ROWS, note=True))
        assert stamp.drawn_from(path, False) == stamp.stamp(
            NOTE_ROWS, False, disc=False
        )
        assert os.path.exists(stamp.drawn_path(path))

    def test_refuses_a_second_drawing_naming_the_file_the_values_are_in(self, tmp_path):
        """Round 1's 3 of #400: whichever name is given, the file the refusal
        says holds the values exists."""
        path = stamp.write_values(str(tmp_path), values())
        stamp.drawn_from(path, True)
        drawn_file = stamp.drawn_path(path)
        for given in (path, drawn_file):
            with pytest.raises(ValueError) as refused:
                stamp.drawn_from(given, True)
            assert str(refused.value) == stamp.VALUES_DRAWN.format(
                path=given, drawn=drawn_file
            )

    def test_refuses_a_file_out_of_shape_before_claiming_it(self, tmp_path):
        path = tmp_path / "1-a.json"
        path.write_text(json.dumps({"rows": "CLEARED"}), encoding="utf-8")
        with pytest.raises(ValueError):
            stamp.drawn_from(str(path), True)
        assert path.exists() and not os.path.exists(stamp.drawn_path(str(path)))


class Test_main:
    """Where cases call `main` alike, the world differs: a stamp waits to be
    drawn in one, a monkeypatched `drawn_at_stop` raises in another, and a
    stamp waits beside a malformed sprite in a third."""

    def test_accepts_the_sample_in_the_form_the_console_takes(self, capsys):
        assert stamp.main([], console_wants_letters=False) == 0
        assert (
            capsys.readouterr().out
            == "\n" + "\n".join(stamp.stamp(stamp.SAMPLE_ROWS)) + "\n\n"
        )
        assert stamp.main(["--shape"], console_wants_letters=False) == 0
        twin = "\n" + "\n".join(stamp.stamp(stamp.SAMPLE_ROWS, True)) + "\n\n"
        assert capsys.readouterr().out == twin
        assert stamp.main([]) == 0, "asked of a stdout that is no terminal"
        assert capsys.readouterr().out == twin

    def test_accepts_a_values_file_drawn_by_hand(self, tmp_path, capsys):
        path = stamp.write_values(str(tmp_path), values(rows=ROWS))
        assert stamp.main(["--from", path], console_wants_letters=True) == 0
        assert (
            capsys.readouterr().out
            == "\n" + "\n".join(stamp.stamp(ROWS, True)) + "\n\n"
        )

    def test_refuses_a_drawn_file_and_a_scale_with_nothing_drawn(
        self, tmp_path, capsys
    ):
        """S11 and S13 (#853): exit 2 and one sentence for a file drawn
        already; `--scale` is no argument either command takes."""
        path = stamp.write_values(str(tmp_path), values())
        stamp.claim(path)
        assert stamp.main(["--from", path], console_wants_letters=True) == 2
        out, err = capsys.readouterr()
        assert (
            out == ""
            and err
            == stamp.VALUES_DRAWN.format(path=path, drawn=stamp.drawn_path(path)) + "\n"
        )
        with pytest.raises(SystemExit) as stopped:
            stamp.main(["--scale", "0.9"])
        assert stopped.value.code == 2
        assert "unrecognized arguments: --scale" in capsys.readouterr().err

    @pytest.mark.rule("stamp-drawn-once")
    @pytest.mark.parametrize("root", ["local", "shared"])
    def test_inspection_queues_the_stamp_and_prints_the_line_naming_it(
        self, request, root, tmp_path, monkeypatch, capsys
    ):
        """#1376: the inspector's one run after it writes `Verdict: cleared` queues
        the work item's values file and prints the line its hand-back
        carries. The clone is the path's, never the shell's working
        directory, which is outside it here; a second run prints the line that
        says the work item is stamped already, at the commit it cleared.
        #1430: the line names the plugin's `Stop` hook as the drawer, spelt
        out here so a change to what the person reads changes this case."""
        item = request.getfixturevalue(root)
        inspection = item_dir(item) / "inspection.md"
        if root == "shared":
            inspection = item.repo / INSPECTION
            uncommitted(item)
        elsewhere = tmp_path / "elsewhere"
        elsewhere.mkdir()
        monkeypatch.chdir(elsewhere)
        assert stamp.main(["--inspection", str(inspection)]) == 0
        (written,) = queued(item.common)
        real = os.path.realpath(written)
        line = (
            f"agentic: the stamp for {ITEM_ID} is queued in {real}; the plugin's "
            "`Stop` hook draws it at the end of the turn, and where none appears, "
            f"`agentic stamp --from {stamp.quote(real)}` draws it"
        )
        assert capsys.readouterr().out == line + "\n"
        assert os.path.dirname(real) == os.path.realpath(stamp.values_dir(item.common))
        assert stamp.main(["--inspection", str(inspection)]) == 0
        assert capsys.readouterr().out == stamped_same(item.target) + "\n"
        assert queued(item.common) == [written]

    @pytest.mark.rule("stamp-drawn-once")
    def test_inspection_leaves_a_note_a_second_clear_and_stop_draws_it_once(
        self, local, monkeypatch, capsys
    ):
        """S4 on the real command: the first `cleared` queues the stamp and
        the next `Stop` draws it; a second at another commit prints the line
        naming the note and the command that draws it, and the `Stop` after
        draws the note with no disc, once."""
        later = on_branch_commit(local)
        inspection = item_dir(local) / "inspection.md"

        def stop():
            monkeypatch.setattr(sys, "stdin", io.StringIO(stop_payload(local.repo)))
            assert stamp.main(["--stop"]) == 0
            out = capsys.readouterr().out
            return message(out) if out else None

        assert stamp.main(["--inspection", str(inspection)]) == 0
        capsys.readouterr()
        assert stop().startswith(f"CLEARED feat/x @ {local.target}")
        write(item_dir(local), "inspection.md", inspection_text(later, local.base))
        assert stamp.main(["--inspection", str(inspection)]) == 0
        (note,) = notes(local.common)
        out = capsys.readouterr().out
        assert out == stamped_again(local.target, later, note) + "\n"
        label = f"CLEARED AGAIN feat/x @ {later} against {local.base} · {ITEM_NAME}"
        rows = stamp.read_values(note)["rows"]
        assert stop() == drawn(label, rows, disc=False)
        assert stop() is None
        assert stamp.main(["--inspection", str(inspection)]) == 0
        assert (
            capsys.readouterr().out == stamped_again_noted(local.target, later) + "\n"
        )

    def test_inspection_refuses_a_file_it_cannot_read_naming_it(self, local, capsys):
        """The hook was silent on every failure; the inspector runs the command
        and reads what it says, so an inspection that cannot be read is named
        with exit 2."""
        inspection = item_dir(local) / "inspection.md"
        inspection.unlink()
        assert stamp.main(["--inspection", str(inspection)]) == 2
        out, err = capsys.readouterr()
        assert out == "" and err.startswith(f"agentic stamp: {inspection}: "), err
        assert queued(local.common) == []

    @pytest.mark.parametrize(
        "root, words",
        [
            ("shared", ("log", "--format=%H")),
            ("shared", ("merge-base", "--is-ancestor")),
            ("local", ("worktree", "list")),
        ],
        ids=["history", "reach", "local root"],
    )
    def test_inspection_refuses_a_git_that_did_not_answer_naming_it(
        self, request, root, words, monkeypatch, capsys
    ):
        """#1573: a git command past `lib/gitcmd.py#TIMEOUT` while the stamp
        is queued is exit 2 in the runner's one line, and nothing is queued
        or recorded: a history git did not print is not a work item never
        stamped, and a reach git did not answer is not a commit the branch
        lacks. Seen red against `stamp.py` before #1573, whose line
        was the exception's own."""
        item = request.getfixturevalue(root)
        inspection = item_dir(item) / "inspection.md"
        if root == "shared":
            inspection = item.repo / INSPECTION
            uncommitted(item)
        asked = unanswered(monkeypatch, *words)
        assert stamp.main(["--inspection", str(inspection)]) == 2
        out, err = capsys.readouterr()
        assert out == "", out
        assert err == f"agentic stamp: {inspection}: {past_the_bound(asked[0])}\n", err
        assert queued(item.common) == []
        assert not (pathlib.Path(item.common) / "agentic-stamp-refused").exists()

    @pytest.mark.rule("stamp-drawn-once")
    def test_stop_draws_the_payloads_clone_once_and_exits_0(
        self, opted, monkeypatch, capsys
    ):
        """`--stop` reads the payload on stdin and prints one JSON object
        holding `fitted`'s message; the next `Stop` prints nothing. Both
        exit 0."""
        waiting(opted)
        for expected in (stamp.fitted([(WAITING, SMALL_ROWS)]), None):
            monkeypatch.setattr(sys, "stdin", io.StringIO(stop_payload(opted)))
            assert stamp.main(["--stop"]) == 0
            out = capsys.readouterr().out
            assert (message(out) if out else None) == expected

    def test_stop_says_nothing_and_exits_0_whatever_it_meets(
        self, opted, monkeypatch, capsys
    ):
        """A `Stop` hook that exits 2 keeps the turn going, so a failure
        inside the drawing prints nothing and exits 0."""

        def broken(text):
            raise OSError("the disk went away")

        monkeypatch.setattr(stamp, "drawn_at_stop", broken)
        monkeypatch.setattr(sys, "stdin", io.StringIO(stop_payload(opted)))
        assert stamp.main(["--stop"]) == 0
        assert capsys.readouterr() == ("", "")

    def test_from_refuses_a_malformed_sprite_in_one_line_and_claims_nothing(
        self, opted, tmp_path, monkeypatch, capsys
    ):
        """#1582 S2. The sprite is read where the disc is drawn, so
        `--from` beside a malformed one exits 2 with `read_sprite`'s
        sentence, and the values file stays pending under its own name until
        the sprite is repaired. The module read the sprite once at import
        before, so the shipped one drew and the file was claimed."""
        path = waiting(opted)
        said = a_malformed_sprite(tmp_path, monkeypatch)
        assert stamp.main(["--from", path], console_wants_letters=True) == 2
        assert capsys.readouterr() == ("", said + "\n")
        assert stamp.pending(stamp.values_dir(str(opted / ".git"))) == [path]

    def test_stop_draws_nothing_beside_a_malformed_sprite_and_claims_nothing(
        self, opted, tmp_path, monkeypatch, capsys
    ):
        """#1582 S2. `--stop` skips a stamp whose disc does not draw, so it
        exits 0, prints no `systemMessage`, and leaves the file pending for
        `agentic stamp --from`, which names the sprite's fault."""
        path = waiting(opted)
        a_malformed_sprite(tmp_path, monkeypatch)
        monkeypatch.setattr(sys, "stdin", io.StringIO(stop_payload(opted)))
        assert stamp.main(["--stop"]) == 0
        assert capsys.readouterr() == ("", "")
        assert stamp.pending(stamp.values_dir(str(opted / ".git"))) == [path]

    @pytest.mark.rule("stamp-drawn-once")
    def test_the_plugins_stop_command_draws_once_and_exits_0(self, opted):
        """#1430: the `Stop` command `hooks/hooks.json` registers, run as the
        harness runs it with a main session's `Stop` payload on stdin, prints
        one `systemMessage` carrying the drawing and claims the file; the
        next `Stop` prints nothing. Both exit 0."""
        path = waiting(opted)
        first = run_stop(stop_payload(opted))
        assert first.returncode == 0, first.stderr
        assert message(first.stdout.decode("utf-8")) == stamp.fitted(
            [(WAITING, SMALL_ROWS)]
        )
        assert not os.path.exists(path) and os.path.exists(stamp.drawn_path(path))
        again = run_stop(stop_payload(opted))
        assert (again.returncode, again.stdout) == (0, b"")

    @pytest.mark.parametrize("encoding", conftest.HOSTILE)
    def test_the_plugins_stop_command_draws_on_a_console_it_cannot_encode_to(
        self, korean_repo, encoding
    ):
        """A drawer that raises while reading or printing dies with stdout
        empty, which the harness reads as nothing to show. The payload names
        a path holding Korean, and the console cannot carry it; the `Stop`
        command still prints the stamp (`lib/console.py`)."""
        stamp.write_values(str(korean_repo / ".git"), values())
        body = json.dumps(
            {"hook_event_name": "Stop", "cwd": str(korean_repo)}, ensure_ascii=False
        )
        done = run_stop(body, env={"PYTHONIOENCODING": encoding, "PYTHONUTF8": "0"})
        out = done.stdout.decode("utf-8")
        assert out.strip(), done.stderr.decode("utf-8", "replace")[-300:]
        assert message(out).startswith("CLEARED feat/x @ aaa1111"), out


test_census = census_case(TARGET)
