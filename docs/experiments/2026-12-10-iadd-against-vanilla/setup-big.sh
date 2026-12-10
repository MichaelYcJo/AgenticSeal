#!/bin/bash
# setup-big.sh <run>: a clone of Owlery at the base of item 1796730553, with no remote
set -euo pipefail
E=$(cd "$(dirname "$0")" && pwd); R="$E/$1"
rm -rf "$R"; mkdir -p "$R"
git clone -q --no-local "$HOME/Documents/GitHub/owlery" "$R/owlery"
git -C "$R/owlery" checkout -q -B main 174d592f78fc
for b in $(git -C "$R/owlery" branch --format='%(refname:short)' | grep -v '^main$'); do git -C "$R/owlery" branch -q -D "$b"; done
git -C "$R/owlery" remote remove origin
git -C "$R/owlery" log --oneline -1
(cd "$R/owlery" && pnpm install --frozen-lockfile --prefer-offline >"$R/install.log" 2>&1) && echo "installed $1"
