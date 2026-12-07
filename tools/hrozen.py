"""Přegeneruje hrozen #strapec v index.html (linková kresba s překrývajícími se bobulemi, používají ho #reva a #vetev).

Spuštění z kořene repa: python tools/hrozen.py
"""
import io
import math
import random

random.seed(5)

# (x, y, poloměr) od horní řady dolů; pozdější bobule jsou vpředu a zakrývají dřívější
RADY = [(213, [128, 139, 150]), (219.5, [122, 133, 145, 157]), (228, [127, 139, 151, 161]),
        (236.5, [132, 144, 155]), (244.5, [137, 148, 156]), (253, [142, 151]), (261, [147])]
bobule = []
for y, xs in RADY:
    for x in random.sample(xs, len(xs)):
        bobule.append((x + random.uniform(-1.6, 1.6), y + random.uniform(-2, 2), random.uniform(5.9, 7.1)))


def viditelne(i):
    """Části obrysu bobule i, které nezakrývá žádná bobule před ní."""
    x, y, r = bobule[i]
    kroky = 72
    body = []
    for k in range(kroky):
        a = 2 * math.pi * k / kroky
        px, py = x + r * math.cos(a), y + r * math.sin(a)
        zakryt = any(math.hypot(px - bx, py - by) < br - .15 for bx, by, br in bobule[i + 1:])
        body.append(None if zakryt else (px, py))
    if all(body):
        return [f'M{x - r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0z']
    start = body.index(None)
    body = body[start:] + body[:start]
    useky, usek = [], []
    for b in body + [None]:
        if b:
            usek.append(b)
        else:
            if len(usek) > 2:
                useky.append('M' + 'L'.join(f'{px:.1f} {py:.1f}' for px, py in usek))
            usek = []
    return useky


d = ''.join(''.join(viditelne(i)) for i in range(len(bobule)))
# odlesky na několika bobulích vpředu
for x, y, r in bobule[::4]:
    d += f'M{x - r * .55:.1f} {y - r * .05:.1f}q{r * .08:.1f} {-r * .45:.1f} {r * .5:.1f} {-r * .55:.1f}'

# souřadnice jsou posunuté tak, že stopka hroznu leží v počátku
strapec = ('<g id="strapec" transform="translate(-141 -210)">'
           '<path d="M141 210c-5 1-9 2-12 3M141 210c5 1 8 3 10 4"/>'
           f'<path d="{d}" stroke-width=".95"/></g>')

s = io.open('index.html', encoding='utf-8', newline='').read()
a = s.index('<g id="strapec"')
b = s.index('</g>', a) + 4
s = s[:a] + strapec + s[b:]
io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
print(len(bobule), 'bobuli')
