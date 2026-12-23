#!/usr/bin/env python3
"""The sheets of the drawing set.

blueprint.py owns the look. Frame, grounds, rule weights, and motion all live
there. This module owns the *layout*: what goes on each sheet and where. Nothing
here invents a colour or a border; if a card needs a mark that isn't a blueprint
primitive, that is a sign the primitive is missing rather than a licence to draw
it locally.

    CARDS                       the sheet names, in sheet order
    render(name, cfg, data, t)  -> a complete SVG document string
    todays_note(cfg, data)      -> the day's field note, shared with build.py

Three rules run through every card:

1.  Heights are computed, never assumed. A BOM of two parts and a BOM of twenty
    are both correct sheets; a card sized for nine projects that clips the tenth
    is not. Every layout here accumulates y downward and the frame closes under
    whatever it ended up with.

2.  Missing data draws as a voided field. Any channel can be down: the launch
    API, the ISS API, GitHub, all of it. The honest drafting answer to an empty
    field is a dashed box reading NO DATA. Never a fabricated value, and never
    a card left off the set. The one exception is the audio channel, which is
    off by configuration rather than broken, so it is omitted entirely.

3.  Nothing on these sheets is a joke. The character is supposed to come from
    real mechanisms doing something charming with true data: completion drawn
    as an actual dimension, the ISS track drawn from the orbit's real
    inclination, each material given its own section hatch.

Text metrics: an SVG loaded through <img> cannot measure text, so column fits
are computed from the monospace advance width (0.60 em for every family in
blueprint.MONO). That is exact for monospace and is the only reason fitting
long repository names into fixed columns works without a rendering pass.
"""

from __future__ import annotations

import math

try:                                    # scripts/ on sys.path (build.py's case)
    import blueprint as bp
except ModuleNotFoundError:             # imported as part of a package
    from . import blueprint as bp

esc, text, caps = bp.esc, bp.text, bp.caps
rule, dim = bp.rule, bp.dim
fade, grow, draw_on = bp.fade, bp.grow, bp.draw_on
sheet, field, defs_hatch = bp.sheet, bp.field, bp.defs_hatch

# The rest of the profile is real markdown, laid out by build.py, so search
# engines and GitHub search can read it and every project name is a link. Only
# the title block and the composition bar are still drawn.
CARDS = ["titleblock", "composition"]


def _sheet_no(name: str) -> str:
    """`SH n / total`, derived from the card's own place in CARDS.

    Written out by hand this goes wrong the moment a sheet is added or the set
    is reordered, and a sheet numbered 3 of 5 in a set of seven is the kind of
    error that makes a reader distrust every other figure on the drawing.
    """
    return f"SH {CARDS.index(name) + 1} / {len(CARDS)}"


# ── shared metrics ───────────────────────────────────────────────────────────

CW = 0.60          # monospace advance, as a fraction of font-size
INSET = 12         # must match blueprint.sheet's frame inset
DASH = "N/A"  # what a field with no value letters as

# Delay bands. The sheet is supposed to assemble the way it would be drawn:
# frame first (it is static, so it is simply there), then the rules that carve
# the sheet up, then the lettering, then the data the lettering is about.
D_RULE, D_LETTER, D_DATA = 0.10, 0.30, 0.58

# Section-hatch angles, in the order materials get assigned them. Adjacent
# angles are far apart so two neighbouring segments never read as one region.
# That is also what keeps the composition card legible in greyscale.
HATCH_ANGLES = (45, 135, 0, 90, 30, 120, 60, 15)

# Status colours are assigned by rank within the configured vocabulary rather
# than by matching key names, so renaming a status in profile.toml does not
# silently drop it to the fallback colour.
STATUS_COLORS = ("green", "accent", "amber", "faint")


def _w(s, size, track=0.0) -> float:
    """Rendered width of a monospace run, in px."""
    n = len(str(s))
    return n * size * CW + max(0, n - 1) * track


def _fit(s, px, size, track=0.0) -> str:
    """Truncate a run to fit `px`, with an ellipsis only when it has to cut."""
    s = str(s)
    if _w(s, size, track) <= px:
        return s
    per = size * CW + track
    n = max(1, int((px - size * CW) / per))
    return s[:n].rstrip() + "…"


def _chars_per_line(px, size, track=0.0) -> int:
    """How many characters of a monospace run fit in `px`.

    A run of k characters is k advances wide with the tracking between them,
    so k*(size*CW + track) - track <= px. Solved for k.
    """
    per = size * CW + track
    return max(1, int((px + track) / per)) if per > 0 else 1


def _wrap_spans(s, px, size, track=0.0):
    """Word-wrap `s` to `px`, as (start, end) index pairs into `s`.

    Indices rather than strings because the caller may be carrying a parallel
    per-character mask (which characters were bold) that has to stay aligned
    with the text after wrapping.
    """
    n = _chars_per_line(px, size, track)
    spans, i, L = [], 0, len(s)
    while i < L:
        while i < L and s[i] == " ":
            i += 1                       # a wrapped line never opens on a space
        if i >= L:
            break
        end = min(L, i + n)
        if end < L and s[end] != " ":
            brk = s.rfind(" ", i, end)
            # No break point means one word is longer than the whole line, and
            # the only options are a hard cut or an overflowing sheet.
            if brk > i:
                end = brk
        j = end
        while j > i and s[j - 1] == " ":
            j -= 1
        spans.append((i, j))
        i = end
    return spans


def _wrap(s, px, size, track=0.0):
    """Word-wrap `s` to `px`, as a list of lines."""
    return [s[a:b] for a, b in _wrap_spans(s, px, size, track)]


def _fit_size(s, px, size, track_ratio=0.10, floor=11) -> float:
    """Shrink a headline until it fits its column. Long names must not clip."""
    while size > floor and _w(s, size, size * track_ratio) > px:
        size -= 1
    return size


def _g(delay, body, dur=0.4) -> str:
    """Group + staggered fade. Base opacity is the final value, so a static
    rasterizer shows the finished drawing rather than an empty sheet."""
    return f'<g opacity="1">{fade(delay, dur)}{body}</g>'


def _drawn_rule(x1, y1, x2, y2, t, delay, *, dur=0.7, **kw) -> str:
    """A rule that traces itself. The dasharray is the line's own length, so
    the static value (offset 0) is an unbroken line."""
    length = math.hypot(x2 - x1, y2 - y1)
    return rule(x1, y1, x2, y2, t, dash=f"{length:.1f}",
                anim=draw_on(length, delay, dur), **kw)


def _nodata(x, y, w, h, t, *, delay=D_DATA, label="NO DATA") -> str:
    """A voided field: dashed box, one diagonal, and the reason it is empty."""
    body = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="none" stroke="{t["faint"]}" stroke-width="0.9" '
            f'stroke-dasharray="4 3" opacity="0.7"/>')
    body += rule(x, y + h, x + w, y, t, color="faint", w=0.6, dash="3 4",
                 opacity=0.28)
    body += caps(x + w / 2, y + h / 2 + 3.4, label, t, size=8.5,
                 anchor="middle", track=1.5, color="faint")
    return _g(delay, body)


def _grow_bar(x, y, w, h, fill, delay, *, stroke=None, sw=0.8) -> str:
    """A bar that grows rightward from its left edge, ending at its base width."""
    st = "" if stroke is None else f' stroke="{stroke}" stroke-width="{sw}"'
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.2f}" height="{h:.1f}" '
            f'fill="{fill}"{st}>{grow("width", w, delay)}</rect>')


# ── formatting ───────────────────────────────────────────────────────────────

def _datestr(v, fmt="%Y-%m-%d") -> str | None:
    """Dates arrive as datetimes, but tolerate strings so a cached payload that
    round-tripped through JSON still letters correctly."""
    if v is None:
        return None
    if hasattr(v, "strftime"):
        return v.strftime(fmt)
    s = str(v)
    return s[:10] if fmt == "%Y-%m-%d" else s


def _bytes(n) -> str:
    if not n:
        return DASH
    n = float(n)
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} GB"


def _pct(x, places=0) -> str:
    return f"{x * 100:.{places}f}%"


# ── configuration readers ────────────────────────────────────────────────────

def _ground_idx(t) -> int:
    """Palette entries are [light, dark]. Index by the ground we are drawing."""
    return 0 if t.get("name") == "light" else 1


def _lang_color(cfg, lang, t, spare_at=0):
    pal = ((cfg.get("palette") or {}).get("lang") or {})
    i = _ground_idx(t)
    pair = pal.get(lang)
    if not pair:
        spares = (cfg.get("palette") or {}).get("spare") or []
        pair = spares[spare_at % len(spares)] if spares else [t["accent"]] * 2
    return pair[i] if len(pair) > i else pair[0]


def _status_map(cfg) -> dict:
    """key -> (rank, entry), ranked by floor descending."""
    st = sorted((cfg.get("status") or []),
                key=lambda s: -float(s.get("floor") or 0.0))
    return {str(s.get("key")): (i, s) for i, s in enumerate(st)}


def todays_note(cfg: dict, data: dict) -> str:
    """The day's field note, or "" when no notes are configured.

    Exported so build.py can put the same note in the README without keeping a
    second copy of the selection rule.

    The index is the date's ordinal, never a random draw. Two builds on the same
    day must produce identical bytes, otherwise the workflow's "commit if
    changed" step commits a new note every run and the history fills with diffs
    that say nothing.
    """
    pool = [str(s) for s in ((cfg or {}).get("field_notes") or [])
            if str(s).strip()]
    if not pool:
        return ""
    now = (data or {}).get("generated_at")
    # A payload that round-tripped through JSON carries a string, which has no
    # ordinal. Falling back to the first note keeps the sheet reproducible.
    ordinal = now.date().toordinal() if hasattr(now, "date") else 0
    return pool[ordinal % len(pool)]


# ── sheet 1: title block ─────────────────────────────────────────────────────

def _rev_rows(cfg, data, n=3):
    """The most recent commit on each of the projects pushed to most recently.

    A revision block records what changed and when. This one is filled with the
    only change record this work actually has: the latest commit on each of the
    three projects touched most recently, its subject line, and the date it was
    authored. Every cell is measured and none of them can read N/A while the
    data is healthy.

    The version this replaced letters a revision LETTER against a repository
    NAME, a ZONE that only resolved for parts drawn on the BOM sheet, and a date
    on the first row only, because the events feed dates one push and not the
    rest. On a normal day that table drew N/A in five of its twelve cells. A
    table that cannot fill itself is not a record, it is a picture of one, and
    the whole claim of this drawing set is that its figures are real.

    Rows short of `n` come back as None and draw as a ruled, voided row, which
    is what a drawing does with a revision block it has not filled yet.
    """
    rows = []
    for rec in (data.get("revisions") or [])[:n]:
        repo = str(rec.get("repo") or "").strip()
        message = str(rec.get("message") or "").strip()
        at = _datestr(rec.get("at"))
        # Partial rows are dropped rather than dashed. A row is one commit, and
        # a commit with no message or no date is a parse failure, not a commit.
        if not repo or not message or not at:
            continue
        rows.append((repo, message, at))
    while len(rows) < n:
        rows.append(None)
    return rows


def _strip_fields(cfg, data):
    """The boxed fields under the title block, as (key, value, width weight).

    What a title block strip is for is telling a reader the things they would
    otherwise have to ask: who drew it, what it is, how current it is. The
    version this replaced carried DRAWN BY, REV, SHEET 1 OF 6, DATE, SCALE NONE
    and UNITS UTC. Four of those six are drafting furniture with no answer on a
    profile page: the scale of a person is not a quantity, the sheet number is
    already lettered in the corner of every sheet, and the revision letter was
    bumped by hand and therefore meant only that somebody remembered to bump it.

    These five all say something, and three of the five are measured rather than
    written down: the part counts come off the bill of materials, the push date
    off the API, and the build date off the clock the build ran on.

    The push is lettered as a date and not as an age. An age is wrong as soon
    as time passes, and it changed the bytes of the sheet on every run.
    """
    ident = cfg.get("identity") or {}
    projects = cfg.get("projects") or []
    done = sum(1 for p in projects
               if str(p.get("status") or "").upper() == "QUALIFIED")

    lp = data.get("last_push") or {}

    return (
        ("STATUS", str(ident.get("status") or DASH), 2.3),
        ("BASED IN", str(ident.get("location") or DASH), 1.7),
        ("PROJECTS", f"{len(projects)} LISTED, {done} DONE"
         if projects else DASH, 1.6),
        ("LAST PUSH", _datestr(lp.get("at")) or DASH, 1.1),
        ("BUILT", _datestr(data.get("generated_at")) or DASH, 1.4),
    )


def _titleblock(cfg, data, t):
    W = 900
    ident = cfg.get("identity") or {}
    x0, x1 = 26, 874

    out = ""

    # ── who the drawing is by ───────────────────────────────────────────────
    #
    # There is no line of URLs under the tagline any more. There used to be one
    # lettering "github.com/henrykanaskie · henrykanaskie.com", and it looked
    # like two links and was neither: a sheet is served through <img>, so
    # nothing drawn inside one is clickable. It read as a broken link rather
    # than as a caption. The chip rail immediately under this sheet carries the
    # same two destinations as real anchors, which is where they belong.
    name = str(ident.get("name") or DASH)
    nsize = _fit_size(name, x1 - x0, 36, 0.10, floor=16)
    name_base = 92
    out += _g(D_LETTER, text(x0, name_base, name.upper(), t, size=nsize,
                             weight=700, track=nsize * 0.10), dur=0.55)

    y = name_base + 24
    title = str(ident.get("title") or "").strip()
    if title:
        out += _g(D_LETTER + 0.10,
                  caps(x0, y, _fit(title, x1 - x0, 11, 1.4), t, size=11,
                       track=1.4, color="soft"))
        y += 20
    tagline = str(ident.get("tagline") or "").strip()
    if tagline:
        out += _g(D_LETTER + 0.16,
                  text(x0, y, _fit(tagline, x1 - x0, 9), t, size=9,
                       color="soft"))
        y += 16

    # ── revision history, across the full width ─────────────────────────────
    #
    # It used to sit in a right-hand column beside the name, which left the
    # DESCRIPTION cell 150px wide. A commit subject does not fit in 150px, and
    # the column only ever held a repository name because that was the longest
    # thing that would go in. Given the whole measure it holds a real message,
    # which is what makes the table worth drawing at all.
    y += 30
    desc_x = x0 + 168
    desc_r = x1 - 96
    rrow_h = 23
    out += _g(D_LETTER,
              caps(x0, y, "PROJECT", t, size=7, track=1.1)
              + caps(desc_x, y, "LATEST COMMIT", t, size=7, track=1.1)
              + caps(x1, y, "DATE", t, size=7, track=1.1, anchor="end"))
    rule_y = y + 7
    out += _drawn_rule(x0, rule_y, x1, rule_y, t, D_RULE, w=1.4, color="rule")

    rows = _rev_rows(cfg, data)
    for i, row in enumerate(rows):
        ry = rule_y + (i + 1) * rrow_h - 7
        d = D_DATA + i * 0.09
        if i:
            out += _g(D_RULE + 0.1,
                      rule(x0, ry - 16, x1, ry - 16, t, w=0.6, opacity=0.7))
        if row is None:
            # An unfilled revision block is not blank on a real sheet. It is
            # ruled and voided, waiting for the next issue.
            out += _g(d, text(x0, ry, DASH, t, size=9, color="faint")
                      + text(desc_x, ry, DASH, t, size=9, color="faint")
                      + text(x1, ry, DASH, t, size=8.5, color="faint",
                             anchor="end"))
            continue
        repo, message, date = row
        out += _g(d, text(x0, ry, _fit(repo, desc_x - x0 - 14, 9), t, size=9,
                          weight=600))
        out += _g(d, text(desc_x, ry, _fit(message, desc_r - desc_x, 9), t,
                          size=9, color="soft"))
        out += _g(d, text(x1, ry, date, t, size=8.5, color="soft",
                          anchor="end"))
    y = rule_y + len(rows) * rrow_h + 22

    # ── the boxed field strip ───────────────────────────────────────────────
    strip_y = y
    strip_h = 38
    fields = _strip_fields(cfg, data)
    total = sum(f[2] for f in fields)
    out += _g(D_RULE + 0.2,
              f'<rect x="{x0-2}" y="{strip_y}" width="{x1-x0+4}" '
              f'height="{strip_h}" fill="none" stroke="{t["rule"]}" '
              f'stroke-width="1.2"/>')
    fx = x0 - 2
    for i, (key, val, weight) in enumerate(fields):
        fw = (x1 - x0 + 4) * weight / total
        if i:
            out += _g(D_RULE + 0.26,
                      rule(fx, strip_y, fx, strip_y + strip_h, t, w=1.0))
        out += _g(D_LETTER + 0.3 + i * 0.05,
                  field(fx, strip_y, fw, key, _fit(val, fw - 12, 10, 0.3), t))
        fx += fw

    H = strip_y + strip_h + 30            # clears the sheet number in the corner
    return sheet(W, H, t, out, label="TITLE BLOCK",
                 sheet_no=_sheet_no("titleblock"))


# ── tags on the part cards ───────────────────────────────────────────────────

# Drawn by parts.py in one muted colour rather than keyed to the language
# palette, because on the same card a hatch in those colours means a language.
FOCUS_SIZE = 7.4
FOCUS_TRACK = 0.9
FOCUS_PAD = 8           # each side of the tag lettering
FOCUS_H = 17
FOCUS_GAP = 7           # between tags on a row


# ── sheet 2: material composition ────────────────────────────────────────────

# The least height the sheet is drawn at, however short its legend is.
SIDE_MIN_H = 248


def _composition_note(cfg) -> str:
    """The footnote saying how the mix was counted, for whichever mode is set."""
    by_bytes = str((cfg.get("languages") or {}).get("weighting")
                   or "equal").lower() == "bytes"
    how = "weighted by bytes" if by_bytes else "each repo weighted equally"
    return f"{how} · generated and vendored excluded"


def _composition(cfg, data, t):
    W = 900
    x0, x1 = 26, 874
    langs = list(data.get("languages") or [])
    lcfg = cfg.get("languages") or {}
    try:
        min_share = float(lcfg.get("min_share") or 0.0)
    except (TypeError, ValueError):
        min_share = 0.0
    try:
        show = int(lcfg.get("show") or 6)
    except (TypeError, ValueError):
        show = 6

    kept = [(str(n), float(s)) for n, s in langs
            if s is not None and float(s) >= min_share][:show]
    # Whatever the filters cut is still part of the material, so it is drawn as
    # a remainder segment rather than quietly renormalising the bar to 100%.
    #
    # Conditioned on `langs`, not on `kept`, and that distinction is the whole
    # point: with no language data at all, a remainder computed from an empty
    # `kept` comes out as 1.0 and the card draws a full bar reading OTHER 100%.
    # That is a fabricated measurement. It is the exact failure this sheet
    # exists to make impossible. No data must reach the voided-field branch
    # below.
    # Languages that arrived but all fell under min_share are a different case:
    # there really is material, it is really all in the tail, and OTHER 100% is
    # then the honest answer.
    rest = max(0.0, 1.0 - sum(s for _n, s in kept)) if langs else 0.0
    segments = kept + ([("OTHER", rest)] if rest > 0.005 else [])

    defs = ""
    for i, (name, _s) in enumerate(segments):
        c = t["faint"] if name == "OTHER" else _lang_color(cfg, name, t,
                                                           spare_at=i)
        defs += defs_hatch(i, c, angle=HATCH_ANGLES[i % len(HATCH_ANGLES)],
                           gap=5, w=1.0)

    bar_y, bar_h = 56, 26
    out = ""
    if not segments:
        out += _nodata(x0, bar_y, x1 - x0, bar_h + 10, t,
                       label="NO LANGUAGE DATA")
        legend_y = bar_y + bar_h + 46
    else:
        out += _g(D_RULE, f'<rect x="{x0}" y="{bar_y}" width="{x1-x0}" '
                          f'height="{bar_h}" fill="{t["fill"]}" '
                          f'stroke="{t["rule"]}" stroke-width="1"/>')
        sx = float(x0)
        for i, (name, share) in enumerate(segments):
            sw = (x1 - x0) * share
            c = t["faint"] if name == "OTHER" else _lang_color(cfg, name, t,
                                                               spare_at=i)
            out += _g(D_DATA + i * 0.10,
                      _grow_bar(sx, bar_y, sw, bar_h, f"url(#h{i})",
                                D_DATA + i * 0.10, stroke=c, sw=0.9))
            sx += sw
        # Dimension the whole run with the corpus it was measured over.
        out += _g(D_DATA + 0.5,
                  dim(x0, x1, bar_y + bar_h + 20, _bytes(data.get("total_bytes")),
                      t))
        legend_y = bar_y + bar_h + 58

    repos, since = data.get("repos"), data.get("since_year")
    meta = " · ".join(s for s in (
        f"{repos} REPOS" if repos else "",
        f"SINCE {since}" if since else "") if s)
    if meta:
        out += _g(D_LETTER + 0.2, caps(x0, legend_y, meta, t, size=7, track=1.1))
    legend_y += 18

    # Legend in two columns: the swatch carries the hatch, so the legend keys
    # the bar by pattern and not only by colour.
    col_w = (x1 - x0 - 14) / 2
    rows = (len(segments) + 1) // 2
    for i, (name, share) in enumerate(segments):
        cx = x0 + (i % 2) * (col_w + 14)
        ry = legend_y + (i // 2) * 19
        c = t["faint"] if name == "OTHER" else _lang_color(cfg, name, t,
                                                           spare_at=i)
        d = D_DATA + 0.35 + i * 0.05
        out += _g(d, f'<rect x="{cx:.1f}" y="{ry-9:.1f}" width="15" '
                     f'height="11" fill="url(#h{i})" stroke="{c}" '
                     f'stroke-width="0.9"/>')
        out += _g(d, text(cx + 21, ry, _fit(name, col_w - 66, 8.6), t,
                          size=8.6))
        out += _g(d, text(cx + col_w, ry, _pct(share, 1), t, size=8.6,
                          color="soft", anchor="end"))

    foot_y = legend_y + max(0, rows - 1) * 19 + 24
    out += _g(D_LETTER + 0.45,
              text(x0, foot_y,
                   _composition_note(cfg), t, size=6.9, color="faint"))

    H = max(SIDE_MIN_H, int(foot_y + 28))
    return sheet(W, H, t, out, defs=defs, label="MATERIAL COMPOSITION",
                 sheet_no=_sheet_no("composition"))


# ── link chips ───────────────────────────────────────────────────────────────
#
# A sheet is served through <img>, and an <img> is inert: no link inside an SVG
# is clickable once GitHub renders it that way. Inline <svg>, <object> and
# <map>/<area> are all removed by GitHub's HTML sanitiser, so none of them can
# carry a link either. What does survive is an <a> wrapping a <picture>, and two
# of those set side by side with no whitespace between them stay touching.
#
# So a link is its own small drawing. Each chip is one SVG, anchored in the
# markdown, and a row of them tiles into a strip that belongs to the drawing
# instead of a line of default-font markdown links sitting underneath it.
#
# Padding is baked into each chip rather than added between them, because the
# markdown emits them with no separating whitespace and there is nowhere else
# for the gap to come from.

CHIP_H = 30
CHIP_GAP = 5        # half-gap per side, so neighbours sit CHIP_GAP * 2 apart
CHIP_TEXT = 9.5
CHIP_TRACK = 1.1

# A phone gets a different chip. The full row is 680 to 739 wide and GitHub's
# README column on a 375pt phone is 293, so desktop chips wrap one or two to a
# line at whatever width each label happens to be, which reads as debris.
#
# The phone chip keeps the full label and takes the whole column instead, one
# per line. Equal-width tiles were tried first and the labels had to shrink to
# their designators to fit, which cost the reader the repository name for the
# sake of a grid. The longest name is ML_QUANTITATIVE_RESEARCH: any tile wide
# enough to hold it is already most of a 293px column, so one per line is what
# the content was going to force anyway. Stacked full-width rows also read as a
# parts list, which is what this is.
#
# <picture> takes a max-width media query and GitHub's sanitiser keeps it, which
# is the only reason any of this is possible.
CHIP_NARROW_TEXT = 10.5
CHIP_BREAK = 500      # px; below this the compact chips are served
PHONE_COL = 293       # README column on a 375pt phone, measured
CHIP_NARROW_W = 280   # inside PHONE_COL, and scales down on a smaller one


def chip_width(label: str, *, accent: bool = False) -> float:
    """Total advance of a chip, padding and arrow included."""
    w = _w(str(label).upper(), CHIP_TEXT, CHIP_TRACK)
    return CHIP_GAP * 2 + 13 + w + 15 + (5 if accent else 0)


def chip(label: str, t: dict, *, accent: str | None = None,
         compact: bool = False, width: int = CHIP_NARROW_W) -> str:
    """One clickable-looking tag, drawn to match the sheets.

    `accent` is a colour for the left edge bar, used by the repository chips so
    a part's chip carries the same material colour as its BOM row. `compact`
    draws the fixed width phone variant: centred label, no arrow.
    """
    if compact:
        return _chip_compact(str(label).upper(), t, accent=accent, width=width)
    label = str(label).upper()
    bar = 5 if accent else 0
    inner_x = CHIP_GAP + bar
    tw = _w(label, CHIP_TEXT, CHIP_TRACK)
    w = chip_width(label, accent=bool(accent))
    y0, h = 1.0, CHIP_H - 2

    body = (f'<rect x="{CHIP_GAP}" y="{y0}" width="{w - CHIP_GAP * 2:.1f}" '
            f'height="{h}" rx="2" fill="{t["ground"]}" stroke="{t["rule"]}" '
            f'stroke-width="1"/>')
    if accent:
        # Clipped to the chip so the bar keeps the rounded left corners.
        body += (f'<clipPath id="cc"><rect x="{CHIP_GAP}" y="{y0}" '
                 f'width="{w - CHIP_GAP * 2:.1f}" height="{h}" rx="2"/></clipPath>'
                 f'<rect x="{CHIP_GAP}" y="{y0}" width="{bar}" height="{h}" '
                 f'fill="{accent}" clip-path="url(#cc)"/>')
    body += caps(inner_x + 7, CHIP_H / 2 + 3.4, label, t, size=CHIP_TEXT,
                 track=CHIP_TRACK, color="ink")
    # The arrow is the only thing saying "this goes somewhere", since a drawing
    # has no hover state and the sheet cannot underline anything.
    body += text(inner_x + 7 + tw + 7, CHIP_H / 2 + 3.6, "\u2192", t,
                 size=10, color="accent")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" '
            f'height="{CHIP_H}" viewBox="0 0 {w:.1f} {CHIP_H}" '
            f'font-family="{bp.MONO}" role="img">{body}</svg>')


def _chip_compact(label: str, t: dict, *, accent: str | None = None,
                  width: int = CHIP_NARROW_W) -> str:
    """The phone chip: one full-column row, full label, arrow at the right.

    Left aligned rather than centred, because stacked rows of centred text read
    as a poster and stacked rows of left aligned text read as a list.
    """
    w, bar = int(width), (5 if accent else 0)
    y0, h = 1.0, CHIP_H - 2
    inner = CHIP_GAP + bar
    right = w - CHIP_GAP
    size = CHIP_NARROW_TEXT
    avail = right - (inner + 9) - 18
    label = _fit(label, avail, size, 0.6)

    body = (f'<rect x="{CHIP_GAP}" y="{y0}" width="{w - CHIP_GAP * 2}" '
            f'height="{h}" rx="2" fill="{t["ground"]}" stroke="{t["rule"]}" '
            f'stroke-width="1"/>')
    if accent:
        body += (f'<clipPath id="cn"><rect x="{CHIP_GAP}" y="{y0}" '
                 f'width="{w - CHIP_GAP * 2}" height="{h}" rx="2"/></clipPath>'
                 f'<rect x="{CHIP_GAP}" y="{y0}" width="{bar}" height="{h}" '
                 f'fill="{accent}" clip-path="url(#cn)"/>')
    body += caps(inner + 9, CHIP_H / 2 + 3.4, label, t, size=size, track=0.6,
                 color="ink")
    body += text(right - 9, CHIP_H / 2 + 3.6, "\u2192", t, size=10.5,
                 color="accent", anchor="end")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" '
            f'height="{CHIP_H}" viewBox="0 0 {w} {CHIP_H}" '
            f'font-family="{bp.MONO}" role="img">{body}</svg>')


def blank_rail(t: dict) -> str:
    """A one pixel transparent rail, served to phones.

    The rail is a label and a leader, which is furniture worth having on a wide
    row and pure obstruction on a narrow one: it would take a whole tile slot
    and push the grid out of alignment. There is no way to drop an element with
    a media query, so the phone gets a rail that is effectively not there.
    """
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1" '
            f'height="{CHIP_H}" viewBox="0 0 1 {CHIP_H}" role="presentation"/>')


def link_chips(cfg: dict) -> list:
    """The chips under the title block: where to go from here."""
    ident = cfg.get("identity") or {}
    site = str(ident.get("website") or "")
    user = str(ident.get("github") or "")
    out = []
    if site:
        out.append(("site", site.split("//")[-1].rstrip("/"), "SITE", site, None))
    if user:
        out.append(("repos", "repositories", "REPOS",
                    f"https://github.com/{user}?tab=repositories", None))
    out.append(("setup", "how this is built", "SETUP", "SETUP.md", None))
    out.append(("source", "the source of truth", "CONFIG", "data/profile.toml",
                None))
    return out


# A chip row left on its own floats in the middle of the page, belonging to
# neither the sheet above nor the one below. A label and a short leader fixes
# that, which is what a drawing would do anyway.
#
# What does NOT work is padding the row out to the sheet width. A sheet is one
# image and scales down to whatever the container is: GitHub's README column is
# 846 CSS pixels, so a 900 wide sheet renders at 846. A row of small images does
# not scale, it wraps, so a row built to total 900 breaks onto two lines and the
# trailing rule lands alone on the second one. Measured on the live profile, a
# row built to 900 wrapped as 679 + 220.
#
# So there is no trailing rule and the row is deliberately narrower than the
# sheet. It has to survive wrapping anyway, because on a phone it will wrap no
# matter what it totals, and a row of chips flowing onto a second line reads
# fine as long as no rule fragment goes with them.
#
# The rail is a plain <img>, not an anchor. Only the chips are links.


def chip_rail(width: float, t: dict, *, label: str = "") -> str:
    """A rule segment that pads a chip row out to the sheet width.

    Transparent: it sits on the page ground, not on a card ground, so filling it
    would draw a visible box edge where the drawing wants a bare line.
    """
    width = max(1.0, float(width))
    y = CHIP_H / 2
    body = ""
    x = 0.0
    if label:
        body += caps(2, y + 3.2, label, t, size=7.5, track=1.3, color="faint")
        x = _w(str(label).upper(), 7.5, 1.3) + 10
    if width - x > 4:
        body += rule(x, y, width - 2, y, t, color="rule", w=1.0, opacity=0.8)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" '
            f'height="{CHIP_H}" viewBox="0 0 {width:.1f} {CHIP_H}" '
            f'font-family="{bp.MONO}" role="presentation">{body}</svg>')


def rail_width(label: str) -> float:
    """Width of the leading rail: the label plus a short leader stub.

    Fixed, and short. It does not stretch to fill the row, because the row has
    no fixed width to fill.
    """
    return _w(str(label).upper(), 7.5, 1.3) + 34 if label else 0.0


def row_width(specs: list, label: str) -> float:
    """Total advance of a chip row, for checking it clears the README column."""
    return rail_width(label) + sum(
        chip_width(lab, accent=bool(acc)) for _s, lab, _sh, _h, acc in specs)


# ── narrow sheets ────────────────────────────────────────────────────────────
#
# A sheet is 900 wide and GitHub's README column on a 375pt phone is 293, so a
# phone scales the whole drawing to a third of its size and the body lettering
# lands around 5px. Legible on paper, not on a phone.
#
# So each sheet has a second layout drawn at NARROW_W, reflowed rather than
# scaled: columns become stacked blocks, panels become rows. Served by the same
# max-width <picture> query as the chips.
#
# NARROW_W is 300 because the phone column is 293. Slightly over means a phone
# scales it by 0.98 rather than upscaling a smaller drawing into blur, and a
# 320pt phone still only takes it to 0.82.
#
# A card with no narrow layout falls back to its wide one. That is a real
# fallback, not a placeholder: it keeps the set renderable while the layouts are
# written one at a time.

NARROW_W = 300
NARROW_INSET = 8


_NARROW_RENDERERS: dict = {}


_RENDERERS = {
    "titleblock": _titleblock,
    "composition": _composition,
}


def render(name: str, cfg: dict, data: dict, t: dict, *,
           narrow: bool = False) -> str:
    """Render one card as a complete SVG document.

    `name` is one of CARDS, `cfg` the parsed profile.toml, `data` the payload
    from sources.py (any value may be None or empty), and `t` one of
    blueprint.GROUNDS. `narrow` asks for the phone layout, falling back to the
    wide one where no phone layout exists yet.
    """
    if name not in _RENDERERS:
        raise ValueError(f"unknown card {name!r}; expected one of {CARDS}")
    fn = _NARROW_RENDERERS.get(name) if narrow else None
    return (fn or _RENDERERS[name])(cfg or {}, data or {}, t)


def has_narrow(name: str) -> bool:
    """Whether `name` has its own phone layout rather than falling back."""
    return name in _NARROW_RENDERERS


# The phone layouts live in their own module. They are a second full set of
# layouts, not a tweak of these.
#
# It does `import cards` and reaches helpers through the module at call time
# rather than `from cards import ...` at import time, because this import runs
# while cards is still being defined and a from-import would bind names that do
# not exist yet.
import narrow as _narrow  # noqa: E402

_NARROW_RENDERERS.update(_narrow.RENDERERS)
