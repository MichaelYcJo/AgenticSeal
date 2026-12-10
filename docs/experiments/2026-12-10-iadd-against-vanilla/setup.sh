#!/bin/bash
# setup.sh <run>: a clone of Owlery main with no remote, its dependencies installed
set -euo pipefail
E=$(cd "$(dirname "$0")" && pwd); R="$E/$1"
rm -rf "$R"; mkdir -p "$R"
git clone -q --no-local --single-branch --branch main "$HOME/Documents/GitHub/owlery" "$R/owlery"
git -C "$R/owlery" remote remove origin
git -C "$R/owlery" log --oneline -1
(cd "$R/owlery" && pnpm install --frozen-lockfile --prefer-offline >"$R/install.log" 2>&1) && echo "installed $1"
