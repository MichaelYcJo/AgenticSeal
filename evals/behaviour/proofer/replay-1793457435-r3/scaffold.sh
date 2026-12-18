set -eu
git init -q .
git remote add origin https://github.com/MichaelYcJo/AgenticSeal.git
git fetch -q --no-tags origin cf10986e728079b6f5e832ec90d4d88f2544ffbc
git fetch -q --no-tags origin dd60a7a048172bf5ed204602c300e0e46a5341d3
git checkout -q -b fix/1150-replay-targets-reads-both-layouts cf10986e728079b6f5e832ec90d4d88f2544ffbc
UV_TOOL_DIR="$PWD/.git/crg/tools" UV_TOOL_BIN_DIR="$PWD/.git/crg/bin" uv tool install -q --python /opt/homebrew/bin/python3 code-review-graph==2.4.0
"$PWD/.git/crg/bin/code-review-graph" build -q
