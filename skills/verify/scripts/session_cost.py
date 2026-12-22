#!/usr/bin/env python3
"""session_cost: where a session's minutes actually went.

Nobody can produce two numbers from inside a session: how long the checks
took, and how much of the wall clock was spent waiting on the model between
them. The transcript already holds both. This reads it.

What it separates, because each has a different fix:

  command time   the tool actually running. Fix: make the command cheaper,
                 with a parallel runner or a narrower scope.
  model time     the gap between one result arriving and the next call going
                 out. Fix: fewer calls, by batching independent reads and runs.
  repeats        the same command, or the same command with a different pipe.
                 A second run to see the output differently returns nothing.
  tokens         what the run spent in output, cache write and cache read,
                 summed over this transcript AND every segment under its
                 `<session-id>/subagents/`. The row of a run's comparison
                 table nobody can produce by hand.

Usage:
  session_cost.py <transcript.jsonl>     one transcript
  session_cost.py --latest [DIR]         newest transcript for a repo (default: cwd)
  session_cost.py --spawns <transcript>  one row per spawn cycle, not one per run
  session_cost.py --segments <transcript>  one row per segment this run spawned,
                                         or per stretch of work in a resumed
                                         agent's own transcript
  session_cost.py --json <transcript>    the same numbers, machine-readable
  session_cost.py --segments <t> --post --says <path|-> --label <label>
                                         post that reading, and what it says,
                                         to the one open issue the label
                                         declares
  session_cost.py --work-item <dir> [--post --says <path|-> [--label <label>]]
                                         one row per segment of that work item
                                         no comment on its destination names,
                                         and each segment whose spawn prompt
                                         also names another work item. The
                                         destination is a pull request of the
                                         branch the work item's `routing.md`
                                         names, or with `--label` the issue
                                         that label declares. With those rows,
                                         one `orchestrator <n>` block for each
                                         session that spawned a segment of the
                                         work item: the calls of the session's
                                         own transcript from the first spawn
                                         naming the work item to the last call
                                         naming it (`orchestrator_window.py`)

**Why `--post` exists, in one sentence.** A posting procedure written out in
prose, naming which pull request of the branch, how to tell a branch that
has none from a `gh` that could not run, and how to find the one open issue
a label declares, is one nobody types, so this mode types it. It refuses
without `--says`, because the numbers are this script's and what they say is
not, and it never opens an issue. `--post` with neither `--work-item` nor
`--label` has nowhere to go and is refused: exit 2.

Transcripts live under
${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects/<path-with-slashes-as-dashes>/,
with subagent runs in <session-id>/subagents/. `--latest` searches both.

**Why `--spawns` exists, in one sentence.** Every segment of a chain has a
transcript of its own, so its row is the whole file; the orchestrator's holds
every spawn cycle of the run inside it, so the whole file would be its only
row, and this mode gives it one row per spawn cycle.

**Why `--segments` exists, in one sentence.** An agent's own wall clock is in
no column of any row `--spawns` prints: on this harness the `Agent` result is
written when the spawn is ACCEPTED, so `delegated` reads seconds while the
agent goes on working for a median of about 700 seconds. That figure is
this mode's own reading and `measure_segments` says what it was taken over.
The number is in the segment's own transcript, and this is the reader that
opens it.

**A spawn cycle is not a segment**, which is the one thing to keep straight
between the two modes. `--spawns` slices THIS transcript into bands over the
orchestrator's own minutes; `--segments` opens the OTHER transcripts, one row
per agent this run spawned, and given a resumed agent's own transcript it
reads that one file, one row per stretch of work, so each row is one
agent's own stretch either way. This docstring owns that distinction.

**A `command` share above 100 per cent is not a broken number**: command
time sums every call and calls run at once, since every tool call in one
assistant message starts at that message's timestamp, so the share is
command seconds against wall-clock seconds.

**A `--spawns` row whose span exceeds its own parts by an hour is not a long
agent run**: that hour is a gap inside the row, above the fifteen minutes
model time stops counting at, in which the orchestrator issued nothing
between two of its own calls.
"""

import argparse
import bisect
import contextlib
import datetime as dt
import io
import itertools
import json
import math
import os
import re
import shlex
import sys
import tempfile
import types
from collections import defaultdict

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads:
# `deferral_check.py` at import, for the runner words `FAMILIES` reads,
# `lib/console.py` at import, for the stream answer `__main__` opens with,
# `lib/session_context.py` at import, for `CONTEXT_FIELDS`, and each other
# module of `lib/` at its first use (`lib_module`). An
# absent one is its sentence and exit 2, since a copy of this script taken
# without its siblings is a broken plugin copy, where nothing ran. Where it
# is absent itself, the refusal is the same sentence about it, spelt here
# because the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

# The runner words of each kind of check, the one list `agentic deferrals`
# reads too.
RUNNERS = sibling.load("skills/verify/scripts/deferral_check.py").RUNNERS
# `lib/console.py`, whose `to_utf8` the `__main__` block opens with. It
# reads nothing beside the standard library as it loads, so it adds no way
# to fail before the answer that the load above does not already have.
console = sibling.load("lib/console.py")
# The `usage` keys one model call's input is spread over, which the hook that
# reports a session's context reads too. `largest_context` sums them per
# message.
CONTEXT_FIELDS = sibling.load("lib/session_context.py").CONTEXT_FIELDS


def projects_dir():
    """Where Claude Code keeps transcripts: `projects` under the directory
    `CLAUDE_CONFIG_DIR` names, or under `$HOME/.claude` where the variable is
    unset or empty, as the shell's `${CLAUDE_CONFIG_DIR:-$HOME/.claude}`
    spells it. Read at each call, so a case moves it with the environment."""
    config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(
        os.path.expanduser("~"), ".claude"
    )
    return os.path.join(config, "projects")


# Command families, in priority order — the first match wins, so a compound
# `ruff … && pytest …` is charged to the test run that dominates it.
#
# **`test` and `lint/type` are built from `RUNNERS`, the runner words `agentic
# deferrals` reads**, so a runner either reader names, both read. A
# repository's own runner is named by PATH there. A project that ships
# `bin/test` has said what its test command is, in the filesystem, and a
# family list of tool names alone charges every call of it to `other` — the
# row nobody reads because it is the row everything falls into. Over 180
# transcripts, tool names alone put 266 `./bin/test` calls in `other` and the
# rest in four different families, by what else shared the command line.
#
# The list holds only the shapes that mean the same thing in any
# repository: a script named `test` invoked by path, and the runners a
# language's own convention names. What CANNOT be added is a runner with a
# name nobody outside that repository can guess — `bin/check`, `./run-suite` —
# and that residual is why `report` prints the slowest command it could not
# name rather than leaving the reader a `test` row that is quietly empty.
#
# **`git` is the one family read by command word, and its pattern below is
# the fallback rather than the rule.** A pattern anchored at the start of the
# line charges `cd /x && git status` -- the shape nearly every worktree
# session writes -- to `other`: 3,691 calls and 32,257 seconds over 353
# transcripts, a command's newlines and what follows a heredoc's closing line
# read. `family` asks `runs_git`, which reads every command word on the line,
# and uses the anchored pattern only where the tokeniser refuses the line. The
# other three stay unanchored on purpose: the command words of
# `uv run --with pytest pytest` and `uvx ruff check .` are `uv` and `uvx`, so
# a reading by command word would miss them. The order holds, so a line that
# runs a test and a `git` is the test's.
#
# **`read` is the fifth family, judged last and by command word, and it has
# no pattern.** Without it a call that only reads a file or lists a directory
# is `other`, and `other` leads nearly every reading. `only_reads` holds the
# rule: every command word a read word from `READ_WORDS` or a neutral one,
# at least one read word, no write and nothing the walk cannot see. Judged
# last, it takes no call from the four above, so `grep -rn pytest docs/`
# stays `test` and `ls && git status` stays `git`. `READ_WORDS` states the
# criterion a word is admitted by.
FAMILIES = [
    ("test", re.compile("|".join(RUNNERS["tests"]))),
    ("lint/type", re.compile("|".join(RUNNERS["lint"] + RUNNERS["typecheck"]))),
    ("build", re.compile(r"\b(make|cargo build|npm run build|tsc -b|docker build)\b")),
    ("git", re.compile(r"^\s*(git|gh)\b")),
    ("read", None),
]

# The token fields `token_totals` sums, and the `usage` key each is read from.
FIELDS = (
    ("output", "output_tokens"),
    ("cache_write", "cache_creation_input_tokens"),
    ("cache_read", "cache_read_input_tokens"),
)


def parse_time(value):
    """None for a stamp that will not parse — one odd row must not end the
    report, the same way one unparseable line does not.

    **A stamp carrying no zone is read as UTC.** That is the assumption the
    line below already makes when it rewrites a trailing `Z`, stated here
    because it is load-bearing. Every `datetime` in this file comes
    through here, and the readers do two things with one that a naive value
    beside an aware one forbids: they subtract it from another, in six
    places, and they order it against another, in `load`'s sort and
    `analyse`'s `max`. Either raises `TypeError` — the sort before anything
    has printed, on the report and on `--json` alike, which is `count`'s
    failure one axis over.

    Dropping the naive row instead, the way an unparseable one is dropped,
    would leave a transcript whose stamps are ALL naive reporting nothing,
    where it reports numbers that are internally consistent. What the
    assumption costs is an absolute time read out of a harness writing local
    naive stamps. Nothing here prints one: every number this file produces
    is a difference between two stamps, and a difference is right whenever
    the two share a zone.

    **Where the two do NOT share a zone, the difference is wrong by that
    harness's offset — and it is wrong at exit 0 rather than raising.** That
    is the mixed transcript this normalisation exists for, so the cost is
    not a corner of the assumption but its main case: a naive local stamp
    read as UTC and subtracted from an aware one is off by the writer's
    offset from UTC, which at UTC+9 turns a ten-second span into minus nine
    hours. The trade is deliberate — a number that is wrong under a stated
    assumption beats a report that ends — and it is stated here because a
    silent wrong number is the one outcome nobody can see."""
    try:
        stamp = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None
    return stamp if stamp.tzinfo is not None else stamp.replace(tzinfo=dt.UTC)


# A heredoc body is data the command was handed, not a command that ran. The
# delimiter has to be QUOTED or written in the upper case every convention
# uses -- `<<EOF`, `<<'PY'`, `<<-"SQL"` -- because a bare `<<` followed by a
# lowercase word is more often a quoted comparison than a heredoc, and
# removing text there would charge a real run to `other`, the row everything
# falls into. A heredoc with a lowercase unquoted delimiter is left classified
# as if it were not one: a smaller error than the one the looser pattern would
# introduce, and the direction every funnel in this file takes.
#
# What is removed is the BODY, up to the first line equal to the delimiter,
# and not everything after the operator: the command after the closing line
# ran, and cutting to the end would charge a `gh issue create` after a
# `cat > body.md <<'EOF'` to `other`. A heredoc with no closing line is cut
# from the operator to the end, which is every flattened command.
#
# Because the newlines are read, a heredoc the pattern does not know -- a
# lowercase delimiter, or an escaped one (`<<\EOF`) -- has its body lines read
# as command lines, so `cat <<eof⏎git push⏎eof` is `git`. And a here-string,
# `<<< "$x"`, is matched from its second `<` as an operator whose delimiter is
# `$x`; no later line is that, so the command is cut from there to its end,
# every later line with it. Neither shape moves a call over 358 transcripts,
# which is why the pattern is not widened to read either.
#
# Bodies are removed before comments are (`without_comments` runs inside
# `command_words`), so an operator written inside a comment still cuts:
# `ls # see <<EOF⏎git push` is `other`. The other order would let an
# apostrophe in a heredoc body open a quote that hides every command after
# it.
#
# A `\⏎` on the operator's own line is not joined here, so the body starts
# one line early and takes the continued line with it:
# `cat <<EOF \⏎&& git push⏎…⏎EOF` is `other`.
HEREDOC = re.compile(r"""<<-?\s*(?:'[^']*'|"[^"]*"|[A-Z_][A-Z0-9_]*)""")


def without_heredoc_bodies(command):
    """The command with every heredoc body removed, and what follows kept.

    A body runs from the line after its operator to the first line equal to
    its delimiter, which under `<<-` may carry leading tabs. The rest of the
    operator's own line is kept, because it runs (`cat > f <<'EOF' && git add
    f`), and so is everything after the closing line. Two operators on one
    line have their bodies one after the other, which is the order the
    search below meets them in. An operator with no closing line is cut from
    the operator to the end.

    Under an unquoted delimiter a body line ending in an odd run of `\\` is
    joined to the next before the comparison, as bash joins it, so
    `cat <<EOF⏎body \\⏎EOF⏎git push` closes nothing and is `other`. A quoted
    delimiter keeps its backslashes, and an even run is an escaped one."""
    start = 0
    while True:
        opener = HEREDOC.search(command, start)
        if not opener:
            return command
        operator = opener.group(0)
        delimiter = re.sub(r"^<<-?\s*", "", operator).strip("'\"")
        tabs = operator.startswith("<<-")
        # An unquoted delimiter's body has `\⏎` removed before a line is
        # compared with it, so a body line ending in `\` joins the next one
        # and that line closes nothing. A quoted delimiter keeps the `\`.
        joins = operator[-1] not in "'\""
        body = command.find("\n", opener.end())
        closed = None
        if body != -1:
            at, carried = body + 1, ""
            while at <= len(command):
                end = command.find("\n", at)
                end = len(command) if end == -1 else end
                line = carried + command[at:end]
                trailing = len(line) - len(line.rstrip("\\"))
                if joins and trailing % 2:
                    carried, at = line[:-1], end + 1
                    continue
                carried = ""
                if (line.lstrip("\t") if tabs else line) == delimiter:
                    closed = end
                    break
                at = end + 1
        if closed is None:
            return command[: opener.start()]
        command = command[:body] + command[closed:]
        start = opener.end()


# What the tokeniser returns as a token of its own, and which of those put
# the next word in command position. A redirection does not (`2>&1`, `<<`),
# and neither does a process substitution's `<(`, which is a substitution.
PUNCTUATION = ";&|()<>\n"
REDIRECTION = frozenset("<>")
SEPARATOR = frozenset(";&|\n(")

# A word in command position that leaves the NEXT word in command position.
RESERVED = frozenset(
    ("if", "then", "elif", "else", "do", "while", "until", "!", "{", "time")
)
ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")


# A `#` that begins a word, outside quotes, starts a comment that runs to the
# end of its line. It is bash's rule and not the tokeniser's, which starts one
# inside a word and swallows the newline that ends it.
COMMENT_AFTER = frozenset(" \t\n;&|()")


def without_comments(command):
    """The command with every shell comment removed, its newline kept.

    So `# cd x && git push` loses its `&&` and its `git`, while `a#b`,
    `${#x}` and `echo '#'` keep their `#`. A comment holding an apostrophe
    never reaches the tokeniser, so it does not make the line refused.

    Two more things are done here because this is the one pass that still
    sees the quoting. A character the shell reads as part of a word because
    it is quoted or escaped, and that the tokeniser would return as an
    operator, is replaced by a letter: the tokeniser strips the quotes that
    would say so, and `echo ';' git x` or a quoted `)` inside `$( … )` would
    reach `command_words` as a bare operator. And a line continuation, `\\⏎`,
    is removed, as bash removes it before it reads a word, so the word
    boundary before it still holds and `cd /x && \\⏎git status` is one line.

    Two bounds. A `)` inside a word starts a word boundary even when it
    closes a substitution (`echo $(ls)#x` reads `#x` as a comment), and
    quotes nested inside `"$( … )"` are read as closing the outer ones.
    Where they lose a `git`, the anchored pattern `FAMILIES` carries for
    `git` loses it too. They can also read one bash does not run, which that
    pattern does not:
    `x="$(echo "; git log")"` reads its `git`, and so does
    `echo $(ls)#'⏎git push'`, whose `#'` removes the quote hiding it."""
    out, quote, at, boundary = [], None, 0, True
    while at < len(command):
        char = command[at]
        if char == "\\" and quote != "'":
            escaped = command[at + 1 : at + 2]
            at += 2
            if escaped == "\n":
                # `\⏎` is a line continuation, which bash removes before it
                # reads a word, so the boundary before it still holds.
                continue
            # An escaped operator is part of a word, and `shlex` would strip
            # the backslash and hand the walk a bare `;`.
            neutral = escaped and escaped in PUNCTUATION
            out.append("\\" + ("_" if neutral else escaped))
            boundary = False
            continue
        if quote:
            if char == quote:
                quote = None
            elif char in PUNCTUATION:
                # A quoted operator is part of a word, and `shlex` strips the
                # quotes that would say so: `echo ';' git x` would reach the
                # walk as a bare `;`, and a quoted `(` inside `$( … )` would
                # leave the substitution open to the end of the command.
                char = "_"
        elif char in "'\"":
            quote = char
        elif char == "#" and boundary:
            end = command.find("\n", at)
            at = len(command) if end == -1 else end
            continue
        out.append(char)
        at += 1
        boundary = quote is None and char in COMMENT_AFTER
    return "".join(out)


def command_words(command):
    """Each word the shell would run as a command, in order.

    A command word is the first word of the line or the first after `&&`,
    `||`, `;`, `|`, `&`, a newline, or a `(` that opens a subshell. Leading
    `NAME=value` assignments and the reserved words in `RESERVED` are skipped
    over, so `FOO=1 git status` and `do gh issue view $n` both reach the
    `git`. The line is split by `shlex` in POSIX mode, so a separator or a
    word inside quotes is not seen: `echo 'a; git b'` has one command word.
    Comments are removed first, by `without_comments`, so a separator inside
    one separates nothing.

    No word inside `$( … )`, `$(( … ))`, `<( … )` or `>( … )` is a command
    word, however many commands the substitution holds, and only what follows
    the `)` that closes the outermost one reaches the line again. A backtick
    substitution is tracked only as far as its first word, which is glued to
    the backtick and so is never `git`: the tokeniser strips the quotes that
    would tell a backtick token from a quoted one, so a separator inside
    backticks is read as the line's.

    Raises `ValueError` where the tokeniser does, on an unmatched quote. The
    words before the error have already been yielded, which is what lets
    `git log 'x` answer from its first word.

    The walk itself is `shell_words`, and this is its command words alone."""
    for kind, token in shell_words(command):
        if kind == "command":
            yield token


def shell_words(command):
    """The walk `command_words` describes, with every token it keeps.

    Each is a pair: `command` for a command word, `argument` for any other
    word of a command, a redirection's target included, and `operator` for
    what is left of an operator token once a substitution's parentheses are
    taken out of it. No word or operator inside a substitution is yielded.
    The rules for what is a command word, and the bounds, are
    `command_words`'; the arguments are what `only_reads` needs and the
    command words alone do not carry. Raises where `command_words` does."""
    lexer = shlex.shlex(
        without_comments(command), posix=True, punctuation_chars=PUNCTUATION
    )
    # A newline is a separator here, not whitespace. `without_comments` has
    # already removed every comment, so `#` is an ordinary character to the
    # tokeniser, whose own comment handling would swallow the newline that
    # ends a comment and the command on the next line with it.
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    position, previous, nested = True, "", 0
    for token in lexer:
        if token and set(token) <= set(PUNCTUATION):
            # `$( … )`, `$(( … ))`, `<( … )` and `>( … )`: no word inside is
            # a command word, and only what follows the `)` that closes the
            # outermost one reaches the line. One operator token can close a
            # substitution and open a subshell (`);(`), so it is walked a
            # character at a time rather than counted. The `<` or `>` of a
            # process substitution stays in what is left, which keeps the
            # first word inside it out of command position (`a;<(git s)`).
            opens = token.startswith("(") and previous.endswith("$")
            left = []
            for at, char in enumerate(token):
                if nested:
                    nested += {"(": 1, ")": -1}.get(char, 0)
                elif char == "(" and (
                    (at == 0 and opens) or token[at - 1 : at] in ("<", ">")
                ):
                    nested = 1
                else:
                    left.append(char)
            token = "".join(left)
            chars = set(token)
            position = not (chars & REDIRECTION) and bool(chars & SEPARATOR)
            if token:
                yield "operator", token
        elif nested:
            pass
        elif position:
            if token not in RESERVED and not ASSIGNMENT.match(token):
                yield "command", token
                position = False
        else:
            yield "argument", token
        previous = token


def runs_git(command):
    """Whether any command word on the line is `git` or `gh`, by basename.

    This is the `git` family's rule, and it is not a pattern because no
    pattern is right in both directions: one anchored at the start of the
    line reads every `git` after a `cd` as `other`, and an unanchored one
    reads `grep -rn git` and `cat .git/config` as runs of it.

    Four bounds, each stated so a reader who meets one knows it is a bound:

    - **A command substitution is not a command position.** No word inside
      `$( … )`, `<( … )` or `>( … )` is read, however many commands it
      holds, because the tokeniser cannot see into a double-quoted one, and
      counting only the unquoted ones would make the family depend on
      quoting nobody can see in the table. `` `git …` `` is not read either,
      but a separator inside backticks is, and `command_words` says why.
    - **A wrapper is not looked through.** `timeout 40 gh issue list`,
      `env`, `xargs`, `sudo` and the like have their own command word.
    - **The walk models separators, subshells, reserved words and
      assignments, and nothing else of the grammar.** A `case` arm's `)`,
      the `{` after `function f`, and a leading redirection (`>out git
      status`) do not put the next word in command position, an array
      assignment's `(` does (`x=(git s)`), and the basename is `git` or `gh`
      exactly, so `git-lfs` and `git.exe` are not. None of these shapes
      occurs in 358 transcripts.
    - **Where the tokeniser refuses the line, the words it read before
      refusing still count, and a line refused before any of them is judged
      by the anchored pattern `FAMILIES` carries for `git`.** So `git log 'x`
      is `git` from its first word, `git'x` from the pattern, and a quote the
      shell leaves unmatched never answers worse than that pattern does, and
      never ends a reading. A quote the walk sees unmatched only because a
      bound in `without_comments` removed its opener can:
      `echo $(ls)#'⏎git push'` is `git`.

    `only_reads` walks the same words and meets the same bounds, each
    turned toward `other` because a write charged to reading is the worse
    error: a substitution keeps the line out rather than being read
    past, a wrapper is not a neutral word, a `case` is not one either
    because its arms' commands are never in command position, a leading
    redirection keeps the line out because the command after it is never
    seen, and a refused line is `other` with no pattern to fall back to.
    The harness runs the user's shell, which can be zsh, and zsh's short
    forms hide a command the same way: `if [[ … ]] cmd`,
    `if (( … )) cmd`, `for f (…) cmd` and an `always` block, so
    `only_reads` keeps those out as well."""
    try:
        for word in command_words(command):
            if word.replace("\\", "/").rsplit("/", 1)[-1] in ("git", "gh"):
                return True
        return False
    except ValueError:
        return bool(dict(FAMILIES)["git"].search(command))


# The words that make a line `read`, by basename. A word is admitted when its
# only output is standard output, or when every option its manual gives for
# writing a file or running a program is one `writes` refuses. That is a
# reading of thirteen manuals, not a guarantee: an option the reading missed
# is `read` until `writes` names it. `sed` and `awk` are admitted under a
# stated bound: their programs can write and run, the walk cannot read a
# quoted program, and `writes` says which commands do. The next word is added
# by that criterion, with a count behind it, and `tee`, which writes the
# files it is given, never can be.
READ_WORDS = frozenset(
    [
        "sed",
        "grep",
        "rg",
        "cat",
        "head",
        "tail",
        "ls",
        "find",
        "wc",
        "awk",
        "nl",
        "sort",
        "diff",
    ]
)

# Words that neither read a file nor write one: they keep a reading line
# `read` and make no line `read` on their own. The grammar words are the ones
# the walk yields in command position (`for`, `done`, `fi`, `}`). `case` and
# `esac` are left out, because a `case` arm's `)` does not put the next word
# in command position, so the commands inside it are never seen.
NEUTRAL_WORDS = frozenset(
    [
        "cd",
        "pushd",
        "popd",
        "pwd",
        "echo",
        "printf",
        "true",
        ":",
        "test",
        "[",
        "[[",
        "read",
        "for",
        "select",
        "done",
        "fi",
        "}",
    ]
)

# What the walk cannot see into: a heredoc or here-string operator, a command
# or arithmetic substitution, a backtick, a process substitution, and bash
# 5.3's `${ … }` and `${| … }`, which run their commands in the current
# shell. Matched on the text anywhere, a quoted or commented one included,
# because the side that errs is `other`.
HIDDEN_FROM_THE_WALK = re.compile(r"<<|\$\(|`|<\(|>\(|\$\{[\s|]")

# An operator token that ends one command and opens a redirection before the
# next one's first word, glued by the tokeniser: `;>`, `&&>`, `|<`, `(>`,
# `⏎<`, and after a background `&`: `&<`, `&⏎>` and zsh's `&|>`. `&>` alone
# is not one, because bash and zsh read it as a redirection of its own.
SEPARATOR_THEN_REDIRECTION = re.compile(r"(?:[;|\n(]|&(?!>))+&?[<>]")

# `find`'s actions that delete, run a command or write a file.
FIND_WRITES = frozenset(
    [
        "-delete",
        "-exec",
        "-execdir",
        "-ok",
        "-okdir",
        "-fprint",
        "-fprint0",
        "-fprintf",
        "-fls",
    ]
)


def abbreviates(word, option):
    """Whether `word` is the long `option`, or a prefix of it the GNU option
    parser takes for it, with or without an `=value`."""
    name = word.split("=", 1)[0]
    return len(name) > 2 and option.startswith(name)


def writes(name, arguments):
    """Whether a read word's arguments make it write a file.

    `sed -i` in every spelling (`-i.bak`, `-ni`, `--in-place`, `--in`), and
    the BSD and macOS `-I`, with a single-dash word read wholesale, so
    `sed -es/a/i/ f` counts too; `sort`'s `-o` and `--output`, and its
    `--compress-program`, which runs the program it names; `rg --pre`, which
    runs its command on every file, and `rg --hostname-bin`, which runs its
    program for the host name; `find`'s `FIND_WRITES`; and
    `awk -i inplace` or `--include`.

    What sits inside a quoted program is a bound, because the walk cannot
    read it: a `sed` script's `w` and `W` commands and `w` flag write a file,
    its `e` command and `e` flag run one, and an `awk` program's
    `print > "f"`, `print | "cmd"`, `"cmd" | getline` and `system()` write or
    run. Each is `read`. Reading the program would be a parser for two
    languages, and the list of what they can do has no end this file could
    reach."""
    for word in arguments:
        short = word.startswith("-") and not word.startswith("--")
        if name == "sed" and (
            (short and ("i" in word or "I" in word)) or abbreviates(word, "--in-place")
        ):
            return True
        if name == "sort" and (
            (short and "o" in word)
            or abbreviates(word, "--output")
            or abbreviates(word, "--compress-program")
        ):
            return True
        if name == "rg" and (
            word in ("--pre", "--hostname-bin")
            or word.startswith(("--pre=", "--hostname-bin="))
        ):
            return True
        if name == "find" and word in FIND_WRITES:
            return True
        if name == "awk" and (word.startswith("-i") or abbreviates(word, "--include")):
            return True
    return False


def only_reads(command):
    """Whether every command on the line only reads: the `read` family's rule.

    Each command word is a read word or a neutral one, and at least one is a
    read word. No read word writes (`writes`), no output is redirected into
    anything but `/dev/null` or duplicated onto anything but a descriptor
    (`2>&1` and `>&2` are fine), and nothing on the line is hidden from the
    walk (`HIDDEN_FROM_THE_WALK`), which a refusal by the tokeniser counts
    as. So `cd /x && sed -n 1,5p f` and `grep -n x f | head -5` are `read`,
    and `./bin/deploy --wait | tail -3`, `ls; rm x` and `cat f > g` are not.

    It reads the command as the harness recorded it, heredoc bodies kept,
    because removing a here-string's `<<<` would leave the walk nothing to
    refuse. Any `<<` keeps a line out, which is the owner's answer to #642:
    a script handed to an interpreter gets no family of its own."""
    if HIDDEN_FROM_THE_WALK.search(command):
        return False
    commands, redirect, started, closed, previous = [], None, False, False, ""
    try:
        for kind, token in shell_words(command):
            if redirect is not None:
                harmless = token == "/dev/null" or (
                    redirect.endswith(">&") and (token.isdigit() or token == "-")
                )
                if not harmless:
                    return False
                redirect = None
            elif kind == "command":
                commands.append([token])
                started = True
            elif kind == "operator":
                if set(token) & REDIRECTION:
                    # A redirection before a command's first word keeps that
                    # word out of command position (`runs_git`'s third
                    # bound), so what the command runs is never seen:
                    # `ls; >/dev/null rm -rf x`. Here the bound keeps the
                    # line out.
                    if not started or SEPARATOR_THEN_REDIRECTION.match(token):
                        return False
                    redirect = token if ">" in token else None
                else:
                    started = not (set(token) & SEPARATOR)
                    closed = token.endswith(")")
            elif closed and not (token.isdigit() or set(previous) & REDIRECTION):
                # bash refuses a word after a closing `)`; zsh runs it as the
                # body of a short form (`if (( x )) rm a`, `for f (a b) rm
                # $f`). The walk reads it as an argument, so the command in
                # it is never seen, and the line keeps out. A descriptor
                # number and a redirection's target are not that word.
                return False
            elif commands:
                commands[-1].append(token)
            previous = token
    except ValueError:
        return False
    reads = False
    for word, *arguments in commands:
        name = word.replace("\\", "/").rsplit("/", 1)[-1]
        if (name == "[[" and "]]" in arguments[:-1]) or {"{", "}"} & set(arguments):
            # zsh runs what follows `]]` as the body of a short `if` or
            # `while` (`if [[ -f a ]] rm a`), a brace group after one, and an
            # `always` block after a closing `}` (`{ ls } always { rm a }`).
            # The walk models bash and reads each as arguments, so the
            # command in it is never seen, and the line keeps out.
            return False
        if name in READ_WORDS and not writes(name, arguments):
            reads = True
        elif name not in NEUTRAL_WORDS:
            return False
    return reads


def family(command):
    """The family of the command that RAN, with any heredoc body removed.

    A `cat > file <<'EOF' … EOF` writing a document carries the whole
    document in its command, and read whole, any runner named inside would
    get the call: a file write charged to `test`. Removing the body answers
    it for every family at once and needs no list of the words a document
    might contain.

    `analyse` hands this the command as the harness recorded it, newlines
    kept, so a command on a line of its own and one after a heredoc's
    closing line are both read; `without_heredoc_bodies` says what is
    removed. A flattened command has no closing line, so its heredoc is cut
    from the operator to the end.

    `git` is judged by `runs_git`, by command word, and `test`, `lint/type`
    and `build` by their patterns anywhere on what is left. `read` is judged
    last by `only_reads`, on the command as recorded, heredoc bodies kept,
    because any heredoc keeps a line out of it. The order is `FAMILIES`',
    first match wins."""
    recorded, command = command, without_heredoc_bodies(command)
    for name, pattern in FAMILIES:
        if name == "git":
            matched = runs_git(command)
        elif name == "read":
            matched = only_reads(recorded)
        else:
            matched = pattern.search(command)
        if matched:
            return name
    return "other"


def count(value):
    """A `usage` field as a number, or 0 when it is not one.

    `parse_time` above states this file's rule — one odd row must not end the
    report — and a value taken out of a transcript and used as an arithmetic
    operand or as a dict key with nothing checking what it is breaks it: a
    harness writing a token count as the string `"12"`, or as `null`, would
    raise `TypeError` out of a report that has already read the rest of the
    file.

    `bool` is excluded on purpose: `True + 1` is 2, so a flag landing in a
    token column would be a wrong number rather than a missing one.

    **A non-finite value is excluded for the stronger reason: it ends the
    report.** `json.loads` accepts the bare tokens `NaN`, `Infinity` and
    `-Infinity` by default and all three are `float`, so the type check
    below passes them. What happens next depends on which field carried
    one, and only one of the two outcomes is the wrong-number failure
    `bool` is excluded for. `token_totals`' sums print `nan` and exit 0.
    But `token_thirds` rounds a mean, and `round()` raises on a non-finite
    float — `ValueError` for a `NaN`, `OverflowError` for an infinity —
    which ends the report with stdout EMPTY, on the report and on `--json`
    alike.

    Every usage field except `output_tokens` reaches that `round`, through
    the sum of `CONTEXT_FIELDS` that `load` builds. That
    exception is why a probe on `output_tokens` alone reads as harmless: it
    is the one field where the crash does not happen."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return 0
    try:
        finite = math.isfinite(value)
    except OverflowError:
        # An `int` too large to have a float of its own. `json.loads` builds
        # an arbitrary-precision `int` from any integer literal, and
        # `math.isfinite` converts to float before it answers — so ASKING the
        # question raises, inside the funnel that exists to keep such a value
        # out. Returning 0 answers it the way every other arm here does, and
        # it also keeps the value away from `token_thirds`' division, which
        # raises on the same int for the same reason one frame later.
        return 0
    return value if finite else 0


def message_key(message, row, number):
    """A key for one assistant message that is always hashable.

    A harness writing `message.id` as a list makes it unusable as a key, and
    both readers put it straight into a `set`. The row's own uuid is the next
    answer and the row's position is the floor — the three-step fallback
    `load` documents, with the type check it needs."""
    for candidate in (message.get("id"), row.get("uuid")):
        if isinstance(candidate, str) and candidate:
            return candidate
    return f"row-{number}"


# The tools whose duration is somebody else's work, where the harness charges
# that work to the call at all.
#
# **On the harness measured here it does not, and that is worth knowing before
# reading `delegated_s`.** An `Agent` call's own tool_use-to-tool_result
# interval is 1.5-3.7 seconds across 67 spawns of three runs, and each
# subagent's transcript OPENS at its spawn's result stamp -- 61 of those 67
# within one second, the six misses being subagents of subagents, which have
# no call in the main transcript at all. So the result is written when the
# spawn is ACCEPTED, the agent then runs for a median of about 1,000 seconds,
# and that interval is in NO column of any row. It is the gap between the
# cycle that spawned and the next row's first call: `analyse` starts a
# window's `span_s` at that first call (`span` below) and never counts the gap
# before it (the model walk's `turn_key is not None` guard), whether the wait
# is above the 900-second ceiling or below it. Measured over the same three
# runs, the interval between one row's last call and the next row's first is
# 12-31% of each run's wall clock, and the wait is 98% of that.
#
# The exclusion below is therefore right and nearly free here, and it is the
# whole answer on a harness that writes the result at completion. What it is
# NOT is the removal of a double count of the agent's own work -- that work is
# in no column of any row, between two of them, and moving it into
# `delegated_s` is a decision about what that column measures rather than a
# defect in what it measures.
#
# **A name, and disclosure rather than a second signal.** A spawn's `input`
# also carries `subagent_type`, so a harness renaming the tool could be
# survived by matching on that field instead. The mode answers a rename the
# other way on purpose: it names the count it found and refuses to print a
# table when it found none, rather than defending a shape nobody has seen
# change. A defence against a rename that
# has not happened is a defence nothing can test; a count of zero beside the
# transcript path is a reading somebody can act on.
DELEGATING = ("Agent",)

# How far a segment transcript's OPENING stamp may sit from a spawn's result
# stamp and still be read as that spawn's segment.
#
# The block above counts 61 of 67 spawns within one second. Over 43 runs,
# with the one-to-one rule `join_segments` uses, 296 of 349 segment
# transcripts are named at 1.0s and 301 at 2.0s. So widening to two seconds
# buys five segments of 349 and doubles the window a batch of two spawns can
# match the wrong one in, and the remainder it does not buy is structural --
# those 43 runs hold 349 segment transcripts against 305 `Agent` calls, so 44
# of them have no call in the parent to be named by at ANY tolerance.
#
# Which is why the report prints this number and the count on each side that
# went unmatched, rather than treating the join as a fact. A tolerance is a
# reading about a harness, and the harness is not this file's.
JOIN_TOLERANCE_S = 1.0


def spawn_labels(payload):
    """What a delegating call says it spawned, as strings.

    Read at the block rather than out of the call's `command`. `load` writes
    a call carrying no `command` field as a JSON dump of its whole input and
    then collapses the result's whitespace, so recovering `subagent_type`
    from that string means re-parsing JSON whose string values have already
    been rewritten. Here the two fields are still the values the harness
    wrote.

    A field that is not a non-empty string reads as absent, the floor
    `tool_name` takes one function down: a label this file cannot print is a
    label that was never there, and the cycle still gets its row. The row is
    what the reading needs; the name on it is what makes the row easy to
    read."""
    labels = {}
    for field in ("subagent_type", "description"):
        value = payload.get(field)
        if isinstance(value, str) and value:
            labels[field] = value
    return labels


def tool_name(value):
    """A `tool_use` block's `name` as a string, or `?` when it is not one.

    Two readers consume this one field and each dies on a different shape,
    which is why the check is here rather than at either of them. `analyse`
    keys `by_family` by it, so a list or an object raises `TypeError:
    unhashable type` before anything has printed, the token block included.
    `report` prints it under a `:<12` format spec, so a `null` hashes fine,
    passes `analyse`, and raises in the `by family` block instead, with the
    span and token lines already on screen.

    `?` is also what a block carrying no `name` gets, so a name this file
    cannot use reads as a name that was never there. The call is charged to
    `?` rather than to its family, which is the same direction `count` and
    `message_key` take: a smaller answer rather than none at all."""
    return value if isinstance(value, str) and value else "?"


def load(path):
    """Tool calls paired with their results, plus each turn's context, its whole input side.

    A turn is one assistant MESSAGE that carries at least one tool_use,
    keyed by the message id — a harness writes one message as one row per
    content block, every row carrying the same id — with the row's uuid and
    then the row itself as fallbacks. Counting per tool_use block instead
    pins tools-per-turn at ~1.00 structurally: five runs of two agent types
    read exactly 1.00 that way. A transcript with none of the three keys
    degrades to one turn per row — a floor, never an inflated ratio."""
    pending, calls, turns = {}, [], []
    counted = set()
    with open(path, encoding="utf-8", errors="replace") as handle:
        for number, line in enumerate(handle):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict):
                continue
            stamp = row.get("timestamp")
            message = row.get("message")
            if not isinstance(message, dict):
                continue
            content = message.get("content")
            if not stamp or not isinstance(content, list):
                continue
            usage = message.get("usage")
            if not isinstance(usage, dict):
                usage = {}
            turn_key = message_key(message, row, number)
            carries_call = False
            for block in content:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    carries_call = True
                    call_id = block.get("id")
                    if not isinstance(call_id, str):
                        # Unpairable: `pending` is keyed by it, and a call
                        # with no result has no duration to charge anywhere.
                        continue
                    payload = block.get("input")
                    if not isinstance(payload, dict):
                        payload = {}
                    text = payload.get("command", "")
                    ran = text if isinstance(text, str) and text else None
                    if ran is None:
                        text = json.dumps(payload, ensure_ascii=False)
                    flat = " ".join(text.split())
                    pending[call_id] = (
                        stamp,
                        tool_name(block.get("name")),
                        flat,
                        turn_key,
                        spawn_labels(payload),
                        flat if ran is None else ran,
                    )
                elif block.get("type") == "tool_result":
                    result_id = block.get("tool_use_id")
                    started = (
                        pending.pop(result_id, None)
                        if isinstance(result_id, str)
                        else None
                    )
                    if started:
                        began, tool, text, turn, spawn, ran = started
                        start, end = parse_time(began), parse_time(stamp)
                        if start and end:
                            calls.append(
                                {
                                    "start": start,
                                    "end": end,
                                    "tool": tool,
                                    "command": text,
                                    # The command as the harness recorded it,
                                    # newlines kept, and what `family` reads:
                                    # flattening joins a line to the
                                    # one before it and a heredoc's closing
                                    # line to its body. Every PRINTED command
                                    # reads `command`. A call with no command
                                    # string holds the same flattened dump.
                                    "ran": ran,
                                    "turn": turn,
                                    # Empty for every call that delegated
                                    # nothing, which is almost all of them.
                                    # `spawn_cycles` reads it only for the
                                    # calls `DELEGATING` names.
                                    "spawn": spawn,
                                }
                            )
            # Once per message, not once per block: a split message's later
            # rows repeat its usage, and a multi-call row would count its
            # tokens once per call.
            #
            # **Input-side fields only, and the first row is the right one for
            # them.** `CONTEXT_FIELDS` are fixed when the request is made, so
            # every row of a split message repeats them unchanged -- the first
            # and the last row of 13,425 messages read identical in
            # `input_tokens` and `cache_read_input_tokens`, and in two crafter
            # transcripts of 2026-12-02 no split message differs in any of the
            # three -- so the growth across rows that `token_totals` takes the
            # maximum over does not reach this reader. A call's context is the
            # sum of the three, the count `largest_context` takes for the same
            # message.
            #
            # The tuple carries no `output_tokens`: that is the one field that
            # does grow across rows, so the first row's value is a partial
            # count. A consumer that needs it takes the maximum across the
            # message's rows, the way `token_totals` does.
            if carries_call and turn_key not in counted:
                counted.add(turn_key)
                turns.append(
                    (
                        stamp,
                        sum(count(usage.get(field)) for field in CONTEXT_FIELDS),
                    )
                )
    calls.sort(key=lambda c: c["start"])
    return calls, turns


def strip_pipe(command):
    """The command without its output plumbing.

    Two runs that differ only after the pipe produced the same work twice."""
    return re.split(r"\s*\|\s*(?!\|)", command)[0].strip()


def analyse(calls, turns, delegated=()):
    """The numbers for one call list. `delegated` names the tools whose own
    duration is somebody else's work.

    **Called without `delegated`, every number below is the plain reading's,
    and `--spawns` leaves it as it is**, which is deliberate rather than
    incidental. Changing what the plain reading prints would make every
    reading already published incomparable with the next one, with nothing
    on the page saying so.

    A reading published under an earlier family rule differs from this one
    in `by_family`, `unnamed` and the two repeats figures, which keep only
    `test`, `lint/type` and `build`, and `report_segments` prints which rule
    each difference comes from. No other number differs, `command_s` and
    `model_s` included.

    So `delegated_s` is 0.0 for the whole-run call, and it means exactly
    *how much of this window's command time was removed because it ran
    somewhere else* — nothing was, so it is zero. It is NOT a claim that the
    run delegated nothing: the `Agent` row of `by_family` is where that
    question is answered, and a cycle row is where the removal happens.

    What a delegated call goes on counting toward, because the orchestrator
    really did make it: `calls`, `tools_per_turn`, the turn walk that bounds
    the model gaps, and its own `by_family` row. What it is kept out of:
    `command_s`, `slowest`, and the repeat groups. A prompt is not a check,
    so a prompt re-sent is not a check re-run, and a twenty-minute wait at
    the top of `slowest` tells a reader something they already know."""
    if not calls:
        return None
    # The last call to END, and not the last to BEGIN. `load` sorts by start,
    # so `calls[-1]` is whichever call went out last, and a long-lived one --
    # a background command, a suite spanning the whole window -- ends after
    # it. Reading that element's end gives a window shorter than a single call
    # the window holds: 995s against a `Bash` call of 1000s, while
    # `command_s` counts that call in full, so the share would be taken
    # against a whole that does not contain its own part.
    span = (max(c["end"] for c in calls) - calls[0]["start"]).total_seconds()
    command_time = delegated_time = 0.0
    for call in calls:
        seconds = (call["end"] - call["start"]).total_seconds()
        if call["tool"] in delegated:
            delegated_time += seconds
        else:
            command_time += seconds

    # Model time: the last result of one TURN to the first call of the next.
    # Two calls issued together are one turn — the wait between the first
    # result and the second call's row is the batch executing, not the model
    # thinking — and the gap after a batch runs from its last result, not
    # from whichever call sorts last by start.
    model_time, gaps = 0.0, []
    turn_key = turn_end = None
    for call in calls:
        if turn_key == call["turn"]:
            turn_end = max(turn_end, call["end"])
            continue
        if turn_key is not None:
            gap = (call["start"] - turn_end).total_seconds()
            if 0 <= gap < 900:
                model_time += gap
                gaps.append(gap)
        turn_key, turn_end = call["turn"], call["end"]

    by_family = defaultdict(lambda: [0, 0.0])
    unnamed = defaultdict(float)
    # Each call's family, kept beside it for `slowest`, where a posted body
    # names a call by its family because it carries no command text.
    kinds = []
    for call in calls:
        key = family(call["ran"]) if call["tool"] == "Bash" else call["tool"]
        kinds.append(key)
        seconds = (call["end"] - call["start"]).total_seconds()
        by_family[key][0] += 1
        by_family[key][1] += seconds
        if key == "other":
            unnamed[strip_pipe(call["command"])] += seconds

    exact, stripped = defaultdict(list), defaultdict(list)
    for call in calls:
        seconds = (call["end"] - call["start"]).total_seconds()
        if call["tool"] in delegated:
            # A spawn's `command` is the JSON dump of its whole input, prompt
            # included, so `family` reads a prompt as a command line -- a
            # prompt naming `pytest` outside a heredoc classifies as a test
            # run, and two spawns carrying the same prompt would then read as
            # a check re-run for a result already in hand. Kept out here
            # rather than everywhere, because the whole-run reading passes no
            # `delegated` and stays comparable with the readings published.
            continue
        if family(call["ran"]) not in ("test", "lint/type", "build"):
            continue
        exact[call["command"]].append(seconds)
        stripped[strip_pipe(call["command"])].append(seconds)

    def wasted(groups):
        # Every run after the first produced a result already in hand.
        return sum(sum(sorted(v)[:-1]) for v in groups.values() if len(v) > 1)

    return {
        "span_s": span,
        "command_s": command_time,
        "model_s": model_time,
        "calls": len(calls),
        # `call_turns` is `tools_per_turn`'s own denominator, returned beside
        # it in `--json`. It is NOT the token line's turn count: that one is
        # every assistant message carrying `usage`, over the whole run, where
        # this one is the messages of THIS transcript that sent a call.
        # Printed without saying so, the two invite a reader to divide one
        # into the other — 1.08 tools per turn beside 659 turns and 211 calls.
        "call_turns": len(turns),
        "tools_per_turn": len(calls) / max(len(turns), 1),
        "gap_mean_s": (sum(gaps) / len(gaps)) if gaps else 0.0,
        "by_family": {
            k: {"calls": v[0], "seconds": v[1]} for k, v in by_family.items()
        },
        "slowest": sorted(
            (
                {
                    "seconds": (c["end"] - c["start"]).total_seconds(),
                    "command": c["command"][:110],
                    "family": kind,
                }
                for c, kind in zip(calls, kinds, strict=True)
                if c["tool"] not in delegated
            ),
            key=lambda d: -d["seconds"],
        )[:8],
        # The command time this window did not spend: a call whose work ran
        # in another transcript, removed from `command_s` above and reported
        # here instead. Zero whenever `delegated` is empty, which is every
        # whole-run reading -- see the docstring for why that is not the
        # claim that nothing was delegated.
        "delegated_s": delegated_time,
        "repeat_exact_s": wasted(exact),
        "repeat_same_work_s": wasted(stripped),
        # The command that cost the most of what the table could not name.
        # `other` is the family with no meaning of its own, so a runner these
        # patterns do not know disappears into it and the `test` row goes on
        # reading as *no test run happened*, silently. Naming the command turns
        # that into something the next reader can act on: it is the exact
        # string a family would have to learn. Grouped by `strip_pipe` so the
        # same work behind two different pipes is one entry, the way the
        # repeats lines already count it.
        "unnamed": (max(unnamed.items(), key=lambda kv: kv[1])[0] if unnamed else ""),
        "context_growth": token_thirds(turns),
        "first_call_context": context_ends(turns)[0],
        "last_call_context": context_ends(turns)[1],
    }


def spawn_cuts(calls):
    """The spawns in result order, and the times the run is cut at.

    Ordered by when each spawn call's RESULT arrived rather than by when the
    call went out, because that is what bounds a cycle. Two agents spawned in
    one batch have their results land at different times, and the second
    one's cycle is the window that ends at its result — its own call sits
    inside the first one's cycle, which is where the orchestrator actually
    made it.

    A result arriving is a transcript fact; what it MEANS is the harness's.
    `DELEGATING` above carries the measurement: on the harness measured
    there, it means the spawn was accepted rather than the report having
    arrived.

    The cuts are run through a running maximum so they never go backwards. A
    harness writing a result before the call it answers gives that call a
    negative duration, and non-monotone cuts would overlap windows whose
    whole job is to partition. `share`'s non-positive span is the same shape
    one reader over, answered the same way: the numbers stay internally
    consistent instead of the slice inverting."""
    found = sorted(
        (c for c in calls if c["tool"] in DELEGATING),
        key=lambda c: (c["end"], c["start"]),
    )
    if not found:
        return [], []
    cuts = [min(c["start"] for c in found)]
    for spawn in found:
        cuts.append(max(cuts[-1], spawn["end"]))
    return found, cuts


def in_windows(cuts, items, when):
    """`items` in the `len(cuts) + 1` windows those cuts define.

    Assignment is by ONE instant per item — a call's start, a turn's stamp —
    which is what makes the windows a partition: every item has exactly one
    of those and every instant falls in exactly one window. Assigning a call
    by overlap would put one that outlived the cut its row ends at in two
    rows, and a sum over the rows would then come out larger than the run."""
    windows = [[] for _ in range(len(cuts) + 1)]
    for item in items:
        windows[bisect.bisect_right(cuts, when(item))].append(item)
    return windows


def spawn_cycles(calls, turns):
    """The run sliced at its spawn cycles, every call in exactly one slice.

    A spawn is an `Agent` `tool_use` block. Cycle *N* ends when spawn *N*'s
    result arrives and begins where the row before it ended, so the slices
    are, in order:

      head      before the first spawn went out — the run's framing
      cycle 1   the first spawn going out, until its result arrives
      cycle N   spawn N-1's result arriving, until spawn N's arrives
      tail      after the last spawn's result — the run's closing work

    **Cycle 1 is not the same shape as the others and a reader has to know
    it.** Cycles 2..N each carry the window in which the orchestrator
    verified the previous report and framed the next prompt. Cycle 1 carries
    neither: the run's own start is a boundary a script can take, and the
    head row is where that work goes. The head printed beside cycle 1 is what
    keeps the two readable together.

    **What no boundary here can separate**, said here rather than found
    later: between spawn N-1's result arriving and spawn N going out, the
    orchestrator waits on that agent, verifies the report it eventually
    hands over, and frames the next prompt — and no transcript field marks
    where any of those ends. The whole window is charged to cycle N. That is
    why a cycle row is read as a band and not as an attribution, and it is
    the one thing a split per act would answer.

    **The waiting is NOT in that band on the harness measured in
    `DELEGATING`, and a reader has to know where it went.** A subagent runs
    for a median of about 1,000 seconds there while the orchestrator issues
    nothing, and that whole interval falls between two rows: it precedes the
    next row's first call, where `span_s` begins and where the model walk
    starts counting. So a cycle's `model_s` is the orchestrator's own gaps
    and not the wait, the rows partition the run's CALLS rather than its
    time, and 12-31% of a measured run's wall clock is in no row at all.

    The turns are sliced by the same cuts, because `analyse` reads that list
    for its own denominator: handed the whole run's, a window's calls would
    be divided by the run's turns. A turn's stamp is the timestamp of the
    message that sent its calls, so it lands where its calls do."""
    found, cuts = spawn_cuts(calls)
    if not found:
        return []
    call_windows = in_windows(cuts, calls, lambda c: c["start"])
    stamped = [(parse_time(stamp), value) for stamp, value in turns]
    turn_windows = in_windows(
        cuts,
        # A stamp that will not parse has no window to fall in. It is dropped
        # from the denominator rather than charged to a guess, which is the
        # direction `parse_time` already takes for a call.
        [t for t in stamped if t[0] is not None],
        lambda t: t[0],
    )
    rows = []
    for index in range(len(cuts) + 1):
        if index == 0:
            labels = {
                "kind": "head",
                "cycle": 0,
                "subagent_type": "",
                "description": "",
            }
        elif index == len(cuts):
            labels = {
                "kind": "tail",
                "cycle": len(found) + 1,
                "subagent_type": "",
                "description": "",
            }
        else:
            spawn = found[index - 1].get("spawn") or {}
            labels = {
                "kind": "cycle",
                "cycle": index,
                "subagent_type": spawn.get("subagent_type", ""),
                "description": spawn.get("description", ""),
            }
        rows.append(
            {**labels, "window": call_windows[index], "turns": turn_windows[index]}
        )
    return rows


def measure_cycles(calls, turns):
    """Every slice's own numbers, from the same `analyse` the whole run uses.

    `found` is the count of spawns, and it is returned even when it is zero
    because a caller that reads only `rows` cannot tell *this run delegated
    nothing* from *this file no longer recognises a spawn*. A harness that
    renames the tool brings the second, and an empty table read as the first
    hides it.

    `delegated=DELEGATING` is the whole difference between a cycle row and
    the whole-run row: whatever interval an `Agent` call spans is work that
    ran in another transcript, and charging it here too would count it
    twice. How much of that work the interval actually covers is the
    harness's answer rather than this file's, and `DELEGATING` carries the
    measurement for one harness.

    A slice with no calls keeps its row with `numbers` at null. A head of
    nothing is a real reading — the run's first act was a spawn — and
    dropping the row would stop the rows partitioning the run, which is the
    one property the sum over them rests on.

    The numbers are NESTED under `numbers` rather than spread beside the
    labels, because `analyse` already returns a key called `calls` and a row
    naming its own call count would have to shadow it. Nesting also lets a
    case assert that a cycle's keys are the whole run's keys, which is what
    keeps a second meter from being hand-rolled here."""
    rows = []
    for row in spawn_cycles(calls, turns):
        rows.append(
            {
                "kind": row["kind"],
                "cycle": row["cycle"],
                "subagent_type": row["subagent_type"],
                "description": row["description"],
                "numbers": analyse(row["window"], row["turns"], DELEGATING),
            }
        )
    return {"found": len(spawn_cuts(calls)[0]), "rows": rows}


def context_ends(turns):
    """The context of the first and of the last counted call, in file order.

    A counted call is one `token_thirds` counts: a turn whose context is
    positive, for the reason that function's filter gives. The count is the
    one `token_thirds` averages, so the two calls and the three means are
    numbers of one kind. Two counts `count` accepted as finite can sum to one
    that is not, or to an integer no float holds, and such an end is charged
    0, as `token_thirds` charges a mean it cannot compute, never carried out
    as an infinity a reader would take for a measurement. A finite end is
    rounded to a whole number. A transcript with no counted call gives
    `[0, 0]`, and the report prints no line where either end is 0."""
    inputs = [t[1] for t in turns if t[1] > 0]
    if not inputs:
        return [0, 0]
    ends = []
    for end in (inputs[0], inputs[-1]):
        try:
            ends.append(round(end) if math.isfinite(end) else 0)
        except (OverflowError, ValueError):
            ends.append(0)
    return ends


def token_thirds(turns):
    """The mean context over each third of the run, as whole numbers.

    **`count` answers for each value that enters; this answers for the sum.**
    Two counts it accepted as finite can add to one that is not, and this is
    the one site in the file that converts a derived number to an `int`. Both
    routes end the report with stdout empty, on the report and on `--json`
    alike: two floats near the top of the range summing to an
    infinity, which `round` refuses; and two integers that each have a float
    where their sum does not, which the division refuses. A single third can
    also sum past the range on its own, so no per-turn guard reaches it.

    A mean the file cannot compute is charged 0, the direction every funnel
    here takes — never carried out as an infinity, which a reader would take
    for a measurement.

    **The rule this site is one member of, and where it is enforced.**
    Every site in this module that converts a number to an `int` carries a
    guard: a finiteness test on the same operand in the enclosing
    conditional, or a `try` catching both `OverflowError` and `ValueError`.
    The class is not a list anybody maintains — `tests/skills/test_session_cost.py`
    enumerates the sites from this file's own syntax tree and decides
    membership by invoking Python's integer-conversion protocol on an
    operand, so a conversion written under any name at all is a member. Add
    an unguarded one and that check names it with its unit.

    **Two shapes the rule does not reach, so nobody has to rediscover them.**
    A **subscript** bound converts through `__index__` and is excluded,
    because telling a derived bound from `len(inputs) // 3` needs provenance
    the walk does not have. And the true **division** two lines up is not a
    conversion at all: `sum(part) / len(part)` raises `OverflowError` on two
    integers that each have a float where their sum does not, which is why
    the `try` around it is doing work the finiteness test below cannot do."""
    # Strictly positive, not truthy. A truthiness test on a SIGNED number
    # drops a zero and KEEPS A NEGATIVE, and the negative is the half that
    # matters: six turns whose first three carry minus ten input tokens would
    # give a growth of [-10, 0, 10] and print the context line off a baseline
    # no harness can mean. Zero is dropped too -- `count` answers 0 both for a
    # field a harness never wrote and for one it wrote as 0, so this file
    # cannot tell a turn that spent nothing from a turn nobody measured, and a
    # mean is the wrong place to guess.
    inputs = [t[1] for t in turns if t[1] > 0]
    if len(inputs) < 3:
        return []
    third = len(inputs) // 3
    means = []
    for part in (inputs[:third], inputs[third : 2 * third], inputs[2 * third :]):
        if not part:
            continue
        try:
            mean = sum(part) / len(part)
        except OverflowError:
            # An integer sum with no float of its own. The question cannot be
            # asked, which is the same answer the funnels above give.
            mean = math.inf
        means.append(round(mean) if math.isfinite(mean) else 0)
    return means


def subagent_transcripts(path):
    """Every `*.jsonl` under the `<session-id>/subagents/` directory beside
    this transcript.

    A run's segments are written to a directory named after the main
    transcript's own basename, which is the layout `newest` already walks.
    The directory is WALKED rather than listed, so a harness that nests one
    segment's transcripts under another still has that spend counted.

    A missing directory is the ordinary case — a segment measured on its own
    has no subagents beside it — and it returns nothing rather than raising."""
    base = os.path.basename(path)
    session = base[: -len(".jsonl")] if base.endswith(".jsonl") else base
    root = os.path.join(os.path.dirname(os.path.abspath(path)), session, "subagents")
    if not os.path.isdir(root):
        return []
    found = []
    for directory, _dirs, files in os.walk(root):
        found += [os.path.join(directory, f) for f in files if f.endswith(".jsonl")]
    return sorted(found)


def opening_stamp(path):
    """A transcript's first parseable `timestamp`, or None.

    **What no other reader here returns.** `load` returns PAIRED tool calls
    only, so a transcript's opening row is in nothing any other reader here
    produces — and the opening is exactly what the join needs, because the
    measurement above `DELEGATING` is taken against it: a subagent's
    transcript OPENS at its spawn's result stamp.

    Joining on the segment's first tool CALL instead would be late by however
    long the agent read and thought before calling anything — about 110,000
    characters of payload can arrive before an agent's first call — so the
    tolerance would have to widen from a second to minutes, and a window that
    wide matches the wrong spawn in a batch of two.

    Stops at the first usable stamp rather than reading the file. A file that
    cannot be opened, holds no parseable line, or carries no stamp at all
    returns None and is named by nobody: the same direction `tool_name` and
    `count` take one reader over, a smaller answer rather than none."""
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict):
                    continue
                when = parse_time(row.get("timestamp"))
                if when:
                    return when
    except OSError:
        return None
    return None


# What a harness writes into a running agent's own transcript when the
# coordinator sends it a new message.
#
# **The evidence, over 350 segment transcripts.** 41 of them hold an idle gap
# at or above `analyse`'s 900-second ceiling, 82 such gaps in all, and the row
# after a gap is a `type=user` row carrying `isMeta` and a bare string in 61
# of the 82. Of those, the ones
# beginning with the sentence below are the coordinator's; the rest are the
# harness talking to the agent about itself -- a response cut off mid-stream,
# a background-task notification -- and splitting at those would cut one
# stretch of work in half.
#
# **So the marker is the sentence and not the row shape**, and the cost is
# that a harness rewording it stops every split. That failure is loud rather
# than silent: a file that can no longer be cut falls to the floor below,
# which prints one row AND names the idle gap the span now covers. A reader
# sees a segment that worked for 37 seconds reported over two hours with a
# line saying why. The alternative -- splitting on `isMeta` alone -- fails
# the other way, cutting a working stretch in two with nothing on the page.
COORDINATOR_MESSAGE = "The coordinator sent a message while you were working:"


def resume_cuts(path):
    """The stamps at which a coordinator's new message restarted this segment.

    A resumed agent's transcript holds several stretches of work in one file,
    and read whole it reports a span covering every idle gap between them —
    a segment that worked for 37 seconds reading as two hours. The hand
    method splits the file by eye and measures one slice; these are the cuts
    it makes.

    Run through a running maximum, the way `spawn_cuts` runs its own: cuts
    that go backwards would overlap the windows they exist to partition.

    A file that cannot be opened or holds no marker returns nothing, and the
    segment is one row — with `widest_idle_gap` naming what that row's span
    then covers."""
    cuts = []
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict) or row.get("type") != "user":
                    continue
                if not row.get("isMeta"):
                    continue
                message = row.get("message")
                if not isinstance(message, dict):
                    continue
                content = message.get("content")
                if not isinstance(content, str):
                    continue
                if not content.lstrip().startswith(COORDINATOR_MESSAGE):
                    continue
                when = parse_time(row.get("timestamp"))
                if when:
                    cuts.append(max(when, cuts[-1]) if cuts else when)
    except OSError:
        return []
    return cuts


def widest_idle_gap(calls):
    """The longest stretch inside these calls in which the agent issued
    nothing, or 0.0 where there is none worth naming.

    Only gaps at or above `analyse`'s 900-second ceiling count, because that
    is the gap the model walk already drops: below it the wait is in
    `model_s` and a reader can see it, and at or above it the time is in the
    span and in no other column. Naming it is the floor for a file that has
    an idle gap and no marker to cut it at."""
    widest = 0.0
    for before, after in itertools.pairwise(calls):
        gap = (after["start"] - before["end"]).total_seconds()
        if gap >= 900:
            widest = max(widest, gap)
    return widest


def join_segments(openings, spawns):
    """Each segment paired with the spawn whose result it opened at, or None.

    `openings` is `[(path, opened)]` and `spawns` the `Agent` calls. A
    segment takes the nearest UNCLAIMED spawn result within
    `JOIN_TOLERANCE_S`, segments considered in opening order, and each spawn
    is claimed at most once.

    **The claim is what keeps a batch of two from naming one agent twice.**
    Two segments opening at the same instant and one spawn between them is a
    real shape — a nested transcript opens whenever its own parent spawned
    it, which can be the same second — and without the claim both rows carry
    the same name and a reader adding a column counts one segment twice.

    **A segment that matches nothing is named by nobody rather than by its
    nearest spawn.** The unnamed count is the reading: over 43 runs, 44 of
    349 segment transcripts have no `Agent` call in their parent at all,
    because a subagent of a subagent is spawned from a
    transcript the parent never sees. Naming those by proximity would put a
    confident wrong name on every one of them.

    Returns the pairs in opening order and how many spawns went unclaimed.
    Both counts are returned even when they agree, for the reason
    `report_spawns` prints its own: a join that silently matched nothing
    reads exactly like a run that spawned nothing."""
    claimed = [False] * len(spawns)
    paired = []
    for path, opened in sorted(openings, key=lambda pair: pair[1]):
        best = None
        for index, call in enumerate(spawns):
            if claimed[index]:
                continue
            distance = abs((opened - call["end"]).total_seconds())
            if distance <= JOIN_TOLERANCE_S and (best is None or distance < best[1]):
                best = (index, distance)
        if best is None:
            paired.append((path, None))
        else:
            claimed[best[0]] = True
            paired.append((path, spawns[best[0]]))
    return paired, claimed.count(False)


def segment_slices(transcript, labels):
    """One transcript's rows — one per stretch of work, not one per file.

    **One row is one segment, and a resumed agent's file holds several.** The
    coordinator sends a running agent a new message, the agent goes on in the
    same transcript, and the idle gap between the two stretches belongs to
    neither. Read whole, the file reports a span covering that gap: on this
    repository's own fixture, 140.1 minutes for an agent that worked for 37
    seconds.

    **Every slice carries the file's name, because only the file's opening
    can be joined.** A resume has no `Agent` call of its own in any
    transcript — the coordinator sent a message, it did not spawn — so the
    second slice would otherwise read as a segment nobody spawned, and the
    unnamed count, which is a reading about the harness, would climb with
    every resume.

    **The token figure stays the file's and rides its first slice.**
    `token_totals` keys a streamed message by its id and keeps the largest
    count each field reached; re-deriving that per slice would duplicate the
    rule, and a message whose rows straddled a boundary would be counted in
    both. So later slices carry `None` and the table prints a dash, which is a
    reader seeing there is nothing to add rather than adding a number twice.
    What that gives up is a per-slice token column, stated here rather than
    left to be found.

    **The largest context is the slice's own, unlike the tokens.** It is one
    turn's figure and a turn has one stamp, so each turn falls in exactly one
    slice and nothing is counted in two; `largest_context` reads it per
    window, and a resumed agent's later slices are where it grows.

    **A cut is a marker and not a stretch of work, so a window with no call
    in it is not a row.** The coordinator can send one message and then
    another before the agent acts; the empty window between them would print
    as a slice the agent never worked, push every later `N/of` up by one, and
    borrow `no paired call` from the whole-transcript case below. The file
    that paired no call anywhere still owes its one row.

    Where there is no marker and an idle gap anyway, the file is one row and
    `idle_gap_s` says what that row's span covers."""
    calls, turns = load(transcript)
    cuts = resume_cuts(transcript)
    if not cuts:
        return [
            {
                **labels,
                "slice": 1,
                "slices": 1,
                "idle_gap_s": widest_idle_gap(calls),
                "spawns": sum(1 for c in calls if c["tool"] in DELEGATING),
                "numbers": analyse(calls, turns),
                "tokens": token_totals([transcript]),
                "largest_context": largest_context(transcript)[0],
            }
        ]
    call_windows = in_windows(cuts, calls, lambda c: c["start"])
    stamped = [(parse_time(stamp), value) for stamp, value in turns]
    turn_windows = in_windows(
        cuts,
        # A stamp that will not parse has no window to fall in, and is
        # dropped rather than charged to a guess — `spawn_cycles` takes the
        # same direction for the same reason.
        [t for t in stamped if t[0] is not None],
        lambda t: t[0],
    )
    # A window with no call in it is not a stretch of work. The coordinator
    # can send one message and then another before the agent acts, and the
    # empty window between them would print as a slice the agent never worked
    # -- and push every later `N/of` up by one, so the second of two stretches
    # would read `3/3`. It would also borrow `no paired call`, which means a
    # whole transcript that read and thought and spent tokens, for a slice
    # that spent nothing. Reachable and not observed: zero call-less slices
    # across 43 runs.
    #
    # The `or [0]` is the file that paired no call at all. It still owes its
    # row, for the reason `measure_segments`' docstring gives.
    kept = [i for i in range(len(cuts) + 1) if call_windows[i]] or [0]
    contexts = largest_context(transcript, cuts)
    rows = []
    for position, index in enumerate(kept):
        window = call_windows[index]
        rows.append(
            {
                **labels,
                "slice": position + 1,
                "slices": len(kept),
                # Within a slice the gap is named too: a coordinator can send
                # a message to an agent that then idles again for its own
                # reasons, and one marker does not answer for the whole file.
                "idle_gap_s": widest_idle_gap(window),
                # Per SLICE and not per file: a resumed agent's breach
                # belongs to the stretch it happened in, and the breach line
                # `report_breaches` prints has to name which agent — and
                # which of its stretches — did it.
                "spawns": sum(1 for c in window if c["tool"] in DELEGATING),
                "numbers": analyse(window, turn_windows[index]),
                # The first KEPT slice, not window 0, which may have been
                # dropped as empty. The figure is the file's and rides one row.
                "tokens": token_totals([transcript]) if position == 0 else None,
                "largest_context": contexts[index],
            }
        )
    return rows


def measure_segments(path, calls):
    """One row per spawned segment of this run, read from that segment's own
    transcript rather than from the parent's columns — or, where `path` is a
    resumed agent's own transcript with nothing beside it, one row per
    stretch of work in that file (the branch at the end).

    **This is the number that is in no other column.** A cycle row's
    `delegated` is the `Agent` call's own tool_use-to-tool_result interval,
    which on the measured harness is seconds because the result is written
    when the spawn is ACCEPTED; the agent then goes on working for a median
    of about 700 seconds, and that interval is in none of `--spawns`'
    columns, in any row. It is in the segment's own file, and this opens it.

    **The 700 is this mode's own reading, and it is not the 1,000
    `spawn_cycles` carries.** Over every segment row of 43 runs with a
    `subagents/` directory, the median is 716 s over 381 named rows and 664 s
    over all 433, and 1,000 is the MEAN (1,018), a different statistic
    wearing the same word. The population grows with every run, so re-derive
    rather than quote — an aggregate is not a coordinate.

    A row's numbers come from `analyse` with no `delegated`, which is the
    PLAIN reading — exactly what a person running this script against that
    one transcript gets, taken over one slice's calls and turns where the
    coordinator restarted it. That is the point: the mode does what the hand
    method does, so a row has to be the same number that method produces,
    not a second meter with its own rules.

    A row's tokens cover that segment's OWN file only. The run total sums the
    whole tree, so the two are different numbers on purpose and the column is
    summable only with the parent's own row — `report_segments` says so,
    because a column that looks summable and is not invites a silent wrong
    total.

    A transcript with no paired tool call keeps its row with `numbers` at
    null. A segment that read and thought and called nothing is a real
    reading and it spent tokens the run paid for, which is the same case
    `report_tokens` answers."""
    found = subagent_transcripts(path)
    spawns = sorted(
        (c for c in calls if c["tool"] in DELEGATING),
        key=lambda c: (c["end"], c["start"]),
    )
    beside = os.path.dirname(os.path.abspath(path))
    openings = []
    unreadable = []
    for transcript in found:
        opened = opening_stamp(transcript)
        if opened is None:
            # No stamp to join on. The row is still owed — the file is part
            # of the run — and it is named by nobody, which is what the
            # unnamed count is for.
            unreadable.append(transcript)
        else:
            openings.append((transcript, opened))
    paired, unclaimed = join_segments(openings, spawns)
    rows = []
    for transcript, spawn in [*paired, *((t, None) for t in unreadable)]:
        labels = (spawn or {}).get("spawn") or {}
        rows += segment_slices(
            transcript,
            {
                "agent": labels.get("subagent_type", "") if spawn else "",
                "description": labels.get("description", "") if spawn else "",
                "named": spawn is not None,
                "transcript": os.path.relpath(transcript, beside),
            },
        )
    reading = {
        "tolerance_s": JOIN_TOLERANCE_S,
        "transcripts": len(found),
        "spawns": len(spawns),
        # Over TRANSCRIPTS, never over rows. A resumed file is several rows
        # carrying one name, so counting rows makes this climb with every
        # resume -- which is the failure `segment_slices` gives every slice
        # the file's name to avoid, undone one function later. `report_breaches`
        # reconciles the contract rule 6 count against this number, so a row count makes a
        # run whose counts agree print that they do not, and sends a reader
        # looking for a child transcript that was never missing. Counted by
        # rows, one of 43 runs reads 3 for two unnamable files. The resumed
        # count in `report_segments` de-duplicates the same way.
        "unnamed": len({row["transcript"] for row in rows if not row["named"]}),
        "unclaimed": unclaimed,
        "rows": rows,
    }
    # The agent's OWN file. A harness writes every agent's transcript into its
    # session's flat `subagents/` directory, so a file given here with nothing
    # beside it is either a lone segment or an agent's own transcript -- and
    # the path the orchestrator holds is the second, because that is the path
    # the harness's task output names. Where the coordinator restarted it, the
    # file is several stretches of work and `segment_slices` cuts it; this
    # branch is what calls it for the given file.
    #
    # **The trigger is the marker, never the directory.** A marker-less file
    # keeps the empty branch byte for byte wherever it sits, and a resumed
    # file copied out of `subagents/` is still cut. The file is read for
    # markers only when nothing is beside it, so a run's own transcript pays
    # nothing for this.
    #
    # `unnamed` stays 0 and is computed above, before this: it counts WALKED
    # transcripts, and the given file is not one. Counted here, the rule 6
    # reconciliation would print a disagreement for an agent that spawned
    # nothing. `own_file` is present in this case alone, so every other
    # reading's dict keeps its shape.
    if not found and resume_cuts(path):
        reading["rows"] = segment_slices(
            path,
            {
                "agent": "",
                "description": "",
                "named": False,
                "transcript": os.path.basename(path),
            },
        )
        reading["own_file"] = True
    return reading


def token_totals(paths):
    """Summed `usage` over every transcript given, and how many were read.

    A TURN here is an assistant message carrying a `usage` block, whether or
    not it carries a tool call. That is NOT `tools_per_turn`'s denominator,
    which counts only messages carrying a tool_use, so the ratio stays
    comparable with the readings already published. Two counters, on
    purpose — a turn that only thought spent tokens the run paid for, and a
    turn that sent no call adds nothing to how many calls a turn sent.

    A message's usage counts ONCE however many rows it is split across, at
    the LARGEST count each field reached: a harness writes one message as one
    row per content block and repeats the usage on each, which is the same
    trap `load` dedups against for `context_growth`. Per-row summing would
    double a run's headline number, and keeping the first row would
    understate `output` by whatever had not been streamed yet — the block
    comment on the loop carries the measurement.

    No way this degrades ENDS the report, and almost every one of them makes
    the totals smaller: a transcript that cannot be opened is skipped, a line
    that will not parse is dropped, a harness that stops writing one of the
    fields contributes zero, and a value that is not a number counts as none.
    One shape goes the other way — a split message whose rows carry neither a
    usable `message.id` nor a usable `uuid` is keyed by row position, so its
    usage counts once per row instead of once. Nothing in this file can tell
    that shape from a run that really sent that many messages.

    Which is why both counts are returned and printed. `transcripts` covers
    the files the walk OPENED, not the files that contributed — a segment that
    opened and yielded nothing is counted here and is invisible in the totals —
    so a line covering one file for a run that spawned six is visibly wrong to
    the person who spawned them, and `turns` is where a run's messages being
    counted twice would show. They are the only reader who can tell either."""
    totals = {
        "transcripts": 0,
        "turns": 0,
        "output": 0,
        "cache_write": 0,
        "cache_read": 0,
    }
    for path in paths:
        seen = {}
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                for number, line in enumerate(handle):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        row = json.loads(line)
                    except ValueError:
                        continue
                    if not isinstance(row, dict):
                        continue
                    message = row.get("message")
                    if not isinstance(message, dict):
                        continue
                    usage = message.get("usage")
                    if not isinstance(usage, dict):
                        continue
                    key = message_key(message, row, number)
                    if key not in seen:
                        totals["turns"] += 1
                    # The LARGEST count each field reaches, not the first row
                    # carrying it. A streamed assistant message is written as
                    # several rows sharing one `message.id`, and its
                    # `output_tokens` GROWS across them -- the last row carries
                    # the completed count. Keeping the first would sum however
                    # much had been emitted when that row was written: a
                    # proofer round that produced a full findings report reads
                    # that way as 62 output tokens across 20 turns, three
                    # tokens a turn. Over 180 transcripts, 9,098 of 13,425
                    # messages are split, and the first-row total is 4,976,637
                    # against a real 8,683,844.
                    #
                    # **The error is not a scale factor**, which is why no
                    # reader could correct for it: it is however much of each
                    # message had been written when its first row landed. Two
                    # segments of one day are out by 3.2x and 556x.
                    #
                    # Maximum rather than last-row-wins, though the two agree
                    # on every one of those 13,425 messages and 0 rows arrive
                    # out of order. `output_tokens` grows within a message, so
                    # the largest IS the completed count under any row order,
                    # where last-row-wins is only right under one the format
                    # does not promise. The cost is one dict per field instead
                    # of a set, and it buys a claim that does not rest on
                    # something unmeasured.
                    #
                    # The dedup holds as well: a harness writes one message as
                    # one row per content block and repeats the usage on each,
                    # so per-row summing would multiply a run's headline
                    # number.
                    seen[key] = {
                        field: max(
                            seen.get(key, {}).get(field, 0), count(usage.get(source))
                        )
                        for field, source in FIELDS
                    }
        except OSError:
            # A segment this run cannot open is a segment the line does not
            # cover; the transcript count is what makes the gap visible.
            continue
        for row_totals in seen.values():
            for field, _source in FIELDS:
                totals[field] += row_totals[field]
        totals["transcripts"] += 1
    return totals


def largest_context(path, cuts=()):
    """The largest context any one turn of this transcript read, per window.

    One value for each of the `len(cuts) + 1` windows `in_windows` makes of
    `cuts`, so `segment_slices` reads a slice's value at the slice's window.
    A turn here is one assistant message, keyed by `message_key` the way
    `load` keys its turns, and read whether or not it carries a tool call: a
    message that answers in text is still one model call over the whole
    context. A message is a row whose `message` carries a `usage` block, the
    test `token_totals` uses for the same word.

    **A turn's context is its input side, all of it**: `CONTEXT_FIELDS`, each
    at the largest value its message's rows reached. `load`'s `turns` carry
    the same sum, for messages that call a tool only, and `token_thirds` and
    `context_ends` read them for the run's `context` line, so a call's
    context is one number in both reports. This reads beside `turns` and not
    through them because it also counts a message that calls no tool.

    A window with no message in it answers None, never 0: a zero would read
    as a turn that sent nothing where there is no turn. Where there are cuts,
    a message whose stamp will not parse has no window to fall in and is
    dropped, the direction `segment_slices` takes for a turn. A file that
    cannot be opened answers None for every window."""
    opened, peaks = {}, {}
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            for number, line in enumerate(handle):
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict):
                    continue
                message = row.get("message")
                if not isinstance(message, dict):
                    continue
                usage = message.get("usage")
                if not isinstance(usage, dict):
                    continue
                key = message_key(message, row, number)
                if opened.get(key) is None:
                    opened[key] = parse_time(row.get("timestamp"))
                # The largest value each field reached, as `token_totals`
                # keeps it: a split message repeats its input fields on every
                # row, so a sum over rows would count one turn twice.
                peaks[key] = {
                    field: max(
                        peaks.get(key, {}).get(field, 0), count(usage.get(field))
                    )
                    for field in CONTEXT_FIELDS
                }
    except OSError:
        return [None] * (len(cuts) + 1)
    turns = [(opened[key], sum(fields.values())) for key, fields in peaks.items()]
    windows = (
        in_windows(cuts, [t for t in turns if t[0] is not None], lambda t: t[0])
        if cuts
        else [turns]
    )
    return [max((size for _, size in window), default=None) for window in windows]


def minutes(seconds):
    return f"{seconds / 60:.1f}m"


def plural(number, word):
    """`1 transcript`, `3 transcripts` — the line is read by a person.

    Named `plural` rather than `counted` because both `load` and
    `token_totals` hold a local set called `counted`, and a module function
    those two shadow is a name that reads wrong wherever it is used."""
    return f"{number:,} {word}" + ("" if number == 1 else "s")


def report_tokens(tokens):
    """The token block, printed either under the time lines or on its own.

    On its own when a transcript carries `usage` and no paired tool call: a
    segment that read and thought has no span to report and still spent what
    the run's token row is summed over. The block stands outside `report`,
    which `main` reaches only after `analyse` has returned something."""
    print(
        f"tokens        {plural(tokens['transcripts'], 'transcript')}, "
        f"{plural(tokens['turns'], 'turn')}"
    )
    print("              a turn is any assistant message, in every transcript counted")
    print(f"  output      {tokens['output']:>15,}")
    print(f"  cache write {tokens['cache_write']:>15,}")
    print(f"  cache read  {tokens['cache_read']:>15,}")


def share(part, whole):
    """`part` as a percentage of `whole`, or `—` when there is no share to take.

    A transcript whose only paired call begins and ends on one timestamp has
    a span of zero, and the three lines below divide by it. Printing the span
    line and then raising `ZeroDivisionError` is the shape `tool_name` guards
    against too: a report that worked and then stopped, with the token block
    and the family table lost behind the crash.

    The guard is on the whole span being POSITIVE, not on it being non-zero.
    Zero is the shape a transcript gives; a negative span — a harness writing
    a result before the call it answers — is the same undefined division with
    a sign on it, and a percentage of it would be a number nobody can read.
    Neither gets one invented. What the reader sees is the times themselves,
    which are what was actually measured."""
    return f"{part / whole * 100:.0f}%" if whole > 0 else "—"


def report(data, commands=True):
    """The plain reading. With `commands` false it prints no command text:
    the `slowest` list gives each call's seconds and family, and the `other`
    note keeps its sentence without the command it would quote. `main` asks
    for that form where the reading is posted, because a command can hold a
    path, a heredoc's body or a prompt, and `CONTRIBUTING.md` *House rules*
    keeps all three on the machine. These two lines are the only
    ones in the module that print a command, and the printed reading keeps
    both."""
    print(f"span          {minutes(data['span_s'])}   ({data['calls']} tool calls)")
    if data["span_s"] == 0:
        print(
            "              every call shares one timestamp, so there is no "
            "span to take a share of"
        )
    elif data["span_s"] < 0:
        # Two shapes, two sentences. `share` decides what a non-positive span
        # MEANS for a percentage, and one dash covers both; what it cannot do
        # is say which shape the reader is looking at, because it is handed
        # the numbers and not the transcript.
        #
        # The sentence says what the arithmetic computes: the span is the
        # LAST call to end minus the first to begin, so a negative one means
        # no call ended after the first call began -- every one of them, not
        # just the last to begin. That keeps this branch rare on purpose: a
        # call running 10:00-12:00 beside a result written before its own
        # call does not turn a run that plainly lasted two hours negative.
        print(
            "              no call ended after the first call began, so the "
            "span is negative and there is no share to take of it"
        )
    print(
        f"  command     {minutes(data['command_s'])}"
        f"   {share(data['command_s'], data['span_s'])}"
    )
    print(
        f"  model       {minutes(data['model_s'])}"
        f"   {share(data['model_s'], data['span_s'])}"
        f"   mean gap {data['gap_mean_s']:.1f}s"
    )
    idle = data["span_s"] - data["command_s"] - data["model_s"]
    # The span has to be positive before a tenth of it is a threshold. At a
    # negative span the threshold is negative too, so the comparison is true
    # and the line would print sixty-five minutes of idle beside a span of
    # minus thirty. At a span of zero `0 > 0` is false on its own, so the
    # conjunct looks redundant there; the negative span is what it guards.
    if data["span_s"] > 0 and idle > data["span_s"] * 0.1:
        print(
            f"  idle        {minutes(idle)}"
            f"   {share(idle, data['span_s'])}"
            f"   waiting on a person, or on a gap this file cannot see"
        )

    print()
    report_tokens(data["tokens"])

    print("\nby family")
    ranked = sorted(data["by_family"].items(), key=lambda kv: -kv[1]["seconds"])
    for name, row in ranked:
        print(f"  {name:<12}{row['calls']:>4} calls  {minutes(row['seconds']):>7}")
    # Only when `other` LEADS the table, because that is the reading a person
    # would otherwise take at face value: the family with no meaning of its
    # own holding more time than any family that has one means the rows above
    # it are describing a minority of the run. `test` reading 0 while `other`
    # leads would otherwise reach a reader with nothing on the page
    # suggesting the number is not the number.
    if ranked and ranked[0][0] == "other" and data.get("unnamed"):
        print(
            "              `other` is the largest family and names nothing, so "
            "a runner\n              these patterns do not know reads as no "
            "such run at all."
            + (
                f"\n              Slowest command charged there: {data['unnamed'][:76]}"
                if commands
                else ""
            )
        )

    print("\nslowest")
    for row in data["slowest"]:
        named = row["command"][:88] if commands else row["family"]
        print(f"  {row['seconds']:6.0f}s  {named}")

    print("\nwhere the time could go instead")
    exact, same = data["repeat_exact_s"], data["repeat_same_work_s"]
    # Compared against zero rather than tested for truth. These are durations,
    # so a negative span makes them negative, and a negative number is truthy
    # — the report would claim an hour of work re-run for a result already
    # in hand on a transcript where nothing was re-run. The same value read
    # as falsey would suppress the `nothing obvious` line below.
    if same > 0:
        print(
            f"  repeats            {minutes(same)}  a check re-run for a result "
            f"already produced"
            + (f" ({minutes(exact)} of it identical)" if exact > 0 else "")
        )
    growth = data["context_growth"]
    # Each number of the line stands beside a label that says what it is: the
    # first and the last counted call's context, and a mean over a third of the
    # calls. The two calls print for every transcript whose first and last
    # counted call each hold a finite count above zero, where the old line
    # printed only past the threshold below.
    if data["first_call_context"] > 0 and data["last_call_context"] > 0:
        print(
            f"  context            first call {data['first_call_context']:,}"
            f", last call {data['last_call_context']:,}"
            f" (input + cache write + cache read tokens)"
        )
    # `growth[0]` is 0 either because the file could not compute that third --
    # `token_thirds` charges 0 for a mean outside the range -- or because the
    # third really was zero, which `token_thirds`' own input filter already
    # excludes. Neither is a baseline a multiple can be taken of, and without
    # this conjunct any positive last third clears a threshold of zero: a
    # transcript whose FIRST third overflows would say later calls cost more,
    # where the input collapsed by 307 orders of magnitude. With the charged
    # third LAST the line is suppressed instead, so which direction the
    # reader is told would depend on which third overflowed. Same shape as
    # the positive-span conjunct in `share`.
    if len(growth) == 3 and growth[0] > 0 and growth[2] > growth[0] * 1.5:
        print(
            f"                     mean of the first third {growth[0]:,}, "
            f"mean of the last third {growth[2]:,}: later calls cost more "
            f"than the same call would have earlier"
        )
    if same <= 0:
        print("  nothing obvious — the command time is the command's own cost")


# The label column of the spawn table and of the per-segment table, named once
# because `cycle_label` and `segment_label` cut to it and `report_spawns` and
# `report_segments` pad to it. Two literals that have to agree is a column
# that goes ragged the day one of them moves.
LABEL_WIDTH = 30


def cycle_label(row):
    """A slice's name in the printed table.

    A cycle with no `subagent_type` still gets a name. The label is how a
    reader tells one row from the next, so `cycle 3  ?` is worth more than a
    row that reads as a blank.

    **The label is cut from the right to the column it is padded to.** An
    uncut label longer than the column pushes every cell of its row to the
    right of its header, so a reader takes one column's number for the next
    one's. The cut carries no mark, the way `segment_label` cuts a named
    agent, and `--json` keeps `subagent_type` whole."""
    if row["kind"] == "cycle":
        label = f"cycle {row['cycle']}  {row['subagent_type'] or '?'}"
        return label[:LABEL_WIDTH]
    return row["kind"]


def report_spawns(spawns, path, total_calls, run_span=0.0):
    """One row per spawn cycle, or the count and no table.

    `run_span` is the whole run's wall clock, and it is a parameter rather
    than a re-derivation because `main` has already computed it. With it the
    report can say how much of the run is BETWEEN the rows — which the rows
    themselves cannot show, since each one's `span` starts at its own first
    call. Zero means the caller had no reading to give, and the line is then
    not printed at all.

    **A negative is a different case and takes a different guard.**
    `run_span` cannot go negative; the DIFFERENCE between it and the rows'
    spans can, because the rows partition the calls and not the spans. Where
    it does, the figure is refused rather than printed — the comment at the
    subtraction says why, and why the refusal does not name the shortfall an
    overlap.

    **The refusal is the whole reason this prints a count.** A harness that
    renames the spawn tool, or spawns arriving through a path that writes no
    `tool_use` block, would leave this mode reporting zero cycles on a run
    that had six — and an empty table reads as *this run spawned nothing*.
    So the count and the transcript path are printed and the table is not:
    say what was found, and do not render a shape that means something else
    when it is empty."""
    found, rows = spawns["found"], spawns["rows"]
    if not rows:
        print(f"0 spawns found in {path}\n")
        print(
            "No `Agent` tool_use block in this transcript, so there is no "
            "spawn cycle to slice it at."
        )
        print(
            "The count is printed and the table is not: an empty table reads "
            "as a run that\nspawned nothing, and a run that DID spawn reads "
            "exactly the same way the moment\na harness stops writing a spawn "
            "as an `Agent` call."
        )
        return
    print(
        f"{plural(found, 'spawn')} found, and the run slices into "
        f"{plural(len(rows), 'row')} — every call in exactly one of them"
    )
    print("  head        before the first spawn went out — the run's framing")
    print("  cycle N     spawn N-1's result arriving until spawn N's arrives")
    print("  tail        after the last spawn's result — the closing work")
    print("  delegated   the `Agent` call's own tool_use-to-tool_result span")
    print(
        "\n  A cycle row is a band over several acts and never an attribution\n"
        "  to one: inside it the orchestrator waits on the previous agent,\n"
        "  verifies the report it hands over and frames the next prompt, and\n"
        "  no transcript field marks where any of those ends."
    )
    # The harness `DELEGATING` describes writes the `Agent` result when the
    # spawn is ACCEPTED, so `delegated` reads seconds where the agent ran for
    # twenty minutes. A column of zeroes that a reader takes for *nothing was
    # delegated* is a wrong reading nobody sees, so the page says
    # which of the two it is looking at rather than leaving the reader to
    # assume. It fails toward saying so: a run of genuinely quick agents gets
    # one sentence it did not need, where the silence costs a wrong reading.
    delegated_max = max(
        (row["numbers"]["delegated_s"] for row in rows if row["numbers"]), default=0.0
    )
    # Compared at what the `delegated` column prints, `minutes` to one place,
    # so the note never says a minute is not reached beside a `1.0m` cell.
    # Raw against 60, a spawn paired in 59.6 s would print `1.0m` above
    # *never reaches a minute here — 60s at most*. The note's presence moves
    # only for a maximum in (57.0, 60) seconds, so it prints at most `57s`.
    if round(delegated_max / 60, 1) < 1.0:
        print(
            f"\n  `delegated` never reaches a minute here — {delegated_max:.0f}s at "
            "most — so on this\n  harness the `Agent` result is written when the "
            "spawn is ACCEPTED rather than\n  when its report arrives. The agent's "
            "own wall clock is then in NONE of the\n  columns above, in this row or "
            "any other: it is the gap between one row's\n  last call and the next "
            "row's first, and a row's `span` starts at its own\n  first call while "
            "`model` never counts the gap before it. Its own transcript\n  under "
            "`<session-id>/subagents/` is where that number is."
        )
    print(
        "\n  "
        f"{'row':<{LABEL_WIDTH}}{'span':>8}{'command':>9}{'model':>8}"
        f"{'delegated':>11}{'calls':>7}{'t/turn':>8}{'gap':>7}"
    )
    counted = 0
    for row in rows:
        numbers = row["numbers"]
        if not numbers:
            # A real reading, not a gap in the table: an empty head means the
            # run's first act was a spawn. The row stays so the rows go on
            # partitioning the run.
            print(f"  {cycle_label(row):<{LABEL_WIDTH}}     no call in this window")
            continue
        counted += numbers["calls"]
        delegated = numbers["delegated_s"]
        print(
            f"  {cycle_label(row):<{LABEL_WIDTH}}"
            f"{minutes(numbers['span_s']):>8}"
            f"{minutes(numbers['command_s']):>9}"
            f"{minutes(numbers['model_s']):>8}"
            f"{(minutes(delegated) if delegated else '—'):>11}"
            f"{numbers['calls']:>7}"
            f"{numbers['tools_per_turn']:>8.2f}"
            f"{numbers['gap_mean_s']:>6.0f}s"
        )
    # Printed rather than asserted, and printed even when it agrees. The
    # partition is what the rows rest on, so a reader gets to see it hold
    # instead of taking this file's word for it.
    print(
        f"\n  {plural(counted, 'call')} over the rows above, of "
        f"{plural(total_calls, 'call')} in the transcript"
    )
    # The rows partition the CALLS. They do not partition the TIME: a row's
    # `span` starts at its own first call, so the wait after each spawn's
    # result is between two rows and in no column. Printed because it is
    # 12-31% of a measured run, and a reader adding the span column has no
    # other way to learn the total is short. `mostly` is measured: the wait
    # is 98% of the interval and the rest is each row's last call to the cut.
    #
    # And the subtraction can come out NEGATIVE, which is not an interval and
    # must not be printed as one. `in_windows` assigns a call by its START,
    # which is what makes the CALLS partition and is not enough to make the
    # spans partition: a call that outlives the cut its row ends at stays in
    # the row it began in while the next row's calls have already started,
    # so two rows' spans cover the same seconds and their sum can pass the
    # run's own span. A background `Bash` command in the head row would print
    # `-16.5m of the run's 16.6m is BETWEEN the rows — mostly the wait`, exit
    # 0: a false printed line.
    #
    # The refusal prints the two SUMS and not their difference. `minutes` is
    # one decimal, so an overlap under three seconds would print `by 0.0m`
    # beside a refusal and read as nothing having happened; two figures the
    # reader subtracts carry the same fact and never round one of them away.
    #
    # And it names the cut a row ENDS at, never a spawn's result.
    # `spawn_cuts` opens its cut list at the first spawn's START, so the head
    # row's cut is not a result at all: a head call can outlive its own row's
    # cut and still end before that spawn's result arrives, and naming the
    # result then names a cause the transcript does not carry.
    #
    # Neither printed figure is the rows' OVERLAP. A row's span ends at its
    # own last call to END, and so does the run's, so every row's interval is
    # a SUBINTERVAL of the run's. The difference is therefore the gaps
    # between the rows minus their overlap, and a negative one is the overlap
    # net of the gaps. Where the head row covers the whole run there are no
    # gaps and the two coincide -- which is exactly why naming it the overlap
    # would be a claim that holds on the pinned fixture and fails in general.
    #
    # That subinterval property is also why this cannot fire on ONE row: a
    # sum past the run's span requires two rows covering the same seconds.
    if run_span > 0:
        spans = sum(row["numbers"]["span_s"] for row in rows if row["numbers"])
        outside = run_span - spans
        # `>= 0` and not `> 0`: an exact cover is the partition agreeing, and
        # the tally above is printed even when it agrees for the same reason.
        # `mostly` covers the other direction too: where a small overlap is
        # netted off against larger gaps, what prints is the gaps minus the
        # overlap, so the figure is a floor on what is between the rows and
        # never an overstatement of it.
        if outside >= 0:
            print(
                f"  {minutes(outside)} of the run's {minutes(run_span)} is BETWEEN "
                f"the rows — mostly the wait\n  after each spawn's result, in no "
                "column above"
            )
        else:
            print(
                f"  the rows' spans sum to {minutes(spans)} against the run's own "
                f"{minutes(run_span)}, so\n  this run has no between-the-rows "
                "figure: a call outlived the cut\n  its row ends at, and the row "
                "it began in covers seconds the\n  next row's does too"
            )
    described = [r for r in rows if r["kind"] == "cycle" and r["description"]]
    if described:
        print("\nwhat each cycle spawned")
        for row in described:
            # A label cut to the full column has no space after it, and the
            # description is not right-aligned to bring one of its own.
            print(f"  {cycle_label(row):<{LABEL_WIDTH}} {row['description'][:70]}")


def segment_label(row):
    """A segment's name in the printed table.

    A named row is its agent. A row named by nobody is its transcript's path
    relative to the file it was measured beside, because that is the thing a
    reader can actually open — `cycle_label`'s `?` says a name is missing,
    and here there is somewhere to go and look instead.

    **A path too long for the column is cut from the LEFT.** A path is read
    from the right: the file name is what gets opened, and the directories
    above it are already known — they are beside the transcript that was
    named. Cutting from the right the way every other label here is cut would
    leave `main/subagents/inner/agent-dee`, which is the one part of the path
    a reader cannot use."""
    # A resumed file's slices all carry one agent's name, so without this a
    # reader cannot tell a segment that was resumed from two agents of the
    # same kind — and the two mean completely different things about a run.
    suffix = f"  {row['slice']}/{row['slices']}" if row["slices"] > 1 else ""
    width = LABEL_WIDTH - len(suffix)
    if row["named"]:
        return row["agent"][:width] + suffix
    transcript = row["transcript"]
    if len(transcript) <= width:
        return transcript + suffix
    return "…" + transcript[-(width - 1) :] + suffix


def report_breaches(segments):
    """An `Agent` call made INSIDE a segment, named where it happened.

    Contract rule 6 withholds four acts from every agent whatever its own
    definition says, and one of them is spawning. Delivering the rule is not
    enough: a reviewing agent has spawned two agents and disclosed neither,
    with the rule already in its payload, in a section it was reviewing a
    diff of. So this is not a second place to put the rule — it is a place
    the act shows up whether or not anybody says so.

    **It notices and stops nothing, and that is the claim the evidence's
    location permits rather than a softer one chosen on taste.** The
    transcript is under the home directory of the machine that ran the agent:
    it is in no commit, reaches no CI runner, and a checker that read one
    would run exactly where a person already is. A line in the reading a
    person already takes when a run ends is what that leaves. Making it an
    exit code is a choice to make against these readings rather than against
    a guess.

    **It says who contract rule 6 reaches, because the walk cannot tell.** The
    rule binds the agents this plugin spawns. An `Agent` call in a segment's transcript is
    all this file can see, and a `subagent_type` from somewhere else — one
    whose own procedure instructs the fan-out — looks exactly the same.
    Over 43 runs, 13 carry the line, 12 of them name an agent this plugin
    spawns, and the thirteenth names `claude-preset:code-reviewer`, which no
    definition here governs.
    The row is still worth printing — a spawn made inside a segment is worth
    seeing whoever made it — so the scope is stated rather than the row
    filtered, which is the same direction the two counts below take. A line
    that cries a rule at an agent the rule does not reach is one a reader
    learns to discount.

    **The two counts of one breach are printed rather than reconciled.** A
    spawn made inside a segment arrives twice — as an `Agent` call in that
    segment's own file, and as a transcript with no call in the PARENT to
    name it. Where they disagree, either a child's transcript is missing or a
    segment is unnamed for the other reason, its opening outside the
    tolerance, and nothing in this file can tell which. Saying so is worth
    more than picking one."""
    rows = segments["rows"]
    breaches = [row for row in rows if row["spawns"]]
    calls = sum(row["spawns"] for row in rows)
    unnamed = segments["unnamed"]
    if not calls and not unnamed:
        return
    if breaches:
        print("\n  Contract rule 6 — an agent spawned another agent")
        for row in breaches:
            print(
                f"    {segment_label(row).strip()} made "
                f"{plural(row['spawns'], '`Agent` call')} in its own transcript"
            )
        print(
            "\n  Contract rule 6 in `skills/agent-contract/SKILL.md` withholds "
            "four acts\n  from every agent whatever its own definition says: "
            "post nothing, push\n  nothing, open no pull request, and spawn no "
            "agent. This line notices and\n  stops nothing — the transcript it "
            "read is on the machine that ran the\n  agent, in no commit and on "
            "no CI runner, and a reading a person already\n  takes when a "
            "run ends is what that leaves."
        )
        print(
            "\n  Contract rule 6 binds the agents this plugin spawns. A row above "
            "naming an\n  agent from somewhere else is still a spawn made inside "
            "a segment and still\n  worth seeing, but which rule it answers to "
            "is for that agent's own\n  definition to say."
        )
    # An agent's own file, and a work item's segments, are read with no
    # parent in view, so there is no second count to hold this one
    # against: `unnamed` is 0 by construction, and printing the pair would
    # call every spawn a disagreement and send a reader after a child
    # transcript nobody lost.
    if segments.get("own_file"):
        return
    print(
        f"\n  {plural(calls, '`Agent` call')} inside a segment, against "
        f"{plural(unnamed, 'segment')} the parent\n  could not name"
        + (
            ", and the two agree."
            if calls == unnamed
            else ", and the two do not agree."
        )
    )
    print(
        "  One spawn arrives twice — as a call in the spawning segment's own "
        "file, and as\n  a transcript with no `Agent` call in this one to name "
        "it. Where the counts\n  part, a child's transcript is missing or a "
        "segment is unnamed for the other\n  reason, and nothing here can tell "
        "which; both numbers print so a reader can."
    )


def report_segments(segments, path):
    """One row per spawned segment, one row per stretch of work in a resumed
    agent's own file, or the count and no table.

    **The second shape is an agent's own transcript given on its own**:
    `measure_segments` sets `own_file`, nothing was walked or joined, and the
    header says so in place of the join counts, which would be three zeroes
    about a join nobody attempted.

    **This is the hand method's reading, for every segment at once.** By
    hand it means opening each segment's file and, for a resumed one,
    splitting it by eye. The rows below are that, for every segment of a
    run, in one command.

    **A segment is one agent's own stretch of a chain, and a spawn cycle is
    not one.** `--spawns` slices THIS transcript into bands over the
    orchestrator's own minutes; this opens the OTHER transcripts, one row
    each, or reads the one agent's file it was given a stretch at a time. The
    two modes answer different questions and sit beside each other.

    The refusal is `report_spawns`' and it is here for the same reason: a
    harness that moves `<session-id>/subagents/`, or stops opening a segment
    at its spawn's result, would leave this printing an empty table on a run
    that spawned six — and an empty table reads as a run that spawned
    nothing. So the count and the path are printed and the table is not.

    Every count prints even when they agree, which is `report_spawns`'
    partition tally one reader over: a join that silently matched nothing
    reads exactly like a run whose segments were all named."""
    rows = segments["rows"]
    if not rows:
        print(f"0 segments found beside {path}\n")
        print(
            "No transcript under this run's `<session-id>/subagents/`, so there "
            "is no segment\nto open. That is the ordinary case for a segment "
            "measured on its own rather\nthan a failure, and the exit code says "
            "so."
        )
        print(
            "\nThe count is printed and the table is not: an empty table reads "
            "as a run that\nspawned nothing, and a run that DID spawn reads "
            "exactly the same way the moment\na harness moves that directory or "
            "stops opening a segment at its spawn's result."
        )
        return
    if segments.get("own_file"):
        # An agent's own file: nothing was walked and nothing joined,
        # so the join counts above the table would be three zeroes about a
        # join nobody attempted. The header says what the rows are instead.
        print(
            f"{path}: an agent's own transcript, cut at "
            f"{plural(len(resume_cuts(path)), 'coordinator message')} into "
            f"{plural(len(rows), 'slice')}"
        )
        agent = (
            "this file's name. No spawn was joined: the transcript that\n"
            "              spawned this agent is not the one given, so nothing "
            "here can\n              name it. Given the run's own transcript, "
            "the same slices\n              carry its name"
        )
    else:
        print(
            f"{plural(segments['transcripts'], 'segment transcript')} beside "
            f"this one, {plural(segments['spawns'], 'spawn')} in it, joined "
            f"within {segments['tolerance_s']:.1f}s"
        )
        print(
            f"  {plural(segments['unnamed'], 'segment')} named by nobody, and "
            f"{plural(segments['unclaimed'], 'spawn')} that claimed none"
        )
        agent = "the `subagent_type` of the spawn whose result this segment opened at"
    print(
        f"\n  agent       {agent}\n  span        this segment's OWN wall clock — the "
        "number in no column of any\n              `--spawns` row, because "
        "that mode's `delegated` is the interval\n              until the spawn "
        "was ACCEPTED\n  tokens      output + cache write + cache read, over "
        "this segment's own file\n  context     the largest input any one turn "
        "read: the tokens sent fresh,\n              written to the cache and "
        "read from it"
    )
    if segments["unnamed"]:
        print(
            "\n  A segment named by nobody carries its transcript's path "
            "instead. Either the\n  parent made no `Agent` call for it — a "
            "subagent of a subagent is spawned from\n  a transcript the parent "
            "never sees — or its opening sits outside the tolerance\n  above. "
            "The row is printed either way: a file this mode cannot name is "
            "still\n  part of the run, and dropping it would take its numbers "
            "out of the reading too."
        )
    resumed = [row for row in rows if row["slices"] > 1]
    if resumed:
        print(
            "\n  Slices marked `N/of` above come from "
            f"{plural(len(set(row['transcript'] for row in resumed)), 'segment')} "
            "the coordinator\n  restarted. It sent the agent a new message and "
            "the agent went on in the same\n  transcript, so the idle gap "
            "between two stretches belongs to neither and no\n  slice's span "
            "covers it. Every slice carries "
            "the file's name: a resume has no `Agent` call of its\n  own "
            "anywhere, so only the file's opening could be joined. The token "
            "figure is\n  the file's and rides its first slice, which is why "
            "the others print a dash."
        )
    # The floor. A file with an idle gap and no marker to cut it at is one
    # row whose span covers the wait, and that is a true reading nobody can
    # see in the columns -- `analyse`'s model walk drops any gap of 900s or
    # more, so it is in `span` and in nothing else. Named rather than left,
    # because the alternative is a segment that worked for half a minute
    # reported over two hours with nothing on the page.
    stuck = [row for row in rows if row["idle_gap_s"]]
    if stuck:
        widest = max(row["idle_gap_s"] for row in stuck)
        print(
            "\n  An idle gap with no coordinator message in it to cut at sits "
            f"inside\n  {plural(len(stuck), 'row')} above — the widest is "
            f"{minutes(widest)}. That time is inside the row's span and "
            "in no\n  other column, because the model walk drops any gap of "
            "fifteen minutes or more.\n  Read such a span as a stretch of work "
            "plus a wait, never as work."
        )
    segment_table(rows)
    report_breaches(segments)
    # A column that looks summable and is not invites a silent wrong total,
    # so the page says which of the two it is rather than leaving
    # the reader to find out by comparing two numbers that should have
    # agreed. `token_totals` already sums the whole tree for the run's own
    # reading, so the rows here and that total overlap completely.
    print(
        "\n  The token column covers each segment's OWN file. The run's own "
        "reading already\n  sums the whole tree, so adding this column to it "
        "is counting the same tokens\n  twice."
    )
    # A reading taken before 0.9.4 charged this repository's own runner to
    # `other` and counted a streamed message at its first partial row, the two
    # defects the line names by issue, so its token figure and family rows
    # mean something different from these. A reading that does not say from
    # when it is comparable is a number somebody will hold against one of
    # those.
    print(
        "\n  Comparable with readings taken since 0.9.4 and not with ones "
        "taken before it:\n  #200 charged this repository's own test runner to "
        "`other`, and #202 counted a\n  streamed message at its first partial "
        "row. Both are repaired in the numbers\n  above."
    )
    # A reading taken on a release without #377 charged a `git` call after a
    # `cd`, on a line of its own or after a heredoc, to `other`, and a test
    # run after a heredoc too. The repeats lines filter by family and differ
    # with it; nothing else does. This page prints neither of its own, but it
    # is the page a run's readings are compared from, so the line names the
    # rows it is about -- the `by family` block and the repeats lines of the
    # run's own reading and of `--spawns` -- and the token column keeps the
    # 0.9.4 line above.
    #
    # It names the issue and not the release, because a loaded file may not
    # name a version that has not shipped (`tests/behaviour/test_release_hygiene.py`,
    # the timer check). The release note maps the issue to its version.
    print(
        "\n  Family rows, in the run's own reading and in `--spawns`, are "
        "comparable only\n  with readings taken on a release that carries "
        "#377, which its release note\n  names: before it, a `git` "
        "or `gh` call after a `cd`, on a line of\n  its own or after a heredoc "
        "was charged to `other`, and so was a test run after\n  a heredoc. "
        "The repeats lines filter by family and moved with them."
    )
    # A reading taken on a release without #642 charged a call that only read
    # a file or listed a directory to `other`, with no `read` row. `read` is
    # judged after the three families the repeats lines keep, so no call
    # enters or leaves them, and the line says so, because a reader holding
    # the #377 line above would otherwise assume they moved again. It names
    # the issue and not the release, for the same reason as the line above.
    print(
        "\n  Family rows are comparable only with readings taken on a release "
        "that carries\n  #642 as well: before it, a call that only read a file "
        "or listed a directory was\n  charged to `other`, and there was no "
        "`read` row. The repeats lines did not\n  move."
    )


def segment_table(rows):
    """The per-segment table: its column header, then one line per row.
    `report_segments` prints it under a run's counts, and `report_work_item`
    under one work item's."""
    print(
        f"\n  {'agent':<{LABEL_WIDTH}}{'span':>8}{'calls':>7}{'t/turn':>8}{'gap':>7}"
        f"{'tokens':>14}{'context':>12}"
    )
    for row in rows:
        numbers, tokens = row["numbers"], row["tokens"]
        # A dash, not a zero. A later slice of a resumed file has no token
        # figure of its own -- the file's rides its first slice -- and a zero
        # there reads as a stretch that spent nothing.
        spent = (
            f"{tokens['output'] + tokens['cache_write'] + tokens['cache_read']:,}"
            if tokens
            else "—"
        )
        # A dash for a slice that holds no assistant message, for the same
        # reason: there is no turn, and a zero would read as one that sent
        # nothing.
        largest = row["largest_context"]
        read = f"{largest:,}" if largest is not None else "—"
        if not numbers:
            # A real reading, not a gap in the table: a segment that read and
            # thought and called nothing has no span and still spent what the
            # run paid for. `report_tokens` answers the same shape.
            print(
                f"  {segment_label(row):<{LABEL_WIDTH}}"
                f"{'no paired call':>30}{spent:>14}{read:>12}"
            )
            continue
        print(
            f"  {segment_label(row):<{LABEL_WIDTH}}"
            f"{minutes(numbers['span_s']):>8}"
            f"{numbers['calls']:>7}"
            f"{numbers['tools_per_turn']:>8.2f}"
            f"{numbers['gap_mean_s']:>6.0f}s"
            f"{spent:>14}"
            f"{read:>12}"
        )


def newest(directory):
    # `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects` encodes a cwd by replacing
    # every non-alphanumeric character, not just the separator. Replacing
    # `os.sep` alone is right on POSIX by coincidence and wrong on Windows,
    # where a drive letter keeps its colon: `C:\GitHub\project` would
    # become `C:-GitHub-project` where the real directory is
    # `C--GitHub-project`, and `agentic cost --latest .` would report "no
    # transcript found" for a directory that is right there.
    slug = re.sub(r"[^A-Za-z0-9-]", "-", os.path.abspath(directory))
    root = os.path.join(projects_dir(), slug)
    if not os.path.isdir(root):
        return None
    found = []
    for base, _dirs, files in os.walk(root):
        found += [os.path.join(base, f) for f in files if f.endswith(".jsonl")]
    return max(found, key=os.path.getmtime) if found else None


# --- posting the reading ------------------------------------------------------
#
# The posting procedure as a command: which pull request of a branch a
# reading goes on (`reading_pull.py`), which label to look up for the durable
# log, and how to tell a repository that never created that log from one
# whose log somebody closed. Written out in prose, it is a procedure nobody
# types.
#
# **It never opens an issue.** The skill says opening one is not a session's
# act: two sessions posting at the same moment both read zero and both
# create, and the label then names two issues. A command that opened one
# would break the same invariant from the other side.
#
# **The numbers are this script's and what they say is not.** `--post` refuses
# without `--says`, because a command that invented the sentence would be
# posting a judgment nobody made.

# The first line of every body this command posts, alone on its line, in this
# one spelling. The release note's gathering finds a reading among a pull
# request's comments by it, so a reading is a comment whose first line, with
# trailing whitespace removed, is exactly this and in no other case.
READING_MARK = "<!-- agentic-cost-reading -->"

# The four states a label's log can be in, plus the one about the machine
# rather than the tracker.
NO_HISTORY, LOG_CLOSED, ONE_OPEN, MANY_OPEN, UNREADABLE = (
    "no history",
    "closed",
    "one open",
    "many open",
    "unreadable",
)

# `gh issue list` defaults to 30. A log's open issue is the newest and would
# survive that, but the `--state all` reading below counts history, and a
# label with more than thirty closed logs would read as one that never existed.
LOOKUP_LIMIT = 200


def run_gh(args):
    """`gh` with `args` through `lib/gitcmd.py#gh`, as `(exit code, stdout,
    stderr)`.

    The one place this module touches a network, and the seam every case
    below replaces. The exit code is read straight off the subprocess
    (contract rule 1) rather than through a pipe.

    A `gh` that gave no answer, not on PATH or past `lib/gitcmd.py#TIMEOUT`,
    comes back with `None` for the code and the runner's line for stderr — a
    different fact from a lookup that ran and failed, and the caller treats
    both the same way on purpose.
    """
    gitcmd = lib_module("gitcmd")
    try:
        done = gitcmd.gh(*args)
    except gitcmd.Unrun as unrun:
        return None, "", unrun.line
    return done.returncode, done.stdout, done.stderr


def open_log(label):
    """`(state, payload)` for the measurement log `label` declares.

    One lookup, not two. The `--state open` reading and the `--state all`
    reading are two questions; `--state all` answers both, because every
    open issue is in it. The payload is the issue
    number for `ONE_OPEN`, the numbers for `MANY_OPEN`, and a sentence for
    `UNREADABLE`.

    **What settles `NO_HISTORY`**:
    `gh issue list --label <a label that exists nowhere> --state all` exits
    **0 with empty stdout and empty stderr**. So an empty reading is the
    label having no history, and a non-zero exit is a lookup that failed —
    `gh` missing, no authentication, no repository. The two are not folded
    together: the caller no-ops on both and says which happened.
    """
    code, out, err = run_gh(
        [
            "issue",
            "list",
            "--label",
            label,
            "--state",
            "all",
            "--limit",
            str(LOOKUP_LIMIT),
            "--json",
            "number,state",
        ]
    )
    if code is None:
        return UNREADABLE, err
    if code != 0:
        # exempt from splitlines: a tool's output
        first = (err or out or "").strip().splitlines()
        return UNREADABLE, f"exit {code}" + (f": {first[0]}" if first else "")
    try:
        issues = json.loads(out or "[]")
    except ValueError as exc:
        return UNREADABLE, f"the lookup's output is not the JSON it asked for: {exc}"
    if not issues:
        return NO_HISTORY, label
    opened = [
        i.get("number") for i in issues if str(i.get("state", "")).upper() == "OPEN"
    ]
    if not opened:
        return LOG_CLOSED, label
    if len(opened) > 1:
        return MANY_OPEN, sorted(n for n in opened if n is not None)
    return ONE_OPEN, opened[0]


def comment_body(reading, says):
    """The comment: the mark, what the numbers say, then the numbers.

    `READING_MARK` alone on the first line, so a reader of the destination
    finds a reading by it. The judgment next, because it is what a reader
    came for, and the reading fenced below it so the report's columns survive
    markdown.
    """
    return f"{READING_MARK}\n{says.strip()}\n\n```\n{reading.strip()}\n```\n"


def read_says(source):
    """The sentence the orchestrator wrote, from a file or from stdin."""
    if source == "-":
        return sys.stdin.read()
    with open(source, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def post(reading, says, label, found=None):
    """Post `reading` and `says` to the one open issue carrying `label`.

    This is the labelled path, which `--label` takes and the durable log is
    reached by. A work item's reading goes on a pull request (`post_pull`).

    `found` is `open_log(label)`'s answer where the caller has already asked
    it, as `--work-item` has to before it reads the log's comments, so the
    log is looked up once.

    Returns the exit code, and every refusal goes the same direction: it
    refuses rather than posts. A wrong refusal costs one reading a person
    posts by hand; a wrong post
    writes into a repository's issue tracker, where the repair is a person
    deleting a comment.

    **Two of the five states exit 0 with nothing posted**, and that is not a
    check going quiet. Most installed repositories never create the durable
    log's label, so a post by label there ends at `NO_HISTORY` — the skill
    calls that the expected case rather than a missed one — and a machine with
    no `gh` on it is the same shape. A command that went red there would be
    red for following the document beside it, which is the one thing that
    makes people stop running a check.
    """
    state, payload = found or open_log(label)
    if state == UNREADABLE:
        print(
            f"the `{label}` lookup could not run ({payload}), so nothing was "
            f"posted. Nothing failed either: this reads as a machine without "
            f"`gh`, not as a log that went missing"
        )
        return 0
    if state == NO_HISTORY:
        print(
            f"no issue has ever carried `{label}`, so this repository does "
            f"not run that log. Nothing was measured, nothing was posted, "
            f"nothing failed and nothing was opened"
        )
        return 0
    if state == LOG_CLOSED:
        print(
            f"`{label}` has a history and nothing is open: the log stopped "
            f"and nobody reopened it. Opening one is not a session's act — "
            f"two sessions posting at once would both read zero "
            f"and both create, and the label then names two issues. "
            f"Name this in the run's hand-over"
        )
        return 1
    if state == MANY_OPEN:
        named = ", ".join(f"#{n}" for n in payload)
        print(
            f"{len(payload)} issues carry `{label}` and exactly one may: "
            f"{named}. Nothing was posted. A broken invariant is named rather "
            f"than guessed past, so pick the current log by hand"
        )
        return 1

    return write_comment(["issue", "comment"], payload, comment_body(reading, says))


def write_comment(command, number, body):
    """Write BODY with `gh COMMAND NUMBER --body-file`, `issue comment` for an
    issue and `pr comment` for a pull request, and return the exit code: 0
    for a comment posted, 1 for one that was not, with the line saying so."""
    # `--body-file` rather than `--body`, because the body carries a fenced
    # report and an argv has a length a comment does not. `delete=False` and
    # an explicit unlink, because `gh` is a separate process and has to be
    # able to open the path while this one holds it.
    with tempfile.NamedTemporaryFile(
        "w", suffix=".md", delete=False, encoding="utf-8"
    ) as handle:
        handle.write(body)
        body_file = handle.name
    try:
        code, out, err = run_gh([*command, str(number), "--body-file", body_file])
    finally:
        os.unlink(body_file)
    if code is None:
        print(f"the comment on #{number} was not posted: {err}")
        return 1
    if code != 0:
        print(
            f"the comment on #{number} was not posted (exit {code}): "
            f"{(err or out).strip()}"
        )
        return 1
    print(f"posted the run's reading to #{number}")
    return 0


def orchestrator_window():
    """`orchestrator_window.py`, loaded on first use: only a `--work-item`
    reading that prints segment rows reads a session's transcript."""
    return sibling.load("skills/verify/scripts/orchestrator_window.py")


def meter():
    """What `orchestrator_window.py` reads a session's transcript with: the
    names of this module a segment is read with, so both are read by one set
    of rules."""
    return types.SimpleNamespace(
        CONTEXT_FIELDS=CONTEXT_FIELDS,
        DELEGATING=DELEGATING,
        FIELDS=FIELDS,
        analyse=analyse,
        count=count,
        load=load,
        message_key=message_key,
        names_key=names_key,
        parse_time=parse_time,
        projects_dir=projects_dir,
    )


def reading_pull():
    """`reading_pull.py`, loaded on first use, so a reading that posts on no
    pull request loads none of it."""
    return sibling.load("skills/verify/scripts/reading_pull.py")


def post_pull(reading, says, found, branch):
    """Post `reading` and `says` on the pull request `found` names, for
    BRANCH.

    `found` is `reading_pull.select(branch, run_gh)`'s answer, which the caller
    has already asked because `--work-item` reads the pull request's comments
    first. Exit 0 where nothing was posted for a reason that is no failure: the
    branch holds no pull request, which is what a run that hands the branch
    back leaves, or a `gh` that could not run or failed the listing, which
    reads as a machine without `gh`. The second is said apart, because the
    first is a fact about the repository and the second about the machine.
    Exit 1 where the pull request was found and the comment did not land.
    Every refusal goes the same direction as `post`'s: a wrong refusal costs
    one reading a person posts by hand."""
    pulls = reading_pull()
    state, payload = found
    if state == pulls.UNREADABLE:
        print(
            f"the pull request lookup for {branch} could not run ({payload}), "
            f"so nothing was posted. Nothing failed either: this reads as a "
            f"machine without `gh`, not as a pull request that went missing"
        )
        return 0
    if state == pulls.NONE:
        print(
            f"{branch} has no pull request, so nothing was posted. A run that "
            f"hands the branch back opens none. Nothing failed and nothing "
            f"was opened"
        )
        return 0
    number, _state = payload
    return write_comment(["pr", "comment"], number, comment_body(reading, says))


def said(args):
    """The sentence `--says` names, or None after saying it gave none.

    An empty reading posts a fence with nothing above it, so it is refused
    the way a missing `--says` is."""
    says = read_says(args.says)
    if not says.strip():
        print(
            f"`--says {args.says}` gave no reading, so nothing was posted. "
            f"The numbers are this script's and what they say is not, and an "
            f"empty reading posts a fence with nothing above it — which is "
            f"the judgment nobody made that `--says` exists to refuse"
        )
        return None
    return says


def emit(args, render, path=None, read_from=()):
    """Print the report, or capture it and post it. Returns the exit code.

    **A posted body names each transcript it was read from, on a
    `# <file name>` line of its own, before the report.** `path` is
    the transcript given and `read_from` the others a row was measured from,
    each `--segments` row's file among them. A file is named once however
    many rows it gave, and by its name alone. Those lines are what tells a
    reader of the destination which transcripts a comment already holds, so
    the line is written in this one spelling. The printed report carries no
    such line.

    **A reading of one transcript posts only by `--label`**: `main` refuses
    `--post` with neither `--label` nor `--work-item`, so `args.label` is the
    durable log's label whenever this posts.

    **What is printed locally and what is posted are not the same text, and
    the transcript's path is the difference.** A transcript lives at
    `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects/-Users-x-<repo>/<session-id>.jsonl`,
    so under the default directory the path carries the account name twice
    and the session id once; `--post` writes into an issue tracker, where
    the repair for a published one is a person deleting a comment.
    `CONTRIBUTING.md` *House rules*, in its bullet **The plugin ships two
    hooks, and neither writes outside the repository**, states the
    repository's position on what may leave the
    machine — *anything that would send repository contents, paths, or
    prompts is not on the table* — and it is written about the plugin's
    hooks rather than this, which is why the rule is written here rather
    than cited.

    **The rule stands at the seam all three reports pass through.** `main`
    prints `--latest`'s `# {path}` line BEFORE calling this, so that line
    never enters the buffer. `report_segments` and `report_spawns` print the
    path themselves, on the empty branch that fires whenever the named
    transcript has no subagents beside it — which is every segment measured
    on its own that the coordinator never restarted, the case the documented
    invocation is for — and `report_segments` prints it again as the header
    of a resumed agent's own file. So the captured body carries the basename,
    and the printed report is untouched.

    The longer form is replaced first, so a `path` given as absolute is not
    half-substituted by its own relative spelling.

    **The residual, stated rather than left to be found:** this replaces the
    ONE path the reading was taken over. A future report line printing some
    other absolute path would not be covered. None reaches the body: a
    segment row's transcript is stored by `measure_segments` as
    `os.path.relpath` against the file it was measured beside, or as its
    basename where it is the agent's own file, so every row label is already
    relative. The plain reading's `slowest` list and `other` note print
    command text, with whatever path a command names, so `main` asks `report`
    for the form without it wherever the reading is posted.
    """
    if not args.post:
        render()
        return 0
    # Before the render, because a refusal that renders first spends the work
    # to throw it away, and `--says -` answers at EOF either way.
    says = said(args)
    if says is None:
        return 1
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        render()
    body = buffer.getvalue()
    if path:
        short = os.path.basename(str(path))
        for form in (os.path.abspath(str(path)), str(path)):
            body = body.replace(form, short)
    names = [] if path is None else [os.path.basename(str(path))]
    for transcript in read_from:
        name = os.path.basename(str(transcript))
        if name not in names:
            names.append(name)
    body = "".join(f"# {name}\n" for name in names) + body
    return post(body, says, args.label)


# --- one work item's readings, posted by the release -------------------------
#
# A run's reading is posted by the session that ran it, when it ends, and a
# session forgets. The transcript stays on the machine that ran the segment,
# so the release can post what no session posted: it finds the work item's
# segments by their spawn prompts, leaves out each one a comment on the
# destination already names on a `# <file name>` line, and posts the rest as
# one comment. The destination is the work item's pull request, or with
# `--label` the issue that label declares. Where no transcript on the machine
# names the work item, the comment says so, so a work item's pull request
# does not go without a reading because a session forgot.
# A segment whose prompt names several work items, as a framer's prompt names
# the release's other items, is counted for each, and the reading names it
# beside the other items it names (`other_work_items`).
# Beside the segments, the reading holds the calls of each session that
# spawned one, from that session's own transcript (`orchestrator_window.py`).

# The line `emit` writes into a posted fence, in its one spelling.
POSTED_NAME = re.compile(r"# (\S+\.jsonl)")

# The characters a key may not touch on either side, so `fix/12-a` is not
# found inside `fix/12-a-b` and a directory name is not found inside a longer
# one. A `/`, a space or a full stop may touch it.
KEY_EDGE = "A-Za-z0-9_-"


def lib_module(name):
    """`lib/<name>.py` beside this plugin's `skills/`, loaded on first use,
    so a reading that is not `--work-item` and asks no git or `gh` command
    loads no module of `lib/` but `sibling.py`, `console.py` and
    `session_context.py`."""
    return sibling.load(f"lib/{name}.py")


def work_item_keys(directory):
    """`(name, branch)`: the directory's own name and the `Branch` row its
    `routing.md` answers, read through `lib/routing.py`. A directory whose
    `routing.md` names no branch is refused, because a guessed key would
    count another work item's segments."""
    name = os.path.basename(os.path.abspath(directory))
    routing = lib_module("routing")
    try:
        with open(
            os.path.join(directory, routing.FILENAME),
            encoding="utf-8",
            errors="replace",
        ) as handle:
            declared = routing.parse(handle.read())
    except OSError:
        declared = None
    if not declared:
        sys.exit(
            f"{os.path.join(name, routing.FILENAME)} names no branch, so the "
            f"segments of {name} cannot be told from another work item's. "
            f"Nothing was read"
        )
    return name, declared["branch"]


def run_git(cwd, args, stdin=None):
    """`git -C CWD` with ARGS through `lib/gitcmd.py#git`, as `(exit code,
    stdout bytes)`, or `(None, b"")` where git gave no answer: it could not
    start or did not finish within `lib/gitcmd.py#TIMEOUT`. Bytes, because
    `cat-file --batch` gives each object's size in bytes. Every call here
    only reads, and none fetches: in a partial clone `cat-file` would fetch
    a blob the clone lacks from its remote, and `GIT_NO_LAZY_FETCH` makes it
    answer `missing` instead, which `branch_declarations` reads as a
    directory with no `routing.md`. A git too old to know the variable
    ignores it and fetches."""
    gitcmd = lib_module("gitcmd")
    try:
        done = gitcmd.git(
            cwd, *args, given=stdin, binary=True, env={"GIT_NO_LAZY_FETCH": "1"}
        )
    except gitcmd.Failed:
        return None, b""
    return done.returncode, done.stdout


def branch_declarations(parent):
    """`(directory name, routing.md text)` for each work item directory under
    PARENT at the tip of every local branch, or nothing where PARENT is not
    inside a git work tree or a git read fails.

    The other work items of a release stand on their own branches until each
    merges, so the checkout holds none of them. Run from PARENT, `ls-tree`
    lists PARENT's own entries at a tip, by name. Each distinct tip is
    listed, and one `cat-file --batch` reads each directory's `routing.md` by
    the directory's tree id, so a directory the same at several tips is read
    once and no path is written into the batch.

    **A local-mode root is outside every work tree**, under the common git
    directory, and there `ls-tree` lists the repository's root instead. So
    `rev-parse --show-toplevel`, which fails outside a work tree, is asked
    first, and its siblings on disk are all a local-mode root is read from."""
    code, _out = run_git(parent, ["rev-parse", "--show-toplevel"])
    if code != 0:
        return []
    code, out = run_git(
        parent, ["for-each-ref", "--format=%(objectname)", "refs/heads"]
    )
    if code != 0:
        return []
    names = {}
    for tip in sorted(set(out.decode("ascii", "replace").split())):
        code, out = run_git(parent, ["ls-tree", "-z", tip])
        if code != 0:
            return []
        for entry in out.decode("utf-8", "replace").split("\0"):
            meta, _, name = entry.partition("\t")
            parts = meta.split()
            if len(parts) == 3 and parts[1] == "tree":
                names.setdefault(parts[2], set()).add(name)
    trees = sorted(names)
    declaration = lib_module("routing").FILENAME
    batch = "".join(f"{tree}:{declaration}\n" for tree in trees).encode("ascii")
    code, out = run_git(parent, ["cat-file", "--batch"], stdin=batch)
    if code != 0:
        return []
    found, at = [], 0
    for tree in trees:
        end = out.find(b"\n", at)
        if end < 0:
            break
        header, at = out[at:end].split(b" "), end + 1
        # `<oid> <type> <size>`, or `<request> missing` where the directory
        # holds no routing.md, whose last word is no size and has no content.
        try:
            size = int(header[-1])
        except (OverflowError, ValueError):
            continue
        if header[1] == b"blob":
            text = out[at : at + size].decode("utf-8", "replace")
            found += [(name, text) for name in sorted(names[tree])]
        at += size + 1
    return found


def other_work_items(directory, name):
    """`{directory name: [branches]}` for every work item beside DIRECTORY
    whose `routing.md` `lib/routing.py` reads, NAME's own left out.

    Two sources: the directory's siblings on disk, which hold every item of
    a local-mode root and every item merged into the checkout, and every
    local branch (`branch_declarations`). A directory found in several
    places keeps every branch they name. A source that cannot be read gives
    nothing, and the reading goes on without it."""
    routing = lib_module("routing")
    parent = os.path.dirname(os.path.abspath(directory))
    texts = []
    try:
        entries = sorted(os.listdir(parent))
    except OSError:
        entries = []
    for entry in entries:
        try:
            with open(
                os.path.join(parent, entry, routing.FILENAME),
                encoding="utf-8",
                errors="replace",
            ) as handle:
                texts.append((entry, handle.read()))
        except OSError:
            continue
    texts += branch_declarations(parent)
    found = {}
    for entry, text in texts:
        declared = routing.parse(text)
        if entry != name and declared:
            found.setdefault(entry, set()).add(declared["branch"])
    return {entry: sorted(branches) for entry, branches in found.items()}


def segment_transcripts():
    """Every `*.jsonl` under a `subagents/` directory beneath `projects_dir()`,
    in every project directory, sorted."""
    root = projects_dir()
    found = []
    for directory, _dirs, files in os.walk(root):
        if "subagents" in os.path.relpath(directory, root).split(os.sep):
            found += [os.path.join(directory, f) for f in files if f.endswith(".jsonl")]
    return sorted(found)


def spawn_prompt(path):
    """The text of a transcript's first `type: user` entry, which is the
    prompt its agent was spawned with, or "" where there is none. The file is
    read up to that entry and no further."""
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            for line in handle:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict) or row.get("type") != "user":
                    continue
                message = row.get("message")
                content = message.get("content") if isinstance(message, dict) else None
                if isinstance(content, str):
                    return content
                if isinstance(content, list):
                    return "\n".join(
                        block["text"]
                        for block in content
                        if isinstance(block, dict)
                        and isinstance(block.get("text"), str)
                    )
                return ""
    except OSError:
        return ""
    return ""


def names_key(text, key):
    """Whether TEXT names KEY as a whole token."""
    pattern = rf"(?<![{KEY_EDGE}]){re.escape(key)}(?![{KEY_EDGE}])"
    return re.search(pattern, text) is not None


def log_comments(number):
    """`(bodies, None)` for every comment on issue or pull request NUMBER, every
    page, or `(None, why)` where they could not be read. The issues endpoint
    answers for a pull request's conversation too.

    `gh api --paginate` writes each page's JSON array after the last one
    rather than one merged array, so the arrays are decoded one after
    another."""
    code, out, err = run_gh(
        ["api", "--paginate", f"repos/{{owner}}/{{repo}}/issues/{number}/comments"]
    )
    if code is None:
        return None, err
    if code != 0:
        # exempt from splitlines: a tool's output
        first = (err or out or "").strip().splitlines()
        return None, f"exit {code}" + (f": {first[0]}" if first else "")
    decoder, text, at, bodies = json.JSONDecoder(), out or "", 0, []
    while True:
        while at < len(text) and text[at].isspace():
            at += 1
        if at >= len(text):
            return bodies, None
        try:
            page, at = decoder.raw_decode(text, at)
        except ValueError as exc:
            return None, f"a page is not the JSON it asked for: {exc}"
        if not isinstance(page, list):
            return None, "a page is not a list of comments"
        bodies += [
            c["body"]
            for c in page
            if isinstance(c, dict) and isinstance(c.get("body"), str)
        ]


def posted_names(bodies):
    """The transcript names the comments already hold: each line inside a
    fenced block that is exactly `# <name>.jsonl`. A comment without such a
    line names nothing, and a name in a comment's prose names nothing either:
    only the line `emit` writes is read."""
    blocks = lib_module("blocks")
    names = set()
    for body in bodies:
        lines = blocks.gfm_lines(body)
        fenced, _open = blocks.fence_only(lines)
        for index in fenced:
            matched = POSTED_NAME.fullmatch(lines[index])
            if matched:
                names.add(matched.group(1))
    return names


def report_work_item(reading):
    """One work item's reading: the counts, then how many of the counted
    segments also name another work item, out of how many other items were
    read, with one line per such segment naming its file, whether a comment
    already names it, and the other items' directories. Then the
    `# <file name>` line of each transcript in it, then one row per segment,
    one per slice for a resumed agent, then the Contract rule 6 line where a
    row made an `Agent` call. A row is named by its file, as `--segments`
    names an agent's own file, because no spawn is in view to name it. The
    orchestrator's row of each session joins that table, and its lines follow
    the table (`orchestrator_window.py`).

    **The lines on other work items print before either early return**, so
    a later read without `--post` whose segments are all in the log still
    shows the segment it shares with the run that posted it. With `--post`,
    `work_item` returns before this page when nothing is left to post. None
    of these lines is a `# <file name>` line, which `posted_names` would
    read as a posted segment.

    **The rule 6 line is here because this is the reading a run ends with.**
    The run posts once, through this mode, so a line only
    `--segments` printed would reach no orchestrator. It takes an agent's
    own-file shape, the line without the pair of counts against unnamed
    segments, because no parent transcript is in view to count those."""
    name, branch = reading["name"], reading["branch"]
    print(
        f"{plural(reading['walked'], 'segment transcript')} walked on this "
        f"machine, {len(reading['named'])} naming {name} or {branch}"
    )
    print(
        f"  {len(reading['in_log'])} already in the log, "
        f"{len(reading['left'])} in this reading"
    )
    if reading["log_note"]:
        print(f"  {reading['log_note']}")
    shared = [t for t in reading["named"] if reading["also"][t]]
    print(
        f"  {len(shared)} also naming another work item, with "
        f"{plural(reading['others_read'], 'other work item')} read beside it"
    )
    for transcript in shared:
        logged = ", already in the log," if transcript in reading["in_log"] else ""
        print(
            f"    {os.path.basename(transcript)}{logged} also names "
            f"{', '.join(reading['also'][transcript])}"
        )
    if not reading["named"]:
        print(
            f"\nno segment transcript on this machine names {name} or "
            f"{branch}: its segments ran on another machine, or their "
            "transcripts are gone"
        )
        return
    if not reading["left"]:
        print("\nevery segment transcript that names it is already in the log")
        return
    print()
    for transcript in reading["left"]:
        print(f"# {os.path.basename(transcript)}")
    rows, lines = reading["orchestrator"]
    segment_table(reading["rows"] + rows)
    if lines:
        print()
        for line in lines:
            print(line)
    report_breaches({"rows": reading["rows"], "unnamed": 0, "own_file": True})


def destination(args, branch):
    """`(found, number, where)` for the destination a work item's reading
    goes to: the issue `--label` declares, where it is given, and otherwise a
    pull request of BRANCH.

    FOUND is the lookup's own answer, which `post` or `post_pull` answers
    again where nothing was found. NUMBER is the issue or pull request whose
    comments are read and written, or None where the lookup found none.
    WHERE is the line the read prints, which says where the reading would go
    or why it would go nowhere."""
    if args.label:
        found = open_log(args.label)
        state, payload = found
        if state == ONE_OPEN:
            return found, payload, f"would post on #{payload}, the `{args.label}` log"
        return (
            found,
            None,
            f"no open `{args.label}` log was read ({state}), so nothing was left out",
        )
    pulls = reading_pull()
    found = pulls.select(branch, run_gh)
    state, payload = found
    if state == pulls.FOUND:
        number, pull_state = payload
        return (
            found,
            number,
            f"would post on pull request #{number} ({pull_state.lower()}) of {branch}",
        )
    if state == pulls.NONE:
        return (
            found,
            None,
            f"{branch} has no pull request, so nothing would be posted and "
            f"nothing was left out",
        )
    return (
        found,
        None,
        f"the pull request lookup for {branch} could not run ({payload}), so "
        f"nothing would be posted and nothing was left out",
    )


def work_item(args):
    """`--work-item <dir>`: print, or post, the readings of the work item's
    segments that no comment on its destination names, with the block of each
    session that spawned a segment naming the work item, one already in the
    log among them (`orchestrator_window.py`), and name each counted segment
    whose spawn prompt also names another work item. The destination
    is a pull request of the branch the work item's `routing.md` names, or
    with `--label` the issue that label declares (`destination`). Returns the
    exit code, which is `post`'s or `post_pull`'s, and 0 where nothing is
    due."""
    name, branch = work_item_keys(args.work_item)
    says = None
    if args.post:
        says = said(args)
        if says is None:
            return 1
    found, number, where = destination(args, branch)
    in_log, log_note = set(), None
    if number is not None:
        bodies, why = log_comments(number)
        if bodies is None:
            if args.post:
                print(
                    f"the comments on #{number} could not be read ({why}), so "
                    f"nothing was posted: every segment would read as unposted, "
                    f"and a reading posted twice is a comment a person deletes"
                )
                return 1
            log_note = (
                f"the comments on #{number} could not be read ({why}), so "
                f"nothing was left out"
            )
        else:
            in_log = posted_names(bodies)
    walked = segment_transcripts()
    prompts = {t: spawn_prompt(t) for t in walked}
    named = [
        t
        for t in walked
        if names_key(prompts[t], name) or names_key(prompts[t], branch)
    ]
    left = [t for t in named if os.path.basename(t) not in in_log]
    if args.post and named and not left:
        print(
            f"every one of the {plural(len(named), 'segment transcript')} naming "
            f"{name} or {branch} is already named on #{number}, so nothing was "
            f"posted"
        )
        return 0
    # A segment counted here that names another work item too is counted for
    # that item as well. Which run it belongs to is a judgment about its
    # prompt, so the reading names the other items and picks no owner.
    others = other_work_items(args.work_item, name)
    also = {
        t: [
            other
            for other, branches in sorted(others.items())
            if any(names_key(prompts[t], key) for key in (other, *branches))
        ]
        for t in named
    }
    rows = []
    for transcript in left:
        rows += segment_slices(
            transcript,
            {
                "agent": "",
                "description": "",
                "named": False,
                "transcript": os.path.basename(transcript),
            },
        )
    # The session is found through every counted segment, one already in the
    # log among them, since the window it opens has grown since that comment.
    orchestrator = ([], [])
    if left:
        orchestrator = orchestrator_window().read(
            meter(), named, [name, branch], others
        )
    reading = {
        "orchestrator": orchestrator,
        "name": name,
        "branch": branch,
        "walked": len(walked),
        "named": named,
        "in_log": [t for t in named if t not in left],
        "left": left,
        "log_note": log_note,
        "rows": rows,
        "also": also,
        "others_read": len(others),
    }
    if not args.post:
        print(where)
        report_work_item(reading)
        return 0
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        report_work_item(reading)
    if args.label:
        return post(buffer.getvalue(), says, args.label, found)
    return post_pull(buffer.getvalue(), says, found, branch)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("transcript", nargs="?")
    parser.add_argument("--latest", nargs="?", const=".", metavar="DIR")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--spawns", action="store_true")
    parser.add_argument("--segments", action="store_true")
    parser.add_argument(
        "--post",
        action="store_true",
        help="post this reading instead of printing it: for a work item on a "
        "pull request of its branch, and with --label on the issue that "
        "label declares. A reading with neither --work-item nor --label has "
        "nowhere to go",
    )
    parser.add_argument(
        "--says",
        metavar="PATH",
        help="the file holding what the numbers say, or `-` to read it from "
        "stdin. Required by --post",
    )
    parser.add_argument(
        "--label",
        help="post on the one open issue that carries this label, the way the "
        "durable cross-version log is reached, in place of a pull request. "
        "There is no default label",
    )
    parser.add_argument(
        "--work-item",
        metavar="DIR",
        help="the readings of the segments whose spawn prompt names this work "
        "item directory or its routing.md's branch, leaving out each one a "
        "comment on the destination already names, and naming each one whose "
        "spawn prompt also names another work item. With the rows, the calls "
        "of each session that spawned a segment naming the work item, one "
        "already in the log among them, from the first spawn naming the "
        "work item to the last call naming it",
    )
    args = parser.parse_args()

    if args.work_item:
        # A reading of its own, over transcripts it finds itself, so beside
        # another reading one of the two would be silently dropped.
        for given, flag in (
            (args.transcript, "a transcript"),
            (args.latest, "--latest"),
            (args.spawns, "--spawns"),
            (args.segments, "--segments"),
            (args.json, "--json"),
        ):
            if given:
                parser.error(
                    f"--work-item and {flag} ask for different readings: "
                    f"--work-item finds the work item's transcripts itself. "
                    f"Run them separately"
                )

    if args.post and not args.says:
        parser.error(
            "--post needs --says. The numbers are this script's and what they "
            "say is the orchestrator's judgment, so the sentence comes from a "
            "file you name, or from stdin with `--says -`. A command that "
            "invented one would be posting a sentence nobody wrote"
        )
    if args.post and args.json:
        parser.error(
            "--post and --json ask for different things: one posts a reading "
            "to its destination, the other prints it for a program to read. Run them "
            "separately"
        )
    if args.post and not (args.work_item or args.label):
        parser.error(
            "--post needs a destination. A work item's reading goes on a pull "
            "request of its branch, so name it with --work-item <dir>; a "
            "reading that spans versions goes on the issue a label declares, "
            "so name it with --label <label>. With neither there is no branch "
            "to find a pull request by, and no log to guess at"
        )
    if args.work_item:
        return work_item(args)

    path = args.transcript
    if args.latest:
        path = newest(args.latest)
        if not path:
            sys.exit(f"no transcript found for {os.path.abspath(args.latest)}")
        if not args.json:
            print(f"# {path}\n")
    if not path:
        parser.error("give a transcript path or --latest")

    calls, turns = load(path)
    timings = analyse(calls, turns)
    # The orchestrator's own rows. Computed for both readings that print
    # them, because `spawns` stands in `--json` beside the other keys rather
    # than behind the flag: a reading taken with `--json` and no `--spawns`
    # would otherwise be missing the spawn cycles.
    #
    # And NOT computed for the plain printed report, which does not read the
    # key. On a 497-call transcript with 32 spawns, `measure_cycles`
    # is 25.5ms against `analyse`'s own 42.6ms, so computing it there is half
    # again the cost of the reading being printed, for a value nothing shows.
    # `None` reaches only `report`, which reads the keys it names.
    spawns = measure_cycles(calls, turns) if args.spawns or args.json else None
    if args.spawns and not args.json:
        # Before the token walk, which this report does not print and which
        # opens every transcript under the run. A cycle carries no token
        # count of its own: `load` gives tokens per TURN and the tokens a
        # spawn spent are in the subagent's own transcript, so a per-cycle
        # token column would be summing the wrong file.
        return emit(
            args,
            lambda: report_spawns(
                spawns, path, len(calls), timings["span_s"] if timings else 0.0
            ),
            path,
        )
    # The other transcripts of this run, one row each -- or a resumed agent's
    # own file, one row per stretch of work. Gated the way `spawns` is —
    # behind its own flag, and in `--json` regardless, so a machine-readable
    # reading is never missing it.
    #
    # **The GATING is the same and the cost is not, which is worth saying
    # because a reader could carry the cost argument across with it.**
    # `measure_cycles` is arithmetic over a list already in memory, at half
    # again `analyse`'s own cost. This opens every transcript under the run:
    # `opening_stamp`, `load`, `resume_cuts` and `token_totals` per file, and
    # the last of those covers the same file the run-level `token_totals`
    # below walks again. Over the three widest runs — 18, 30 and 35
    # segments — `measure_segments` takes 257ms, 698ms and 926ms against
    # `analyse`'s 28-36ms on the same transcripts: nine to thirty-three times
    # the reading being printed, where `spawns` is half again.
    #
    # It stays in `--json` on the same ground `spawns` is there for — a
    # machine-readable reading missing the one thing the mode exists to
    # produce is the failure that ground answers — and the cost is on the
    # page rather than assumed away. Whether the duplicate
    # token walk is worth removing is a question about `--json`'s defaults
    # and not about this line.
    #
    # Before the no-tool-calls guard below, the way `--spawns` is: a run whose
    # own transcript paired no call can still have spawned six segments, and
    # the six rows are a reading somebody asked for by name.
    segments = measure_segments(path, calls) if args.segments or args.json else None
    if args.segments and not args.json:
        return emit(
            args,
            lambda: report_segments(segments, path),
            path,
            [row["transcript"] for row in segments["rows"]],
        )
    # The whole run, not the transcript that was named: a token count covering
    # one segment is not comparable with one that covered a run, and the
    # run's row is one command rather than one command per transcript.
    #
    # Summed BEFORE the no-tool-calls guard, not after it. A transcript with
    # `usage` and no paired tool call has no span to report and did spend
    # tokens, and exiting there would print neither — while a segment that read
    # and thought is exactly what the run-level table's per-kind token row is
    # summed over.
    beside = subagent_transcripts(path)
    tokens = token_totals([path, *beside])
    if timings is None and not tokens["turns"]:
        sys.exit("no tool calls in this transcript")
    data = {
        **(timings or {}),
        "tokens": tokens,
        "spawns": spawns,
        "segments": segments,
    }
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    # The plain reading of a resumed agent's own file is a span covering
    # every wait between its stretches of work, and that span is the number
    # that gets quoted. `analyse`'s docstring keeps every number of the plain
    # reading as it is, so the reading keeps every line and gains one, before
    # the span, pointing
    # at the mode that splits the file. The condition is `measure_segments`'
    # own-file trigger NARROWED to files whose calls those cuts put in two
    # stretches or more, and the file is read for markers only when nothing
    # is beside it.
    #
    # The line says the span covers a wait between stretches of work, so it
    # needs two stretches. A marker does not guarantee them: a coordinator
    # message after the agent's last call, or before its first, leaves one
    # window with calls, the span covers no wait, and `--segments` prints one
    # slice of the same figure. So every file that gains the
    # line is one `--segments` cuts into two rows or more, and some files the
    # mode takes as an own file print no line here.
    cuts = [] if beside else resume_cuts(path)
    stretches = sum(1 for w in in_windows(cuts, calls, lambda c: c["start"]) if w)
    restarted = len(cuts) if stretches > 1 else 0

    def render():
        if timings:
            if restarted:
                print(
                    f"{plural(restarted, 'coordinator message')} in this "
                    "transcript, so the span below covers every\nstretch of "
                    "work and the waits between them — `--segments` prints one "
                    "row\nper stretch\n"
                )
            report(data, commands=not args.post)
        else:
            print(
                "no paired tool call in this transcript, so there is no time to "
                "report — what it spent is below\n"
            )
            report_tokens(tokens)

    return emit(args, render, path)


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
