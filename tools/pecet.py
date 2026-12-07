"""Vyrenderuje zlatou voskovou pečeť (pecet.webp) z výškové mapy s nasvícením.

Monogram se bere z monogram.webp (tools/jmena.py). Spuštění z kořene repa (Pillow):
    python tools/pecet.py
"""
import math
import random
from PIL import Image, ImageFilter

N = 800            # pracovní rozlišení, výstup je zmenšený (vyhlazení hran)
OUT = 480
C = N / 2
R = 372
random.seed(11)


def hladky(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def sum_(bunky):
    """Šum v rozsahu -1..1 s velikostí zrna N / bunky."""
    m = Image.new('L', (bunky, bunky))
    m.putdata([random.randint(0, 255) for _ in range(bunky * bunky)])
    return [(v - 127.5) / 127.5 for v in m.resize((N, N), Image.BICUBIC).tobytes()]


def okraj(uhel):
    """Poloměr vylitého vosku v daném směru – nepravidelný, s několika výběžky."""
    r = (1 + .022 * math.sin(3 * uhel + 1.3) + .016 * math.sin(5 * uhel + 4.1)
         + .010 * math.sin(9 * uhel + .6) + .005 * math.sin(17 * uhel + 2.2))
    for stred, vyska, sirka in ((0.55, .045, .22), (2.5, .030, .30), (-1.9, .038, .18)):
        d = math.atan2(math.sin(uhel - stred), math.cos(uhel - stred))
        r += vyska * math.exp(-(d / sirka) ** 2)
    return R * r / 1.05


# monogram doprostřed
mono = Image.open('monogram.webp').getchannel('A')
sirka = round(R * 1.0)
mono = mono.resize((sirka, round(mono.height * sirka / mono.width)), Image.LANCZOS)
vrstva = Image.new('L', (N, N), 0)
vrstva.paste(mono, (round(C - mono.width / 2), round(C - mono.height / 2)))
m_ostry = vrstva.filter(ImageFilter.GaussianBlur(1.2)).tobytes()
m_reliéf = vrstva.filter(ImageFilter.GaussianBlur(4.5)).tobytes()

hrubý, stredni, jemny, zrno = sum_(7), sum_(22), sum_(90), sum_(320)

H = [0.0] * (N * N)
D = [9.0] * (N * N)
S = [0.0] * (N * N)   # 1 = uvnitř otisku razidla
for y in range(N):
    for x in range(N):
        i = y * N + x
        dx, dy = x - C, y - C
        r = math.hypot(dx, dy)
        uhel = math.atan2(dy, dx)
        d = r / okraj(uhel)
        D[i] = d
        if d >= 1:
            continue
        # zaoblená hrana a navalený val vytlačeného vosku
        h = 52 * (math.sqrt(max(0.0, 1 - ((d - .82) / .18) ** 2)) if d > .82 else 1)
        val = .80 + .018 * math.sin(4 * uhel + 2) + .012 * math.sin(7 * uhel)
        h += (20 + 7 * hrubý[i]) * math.exp(-((d - val) / .085) ** 2)
        # otisk razidla: o trochu mimo pravidelný kruh, vmáčknutý
        rs = R * .655 * (1 + .006 * math.sin(3 * uhel) + .004 * math.sin(11 * uhel))
        v = 1 - hladky(rs - 13, rs + 9, r)
        S[i] = v
        h = h * (1 - v) + 34 * v
        h += 9 * math.exp(-((r - rs * .86) / 7.5) ** 2)          # linka razidla
        h += 15 * m_reliéf[i] / 255                               # vystouplý monogram
        # nerovnosti vosku: venku víc, v otisku skoro hladko
        h += (1 - v) * (4.5 * hrubý[i] + 1.7 * stredni[i]) + (.8 * stredni[i] * v)
        h += .45 * jemny[i] + .12 * zrno[i]
        H[i] = h

RAMPA = [(0.00, (56, 34, 6)), (0.28, (112, 76, 20)), (0.50, (165, 124, 46)),
         (0.66, (196, 156, 72)), (0.82, (229, 196, 112)), (1.00, (252, 232, 170))]


def barva(t):
    t = max(0.0, min(1.0, t))
    for (a, ca), (b, cb) in zip(RAMPA, RAMPA[1:]):
        if t <= b:
            k = (t - a) / (b - a)
            return [ca[j] + (cb[j] - ca[j]) * k for j in range(3)]
    return list(RAMPA[-1][1])


def jednotkovy(v):
    n = math.sqrt(sum(c * c for c in v))
    return [c / n for c in v]


L = jednotkovy((-.55, -.68, .52))
P = jednotkovy((L[0], L[1], L[2] + 1))
L2 = jednotkovy((.7, .55, .45))      # slabý odraz zprava zdola

data = bytearray(N * N * 4)
for y in range(1, N - 1):
    for x in range(1, N - 1):
        i = y * N + x
        if D[i] >= 1:
            continue
        nx = -(H[i + 1] - H[i - 1]) * .5
        ny = -(H[i + N] - H[i - N]) * .5
        n = 1 / math.sqrt(nx * nx + ny * ny + 1)
        nx, ny, nz = nx * n, ny * n, n
        dif = max(0.0, nx * L[0] + ny * L[1] + nz * L[2])
        odraz = max(0.0, nx * L2[0] + ny * L2[1] + nz * L2[2])
        lesk = max(0.0, nx * P[0] + ny * P[1] + nz * P[2])
        t = .13 + .86 * dif + .10 * odraz
        t += .055 * hrubý[i] + .035 * stredni[i] + .012 * zrno[i]
        t -= .06 * (x - C + y - C) / N                      # celkový přechod světla
        t -= .10 * math.exp(-((D[i] - .70) / .035) ** 2) * (1 - S[i])   # stín v rýze kolem otisku
        c = barva(t)
        patina = 1 - .52 * m_ostry[i] / 255                 # tmavší monogram kvůli čitelnosti
        s = lesk ** 30 * .70 + lesk ** 7 * .12
        for j, svetlo in enumerate((255, 241, 200)):
            data[i * 4 + j] = round(min(255, max(0, c[j] * patina + (svetlo - c[j]) * s)))
        data[i * 4 + 3] = 255

obr = Image.frombytes('RGBA', (N, N), bytes(data))
obr.convert('RGBa').resize((OUT, OUT), Image.LANCZOS).convert('RGBA').save('pecet.webp', quality=88, method=6)
print('pecet.webp', obr.size, '->', OUT)
