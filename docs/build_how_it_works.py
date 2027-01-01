"""Draws docs/how-it-works.svg with the paper-figure library. Usage: python3 build_how_it_works.py out.svg"""
import os
import sys

sys.path.insert(0, os.environ.get("FIGLIB", os.path.expanduser("~/.claude/skills/paper-figure/scripts")))
from figlib import Fig, P, STRONG, LW, MONO, MUTED, INK  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "how-it-works.svg"
W, H = 514, 218
T, D = 8.0, 6.5                              # title, detail
M, SW, GAP, PW, PH = 5, 66, 12, 96, 64       # margin (white card), switch width, gap, panel width, panel height
X = [W - M - 4 * PW - 3 * GAP + k * (PW + GAP) for k in range(4)]
HEAD = [5, 108]                               # top of each strip's header
PY = [y + 27 for y in HEAD]                  # top of each strip's panels
RH, RG, RX = 11.4, 2.9, 5                    # rows inside panels: height, gap, side inset (three rows = 40)

f = Fig(W, H, "how Ad Blocker works")
with f.group("white card"):
    f.rect(0, 0, W, H, "#ffffff", "none")


def koala(cx, cy, size, on=True):
    """The toolbar icon, same geometry as Icon/icon.swift (1000 unit space, y up)."""
    k = size / 1000
    px, py = (lambda x: cx + (x - 500) * k), (lambda y: cy - (y - 480) * k)
    fur, ink = "#a9b2c9", "#231b3d"

    def oval(x, y, rx, ry, c):
        f._emit(f'<ellipse id="{f._id("e")}" cx="{px(x):.3f}" cy="{py(y):.3f}" rx="{rx*k:.3f}" ry="{ry*k:.3f}" '
                f'style="fill:{c};stroke:none"/>')

    with f.group(f"koala {'on' if on else 'off'}"):
        for s in (-1, 1):
            oval(500 + s * 330, 690, 185, 185, fur)
            if size > 20:
                oval(500 + s * 330, 690, 110, 110, "#ffd3de")
        oval(500, 440, 370, 370, fur)
        for s in (-1, 1):
            x, y, r = 500 + s * 200, 530, 109
            oval(x, y, r, r, "#ffffff")
            if on:
                oval(x - s * 13, y - 4, r * 0.62, r * 0.62, ink)
            else:
                d = r * 0.46
                f.path(f"M {px(x-d):.3f},{py(y-d):.3f} L {px(x+d):.3f},{py(y+d):.3f} "
                       f"M {px(x-d):.3f},{py(y+d):.3f} L {px(x+d):.3f},{py(y-d):.3f}", ink, r * 0.42 * k, cap="round")
        oval(500, 390, 90, 130, ink)
        mouth = (f"C {px(449):.3f},{py(141):.3f} {px(551):.3f},{py(141):.3f} {px(585):.3f},{py(205):.3f}" if on
                 else f"L {px(585):.3f},{py(205):.3f}")
        f.path(f"M {px(415):.3f},{py(205):.3f} {mouth}", ink, 40 * k, cap="round")


def rows(x, y, items):
    """items: (text, kind, mark). kind: plain | ad | ghost (an ad field that is normally absent). mark: tick, cross."""
    for j, (txt, kind, ok) in enumerate(items):
        yy = y + 6 + j * (RH + RG)
        fill, line, col = {"plain": ("#ffffff", P["grey"].line, P["grey"].dark), "ad": (P["red"].fill, P["red"].line, P["red"].dark),
                           "ghost": ("none", P["red"].line, P["red"].dark)}[kind]
        f.rect(x + RX, yy, PW - 2 * RX, RH, fill, line, LW["hair"], rx=0.8, dash="2,1.3" if kind == "ghost" else None)
        f.text(x + RX + 3, yy + RH / 2, txt, D, col, anchor="start", family=MONO)
        if ok is not None:
            f.check(x + PW - RX - 5 - (2.1 if ok else 1.5), yy + RH / 2, ok=ok)     # both centred on one axis


def detail(x, y, txt, role):
    f.text(x + PW / 2, y + PH - 8.5, txt, D, P[role].dark, style="italic")


def photo(x, y, w, h):
    f.rect(x, y, w, h, "#d9d9d9", "none")
    f.path(f"M {x+w*.09},{y+h*.85} L {x+w*.36},{y+h*.35} L {x+w*.55},{y+h*.65} L {x+w*.68},{y+h*.46} "
           f"L {x+w*.91},{y+h*.85} Z", "none", 0, "#ffffff")


def browser(x, y, ads):
    """A news page; the two ad slots are red, and empty space closes up without them."""
    bx, by, bw, bh = x + 18, y + 6, PW - 36, 40
    f.rect(bx, by, bw, bh, "#ffffff", P["grey"].line, LW["thin"], rx=1.5)
    f.path([(bx, by + 6), (bx + bw, by + 6)], P["grey"].line, LW["hair"])
    for j in range(3):
        f.circle(bx + 3.5 + j * 3.2, by + 3, 0.9, MUTED, "none")
    if ads:
        f.rect(bx + 4, by + 9, bw - 8, 8, P["red"].fill, P["red"].line, LW["hair"])
        f.text(bx + bw / 2, by + 13, "ad", D, P["red"].dark, weight="bold")
        photo(bx + 4, by + 20.5, 15, 9)
        f.text_lines(bx + 22, by + 21, 13, 3, gap=3)
        f.text_lines(bx + 4, by + 33, 31, 2, gap=3)
        f.rect(bx + bw - 21, by + 20.5, 17, 16.5, P["red"].fill, P["red"].line, LW["hair"])
        f.text(bx + bw - 12.5, by + 28.75, "ad", D, P["red"].dark, weight="bold")
    else:
        photo(bx + 4, by + 9, 22, 13)
        f.text_lines(bx + 30, by + 9.5, bw - 34, 5, gap=3)
        f.text_lines(bx + 4, by + 26, bw - 8, 4, gap=3)


def player(x, y):
    bx, by, bw, bh = x + 18, y + 6, PW - 36, 40
    dark = P["grey"].dark
    f.rect(bx, by, bw, bh, "#ffffff", P["grey"].line, LW["thin"], rx=1.5)
    f.rect(bx + 4, by + 4, bw - 8, 25, "#d9d9d9", "none")
    f.path(f"M {bx+bw/2-4},{by+10.5} V {by+22.5} L {bx+bw/2+7},{by+16.5} Z", "none", 0, dark)
    f.rect(bx + 4, by + 33.7, bw - 8, 1.6, "#d9d9d9", "none")
    f.rect(bx + 4, by + 33.7, 12, 1.6, dark, "none")
    f.circle(bx + 16, by + 34.5, 2, dark, "none")


def address(x, y):
    """Safari's address bar, with the part the extension adds below it."""
    bx, by, bw = x + RX, y + 6, PW - 2 * RX
    f.rect(bx, by, bw, 40, "#ffffff", P["grey"].line, LW["thin"], rx=1.5)
    f.rect(bx + 4, by + 4, bw - 8, 12, "#e6e6e6", "none", rx=6)
    f.text(bx + bw / 2, by + 10, "youtube.com/watch", D, P["grey"].dark, family=MONO)
    f.rect(bx + 4, by + 22, bw - 8, 13, STRONG["orange"], P["orange"].line, LW["thin"], rx=1)
    f.text(bx + bw / 2, by + 28.5, "+ pp=eAFgAQ==", D, P["orange"].dark, family=MONO, weight="bold")


def answer(x, y):
    """What YouTube sends back, as the data it is."""
    bx, by, bw = x + RX, y + 6, PW - 2 * RX
    f.page(bx, by, bw, 40, "#ffffff", P["grey"].line, fold=7, sw=LW["thin"])
    for j, (txt, wt) in enumerate((("video: {…}", "normal"), ("captions: {…}", "normal"), ("ads: none", "bold"))):
        f.text(bx + 6, by + 8.5 + j * 11.5, txt, D, P["grey"].dark, anchor="start", family=MONO, weight=wt)


def toolbar(x, y, w, on):
    """A piece of Safari's toolbar: back, forward and the koala button."""
    f.rect(x, y, w, 30, "#ffffff", P["grey"].line, LW["thin"], rx=3)
    for cx, d in ((x + 8, -1), (x + 16, 1)):
        f.path(f"M {cx-d*1.5},{y+11.5} L {cx+d*1.5},{y+15} L {cx-d*1.5},{y+18.5}", P["grey"].line, LW["main"], cap="round")
    koala(x + w - 18, y + 15, 26, on)


with f.group("switch"):
    f.header(M, M + SW, HEAD[0], 12, "toolbar", size=T)
    top, bot = PY[0], H - M
    f.panel(M, top, SW, bot - top, "orange", title="switch", title_size=T)
    half, cx = (bot - top) / 2, M + SW / 2
    for row, on, name, what in ((0, True, "on", "no ads"), (1, False, "off", "ads load")):
        y0 = top + row * half + (half - 52) / 2
        with f.group(f"toolbar {name}"):
            toolbar(M + 5, y0, SW - 10, on)
            f.text(cx, y0 + 38, name, T, P["orange"].dark, weight="bold")
            f.text(cx, y0 + 47.5, what, D, P["orange"].dark, style="italic")
    f.path([(M + 7, top + half), (M + SW - 7, top + half)], P["orange"].line, LW["hair"])

strips = [("every site", [("page", "grey"), ("requests", "blue"), ("313 rules", "orange"), ("clean page", "grey")]),
          ("YouTube", [("address", "orange"), ("answer", "grey"), ("last check", "orange"), ("player", "grey")])]
for s, (name, steps) in enumerate(strips):
    f.header(X[0], X[3] + PW, HEAD[s], 12, name, size=T)
    for k, (title, role) in enumerate(steps):
        n = s * 4 + k + 1
        with f.group(f"panel {n} {title}"):
            f.panel(X[k], PY[s], PW, PH, role, title=title, badge=n, title_size=T)
            if role == "orange":
                koala(X[k] + PW - 0.515 * 12, PY[s] - 7.5, 12)
    with f.group(f"arrows {name}"):
        for k in range(3):
            f.arrow([(X[k] + PW, PY[s] + PH / 2), (X[k + 1], PY[s] + PH / 2)], P[steps[k][1]].line)

y = PY[0]
with f.group("content 1 page with ads"):
    browser(X[0], y, True)
    detail(X[0], y, "wants its ads", "grey")
with f.group("content 2 requests"):
    rows(X[1], y, [("story.html", "plain", None), ("doubleclick.net", "ad", None), ("photo.jpg", "plain", None)])
    detail(X[1], y, "Safari, before loading", "blue")
with f.group("content 3 rules"):
    rows(X[2], y, [("story.html", "plain", True), ("doubleclick.net", "ad", False), ("photo.jpg", "plain", True)])
    detail(X[2], y, "applied by Safari", "orange")
with f.group("content 4 page without ads"):
    browser(X[3], y, False)
    detail(X[3], y, "ads never load", "grey")
y = PY[1]
with f.group("content 5 address"):
    address(X[0], y)
    detail(X[0], y, "asks for no ads", "orange")
with f.group("content 6 answer"):
    answer(X[1], y)
    detail(X[1], y, "from YouTube", "grey")
with f.group("content 7 script"):
    rows(X[2], y, [("video", "plain", True), ("adSlots", "ghost", False), ("adPlacements", "ghost", False)])
    detail(X[2], y, "if any slip in", "orange")
with f.group("content 8 player"):
    player(X[3], y)
    detail(X[3], y, "starts right away", "grey")

items = [("swatch", "orange", "Ad Blocker"), ("swatch", "blue", "Safari"), ("swatch", "grey", "website"),
         ("swatch", "red", "ad")]
marks = [(True, "loads"), (False, "stopped")]
gap, ly = 14, H - M - 4
widths = f.measure([(t, D, "Arial", "normal") for _, t in marks])
lx = W - M - sum(widths) - 2 * 8 - gap
f.legend(lx - gap - f.legend_width(items, D, gap), ly, items, size=D, gap=gap)
with f.group("legend marks"):
    for (ok, txt), tw in zip(marks, widths):
        f.check(lx, ly, ok=ok)
        f.text(lx + 8, ly, txt, D, INK, anchor="start")
        lx += 8 + tw + gap
f.save(OUT)
