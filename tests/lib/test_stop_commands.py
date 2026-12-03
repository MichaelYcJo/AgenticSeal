"""`lib/stop_commands.py`: one command run between a stop line and a resume
line, so no value it prints is read by GitHub's runner as a workflow command
(#1770).

Each case runs the wrapper as a process, as a step does, and reads the bytes
it printed: the oracle is the order of the lines, never a reading of them.
"""

import os
import re
import signal
import subprocess
import sys

import pytest
from conftest import LIB, census_case, load_lib_module

TARGET = "lib/stop_commands.py"

SCRIPT = os.path.join(LIB, "stop_commands.py")
STOP = re.compile(r"^::stop-commands::([0-9a-f]{32})$")


def wrap(*command, env=None, **kwargs):
    """The wrapper run over COMMAND, its output as text."""
    base = {k: v for k, v in os.environ.items() if k != "AGENTIC_WORKFLOW_COMMANDS"}
    return subprocess.run(
        [sys.executable, SCRIPT, *command],
        capture_output=True,
        encoding="utf-8",
        env=base if env is None else env,
        **kwargs,
    )


def py(code):
    return [sys.executable, "-c", code]


def lines_of(done):
    return done.stdout.split("\n")


class Test_main:
    FORGED = (
        "import sys\n"
        "print('0.1.0\\n::error::forged', flush=True)\n"
        "print('skills/##[warning]forged.md', file=sys.stderr, flush=True)\n"
    )

    def test_accepts_every_byte_of_both_streams_between_the_stop_and_the_resume(self):
        """S1. The stop line is first, the token is 32 hexadecimal characters
        and the same in the resume line, and stderr of the wrapper holds
        nothing of the command's. Seen red with the stop and resume lines
        removed from `main`."""
        done = wrap(*py(self.FORGED))
        assert done.returncode == 0 and done.stderr == "", done
        lines = lines_of(done)
        token = STOP.match(lines[0]).group(1)
        assert lines[1:-3] == [
            "0.1.0",
            "::error::forged",
            "skills/##[warning]forged.md",
        ], lines
        assert lines[-3:] == ["", f"::{token}::", ""], lines

    def test_refuses_a_token_a_second_run_already_drew(self):
        first = STOP.match(lines_of(wrap(*py("pass")))[0]).group(1)
        second = STOP.match(lines_of(wrap(*py("pass")))[0]).group(1)
        assert first != second

    def test_refuses_the_command_a_view_of_the_token(self):
        """The token never reaches the command: what it can read of its
        environment holds the queue's path and no word of the token."""
        code = "import os; print(os.environ['AGENTIC_WORKFLOW_COMMANDS'])"
        lines = lines_of(wrap(*py(code)))
        token = STOP.match(lines[0]).group(1)
        assert os.path.isabs(lines[1]) and token not in lines[1], lines

    def test_accepts_the_commands_queued_after_the_resume_in_order(self):
        """S2. Neither command stands between the stop and the resume, both
        stand after it in the order queued, and the queue file is gone."""
        code = (
            "import os, sys\n"
            f"sys.path.insert(0, {LIB!r})\n"
            "import console\n"
            "print(os.environ['AGENTIC_WORKFLOW_COMMANDS'])\n"
            "console.emit(console.workflow_command('error', 'one 100%'))\n"
            "print('a plain line')\n"
            "console.emit(console.workflow_command('notice', 'two'))\n"
        )
        done = wrap(*py(code))
        lines = lines_of(done)
        token = STOP.match(lines[0]).group(1)
        resume = lines.index(f"::{token}::")
        assert lines[resume + 1 : -1] == [
            "::error::one 100%25",
            "::notice::two",
        ], lines
        assert "a plain line" in lines[1:resume], lines
        assert not any(x.startswith("::error") for x in lines[:resume]), lines
        assert not os.path.exists(lines[1]), lines

    @pytest.mark.parametrize("code", [0, 1, 3])
    def test_accepts_the_exit_code_of_the_command_as_its_own(self, code):
        """S3."""
        assert wrap(*py(f"raise SystemExit({code})")).returncode == code

    @pytest.mark.skipif(os.name == "nt", reason="a signal's status is POSIX's")
    def test_accepts_a_signal_as_128_plus_its_number(self):
        done = wrap(*py("import os, signal; os.kill(os.getpid(), signal.SIGTERM)"))
        assert done.returncode == 128 + signal.SIGTERM, done

    def test_accepts_a_command_that_cannot_start_as_127_and_one_line_inside_the_stop(
        self,
    ):
        """S3."""
        done = wrap("agentic-no-such-command")
        assert done.returncode == 127, done
        lines = lines_of(done)
        token = STOP.match(lines[0]).group(1)
        assert lines[-2] == f"::{token}::", lines
        assert "agentic-no-such-command" in lines[1], lines

    def test_refuses_to_run_without_a_queue_it_could_make(self, monkeypatch, capsys):
        """S4. No stop line, nothing run, one line on stderr, exit 2. Seen
        red with the refusal removed, which ran the command with no stop."""
        stop = load_lib_module("stop_commands.py", "stop_commands_for_s4")

        def refuse(*args, **kwargs):
            raise OSError("no room for a queue")

        monkeypatch.setattr(stop.tempfile, "mkstemp", refuse)
        monkeypatch.setattr(stop.subprocess, "Popen", refuse)
        monkeypatch.delenv("AGENTIC_WORKFLOW_COMMANDS", raising=False)
        assert stop.main(["anything"]) == 2
        seen = capsys.readouterr()
        assert seen.out == "" and "no room for a queue" in seen.err, seen

    def test_accepts_an_inner_wrapper_that_stops_nothing_and_queues_outward(self):
        """S5. The inner wrapper prints no stop and no resume line, and the
        command it ran queues into the outer queue, which the outer wrapper
        replays after its own resume line."""
        # The inner program takes the library's path as an argument, so no
        # path is written into a string that a second interpreter parses.
        inner = (
            "import sys; sys.path.insert(0, sys.argv[1]); import console; "
            "console.emit('::notice::inner'); print('inner output')"
        )
        code = (
            "import subprocess, sys\n"
            f"subprocess.run([sys.executable, {SCRIPT!r}, sys.executable, '-c', "
            f"{inner!r}, {LIB!r}])\n"
        )
        lines = lines_of(wrap(*py(code)))
        token = STOP.match(lines[0]).group(1)
        assert [x for x in lines if x.startswith("::stop-commands::")] == [lines[0]]
        assert lines.count(f"::{token}::") == 1, lines
        assert lines[1:-4] == ["inner output"], lines
        assert lines[-2] == "::notice::inner", lines

    def test_accepts_a_last_line_with_no_line_break_and_a_resume_line_of_its_own(self):
        """S6. Seen red with the line break before the resume line removed
        from `main`, which put the resume line at the end of the last line."""
        done = wrap(*py("import sys; sys.stdout.write('no break')"))
        lines = lines_of(done)
        token = STOP.match(lines[0]).group(1)
        assert lines[1] == "no break" and lines[-2] == f"::{token}::", lines

    @pytest.mark.skipif(os.name == "nt", reason="the case ends the wrapper by a signal")
    def test_refuses_to_print_a_resume_line_for_a_wrapper_a_signal_ended(self):
        """S6. The wrapper, ended while its command runs, has printed the stop
        line and nothing after it, and no queued line."""
        child = subprocess.Popen(
            [
                sys.executable,
                SCRIPT,
                *py("import time; print('x', flush=True); time.sleep(30)"),
            ],
            stdout=subprocess.PIPE,
            env={
                k: v for k, v in os.environ.items() if k != "AGENTIC_WORKFLOW_COMMANDS"
            },
        )
        try:
            assert child.stdout.readline().startswith(b"::stop-commands::")
            assert child.stdout.readline() == b"x\n"
            child.send_signal(signal.SIGKILL)
            rest = child.stdout.read()
        finally:
            child.kill()
            child.wait()
        assert b"::" not in rest, rest

    def test_refuses_a_call_with_no_command(self):
        done = wrap()
        assert done.returncode == 2 and done.stdout == "", done


test_census = census_case(TARGET)
