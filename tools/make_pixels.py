"""Pixel-art assets for the profile README (gold on black, crisp pixels, no external services).
Writes assets/px/*.svg (16x16 icons) and assets/px/city.svg (animated pixel skyline)."""
import pathlib, random

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "px"
OUT.mkdir(parents=True, exist_ok=True)
PAL = {"b": "#5a420c", "d": "#b8860b", "g": "#e6b422", "l": "#f7d88c", "w": "#f7f1e1"}

ICONS = {
"shelf": """
................
.bbbbbbbbbbbbbb.
.b............b.
.b.gg..ll..gg.b.
.b.gg..ll..gg.b.
.bbbbbbbbbbbbbb.
.b............b.
.b.ll.ggg..dd.b.
.b.ll.ggg..dd.b.
.bbbbbbbbbbbbbb.
.b............b.
.b.dd..gg.lll.b.
.b.dd..gg.lll.b.
.bbbbbbbbbbbbbb.
.b............b.
.b............b.""",
"clipboard": """
................
.....bbbbbb.....
....bllllllb....
.bbbbddddddbbbb.
.bwwwwwwwwwwwwb.
.bwggwbbbbbbwwb.
.bwggwwwwwwwwwb.
.bwwwwwwwwwwwwb.
.bwggwbbbbbbbwb.
.bwggwwwwwwwwwb.
.bwwwwwwwwwwwwb.
.bwggwbbbbbwwwb.
.bwggwwwwwwwwwb.
.bwwwwwwwwwwwwb.
.bbbbbbbbbbbbbb.
................""",
"book": """
................
................
.bbbbbb..bbbbbb.
bwwwwwwbbwwwwwwb
bwddddwbbwddddwb
bwwwwwwbbwwwwwwb
bwddddwbbwdddwwb
bwwwwwwbbwwwwwwb
bwdddwwbbwddddwb
bwwwwwwbbwwwwwwb
bwddddwbbwddwwwb
bwwwwwwbbwwwwwwb
.bbbbbbggbbbbbb.
.......gg.......
................
................""",
"barcode": """
................
................
.bbbbbbbbbbbbbb.
.bwwwwwwwwwwwwb.
.bwbwbbwbwwbbwb.
.bwbwbbwbwwbbwb.
.bwbwbbwbwwbbwb.
gggggggggggggggg
.bwbwbbwbwwbbwb.
.bwbwbbwbwwbbwb.
.bwbwbbwbwwbbwb.
.bwwwwwwwwwwwwb.
.bbbbbbbbbbbbbb.
................
................
................""",
"bolt": """
.........bb.....
........bgb.....
.......bggb.....
......bggb......
.....bggb.......
....bgggbbbbb...
...bglllllllgb..
...bbbbbbgggb...
........bggb....
.......bggb.....
......bggb......
.....bgb........
.....bb.........
................
................
................""",
"hammer": """
................
...bbbbbbb......
..bgggggggbb....
..bgllllggggb...
..bgggggggbb....
...bbbbgbb......
......bdb.......
......bdb.......
......bdb.......
......bdb.......
......bdb.......
......bdb.......
......bdb.......
......bbb.......
................
................""",
"medal": """
...bbb....bbb...
...bdb....bdb...
....bdb..bdb....
.....bdbbdb.....
......bddb......
.....bbbbbb.....
....bggggggb....
...bgglllgggb...
...bglgggggdb...
...bgggwwggdb...
...bgggwwggdb...
...bggggggddb...
....bgggdddb....
.....bbbbbb.....
................
................""",
"globe": """
.....bbbbbb.....
...bbllgglgbb...
..bllgdggdgggb..
.bgddddddddddgb.
.bglgdggggdgggb.
bggggdggggdggggb
bddddddddddddddb
bggggdggggdggggb
bggggdggggdggggb
bddddddddddddddb
.bgggdggggdgggb.
.bgddddddddddgb.
..bggdggggdggb..
...bbggdgdgbb...
.....bbbbbb.....
................""",
}

def rects(rows, scale=1):
    """Merge horizontal runs of one colour into a single rect."""
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            c = row[x]
            if c == ".":
                x += 1; continue
            x2 = x
            while x2 < len(row) and row[x2] == c:
                x2 += 1
            out.append(f'<rect x="{x * scale}" y="{y * scale}" width="{(x2 - x) * scale}" height="{scale}" fill="{PAL[c]}"/>')
            x = x2
    return out

for name, art in ICONS.items():
    rows = art.strip("\n").split("\n")
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), (name, [len(r) for r in rows])
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 16 16" shape-rendering="crispEdges">'
           + "".join(rects(rows)) + "</svg>\n")
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")

# ---- pixel city: 190 x 24 grid at 4 px, lit windows that switch on and off ----
random.seed(7)
GW, GH, S = 190, 24, 4
parts, wins = [], []
x = 0
while x < GW:
    w = random.randint(6, 13)
    h = random.randint(7, 20)
    top = GH - 1 - h
    parts.append(f'<rect x="{x * S}" y="{top * S}" width="{w * S}" height="{h * S}" fill="#1a1508"/>')
    parts.append(f'<rect x="{x * S}" y="{top * S}" width="{w * S}" height="{S}" fill="#3a2d0e"/>')   # roof edge
    if random.random() < 0.3 and w > 7:                                                              # antenna
        parts.append(f'<rect x="{(x + w // 2) * S}" y="{(top - 3) * S}" width="{S}" height="{3 * S}" fill="#3a2d0e"/>')
        parts.append(f'<rect x="{(x + w // 2) * S}" y="{(top - 4) * S}" width="{S}" height="{S}" fill="#e6b422">'
                     f'<animate attributeName="opacity" values="1;.15;1" dur="{random.uniform(1.6, 3):.1f}s" repeatCount="indefinite"/></rect>')
    for wy in range(top + 2, GH - 2, 2):
        for wx in range(x + 1, x + w - 1, 2):
            if random.random() < 0.38:
                col = random.choice(["#e6b422", "#f7d88c", "#b8860b", "#e6b422"])
                anim = ""
                if random.random() < 0.18:
                    d = random.uniform(3, 9)
                    anim = (f'<animate attributeName="opacity" values="1;1;.1;.1;1" keyTimes="0;.55;.56;.85;1" '
                            f'dur="{d:.1f}s" begin="{random.uniform(0, d):.1f}s" repeatCount="indefinite"/>')
                wins.append(f'<rect x="{wx * S}" y="{wy * S}" width="{S}" height="{S}" fill="{col}">{anim}</rect>' if anim
                            else f'<rect x="{wx * S}" y="{wy * S}" width="{S}" height="{S}" fill="{col}"/>')
    x += w + random.choice([0, 0, 1])
ground = f'<rect x="0" y="{(GH - 1) * S}" width="{GW * S}" height="{S}" fill="#e6b422"/>'
moon_g = '<g transform="translate(456 4) scale(4)">' + "".join(rects(["..lll.", ".ll...", "ll....", "ll....", "ll....", ".ll...", "..lll."])) + "</g>"
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{GW * S}" height="{GH * S}" viewBox="0 0 {GW * S} {GH * S}" '
       f'shape-rendering="crispEdges" role="img" aria-label="Pixel-art city skyline at night">'
       + moon_g + "".join(parts) + "".join(wins) + ground + "</svg>\n")
(OUT / "city.svg").write_text(svg, encoding="utf-8")
print("wrote", sorted(p.name for p in OUT.iterdir()))
