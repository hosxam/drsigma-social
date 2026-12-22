#!/bin/bash
# check.sh <name> : transcribe the finished mp4 and print duration/loudness
n=$1; d=/home/claude/px/vid/$n; ( flock 9; ffmpeg -y -loglevel error -i $d/video.mp4 -ac 1 -ar 48000 $d/chk.wav; python3 /home/claude/tts/an2.py $d/chk.wav ) 9>/tmp/asr.lock
ffmpeg -hide_banner -i $d/video.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:|Duration'
