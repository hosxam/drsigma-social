#!/bin/bash
# prep.sh <name> : waits for the raw narration, tightens it, times every word. Writes tts/vo_<name>.wav + vo_<name>.json
n=$1; cd /home/claude/tts
[ -s nar_$n.wav ] || { echo "narration not ready yet"; exit 3; }
( flock 9; mkdir -p t_$n; cd t_$n; python3 ../tight2.py ../nar_$n.wav ../vo_$n.wav 1.10; cd ..; python3 an.py vo_$n.wav ) 9>/tmp/asr.lock
