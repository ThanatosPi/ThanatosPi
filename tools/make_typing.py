"""Builds assets/typing.svg: a code line that types itself, pauses, erases, and moves to the next.
Pure SVG + SMIL so it animates inside a GitHub README (no external service)."""
import html, pathlib

LINES = [
    ('console.log(', '"Hi, I\'m Sebastián"', ');'),
    ('const focus = [', '"Android", "Full-stack", "Data", "AI agents"', '];'),
    ('messyProcesses.map(', 'toReliableData', ');'),
]
W, H, FS, CW = 760, 64, 19, 11.45          # CW: advance of one monospace char at FS (Consolas/SF Mono ~0.6em)
X0, Y = 64, 39
TYPE, HOLD, ERASE, GAP = 0.055, 1.8, 0.02, 0.35   # seconds per char / hold / per char / pause

def seg(line):
    return sum(len(p) for p in line)

total = sum(seg(l) * (TYPE + ERASE) + HOLD + GAP for l in LINES)
parts, t0 = [], 0.0
for i, line in enumerate(LINES):
    n = seg(line)
    # discrete keyframes: one per character typed, one per character erased
    times, widths = [0.0], [0.0]
    if t0 > 0:
        times.append(t0); widths.append(0)
    for k in range(1, n + 1):
        times.append(t0 + k * TYPE); widths.append(k * CW)
    t_full = t0 + n * TYPE + HOLD
    for k in range(n - 1, -1, -1):
        times.append(t_full + (n - k) * ERASE); widths.append(k * CW)
    times.append(total); widths.append(0)
    kt = ";".join(f"{x / total:.4f}" for x in times)
    vals = ";".join(f"{w:.1f}" for w in widths)
    a, b, c = (html.escape(p, quote=False) for p in line)
    parts.append(f'''  <clipPath id="c{i}"><rect x="{X0}" y="0" width="0" height="{H}"><animate attributeName="width" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{vals}"/></rect></clipPath>
  <text x="{X0}" y="{Y}" clip-path="url(#c{i})" xml:space="preserve"><tspan class="fn">{a}</tspan><tspan class="str">{b}</tspan><tspan class="fn">{c}</tspan></text>''')
    # caret follows the typed width of the active line
    t0 = t_full + n * ERASE + GAP

# caret: sits at the end of whatever is visible (approximate: rides line by line)
caret_t, caret_x, t0 = [0.0], [X0], 0.0
for line in LINES:
    n = seg(line)
    for k in range(1, n + 1):
        caret_t.append(t0 + k * TYPE); caret_x.append(X0 + k * CW)
    t_full = t0 + n * TYPE + HOLD
    for k in range(n - 1, -1, -1):
        caret_t.append(t_full + (n - k) * ERASE); caret_x.append(X0 + k * CW)
    t0 = t_full + n * ERASE + GAP
caret_t.append(total); caret_x.append(X0)
ckt = ";".join(f"{x / total:.4f}" for x in caret_t)
cvals = ";".join(f"{x:.1f}" for x in caret_x)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="console.log(&quot;Hi, I'm Sebastián&quot;) · Android · Full-stack · Data · AI agents">
  <style>
    text {{ font: 600 {FS}px ui-monospace, "SF Mono", Consolas, "Liberation Mono", Menlo, monospace; }}
    .fn {{ fill: #f7f1e1; }} .str {{ fill: #e6b422; }} .p {{ fill: #9d9172; }}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="#0b0904" stroke="#e6b422" stroke-opacity=".45"/>
  <text x="26" y="{Y}" class="p">&gt;</text>
{chr(10).join(parts)}
  <rect y="{Y - 17}" width="10" height="22" rx="2" fill="#e6b422">
    <animate attributeName="x" dur="{total:.2f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{ckt}" values="{cvals}"/>
    <animate attributeName="opacity" values="1;1;.15;.15" keyTimes="0;.5;.5;1" dur="1s" repeatCount="indefinite"/>
  </rect>
</svg>
'''
out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "typing.svg"
out.write_text(svg, encoding="utf-8")
print(out, f"{total:.1f}s loop")
