# svatbavj.cz – úvodní pozvánka (Valerie & Josef, 26. 6. 2027)

Statická stránka, nic se nebuilduje. Zavřená obálka s voskovou pečetí: po klepnutí kamkoli na obálku se otevře chlopeň a vyjede papír; dalším klepnutím na obálku nebo na papír se zase zavře.
Bez JS je papír rovnou venku. Při `prefers-reduced-motion` se obálka otevře bez animace.

## Soubory
| soubor | co to je |
|---|---|
| `index.html` | stránka. Texty papíru jsou v bloku `ÚDAJE NA PAPÍRU` |
| `style.css` | vzhled (barvy jako proměnné nahoře) |
| `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` | ikonka (vosková pečeť s VJ) |
| `jmena.webp`, `monogram.webp` | jména (Parfumerie Script) a monogram (Andasia), generuje `tools/jmena.py` (změna jmen = přegenerovat) |
| `pecet.webp` | zlatá vosková pečeť s monogramem, generuje `tools/pecet.py` |
| réva v kresbě | symboly `#reva` a `#vetev` v `index.html`, generuje `tools/reva.py` |
| `en/index.html` | anglická verze (svatbavj.cz/en/), generuje `tools/en.py` z `index.html` – po každé změně `index.html` spustit znovu |
| `paper.webp` | papírová textura obálky |
| `vinarstvi.webp` | kresba vinařství na pozadí (průhledná) |
| `og.png` | náhled odkazu 1200×630 (WhatsApp, Messenger, iMessage, e-mail) |
| `DESIGN.md` | barvy, písma, rozměry, motivy na pozdější rozšíření |

`og:url` a `og:image` míří na `https://svatbavj.cz/`. Adresy musí být absolutní, jinak se náhled odkazu nezobrazí.

## Lokální náhled
```
python -m http.server 4330 --directory svatbavj-intro
```
Pak otevři http://localhost:4330/.

## Nasazení (Cloudflare Pages, zdarma)
1. dash.cloudflare.com → Workers & Pages → Create → Pages → **Upload assets** → nahraj obsah této složky.
2. Custom domains → `svatbavj.cz` a `www.svatbavj.cz`. Nejjednodušší je přesunout DNS domény na Cloudflare (u registrátora změnit NS). Když DNS zůstane u registrátora: CNAME `www` → `<projekt>.pages.dev` a pro holou doménu přesměrování nebo ALIAS/ANAME, pokud ho registrátor umí.
3. HTTPS se zapne samo.

Messenger a Facebook si náhled odkazu ukládají. Po změně `og.png` ho obnovíš přes https://developers.facebook.com/tools/debug/.

## Jak vznikly PNG
Screenshot pomocného HTML v headless Edge:
```
msedge --headless=new --hide-scrollbars --window-size=1200,630 --screenshot=og.png og.html
```
`og.html` = pozadí, réva, nadpis „Pozvánka na svatbu / Valerie & Josef / 26 | 06 | 2027“ vlevo a zavřená obálka s pečetí vpravo (styly ze `style.css`).
