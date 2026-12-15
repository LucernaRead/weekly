# WEEKLY-KIT — 2026-w52-nl-fr

Target **nl** (Dutch) × reader **fr** (French).
VOL.9, issue **21–27 December 2026**. Slug: `2026-w52-nl-fr`.
Fan-out of core `core-nl` (round-3 FINAL, 0 issues). Built 2026-12-14.
Not published: no insert/commit/push, index.json untouched.

## Spec
- 8 pages, 1950×2700 px. 150 exercises: by page 10/18/18/18/18/18/12/38;
levels A2 47 / B1 71 / B2 32; types Compléter les phrases 64 /
Choix unique 45 / Associer les mots 8 / Vrai ou faux 7 /
Faire des phrases 8 / Texte à trous 13 / Traduction 4 / Écriture 1.
Model essay 92 words.
- Print PDF `Lucerna-VOL9.pdf`, 1,323,222 bytes (raw 4,468,447 ->
flate_to_jpeg q80),
sha256 `b022da4fc99c9c69beef6929ba82743122a6a18c923da54667ff41003cd6d475`.
- Web PDF `Lucerna-VOL9.web.pdf`, 526,193 bytes (raw 1,846,704 ->
flate_to_jpeg q80),
sha256 `d9a9055071844eeddc132f6f93929a95e6b43521f584ff7dfac0b4e86e22cc34`.
- `.text.md` `2026-w52-nl-fr.text.md`, 50,716 bytes,
sha256 `e281219f06f110950b0a8cab70f7f8e7e8c438b527e65a14b024a5622a108112`.
- `ABSTRACT.txt` (French, single line, no ASCII double quotes),
412 bytes,
sha256 `fde606862f8f7a3051379445e1530ec2210d255bb361be000e6e9255ecef5028`.
- PDF naming, furniture, badge glosses, `Note — ` prefix and font
layer follow W51 nl-fr (footer keeps 荷兰语周报 + LUCERNA —
HEBDOMADAIRE NÉERLANDAIS; Page {n} sur {total}).

## Contents (core unchanged; French explanation layer)
- P1 A2 front: Van Glazen Huis naar Top 2000; agenda, contents,
word of week het Glazen Huis, briefs, lightning quiz (1–10).
- P2 A2 life: two Christmas days, gourmetten, kerststol, solstice
Mon 21 Dec 21:50, Amsterdam 08:48–16:29, Van Dale TO-FILL (11–28).
- P3 A2→B1 culture: Top 2000 top 10, Jolene 98→10, Touch Me No. 2000,
Café sellout, Christmas markets, Light Festival 19 works (29–46).
- P4 B1 sport: Eredivisie MD16 results, standings PSV 38/Ajax 35/
Heerenveen 33, NK Allround & Sprint Thialf 27–28 Dec, WK darts
(47–64).
- P5 B1 youth: Winter Efteling evening ticket 33 euro from 16:00,
Dag van de Korte Film 21 Dec, Expeditie Robinson, Winter Vol
Liefde 4 Jan (65–82).
- P6 B2 deep read: fireworks ban (Wet veilige jaarwisseling, F1
only), Belastingplan vote TO-FILL, real-data Top 2000 movement
chart (source NPO Radio 2 top 10 of 7 Dec, labelled) (83–100).
- P7 language: A2 Christmas words + Van Dale TO-FILL, B1 ordinal
numbers, B2 als-sentences/inversion, error clinic, reader corner
(editor example + disclosure, promise to VOL.10), golden sentences
verbatim from P1–P6 with French glosses, VOL.10 preview (101–112).
- P8 assessment + answers (113–150), model essay 92 words, all 150
answers with a short French note.

## TO-FILL (9 printed markers, verbatim from core; never invented)
- T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
- T2 Belastingplan Eerste Kamer vote result, due Tue 15 Dec,
eerstekamer.nl dossier 37.022 (P1 briefs, P6).
- T3 Van Dale Woord van het Jaar 2026, due Tue 15 Dec (P2, P7).
- T4 Dutch-language songs in full Top 2000, list of 14 Dec,
nporadio2.nl (P3).
- T5 Eredivisie standings after MD17, due Sun 20 Dec, eredivisie.nl (P4).
- T6 Leaders after day 1 NK Allround & Sprint, due Sun 27 Dec,
schaatsen.nl (P4).
- T7 Dutch darts players into round 3, due Wed 23 Dec (P4).

## Translation scope
See SYNC-LOG.md. Only the explanation layer was translated
(Chinese → French, native wording, W51 nl-fr furniture conventions);
Dutch core layer byte-identical (freeze diff: added CJK 0; remaining
Han only 荷兰语周报 ×9 furniture + 9 TO-FILL brackets). Registry
keydiff vs core exactly [137, 138] (translation keys now French;
139/140 stems now French, Dutch keys unchanged). `svglib.py`
`_D5_READER="latin"` + D2 trailing-space fix ported from W51 nl-fr.

## Build / repro commands
All with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`,
from the edition dir:
```
python run.py # SVGs, TOTAL 150, zero warnings
python dump_reg.py <scratch>/registry.tsv
python <scratch>/export_text.py #.text.md from SVG text nodes
python render.py # cards + print PDF (render lock + memory gate)
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL9.web.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <in> <out> --quality 80
```
Render lock `tools/render.lock.d` claimed atomically (mkdir +
owner.txt, trap release, only own lock removed); memory gate
MemAvailable ≥ 500 MB checked before rendering.

## Measurements
- Render under render.lock.d (MemAvailable 1,009 MB at acquisition);
8 cards viewed full-page, no overflow/overlap/footer intrusion.
- pdftotext print == web byte-identical, 51,829 B each; q80 versions
also identical to raw. Render diff raw vs q80 (72 dpi, mean abs):
print 0.000083, web 0.000140 (gate <= 0.0005; q80 sufficient, no
q85 needed).
- pdffonts web: LucernaNewsreader (Regular/Bold/Italic),
LucernaUnifrakturMaguntia, LucernaNoto Serif/Sans CJK SC subsets
(only for 荷兰语周报 furniture, U+3000 spaces and TO-FILL brackets;
no other Han text in the edition). Both PDFs 8 pages,
1462.5x2025 pts, text layer present.
- Flows (final run): P1-headline col2 y=1465/1828, P1-extra 2195/2300,
P1-quiz 2491/2560, P2-feature 1492/1540, P2-ex 2422/2580,
P3-feature 1519/1540, P3-ex col2 2378/2580, P4-feature 1467/1560,
P4-ex col2 2317/2580, P5-main 1387/1560, P5-ex col2 2553/2580,
P6-main 1348/1560, P6-ex 1895/2580, P7-a2 1411, P7-b1 1285,
P7-b2 1217 (bottom 1560), P7 col3 ends 1860.0, P8-ex col3 780/
1252 (photo placed, ends 1093.0), P8-keys col3 y=2474/2560.
- P8 answers font-size 13.5 (SVG units) = 10.125 pt; true last keys
baseline y_svg=2537.3 (key 114, measured from print PDF spans),
footer rule y=2596, clearance 58.7 px.
- Gates: freeze baseline 8/8 byte-identical; freeze diff added CJK
0; p8 compare CLEAN 150/150, keydiff [137, 138]; occlusion
0 flags; boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL
(70 OBSERVE). 8 cards viewed.

## Proofread record
- Core round 3: FINAL, 0 issues.
- This edition self-proofread round 1: `proofread-round1.md`
(5 finding batches fixed). NOT certified FINAL — independent
proofreading still to come.

## Files
- `WEEKLY-KIT.md`, `SYNC-LOG.md`, `ABSTRACT.txt`,
`2026-w52-nl-fr.text.md`, `Lucerna-VOL9.pdf`,
`Lucerna-VOL9.web.pdf`, `proofread-round1.md`
- Sources: `content12.py`, `content34.py`, `content56.py`,
`content7.py`, `content8.py`, `bslib4.py`, `svglib.py`,
`run.py`, `render.py`, `dump_reg.py`; `svg/` (8), `cards/` (8),
`assets/` (unchanged from core, all PD/CC0 per core KIT).

## Core SHAs
- text 49,537 B `0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40`
- print 2,245,521 B `bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe`
- web 833,579 B `fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507`
- ABSTRACT 506 B `93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176`
