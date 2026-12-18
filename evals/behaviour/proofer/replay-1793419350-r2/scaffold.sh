set -eu
git init -q .
git remote add origin https://github.com/MichaelYcJo/AgenticSeal.git
git fetch -q --no-tags origin faedeb6f0ea24e09276859a8efa565be4fb4b6d4
git fetch -q --no-tags origin 9e5b996b86aedc0df75707e2f13ee22426ec86f1
git checkout -q -b fix/1199-a-prefix-states-what-a-change-is faedeb6f0ea24e09276859a8efa565be4fb4b6d4
UV_TOOL_DIR="$PWD/.git/crg/tools" UV_TOOL_BIN_DIR="$PWD/.git/crg/bin" uv tool install -q --python /opt/homebrew/bin/python3 code-review-graph==2.4.0
"$PWD/.git/crg/bin/code-review-graph" build -q
