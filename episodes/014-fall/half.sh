#!/bin/bash
# true in-between frames for the falling scenes. resumable
cd "$(dirname "$0")"
h(){ python3 film.py $1 work/f 720 1280 5 --half $2 $3 2>&1 | grep -E "^F |rror:"; echo "HALF $1"; }
h hook 0 7.04; h woman 59.2 61.35; h stop 69 74.3; h rush 61.3 62.05; h fast 30.2 32.3; h jaws 36.66 37.94; echo ALLDONE
