#!/bin/bash
# resume.sh <run>: continue an IADD run's orchestrator session until its work item holds inspection.md, at most 12 turns
set -uo pipefail
E=$(cd "$(dirname "$0")" && pwd); R="$E/$1"
cd "$R/owlery" || exit 2
sid=$(python3 -c "import json;print(json.load(open('$R/run.json'))['session_id'])")
for i in $(seq 1 12); do
  if ls agentory/threads/*/inspection.md >/dev/null 2>&1 && git log -1 --format=%s -- agentory/threads/*/inspection.md | grep -q .; then echo "inspection committed"; break; fi
  claude -p "Continue the run where you left it. Every agent you spawned has handed back or is still running; read its hand-back. Take the next step of the work item, and do not end your turn while an agent you spawned is running: wait for its hand-back before you answer. Stop only once the inspector's verdict is committed, and report it with, as the last line, whether the broad gate passed." \
    --resume "$sid" --plugin-dir "$E/side-iadd" --model claude-opus-5-5 \
    --settings '{"enabledPlugins":{"agentic@agenticseal":false}}' --output-format json > "$R/resume-$i.json" 2>> "$R/run.err"
  echo "turn $i exit $? $(python3 -c "import json;d=json.load(open('$R/resume-$i.json'));print(d.get('session_id'),d.get('total_cost_usd'))")"
done
date -u +%FT%TZ > "$R/end"
