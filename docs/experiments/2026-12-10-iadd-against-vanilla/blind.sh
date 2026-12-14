#!/bin/bash
# blind.sh <pair> <n> <runA> <runB>: two reviewers' copies of X and Y for owlery#<n>, each the base plus one commit of a side's diff outside agentory/, sides assigned at random, mapping sealed
set -euo pipefail
E=$(cd "$(dirname "$0")" && pwd); P=$1; N=$2; A=$3; B=$4
if [ $((RANDOM % 2)) = 0 ]; then X=$A; Y=$B; else X=$B; Y=$A; fi
echo "X=$X Y=$Y" > "$E/MAPPING-$P.sealed"
for rv in r1 r2; do
  D="$E/blind-$P-$rv"; rm -rf "$D"; mkdir -p "$D"; cp "$E/issue-$N.md" "$D/issue.md"
  for side in X Y; do
    run=$([ $side = X ] && echo "$X" || echo "$Y"); src="$E/$run/owlery"; base=$(cat "$E/$run/base")
    head=$(git -C "$src" for-each-ref --sort=-committerdate --format='%(refname:short)' refs/heads | grep -v '^main$' | head -1)
    git clone -q --no-local "$src" "$D/$side"; git -C "$D/$side" checkout -q -B main "$base"
    for b in $(git -C "$D/$side" branch --format='%(refname:short)' | grep -v '^main$'); do git -C "$D/$side" branch -q -D "$b"; done
    git -C "$D/$side" remote remove origin
    git -C "$src" diff --binary "$base..$head" -- . ':!agentory' | git -C "$D/$side" apply --index
    git -C "$D/$side" -c user.name=dev -c user.email=dev@example.com commit -q -m "change for #$N"
    (cd "$D/$side" && pnpm install --frozen-lockfile --prefer-offline > /dev/null 2>&1)
  done
  echo "built $D"
done
