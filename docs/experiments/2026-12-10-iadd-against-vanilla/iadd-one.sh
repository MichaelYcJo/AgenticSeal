#!/bin/bash
# iadd-one.sh <n>: the IADD side on owlery#<n>, resumed until a new inspection record is committed
E=$(cd "$(dirname "$0")" && pwd)
PROMPT=iadd-$1 "$E/run.sh" iadd$1 iadd
"$E/resume.sh" iadd$1
echo "iadd$1 done $(date -u +%FT%TZ)"
