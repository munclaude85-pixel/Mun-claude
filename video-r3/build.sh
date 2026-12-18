set -e
cd "$(dirname "$0")/build"; R=/tmp/claude-0/s/840942911590/scratchpad/r3; OUT=${1:-../yearend_r3_v3.mp4}
IN="-i $R/v.mp4"; for f in bg_c1 o_c1 bg_c2 o_c2 bg_c3 o_c3 o_a o_b o_c cap0 cap1 cap2 cap3 cap4 ec_bg ec_a ec_b ec_c; do IN="$IN -loop 1 -framerate 30 -t 10.6 -i $f.png"; done
W1="between(t,1,2)"; W2="between(t,2,3)"; W3="between(t,3,3.9)"
CT=(0 1.3 3.5 5.5 6.9); CE=(1.3 3.4 5.5 6.9 8.85)
F="[0:v]scale=1080:1920:flags=lanczos,fps=30,format=yuva420p[b0];[b0][1:v]overlay=enable='$W1'[b1];[b1][2:v]overlay=enable='$W1'[b2];[b2][3:v]overlay=enable='$W2'[b3];[b3][4:v]overlay=enable='$W2'[b4];[b4][5:v]overlay=enable='$W3'[b5];[b5][6:v]overlay=enable='$W3'[b6];[b6][7:v]overlay=enable='lt(t,1)'[b7];[b7][8:v]overlay=enable='between(t,3.9,6.9)'[b8];[b8][9:v]overlay=enable='between(t,6.9,8.85)'[b9]"
p=b9; for i in 0 1 2 3 4; do n=$((10+i)); F="$F;[$p][$n:v]overlay=enable='between(t,${CT[$i]},${CE[$i]})'[c$i]"; p=c$i; done
F="$F;[15:v]fade=in:st=8.85:d=0.15:alpha=1[g0];[16:v]fade=in:st=9.0:d=0.2:alpha=1[g1];[17:v]fade=in:st=9.1:d=0.25:alpha=1[g2];[18:v]fade=in:st=9.55:d=0.2:alpha=1[g3];[$p][g0]overlay[h0];[h0][g1]overlay[h1];[h1][g2]overlay[h2];[h2][g3]overlay[h3];[h3]format=yuv420p[vo];[0:a]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100[va];[19:a]volume=0.18,afade=t=out:st=0.05:d=0.2,asplit=3[d1][d2][d3];[d1]adelay=1000|1000[e1];[d2]adelay=2000|2000[e2];[d3]adelay=3000|3000[e3];[va][e1][e2][e3]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95[a]"
ffmpeg -y -loglevel error $IN -f lavfi -i "sine=f=1480:d=0.3" -filter_complex "$F" -map "[vo]" -map "[a]" -t 10.55 -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
