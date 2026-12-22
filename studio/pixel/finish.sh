#!/bin/bash
# finish.sh <name> : raw.mp4 + mix.wav + logo -> video.mp4
d=/home/claude/px/vid/$1; cd /home/claude/px; ( flock 9; ./mux.sh $d/raw.mp4 $d/mix.wav $d/video.mp4 ) 9>/tmp/render.lock
