#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole der Puppenstube, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: ein offenes Puppenhaus mit vier Zimmern und Dach.
Dokumentsymbol: dasselbe Haus kleiner auf einem Blatt mit Eselsohr und
zwei Blaettern dahinter.
Werkzeuge: 19x15-Bilder, unten als Zeichenbild (ein Buchstabe je Punkt).

Erzeugt Puppenstube/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BROWN, LGRAY, DGRAY, LBLUE, LCYAN, YELLOW, WHITE = 0, 6, 7, 8, 9, 11, 14, 15


def new(w, h):
    return [[T] * w for _ in range(h)]


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


GREEN, CYAN, RED, PINK, LGREEN = 2, 3, 4, 13, 10


def frame(img, x0, y0, x1, y1, c, f):
    rect(img, x0, y0, x1, y1, c)
    rect(img, x0 + 1, y0 + 1, x1 - 1, y1 - 1, f)


def house(img, x0, y0, w, h, detail):
    """offenes Puppenhaus von vorn in das Feld x0,y0,w,h"""
    x1, y1 = x0 + w, y0 + h
    rh = h * 34 // 100                          # Hoehe des Dachs
    ty = y0 + rh                                # Traufe
    cx = x0 + w // 2
    t = 2 if detail > 1 else 1
    # Dachraum und Dachschraegen
    for y in range(rh):
        d = (w // 2) * y // rh
        rect(img, cx - d, y0 + y, cx + d + 1, y0 + y + 1, YELLOW)
        e = 3 if detail > 1 else 2
        rect(img, cx - d - e + 1, y0 + y, cx - d + 1, y0 + y + 1, RED)
        rect(img, cx + d, y0 + y, cx + d + e, y0 + y + 1, RED)
    # vier Zimmer mit bunten Tapeten
    my = (ty + y1) // 2
    for i, (a, b, c, d, col) in enumerate(((x0, ty, cx, my, PINK), (cx, ty, x1, my, LCYAN),
                                           (x0, my, cx, y1, YELLOW), (cx, my, x1, y1, LGREEN))):
        rect(img, a, b, c, d, col)
    for y in (ty, my, y1 - t):
        rect(img, x0, y, x1, y + t, BROWN)
    for x in (x0, cx - t // 2, x1 - t):
        rect(img, x, ty, x + t, y1, BROWN)
    if not detail:
        rect(img, cx, y0 + 2, cx + 1, y0 + 4, LBLUE)
        return
    s = detail                                  # 1 klein, 2 gross
    # Dachfenster
    frame(img, cx - 2 * s, y0 + rh - 5 * s, cx + 2 * s + 1, y0 + rh - s, BROWN, LBLUE)
    # oben links: Bett
    fy = my
    rect(img, x0 + 2 + s, fy - 2 * s, x0 + 2 + 8 * s, fy, LBLUE)
    rect(img, x0 + 2 + s, fy - 3 * s, x0 + 2 + 3 * s, fy - 2 * s, WHITE)
    rect(img, x0 + 1 + s, fy - 4 * s, x0 + 2 + s, fy, BLACK)
    # oben rechts: Schrank
    frame(img, x1 - t - 5 * s, fy - 5 * s, x1 - t - s, fy, BLACK, BROWN)
    # unten links: Tisch mit Lampe darueber
    fy = y1 - t
    rect(img, x0 + 2 + 2 * s, fy - 3 * s, x0 + 2 + 8 * s, fy - 3 * s + 1, BLACK)
    rect(img, x0 + 2 + 3 * s, fy - 3 * s, x0 + 3 + 3 * s, fy, BLACK)
    rect(img, x0 + 2 + 7 * s, fy - 3 * s, x0 + 3 + 7 * s, fy, BLACK)
    lx = x0 + 2 + 5 * s
    rect(img, lx, my + t, lx + 1, my + t + s, BLACK)
    rect(img, lx - s, my + t + s, lx + s + 1, my + t + 2 * s, RED)
    # unten rechts: Haustuer
    frame(img, cx + 3 * s, fy - 5 * s, cx + 6 * s + 1, fy, BLACK, RED)
    if s > 1:
        img[fy - 5][cx + 6 * s - 2] = YELLOW


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    if W >= 64:
        house(img, 10, 1, 44, 38, 2)
    elif W >= 48:
        house(img, 7, 1, 34, 28, 1)
    elif W >= 32:
        house(img, 5, 0, 22, 20, 1)
    else:
        house(img, 1, 1, 13, 13, 0)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear, t = {
        64: (4, 8, 48, 31, 4, 6, 1), 48: (3, 6, 36, 23, 3, 5, 1),
        32: (2, 4, 25, 15, 2, 4, 0), 15: (0, 4, 11, 11, 2, 3, 0)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    w = {64: 26, 48: 20, 32: 16, 15: 7}[W]
    house(img, fx + (fw - w) // 2, fy + 2, w, fh - 3, 1 if W > 32 else 0)
    return img


# Werkzeugbilder: . durchsichtig, # schwarz, g dunkelgrau, h hellgrau,
# b blau, c hellblau, r rot, t tuerkis, o braun, w weiss, y gelb
CH = {'.': T, '#': BLACK, 'g': DGRAY, 'h': LGRAY, 'b': LBLUE, 'c': LCYAN,
      'r': 4, 't': 3, 'o': BROWN, 'w': WHITE, 'y': YELLOW}
TOOLS = {
 'GToolWall': """
...................
...................
...............oo..
...........oooo##..
.......oooo####....
...oooo####........
..o####............
...................
.ooooooooooooooooo.
.ooooooooooooooooo.
.#################.
...................
.r...............r.
.rrrrrrrrrrrrrrrrr.
.r...............r.""",
 'GToolRoom': """
...................
.ooooooooooooooooo.
.ooooooooooooooooo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooyyyyyyyyyyyyyoo.
.ooooooooooooooooo.
.ooooooooooooooooo.
...................""",
 'GToolDoor': """
.......ooooo.......
.......ooooo.......
.......ooooo.......
.......#...#.......
.......#...#.......
...r...#...#...r...
...rr..#...#..rr...
rrrrrrrrrrrrrrrrrrr
...rr..#...#..rr...
...r...#...#...r...
.......#...#.......
.......#...#.......
oooooooooooooooooo.
oooooooooooooooooo.
...................""",
 'GToolWindow': """
...................
..###############..
..#wwwwwwwwwwwww#..
..#wccccc#cccccw#..
..#wccccc#cccccw#..
..#wccccc#cccccw#..
..#wccccc#cccccw#..
..#w###########w#..
..#wccccc#cccccw#..
..#wccccc#cccccw#..
..#wccccc#cccccw#..
..#wwwwwwwwwwwww#..
..###############..
.#################.
...................""",
 'GToolSymbol': """
...................
....###########....
...#bbbbbbbbbbb#...
...#bbbbbbbbbbb#...
...#bbbbbbbbbbb#...
.###bbbbbbbbbbb###.
.#b#wwwww#wwwww#b#.
.#b#wwwww#wwwww#b#.
.#bb###########bb#.
.#bbbbbbbbbbbbbbb#.
.#bbbbbbbbbbbbbbb#.
.#################.
..##...........##..
..##...........##..
...................""",
 'GToolLamp': """
.........#.........
.........#.........
.......#####.......
......#rrrrr#......
.....#rrrrrrr#.....
....#rrrrrrrrr#....
....###########....
.......#yyy#.......
..y.....yyy.....y..
...y...........y...
.......y...y.......
.....y...y...y.....
....y....y....y....
.........y.........
...................""",
 'GToolDim': """
...................
.g...............g.
.g...............g.
.g...............g.
.g.....#..###....g.
.g....##..#......g.
.g.....#..##.....g.
.g.....#....#....g.
.g.....#.#.#.....g.
.gr.............rg.
.rrrrrrrrrrrrrrrrr.
rg.............r.g.
.g...............g.
...................
...................""",
 'GToolArea': """
...................
.ooooooooooooooooo.
.owwwwwwwwwwwwwwwo.
.owwww#www##wwwwwo.
.owww#w#ww#w#wwwwo.
.owww###ww##wwwwwo.
.owww#w#ww#w#wwwwo.
.owww#w#ww##wwwwwo.
.owwwwwwwwwwwwwwwo.
.owwwwwwwwwwwwwwwo.
.owrwwwwwwwwwwwrwo.
.owrrrrrrrrrrrrrwo.
.owrwwwwwwwwwwwrwo.
.ooooooooooooooooo.
..................."""}


def tool(txt):
    rows = txt.strip('\n').split('\n')
    assert len(rows) == 15 and all(len(r) == 19 for r in rows), [len(r) for r in rows]
    return [[CH[c] if c != '.' else T for c in r] for r in rows]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole der Puppenstube (durchsichtig) */\n\n']
imgs = []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        imgs.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, txt in TOOLS.items():
    img = tool(txt)
    imgs.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'Puppenstube', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))

# Vorschau auf Weiss und Grau, vierfach vergroessert
W = sum(len(i[0]) * 4 + 12 for i in imgs)
prev = Image.new('RGB', (W, 360))
for r, bg in enumerate(((255, 255, 255), (170, 170, 170))):
    prev.paste(bg, (0, r * 180, W, r * 180 + 180))
    x = 6
    for i in imgs:
        im = Image.new('RGB', (len(i[0]), len(i)), bg)
        for yy, rw in enumerate(i):
            for xx, v in enumerate(rw):
                if v != T:
                    im.putpixel((xx, yy), GEOS[v])
        prev.paste(im.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, r * 180 + 8))
        x += im.width * 4 + 12
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'puppenstube-64x40.pcx'))
