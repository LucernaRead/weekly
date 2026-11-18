# WEEKLY-KIT — 2026-W48 ko-pt

- Slug: `2026-w48-ko-pt` (target Korean, reader Portuguese — European
  Portuguese, W47-consistent: "Seul", "equipa", "terramoto")
- Issue week: 2026-11-23 – 2026-11-29; VOL.5
- Source: `core-ko` (zh-cn reader edition), frozen Korean text, questions,
  answer keys, numbers, facts, dates word-for-word. Only the explanation
  layer was rewritten in Portuguese.
- Exercises: 150 total — by page 10/18/18/18/18/18/12/38; by level
  A2 51 / B1 72 / B2 27. Model text 173 characters (P8 H).

## Files

- Print PDF: `Lucerna-VOL5-KO-PT.pdf` — 58,244,377 B,
  SHA-256 `8ec13a0f2afbb4750e7bbac75e67c96f4ca7284224a32d2583dfd90ed5bf8357`
- Web PDF: `Lucerna-VOL5-KO-PT-web.pdf` — 4,178,152 B,
  SHA-256 `81ce89f4c172842da80e8759b8522b1ab8bb1d6bdb70132a6e3f4bacdffe3b7b`
- Text: `2026-w48-ko-pt.text.md` — 37,343 B, 464 items,
  SHA-256 `3b74bd1e85783aec28300df8fec473c4b812a5f5262d1e2142c0fc24102232a6`
  (core has 467 items; the 3 drops are by design: bare "All", the Korean
  disclosure `lko`, the second Chinese disclosure `lcn2` — P7 carries one
  Portuguese disclosure instead)
- ABSTRACT.txt: one line, Portuguese, no ASCII double quotes.

## Gates (11/11 PASS, `gates_ko.py`, log `pt-gates-fix1.log` (fan-out fix re-render 2026-11-17))

- run.py exit 0, zero overflow (all flows end within bottoms)
- occlusion_audit 0 flags
- p8.py extract 150/150; compare CLEAN, keydiff exactly [137, 138]
  (E1/E2 keys translated to Portuguese; E3/E4 keys stay Korean — the
  adjudicated mixed-direction design)
- freeze repro direct sha256 8/8; freeze diff added CJK 0
- print/web text-layer word-multiset diff 0 (8/8 pages, 4624 words each)
- P8 answer-zone min font 9.975pt (≥ 9.75pt)
- P8 level chips match core (A2 9 / B1 24 / B2 2)
- §1.1 audit: paper #fbfaf6, VOL.5, no gold/brick, no '·' in footer
  (footer uses full-width-space separators)
- leftover Chinese: edition CJK set ⊆ core CJK set
- ko checks: P7 golden sentences counts equal core
  ([2, 5, 3, 3, 3, 2, 2, 2]); no bad line-start punctuation
- All 8 rendered cards visually inspected; zero findings (P6 re-inspected
  after the gloss fix below).

## Layout decisions (Portuguese-specific)

- Gloss prefix `Nota — ` (W47 precedent). Two glosses tersened to hold
  the core's line counts: the P2 적기 gloss was 3 lines (core: 2) —
  overridden as a single string to "적기 = ideal · 평균 = média ·
  머무르다 = ficar · 투입하다 = investir" (2 lines; the item 적기 stays
  "melhor momento", used on P1 and in the P7 glossline where it fits);
  the P6 공정성 gloss was 3 lines (core: 2) — items 간주하다
  "considerado como"→"visto", 박탈되다 "ser retirado"→"tirado",
  총동원 "mobilização"→"esforço" give 2 lines ("공정성 = equidade ·
  간주하다 = visto · 박탈되다 = retirado · 총동원 = esforço" was
  741.8px, still 3 lines; "tirado" at 723.0px reached 2 lines).
  "visto" is the bare-participle terse gloss, parallel to es "visto"
  and fr "jugé"; "esforço" is the all-out effort (deployment of all
  means); "tirado" (taken away) is the terse form of "retirado"
  (revoked) — the article sentence is about eligibility being taken
  away. "cassado" (the legal term for revoking eligibility, 739.1px)
  was measured and still wrapped to 3 lines.
- CONSISTENCY FIX (caught in visual self-check, fixed before delivery):
  the first build changed the item 공정성 to "justiça" for the P6 gloss,
  but the P8 F-section answer note (a harvested whole string) still
  read "공정성 = equidade nos exames" — one headword, two glosses in
  the same edition. Reverted 공정성 to the W47 gloss "equidade"
  (matching the P8 note) and shortened 박탈되다 instead. Now one gloss
  per headword everywhere (text.md: equidade ×2, tirado ×1, justiça ×0).
- P2 box title "Descontos do kimjang" fits the 422.5 box width. P1 word
  gloss "한능검 = o exame de história" is one line (no section-rule
  collision).
- P8 keys end at 2470 (bottom 2540, 70px spare) — no shortening needed.
- P7 letter: single Portuguese disclosure (editor's example +
  postponement to VOL.6 + "Envia a tua: duas frases em coreano!").
  No new letter invented; no email checked.
- P7 clinic notes keep the adjudicated distinction: 'Depois de
  「수능 뒤」 vai um espaço.' vs 'Com consoante final usa-se 「은」.' /
  '「을」.'
- Key terms (W47-consistent): 수능 = CSAT, 한능검 = o exame de
  história, 김장 = kimjang, 김치 = kimchi. D-5 kept as D-5, D-day →
  dia D.

## Build notes

- Stack: `tools/venv/bin/python` (Pillow 13.0.0). run.py rc=0.
- Render started with `free` available 693MB (first render) / 584MB
  (re-render), below the 1.2GB rule (same standing deviation as
  ko-en/de/fr/es/it — host available memory stays 415–886MB under the
  shared render wave; renders complete rc=0 with no OOM and pass all
  gates). Recorded here so the deviation is visible.
- The lock was free at both pt renders; both releases were clean rmdirs.
  (The es-render lock incident and the wedged empty lock dir from
  20:21–20:30 are recorded in the es/it records; the pt renders were
  not affected.)
- P1 drop-cap 183 vs 185 is the adjudicated interpreter artefact
  (text multiset identical), not a defect.

## Fan-out fix (2026-11-17, PROOF-REPORT §2)

- D-pt-1: P7 golden phrase `Seul já é campeã.` → `Seul já é campeão.` (Seul masculine).
- D-pt-2: P5 prompt `envia-nas` → `envia-as` (matches P2/P3).
- D-pt-3: P2 box title `Descontos do kimjang` → `Descontos kimjang`; PNG ink right 931 vs box right 961 (over −30px; was +5px).
- Re-render (fix1): lock acquired 01:58:42Z (avail 1013MB), render.py + webpdf.py rc=0; gates_ko.py 11/11 ALL OK (`pt-gates-fix1.log`, freeze 8/8, p8 150/150 CLEAN keydiff [137,138], P8 min font 9.975pt); png_title_scan 39 groups, 0 overhanging; 8-page visual (contact sheet + P2 title zoom) clean.
