# Babak combo dan CTA (assets/duo1.mp4, assets/duo.mp4): kotak bersudut bulat atas latar kabur.
# Guna: sh framecombo.sh rakaman_asal.mp4  (rakaman 2026-12-19-223005971.mp4 dari Drive)
set -e
rr(){ ffmpeg -v error -y -f lavfi -i "color=white:s=$1x$2,format=gray" -frames:v 1 -vf "geq=lum='if(lte(hypot(max(0,max($3-X,X-(W-1-$3))),max(0,max($3-Y,Y-(H-1-$3)))),$3),255,0)'" $4; }
rr 920 1060 44 assets/mask.png; rr 940 1080 54 assets/border.png
cut(){ ffmpeg -v error -y -ss $2 -t $3 -i "$1" -loop 1 -i assets/mask.png -loop 1 -i assets/border.png -filter_complex "[0:v]scale=1080:1920:flags=lanczos,fps=30,split[a][b];[a]gblur=sigma=28,eq=brightness=-0.08[bg];[b]crop=940:1083:0:520,scale=920:1060,format=rgba[fg0];[1:v]format=gray[m];[fg0][m]alphamerge[fg];color=white:s=940x1080:r=30,format=rgba[w];[2:v]format=gray[bm];[w][bm]alphamerge[card];[bg][card]overlay=70:690:shortest=1[t];[t][fg]overlay=80:700:shortest=1,format=yuv420p" -an -t $3 -c:v libx264 -crf 18 -g 30 assets/$4.mp4; }
cut "$1" 0 2.1 duo1; cut "$1" 2.3 3.0 duo
