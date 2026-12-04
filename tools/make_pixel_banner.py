"""Pixel-art README banner (880x220): bitmap-font name, link button, night city with blinking windows.
Writes assets/banner-px.svg. Pure SVG + SMIL, crisp pixels, gold on black."""
import pathlib, random

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "banner-px.svg"
W, H = 880, 220
GOLD, PALE, DEEP, BRONZE, CREAM, INK = "#e6b422", "#f7d88c", "#b8860b", "#5a420c", "#f7f1e1", "#070604"

# 5x8 bitmap font: row 0 is for accents, rows 1-7 hold the letter
F = {
 "A": ["", ".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
 "Á": ["...#.", ".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
 "B": ["", "####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
 "C": ["", ".####", "#....", "#....", "#....", "#....", "#....", ".####"],
 "D": ["", "####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
 "E": ["", "#####", "#....", "#....", "####.", "#....", "#....", "#####"],
 "F": ["", "#####", "#....", "#....", "####.", "#....", "#....", "#...."],
 "G": ["", ".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
 "H": ["", "#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
 "I": ["", "#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
 "K": ["", "#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
 "L": ["", "#....", "#....", "#....", "#....", "#....", "#....", "#####"],
 "N": ["", "#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
 "O": ["", ".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 "P": ["", "####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
 "R": ["", "####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
 "S": ["", ".####", "#....", "#....", ".###.", "....#", "....#", "####."],
 "T": ["", "#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
 "U": ["", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 "V": ["", "#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
 ".": ["", "", "", "", "", "", "", "..#.."],
 "-": ["", "", "", "", ".###.", "", "", ""],
 "·": ["", "", "", "", "..#..", "", "", ""],
 ">": ["", "", "..#..", "...#.", "#####", "...#.", "..#..", ""],
 " ": ["", "", "", "", "", "", "", ""],
}
ADV = {" ": 4}   # advance in font pixels; letters are 5 wide + 1 gap

def text_w(s, sc):
    return sum(ADV.get(c, 6) for c in s) * sc - sc

def text(s, x0, y0, sc, fill, shadow=None):
    out = []
    for dx, dy, col in ([(sc, sc, shadow)] if shadow else []) + [(0, 0, fill)]:
        x = x0 + dx
        for ch in s:
            for r, row in enumerate(F[ch]):
                c = 0
                while c < len(row):
                    if row[c] != "#":
                        c += 1; continue
                    c2 = c
                    while c2 < len(row) and row[c2] == "#":
                        c2 += 1
                    out.append(f'<rect x="{x + c * sc}" y="{y0 + dy + r * sc}" width="{(c2 - c) * sc}" height="{sc}" fill="{col}"/>')
                    c = c2
            x += ADV.get(ch, 6) * sc
    return out

random.seed(11)
P = []
# sky: flat night with dithered bands toward the horizon
P.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
for i, (y, col) in enumerate([(120, "#0e0b05"), (148, "#151007"), (172, "#1d1609")]):
    P.append(f'<rect x="0" y="{y}" width="{W}" height="{200 - y}" fill="{col}"/>')
    for x in range(0, W, 8):                                  # checker dither on the band edge
        P.append(f'<rect x="{x + (4 if i % 2 else 0)}" y="{y - 4}" width="4" height="4" fill="{col}"/>')
# stars (right half), some twinkle
for _ in range(38):
    x, y = random.randrange(380, W - 12, 4), random.randrange(48, 110, 4)
    if x >= 560 and random.random() < .5: y = random.randrange(12, 48, 4)
    col = random.choice([PALE, CREAM, DEEP])
    tw = random.random() < 0.45
    anim = (f'<animate attributeName="opacity" values="1;.15;1" dur="{random.uniform(1.8, 4.5):.1f}s" '
            f'begin="{random.uniform(0, 3):.1f}s" repeatCount="indefinite"/>') if tw else ""
    P.append(f'<rect x="{x}" y="{y}" width="4" height="4" fill="{col}">{anim}</rect>' if anim else f'<rect x="{x}" y="{y}" width="4" height="4" fill="{col}" opacity=".7"/>')
# crescent moon
for r, row in enumerate(["..lll.", ".ll...", "ll....", "ll....", "ll....", ".ll...", "..lll."]):
    for c, ch in enumerate(row):
        if ch == "l":
            P.append(f'<rect x="{812 + c * 4}" y="{20 + r * 4}" width="4" height="4" fill="{PALE}"/>')

def city(x0, x1, hmin, hmax, body, roof, odds, blink):
    x = x0
    while x < x1:
        w = random.randrange(28, 60, 4); h = random.randrange(hmin, hmax, 4); top = 200 - h
        P.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{body}"/>')
        P.append(f'<rect x="{x}" y="{top}" width="{w}" height="4" fill="{roof}"/>')
        if random.random() < 0.3:
            ax = x + (w // 8) * 4
            P.append(f'<rect x="{ax}" y="{top - 12}" width="4" height="12" fill="{roof}"/>')
            P.append(f'<rect x="{ax}" y="{top - 16}" width="4" height="4" fill="{GOLD}"><animate attributeName="opacity" values="1;.1;1" dur="{random.uniform(1.4, 2.8):.1f}s" repeatCount="indefinite"/></rect>')
        for wy in range(top + 8, 196, 8):
            for wx in range(x + 4, x + w - 4, 8):
                if random.random() < odds:
                    col = random.choice([GOLD, PALE, DEEP, GOLD])
                    if random.random() < blink:
                        d = random.uniform(3, 9)
                        P.append(f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{col}"><animate attributeName="opacity" values="1;1;.08;.08;1" keyTimes="0;.5;.51;.8;1" dur="{d:.1f}s" begin="{random.uniform(0, d):.1f}s" repeatCount="indefinite"/></rect>')
                    else:
                        P.append(f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{col}"/>')
        x += w + random.choice([0, 4, 8])

city(360, W, 48, 112, "#120e06", "#2a2009", 0.18, 0.0)        # far layer, dim
city(420, W, 36, 96, "#1c1609", "#3a2d0e", 0.34, 0.2)          # near layer
# ground line and a pixel floor fading out
P.append(f'<rect x="0" y="200" width="{W}" height="4" fill="{GOLD}"/>')
for i, y in enumerate([208, 216]):
    for x in range(4 + i * 8, W, 16):
        P.append(f'<rect x="{x}" y="{y}" width="4" height="4" fill="{DEEP}" opacity="{.55 - i * .25:.2f}"/>')

# text block
P.append(f'<rect x="40" y="30" width="20" height="4" fill="{PALE}"/>')
P += text("ANDROID · FULL-STACK · DATA · AI AGENTS", 70, 24, 2, PALE)
P += text("SEBASTIÁN", 36, 50, 5, CREAM, shadow=BRONZE)
P += text("VIDAL", 36, 96, 5, GOLD, shadow="#2a2009")
label = "THANATOSPI.GITHUB.IO >"
bw, bx, by = text_w(label, 2) + 28, 36, 160
P.append(f'<rect x="{bx + 4}" y="{by + 4}" width="{bw}" height="28" fill="{BRONZE}"/>')               # pixel drop shadow
P.append(f'<rect x="{bx + 4}" y="{by}" width="{bw - 8}" height="28" fill="{GOLD}"/>')                  # notched corners
P.append(f'<rect x="{bx}" y="{by + 4}" width="{bw}" height="20" fill="{GOLD}"/>')
P += text(label, bx + 14, by + 5, 2, INK)
# frame with notched corners
fr = BRONZE
P += [f'<rect x="8" y="0" width="{W - 16}" height="4" fill="{fr}"/>', f'<rect x="8" y="{H - 4}" width="{W - 16}" height="4" fill="{fr}"/>',
      f'<rect x="0" y="8" width="4" height="{H - 16}" fill="{fr}"/>', f'<rect x="{W - 4}" y="8" width="4" height="{H - 16}" fill="{fr}"/>',
      f'<rect x="4" y="4" width="4" height="4" fill="{fr}"/>', f'<rect x="{W - 8}" y="4" width="4" height="4" fill="{fr}"/>',
      f'<rect x="4" y="{H - 8}" width="4" height="4" fill="{fr}"/>', f'<rect x="{W - 8}" y="{H - 8}" width="4" height="4" fill="{fr}"/>']

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" shape-rendering="crispEdges" '
       f'role="img" aria-label="Sebastián Vidal · Android, full-stack, data and AI agents · thanatospi.github.io">'
       f'<title>Sebastián Vidal · thanatospi.github.io</title>'
       f'<clipPath id="f"><path d="M8 0H{W - 8}V4H{W - 4}V8H{W}V{H - 8}H{W - 4}V{H - 4}H{W - 8}V{H}H8V{H - 4}H4V{H - 8}H0V8H4V4H8Z"/></clipPath>'
       f'<g clip-path="url(#f)">' + "".join(P) + "</g></svg>\n")
OUT.write_text(svg, encoding="utf-8")
print(OUT, len(svg) // 1024, "KB")
