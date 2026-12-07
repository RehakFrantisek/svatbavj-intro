"""Vykreslí jména a monogram z písma Andasia do průhledných obrázků.

Font je jen pro osobní použití a do repa nepatří, na web jdou pouze tyto obrázky.
Spuštění z kořene repa (potřebuje Pillow):
    python tools/jmena.py "cesta/k/Andasia Personal Use Only.ttf"
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = sys.argv[1]
SIZE = 460


def slozit(casti):
    """casti = [(text, měřítko, mezera před v násobcích SIZE, posun dolů)], společná účaří."""
    platno = Image.new('L', (SIZE * 10, SIZE * 4), 0)
    d = ImageDraw.Draw(platno)
    x, ucari = SIZE, SIZE * 2.4
    for text, meritko, mezera, dolu in casti:
        font = ImageFont.truetype(FONT, round(SIZE * meritko))
        x += mezera * SIZE
        d.text((x, ucari + dolu * SIZE), text, font=font, fill=255, anchor='ls')
        x += font.getlength(text)
    return platno.crop(platno.getbbox())


def ulozit(maska, barva, sirka, soubor, kryti=255):
    maska = maska.resize((sirka, round(maska.height * sirka / maska.width)), Image.LANCZOS)
    obr = Image.new('RGBA', maska.size, barva + (0,))
    obr.putalpha(maska.point(lambda v: v * kryti // 255))
    obr.save(soubor, **({'lossless': True} if soubor.endswith('.webp') else {}))
    print(soubor, obr.size)


jmena = slozit([('Valerie', 1, 0, 0), ('&', .72, .08, -.02), ('Josef', 1, .10, 0)])
ulozit(jmena, (0x14, 0x10, 0x12), 1400, 'jmena.webp')

monogram = slozit([('V', 1, 0, 0), ('&', .55, -.02, -.04), ('J', 1, .05, 0)])
# o něco silnější tah, ať je monogram na pečeti čitelný i v malé velikosti
from PIL import ImageFilter
silny = Image.new('L', (monogram.width + 40, monogram.height + 40), 0)
silny.paste(monogram, (20, 20))
silny = silny.filter(ImageFilter.MaxFilter(7))
ulozit(silny, (0x42, 0x26, 0x02), 600, 'monogram.webp')
ulozit(silny, (0xFF, 0xF4, 0xCD), 600, 'monogram-svetly.webp', kryti=150)
