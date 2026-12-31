#!/bin/bash
# all shots, resumable. ./render.sh a (from the start)  ./render.sh b (from the end)
cd "$(dirname "$0")"; mkdir -p work/f
L=$(python3 film.py list | grep -v END | awk '{print $1}'); [ "$1" = b ] && L=$(echo "$L" | tac)
for s in $L; do python3 film.py $s work/f 720 1280 5 2>&1 | grep -E "^F |^DONE|rror:|line [0-9]+, in"; done; echo ALLDONE
