#!/bin/bash
# run.sh <run> <vanilla|iadd>
set -uo pipefail
E=$(cd "$(dirname "$0")" && pwd); R="$E/$1"
cd "$R/owlery" || exit 2
echo "$2" > "$R/side"; date -u +%FT%TZ > "$R/start"
if [ "$2" = iadd ]; then
  "$E/run-claude.sh" "$R" -p "$(cat "$E/prompt-$PROMPT.txt")" --plugin-dir "$E/side-iadd" --model claude-opus-5-5 \
    --settings '{"enabledPlugins":{"agentic@agenticseal":false}}' --output-format json > "$R/run.json" 2> "$R/run.err"
else
  "$E/run-claude.sh" "$R" -p "$(cat "$E/prompt-$PROMPT.txt")" --model claude-opus-5-5 \
    --settings '{"enabledPlugins":{"agentic@agenticseal":false}}' --output-format json > "$R/run.json" 2> "$R/run.err"
fi
echo "exit $?" > "$R/exit"; date -u +%FT%TZ > "$R/end"
