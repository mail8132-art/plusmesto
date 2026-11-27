# -*- coding: utf-8 -*-
"""SVG-графика ПЛЮСМЕСТО 2.0 для сайта (авторские схемы, не фото)."""

NAVY = "#16334F"
CHALK = "#F5F2E9"
SAND = "#D8C7A8"
GRAPH = "#24282C"
MIST = "#A9BAC8"


def mark(size=28, color=NAVY, bg=None, r=0.115, off=0.10):
    s = 100.0
    S = s * 0.84
    t = s * r
    q = S / 2
    o = s * off
    p = (f'<path d="M0,0 h{S} v{t} h{-S} Z M0,{S-t} h{S} v{t} h{-S} Z '
         f'M0,0 h{t} v{S} h{-t} Z M{S-t},0 h{t} v{S} h{-t} Z '
         f'M0,{q-t/2} h{S} v{t*0.62} h{-S} Z M{q-t*0.31},0 h{t*0.62} v{S} h{-t*0.62} Z '
         f'M{q+o},{q+o} h{q-t} v{q-t} h{-(q-t)} Z" fill="{color}"/>')
    b = f'<rect width="100" height="100" fill="{bg}"/>' if bg else ""
    return f'<svg viewBox="-2 -2 104 104" width="{size}" height="{size}" aria-hidden="true">{b}{p}</svg>'


def logo(color=NAVY, h=30):
    w = h * 0.84
    return (f'<span class="logo-lock" style="display:inline-flex;align-items:center;gap:{h*0.36:.1f}px;color:{color}">'
            f'{mark(h, color)}<span style="font-family:Unbounded,sans-serif;font-weight:600;'
            f'font-size:{h*0.62:.1f}px;letter-spacing:-0.01em">ПЛЮСМЕСТО</span></span>')


def corridor(w=800, h=1000):
    cx, cy, f = w * 0.5, h * 0.56, h * 0.62
    z0, z1, W, H = 1.2, 6.8, 0.9, 1.35

    def pt(x, y, z):
        return (cx + x / z * f, cy + y / z * f)

    def poly(pts, fill, stroke=None, sw=0.6):
        d = " ".join(f"{pt(*p)[0]:.1f},{pt(*p)[1]:.1f}" for p in pts)
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        return f'<polygon points="{d}" fill="{fill}"{st}/>'

    out = [f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Схема коридора кладовых">']
    out.append(poly([(-W, H, z0), (W, H, z0), (W, H, z1), (-W, H, z1)], "#CFC9BC"))
    out.append(poly([(-W, -H, z0), (W, -H, z0), (W, -H, z1), (-W, -H, z1)], "#EFEADF"))
    out.append(poly([(-W, -H, z0), (-W, H, z0), (-W, H, z1), (-W, -H, z1)], CHALK))
    out.append(poly([(W, -H, z0), (W, H, z0), (W, H, z1), (W, -H, z1)], "#E7E1D4"))
    out.append(poly([(-W, -H, z1), (W, -H, z1), (W, H, z1), (-W, H, z1)], "#DCD5C7"))
    for xx in (-0.38, 0.38):
        out.append(poly([(xx - 0.035, -H + 0.02, z0), (xx + 0.035, -H + 0.02, z0),
                         (xx + 0.035, -H + 0.02, z1), (xx - 0.035, -H + 0.02, z1)], "#FBF1D8"))
    for z in (1.8, 2.9, 4.0, 5.1):
        d = 0.9
        out.append(poly([(-W + 0.01, H, z), (-W + 0.01, H, z + d), (-W + 0.01, -0.75, z + d), (-W + 0.01, -0.75, z)],
                        NAVY, "#0D1F30", 0.8))
        out.append(poly([(W - 0.01, H, z + 0.2), (W - 0.01, H, z + 0.2 + d), (W - 0.01, -0.75, z + 0.2 + d),
                         (W - 0.01, -0.75, z + 0.2)], NAVY, "#0D1F30", 0.8))
        for side in (-1, 1):
            x = side * (W - 0.01)
            p = pt(x, H, z + 0.45)
            out.append(f'<rect x="{p[0]:.1f}" y="{p[1]-8:.1f}" width="10" height="10" fill="{SAND}"/>')
    out.append("</svg>")
    return "".join(out)


def facade(w=900, h=320):
    out = [f'<svg viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Схема фасада">']
    out.append(f'<rect width="1200" height="420" fill="{CHALK}"/>')
    out.append(f'<rect x="60" y="120" width="1080" height="270" fill="#FFFFFF" stroke="{NAVY}" stroke-opacity=".2"/>')
    out.append(f'<rect x="60" y="356" width="1080" height="34" fill="{GRAPH}" opacity=".18"/>')
    out.append(f'<rect x="700" y="150" width="300" height="206" fill="{NAVY}"/>')
    out.append(f'<rect x="790" y="170" width="130" height="186" fill="#0D1F30"/>')
    out.append(f'<rect x="676" y="138" width="348" height="16" fill="{NAVY}"/>')
    out.append(f'<rect x="120" y="146" width="430" height="74" fill="{NAVY}"/>')
    out.append(f'<rect x="120" y="220" width="430" height="3" fill="{SAND}"/>')
    out.append(f'<g transform="translate(146,196) scale(.42)" fill="{CHALK}"><path d="M0,0 h84 v11.5 h-84 Z M0,72.5 h84 v11.5 h-84 Z M0,0 h11.5 v84 h-11.5 Z M72.5,0 h11.5 v84 h-11.5 Z M0,36.2 h84 v7.1 h-84 Z M36.2,0 h7.1 v84 h-7.1 Z M52.5,52.5 h24 v24 h-24 Z"/></g>')
    out.append(f'<text x="250" y="196" font-family="Unbounded,sans-serif" font-size="30" fill="{CHALK}" letter-spacing="-0.5">ПЛЮСМЕСТО</text>')
    out.append(f'<text x="596" y="182" font-family="JetBrains Mono,monospace" font-size="11" fill="{NAVY}" opacity=".7">КЛАДОВЫЕ 24/7</text>')
    out.append("</svg>")
    return "".join(out)


def doors(nums=("101", "102", "103"), w=900, h=420):
    out = [f'<svg viewBox="0 0 1200 500" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Ряд дверей кладовых">']
    out.append(f'<rect width="1200" height="500" fill="{CHALK}"/>')
    for i in range(5):
        x = 90 + i * 210
        out.append(f'<rect x="{x}" y="80" width="180" height="380" fill="{NAVY}"/>')
        out.append(f'<rect x="{x+9}" y="89" width="162" height="362" fill="none" stroke="{CHALK}" stroke-opacity=".18"/>')
        out.append(f'<rect x="{x+26}" y="300" width="52" height="58" fill="{CHALK}"/>')
        out.append(f'<rect x="{x+26}" y="300" width="52" height="11" fill="{SAND}"/>')
        out.append(f'<text x="{x+34}" y="340" font-family="JetBrains Mono,monospace" font-size="20" fill="{NAVY}">{nums[i % len(nums)]}</text>')
        out.append(f'<rect x="{x+150}" y="330" width="7" height="70" fill="{SAND}"/>')
    out.append("</svg>")
    return "".join(out)


def plan(area="4,5", w=800, h=600):
    out = [f'<svg viewBox="0 0 800 600" role="img" aria-label="План кладовой 4,5 м²">']
    out.append(f'<rect width="800" height="600" fill="{CHALK}"/>')
    # сетка 300 мм
    for x in range(100, 701, 96):
        out.append(f'<line x1="{x}" y1="120" x2="{x}" y2="480" stroke="{NAVY}" stroke-opacity=".08"/>')
    for y in range(120, 481, 96):
        out.append(f'<line x1="100" y1="{y}" x2="700" y2="{y}" stroke="{NAVY}" stroke-opacity=".08"/>')
    out.append(f'<rect x="100" y="120" width="600" height="360" fill="none" stroke="{NAVY}" stroke-width="4"/>')
    out.append(f'<path d="M600,480 L600,390" stroke="{CHALK}" stroke-width="10"/>')
    out.append(f'<path d="M600,390 A90,90 0 0 0 690,480" fill="none" stroke="{NAVY}" stroke-width="2" stroke-dasharray="6 5"/>')
    out.append(f'<rect x="130" y="150" width="540" height="30" fill="{SAND}" opacity=".55"/>')
    out.append(f'<text x="130" y="172" font-family="JetBrains Mono,monospace" font-size="13" fill="{NAVY}">СТЕЛЛАЖ 4 ПОЛКИ · 120 КГ</text>')
    out.append(f'<text x="330" y="330" font-family="Unbounded,sans-serif" font-size="54" fill="{NAVY}" opacity=".9">{area}</text>')
    out.append(f'<text x="330" y="362" font-family="JetBrains Mono,monospace" font-size="13" fill="{NAVY}" opacity=".6">М²</text>')
    out.append(f'<line x1="100" y1="520" x2="700" y2="520" stroke="{NAVY}" stroke-width="1"/>')
    out.append(f'<text x="360" y="545" font-family="JetBrains Mono,monospace" font-size="12" fill="{NAVY}" opacity=".6">2 000 мм</text>')
    out.append("</svg>")
    return "".join(out)


def map_svg(w=900, h=520):
    out = [f'<svg viewBox="0 0 900 520" role="img" aria-label="Схема расположения объектов">']
    out.append(f'<rect width="900" height="520" fill="{CHALK}"/>')
    blocks = [(60, 60, 210, 130), (300, 40, 160, 110), (500, 70, 250, 120), (80, 230, 180, 150),
              (300, 190, 220, 120), (560, 230, 170, 120), (760, 60, 90, 200), (300, 350, 180, 110),
              (520, 380, 250, 90), (60, 420, 180, 70)]
    for i, (x, y, ww, hh) in enumerate(blocks):
        out.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="{NAVY}" opacity="{0.05 + (i % 3) * 0.02}"/>')
    roads = [(40, 205, 860, 205), (280, 30, 280, 490), (520, 30, 520, 490), (40, 330, 860, 330)]
    for x1, y1, x2, y2 in roads:
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-opacity=".18" stroke-width="2"/>')
    pins = [(300, 190, "A"), (560, 230, "B"), (300, 350, "C")]
    for x, y, t in pins:
        out.append(f'<rect x="{x-16}" y="{y-16}" width="32" height="32" fill="{SAND}"/>')
        out.append(f'<text x="{x}" y="{y+7}" text-anchor="middle" font-family="Unbounded,sans-serif" font-size="16" fill="{NAVY}">{t}</text>')
        out.append(f'<circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{NAVY}" stroke-opacity=".25"/>')
    out.append("</svg>")
    return "".join(out)


ICONS = {
    "shield": '<path d="M12 2 21 5v7c0 5-4 8.5-9 10-5-1.5-9-5-9-10V5l9-3Z" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M8 12l3 3 5-6" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "clock": '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "key": '<circle cx="8" cy="9" r="3.4" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M10.5 11.5 19 20m-3-3 2.5-2.5M13.5 15.5 16 13" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "camera": '<rect x="3" y="7" width="18" height="12" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="12" cy="13" r="3.4" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M8 7l1.5-2.5h5L16 7" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "light": '<path d="M12 3v3M5 6l2 2M19 6l-2 2M4 13h3M17 13h3" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M9 13a3 3 0 0 1 6 0v5H9v-5Z" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "truck": '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="7" cy="18" r="1.8" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="17" cy="18" r="1.8" fill="none" stroke="currentColor" stroke-width="1.4"/>',
    "temp": '<path d="M10 4a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0V4Z" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M12 9v6" stroke="currentColor" stroke-width="1.4"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M10.5 18.5h3" stroke="currentColor" stroke-width="1.4"/>',
}


def icon(name, size=28, color="currentColor"):
    body = ICONS.get(name, "")
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" aria-hidden="true" style="color:{color}">{body}</svg>'
