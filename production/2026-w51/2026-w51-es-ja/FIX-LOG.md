# FIX-LOG — W51 es-ja (Spanish target, Japanese reader)

Final build: **7**. All fixes are in the edition copy (sources only);
the core was never touched. Each fix lists file:line evidence.

## Build history

- Build 1 → fix1 → build 2 → build 3 (render 09:31–09:35 UTC,
  2026-12-08) → fix2 → build 3b/4 (SVGs re-run 09:43–09:44; the
  build-4 render was interrupted by the 09:45 UTC runtime restart
  drain that killed the previous builder) → completion builder
  re-ran run.py (build 4; SVGs byte-identical to build 3b) and
  re-ran every gate fresh → build-4 render + slim (10:02:44–
  10:04:50 UTC) → D2 FAIL on the fresh build-4 PDF → fix3 →
  build 5 (run.py 10:10:18 UTC, all gates re-run fresh) → build-5
  render + slim (10:14:55–10:17:32 UTC) → all gates PASS → fix4 →
  build 6 (run.py 10:30:52 UTC, all gates re-run fresh) → build-6
  render + slim (lock claimed 10:49:18 UTC, released 10:52:04 UTC)
  → all gates PASS → fix5 → build 7 (run.py 11:30:57 UTC, all gates
  re-run fresh) → build-7 render + slim (lock claimed 12:13:27 UTC,
  released 12:16:54 UTC) → all gates PASS.

## fix1 — build 1 → 2 (previous builder)

- P1 BREVES box height 416 → 432 — `content12.py:144`
  (box was short; content overflowed).
- Matching instruction "単語と意味を組み合わせなさい" (4×) →
  "単語と意味を合わせなさい" (shorter, fits the instruction line).
- P7 quote-2 gloss shortened.
- 4 boxtitle DEFECTs shortened (titles that overflowed their boxes).
- P2 box title "クリスマス市場一覧" → "クリスマス市場".
- Evidence: scratch `fix1.py`. After fix1: occlusion 0 flags,
  boxtitle 0 DEFECT (build-1 occlusion had 3 TEXTX flags, all fixed).

## fix2 — build 3 → 3b/4 (previous builder)

- D2 −0.61pt junction at the P8 key-140 note: "hay que =
  〜しなければならない" → "hay que = なければならない"
  (dropped the wave dash U+301C after '='), 1 occurrence in
  `content8.py` (the Q140 note; the line is `f.ex("B2", "翻訳",
  "Sin la mayoría absoluta, hay que pactar.", "hay que = …", …)`).
- `translations.py:256` and `map.json` updated to match
  ("hay que = 必须": "hay que = なければならない").
- Evidence: scratch `fix2.py`.
- NOTE (learned in build 4): this fix was based on a misdiagnosis.
  The −0.61pt gap SURVIVED the 〜 removal — the fresh build-4 D2
  run still measured −0.608pt at the same line, now '='→'な'.
  The gap is dominated by the Newsreader '=' bbox, not by the
  following CJK character. fix3 is the real fix; fix2's text change
  (dropping 〜) was kept because it is also the cleaner gloss.

## fix3 — build 4 → 5 (completion builder, 2026-12-08 ~10:09 UTC)

- Trigger: D2 FAIL on the fresh build-4 PDF — rc=1,
  "D2 FAIL: zero/negative ink gap at a spaced junction": p8 gap
  −0.608 pt, '='→'な', y=2219.9, ctx "r. — hay que = なければな"
  (75 junctions, min ink gap −0.608 pt).
- Diagnosis (measured, not guessed): PyMuPDF rawdict char bboxes
  for the line give '=' bbox [1339.6, 1345.02] pt and 'な' bbox
  left 1344.41 pt — the '=' bbox is wider than its advance
  (the layout placed the CJK run at x=1792.4 SVG units on a
  text_w advance of ~4.7pt for '='). Pixel-level ink analysis of
  the build-4 card (rows 2204–2225, cols 1760–1860) showed the
  true ink gap is ≈ +4.5pt ('=' ink ends x=1788, 'な' ink starts
  x=1794); the 6× crop confirms a clear visible gap. So the
  −0.61pt is a bbox artifact, but the gate measures bboxes, and
  the gate must pass — the fix widens the layout gap so the
  measured gap is positive under the gate's own method.
- Fix: one extra space after '=' in the Q140 note, in three
  places (kept in sync, as fix2 did):
  - `content8.py:76`: "hay que = なければならない" →
    "hay que =  なければならない" (two spaces after '=').
  - scratch `translations.py:256`: "hay que = 必须":
    "hay que =  なければならない".
  - scratch `map.json:1216`: "\"hay que =  なければならない\"".
- Result: the CJK run reflowed ("なければ" / "ならない" — the
  final 'な' wrapped to the next line; freeze diff 4→5 shows
  exactly this reflow and one new Latin string, the Q140 run now
  ending "=  "). No overflow (run.py rc=0, spill 0 SPILL).
  Build-5 D2: rc=0, PASS, 74 junctions, min ink gap 0.486 pt.
  All other build-5 gates re-run fresh and pass (see WEEKLY-KIT.md).
- The 4 remaining sub-1.0pt D2 junctions (0.49/0.62/0.63/0.77,
  all p8 '='→CJK) were verified clean on card crops — visible
  gaps, same bbox artifact, no source change needed.

## fix4 — build 5 → 6 (fix agent, 2026-12-08 ~10:30–10:52 UTC)

- Trigger: the coordinator's cross-edition check found 2 core-inherited
  errors in this edition (fix before the independent proofread, not
  during it); a scope addition added a 3rd of the same class (found by
  the es-pt round-3 proofreader's all-"objeto" sweep). All three are
  P8 answer-note errors; article text, stems and keys are correct and
  were not changed. The core was not touched (per the settled rule,
  "inherited from core does not excuse a defect" — fixed in this
  edition only).
- Fix 4a — P8 note 14, wrong square: "マヨール広場のナビデーニャは
  1月7日まで" → "スペイン広場のナビデーニャは1月7日まで".
  Evidence: `content12.py:264`
  (`e.ex("A2", "文を完成させなさい", "7", "スペイン広場のナビデーニャは1月7日まで",`
  — the stem itself is correct: "La Navideña de la Plaza de España
  abre hasta el ___ de enero."). The edition's own transliteration
  for Plaza de España is スペイン広場 (`content12.py:288`,
  "スケートリンクはスペイン広場"), and the P2 article says "La
  Navideña de la Plaza de España, en Madrid, abre hasta el 7 de
  enero". La Navideña 2026–27 is at Plaza de España, 21 Nov–7 Jan;
  Plaza Mayor is the other market (27 Nov–31 Dec, 104 casetas) and
  its three correct mentions (`content12.py:188,282`,
  `content7.py:121`) were left untouched. New note is 1 character
  shorter (19 vs 20).
- Fix 4b — P8 note 135, wrong grammar analysis: "主語 + 動詞 + 目的語"
  → "時間 + 動詞 + 主語". Evidence: `content8.py:65`
  (`f.ex("B1", "文を作りなさい", "El sábado es la gala de los Forqué.", "時間 + 動詞 + 主語",`).
  A copular sentence has no direct object: "el sábado" is a time
  adverbial, "es" the copular verb, "la gala de los Forqué" the
  subject. (The brief suggested "(時間 + 動詞 + 主語/補語)"; the
  shorter "時間 + 動詞 + 主語" is the correct analysis — "la gala"
  is the subject here — and is 1 character shorter than the original,
  12 vs 13.) The same wrong string sat in core-es/content8.py:65
  ("主语 + 动词 + 宾语") — core untouched.
- Fix 4c — P8 note 45, same copular error class (scope addition):
  "主語 + 動詞 + 目的語 + 時間" → "主語 + 動詞 + 補語 + 時間".
  Evidence: `content34.py:106`
  (`e.ex("B1", "文を作りなさい", "Granada será Capital Europea de la Cultura en 2031.", "主語 + 動詞 + 補語 + 時間",`).
  "será" is copular; "Capital Europea de la Cultura" is the
  predicative complement （補語）, not a direct object. New note is 1
  character shorter (17 vs 18). Found by a whole-edition grep for
  "目的語" (only 2 hits: content8.py:65 and content34.py:106) and for
  "マヨール広場のナビデーニャ" (only content12.py:264 in sources).
- Translation record kept in sync (fix2/fix3 precedent): scratch
  `translations.py:91,128,250` and `map.json` entries updated to the
  same three Japanese strings, so a future re-apply cannot resurrect
  the errors. (The map is a build record, not a run.py input.)
- Result: only the p8 SVG changed vs build 5 (p1–p7 byte-identical;
  p8 `9ed4d603…` vs `ecdcf61c…`). Text export 55,642 → 55,636 B
  (−6 B = exactly the three note shortenings, 1 CJK char each).
  Freeze diff TOTAL added CJK still 3532 / Latin still 93 (the
  per-character counts net to zero: マヨール→スペイン swaps,
  目的語→主語/補語 swaps). P8 last baseline re-measured from PDF
  span origins: 1910.85 pt, identical to build 5 (SVG 2547.80 units);
  deepest ink 1918.17 pt; clearances unchanged. D2 still PASS
  (74 junctions, min 0.486 pt — same four sub-1.0pt junctions as
  build 5). All other build-6 gates re-run fresh and pass (see
  WEEKLY-KIT.md). The three fixed notes were verified on the
  rendered P8 card at full resolution (crops in scratch
  `p8-crop-note14/45/135.png`): 14 "スペイン広場のナビデーニャは
  1月7日まで", 45 "主語 + 動詞 + 補語 + 時間" (wraps cleanly over
  two lines, as other long notes do), 135 "時間 + 動詞 + 主語".
- Web PDF slimming (new in build 6): the web PDF is now also slimmed
  with `flate_to_jpeg.py` (3 images re-encoded, 0 skipped) — 881,002
  → 744,328 B, text layer byte-identical (plain + layout) vs the fat
  web PDF. No font_dedup on web.

## fix5 — build 6 → 7 (fix agent, 2026-12-08 ~11:15–12:18 UTC)

- Trigger: independent proofread round 2 (verdict NOT FINAL — 1 issue)
  found the P5 «Stranger Things» item presenting the season-5 release
  as arriving in December 2026. It aired in 2025: Volume 1 premiered
  November 26, 2025; Volume 2 December 25, 2025 (Thursday); the finale
  December 31, 2025 (Wednesday). Verified with `date -d` (Dec 25, 2025
  = Thursday; Dec 31, 2025 = Wednesday; Dec 17, 2026 = Thursday;
  Dec 25, 2026 = Friday). Core-inherited (`core-es` content56.py) —
  fixed in this edition only; the core was not touched.
- Fix 5a — article para, `content56.py:24`: "el viernes 25 de
  diciembre llega a Netflix el volumen 2…" → "hace un año, el jueves
  25 de diciembre de 2025, llegó a Netflix el volumen 2…"; "se
  estrenó" → "se había estrenado"; "el jueves 31 de diciembre" →
  "el miércoles 31 de diciembre"; "¿qué pasará con Once y con Vecna?"
  → "¿qué pasó con Once y con Vecna?". Spanish strings verbatim per
  the coordinator-set pattern (identical to the es-pt build-10
  pattern).
- Fix 5b — fact box, `content56.py:29`: "25 — de diciembre, viernes:
  «Stranger Things», volumen 2（12月25日金曜日：…）" → "25 — de
  diciembre, jueves: «Stranger Things», volumen 2, hace un año
  （12月25日木曜日：1年前の「ストレンジャー・シングス」第2巻）".
- Fix 5c — shb line 1, `content56.py:39`: "…el viernes 25 llega
  «Stranger Things»." → "…el viernes 25 vuelve «Stranger Things»,
  un año después." ("viernes 25" stays — Dec 25, 2026 IS a Friday;
  this line is about the present-day rewatch.)
- Fix 5d — etvous, `content56.py:51,52,58`: "¿Ves «Stranger Things»
  el 25…?" → "¿Vuelves a ver «Stranger Things» el 25…?"; gloss
  "…は25日に見ますか…" → "…は25日に見直しますか…" (both
  occurrences: the height calc and the rendered line).
- Fix 5e — Q68 stem + key gloss, `content56.py:75-76`: stem "El
  volumen 2 de «Stranger Things» llega el…" → "…se estrenó el…";
  key stays B; key gloss "…12月25日に配信" → "…12月25日に初配信".
  First attempt used "初配信された" — that wrapped the P8 note to
  two lines, pushed the P8-keys flow end to y=2590 and raised a FLOW
  OVERFLOW; shortened to "初配信" (same meaning, terse style as the
  other key glosses, e.g. "…12月17日に発表") and re-ran run.py: flow
  end back to y=2564, identical to build 6, overflow count 0.
- Fix 5f — Q69 note, `content56.py:77`: "最終回は12月31日木曜日、
  アメリカの映画館でも上映" → "最終回は12月31日水曜日、…". Key
  stays C. Whole-edition sweep for 金曜日/木曜日 tied to the
  Stranger Things dates: only the fact box (:29) and this note (:77)
  changed. All Dec-17 / Benidorm Fest Thursday lines
  (`content56.py:26`, `content7.py:125`, `content8.py:25,54,72`,
  `content34.py:74`) are CORRECT (Dec 17, 2026 is a Thursday) and
  were not touched.
- Fix 5g — Q78 stem, `content56.py:101` (scope addition from the
  coordinator, found by the es-pt round-5 proofreader on the pattern
  build): "Todos están ___ el capítulo final. (esperar)" → "Todos
  estaban ___ el capítulo final. (esperar)". Present-tense waiting
  for a finale that aired a year ago was temporally incoherent with
  the reframed article. Key "esperando" is CORRECT and unchanged;
  the key gloss "esperar → esperando" states no upcoming-finale
  wording and needed no change. Section C still works (estar +
  gerund, now in the imperfect — same construction, past tense).
  Verified: "Todos están ___ el capítulo final" 0×, "Todos estaban
  ___ el capítulo final" 1× (text.md:679).
- NOT changed (keys preserved by design, each verified still to match
  the reframed article): Q69 options/key C; Q76 gerund key "viendo"
  (a Dec 25, 2026 rewatch); D V/F "El volumen 1 se estrenó el 26 de
  noviembre." key Verdadero; P8 Q120 key B ("vuelve" — anniversary
  rewatch); "El ___ final es el 31 de diciembre." key "capítulo";
  title/byline; shb line 2 ("una serie para Navidad" — a Christmas
  rewatch); Q150 Japanese key (no Chinese leakage). Registry diff vs
  build 6 is exactly 2 entries (Q68/Q69 notes only); all 150 keys
  identical.
- Result: only the p5 and p8 SVGs changed vs build 6 (p1–p4, p6, p7
  byte-identical; p5 `035eb8ad…` vs `fa243ab2…`, p8 `0084bc38…` vs
  `9ed4d603…`). Text export 55,636 → 55,737 B (+101 B = exactly the
  reframed strings). Freeze diff TOTAL added CJK 3532 → 3537 / Latin
  93 → 112; per-page CJK identical except p5 344 → 348 and p8 1429 →
  1430 — exactly the changed items. P8 last baseline re-measured
  from PDF span origins: 1910.85 pt, identical to build 6 (SVG
  2547.80 units); deepest ink 1918.17 pt; clearances unchanged. D2
  still PASS (74 junctions, min 0.486 pt — same four sub-1.0pt
  junctions as build 6). P5 article flow ends y=1214 (bottom 1560);
  fact-box line fits its box; P5 col3 ends 1462.28 (exercises header
  at 1620). All other build-7 gates re-run fresh and pass (see
  WEEKLY-KIT.md). The fresh P5 and P8 cards were viewed in full at
  full resolution: para, fact box, shb, etvous, Q68/Q69 notes, Q78
  stem all render correctly, no overflow/overlap/footer intrusion.
- Render incident (process note): the first build-7 render driver
  claimed the lock 11:29:33Z and rendered the PRE-Q78 SVGs (the Q78
  scope addition arrived 11:30:45Z, mid-render); its PDFs were STALE
  (pdftotext: "Todos están" 1×, "Todos estaban" 0×) and were
  discarded — no gate was ever claimed on them. The second driver was
  killed by a runtime restart ~11:53:50Z before claiming the lock.
  The third driver claimed 12:13:27Z and produced the final PDFs,
  verified to contain "Todos estaban" 1× / "Todos están" 0× in both
  print and web text. A scope addition that lands mid-render
  invalidates that render — re-render and re-verify the PDFs.

## Adjudications (no source change)

- Freeze diff (build 5): TOTAL added CJK 3532; TOTAL added Latin
  93 (unexpected 93). The +1 vs build 4 (92) is the Q140 Latin
  run now ending "=  " (fix3). The rest are re-wrapped Spanish
  fragments (same words, new line breaks) and P8 answer-key line
  prefixes. No Spanish content lost. Net-lost Latin vs core:
  masthead "LUCERNA SPANISH WEEKLY" (replaced by Japanese
  masthead "スペイン語週刊", verified in the P1 SVG); "belén" ×1
  (embedded in the core's Chinese reader-letter prompt; katakana
  ベレン in Japanese); P8 note attributions (core Chinese notes
  citing article titles, replaced by Japanese notes).
- Registry keydiff [137, 138, 150]: 137/138 are legitimate
  Japanese translation-exercise keys (same as the es-en precedent).
  Q150: DECISION — KEEP the Japanese key ("自由回答 — モデル文は
  このページの下にあります"). It is reader-facing via text.md:1383
  ("150. [B1] 作文 — 自由回答 — …"), so freezing the core's
  Chinese string would leak Chinese into this edition's
  reader-facing text. es-en froze it in Chinese (its text.md:1383
  carries the Chinese string) — a wart there, not a rule to follow.
- p8 compare: CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- Boxtitle OBSERVE (2, inherited from core, verified on cards):
  P2 title over +134.0px (core +112.0px); P5 title over +17.7px
  (core +17.7px). Both land in empty next-column space.
- D2 unmatched junctions (9): 8× footer masthead "刊→V" at y=2624
  and 1× p8 header "✓ = モデル文" at y=1302 — the footer/header
  U+3000 separator lines are not matched as spaced junctions by
  the PDF-line alignment; not defects.

## Process note (not an edition defect)

- The completion builder's first build-5 gate script (`build5.sh`)
  used wrong CLI syntax for freeze.py / p8.py / boxtitle_check.py /
  spill_sweep.py (guessed from memory instead of reusing
  `gates4.sh`), producing rc=2 / rc=1 errors in `build5.log`.
  Those were script errors, not edition failures. The gates were
  re-run with the exact `gates4.sh` commands as `gates5.sh`
  (rc=0 throughout). The misleading rc lines remain in `build5.log`;
  the authoritative gate log is `gates5.log`.
- Same class of mistake in build 6, caught before it mattered: the
  first `gates6.sh` (sed-derived from `gates5.sh`) pointed
  `dump_reg.py` / `three_way_check.py` at the new scratch dir, where
  those scripts do not live — dump_reg RC=2, three_way RC=2, and the
  registry copy taken was the stale build-5 one (its notes still
  showed the three pre-fix strings). The SVG gates in that run were
  valid (all rc=0 on build-6 SVGs), but dump_reg + three_way were
  re-run fresh from the correct paths (rc=0 both; registry 150,
  three-way (a) 147/150 diff=[137,138,150], (b) printed 150/150,
  registry vs printed 150/150, (c) 150 checked missing=[]) and the
  full `gates6.sh` was then fixed and re-run end-to-end (all RC=0)
  so `gates6.log` is one clean authoritative run. The stale-registry
  copy was overwritten. Lesson (again): reuse the exact prior
  commands; a gate that did not run is not a pass.
