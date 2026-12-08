"""Skincare illustrations (SVG). LBL = label colour, set per theme."""
# ---------- skincare illustrations (studio scenes) ----------
BRIGHT_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<radialGradient id="dull" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#C9B3A0"/><stop offset="1" stop-color="#9C8574"/></radialGradient>
<radialGradient id="glo" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFE9D6"/><stop offset=".6" stop-color="#F3C9A6"/><stop offset="1" stop-color="#E2AC84"/></radialGradient>
<radialGradient id="halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="rgba(255,230,160,.75)"/><stop offset="1" stop-color="rgba(255,230,160,0)"/></radialGradient></defs>
<circle cx="640" cy="300" r="230" fill="url(#halo)"/>
<circle cx="210" cy="300" r="165" fill="url(#dull)" stroke="#7E6A5C" stroke-width="5"/>
<g fill="#7E6A5C" opacity=".55"><circle cx="160" cy="250" r="12"/><circle cx="250" cy="230" r="9"/><circle cx="210" cy="340" r="14"/><circle cx="270" cy="320" r="8"/><circle cx="140" cy="350" r="9"/></g>
<circle cx="640" cy="300" r="165" fill="url(#glo)" stroke="#F0CC75" stroke-width="6"/>
<ellipse cx="590" cy="230" rx="55" ry="30" fill="#fff" opacity=".55" transform="rotate(-25 590 230)"/>
<g fill="#FFF1C4"><path d="M760 140l9 24 24 9-24 9-9 24-9-24-24-9 24-9z"/><path d="M800 380l7 18 18 7-18 7-7 18-7-18-18-7 18-7z"/><path d="M520 120l6 15 15 6-15 6-6 15-6-15-15-6 15-6z"/></g>
<path d="M392 300h66" stroke="#F0CC75" stroke-width="10" stroke-linecap="round"/><path d="M450 276l30 24-30 24z" fill="#F0CC75"/>
<path d="M425 210c-14 22-22 34-22 46a22 22 0 0 0 44 0c0-12-8-24-22-46z" fill="rgba(255,250,235,.95)" stroke="#D9A441" stroke-width="4"/>
<g font-family="InterV,Arial" font-weight="800" font-size="38" text-anchor="middle">
<text x="210" y="555" fill="LBL">Kusam</text>
<text x="640" y="555" fill="LBL">Nampak cerah</text></g></svg>"""

ACTIVE_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<radialGradient id="bub" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFF6E4"/><stop offset=".7" stop-color="#F6DDB0"/><stop offset="1" stop-color="#E8BE72"/></radialGradient></defs>
<g stroke="#F0CC75" stroke-width="5" fill="none" opacity=".9"><path d="M300 330 Q430 250 560 330"/></g>
<circle cx="215" cy="330" r="190" fill="url(#bub)" stroke="#F0CC75" stroke-width="6"/>
<circle cx="645" cy="330" r="190" fill="url(#bub)" stroke="#F0CC75" stroke-width="6"/>
<g stroke="#C89A4A" stroke-width="4" fill="none" opacity=".55"><path d="M170 175l22-13 22 13v26l-22 13-22-13z"/><path d="M214 175l22-13 22 13v26l-22 13-22-13z"/><path d="M600 175l22-13 22 13v26l-22 13-22-13z"/><path d="M644 201l22 13v26l-22 13"/></g>
<g font-family="PF,Georgia,serif" font-weight="700" text-anchor="middle" fill="#2A1A0C"><text x="215" y="330" font-size="110">5%</text><text x="645" y="330" font-size="104">2.5%</text></g>
<g font-family="InterV,Arial" font-weight="800" text-anchor="middle" fill="#5A3C18" font-size="30"><text x="215" y="385">Sodium Ascorbyl</text><text x="215" y="422">Phosphate</text><text x="645" y="400">Niacinamide</text></g>
<g font-family="InterV,Arial" font-weight="800" font-size="32" text-anchor="middle">
<text x="215" y="605" fill="#2A1A0C">Derivatif Vitamin C</text>
<text x="645" y="605" fill="#2A1A0C">Vitamin B3</text></g></svg>"""

SHIELD_ART = """<svg viewBox="0 0 860 720" width="860" height="720"><defs>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3CDB0"/><stop offset="1" stop-color="#D9A27E"/></linearGradient>
<linearGradient id="dome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(255,236,180,.55)"/><stop offset="1" stop-color="rgba(240,200,120,.12)"/></linearGradient></defs>
<path d="M90 520 Q430 40 770 520" fill="url(#dome)" stroke="#F0CC75" stroke-width="7"/>
<g fill="#4A3A36" stroke="#2A1A0C" stroke-width="3"><circle cx="120" cy="170" r="26"/><circle cx="300" cy="90" r="22"/><circle cx="640" cy="110" r="24"/><circle cx="790" cy="260" r="22"/><circle cx="70" cy="380" r="20"/></g>
<g stroke="#4A3A36" stroke-width="3" fill="#2A1A0C"><circle cx="120" cy="170" r="4"/><circle cx="300" cy="90" r="3"/><circle cx="640" cy="110" r="4"/></g>
<g stroke="#FFE08A" stroke-width="6" stroke-linecap="round" fill="none"><path d="M160 210l40 40M160 250l40-40" opacity="0"/>
<path d="M150 200 q40 30 60 70"/><path d="M320 120 q20 40 20 80"/><path d="M615 140 q-20 40 -30 80"/><path d="M760 280 q-40 30 -50 90"/></g>
<g fill="#FFF1C4"><path d="M430 250l10 26 26 10-26 10-10 26-10-26-26-10 26-10z"/><path d="M330 380l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/><path d="M540 370l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/></g>
<rect x="60" y="520" width="740" height="130" rx="26" fill="url(#sk)"/>
<path d="M60 565 Q245 545 430 565 T800 565" fill="none" stroke="#C88E6A" stroke-width="4" opacity=".6"/>
<g font-family="InterV,Arial" font-weight="800" font-size="32" text-anchor="middle">
<text x="685" y="60" fill="LBL">Radikal bebas</text>
<text x="430" y="610" fill="#5A3C18" font-size="34">KULIT</text></g></svg>"""


