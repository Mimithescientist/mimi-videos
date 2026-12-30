#!/bin/bash
# every 3D shot, one after another. safe to stop and rerun: finished frames are kept (about 3 hours)
cd "$(dirname "$0")"; mkdir -p work/f
for s in hook hoist spring teeth hall fast gov jaws today tower snap woman rush lives stop; do python3 film.py $s work/f 720 1280 5 2>&1 | grep -E "^F |rror" ; echo "SHOT $s"; done; echo ALLDONE
