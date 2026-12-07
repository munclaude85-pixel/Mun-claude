#!/bin/bash
# Render all 10 videos at delivery quality into hydra10/final/
CLI="node /home/user/Mun-claude/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
cd /home/user/Mun-claude/hydra10
declare -A N=([1]=3LangkahPagi [2]=TeksturDariDekat [3]=1Balang3Fungsi [4]=MaksudSPF50PA [5]=TouchUpDalamKereta [6]=SebelumKeluarRumah [7]=HalalBuktiSains [8]=PilihSaiz [9]=3TipPakai [10]=SPFDalamPejabat)
for v in ${@:-1 2 3 4 5 6 7 8 9 10}; do
  out=$PWD/final/CHARMS_HydraFresh_V${v}_${N[$v]}.mp4
  (cd video$v && $CLI render --quality delivery -o "$out" > ../final/render_v$v.log 2>&1) && echo "V$v ok" || echo "V$v FAIL"
done
