#!/bin/bash
# run-claude.sh <run directory> <argument>...: start one Claude Code session of a run, from a working directory outside every scratchpad
# An agent the session spawns takes its scratchpad from the component named scratchpad of the working directory's path, so a
# working directory inside one is refused. CLAUDE_CODE_TMPDIR puts the session's own directories under <run directory>/tmp
set -u
RUN="${1:?run-claude.sh <run directory> <argument>...}"; shift
for dir in "$(pwd)" "$(pwd -P)"; do
  case "/$dir/" in
    */scratchpad/*)
      echo "run-claude.sh: refusing to start a session in $dir, which lies inside a scratchpad: copy the folder outside every scratchpad" >&2
      exit 2 ;;
  esac
done
mkdir -p "$RUN/tmp" || exit 2
CLAUDE_CODE_TMPDIR=$(cd "$RUN/tmp" && pwd) || exit 2
export CLAUDE_CODE_TMPDIR
exec claude "$@"
