# raw audio out
ffmpeg -y -loglevel error -i "$1" -i brand.png -i "$2" -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf ${4:-21} -tune animation -c:a aac -b:a 192k -shortest -movflags +faststart "$3"; ls -la "$3"
