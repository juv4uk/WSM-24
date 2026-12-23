# SPDX-License-Identifier: LicenseRef-VOLNOSTI
"""Креслить годинник WSM-24: Земля стоїть, стрілка показує час за Гринвічем.

Запуск: python -X utf8 hodynnyk/nakreslyty.py
Однаковий вхід дає однаковий вихід.

Мапа: Південний полюс посередині, Гринвіч унизу, віддаль від полюса
пропорційна широті. Східна довгота відкладається за годинниковою стрілкою.
"""
import json
import math
from pathlib import Path

TUT = Path(__file__).resolve().parent
R = 370            # радіус мапи
KRAI = 80          # мапу обрізано на цій північній широті
S = R / (90 + KRAI)


def tochka(lon, lat):
    r, a = (90 + lat) * S, math.radians(lon)
    return -r * math.sin(a), r * math.cos(a)


def sukhodil():
    dani = json.loads((TUT / "dani/ne_110m_land.geojson").read_text(encoding="utf-8"))
    shmatky = []
    for f in dani["features"]:
        for kilce in f["geometry"]["coordinates"]:
            tt = []
            for (x0, y0), (x1, y1) in zip(kilce, kilce[1:]):
                n = max(1, math.ceil(abs(x1 - x0) / 2))
                tt += [tochka(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
            shmatky.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in tt) + "Z")
    return "".join(shmatky)


def sitka():
    kola = "".join(f'<circle r="{(90 + sh) * S:.1f}"/>' for sh in range(-60, KRAI, 30))
    promeni = "".join(f"M0 0L{x:.1f} {y:.1f}" for x, y in (tochka(d, KRAI) for d in range(0, 360, 15)))
    return f'<g fill="none" stroke="#5d6b75" stroke-opacity=".35" stroke-width=".7">{kola}<path d="{promeni}"/></g>'


def shkala():
    dribni, hodyny, holovni, cyfry = "", "", "", ""
    for i in range(144):                       # поділка — десять хвилин
        a = math.radians(i * 2.5)              # від 00 унизу за годинниковою стрілкою
        x, y = -math.sin(a), math.cos(a)
        vid = 432 if i % 36 == 0 else 436 if i % 6 == 0 else 456
        riska = f"M{x * vid:.1f} {y * vid:.1f}L{x * 480:.1f} {y * 480:.1f}"
        if i % 36 == 0:
            holovni += riska
        elif i % 6 == 0:
            hodyny += riska
        else:
            dribni += riska
        if i % 6 == 0:
            h, velyka = i // 6, i % 36 == 0
            cyfry += (f'<text x="{x * 398:.1f}" y="{y * 398:.1f}"'
                      + (' class="v"' if velyka else "") + f">{h:02d}</text>")
    return (f'<path d="{dribni}" stroke="#111" stroke-width="2"/><path d="{hodyny}" stroke="#111" stroke-width="7"/>'
            f'<path d="{holovni}" stroke="#b00000" stroke-width="10"/>'
            f'<g class="c" text-anchor="middle" dominant-baseline="central">{cyfry}</g>')


def malunok(rukh=""):
    kx, ky = tochka(30.52, 50.45)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-490 -490 980 980" role="img" aria-label="Годинник-мапа WSM-24: Південний полюс посередині, 12 угорі, 00 унизу">
<!-- SPDX-License-Identifier: LicenseRef-VOLNOSTI. Береги: Natural Earth, суспільне надбання. -->
<style>.c text{{font:700 30px "Arial Narrow","Roboto Condensed",Arial,sans-serif;fill:#111}}.c .v{{font-size:42px;fill:#b00000}}{rukh}</style>
<defs><clipPath id="kolo"><circle r="{R}"/></clipPath></defs>
<circle r="484" fill="#dfe6ea" stroke="#111" stroke-width="3"/>
<circle r="{R}" fill="#b4c1cb"/>
<g clip-path="url(#kolo)">
<g id="mapa"><path id="sukhodil" fill="#778a5c" fill-rule="evenodd" d="{sukhodil()}"/>{sitka()}<circle id="kyiv" cx="{kx:.1f}" cy="{ky:.1f}" r="6" fill="#d7143a" stroke="#fff" stroke-width="2"/></g>
<path id="nich" display="none" fill="#0b1630" fill-opacity=".38" fill-rule="evenodd"/>
</g>
<circle r="{R}" fill="none" stroke="#111" stroke-width="1.5"/>
{shkala()}
<path id="strilka" d="M0 0V-{R}" stroke="#111" stroke-width="5"/>
<circle id="sonce" display="none" cy="{-90 * S:.1f}" r="13" fill="#ffc53d" stroke="#8a5a00" stroke-width="2"/>
<circle r="9" fill="#fff" stroke="#111" stroke-width="3"/>
</svg>'''


if __name__ == "__main__":
    rukh = ("@media (prefers-reduced-motion:no-preference){#strilka{animation:doba 96s linear infinite}"
            "@keyframes doba{to{transform:rotate(360deg)}}}")
    (TUT / "tsyferblat.svg").write_text(malunok(rukh) + "\n", encoding="utf-8", newline="\n")
    zrazok = (TUT / "zrazok.html").read_text(encoding="utf-8")
    storinka = zrazok.replace("<!--MALUNOK-->", malunok()).replace("/*S*/0", repr(S)).replace("/*R*/0", str(R))
    (TUT / "index.html").write_text(storinka, encoding="utf-8", newline="\n")
    print("tsyferblat.svg", (TUT / "tsyferblat.svg").stat().st_size, "index.html", (TUT / "index.html").stat().st_size)
