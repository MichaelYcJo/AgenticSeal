#!/bin/bash
# run-claude.sh <run directory> <argument>...: start one Claude Code session of a run, with the temp root of the run's own
# CLAUDE_CODE_TMPDIR makes Claude Code take the session's scratchpad under <run directory>/tmp, so two runs never share one
set -u
RUN="${1:?run-claude.sh <run directory> <argument>...}"; shift
mkdir -p "$RUN/tmp" || exit 2
CLAUDE_CODE_TMPDIR=$(cd "$RUN/tmp" && pwd) || exit 2
export CLAUDE_CODE_TMPDIR
exec claude "$@"
