# WEEKLY-KIT — 2026-w51-de-ko (German core + Korean explanations)

- Edition: `2026-w51-de-ko`. Week: 14–20 December 2026. VOL.8.
- Target: German. Reader language: Korean (ko). Levels A2–B2. 150 exercises.
- Donor reference: `2026-w51-de-en` (FINAL). Translation-memory precedent:
  W50 `2026-w50-de-ko` (furniture, type labels, bridges).
- Status: FINAL candidate — one full self-proofread round with zero issues
  (`proofread-round1.md`). NOT published (no insert/commit/push by this build).

## §1 Frozen core (core-de, proofread round 5, 0 issues)

- 150 exercises: A2 69 / B1 68 / B2 13; by page 10/18/18/18/18/18/12/38.
- MUSTER 100 words. Lead «Vier Kerzen, ein Finale».
- Core SHAs (frozen, do not modify `core-de/`):
  - print `Die-Lucerna-VOL8-de.pdf`: 7,428,649 B,
    `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - web `Die-Lucerna-VOL8-de-web.pdf`: 1,193,560 B,
    `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - ABSTRACT: 269 B,
    `3becb811480a21d25c63363243f0f7c7afdd5735b3fdd75f4a124548549a7306`
- This edition's SHAs:
  - `2026-w51-de-ko.text.md`: 49,841 B,
    `c093d7d29ba7a524cc4f58251d9053d8e4ea5ca532e34f63bcdfc88a226f11e7`
  - print `Die-Lucerna-VOL8-de-ko.pdf`: 10,114,986 B,
    `e5c91a05b8ed89631186bbbbd5829642102a62a4c6e15de0580f46258a5a498e`
  - web `Die-Lucerna-VOL8-de-ko.web.pdf`: 1,471,008 B,
    `c1fb71d39a9029a01d1d6a23662ecd03ddf70024a25effa1c5707f397149df2a`
  - ABSTRACT: 374 B,
    `663f87b2c30d82c1958108c72109485baecded3f564c13b9e4cdc925b9a75f4d`

## §2 Translation scope (fan-out only)

- Translated ONLY the explanation layer into Korean: bridges/glosses, vocab
  `words` lists, P7 `tb` explanations after `=`, clinic notes (3rd element),
  P7 intro at y=262, `defer`, word-of-week explanation, phrases 2nd elements,
  masthead/tagline/top strip, "More on page 3", BLITZQUIZ caption,
  "Answers on page 8", "The data of the week", etvous, instr + type labels,
  P8 key notes (4th arg) and match_set note lists.
- FROZEN (German, untouched): articles, headlines, exercise stems/options/
  matching words, keys (3rd arg), MUSTER text, captions, heads, box titles/
  items, chart labels, table rows, P7 lesson paras/examples, clinic wrong/
  right sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
  `— SEITE n —` separators.
- P8 note rule (W50 de-ko / W51 de-ja precedent): translate German
  explanatory words; keep bare data/dates/scores/arithmetic/verb forms/
  compound splits/notes identical to the key; counts with German unit words
  ARE translated (e.g. `7 Tage`→`7일`, `42 Stimmen`→`42표`).
- 113 of 150 notes translated; registry freeze: page/level/key identical
  150/150, notes differing exactly 113 (all intended translations).

## §3 Korean furniture (W50 de-ko precedent, VOL.7→8)

- Footer: `Die Lucerna　독일어 주간지 VOL.8　본문은 독일어　해설은 한국어`;
  page line `제 {n} 면 / 총 {total} 면`; gloss prefix `해설 — `;
  P8 separator `— 제 {n} 면 —`; top strip
  `WÖCHENTLICH AUF DEUTSCH　매주 한 번`; subtitle
  `독일어 주간지　VOL.8　네 번째 대림절과 핸드볼 결승`; tagline
  `독일어 본문　한국어 해설 — 한국인 독자를 위한 판`;
  `Antworten auf Seite 8`→`정답은 8면에 있어요`; `Auswahl:`→`선택:`;
  P8 band `ÜBUNGEN & ANTWORTEN　연습과 정답` /
  `SCHLUSSTEST　기말 테스트　Alle Antworten unten auf dieser Seite　모든 정답은
  이 페이지 아래에 있어요`; MUSTER `MUSTER　모범 글 (100단어)`; ANTWORTEN
  header `ANTWORTEN　모든 정답과 간단한 설명(1–8면)`.
- Type labels: Lückentext→빈칸 채우기, Multiple Choice→객관식,
  Richtig oder falsch→참·거짓 가리기, Satzbau→문장 만들기,
  Umschreiben→다시 쓰기, Wortpaare→단어와 뜻 연결하기, Dialog→대화,
  Schreiben→글쓰기. Instr: Ergänzen→채우기, Rechnen→계산하기,
  Entscheiden→가리기, Ordnen→순서 맞추기, Ordnen Sie zu→단어와 뜻 연결하기,
  Umschreiben→다시 쓰기.
- Bridges use W50 de-ko exact forms where they exist (e.g.
  `Ergänzen Sie die Daten aus dem Artikel.`→`기사에서 날짜를 찾아 채우세요.`).

## §4 Images (from core-de KIT §4 / assets/CREDITS.md, all PD/CC0, reused as-is)

- P1 `adventskranz4.jpg` (CC0, PHILIP János 2015).
- P3 `weihnachtsmarkt1930.jpg` (Wilhelm Ritter, d. 1948, PD).
- P4 `kopfball.jpg` (DVIDS, PD).
- P7 `lesesaal.jpg` (Carol M. Highsmith, PD).
- P8 `fussball1905.jpg` (unknown photographer 1905, PD).
- P5/P6 use self-made charts. `assets/` copied from core-de incl. CREDITS.md.

## §5 Build steps (all Python via tools/venv/bin/python)

1. Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/
   scratch-fanout-de-ko-dec09/` — `build/` (working copy), `build-core/`
   (core reference), `map_ko.py` (181 rules) + `apply_map.py` (quote-aware,
   longest-first; PAIRS for key==note dates) + `patch_build.py`
   (dy floor, svglib KR + D2 fix, render filenames, verify.py adaptation).
2. `run.py` in `build/` (rc=0, TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE).
   Flow ends vs core: P1-headline 1836 (same), P2-ex 2270, P3-ex 1954,
   P4-ex 2283, P5-ex 2220, P6-ex 2235, P7-B2 1381, P8-keys 2264/2560 (core 2327).
3. `verify.py` in `build/` then in the edition dir (rc=0 both; SVGs
   byte-identical after re-run; P8 floor 13.0 SVG units = 9.75 pt, exactly at
   floor; MUSTER 100 words; CJK on all 8 pages; fullwidth punctuation 0).
4. Render under the shared lock (`tools/render.lock.d`, 3-line owner.txt,
   memory ≥500 MB re-checked before each page): `render_serial.py` p1–p8 +
   `pdf` merge → print PDF; `tools/webpdf.py svg/
   Die-Lucerna-VOL8-de-ko.web.pdf` → web PDF (1,471,008 B; images already
   JPEG/DCTDecode via webpdf downscale, no further slimming needed).
5. `.text.md`: `export_deko.py` (AST exporter adapted from ko-ja `textmd.py`
   to the de-en format; loop-aware expansion; cnums/dnums from the registry),
   then `append_answers.py` (150/150 verified, item 150
   `150. [B1] 글쓰기 — offene Aufgabe (자유 채점)`, no fullwidth brackets;
   pre-answers backup kept in scratch).

## §6 Fixes during this build

1. **Key==note date hazard (registry).** Plain rules for `20./18./21. Dezember`
   translated the KEY as well as the note (ex. 2/12/14). Fixed by removing
   those three plain rules and handling all 12 date-note occurrences as exact
   `"KEY", "NOTE"` fragment PAIRS with asserted counts (incl. `"B",
   "18. Dezember"` ×4). Registry re-verified: 0 key mismatches, 113 note diffs.
2. **P1 LINEX occlusion (proofread round 1).** Hangul full-em ink of the
   word-of-the-week 2nd line crossed the row-B rule at y=1844 (de-en's Latin
   ink clears it by ~1 px at the same baseline). Fix: `content12.py`, 2nd
   para `wy + 10` → `wy + 14`; text unchanged. Re-ran run + occlusion audit
   (0 flags) + verify + full re-render.
3. **verify.py subtitle check.** The P1 tagline check used raw-SVG substring
   match, but ASCII spaces split CJK runs in raw SVG (`독일어` | ` ` |
   `본문　한국어`). Changed to joined-text check.
   (`"독일어 본문" in norm(" ".join(all_texts["p1-front.svg"]))`.)
4. **Exporter gaps found by the de-en structural diff (fixed in
   `export_deko.py`):** calls inside assigned values (`hy = p.para(...)`,
   `cy = caption(...)`) were skipped; `fa`/`fb` receivers missing; loop items
   were collapsed by the per-page head dedup; U+3000 was collapsed to ASCII
   space; `is_prose` failed on U+3000-only strings; box titles dropped.
   After fixes: EXERCISE 124/124, MATCH 24/24 vs de-en; every remaining
   line difference is an English→Korean explanation translation.

## §7 Gates (logs in scratch-fanout-de-ko-dec09/)

- `freeze.py baseline` (core re-render): **8/8 byte-identical**; core SVGs
  unchanged by the run.
- `freeze.py diff` core vs edition: added CJK 2173 chars, all Hangul/U+3000
  (no Han/Kana/Cyrillic); added Latin 216 strings, all adjudicated — run-split
  fragments of frozen German text (gloss/vocab/tb/clinic lines, `VOL.8`
  footer splits) and P8 key-flow fragments (`N. key (note…`) split at Korean
  note boundaries; no new German content. Removed strings are the replaced
  English furniture + German-note key strings. **PASS.**
- `p8.py compare`: **CLEAN** — core 150 noted, edition 150 noted,
  missing=[] extra_count=0 keydiff=[].
- `occlusion_audit.py` (selftest OK): **0 flags** (core 0; NEW vs core 0).
- `pdftotext` print vs web: **byte-identical** (102,855 B each).
- `.text.md` structural check vs de-en: EXERCISE 124/124, MATCH 24/24;
  remaining diffs are translations + de-en stub-exporter artifacts (bare
  `145.`–`149.` chip numbers; this export carries the full option lines
  instead, matching the printed page).

## §8 TO-FILL (carried verbatim from core)

Handball-EM final + semi results; Bundesliga MD14 results; Darts-WM R1
results; Bundesrat Pflege decision result (Fri 18 Dec); Sachsen-Anhalt vote
result; real reader letters. Nothing invented.

## §9 Notes

- P2 RECHNEN dy floor 1545 ported from de-en (same geometry hazard).
- svglib.py: CJK variant SC→KR; D2 trailing-space fix ported from de-ja.
- Render lock: one stale empty `render.lock.d` (no owner.txt, 9h old, no
  render process) was removed with `rmdir` before claiming; lock claimed
  with the standard 3-line owner.txt and released by trap.
- Memory during this build: 297–955 MB available; renders ran only when
  ≥500 MB (one attempt stopped at 297 MB, lock released, retried later).
