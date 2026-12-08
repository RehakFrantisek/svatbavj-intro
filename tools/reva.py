"""Nakreslí vinnou révu (rytinový styl) a zapíše symboly #reva a #vetev do index.html.

Listy se zoubky a žilnatinou, šrafované bobule, dřevnatá větev a úponky. Co je vpředu,
zakrývá to za sebou (neviditelné linky se ořežou už tady, kresba pak sedí na libovolném podkladu).

Spuštění z kořene repa: python tools/reva.py
"""
import io
import math
import random


# ---------------------------------------------------------------- geometrie
def krivka(body, na_usek=10):
    """Catmull-Rom přes zadané body."""
    p = [body[0]] + body + [body[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(na_usek):
            t = k / na_usek
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                   + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    out.append(body[-1])
    return out


def delky(l):
    s = [0.0]
    for a, b in zip(l, l[1:]):
        s.append(s[-1] + math.dist(a, b))
    return s


def bod(l, s, d):
    """Bod a jednotková tečna ve vzdálenosti d po lomené čáře."""
    for i in range(1, len(l)):
        if s[i] >= d or i == len(l) - 1:
            a, b = l[i - 1], l[i]
            u = max(s[i] - s[i - 1], 1e-6)
            t = max(0, min(1, (d - s[i - 1]) / u))
            return ((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), ((b[0] - a[0]) / u, (b[1] - a[1]) / u))


def uvnitr(p, poly):
    x, y = p
    v = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) / (y2 - y1) * (x2 - x1):
            v = not v
    return v


def posun(x, y, uhel, mer, zrcadlo=1):
    c, s = math.cos(math.radians(uhel)), math.sin(math.radians(uhel))
    return lambda p: (x + mer * (p[0] * zrcadlo * c - p[1] * s), y + mer * (p[0] * zrcadlo * s + p[1] * c))


# ---------------------------------------------------------------- díly: (zákryt, [(šířka linky, lomená čára)])
def list_revy(x, y, uhel, vel, zrcadlo=1):
    """Řapík v (x, y), špička míří nahoru a otočí se o `uhel`; `vel` = délka listu."""
    T = posun(x, y, uhel, vel, zrcadlo)
    j = lambda p: (p[0] + random.uniform(-.025, .025), p[1] + random.uniform(-.025, .025))
    pul = [(.10, .13), (.31, .19), (.46, .05), (.33, -.09), (.54, -.12), (.68, -.34), (.50, -.38),
           (.27, -.45), (.40, -.62), (.27, -.74), (.14, -.80)]
    prava = [j(p) for p in pul]
    leva = [j((-a, b)) for a, b in pul]
    obrys = krivka([(0, .02)] + prava + [(0, -1.02)] + leva[::-1] + [(0, .02)], 12)

    # zoubkovaný okraj
    s = delky(obrys)
    zub, vyska = .082, .032
    n = int(s[-1] / .009)
    okraj = []
    for i in range(n + 1):
        d = s[-1] * i / n
        p, (tx, ty) = bod(obrys, s, d)
        faze = (d % zub) / zub
        h = vyska * (faze / .72 if faze < .72 else (1 - faze) / .28) - vyska * .45
        if min(d, s[-1] - d) < .1:
            h = 0
        okraj.append((p[0] + ty * h, p[1] - tx * h))

    linky = [(.85, okraj)]
    zily = [[(0, .0), (.012, -.30), (-.008, -.62), (0, -.93)],
            [(0, -.05), (.20, -.17), (.40, -.24), (.60, -.32)],
            [(0, -.05), (-.20, -.18), (-.40, -.23), (-.60, -.32)],
            [(0, -.01), (.16, .02), (.36, .06)],
            [(0, -.01), (-.16, .03), (-.36, .05)]]
    for k, z in enumerate(zily):
        z = krivka(z, 8)
        zs = delky(z)
        linky.append((.7, z))
        # druhá linka žíly u řapíku (stín)
        linky.append((.45, [(a + .016, b + .006) for (a, b), d in zip(z, zs) if d < zs[-1] * .62]))
        for t in ((.22, .40, .58, .75) if k < 3 else (.45,)):
            for strana in (-1, 1):
                p, (tx, ty) = bod(z, zs, zs[-1] * (t + (.06 if strana > 0 else 0)))
                a = math.radians(44 * strana)
                dx, dy = tx * math.cos(a) - ty * math.sin(a), tx * math.sin(a) + ty * math.cos(a)
                cara = [p]
                for i in range(1, 30):
                    d = i * .014
                    q = (p[0] + dx * d + tx * d * d * .8, p[1] + dy * d + ty * d * d * .8)
                    if not uvnitr(q, obrys):
                        break
                    cara.append(q)
                if len(cara) > 5:
                    linky.append((.45, cara[:int(len(cara) * .8)]))
        # šrafování podél jedné strany hlavních žil
        if k < 3:
            d = .07
            while d < zs[-1] * .6:
                p, (tx, ty) = bod(z, zs, d)
                nx, ny = (-ty, tx) if k != 2 else (ty, -tx)
                dl = random.uniform(.035, .085) * (1 - d / zs[-1] * .6)
                linky.append((.38, [(p[0] + nx * .015, p[1] + ny * .015),
                                    (p[0] + nx * (dl + .015) + tx * dl * .8, p[1] + ny * (dl + .015) + ty * dl * .8)]))
                d += .036
    # krátké stínování u zářezů a při okraji
    for stred in ((.31, -.10), (-.31, -.10), (.26, -.46), (-.26, -.46)):
        dx, dy = stred[0] * .5, (stred[1] + .05) * .5
        for i in range(-2, 3):
            a = (stred[0] - dy * i * .09, stred[1] + dx * i * .09)
            dl = .30 - .07 * abs(i)
            linky.append((.38, [a, (a[0] - dx * dl, a[1] - dy * dl)]))

    return [T(p) for p in obrys], [(w, [T(p) for p in l]) for w, l in linky if len(l) > 1]


def bobule(x, y, r, uhel):
    T = posun(x, y, uhel, r)
    kruh = lambda f, a0, a1, cx=0, cy=0: [(cx + f * math.cos(math.radians(a)), cy + f * 1.1 * math.sin(math.radians(a)))
                                          for a in range(a0, a1 + 1, 8)]
    obrys = kruh(1, 0, 360)
    linky = [(.8, obrys)]
    # srpek šrafování na spodní pravé straně, odlesk vlevo nahoře zůstává čistý
    for f, a0, a1 in ((.86, -24, 128), (.72, -8, 112), (.58, 8, 96), (.43, 24, 80)):
        linky.append((.42, kruh(f, a0, a1, -.03, -.03)))
    linky.append((.42, kruh(.55, 196, 252)))
    linky.append((1.1, [(.05, .55), (.11, .6)]))
    return [T(p) for p in obrys], [(w, [T(p) for p in l]) for w, l in linky]


def hrozen(x, y, mer, uhel=0):
    """Hrozen visící ze stopky v (x, y). Zadní bobule první."""
    T = posun(x, y, uhel, mer)
    rady = [(13, [-13, 0, 13]), (21, [-21, -7, 7, 20]), (31, [-17, -3, 11, 23]), (41, [-20, -8, 6, 17]),
            (51, [-12, 1, 13]), (61, [-8, 5, 12]), (71, [-3, 7]), (80, [2])]
    dily = [stonek([T((0, -2)), T((1, 10)), T((-1, 30)), T((1, 55))], 1.6 * mer, .8 * mer, kura=False)]
    for ry, xs in rady:
        for rx in random.sample(xs, len(xs)):
            p = T((rx + random.uniform(-2, 2), ry + random.uniform(-2.2, 2.2)))
            dily.append(bobule(p[0], p[1], random.uniform(6.6, 8.0) * mer, uhel + random.uniform(-18, 18)))
    return dily


def stonek(osa, s0, s1, kura=True):
    """Větvička: dvě hrany, výplň zakrývá to, co je za ní; u silnějších kresba kůry."""
    osa = krivka(osa, 16)
    s = delky(osa)
    leva, prava, kresba = [], [], []
    n = max(12, int(s[-1] / 2.5))
    for i in range(n + 1):
        d = s[-1] * i / n
        p, (tx, ty) = bod(osa, s, d)
        w = (s0 + (s1 - s0) * i / n) / 2 * (1 + .07 * math.sin(d * .23) + random.uniform(-.05, .05))
        leva.append((p[0] - ty * w, p[1] + tx * w))
        prava.append((p[0] + ty * w, p[1] - tx * w))
    linky = [(.85, leva), (.85, prava)]
    if kura:
        d = 3.0
        while d < s[-1] - 4:
            p, (tx, ty) = bod(osa, s, d)
            w = (s0 + (s1 - s0) * d / s[-1]) / 2
            o = random.uniform(-.15, .75)
            dl = random.uniform(3, 11)
            kresba = [(p[0] - ty * w * o + tx * k, p[1] + tx * w * o + ty * k) for k in (0, dl * .5, dl)]
            linky.append((.42, kresba))
            d += random.uniform(2.2, 4.5)
    return leva + prava[::-1], linky


def uponek(x, y, uhel, mer, zrcadlo=1):
    T = posun(x, y, uhel, mer, zrcadlo)
    cara = krivka([(0, 0), (9, -3), (18, -9), (22, -18)], 8)
    cx, cy = 15.5, -19.5
    for i in range(1, 46):
        a = math.radians(14 - i * 13)
        r = 6.7 * (1 - i / 56)
        cara.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return None, [(.75, [T(p) for p in cara])]


# ---------------------------------------------------------------- složení
def svg(dily):
    """Ořeže linky zakryté díly vpředu a poskládá cesty podle šířky tahu."""
    ramce = []
    for zakryt, _ in dily:
        if zakryt:
            xs, ys = [p[0] for p in zakryt], [p[1] for p in zakryt]
            ramce.append((min(xs), min(ys), max(xs), max(ys)))
        else:
            ramce.append(None)
    cesty = {}
    for i, (_, linky) in enumerate(dily):
        pred = [(dily[k][0], ramce[k]) for k in range(i + 1, len(dily)) if dily[k][0]]
        for sirka, cara in linky:
            husta = [cara[0]]
            for a, b in zip(cara, cara[1:]):
                n = max(1, int(math.dist(a, b) / 1.1))
                husta += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
            usek = []
            for p in husta + [None]:
                if p and not any(r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3] and uvnitr(p, z) for z, r in pred):
                    usek.append(p)
                    continue
                if len(usek) > 1:
                    cesty.setdefault(sirka, []).append(zjednodus(usek))
                usek = []
    out = ''
    for sirka in sorted(cesty):
        d = ''
        for cara in cesty[sirka]:
            body = [(round(a * 10), round(b * 10)) for a, b in cara]
            d += f'M{body[0][0] / 10:g} {body[0][1] / 10:g}l' + ' '.join(
                f'{(b[0] - a[0]) / 10:g} {(b[1] - a[1]) / 10:g}' for a, b in zip(body, body[1:]))
        out += f'<path stroke-width="{sirka}" d="{d.replace(" -", "-")}"/>'
    return out


def zjednodus(l, tol=.18):
    """Ramer–Douglas–Peucker."""
    if len(l) < 3:
        return l
    a, b = l[0], l[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    vzd = [abs(dx * (a[1] - p[1]) - dy * (a[0] - p[0])) / n if n > 1e-6 else math.dist(a, p) for p in l]
    i = max(range(len(l)), key=vzd.__getitem__)
    if vzd[i] <= tol:
        return [a, b]
    return zjednodus(l[:i + 1], tol)[:-1] + zjednodus(l[i:], tol)


def vetev():
    """viewBox 300 × 230: větev roste zprava, listy a hrozen visí dolů."""
    d = [list_revy(214, 40, -14, 34),
         uponek(158, 36, 150, 1.0), uponek(78, 40, 100, 1.1, -1), uponek(268, 40, 120, .8),
         stonek([(308, 18), (268, 24), (232, 46), (190, 44), (140, 30), (96, 34), (60, 58), (24, 62)], 8.5, 1.6),
         stonek([(243, 40), (241, 50), (244, 60)], 2.6, 1.6, False),
         list_revy(244, 60, 170, 72),
         stonek([(122, 30), (116, 42), (110, 50)], 2.4, 1.4, False),
         list_revy(110, 50, 204, 70, -1),
         stonek([(50, 63), (46, 74), (46, 80)], 1.8, 1.2, False),
         list_revy(46, 80, 150, 46),
         stonek([(196, 44), (188, 56), (187, 66)], 3.2, 2.0, False)]
    d += hrozen(187, 66, 1.32, 3)
    d.append(list_revy(212, 52, 116, 42, -1))
    return svg(d)


def reva():
    """viewBox 240 × 304 (od y = -4, ať horní lístek není seříznutý): réva stoupá zdola, hrozen visí vpravo."""
    d = [uponek(104, 150, 200, 1.1), uponek(128, 62, -20, 1.0), uponek(112, 252, 160, .9, -1),
         stonek([(116, 304), (108, 252), (122, 200), (104, 148), (102, 98), (124, 56), (134, 30)], 8, 1.6),
         stonek([(109, 218), (92, 208), (76, 194)], 2.8, 1.6, False),
         list_revy(76, 194, -66, 70),
         stonek([(103, 128), (124, 112), (142, 108)], 2.6, 1.5, False),
         list_revy(142, 108, 62, 66, -1),
         stonek([(102, 98), (86, 86), (74, 82)], 2.2, 1.4, False),
         list_revy(74, 82, -52, 52, -1),
         list_revy(133, 34, 14, 36),
         stonek([(117, 184), (138, 186), (152, 198)], 3.0, 2.0, False)]
    d += hrozen(152, 198, 1.0, -6)
    return svg(d)


def symbol(jmeno, box, obsah):
    return (f'<symbol id="{jmeno}" viewBox="{box}">\n'
            f'      <g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">{obsah}</g>\n'
            f'    </symbol>')


random.seed(8)
novy = symbol('reva', '0 -4 240 304', reva())
random.seed(21)
novy += '\n    <!-- větev do rohu: roste zprava, listy a hrozen visí dolů -->\n    ' + symbol('vetev', '0 0 300 230', vetev())

s = io.open('index.html', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
a = s.index('<defs>') + len('<defs>')
b = s.index('<symbol id="ozdoba"')
blok = '\n    <!-- vinná réva, rytinová kresba – generuje tools/reva.py, ručně neupravovat -->\n    ' + novy + '\n    '
s = s[:a] + blok.replace('\n', nl) + s[b:]
io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
print('index.html', len(s) // 1024, 'kB')
