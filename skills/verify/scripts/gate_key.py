#!/usr/bin/env python3
"""The `Broad gate` key of `agentory/config.json`: where its root is, its
value, the refusal for a key that is absent, and the refusal for a value the
gate would not run as the command it reads as (`not_as_written`).

The command is the repository's own broad command, one shell command line the
repository wrote for itself. **The key is refused three ways, and all three
are exit 2 with nothing run**: no key at all, because a run over a command
nobody chose is the counterfeit `verify` names; a config that will not read,
or a key written twice or holding no string, which is refused rather than
read as absent; or a value this gate would not run as the command it reads
as — the whole command wrapped in backticks or in `$(…)`, ending in a single
`&`, or, where the shell is `cmd.exe`, naming a command that starts in a
directory with `/`. No refusal names a command to write: the key is a
person's, and the message says where they answer it.
"""

import json
import ntpath
import os
import re
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")

CONFIG_READER = "lib/config.py"
KEY = "Broad gate"


def agentory_home(root):
    """The shared place `optin.home_paths` gives where it is the root, else
    `<git-common-dir>/agentory/`, else None — the places every `agentory/…` path in
    this plugin resolves to (contract rule 11), read in that order. Each is
    the root only where `lib/optin.py#marked` finds the marker, so an `agentory/`
    the project keeps for itself is never read for a command. The answer is
    `lib/optin.py#marked_home`'s; the scratch opt-out is not read here,
    because a throwaway repository still runs its broad command when
    somebody asks for it."""
    return sibling.load(gate_pieces.OPTIN).marked_home(root) or None


def broad_command(home):
    """The `Broad gate` key's value, or None for every way of not having
    one: no file, no key, and an empty value.

    **What will not read is refused, not read as no key**: a config
    `lib/config.py#config_pairs` refuses, one that will not read or
    parse, and a `Broad gate` key written twice or holding no string. Each
    raises `Refused` naming the path, so the broad gate exits 2 with
    nothing run. Read as no key, an unreadable file would be reported
    as a missing one, which sends a person to add a key the file already
    holds, and a doubled key would run one of its commands."""
    config = sibling.load(CONFIG_READER)
    pairs, refused = config.config_pairs(home)
    if refused is not None:
        raise gate_pieces.Refused(f"agentic gate: {refused}. Nothing ran")
    value, refused = config.config_value(pairs, KEY)
    if refused is not None:
        raise gate_pieces.Refused(
            f"agentic gate: {config.config_path(home)}: {refused}. Nothing ran"
        )
    return value or None


def missing_row(home):
    """The refusal for a `Broad gate` key the config does not hold.

    It names no command to write and prints no key to type. The only reader
    standing here is a session, so a message asking for the command asks
    for the one thing the key may not be: a session's own choice. A session
    that met such a message after its review rounds had settled ran four
    candidate commands, chose one, wrote the key, and told the owner
    afterwards. The message says whose the key is and where they answer
    it."""
    return (
        f"agentic gate: {sibling.load(CONFIG_READER).config_path(home)} has no "
        f"`{KEY}` key, so "
        "there is no command to run — and choosing one is not this "
        "session's to do. There is no default because the key is a thing a "
        "person wrote, and what the broad run covers is exactly that "
        "(`skills/verify/SKILL.md` *The Inspection Test*): a session that picks a "
        "command here checks its own choice.\n"
        "Take it to whoever owns the repository. `/agentic:config` is where "
        "they answer it — it shows every key and adds this one — and "
        "`templates/setup/config.md` *The criterion for choosing "
        "a value* is what they choose against. Nothing ran."
    )


# --- looking at the value before a shell gets it -------------------------


def wholly_substituted(value):
    """The opening delimiter of a command substitution wrapping the WHOLE
    value — `` ` `` or `$(` — or None where nothing wraps it.

    A pair that closes early wraps a part rather than the whole, and a part
    is the repository's own composition: `pytest -n $(nproc)` still runs as
    the command it reads as. So `$(a) && b` reads as None here, and so does
    `` `a` && `b` `` — a value nothing in this module claims to catch. Both
    fall out of one reading, which is the point: what is refused is a form,
    not the characters in it.
    """
    if len(value) > 1 and value[0] == "`" == value[-1]:
        return "`" if "`" not in value[1:-1] else None
    if not value.startswith("$(") or not value.endswith(")"):
        return None
    depth = 0
    for i, char in enumerate(value[1:], 1):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return "$(" if i == len(value) - 1 else None
    return None


# --- what `cmd.exe` reads as a command name ----------------------------------
#
# `subprocess.run(..., shell=True)` on Windows runs `%COMSPEC% /c "<string>"`,
# and `COMSPEC` is `cmd.exe` unless somebody changed it. `cmd.exe` reads a `/`
# in a command NAME as the start of a switch, so `bin/test -q` runs a command
# called `bin` with the argument `/test`, prints "not recognized" in the
# machine's own language, and exits 1, which the failure form then reports as
# the suite failing (#448). `not_as_written` refuses that name, and nothing
# is rewritten.

CMD_EXE = "cmd.exe"
# Each can move where `cmd.exe` ends a command: a `"` hides a separator, a `^`
# escapes one, and a `%VAR%` can expand to one. The reading stops at the first.
CMD_CUT = '"^%'
# The words after which `cmd.exe` reads the next word as a command name.
CMD_SEPARATORS = ("&&", "||", "&", "|")
CMD_WORD = re.compile(r"[^ \t]+")


def cmd_exe_reads(windows=None, comspec=None):
    """Whether `subprocess.run(..., shell=True)` hands its string to
    `cmd.exe`: Windows, where `COMSPEC` names `cmd.exe` or is unset, which
    Python answers with `cmd.exe` too.

    `not_as_written` reads a command name for `cmd.exe` only, and this is
    where it asks. Keyed on the shell and not on `os.name` alone, because a
    Windows machine can name a POSIX shell in `COMSPEC`
    (`tests/conftest.py#posix_row_shell_or_skip` exists for that machine),
    and a POSIX shell runs `bin/test` as written. `windows` and `comspec`
    default to this machine's, and are arguments so that both branches can
    be driven from either platform; `stamp.py#quote`'s docstring says
    what reading `os.name` in the body costs.
    """
    if windows is None:
        windows = os.name == "nt"
    if not windows:
        return False
    if comspec is None:
        comspec = os.environ.get("COMSPEC")
    # `ntpath` whatever this machine is: `C:\Windows\System32\cmd.exe` has no
    # `/` in it for `posixpath.basename` to split at.
    return not comspec or ntpath.basename(comspec.strip().strip('"')).lower() == CMD_EXE


def cmd_cut(value):
    """Where the reading of VALUE stops: its first `"`, `^` or `%`, or its
    length where it holds none."""
    found = [at for at in map(value.find, CMD_CUT) if at >= 0]
    return min(found, default=len(value))


def command_names(text):
    """Each word of TEXT read as a command name, with its offset, in the
    order they stand: TEXT split at blanks and tabs, and a word is a command
    name where it is the first, or where the word before it is exactly one
    of `CMD_SEPARATORS`."""
    before = None
    for match in CMD_WORD.finditer(text):
        if before is None or before in CMD_SEPARATORS:
            yield match.start(), match.group()
        before = match.group()


def names_in_a_directory(command, is_directory):
    """`(refused, not_read)`: the command names of COMMAND that start in a
    directory with `/`, split in two at `cmd_cut`. A name that ends before
    the cut is refused. A name that reaches the cut, holding its character,
    or stands past it is named as not read and never refused, so no refusal
    speaks of a spelling past the cut. Two lists of words in the order they
    stand, as the blank split of COMMAND gives them.

    A name starts in a directory where it holds a `/` and `is_directory`
    answers true for the part before its first `/`. The scan does no I/O of
    its own: `not_as_written` asks the root the command runs in (`in_root`).
    """
    cut = cmd_cut(command)
    refused, not_read = [], []
    for at, word in command_names(command):
        if "/" in word and is_directory(word.split("/", 1)[0]):
            (refused if at + len(word) <= cut else not_read).append(word)
    return refused, not_read


def listed(words):
    """WORDS in backticks, the last joined with `and`."""
    *rest, last = [f"`{word}`" for word in words]
    return f"{', '.join(rest)} and {last}" if rest else last


def backslashed(value, refused):
    """VALUE with `/` written `\\` in each word read as a command name that
    REFUSED holds and that ends before `cmd_cut`, and every other character
    where it was. A word spelt the same as an argument keeps its `/`, and so
    does the same name where it stands again past the cut."""
    out = list(value)
    cut = cmd_cut(value)
    for at, word in command_names(value):
        if at + len(word) <= cut and word in refused:
            out[at : at + len(word)] = word.replace("/", "\\")
    return "".join(out)


def in_root(root):
    """The directory question `names_in_a_directory` asks, put to ROOT: an
    empty part, `.` and `..` each name a directory there, and on Windows so
    does a drive such as `C:`, which `os.path.join` there answers with a
    directory on that drive."""
    return lambda part: os.path.isdir(os.path.join(root, part))


def not_read_line(config, value, not_read):
    """The one line naming the words the reading stopped before, or ""."""
    if not not_read:
        return ""
    return (
        f"agentic gate: the gate stopped reading the `{KEY}` key in {config} at its "
        f"first `{value[cmd_cut(value)]}`, which can move where cmd.exe ends a "
        f"command, so it did not read {listed(dict.fromkeys(not_read))}. Read as "
        "a command name, each starts in a directory, and cmd.exe would read its "
        "`/` as the start of a switch."
    )


def not_as_written(home, command, root, windows=None, comspec=None):
    """The refusal for a `Broad gate` value the gate would not run as the
    command it reads as — or None for every value it would.

    **The criterion has two halves: the value must run as the command it
    reads as, and the exit code the gate reads must be that command's.**
    `templates/setup/config.md` *Broad gate* owns it, owns the list of refused
    forms and owns the list of what stays allowed, each with its reason.
    This function is the half that acts; a form belongs here only by failing
    one of those halves there.

    Four forms fail one. The whole value wrapped in backticks, or in the
    `$(…)` spelling of the same thing, runs the checks first, DISCARDS their
    exit status, and executes their output as a command: the same content
    exits 1 bare and 0 wrapped, with the failure still on the screen. A
    trailing `&` backgrounds the line, so the shell answers 0 before any
    check has finished. And where the shell is `cmd.exe` (`cmd_exe_reads`
    with `windows` and `comspec`, this machine's by default), a command name
    that starts in a directory with `/` runs the part before the `/` as the
    command (`names_in_a_directory`).

    **What `cmd.exe` reads is read only as far as it is read exactly.** The
    value is read up to its first `"`, `^` or `%`, split at blanks and tabs,
    and a word is a command name where it is the first or follows a word
    that is exactly `&&`, `||`, `&` or `|`: within that part no quote hides
    a separator and no caret escapes one. A name is refused where the part
    before its first `/` is a directory under ROOT, the root the command
    runs in, or on Windows a drive (`in_root`). A word that reaches the cut,
    holding its character, or stands past it is never refused: where the
    same reading would refuse it, it is named on one stderr line before the
    run, or inside the refusal, and decides nothing. A name `cmd.exe` reads where
    this reading takes no command name, such as after a separator glued to
    a word in `a&& bin/x`, is neither refused nor named:
    `templates/setup/config.md` *Broad gate* states the rule the reading
    decides by and what a key that leaves it does.

    The key as meant removes the form its refusal names and nothing else, so
    a key that holds a second refused form is refused for it on the next
    run, by name.

    Everything else stays legal, a pipe included, because the value is an
    arbitrary shell command line by design and telling a status-discarding
    `;` from one inside a quoted argument needs a shell parser — whose own
    failure modes would make legitimate values unwritable.

    Nothing is stripped or rewritten. A value silently repaired here leaves
    the file still wrong and teaches the next person that it was right.
    """
    config = sibling.load(CONFIG_READER).config_path(home)
    value = command.strip()
    opener = wholly_substituted(value)
    unread = ""
    if opener == "`":
        form = "is the whole command wrapped in backticks"
        does = (
            "so a shell reads it as command substitution: the checks run "
            "first, their exit status is DISCARDED, and their output is then "
            "executed as a command. What this gate would read is that "
            "command's exit code and not the checks'"
        )
        meant = value[1:-1].strip()
    elif opener == "$(":
        form = "is the whole command wrapped in `$(…)`"
        does = (
            "which is command substitution in its other spelling and does "
            "the same thing: the checks' exit status is DISCARDED and their "
            "output is executed as a command in its place"
        )
        meant = value[2:-1].strip()
    elif value.endswith("&") and not value.endswith("&&"):
        form = "ends in a single `&`"
        does = (
            "so `/bin/sh` backgrounds the whole line and answers 0 before any "
            "check has finished. A pass read from that 0 covers nothing that "
            "ran. Under `cmd.exe` the same character separates two commands "
            "instead, which is a different wrong answer refused for the same "
            "reason: the exit code read is not the checks'"
        )
        meant = value[:-1].strip()
    else:
        if not cmd_exe_reads(windows, comspec):
            return None
        refused, not_read = names_in_a_directory(value, in_root(root))
        unread = not_read_line(config, value, not_read)
        if not refused:
            if unread:
                sys.stderr.write(unread + "\n")
            return None
        names = list(dict.fromkeys(refused))
        meant = backslashed(value, names)
        turned = [name.replace("/", "\\") for name in names]
        form = f"starts a command name in a directory with `/`: {listed(names)}"
        does = (
            "and the shell here is cmd.exe, which reads a `/` in a command "
            "name as the start of a switch, so it runs the part before the `/` "
            "as the command, which fails before any check has run, and the "
            f"report reads as the suite failing. cmd.exe runs {listed(turned)}, "
            "and `/bin/sh` reads that spelling as another name, so a key run "
            "under both shells names its commands with no directory in front, "
            "and hands a script's path to an interpreter as an argument"
        )
    return (
        f"agentic gate: the `{KEY}` key in {config} {form}, {does}.\n"
        f"    as written: {json.dumps({KEY: value}, ensure_ascii=False)[1:-1]}\n"
        f"    as meant:   {json.dumps({KEY: meant}, ensure_ascii=False)[1:-1]}\n"
        "Nothing ran, and nothing was repaired: the key is a person's to "
        "write, and a value quietly fixed here would leave the file still "
        "wrong. `templates/setup/config.md` *Broad gate* lists what is refused "
        "and what stays allowed, with the reason for each, and "
        "`/agentic:config` is the door to the key."
    ) + (f"\n{unread}" if unread else "")
