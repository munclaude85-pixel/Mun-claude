---
name: charms-edit
description: CHARMS end-to-end video editing workflow (footage audit → transcript → hook → storyboard → HyperFrames/GSAP build → QC → preview → wait for founder approval → final render). Invoke with /charms-edit when the founder provides footage for a CHARMS video.
---

# /charms-edit — CHARMS video production workflow

**Always first:** read `../../../CLAUDE.md` (brand constitution) and the chosen template in `templates/`. Also load `/hyperframes` and `/hyperframes-cli` (and `/media-use` for transcription/audio). Reply to the founder in simple BM/English mix.

**Never** generate a final render automatically. **Never** touch `raw-footage/` originals. **Never** upload footage anywhere. Update status with `node scripts/charms-status.mjs` at every stage.

## Step 0 — Intake (stage 01)
1. Ask (or inspect) for the **footage folder** (default: newest sub-folder in `raw-footage/`).
2. Ask only what is missing: **product** (check `product-library/`), **video objective**, **template** (A Science / B Founder Story / C Product Conversion / D Viral Education — recommend one), platform, CTA, must-say/must-show, offer details.
3. `node scripts/charms-status.mjs new <YYYYMMDD-product-topic> "<title>" <A|B|C|D>` then **copy** footage into `projects/<slug>/footage/` (`cp`, never `mv`). Verify checksums/sizes match. → stage 01.

## Step 1 — Footage audit (02)
`ffprobe` each clip: duration, resolution, fps (VFR?), codec (HEVC?), rotation/HDR, audio channels. Check loudness (`ffmpeg -af ebur128`), silence, clipping, blur/dark clips via snapshots. Normalise working copies to CFR 30 fps SDR when needed (new file, e.g. `footage/norm/`). Write `qc/footage-audit.md` with a table + issues + best usable clips. Check missing brand assets (logo/fonts/colours/product shots) and list them.

## Step 2 — Transcription (03)
Local only. Prefer `npx hyperframes transcribe` (see `/media-use`); if it needs a model download or install, **ask permission first**. Output word-level timestamps to `transcript/transcript.json` + readable `transcript.md`. Language: auto-detect BM/English; mark low-confidence words for the founder to confirm (esp. ingredient/brand names).

## Step 3 — Hook & claims
Pick the **top 3 hook candidates** (timestamp + exact line + why it works) and recommend one. Scan transcript for risky claims → `CLAIM FLAGS` (see CLAUDE.md §6).

## Step 4 — Storyboard (04)
Write `storyboard/storyboard.md`: timestamped table — `time | source clip & in/out | spoken line | on-screen text/caption | visual/GSAP effect | sound | note`. Include: chosen template structure, caption style, effects proposal (kept minimal & on-brand), audio plan, MISSING ASSETS, CLAIM FLAGS, estimated duration. Set stage **04** and **STOP: wait for founder's storyboard approval/edits.**

## Step 5 — Build (05)
After storyboard approval: `npx hyperframes init` inside `projects/<slug>/composition/` (no example), build with HyperFrames + GSAP using brand tokens (CSS vars), cuts from the storyboard, word-timed captions, graphics, logo/placeholder, audio mix (voice −14 LUFS, music ducked). Reuse registry blocks via `/hyperframes-registry` before hand-building. Loop: `lint` → `check --json` → `snapshot` (look at every scene; faces/text inside safe zone).

## Step 6 — Technical QC (`qc/qc-report.md`)
Verify and report with numbers: 1080×1920, 30 fps CFR, H.264/AAC, duration, loudness (≈ −14 LUFS) & true peak ≤ −1 dBTP, A/V sync, caption accuracy vs transcript, text in safe zone, contrast pass, logo untouched/official, no flagged claim left unresolved, no black frames/freezes, founder appearance unaltered, brand tokens only. Fix and re-check until clean; list anything that cannot be fixed.

## Step 7 — Preview (06)
`npx hyperframes render --quality draft -o preview/<slug>_preview_v<N>.mp4` (+ `preview --background` link for Studio). Send the founder: preview path/link, QC summary, open questions. Set stage **06**.
**STOP. Ask exactly:** "Preview ready. Balas *lulus / approved* untuk render final, atau bagi komen untuk revisi."

## Step 8 — Revisions (07) / Approval (08)
- Comments → stage **07**, apply edits, repeat Steps 5–7 (new preview version).
- Only an explicit approval of the **preview** counts. Record it: `node scripts/charms-status.mjs set <slug> 08 "<founder's exact words>"`.

## Step 9 — Final render (09) — only after stage 08
`npx hyperframes render --quality delivery -o ../../exports/CHARMS_<template>_<product>_<YYYYMMDD>_v<N>.mp4`, then `ffprobe` verify spec + look at decoded frames, `node scripts/charms-status.mjs set <slug> 09`. Keep originals, composition, transcript, assets in the project. Report path, size, duration. Do not publish/post anywhere unless the founder asks.
