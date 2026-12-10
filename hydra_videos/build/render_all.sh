#!/bin/bash
CLI=/home/user/Mun-claude/.claude/skills/hyperframes/scripts/plugin-cli.mjs
for n in 01 02 03 04 05 06 07 08 09 10; do
  cd /home/user/Mun-claude/hydra_videos/p/v$n && node $CLI render --quality delivery -o /home/user/Mun-claude/output/hydra_fresh_v$n.mp4 --quiet > /tmp/claude-0/s/719554466114/scratchpad/render_v$n.log 2>&1
  echo "v$n rc=$?" >> /tmp/claude-0/s/719554466114/scratchpad/render_all.log
done
echo alldone >> /tmp/claude-0/s/719554466114/scratchpad/render_all.log
