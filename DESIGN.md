# Vzhled – svatba Valerie & Josef

Podklad pro pozdější „podrobnější“ web. Vychází z předlohy (bílý papír, krasopis), barvy proti ní prohozené: béžové pozadí, vínová obálka, zlatá pečeť,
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
| pozadí | `#E6D8CD` | béžová, jemná vinětace do vínové |
| obálka (přední díl, chlopeň) | `#540404` | |
| obálka 2 (boční díly) | `#470303` | pravý díl ztmavený o 8 % |
| obálka 3 (vnitřek, rub chlopně) | `#340202` | |
| pečeť | `#C4A048` (stín `#704C14`, světlo `#FCE8AA`) | nasvícený reliéf z `tools/pecet.py` |
| zlato (linková kresba) | `#B48A3C`, světlé `#D9B76E` | |
| papír (karta) | `#FFFDFB` | s jemným šumem |
| text | `#141012` na kartě, `#241618` jinde | tlumený `#6A5356` |
| akcent | `#540404` | nápověda pod obálkou, focus |

Obálka: dlaždice `paper.webp` (zrno, mraky, vlákna; 256 px), světlé hrany přehybů; kapsu překrývá `.env__grain` s maskou ve tvaru cest.
Ostatní šum: SVG `feTurbulence`, baseFrequency .85, alfa .055, překrytý přes barvu.

## Písma (Google Fonts)
- **Parfumerie Script** (Typesenses, komerční) – jména na papíře a v náhledu odkazu
- **Andasia** (Din Studio, jen osobní použití) – monogram na pečeti. Na web jdou jen obrázky
  `jmena.webp`, `monogram.webp` z `tools/jmena.py`; soubory fontů se do repa necommitují
- **Cormorant Garamond** 400/500 – datum (lining čísla), místo verzálkami s prostrkáním .2em
- **EB Garamond** (i kurzíva) – běžný text, text na papíře kurzívou

## Motivy
- Vinná réva (list, hrozen, úponky), zlatá rytinová kresba, tahy 0.4–0.85, kulaté konce, `currentColor`.
  - pozadí stránky: réva v pravém horním rohu, krytí .75; na mobilu (≤ 600 px) 76 % šířky, může zajíždět za obálku a papír
- kresba Vinařství Válkovi (`vinarstvi.webp`, průhledná, tahy `#540404`): panorama u spodní hrany, krytí .5;
  na papíře ani na obálce není, ať to není přeplácané
  - vnitřek obálky: krytí .8, celá pod horní hranou (4 % shora, výška 50 % obálky), spodek zajíždí do kapsy
  - papír: dva rohy (vlevo nahoře, vpravo dole), krytí .17 (slabý motiv)
- Papír má tenký zlatý rámeček 9 px od kraje (zlato 45 %).
- Předloha má ve vnitřku obálky zlaté tulipány/květy; tady je místo nich réva (konzistentní se šablonou).
  Kdyby se měly použít květy, nakreslit je jako vlastní SVG ve stejném stylu.

## Rozměry a animace
- obálka: šířka `min(92vw, 540px)`, výška 0,66 × šířka; chlopeň 0,64 × výška se zaoblenou širokou špičkou
- pečeť: `clamp(60px, 15vw, 78px)`, sedí na špičce chlopně
- otevření (celkem 1,65 s): chlopeň `rotateX(180deg)` 0,65 s; od 0,55 s papír vyjede z kapsy (1,1 s) a celek zároveň sjede dolů
- klikatelná je celá obálka (`.env__hit`), pečeť má hover efekt; po otevření se klikem na obálku nebo papír zavře
- zavírání: papír dovnitř 0,9 s, chlopeň od 0,75 s, pečeť od 1,35 s (třída `.is-closing`)
- boční díly kapsy vedou z horních rohů (otvor je celý pod chlopní, zavřená obálka neukazuje vnitřek)
- otvor má rovné dno ve 48 % výšky (x 35–65 %), tam navazuje spodní díl s rovnou horní hranou; podle náčrtu páru
- réva: rytinový styl (zoubkované listy se žilnatinou, šrafované bobule, kůra), v rohu stránky a na papíře `#vetev`, vše generuje `tools/reva.py`
- na papíře nad jmény „Save the date“ (Cormorant Garamond 500, verzálky, vínová, po stranách zlaté linky)
- zavřený papír je `visibility: hidden` a schovaný v kapse; `.card-slot` ho ořezává na spodní hraně obálky
- přechody papíru a celku patří jen k `.is-open` (jinak se spouští i při změně velikosti okna)
- otevřená chlopeň zajíždí 2 px za horní hranu obálky (proti proužku v ohybu)
- easing: `cubic-bezier(.65, 0, .35, 1)` (chlopeň, papír i posun celku)

## Ikonka a náhled
- favicon: pečeť s „VJ“ v Georgia kurzívou (krasopis v ikonce nejde načíst)
- og.png 1200×630: vlevo „Pozvánka na svatbu / Valerie & Josef / 26 | 06 | 2027“, vpravo zavřená obálka
- anglická verze `en/` (generuje `tools/en.py`): místo dvou vět zlatá ozdoba `#ozdoba` a „Invitation to follow“ (EB Garamond kurzíva, vínová); díky menšímu množství textu větší jména a datum (`:lang(en)`)
