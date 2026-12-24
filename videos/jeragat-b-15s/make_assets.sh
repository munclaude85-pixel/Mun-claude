# Potong rakaman asal dari folder Drive. Guna: sh make_assets.sh folder_rakaman  (v1..v5.mp4)
set -e
D="$1"
X="-an -c:v libx264 -crf 18 -g 30 -pix_fmt yuv420p"
F="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30"
cut(){ ffmpeg -v error -y -ss $2 -t $3 -i "$D/$1.mp4" -vf "$F" $X assets/$4.mp4; }
ffmpeg -v error -y -i "$D/v5.mp4" -frames:v 1 -vf "scale=2160:3840:flags=lanczos" assets/face.png
ffmpeg -v error -y -i assets/face.png -vf "zoompan=z='1.04+0.16*on/99':x='(iw-iw/zoom)*0.75':y='(ih-ih/zoom)*0.4':d=100:s=1080x1920:fps=30" -frames:v 100 $X assets/muka.mp4
cut v1 8.6 2.4 kering
cut v1 3.7 1.8 kilau
cut v3 5.0 1.8 pegang
cut v2 6.3 2.4 kacau
cut v4 14.8 2.4 bekas
# CTA skrin belah dua: essence di atas, tinted di bawah.
ffmpeg -v error -y -ss 10.6 -t 3 -i "$D/v3.mp4" -ss 17.5 -t 3 -i "$D/v4.mp4" -filter_complex "[0:v]$F,crop=1080:956:0:330[a];[1:v]$F,crop=1080:956:0:520[b];color=white:s=1080x8:r=30:d=3[l];[a][l][b]vstack=3,format=yuv420p" -t 3 -an -c:v libx264 -crf 18 -g 30 assets/belah.mp4
python3 smooth.py assets/pegang.mp4 assets/kacau.mp4 assets/bekas.mp4 assets/belah.mp4
