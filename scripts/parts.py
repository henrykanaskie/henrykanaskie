"""One small drawing per project: the part cards.

The six-sheet set was replaced by text so it could be searched and clicked.
That made the profile legible and also made it look like every other profile.
These cards put the drawing back, one per project, each wrapped in its own link
in the README, so the thing you are looking at is the thing you click.

Two are laid side by side on a desktop. 2 x 400 = 800, because the README
column is 823px on the repository page and 846px on the profile, and 2 x 420
wrapped to one card per row on the narrower of the two, and
the phone gets a 300px reflow of the same card, one per line.

Every mark on a card is a field from profile.toml: designator, name, status,
completion, language, the description, and the
frameworks the part is named on. Nothing is drawn because a card usually has
one, which is the rule the rest of this set is built on.
"""

import blueprint as bp
import cards as c

WIDE_W = 400
NARROW_W = 300
PAD = 20
INSET = 10


def _desc_metrics(narrow: bool) -> tuple:
    """(measure, font size, leading, line cap) for a card's description."""
    return ((NARROW_W - 2 * PAD, 9.2, 13.0, 6) if narrow
            else (WIDE_W - 2 * PAD, 9.6, 13.5, 4))


def description_overflow(text: str) -> list:
    """The layouts a description does not fit, as (layout, lines, cap).

    Exported so build.py can reject one that would be cut on a card. Measured
    by wrapping rather than by counting characters, because the wrap is what
    decides whether the card holds it.
    """
    out = []
    for layout, narrow in (("desktop", False), ("phone", True)):
        px, size, _lead, cap = _desc_metrics(narrow)
        n = len(c._wrap(" ".join(str(text).split()), px, size))
        if n > cap:
            out.append((layout, n, cap))
    return out


def _tags(x, y, px, names, t, delay):
    """Framework tags on one row. A tag that would wrap is dropped and counted,
    so the row stays one line and the card height stays fixed."""
    out, tx, shown = "", x, 0
    for n in names:
        s = str(n).upper()
        w = c._w(s, c.FOCUS_SIZE, c.FOCUS_TRACK) + 2 * c.FOCUS_PAD
        rest = len(names) - shown - 1
        reserve = (c._w(f"+{rest}", c.FOCUS_SIZE) + 10) if rest else 0
        if tx + w + reserve > x + px:
            break
        out += c._g(delay + shown * 0.04,
                    f'<rect x="{tx:.1f}" y="{y:.1f}" width="{w:.1f}" '
                    f'height="{c.FOCUS_H}" rx="2" fill="none" '
                    f'stroke="{t["rule"]}" stroke-width="0.9"/>'
                    + bp.caps(tx + w / 2, y + 11.5, s, t, size=c.FOCUS_SIZE,
                              track=c.FOCUS_TRACK, anchor="middle",
                              color="soft"))
        tx += w + c.FOCUS_GAP
        shown += 1
    if shown < len(names):
        out += c._g(delay + shown * 0.04,
                    bp.caps(tx + 2, y + 11.5, f"+{len(names) - shown}", t,
                            size=c.FOCUS_SIZE, track=0, color="faint"))
    return out


def card(p: dict, cfg: dict, t: dict, *, narrow: bool = False) -> str:
    w = NARROW_W if narrow else WIDE_W
    px = w - 2 * PAD
    x0, x1 = PAD, w - PAD

    smap = c._status_map(cfg)
    rank, st = smap.get(p["status"], (len(c.STATUS_COLORS) - 1, {}))
    scol = t[c.STATUS_COLORS[min(rank, len(c.STATUS_COLORS) - 1)]]

    langs = list(((cfg.get("palette") or {}).get("lang") or {}).keys())
    li = langs.index(p["lang"]) if p.get("lang") in langs else 0
    lcol = c._lang_color(cfg, p.get("lang"), t)
    angle = c.HATCH_ANGLES[li % len(c.HATCH_ANGLES)]
    defs = (bp.defs_hatch("m", lcol, angle=angle, gap=4.0, w=1.0)
            + bp.defs_hatch("s", scol, angle=45, gap=4.0, w=1.0))

    body = ""
    # Header: designator on the left, where it goes on the right.
    body += c._g(c.D_LETTER, bp.caps(x0, 30, f'PART {p.get("pn", "")}', t,
                                       size=7.5, track=1.6))
    where = "↗ REPOSITORY" if p.get("repo") else "PRIVATE"
    body += c._g(c.D_LETTER, bp.caps(x1, 30, where, t, size=7.5, track=1.4,
                                       anchor="end",
                                       color="accent" if p.get("repo") else "faint"))

    # The name, as large as the width allows.
    nsize = c._fit_size(p["name"], px, 19 if narrow else 22, track_ratio=0.0,
                        floor=13)
    body += c._g(c.D_LETTER + 0.05,
                 bp.text(x0, 60, p["name"], t, size=nsize, weight=700))

    # Material swatch and status, then the completion bar.
    body += c._g(c.D_DATA,
                 f'<rect x="{x0}" y="70" width="16" height="10" '
                 f'fill="url(#hm)" stroke="{lcol}" stroke-width="0.9"/>'
                 + bp.text(x0 + 23, 79, p.get("lang", ""), t, size=9.5,
                           color="soft"))
    pct = round(p["completion"] * 100)
    label = f'{st.get("mark", "")} {p["status"]}  {pct}%'.strip()
    body += c._g(c.D_DATA, bp.caps(x1, 79, label, t, size=8, track=1.2,
                                     anchor="end", color="ink",
                                     weight=600).replace(
                                         f'fill="{t["ink"]}"', f'fill="{scol}"'))
    by = 88
    body += (f'<rect x="{x0}" y="{by}" width="{px}" height="7" '
             f'fill="{t["fill"]}" stroke="{t["rule"]}" stroke-width="0.8"/>')
    body += c._grow_bar(x0, by, px * p["completion"], 7, "url(#hs)",
                        c.D_DATA + 0.1, stroke=scol, sw=0.9)

    # What it does. Every card reserves the full line cap, so the grid stays one
    # height; build.py rejects a description that needs more.
    _px, size, lead, maxl = _desc_metrics(narrow)
    lines = c._wrap(" ".join(p.get("description", "").split()), px, size)
    dy = 116
    for i, ln in enumerate(lines):
        body += c._g(c.D_DATA + 0.15 + i * 0.04,
                     bp.text(x0, dy + i * lead, ln, t, size=size, color="soft"))

    # What it is built on.
    ty = dy + maxl * lead + 2
    names = [str(fw["name"]) for fw in cfg.get("frameworks", [])
             if p["name"] in fw.get("on", [])]
    body += _tags(x0, ty, px, names or [p.get("lang", "")], t, c.D_DATA + 0.3)

    h = ty + c.FOCUS_H + 16
    return bp.sheet(w, h, t, body, defs=defs, zones=False, inset=INSET)


def slug(p: dict) -> str:
    return "part-" + str(p.get("pn", p["name"])).lower()
