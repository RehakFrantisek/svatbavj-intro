"""Vyrobí anglickou verzi en/index.html z index.html (svatbavj.cz/en/).

Stránka je stejná, jen anglické popisky a místo dvou vět „Invitation to follow“.
Po každé změně index.html spusť znovu z kořene repa: python tools/en.py
"""
import io
import os
import re

s = io.open('index.html', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'


def vymen(stare, nove, pocet=1):
    global s
    n = s.count(stare)
    assert n == pocet, (stare, n)
    s = s.replace(stare, nove)


vymen('<html lang="cs"', '<html lang="en"')
popis = 'Save the date – Valerie &amp; Josef, 26 June 2027, Vinařství Válkovi. Invitation to follow.'
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{popis}">', s)
s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{popis}">', s)
s = re.sub(r'<title>[^<]*</title>', '<title>Save the date · Valerie &amp; Josef · 26 June 2027</title>', s)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Save the date · Valerie &amp; Josef · 26 June 2027">', s)
s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="Valerie &amp; Josef, 26 June 2027 – an envelope sealed with a gold wax seal">', s)
vymen('content="https://svatbavj.cz/">', 'content="https://svatbavj.cz/en/">')
vymen('content="cs_CZ">', 'content="en_GB">')

# soubory leží o složku výš
for soubor in ('favicon.svg', 'favicon-32.png', 'apple-touch-icon.png', 'style.css', 'pecet.webp', 'vinarstvi.webp', 'jmena.webp'):
    s = re.sub(rf'(href|src)="{re.escape(soubor)}', rf'\1="../{soubor}', s)

vymen('alt="Kresba Vinařství Válkovi"', 'alt="Drawing of Vinařství Válkovi"')
vymen('Otevřít obálku', 'Open the envelope', 2)
vymen('Zavřít obálku', 'Close the envelope')
vymen(' lang="en">Save the date', '>Save the date')

# dvě věty -> Invitation to follow
s, n = re.subn(r'<div class="card__text">.*?</div>',
               '<div class="card__follow">' + nl +
               '        <svg class="card__orn" aria-hidden="true" focusable="false"><use href="#ozdoba"/></svg>' + nl +
               '        <p>Invitation to follow</p>' + nl +
               '      </div>', s, count=1, flags=re.S)
assert n == 1

os.makedirs('en', exist_ok=True)
io.open('en/index.html', 'w', encoding='utf-8', newline='').write(s)
print('en/index.html', len(s) // 1024, 'kB')
