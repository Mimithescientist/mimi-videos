#!/bin/bash
# assemble in resumable pieces, then join and add the sound. ./asm.sh A B
cd "$(dirname "$0")"
for i in $(seq $1 $2); do a=$((i*10)); b=$((a+10)); [ -s work/seg/$i.mp4 ] || { python3 post.py work/f work/seg/t$i.mp4 --range $a $b >/dev/null && mv work/seg/t$i.mp4 work/seg/$i.mp4; }; done; echo SEGDONE
