#!/usr/bin/env python3
"""Builds the BB DSP manual site into docs/ (served by GitHub Pages).

    python3 build.py

Words live in content.py; this file holds the page templates, the house-style
colour maths and the small text-free animations shown on each page.
"""
import html, os, re
from content import PLUGINS, KINDS
PLUGINS = sorted (PLUGINS, key=lambda p: p['name'].lower())   # alphabetical everywhere: home grid and previous / next

OUT = os.path.join (os.path.dirname (os.path.abspath (__file__)), "docs")

# --- House colours -----------------------------------------------------------
FRAME, CHARCOAL, CARD, LCD = "#B3B3B3", "#4D4D4D", "#FBFAF6", "#232019"

def rgb (h):  h = h.lstrip ("#"); return [int (h[i:i+2], 16) / 255 for i in (0, 2, 4)]
def hexs (c): return "#" + "".join (f"{round (max (0, min (1, v)) * 255):02X}" for v in c)
def lum (c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = map (f, c); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast (a, b):
    la, lb = sorted ((lum (a), lum (b)), reverse=True); return (la + 0.05) / (lb + 0.05)
def mix (a, b, t): return [x + (y - x) * t for x, y in zip (a, b)]

def readable_on (accent, bg, toward, need=4.5):
    """Nudges an accent towards `toward` until it reads on `bg` (like LookAndFeelTE::onLcd)."""
    a, b, d = rgb (accent), rgb (bg), rgb (toward)
    for i in range (0, 101):
        c = mix (a, d, i / 100)
        if contrast (c, b) >= need: return hexs (c)
    return hexs (d)

def accent_vars (accent):
    a = rgb (accent)
    ink = readable_on (accent, CARD, "#1E1C18")            # accent as text on the cream card
    lcd = readable_on (accent, LCD, "#FFFFFF", 5.0)         # accent as digits in a dark well
    on  = "#1E1C18" if contrast (a, rgb ("#1E1C18")) > contrast (a, rgb (CARD)) else CARD
    soft = hexs (mix (a, rgb (CARD), 0.86))
    return f"--accent:{accent};--accent-ink:{ink};--accent-lcd:{lcd};--accent-on:{on};--accent-soft:{soft};"

# --- Titles keep their lowercase i -------------------------------------------
def title (name, cls="t"):
    """BDRmono has no lowercase, so each 'i' is drawn by CSS (stem, flag, foot, diamond dot)."""
    inner = "".join (LI if ch == "i" else html.escape (ch) for ch in name)
    return f'<span class="{cls}"><span class="sr">{html.escape (name)}</span><span aria-hidden="true">{inner}</span></span>'

# An inline SVG sits on the text baseline, sized in em to one BDRmono cell.
# Measured from the face: advance .678em, cap height .80em, stroke .15em.
LI = ('<svg class="li" viewBox="0 0 68 80"><path d="M3 24h30v41h17v15H1V65h17V39H3z"/>'
      '<path d="M25.5 0l8 8-8 8-8-8z"/></svg>')

def labelise (text):
    """Control names in content.py write plugin names with a lowercase i too."""
    return re.sub (r"\b[A-Zi]*i[A-Zi]*\b", lambda m: title (m.group (0)) if re.search ("[A-Z]", m.group (0)) else m.group (0), text)

# --- The BB DSP mark -----------------------------------------------------------
LOGO = """<svg class="logo" viewBox="280 185 1390 1410" role="img" aria-label="BB DSP">
<g fill="#B3B3B3">
<polygon points="697,472 971,200 1253,476 1156,573 971,397 796,571"/>
<polygon points="697,472 971,200 1253,476 1156,573 971,397 796,571" transform="rotate(90 973 891)"/>
<polygon points="697,472 971,200 1253,476 1156,573 971,397 796,571" transform="rotate(180 973 891)"/>
<polygon points="697,472 971,200 1253,476 1156,573 971,397 796,571" transform="rotate(270 973 891)"/>
</g>
<g fill="#4D4D4D" fill-rule="evenodd">
<path d="M959,493 L657,799 L748,890 L656,985 L958,1290 Z M863,725 L791,799 L862,869 Z M861,913 L790,985 L862,1058 Z"/>
<path d="M959,493 L657,799 L748,890 L656,985 L958,1290 Z M863,725 L791,799 L862,869 Z M861,913 L790,985 L862,1058 Z" transform="translate(1951 0) scale(-1 1)"/>
</g>
<circle class="m m1" cx="674" cy="587" r="42" fill="#E8352A"/>
<line class="m m2" x1="1236" y1="560" x2="1306" y2="628" stroke="#3B80C4" stroke-width="26"/>
<rect class="m m3" x="551" y="832" width="122" height="122" fill="#EB712F" transform="rotate(45 612 893)"/>
<rect class="m m4" x="1279" y="828" width="122" height="122" fill="#62D1B5" transform="rotate(45 1340 889)"/>
<line class="m m5" x1="646" y1="1152" x2="714" y2="1220" stroke="#F4C443" stroke-width="26"/>
<circle class="m m6" cx="1270" cy="1192" r="42" fill="#7DD23F"/>
</svg>"""

def mark (size=18):
    return (f'<svg class="mk" width="{size}" height="{size}" viewBox="0 0 20 20" aria-hidden="true">'
            f'<rect x="5" y="5" width="10" height="10" transform="rotate(45 10 10)" fill="var(--accent)"/></svg>')

# --- Text-free animations, one per plugin --------------------------------------
# Each shows what the effect does, through shape, size, position and the accent.
A, G, C = "var(--accent)", FRAME, CHARCOAL
def svg (body): return f'<svg class="motion" viewBox="0 0 240 240" aria-hidden="true">{body}</svg>'

MOTIONS = {
"pipe": svg (f"""
<line x1="20" y1="120" x2="220" y2="120" stroke="{G}" stroke-width="4"/>
<rect x="60" y="100" width="40" height="40" fill="none" stroke="{G}" stroke-width="3"/>
<rect x="140" y="100" width="40" height="40" fill="none" stroke="{G}" stroke-width="3" transform="rotate(45 160 120)"/>
<g><rect x="-10" y="-10" width="20" height="20" fill="{C}"><animateTransform attributeName="transform" type="rotate" values="0;0;45;45;90" keyTimes="0;.62;.68;.95;1" dur="4s" repeatCount="indefinite"/></rect>
<rect x="-10" y="-10" width="20" height="20" fill="var(--accent)" opacity="0">
<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.25;.32;.75;1" dur="4s" repeatCount="indefinite"/>
<animateTransform attributeName="transform" type="rotate" values="0;0;45;45;90" keyTimes="0;.62;.68;.95;1" dur="4s" repeatCount="indefinite"/></rect>
<animateTransform attributeName="transform" type="translate" values="20 120;220 120" dur="4s" repeatCount="indefinite"/></g>"""),
"prism": svg (f"""
<g opacity=".9">{''.join (f'''<g><rect x="-22" y="-22" width="44" height="44" transform="rotate(45)" fill="{col}"/>
<animateTransform attributeName="transform" type="translate" values="120 120;{x} {y};{x} {y};120 120" keyTimes="0;.35;.7;1" dur="5s" repeatCount="indefinite"/></g>'''
 for col, x, y in (("#E8352A", 60, 150), ("#F4C443", 120, 80), ("#3B80C4", 180, 150)))}</g>
<rect x="98" y="98" width="44" height="44" transform="rotate(45 120 120)" fill="{C}">
<animate attributeName="opacity" values="1;0;0;1" keyTimes="0;.3;.75;1" dur="5s" repeatCount="indefinite"/></rect>"""),
"borealis": svg ("".join (
    f'<rect x="{18 + i * 26}" y="40" width="14" height="160" fill="{col}" opacity=".15">'
    f'<animate attributeName="opacity" values=".12;.9;.12" dur="{2.2 + (i * 7 % 5) * .55}s" begin="{i * .37}s" repeatCount="indefinite"/></rect>'
    for i, col in enumerate (("#D9342B", "#EC6A2C", "#F2A93B", "#E8D44A", "#6CC24A", "#3BB3A0", "#3B80C4", "#5F5069")))),
"quiver": svg (f"""
<line x1="30" y1="110" x2="210" y2="110" stroke="{G}" stroke-width="3" stroke-dasharray="8 8"/>
<rect x="80" y="110" width="80" height="90" fill="{C}"/>
<rect x="80" y="60" width="80" height="50" fill="var(--accent)" style="transform-origin:120px 110px;animation:jelly 0.5s ease-in-out infinite alternate"/>"""),
"reverie": svg (f"""
<rect x="70" y="70" width="100" height="100" fill="none" stroke="{G}" stroke-width="3"/>
<rect x="70" y="70" width="100" height="100" fill="var(--accent)" style="transform-origin:120px 120px;animation:spin 6s linear infinite">
<animate attributeName="rx" values="0;50;0" dur="6s" repeatCount="indefinite"/></rect>"""),
"blip": svg (f"""
{''.join (f"""<g transform="rotate({i*15} 120 120)"><rect x="118" y="10" width="4" height="14" fill="{G}"><animateTransform attributeName="transform" type="rotate" values="0 120 17;0 120 17;90 120 17;90 120 17" keyTimes="0;{i/24*.5:.3f};{i/24*.5+.25:.3f};1" dur="4s" repeatCount="indefinite"/></rect></g>""" for i in range (24))}
{''.join (f"""<circle cx="{120 + r*__import__("math").sin (k*__import__("math").pi/8):.1f}" cy="{120 - r*__import__("math").cos (k*__import__("math").pi/8):.1f}" r="4" fill="{C}"/><circle cx="{120 + r*__import__("math").sin (k*__import__("math").pi/8):.1f}" cy="{120 - r*__import__("math").cos (k*__import__("math").pi/8):.1f}" r="4" fill="var(--accent)" opacity="0"><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.05;.2;1" dur="{d}s" begin="{k*d/16:.2f}s" repeatCount="indefinite"/></circle>""" for r, d in ((78, 4), (56, 3)) for k in range (16))}
<polygon fill="var(--accent)" points="120,96 144,120 120,144 96,120"><animate attributeName="points" values="120,96 144,120 120,144 96,120;120,96 144,120 120,144 96,120;98,120 138,98 138,142 138,120;98,120 138,98 138,142 138,120;120,96 144,120 120,144 96,120" keyTimes="0;.4;.5;.9;1" dur="4s" repeatCount="indefinite"/></polygon>"""),
"ionise": svg (f"""
<rect x="70" y="70" width="100" height="100" fill="none" stroke="{G}" stroke-width="3" transform="rotate(45 120 120)"/>
<rect x="85" y="85" width="70" height="70" fill="{C}" transform="rotate(45 120 120)"/>
<rect x="85" y="85" width="70" height="70" fill="var(--accent)" opacity="0" transform="rotate(45 120 120)">
<animate attributeName="opacity" values="0;1;1;0;1;0;0" keyTimes="0;.08;.3;.34;.4;.46;1" dur="1.6s" calcMode="discrete" repeatCount="indefinite"/></rect>"""),
"ripple": svg (f"""
<g style="animation:bob 3.2s ease-in-out infinite"><rect x="90" y="78" width="60" height="60" fill="var(--accent)"/>
<rect x="90" y="122" width="60" height="16" fill="{G}"/></g>
{''.join (f'<circle cx="{x}" cy="132" r="3" fill="{C}"><animate attributeName="cy" values="132;{126 if i%2 else 138};132" dur="2.4s" begin="{i*.15}s" repeatCount="indefinite"/></circle>' for i, x in enumerate (range (16, 236, 14)))}"""),
"inhale": svg (f"""
<rect x="60" y="60" width="120" height="120" fill="var(--accent)" style="transform-origin:120px 120px;animation:breathe 3s ease-in infinite">
<animate attributeName="rx" values="60;60;0;0" keyTimes="0;.1;.85;1" dur="3s" repeatCount="indefinite"/></rect>
<rect x="95" y="95" width="50" height="50" fill="{C}" style="transform-origin:120px 120px;animation:punch 3s infinite"/>"""),
"interlude": svg (f"""
<line x1="20" y1="170" x2="220" y2="170" stroke="{G}" stroke-width="3"/>
<rect x="30" y="110" width="70" height="60" fill="{C}" style="animation:phrase 4s infinite"/>
<rect x="140" y="110" width="70" height="60" fill="{C}" style="animation:phrase 4s 2s infinite"/>
<circle cx="120" cy="120" r="40" fill="var(--accent)" style="transform-origin:120px 140px;animation:gap 4s infinite"/>"""),
"twirl": svg (f"""
<rect x="40" y="100" width="40" height="40" fill="none" stroke="{G}" stroke-width="3"/>
<g style="animation:sway 2.6s ease-in-out infinite alternate"><rect x="130" y="95" width="50" height="50" fill="var(--accent)" style="transform-origin:155px 120px;animation:spin 2.6s linear infinite"/></g>"""),
"hiraeth": svg (f"""
<g style="transform-origin:120px 120px;animation:breathe 5s ease-out infinite"><rect x="70" y="70" width="100" height="100" fill="none" stroke="{G}" stroke-width="3" transform="rotate(45 120 120)"/></g>
<rect x="90" y="90" width="60" height="60" fill="var(--accent)" transform="rotate(45 120 120)">
<animate attributeName="opacity" values=".2;1;1;.2" keyTimes="0;.4;.7;1" dur="5s" repeatCount="indefinite"/></rect>
{''.join (f'<rect x="{117 + 70*dx}" y="{117 + 70*dy}" width="6" height="6" fill="var(--accent)"><animate attributeName="opacity" values="0;0;1;0" keyTimes="0;.6;.8;1" dur="5s" repeatCount="indefinite"/></rect>' for dx, dy in ((1,0),(-1,0),(0,1),(0,-1),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)))}"""),
"info": svg (f"""
{''.join (f'<rect x="117" y="22" width="6" height="14" fill="{G}" transform="rotate({i*30} 120 120)"/>' for i in range (12))}
<g style="transform-origin:120px 120px"><animateTransform attributeName="transform" type="rotate" values="-4 120 120;4 120 120;-4 120 120" dur="6s" repeatCount="indefinite"/>
<polygon fill="{C}" points="{' '.join (f'{120 + r*__import__("math").sin (i*__import__("math").pi/6):.1f},{120 - r*__import__("math").cos (i*__import__("math").pi/6):.1f}' for i, r in enumerate ((70,22,22,22,62,22,22,58,22,22,22,22)))}">
<animate attributeName="points" dur="6s" repeatCount="indefinite" values="{';'.join (' '.join (f'{120 + r*__import__("math").sin (i*__import__("math").pi/6):.1f},{120 - r*__import__("math").cos (i*__import__("math").pi/6):.1f}' for i, r in enumerate (rs)) for rs in ((70,22,22,22,62,22,22,58,22,22,22,22),(22,22,66,22,22,60,22,22,22,62,22,22),(70,22,22,22,62,22,22,58,22,22,22,22)))}"/></polygon></g>
<rect x="112" y="40" width="16" height="16" transform="rotate(45 120 48)" fill="var(--accent)"><animate attributeName="opacity" values="1;0;1" dur="6s" calcMode="discrete" repeatCount="indefinite"/></rect>"""),
"relic": svg (f"""
{''.join (f"""<rect x="{30 + c*24}" y="{66 + r*24}" width="16" height="16" fill="{C}" style="transform-origin:{38 + c*24}px {74 + r*24}px;transform-box:view-box">
<animateTransform attributeName="transform" type="rotate" values="0;0;45;45;45" keyTimes="0;{k:.2f};{k+.08:.2f};.97;1" dur="9s" repeatCount="indefinite"/>
<animate attributeName="width" values="16;16;11;4;0;16" keyTimes="0;{k:.2f};{k+.08:.2f};{k+.2:.2f};{k+.28:.2f};1" dur="9s" repeatCount="indefinite"/>
<animate attributeName="height" values="16;16;11;4;0;16" keyTimes="0;{k:.2f};{k+.08:.2f};{k+.2:.2f};{k+.28:.2f};1" dur="9s" repeatCount="indefinite"/></rect>"""
 for r in range (5) for c in range (8) for k in [((c*7 + r*13) % 17) / 17 * .6 + .02])}
<rect x="24" y="60" width="4" height="124" fill="var(--accent)"><animate attributeName="x" values="24;212" dur="1.5s" repeatCount="indefinite"/></rect>"""),
"flicker": svg (f"""
<line x1="30" y1="160" x2="210" y2="160" stroke="{G}" stroke-width="3"/>
{''.join (f'<rect x="{x}" y="174" width="8" height="8" fill="{G}" transform="rotate(45 {x+4} 178)"/>' for x in range (36, 210, 22))}
<rect x="-20" y="-20" width="40" height="40" fill="var(--accent)">
<animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="3.2s" repeatCount="indefinite"
 values="50 130;72 130;94 130;116 130;116 130;116 130;116 130;116 130;138 130;160 130;182 130;182 130" keyTimes="0;.1;.2;.3;.4;.48;.56;.64;.72;.82;.9;1"/>
<animate attributeName="height" calcMode="discrete" dur="3.2s" repeatCount="indefinite" values="40;40;40;40;30;20;12;40;40;40;40;40" keyTimes="0;.1;.2;.3;.4;.48;.56;.64;.72;.82;.9;1"/></rect>"""),
"wabi": svg (f"""
<line x1="40" y1="196" x2="200" y2="196" stroke="{G}" stroke-width="3"/>
<ellipse cx="120" cy="128" rx="62" ry="58" fill="{C}"><animate attributeName="ry" values="58;58;52;58" keyTimes="0;.3;.8;1" dur="8s" repeatCount="indefinite"/></ellipse>
<path d="M92 84 L110 112 L102 136 L124 158 L120 184" fill="none" stroke="var(--accent)" stroke-width="5" stroke-dasharray="120" stroke-dashoffset="120">
<animate attributeName="stroke-dashoffset" values="120;120;0;0;120" keyTimes="0;.35;.55;.9;1" dur="8s" repeatCount="indefinite"/></path>
<path d="M150 92 L138 118 L156 140" fill="none" stroke="var(--accent)" stroke-width="5" stroke-dasharray="60" stroke-dashoffset="60">
<animate attributeName="stroke-dashoffset" values="60;60;0;0;60" keyTimes="0;.55;.7;.9;1" dur="8s" repeatCount="indefinite"/></path>"""),
"silk": svg (f"""
<polygon fill="var(--accent)" points="70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170">
<animate attributeName="points" dur="4s" repeatCount="indefinite" keyTimes="0;.15;.6;1"
 values="70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170;70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170;70,70 100,70 110,58 120,70 170,70 170,140 182,150 170,160 170,170 132,170 124,182 116,170 70,170;70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170"/></polygon>
<polygon fill="{C}" points="70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170">
<animate attributeName="points" dur="4s" repeatCount="indefinite" keyTimes="0;.15;.6;1"
 values="70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170;70,70 100,70 110,58 120,70 170,70 170,140 182,150 170,160 170,170 132,170 124,182 116,170 70,170;70,70 100,70 110,58 120,70 170,70 170,140 182,150 170,160 170,170 132,170 124,182 116,170 70,170;70,70 100,70 110,26 120,70 170,70 170,140 214,150 170,160 170,170 132,170 124,214 116,170 70,170"/></polygon>"""),
"wilt": svg (f"""
<line x1="40" y1="206" x2="200" y2="206" stroke="{G}" stroke-width="3"/>
<g><animateTransform attributeName="transform" type="rotate" values="0 120 206;0 120 206;-38 120 206;0 120 206" keyTimes="0;.35;.85;1" dur="6s" repeatCount="indefinite"/>
<line x1="120" y1="206" x2="120" y2="96" stroke="{C}" stroke-width="5"/>
{''.join (f'<rect x="112" y="64" width="16" height="30" fill="var(--accent)" transform="rotate({a} 120 92)"><animate attributeName="height" values="6;30;30;18;6" keyTimes="0;.2;.6;.85;1" dur="6s" repeatCount="indefinite"/></rect>' for a in (0, 60, 120, 180, 240, 300))}
<rect x="112" y="84" width="16" height="16" fill="{C}" transform="rotate(45 120 92)"/></g>
{''.join (f'<rect x="-5" y="-5" width="10" height="10" fill="var(--accent)" opacity="0"><animate attributeName="opacity" values="0;0;1;0" keyTimes="0;.6;.65;1" dur="6s" begin="{b}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="{x} 70;{x} 70;{x+40} 200" keyTimes="0;.6;1" dur="6s" begin="{b}s" repeatCount="indefinite"/></rect>' for x, b in ((80, 0), (95, .4), (70, .8)))}"""),
"mirage": svg (f"""
<line x1="20" y1="180" x2="220" y2="180" stroke="{G}" stroke-width="3"/>
<circle cx="120" cy="120" r="44" fill="var(--accent)"><animate attributeName="opacity" values=".35;.35;1;1;.35" keyTimes="0;.25;.55;.9;1" dur="6s" repeatCount="indefinite"/>
<animateTransform attributeName="transform" type="scale" additive="sum" values="1 1;1 1;1.06 .9;.95 1.08;1.06 .92;1 1" keyTimes="0;.3;.5;.65;.8;1" dur="6s" repeatCount="indefinite"/></circle>
{''.join (f'<path d="M30 {y} Q75 {y-6} 120 {y} T210 {y}" fill="none" stroke="{C}" stroke-width="3"><animate attributeName="d" values="M30 {y} Q75 {y} 120 {y} T210 {y};M30 {y} Q75 {y} 120 {y} T210 {y};M30 {y} Q75 {y-9} 120 {y} T210 {y};M30 {y} Q75 {y+9} 120 {y} T210 {y};M30 {y} Q75 {y} 120 {y} T210 {y}" keyTimes="0;.3;.55;.8;1" dur="{1.5+i*.4}s" repeatCount="indefinite"/></path>' for i, y in enumerate ((196, 212)))}"""),
"cinder": svg (f"""
<line x1="20" y1="200" x2="220" y2="200" stroke="{G}" stroke-width="3"/>
<circle cx="120" cy="140" r="40" fill="{C}"><animate attributeName="r" values="34;42;40;36;34" keyTimes="0;.06;.4;.8;1" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="120" cy="140" r="40" fill="var(--accent)" opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.06;.4;.8;1" dur="4s" repeatCount="indefinite"/><animate attributeName="r" values="34;42;40;36;34" keyTimes="0;.06;.4;.8;1" dur="4s" repeatCount="indefinite"/></circle>
{''.join (f'<rect x="-4" y="-4" width="8" height="8" fill="var(--accent)" transform="rotate(45)" opacity="0"><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.03;.25;1" dur="4s" repeatCount="indefinite"/><animateMotion dur="4s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.25;1" path="M120 120 L{x} {y}"/></rect>' for x, y in ((60, 50), (120, 30), (180, 50), (200, 100), (40, 100)))}
{''.join (f'<rect x="{x}" y="194" width="6" height="6" fill="{C}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.6;.75;.95;1" dur="4s" repeatCount="indefinite"/></rect>' for x in range (84, 160, 12))}"""),
}

# --- Page shell ------------------------------------------------------------------
def nav (active):
    items = [("index.html", "PLUG-INS", "home"), ("getting-started.html", "GETTING STARTED", "start")]
    links = "".join (f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{title (t)}</a>' for h, t, k in items)
    return f"""<header class="top"><div class="wrap top-in">
<a class="brand" href="index.html">{LOGO}<span><b>BB DSP</b><small>DIGITAL SONIC PLAYGROUND</small></span></a>
<nav>{links}</nav></div></header>"""

def asset_version (name):
    """Short content hash, so browsers (phones especially) fetch a changed file instead of a cached one."""
    import hashlib
    with open (os.path.join (OUT, "assets", name), "rb") as f: return hashlib.sha1 (f.read()).hexdigest()[:8]

def page (fname, title_text, body, active="", style="", desc=""):
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape (title_text)}</title>
<meta name="description" content="{html.escape (desc)}">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v={asset_version ("site.css")}">
</head><body style="{style}">
{nav (active)}
<main>{body}</main>
<footer class="foot"><div class="wrap">{mark (14)}<span>BB DSP · Digital Sonic Playground</span><span class="sp"></span><span>AU · VST3 · Standalone · macOS</span></div></footer>
<script src="assets/site.js?v={asset_version ("site.js")}"></script>
</body></html>"""
    # Images get a content hash too, so a re-rendered screenshot never shows from the browser cache.
    def stamp (m):
        import hashlib
        with open (os.path.join (OUT, m.group (1)), "rb") as im: return f'src="{m.group (1)}?v={hashlib.sha1 (im.read()).hexdigest()[:8]}"'
    doc = re.sub (r'src="(img/[^"?]+)"', stamp, doc)
    with open (os.path.join (OUT, fname), "w") as f: f.write (doc)

def lcd (value, wide=False):
    return f'<span class="lcd{" w" if wide else ""}">{html.escape (value)}</span>'

# --- Home ----------------------------------------------------------------------
def build_home():
    cards = []
    for p in PLUGINS:
        img = p["images"][0][0]
        cards.append (f"""<a class="pcard" href="{p['slug']}.html" data-kind="{p['kind']}" style="{accent_vars (p['accent'])}">
<div class="pcard-h">{mark()}{title (p['name'])}<span class="chip">{KINDS[p['kind']]}</span></div>
<div class="pcard-img{' dark' if p.get('dark') else ''}"><img src="img/{p['slug']}/{img}" alt="{html.escape (p['name'])} interface" loading="lazy"></div>
<p class="what">{html.escape (p['what'])}</p>
<p>{html.escape (p['tagline'])}</p></a>""")
    kinds = [("all", "ALL")] + [(k, v) for k, v in KINDS.items()]
    seg = "".join (f'<button type="button" data-filter="{k}"{" class=\"on\"" if k == "all" else ""}>{v}</button>' for k, v in kinds)
    body = f"""
<section class="hero wrap">
<div class="hero-txt">
<p class="eyebrow">{mark()}<span>USER MANUALS</span></p>
<h1>Sound you can <em>see</em>.</h1>
<p class="lede">BB DSP makes audio and MIDI plug-ins for macOS. Every one is built around a single moving shape that shows what is happening to your sound right now. These pages explain what each control does, how to set each plug-in up in your DAW, and a few ways to get started.</p>
<p class="cta"><a class="btn" href="#plugins">BROWSE THE PLUG-INS</a><a class="btn ghost" href="getting-started.html">GETTING STARTED</a></p>
</div>
<div class="hero-logo">{LOGO}</div>
</section>
<section class="wrap" id="plugins">
<div class="bar"><h2 class="sec">{mark()}<span>{"PLUG-INS"}</span><span class="count">{len (PLUGINS):02d}</span></h2>
<div class="seg" role="group" aria-label="Filter by type">{seg}</div></div>
<div class="grid">{''.join (cards)}</div>
</section>"""
    page ("index.html", "BB DSP Manuals", body, "home",
          desc="User manuals for BB DSP audio and MIDI plug-ins.")

# --- Getting started -------------------------------------------------------------
def build_start():
    st = accent_vars ("#F26419")
    rows = [
        ("KNOB", "drag", "Drag up or down to turn. The flip counter beside it shows the value."),
        ("COUNTER", "click", "Click the digits to type an exact value, then press Return."),
        ("DROPDOWN", "click", "Click the dark box to pick from a list."),
        ("SWITCH", "click", "Segmented switches light the chosen option in the plug-in's colour."),
        ("ON", "click", "Turns the plug-in or card on. Off passes the sound through untouched."),
        ("MIN", "click", "Folds a card down to just its animation."),
        ("PRESET", "click", "Header menu of factory sounds (on plug-ins that have them)."),
        ("OPTIONS / DETAILS", "click", "Opens the set-and-forget settings (BLiP calls it DETAILS)."),
        ("SYNC KEY", "click", "On a rate or time knob: switches the knob between a free value and note values locked to the host (down to 1/128). Switching back returns to the value you left."),
        ("WINDOW SIZE", "drag", "Drag the grip in the bottom-right corner to size the window from 70% to 150%; click it for a menu of sizes and Fit to screen. Each plug-in remembers its size and never opens bigger than your screen."),
    ]
    tbl = "".join (f'<div class="row"><div class="rn">{title (n)}</div><div class="rv">{lcd (v.upper())}</div><div class="rd">{html.escape (d)}</div></div>' for n, v, d in rows)
    modrows = [
        ("MOD", "click", "The header button: opens the MOD section along the bottom of the plug-in."),
        ("MACRO 1-4", "knob", "Four plain knobs (automatable). Each can move any number of other knobs. LFO, ENV and EUCLID can move a macro too; a macro can't move a macro."),
        ("LFO", "source", "SINE, TRIANGLE, SAW, SQUARE or RANDOM. RATE in Hz, or with its SYNC key on, 4 bars to 1/128. EVOLVE: every cycle a fresh variation of the shape (half to full depth, leaning earlier or later), always made from the shape itself so it never wanders off."),
        ("ENV", "source", "A shape you draw by dragging across it, played over a LENGTH of 1/128 to 4 bars. TRIGGER: AUTO (loops by itself, locked to the beat), INPUT (each new note in the sound; on instruments, each new note played) or EUCLID (each hit)."),
        ("EUCLID", "source", "A rhythm of HITS spread evenly over STEPS, turned by ROTATE, at 1/4 to 1/128. Shown as a circle: hits joined into a shape, a hand on the step now."),
        ("DRAG", "drag", "Drag a source's name onto any knob to make it move that knob. It starts at a quarter of the knob's travel."),
        ("LIST", "click", "Click a source to see its settings and every knob it moves: drag an amount bar left or right (double-click for zero), or X to remove it."),
        ("RINGS", "-", "Inside each dial: the range each source moves it (the source you're looking at in the plug-in's colour) and a small diamond where the knob really is right now."),
    ]
    modtbl = "".join (f'<div class="row"><div class="rn">{title (n)}</div><div class="rv">{lcd (v.upper()) if v != "-" else ""}</div><div class="rd">{html.escape (d)}</div></div>' for n, v, d in modrows)
    places = [
        ("AUDIO FX", "Insert in an Audio FX slot on any audio or instrument track.", "QUiVER, REVERiE, iONiSE, RiPPLE, iNHALE, iNTERLUDE, TWiRL, HiRAETH, iNFO, RELiC, SiLK, WiLT, MiRAGE, CiNDER"),
        ("INSTRUMENT", "Load as the track's software instrument.", "BOREALiS, WABi-SABi"),
        ("MIDI FX", "Insert in the MIDI FX slot above the instrument. Its CC output reaches the instrument on the same track only.", "PiPELiNE"),
        ("MIDI-CONTROLLED FX", "In Logic, load in a Software Instrument track's INSTRUMENT slot under AU MIDI-controlled Effects, then pick the audio source in the plug-in header's Side Chain menu.", "PRiSM, BLiP and FLiCKER (both on audio tracks: pick a MIDI track in Side Chain for BLiP's pads or FLiCKER's mod wheel)"),
    ]
    pl = "".join (f'<div class="place"><h3>{title (k)}</h3><p>{html.escape (t)}</p><p class="who">{labelise (html.escape (w))}</p></div>' for k, t, w in places)
    body = f"""
<section class="wrap doc">
<p class="eyebrow">{mark()}<span>GETTING STARTED</span></p>
<h1 class="ph">Set up once, then play.</h1>
<p class="lede">Every BB DSP plug-in shares the same controls, the same colours and the same layout, so once you know one, you know them all.</p>

<h2 class="sec">{mark()}<span>INSTALLING</span></h2>
<div class="card"><p>Each plug-in comes as an <b>AU</b> component, a <b>VST3</b> and a <b>Standalone</b> app. Copy them to:</p>
<div class="paths"><div>{lcd ("AU", True)}<code>~/Library/Audio/Plug-Ins/Components/</code></div>
<div>{lcd ("VST3", True)}<code>~/Library/Audio/Plug-Ins/VST3/</code></div>
<div>{lcd ("APP", True)}<code>/Applications/</code></div></div>
<p>Then restart your DAW so it rescans. In Logic Pro, new plug-ins appear under <b>Audio Units → BB DSP</b>. If one is missing, open the Plug-in Manager and choose <b>Reset &amp; Rescan Selection</b>.</p></div>

<h2 class="sec">{mark()}<span>WHERE EACH ONE GOES</span></h2>
<div class="places">{pl}</div>

<h2 class="sec">{mark()}<span>THE CONTROLS</span></h2>
<div class="card table">{tbl}</div>

<h2 class="sec" id="mod">{mark()}<span>MOD: MOVE ANY KNOB</span></h2>
<div class="card"><p>Every BB DSP plug-in (apart from iNFO) has the same <b>MOD</b> section: four macros, an LFO, a drawn envelope and a euclidean rhythm, each of which can move any knob. The knobs themselves never move, so host automation still works, and taking a knob off a source's list puts it straight back. The MOD button only shows or hides the section: whatever is set up keeps running. Assignments and the drawn shape are saved with your session; factory presets start with nothing modulated.</p></div>
<figure class="main-shot"><div class="shot"><img src="img/mod/mod.webp" alt="The MOD section under CiNDER's three cards, with the LFO shown and the knob it moves listed" loading="lazy"></div><figcaption>The MOD section along the bottom of CiNDER: the seven sources, the LFO's settings and wave, and the knob it moves.</figcaption></figure>
<div class="gallery">
<figure><div class="shot"><img src="img/mod/mod_macro.webp" alt="The four macro knobs" loading="lazy"></div><figcaption>MACRO 1-4: plain knobs you (or the host, or the mod wheel on FLiCKER) turn by hand.</figcaption></figure>
<figure><div class="shot"><img src="img/mod/mod_env_drawn.webp" alt="A drawn envelope shape" loading="lazy"></div><figcaption>ENV: drag across it to draw a shape, played over LENGTH on its own, on each new note, or on each EUCLID hit.</figcaption></figure>
<figure><div class="shot"><img src="img/mod/mod_euclid.webp" alt="A euclidean rhythm circle" loading="lazy"></div><figcaption>EUCLID: STEPS round the circle, HITS spread evenly as diamonds, ROTATE turns the pattern.</figcaption></figure>
</div>
<div class="card table">{modtbl}</div>

<h2 class="sec">{mark()}<span>READING THE COLOURS</span></h2>
<div class="card colours">
<div><span class="sw" style="background:{FRAME}"></span><p><b>Frame grey</b> is structure: tracks, guides, outlines and thresholds.</p></div>
<div><span class="sw" style="background:{CHARCOAL}"></span><p><b>Charcoal</b> is a shape at rest: nothing is happening to the sound.</p></div>
<div><span class="sw" style="background:var(--accent)"></span><p><b>The plug-in's own colour</b> means active right now. If you see it move, the effect is working.</p></div>
<div><span class="sw" style="background:{LCD}"></span><p><b>Dark wells</b> hold values: counters and dropdowns.</p></div>
</div>

<h2 class="sec">{mark()}<span>TEMPO AND TIMING</span></h2>
<div class="card"><p>Anything rhythmic (sync rates, bar-length loops, sequencers) locks to the host's tempo <i>and</i> its position in the bar, so it lands in the same place every time you press play. Plug-ins that need to look ahead (iNTERLUDE, HiRAETH, SiLK, WiLT, MiRAGE) report their latency so your DAW lines everything up. iNHALE is the one exception: it delays by whole bars, and tells you how far to move your region.</p></div>

<h2 class="sec">{mark()}<span>SAFE OUTPUT</span></h2>
<div class="card"><p>Every audio plug-in ends with the same safety stage. A broken sample (a NaN or infinity from another plug-in) is turned into silence on the way in and on the way out, so one bad sample can never silence the plug-in or reach your speakers. A peak limiter holds the output just under 0 dBFS (-0.2 dB); below that it does nothing at all. iNFO only listens, so it guards without limiting.</p></div>
</section>"""
    page ("getting-started.html", "Getting Started · BB DSP Manuals", body, "start", st,
          "How to install BB DSP plug-ins and use their shared controls.")

MOD_HOW = f'<div class="how"><h3>{mark (12)}MOD</h3><p>Press <b>MOD</b> in the header for the shared MOD section: drag a macro, the LFO, a drawn ENV or a EUCLID rhythm onto any knob to move it. <a href="getting-started.html#mod">How MOD works</a>.</p></div>'

# --- A plugin's manual -------------------------------------------------------------
def build_plugin (p, prev, nxt):
    st = accent_vars (p["accent"])
    if p.get ("spectrum"):
        st += "--accent-grad:linear-gradient(90deg,#D9342B,#F2A93B,#6CC24A,#3B80C4,#5F5069);"
    toc = [("overview", "OVERVIEW"), ("quick", "QUICK START"), ("how", "HOW IT WORKS"), ("controls", "CONTROLS"), ("tips", "TIPS"), ("specs", "SPECS")]
    toc_html = "".join (f'<a href="#{i}">{title (t)}</a>' for i, t in toc)
    groups = []
    for gname, rows in p["groups"]:
        r = []
        for n, rng, dflt, d in rows:
            well = f'<div class="rv">{lcd (dflt)}</div>' if dflt not in ("-", "") else '<div class="rv"></div>'
            rng_html = f'<span class="rng">{html.escape (rng)}</span>' if rng not in ("-", "") else ""
            r.append (f'<div class="row"><div class="rn">{labelise (html.escape (n))}{rng_html}</div>{well}<div class="rd">{html.escape (d)}</div></div>')
        groups.append (f'<h3 class="grp">{labelise (html.escape (gname))}</h3><div class="card table">{"".join (r)}</div>')
    imgs = p["images"]
    gallery = "".join (f'<figure><div class="shot{" dark" if p.get("dark") else ""}"><img src="img/{p["slug"]}/{f}" alt="{html.escape (c)}" loading="lazy"></div><figcaption>{html.escape (c)}</figcaption></figure>' for f, c in imgs[1:])
    quick = "".join (f'<li><span class="n">{i:02d}</span><span>{labelise (html.escape (s))}</span></li>' for i, s in enumerate (p["quick"], 1))
    how = "".join (f'<div class="how"><h3>{mark (12)}{html.escape (h)}</h3><p>{labelise (html.escape (t))}</p></div>' for h, t in p["how"])
    tips = "".join (f'<li>{labelise (html.escape (t))}</li>' for t in p["tips"])
    specs = "".join (f'<div><dt>{html.escape (k.upper())}</dt><dd>{html.escape (v)}</dd></div>' for k, v in p["specs"])
    body = f"""
<section class="phero wrap">
<div class="phero-txt">
<p class="eyebrow">{mark()}<span>{KINDS[p['kind']]} · {html.escape (p['what'])}</span></p>
<h1 class="pname{' grad' if p.get('spectrum') else ''}">{title (p['name'])}</h1>
<p class="lede">{html.escape (p['tagline'])}</p>
<p class="chips"><span class="chip">AU</span><span class="chip">VST3</span><span class="chip">STANDALONE</span></p>
</div>
<div class="phero-motion">{MOTIONS[p['motion']]}</div>
</section>
<section class="wrap"><figure class="main-shot"><div class="shot{' dark' if p.get('dark') else ''}"><img src="img/{p['slug']}/{imgs[0][0]}" alt="{html.escape (imgs[0][1])}"></div><figcaption>{html.escape (imgs[0][1])}</figcaption></figure></section>
<div class="wrap layout">
<aside class="toc"><div>{toc_html}</div></aside>
<article class="doc">
<h2 class="sec" id="overview">{mark()}<span>OVERVIEW</span></h2>
<div class="prose">{''.join (f'<p>{labelise (html.escape (x))}</p>' for x in p['intro'])}</div>
{f'<div class="gallery">{gallery}</div>' if gallery else ''}
<h2 class="sec" id="quick">{mark()}<span>QUICK START</span></h2>
<ol class="steps">{quick}</ol>
<h2 class="sec" id="how">{mark()}<span>HOW IT WORKS</span></h2>
<div class="hows">{how}{MOD_HOW if p['slug'] != "info" else ""}</div>
<h2 class="sec" id="controls">{mark()}<span>CONTROLS</span></h2>
<p class="hint">Values in the dark wells are the defaults.</p>
{''.join (groups)}
<h2 class="sec" id="tips">{mark()}<span>TIPS</span></h2>
<ul class="tips">{tips}</ul>
<h2 class="sec" id="specs">{mark()}<span>SPECS</span></h2>
<dl class="specs card">{specs}</dl>
<nav class="pn">
<a href="{prev['slug']}.html" style="{accent_vars (prev['accent'])}"><small>PREVIOUS</small>{title (prev['name'])}</a>
<a href="{nxt['slug']}.html" class="nx" style="{accent_vars (nxt['accent'])}"><small>NEXT</small>{title (nxt['name'])}</a>
</nav>
</article></div>"""
    page (f"{p['slug']}.html", f"{p['name']} Manual · BB DSP", body, "", st, p["tagline"])

def main():
    os.makedirs (os.path.join (OUT, "assets"), exist_ok=True)
    with open (os.path.join (OUT, "assets", "mark.svg"), "w") as f:
        f.write ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><rect x="4" y="4" width="12" height="12" transform="rotate(45 10 10)" fill="#4D4D4D"/><rect x="7.5" y="7.5" width="5" height="5" transform="rotate(45 10 10)" fill="#F26419"/></svg>')
    build_home(); build_start()
    for i, p in enumerate (PLUGINS):
        build_plugin (p, PLUGINS[i - 1], PLUGINS[(i + 1) % len (PLUGINS)])
    open (os.path.join (OUT, ".nojekyll"), "w").close()
    print ("built", len (PLUGINS) + 2, "pages into", OUT)

if __name__ == "__main__":
    main()
