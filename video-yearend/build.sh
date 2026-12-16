set -e
V=/tmp/claude-0/s/840942911590/scratchpad/dl/v.mp4
cd build
# seg ss dur overlay mask out [freeze]
seg() {
ffmpeg -v error -y -ss $1 -t $2 -i $V -loop 1 -t $7 -i $3 -loop 1 -t $7 -i $4 -filter_complex \
"[0:v]fps=30,tpad=stop_mode=clone:stop_duration=${6:-0},split[a][b];[b]boxblur=34:3,eq=brightness=-0.05[bb];[2:v]format=gray[m];[bb][m]alphamerge[bl];[a][bl]overlay=0:0,scale=1080:1920:flags=lanczos,format=yuv420p[v];[1:v]format=rgba,fade=in:st=0.15:d=0.25:alpha=1[o];[v][o]overlay=0:0,format=yuv420p[out]" \
-map "[out]" -an -r 30 -t $7 -c:v libx264 -crf 14 -preset slow $5
}
seg 1.2 1.25 o1.png m1.png s1.mp4 0 1.25
seg 4.0 2.0 o2.png m2.png s2.mp4 0 2.0
ffmpeg -v error -y -loop 1 -t 5.2 -i bg3.png -loop 1 -t 5.2 -i o3.png -filter_complex \
"[0]fps=30,scale=w='1080*(1+0.05*t/5.2)':h='1920*(1+0.05*t/5.2)':eval=frame,crop=1080:1920,format=yuv420p[v];[1]format=rgba,fade=in:st=0.1:d=0.25:alpha=1[o];[v][o]overlay=0:0,format=yuv420p[out]" \
-map "[out]" -an -r 30 -c:v libx264 -crf 14 -preset slow s3.mp4
V2=$V
clip() { ffmpeg -v error -y -ss $1 -t $2 -i $V -loop 1 -t $2 -i $3 -filter_complex "[0:v]fps=30,split[a][b];[b]boxblur=34:3,eq=brightness=-0.05[bb];[1:v]format=gray[m];[bb][m]alphamerge[bl];[a][bl]overlay=0:0,scale=1080:1920:flags=lanczos,format=yuv420p[out]" -map "[out]" -an -r 30 -c:v libx264 -crf 14 -preset slow $4; }
clip 16.8 0.7 m4a.png c4a.mp4
clip 17.5 1.0 m4b.png c4b.mp4
clip 18.5 0.9 m4c.png c4c.mp4
clip 19.7 0.35 m4c.png c4d.mp4
printf "file c4a.mp4\nfile c4b.mp4\nfile c4c.mp4\nfile c4d.mp4\n" > l4.txt
ffmpeg -v error -y -f concat -i l4.txt -c copy c4.mp4
ffmpeg -v error -y -i c4.mp4 -loop 1 -t 3.3 -i o4.png -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.3,format=yuv420p[v];[1:v]format=rgba,fade=in:st=0.15:d=0.25:alpha=1[o];[v][o]overlay=0:0,format=yuv420p[out]" -map "[out]" -t 3.3 -an -r 30 -c:v libx264 -crf 14 -preset slow s4.mp4
printf "file s1.mp4\nfile s2.mp4\nfile s3.mp4\nfile s4.mp4\n" > list.txt
ffmpeg -v error -y -f concat -i list.txt -c copy video_silent.mp4
