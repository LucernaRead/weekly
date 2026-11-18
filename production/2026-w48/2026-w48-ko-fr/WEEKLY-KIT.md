# WEEKLY-KIT — 2026-W48 ko-fr

- Slug: `2026-w48-ko-fr` (target Korean, reader French)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in French.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-FR.pdf` — 58,243,024 B,
  SHA-256 `a83a6d86668e8d03f8f68106302ce673b62bce2ef834955aef6fba53ec3daec6`
- Web PDF: `Lucerna-VOL5-KO-FR-web.pdf` — 4,176,960 B,
  SHA-256 `a84fd4d5200a5aeabae39f8692d5b687e23d3a6cd2f6068caef3db59347059e0`
- Text: `2026-w48-ko-fr.text.md` — 37,526 B, 464 items,
  SHA-256 `a466efab53e033084f6cc091a9ab66f952d3fb9748f53bdd2307feb3a8ee401e`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  French disclosure instead)
- ABSTRACT.txt: one line, French, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `fr-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to French; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4629 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (French-specific)

- Gloss prefix `Note — ` (W47 precedent). French glosses run longer than
  English, so two glosses were tersened to hold the core's line counts:
  the P2 적기 gloss was 3 lines (core: 2) — overridden as a single string
  to "적기 = idéal · 평균 = moyenne · 머무르다 = rester · 투입하다 =
  investir" (2 lines; the item 적기 stays "meilleur moment", used on P1
  and in the P7 glossline where it fits); the P6 공정성 gloss was 3 lines
  (core: 2) — items 간주하다 "considéré comme"→"jugé" and 박탈되다
  "être retiré"→"retiré" give 2 lines ("공정성 = équité · 간주하다 =
  jugé · 박탈되다 = retiré · 총동원 = mobilisation").
- P2 box title "Remises kimjang" fits the 422.5 box width.
  P1 word gloss "한능검 = l'examen d'histoire" is one line (no
  section-rule collision).
- P8 keys end at 2500 (bottom 2540, 40px spare) — no shortening needed.
- P7 letter: single French disclosure (editor's example + postponement to
  VOL.6 + "À vous — deux phrases en coréen !"). No new letter invented;
  no email checked.
- P7 clinic notes keep the adjudicated distinction: 'Après 「수능 뒤」,
  il faut un espace.' vs 'Avec une consonne finale, on met 「은」.' /
  '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = l'examen d'histoire,
  김장 = kimjang, 김치 = kimchi. D-5 → J-5 in French explanations
  (W47 convention; "Le 23 nov. est J-5", "J-5 = 23 nov."), D-day →
  jour J; the Korean article text keeps D-5/D-데이 as frozen stems.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render lock held only for render.py + webpdf.py, released at once.
  Render started with `free` available 705MB, below the 1.2GB rule
  (same standing deviation as ko-de: host available memory stays
  432–791MB under the shared render wave; renders complete rc=0 with
  no OOM and pass all gates). Recorded here so the deviation is visible.
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-fr-1: P2/P3 prompts tu → vous to match the `Et vous ?` box titles — `Et toi ? Quel kimchi partagerais-tu … ? Écris … et envoie-les.` → `Et vous ? Quel kimchi partageriez-vous … ? Écrivez … et envoyez-les.` (P3 likewise: `aimeriez-vous`).
- Re-render (fix1): lock acquired 01:19:05Z (avail 872MB), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`fr-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet) clean.
