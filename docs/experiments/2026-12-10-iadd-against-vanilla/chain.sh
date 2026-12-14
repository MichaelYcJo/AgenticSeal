#!/bin/bash
# chain.sh: vanilla on the three issues, then lean on the three, then the crafter-only V2 and A2, one after another
E=$(cd "$(dirname "$0")" && pwd)
for n in 1130 1044 1133; do PROMPT=vanilla-$n "$E/run.sh" van$n vanilla; echo "van$n $(cat "$E/van$n/exit") $(date -u +%T)"; done
for n in 1130 1044 1133; do sc=""; [ $n = 1044 ] && sc="$(cat "$E/scope-1044.txt")"; "$E/lean.sh" lean$n "$E/issue-$n.md" "$sc"; echo "lean$n done $(date -u +%T)"; done
PROMPT=crV2 "$E/run.sh" crV2 vanilla; echo "crV2 $(cat "$E/crV2/exit") $(date -u +%T)"
PROMPT=crA2 "$E/run.sh" crA2 iadd; echo "crA2 $(cat "$E/crA2/exit") $(date -u +%T)"
