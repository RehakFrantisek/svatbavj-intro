# Vzhled – svatba Valerie & Josef

Podklad pro pozdější „podrobnější“ web. Vychází z předlohy (vínové pozadí, pudrová obálka, bílý papír, krasopis)
a z palety `vino` šablony `templates/vinna-obalka` v repu wedding-web.

## Údaje
- Valerie & Josef, monogram **V&J**
- 26. 6. 2027 (na papíře `26|06|2027`)
- Vinařství Válkovi (Skuhrov 18, Velký Borek – Mělník; stejné místo jako ukázka Klára & Tomáš)
- Text z předlohy: „Tento den jsme si vybrali pro naši svatbu, na které bychom Vás rádi měli.
  Oficiální pozvánku na svatbu s podrobnějšími informacemi obdržíte následně.“
- Doména: svatbavj.cz

## Barvy
| role | hex | poznámka |
|---|---|---|
| pozadí | `#561018` | přesně `rgb(86, 16, 24)` |
| pozadí hluboké | `#3D0A12` | stíny, tmavý okraj pečeti |
| obálka (přední díl, chlopeň) | `#EAD5CD` | |
| obálka 2 (boční díly) | `#E0C6BC` | pravý díl ztmavený o 8 % |
| obálka 3 (vnitřek, rub chlopně) | `#D3B4A9` | |
| pečeť | `#7B1828` → světlá `#A3303F` | radiální přechod, okraj `#3D0A12` |
| zlato (linková kresba) | `#B48A3C`, světlé `#D9B76E` | |
| papír (karta) | `#FFFDFB` | s jemným šumem |
| papír (pozadí webu, sekce) | `#FBF8F4`, `#F4ECE5` | pro budoucí obsah |
| text | `#141012` na kartě, `#241618` jinde | tlumený `#6A5356` |
| akcent | `#5C1622` | |

Šum („papírová“ textura): SVG `feTurbulence`, baseFrequency .85, alfa .055, překrytý přes barvu.

## Písma (Google Fonts)
- **Pinyon Script** – jména a monogram na pečeti
- **Cormorant Garamond** 400/500 – datum (lining čísla), místo verzálkami s prostrkáním .2em
- **EB Garamond** (i kurzíva) – běžný text, text na papíře kurzívou

## Motivy
- Vinná réva (list, hrozen, úponky), zlatá linková kresba, tah 1.15, kulaté konce, `currentColor`.
  - pozadí stránky: dva rohy, krytí .3
  - vnitřek obálky: krytí .8
  - papír: dva rohy (vlevo nahoře, vpravo dole), krytí .17 (slabý motiv)
- Papír má tenký zlatý rámeček 9 px od kraje (zlato 45 %).
- Předloha má ve vnitřku obálky zlaté tulipány/květy; tady je místo nich réva (konzistentní se šablonou).
  Kdyby se měly použít květy, nakreslit je jako vlastní SVG ve stejném stylu.

## Rozměry a animace
- obálka: šířka `min(92vw, 540px)`, výška 0,66 × šířka; chlopeň 0,6 × výška
- pečeť: `clamp(60px, 15vw, 78px)`, sedí na špičce chlopně
- otevření (celkem 1,65 s): chlopeň `rotateX(180deg)` 0,65 s; od 0,55 s papír vyjede z kapsy (1,1 s) a celek zároveň sjede dolů
- zavřený papír je `visibility: hidden` a schovaný v kapse; `.card-slot` ho ořezává na spodní hraně obálky
- přechody papíru a celku patří jen k `.is-open` (jinak se spouští i při změně velikosti okna)
- otevřená chlopeň zajíždí 2 px za horní hranu obálky (proti proužku v ohybu)
- easing: `cubic-bezier(.65, 0, .35, 1)` (chlopeň, papír i posun celku)

## Ikonka a náhled
- favicon: pečeť s „VJ“ v Georgia kurzívou (krasopis v ikonce nejde načíst)
- og.png 1200×630: vlevo „Pozvánka na svatbu / Valerie & Josef / 26 | 06 | 2027“, vpravo zavřená obálka
