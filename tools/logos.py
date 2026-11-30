"""Builds the Swing Shift Web logo concepts as outlined SVGs (no font dependency).

Run: python3 tools/logos.py  ->  design/identity/*.svg and design/identity/concepts.html
"""
import io
import math
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets/fonts"
OUT = ROOT / "design/identity"
OUT.mkdir(parents=True, exist_ok=True)

MIDNIGHT, SLEEVE, VERDIGRIS, BRASS = "#1B2333", "#EFEEE9", "#2F6F66", "#D4A24C"

_cache = {}


def load(name, wght=None):
    key = (name, wght)
    if key not in _cache:
        path = FONTS / name
        tt = TTFont(path)
        if wght and "fvar" in tt:
            tt = instancer.instantiateVariableFont(tt, {"wght": wght})
        raw = TTFont(path)
        raw.flavor = None  # woff2 -> plain sfnt bytes for harfbuzz
        bio = io.BytesIO()
        raw.save(bio)
        face = hb.Face(hb.Blob(bio.getvalue()))
        font = hb.Font(face)
        if wght:
            font.set_variations({"wght": wght})
        _cache[key] = (tt, font, face.upem)
    return _cache[key]


def text_path(name, text, size, x, y, wght=None, tracking=0.0):
    """Return (svg path d, advance width) for text with baseline at y."""
    tt, font, upem = load(name, wght)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(gs)
    cx = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        tx = x + (cx + pos.x_offset) * scale
        ty = y - pos.y_offset * scale
        gs[gname].draw(TransformPen(pen, (scale, 0, 0, -scale, tx, ty)))
        cx += pos.x_advance + tracking * upem
    return pen.getCommands(), cx * scale


def ellipse_arc(cx, cy, rx, ry, rot_deg, t0, t1, steps=60):
    r = math.radians(rot_deg)
    pts = []
    for i in range(steps + 1):
        t = t0 + (t1 - t0) * i / steps
        ex, ey = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + ex * math.cos(r) - ey * math.sin(r), cy + ex * math.sin(r) + ey * math.cos(r)))
    return "M" + " L".join(f"{px:.2f},{py:.2f}" for px, py in pts)


def grooves(cx, cy, radii, color):
    return "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-opacity=".22" stroke-width="1.4"/>'
        for r in radii
    )


# ---------- marks ----------

def mark_ringed(cx, cy, r, dark=False, disc=None, ring_w=0.1, show_grooves=True):
    ring = BRASS if dark else VERDIGRIS
    disc = disc or ("#2A3448" if dark else MIDNIGHT)
    rx, ry, rot = r * 1.62, r * 0.42, -18
    back = ellipse_arc(cx, cy, rx, ry, rot, math.pi, 2 * math.pi)
    front = ellipse_arc(cx, cy, rx, ry, rot, 0, math.pi)
    w = r * ring_w
    return (
        f'<path d="{back}" fill="none" stroke="{ring}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{disc}"/>'
        + (grooves(cx, cy, [r * 0.84, r * 0.70, r * 0.56], SLEEVE) if show_grooves else "")
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.27:.1f}" fill="{ring}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.05:.1f}" fill="{disc}"/>'
        f'<path d="{front}" fill="none" stroke="{ring}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
    )


def mark_tonearm(cx, cy, r, dark=False):
    arm = BRASS if dark else VERDIGRIS
    disc = "#2A3448" if dark else MIDNIGHT
    px, py = cx + r * 0.95, cy - r * 0.95  # pivot, top right outside the disc
    hx, hy = cx + r * 0.18, cy + r * 0.42  # head resting in the grooves
    w = r * 0.11
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{disc}"/>'
        + grooves(cx, cy, [r * 0.84, r * 0.70, r * 0.56], SLEEVE)
        + f'<circle cx="{cx}" cy="{cy}" r="{r*0.27:.1f}" fill="{SLEEVE if not dark else MIDNIGHT}" fill-opacity="{1 if not dark else 1}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r*0.05:.1f}" fill="{disc}"/>'
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r*0.16:.1f}" fill="{arm}"/>'
        f'<path d="M{px:.1f},{py:.1f} L{hx+r*0.2:.1f},{hy-r*0.25:.1f} L{hx:.1f},{hy:.1f}" fill="none" stroke="{arm}" '
        f'stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


# ---------- lockups ----------

def svg(w, h, body, bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="Swing Shift Web"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def concept1(dark=False):
    ink = SLEEVE if dark else MIDNIGHT
    body = mark_ringed(150, 180, 62, dark)
    d1, w1 = text_path("instrument-serif-400.woff2", "Swing Shift", 76, 262, 188)
    d2, _ = text_path("instrument-serif-400-italic.woff2", "Web", 76, 262 + w1 + 14, 188)
    d3, _ = text_path("schibsted-grotesk-variable.woff2", "Web design and security, Worcester, Massachusetts", 15, 264, 222, wght=500)
    body += f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{BRASS if dark else VERDIGRIS}"/>'
    body += f'<path d="{d3}" fill="{ink}" fill-opacity=".78"/>'
    return svg(760, 360, body, MIDNIGHT if dark else SLEEVE)


def concept2(dark=False):
    ink = SLEEVE if dark else MIDNIGHT
    body = mark_tonearm(380, 130, 66, dark)
    d1, w1 = text_path("instrument-serif-400.woff2", "Swing Shift Web", 64, 0, 0)
    x = (760 - w1) / 2
    d1, _ = text_path("instrument-serif-400.woff2", "Swing Shift Web", 64, x, 280)
    d3, w3 = text_path("schibsted-grotesk-variable.woff2", "Websites that keep time", 16, 0, 0, wght=500)
    d3, _ = text_path("schibsted-grotesk-variable.woff2", "Websites that keep time", 16, (760 - w3) / 2, 314, wght=500)
    body += f'<path d="{d1}" fill="{ink}"/><path d="{d3}" fill="{ink}" fill-opacity=".78"/>'
    return svg(760, 360, body, MIDNIGHT if dark else SLEEVE)


def concept3(dark=False):
    ink = SLEEVE if dark else MIDNIGHT
    acc = BRASS if dark else VERDIGRIS
    da, wa = text_path("instrument-serif-400.woff2", "Swing", 120, 0, 0)
    x0 = 120
    da, _ = text_path("instrument-serif-400.woff2", "Swing", 120, x0, 168)
    db, wb = text_path("instrument-serif-400-italic.woff2", "Shift", 120, x0 + 70, 268)
    body = f'<path d="{da}" fill="{ink}"/><path d="{db}" fill="{acc}"/>'
    # catalog label: a small circle "record" with SSW, liner-note line beside
    rx = x0 + 70 + wb + 40
    body += f'<line x1="{rx}" y1="120" x2="{rx}" y2="270" stroke="{ink}" stroke-opacity=".35" stroke-width="1.5"/>'
    d1, _ = text_path("schibsted-grotesk-variable.woff2", "Web studio", 18, rx + 22, 150, wght=600)
    d2, _ = text_path("schibsted-grotesk-variable.woff2", "Worcester,", 18, rx + 22, 178, wght=400)
    d3, _ = text_path("schibsted-grotesk-variable.woff2", "Massachusetts", 18, rx + 22, 202, wght=400)
    d4, _ = text_path("schibsted-grotesk-variable.woff2", "SSW-001", 18, rx + 22, 262, wght=600)
    for d, op in ((d1, 1), (d2, .78), (d3, .78), (d4, 1)):
        body += f'<path d="{d}" fill="{ink}" fill-opacity="{op}"/>'
    return svg(760, 360, body, MIDNIGHT if dark else SLEEVE)


def icon(markfn, size=64, dark=False):
    s = 200
    body = markfn(s / 2, s / 2, 58 if markfn is mark_ringed else 70, dark)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}" width="{size}" height="{size}">'
            f'<rect width="{s}" height="{s}" rx="40" fill="{MIDNIGHT if dark else SLEEVE}"/>{body}</svg>')


if __name__ == "__main__":
    files = {
        "concept-1-ringed-record.svg": concept1(),
        "concept-1-ringed-record-dark.svg": concept1(True),
        "concept-2-tonearm.svg": concept2(),
        "concept-2-tonearm-dark.svg": concept2(True),
        "concept-3-catalog.svg": concept3(),
        "concept-3-catalog-dark.svg": concept3(True),
        "icon-ringed.svg": icon(mark_ringed, 200),
        "icon-tonearm.svg": icon(mark_tonearm, 200),
    }
    for name, content in files.items():
        (OUT / name).write_text(content)
    print("wrote", len(files), "files to", OUT)


# ---------- final package (concept 1 chosen 2026-11-29) ----------

def mark_svg(size, dark=True, pad=0.0, icon=False):
    s = 200
    r = 52 if icon else 58
    if icon:  # lighter disc, thick ring, no grooves so it survives 16-32px
        body = mark_ringed(s / 2, s / 2, r, dark, disc="#46556F" if dark else None, ring_w=0.2, show_grooves=False)
    else:
        body = mark_ringed(s / 2, s / 2, r, dark)
    bg = (f'<rect width="{s}" height="{s}" rx="44" fill="{MIDNIGHT if dark else SLEEVE}"/>' if pad >= 0 else "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}" width="{size}" height="{size}" '
            f'role="img" aria-label="Swing Shift Web">{bg}{body}</svg>')


def lockup(dark=True, tagline=True):
    ink = SLEEVE if dark else MIDNIGHT
    acc = BRASS if dark else VERDIGRIS
    body = mark_ringed(110, 100, 52, dark)
    d1, w1 = text_path("instrument-serif-400.woff2", "Swing Shift", 64, 210, 112)
    d2, w2 = text_path("instrument-serif-400-italic.woff2", "Web", 64, 210 + w1 + 12, 112)
    body += f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{acc}"/>'
    width = int(210 + w1 + 12 + w2 + 24)
    if tagline:
        d3, w3 = text_path("schibsted-grotesk-variable.woff2", "Web design and security, Worcester, Massachusetts", 13, 212, 142, wght=500)
        body += f'<path d="{d3}" fill="{ink}" fill-opacity=".8"/>'
    # tight box: mark spans y 48-152, ring reaches x 27; 4px breathing room
    x0, y0, h = 22, 44, 112
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {width - x0} {h}" width="{width - x0}" height="{h}" '
            f'role="img" aria-label="Swing Shift Web">{body}</svg>')


def build_final():
    out = ROOT / "assets/brand"
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "logo-dark.svg": lockup(True), "logo-light.svg": lockup(False),
        "logo-dark-compact.svg": lockup(True, False), "logo-light-compact.svg": lockup(False, False),
        "mark-dark.svg": mark_svg(200, True), "mark-light.svg": mark_svg(200, False),
        "favicon.svg": mark_svg(32, True, icon=True),
    }
    for n, c in files.items():
        (out / n).write_text(c)
    return out
