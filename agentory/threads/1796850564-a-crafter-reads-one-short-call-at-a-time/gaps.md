# Closing memo: 1796850564-a-crafter-reads-one-short-call-at-a-time

## Not verified

| Item | Who must answer |
|---|---|
| closed rows *Long output held*, *Short output, other parties*, *Last lines kept*, *A held file read again* and *Concurrent calls* of `frame/design.md` *User scenarios & acceptance* on the real path, phase 1's *Verified by* run | two runs of `claude -p <probe prompt> --plugin-dir <a git clone --no-local of the branch at a9db8ef39> --settings '{"enabledPlugins":{"agentic@agenticseal":false}}' --model sonnet --max-budget-usd 2 --allowedTools Bash Agent Read --output-format json` from an empty git repository in the orchestrator's scratch directory, each spawning `agentic:crafter`, read from the sub-agent transcripts on 2026-12-10 (executed). Session `228f933c`: the crafter's `seq 1 3000; echo $?` came back as 2,356 characters opening `Output held: 13894 bytes at <repo>/.git/agentic-held/a672a6fb0b2e5ef6c/toolu_015CQgENxeimn1XQhYAjNSjs.txt`, its first lines, and last lines ending `3000` and `0`; that file holds 13,894 bytes ending `3000\n0`, and the crafter's `cat` of it piped to `wc -l` printed `3000`. Session `878c0666`: the main session's own `seq 1 2500` came back whole, 11,392 characters; the crafter's `seq 1 2000` and `seq 5001 7000`, issued in one message, came back as two results of 2,357 characters, each opening `Output held:` and naming its own file under `agentic-held/ae2bf4d31d912399b/` (9,999 and 8,892 bytes); its `cat` of the 8,892-byte file came back whole, 8,892 characters, and no third held file was written |
| Rows *Hold fails open*, *Held files age out* and *Older harness* on the real path: neither run reached an unreadable payload, a held file past H2's age or a harness without `agent_type`; the module's cases hold them with payloads built in the case | the module's cases at the phase's commit, `bin/test tests/hooks/test_crafter_output_held.py -q`, which the broad run takes again; no run of a real harness reaches them before the merge, and the proofer reads whether the cases stand in for them |
| `hooks/crafter-output-held.py` on Windows: the `py -3` half of its command, the `O_BINARY` flag that keeps the held file's bytes equal to the count H1 names, and the module's cases, which no run of this phase reached on that platform (`frame/plan.md` *Operational impact*, *Platforms not tested*) | the pull request's `windows-latest` legs of `.github/workflows/test.yml`, which run `tests/hooks/test_crafter_output_held.py`; the orchestrator reads them |

## Not done

nothing
