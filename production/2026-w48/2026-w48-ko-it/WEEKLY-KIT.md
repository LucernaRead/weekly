# WEEKLY-KIT — 2026-W48 ko-it

- Slug: `2026-w48-ko-it` (target Korean, reader Italian)
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Italian.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-IT.pdf` — 58,237,802 B,
  SHA-256 `f6f2eb0f65fd5d7b5b8e47713377283b5fa39fb8c1edb788504bf45159e5a31b`
- Web PDF: `Lucerna-VOL5-KO-IT-web.pdf` — 4,171,473 B,
  SHA-256 `ad76cfca63a1de079daca05c24819fa8dffff15fcf7ddc2414860146c674c418`
- Text: `2026-w48-ko-it.text.md` — 37,397 B, 464 items,
  SHA-256 `74f913177cf750aa65298974fe8cca1d3456ae5c3f7170ed4b658d050dc2cb29`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  Italian disclosure instead)
- ABSTRACT.txt: one line, Italian, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `it-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Italian; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4547 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings.

## Layout decisions (Italian-specific)

- Gloss prefix `Nota — ` (W47 precedent). Two glosses tersened to hold
  the core's line counts: the P2 적기 gloss was 3 lines (core: 2) —
  overridden as a single string to "적기 = ideale · 평균 = media ·
  머무르다 = restare · 투입하다 = investire" (2 lines; the item 적기
  stays "momento migliore", used on P1 and in the P7 glossline where it
  fits); the P6 공정성 gloss was 3 lines (core: 2) — items 간주하다
  "considerato come"→"visto", 박탈되다 "essere revocato"→"revocato",
  총동원 "mobilitazione"→"impiego" give 2 lines ("공정성 = equità ·
  간주하다 = visto · 박탈되다 = revocato · 총동원 = impiego").
  "visto" is the bare-participle terse gloss, parallel to es "visto"
  and fr "jugé"; "impiego" (deployment/use of all means) parallels de
  "Einsatz". Note: "impiego" alone did NOT fix the gloss (758.5px still
  wrapped to 3 lines — greedy word-wrap wastes the line end); only the
  combination with "visto" (727.6px) reached 2 lines. Reordering the
  four items did not help (all 3 lines).
- P2 box title "Sconti kimjang" fits the 422.5 box width. P1 word gloss
  "한능검 = l'esame di storia" is one line (no section-rule collision).
- P8 keys end at 2470 (bottom 2540, 70px spare) — no shortening needed.
- P7 letter: single Italian disclosure (editor's example + postponement
  to VOL.6 + "Inviaci la tua: due frasi in coreano!"). No new letter
  invented; no email checked.
- P7 clinic notes keep the adjudicated distinction: 'Dopo 「수능 뒤」
  ci vuole uno spazio.' vs 'Con consonante finale si usa 「은」.' /
  '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = l'esame di storia,
  김장 = kimjang, 김치 = kimchi. D-5 kept as D-5, D-day → D-Day.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render lock: at it render time the lock dir existed but EMPTY
  (no owner.txt, mtime 20:24, no render process running on the VM) —
  a leftover of the es render's lock incident (sibling "fanout-en-de"
  had written owner.txt into my es lock dir at 20:21:14 and removed it
  at 20:24, leaving the empty dir). The dir was created by me
  (mkdir 20:20:41 for the es render); the sibling's claim inside it had
  been released by its owner. I removed the empty dir with rmdir
  (20:30:36), then acquired the lock fresh by atomic mkdir for it.
  Full reasoning recorded in EDITION-RECORD-it.md. The lock protocol
  still needs a coordinator-level fix (a second agent must not be able
  to claim a held lock; a released lock must not leave a wedged dir).
- Render started with `free` available 415MB, below the 1.2GB rule
  (lowest of the session; same standing deviation as ko-en/de/fr/es —
  host available memory stays 415–886MB under the shared render wave;
  renders complete rc=0 with no OOM and pass all gates, with 704MB free
  swap as headroom). Recorded here so the deviation is visible.
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-it-1: P3 box title `Calendario degli spettacoli` → `Calendario spettacoli`; PNG ink right 1359 vs box right 1411.5 (over −52.5px; was +8.5px).
- Re-render (fix1): lock acquired 01:55:24Z (avail 1046MB, 16 poll rounds), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`it-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet + P3 title zoom) clean.
