#!/bin/bash
# Loudness-normalise the rendered previews (-14 LUFS, -1 dBTP), AAC 192k/48k, faststart; then print QC numbers.
cd "$(dirname "$0")/preview"
declare -A N=([1]=KulitKusam [2]=DuaBahanAktif [3]=Beli2Percuma1)
for v in ${@:-1 2 3}; do
  in=raw_V$v.mp4; out=CHARMS_IntelligenceSerum_V${v}_${N[$v]}_preview.mp4
  [ -f "$in" ] || { echo "missing $in"; continue; }
  m=$(ffmpeg -hide_banner -i "$in" -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  g(){ echo "$m" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
  ffmpeg -v error -y -i "$in" -c:v copy -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
    -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "$out"
  echo "== $out"
  ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt:format=duration -of compact "$out"
  ffmpeg -hide_banner -i "$out" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' '
done
