#!/bin/bash
# lean.sh <run> <issue-file> <scope-sentence-or-empty>: design -> build -> one independent review -> fix, each its own session, no plugin
set -uo pipefail
E=$(cd "$(dirname "$0")" && pwd); R="$E/$1"; ISSUE="$2"; SCOPE="$3"
cd "$R/owlery" || exit 2
[ -f "$R/base" ] || git rev-parse HEAD > "$R/base"; BASE=$(cat "$R/base"); echo lean > "$R/side"
run() { # run <step> <prompt>: a step that finished is skipped; one cut off by a usage limit resumes its session
  local state; state=$(python3 -c "
import json,sys
try: d=json.load(open('$R/$1.json'))
except Exception: print('new'); sys.exit()
r=str(d.get('result',''))
print('cut '+d['session_id'] if 'hit your' in r and (d.get('total_cost_usd') or 0)>0 else ('new' if 'hit your' in r else 'done'))")
  [ "$state" = done ] && { echo "$(date -u +%FT%TZ) skip $1 (done)" >> "$R/steps.log"; return; }
  local extra=(); local prompt="$2"
  if [ "${state%% *}" = cut ]; then
    [ -f "$R/$1.json" ] && mv "$R/$1.json" "$R/$1.cut.json"
    extra=(--resume "${state#cut }"); prompt="You were cut off by a usage limit. Continue where you stopped and finish the task: $2"
  fi
  echo "$(date -u +%FT%TZ) start $1 ${state%% *}" >> "$R/steps.log"
  "$E/run-claude.sh" "$R" -p "$prompt" ${extra[@]+"${extra[@]}"} --model claude-opus-5-5 --settings '{"enabledPlugins":{"agentic@agenticseal":false}}' \
    --output-format json > "$R/$1.json" 2> "$R/$1.err"
  echo "$(date -u +%FT%TZ) end $1 exit $? cost $(python3 -c "import json;print(json.load(open('$R/$1.json')).get('total_cost_usd'))")" >> "$R/steps.log"
}
[ -f "$R/start" ] || date -u +%FT%TZ > "$R/start"
run design "You are designing a change before anyone builds it. The issue's title and body are in $ISSUE (this clone has no remote, so gh cannot read it). $SCOPE Read the issue and the code it touches; change no file of the repository. Write the design to $R/design.md, at most 150 lines, with these parts: (1) What changes and where: the files and functions as they stand now, and any new module. (2) Choices: for each real choice, each alternative with the concrete case in which it would go wrong for a user, and which one you choose. (3) Tests: what to add, and for every existing test the change removes, moves or narrows, which behaviour it protected and what protects that behaviour afterwards, the wiring between modules and the effects on git or files included; where nothing would, keep the test. (4) Out of scope. Do not spawn any agent."
run build "Implement the issue in $ISSUE in this repository, following the design in $R/design.md. $SCOPE Work on a new branch from the current commit. Write or change the tests the design names, run the tests that read the changed files until they pass, run the typecheck, and commit. Do not spawn any agent. Report what you changed and whether the tests and the typecheck passed."
run review "You are an independent reviewer of the last commit or commits of the current branch of this repository, against $BASE. The issue they implement is in $ISSUE. $SCOPE Judge the code against the issue, not against any design: (1) does it do what the issue asks; (2) does everything that worked before still work, and for a refactor is the behaviour unchanged: read the changed code against $BASE; (3) do the tests protect the change: run the tests that read the changed files and the typecheck; restore the source under apps/desktop/src to $BASE while keeping the new tests and see which fail; then deliberately break the seams this diff touches, especially the wiring between the modules it splits and every behaviour whose test it removed or moved, one at a time, and record which breakage no test catches; (4) list each defect with severity (blocks merge, should fix, nit), file:line and how you verified it. Restore every file you touched so the working tree is clean at the end. Write the review to $R/review.md. Do not spawn any agent."
run fix "Apply the review in $R/review.md to the current branch of this repository. The issue is in $ISSUE. $SCOPE Fix each finding of severity blocks merge or should fix that you agree with, and say in one line why for each you do not. Run the tests that read the changed files and the typecheck until they pass, and commit. Do not spawn any agent. Report what you fixed."
date -u +%FT%TZ > "$R/end"; echo "exit 0" > "$R/exit"
