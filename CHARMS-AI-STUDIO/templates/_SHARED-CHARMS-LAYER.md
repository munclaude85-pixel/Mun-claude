# Shared CHARMS layer — applies to ALL four templates (non-negotiable)
Same brand identity in every video: tokens from `brand-dna/brand-tokens.json` (colour/fonts via CSS vars), official logo only (placeholder if missing), same caption style, same lower-third style, same end-card style, same motion language (ease-out, 0.25–0.5 s), same audio chain (−14 LUFS, music ducked), 1080×1920/30fps, founder appearance untouched, claims only from product-library, preview before final.
Templates differ ONLY in structure, pacing, and which graphics are emphasised.
Common building blocks (build once in HyperFrames/GSAP, reuse): `caption-style`, `lower-third`, `logo-bug`, `hook-title`, `key-point-card`, `ingredient-label`, `cta-end-card`, `claim-disclaimer`.
