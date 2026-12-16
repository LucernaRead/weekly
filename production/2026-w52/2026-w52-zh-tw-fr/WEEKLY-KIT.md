# WEEKLY-KIT — W52 zh-tw-fr (VOL.9, 2026-12-21–2026-12-27)

## Spec

- Target Traditional Chinese (`zh-tw`), reader French (`fr`): Traditional
  Chinese text byte-identical to core-zh-tw, explanation layer rewritten
  natively in French (glosses, exercise notes, heads, band subtitles,
  badge, footers, photo credits, ABSTRACT). No Simplified conversion.
- Badge: `繁體中文正文　法語講解　Texte en chinois traditionnel, notes en
  français`; footer `…繁體中文正文　法語講解`; page line `Page N sur 8`;
  top strip centre `台灣　香港　TAÏWAN ET HONG KONG`; gloss prefix
  `Notes｜`; instr `Compléter` / `Associer`; P8 separators `— Page N —`.
- 8 pages, 150 exercises (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38; MCQ keys A 27 / B 29 / C 23), same registry,
  images, charts and TO-FILL markers as the core.
- CJK font layering: Noto Serif/Sans CJK TC faces only (pdffonts:
  NotoSerifCJKtc / NotoSansCJKtc print, LucernaNoto*TC web; no SC/JP
  face), Latin in Newsreader. D2 trailing-space fix + 0.12em
  CJK<->Latin boundary pad inherited from core svglib.py; cards checked
  at CJK/Latin joins, no ink overlap or negative gap seen.

## Core (frozen, verified)

- text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd` 49,446 B
- print `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e` 1,137,577 B
- web `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114` 905,689 B
- ABSTRACT `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B

## Method

Copied core, applied map.json (254 [old,new,count] pairs, two-phase
count-verified apply_map.py). Takeover audit 2026-12-14 re-read all 254
pairs against core English + Chinese stems and applied 24 count-verified
fixes: `公眾假期` = `jour férié officiel` (x4 incl. Jan 1 notes),
Dec 25-27 is `trois jours de congé` not `jours fériés` (26-27 are the
weekend), tu-address unified (`Marche`, `vois d'abord`,
`redoutes-tu`), `28 trains supplémentaires après le compte à rebours`
（跨年散場加班車， not `trains tardifs`), `premier chanteur solo
japonais`, `début des années 1900`, film title `s'appelle`, HSR rendered
`train à grande vitesse` / `grande vitesse` (not the SNCF brand TGV),
photo credits translated to French. P7 B1 head `Billets-examen` (round-2 fix: `Mots voyage` dropped both
訂票 and 考試； measured 417.0 ≤ CW 422.5).
Scratch: `hidden_files/w52/scratch-fanout-zh-tw-fr/` (map.json,
apply_map.py, fix_takeover.py, logs). Deadline semantics kept
(`au plus tard le 23 déc. à 17 h`), order notes kept (tangyuan,
lumières, concert), error-clinic notes agree with corrections, no
answer key or fact box mistranslated (p8 keydiff []).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB; claimed at
1,231 MB available, released cleanly).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-fr
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock, then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-fr.pdf (raw print)
cp Lucerna-VOL9-zh-tw-fr.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release lock, then JPEG passthrough q80 + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9-zh-tw-fr.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL9-zh-tw-fr-web.pdf
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-fr.text.md "Lucerna — Hebdomadaire en chinois traditionnel, VOL.9 — Tangyuan du solstice d'hiver, congé de Noël, concerts des deux dômes"
```

## Measurements

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; checks.py PASS
  (8 quotes 2x, SIMP_ONLY_HITS [], P4 dots [188.0, 864.29, 1371.5],
  P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit 0 flags (positive control fired); boxtitle 46 titles,
  0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep 0 SPILL (155 OBSERVE).
- freeze baseline 8/8 core SVGs byte-identical; freeze diff
  --strict-cjk: added CJK only `法語` (P1 x2 badge+footer, P2-P8 x1
  footer; 18 chars total) — reader-language name in furniture, same
  adjudication as W52 zh-tw-es. No other added CJK.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [].
- TO-FILL in SVG and text.md: 19, same as core (P2 x2 2026-12-21,
  P3 x1 2026-12-27, P4 8x 2026-12-20 + 5x 2026-12-27, P5 x3 2026-12-26).
- PDFs 8 pages, 1462.5 x 2025 pts. pdftotext -layout print vs web
  byte-identical, 110,802 bytes each, also identical to both raws.
  Slimming q80: print raw 7,971,040 -> JPEG 5,741,748 -> font_dedup
  1,142,030 B; web raw 2,145,223 -> JPEG 1,664,629 -> font_dedup
  910,164 B. Render diff vs raw (72 dpi mean abs/255): print max
  0.00014, web max 0.000204, both ≤0.0005 at q80.
- Page min fonts (print): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] pt. P8 last baseline 1906.62 pt = SVG 2542.16 px
  (< 2560), item 79 note.
- Weekdays verified `date -d` Asia/Taipei (Dec 20 Sun, 22 Tue, 24 Thu,
  25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri, Jan 3 Sun).
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  CJK/Latin join defect.
- SHA-256 / bytes:
  - `2026-w52-zh-tw-fr.text.md` ca0719ce428b7bd67df0ac019d818babd9dd40bc4f91c481b4c613c8150d55fa, 51,679 B
  - `Lucerna-VOL9-zh-tw-fr.pdf` b8aaf45b0c75d4ce40f8073f824ce3ae20ce9ff5b87260b2a6982acf5a73801e, 1,142,030 B
  - `Lucerna-VOL9-zh-tw-fr-web.pdf` 6aa87910d6fee405489c197286df75b15b35054006ebc63d8dfcfceb4cca6d2b, 910,164 B
  - `ABSTRACT.txt` 69d8a99f548241ba0bcdcb9e3711cb8012ea96e405da5c13c3ce396b2e54a955, 614 B

## TO-FILL carried over (19, never invented)

1. Daily weather Dec 21-27 `[TO-FILL 2026-12-21]` (P2 x2).
2. Taipei Marathon champions/finishers `[TO-FILL 2026-12-20]` (P4).
3. HBL boys' last eight `[TO-FILL 2026-12-20]` (P4).
4. HBL girls' progress `[TO-FILL 2026-12-27]` (P4).
5. Christmasland final attendance `[TO-FILL 2026-12-27]` (P3/P4).
6. Twin-dome first-night setlists `[TO-FILL 2026-12-26]` (P5 x3).

## Proofread record

Self-proofread round 1 complete, see `proofread-round1.md`.
Independent round 2 (`proofread-round2.md`) found 2 defects, both
fixed and re-rendered 2026-12-15 (takeover): P7 B1 head
`Billets-examen`; P4 HBL gloss `Huit équipes restantes` （八強 =
teams). Same-class sweep also fixed: P4 chart title and P7 B2 expl
收官 = `clôture` not `finale` (HBL closes, no final); ABSTRACT Hong
Kong holidays 25 + 27 (not lendemain/26); environ 28 000 coureurs
(match note + P8 note 123, coureurs not marathoniens). All gates
re-run green (see Measurements; freeze diff added CJK only 法語
furniture, p8 CLEAN, occlusion/boxtitle/spill 0, print/web text
byte-identical). Not self-certified FINAL; fresh independent round
required.

Independent round 3 (`proofread-round3-independent.md`) found 2 text.md-only
defects, fixed 2026-12-15 without re-render: H1 now carries the French theme
(Tangyuan du solstice d'hiver, congé de Noël, concerts des deux dômes);
`export_zhtw_textmd.py` PAGES page names changed from English stubs to French
(Première page / Vie / Culture / Sport / Jeunesse / Lecture approfondie /
Langue / Test et corrigés) and text.md re-exported. Same-class sweep of all
Latin tokens in text.md: no other English residue (box heads, instructions
Compléter/Associer, answer head Corrigé already French; remaining Latin is
French, proper nouns, or TO-FILL markers). SVG/cards/print/web untouched
(SHA-verified); TO-FILL 19 same dates/order as core text; p8 CLEAN 150/150
keydiff []; freeze added CJK only 法語 furniture (18 chars). Fresh full
independent round required before FINAL.
