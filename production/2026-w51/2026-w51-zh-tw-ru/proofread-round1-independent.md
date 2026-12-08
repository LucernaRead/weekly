# Proofread round 1 — INDEPENDENT — W51 zh-tw-ru (VOL.8)

- Date: 2026-12-07. Proofreader: fresh independent subagent (did NOT build
  this edition, did NOT do the builder's self-proofread).
- Method: read the builder's `proofread-round1.md`, the FINAL core's
  `proofread-round3.md` (FINAL — 0 issues, build 5), the SOP §9 abstract
  rule, and the W50 zh-tw-ru precedent; verified the three artifacts by
  SHA before starting; extracted both PDFs with `pdftotext -layout` and
  read all 8 pages' visible text end-to-end; viewed all 8 rendered cards
  (`cards/*.png`); re-ran every gate myself on the final artifacts
  (freeze diff --strict-cjk, freeze baseline on the core, p8 extract +
  compare, occlusion audit, checks.py, spill sweep, boxtitle check, head
  check, run.py on a scratch copy, PyMuPDF font minima); verified the
  target text at character level (CJK-stream diff core vs edition, AST
  literal comparison of build sources); compared all 150 Russian P8
  notes against the core's Chinese notes with number/date normalisation;
  ran an independent char-level D2 scan on the print PDF; re-checked the
  headline facts against fresh web sources and weekdays with `date -d`.
- Artifacts verified (SHA-256, sizes match the brief exactly):
  print `Lucerna-VOL8-zh-tw-ru.pdf` 12,225,074 B,
  `a9fbf0ec1978205ac7283cdd74bad3f704da2a4d60f6a9b2b7837030553113a5`;
  web `Lucerna-VOL8-zh-tw-ru-web.pdf` 2,334,123 B,
  `2132096f6ee70df062e18c29a75bb98fc984c464fbf1bb5a3950e092a9dc0cf4`;
  `2026-w51-zh-tw-ru.text.md` 65,072 B,
  `f2b1671b73b10685de99cf86936fa99c13c3189115c016e4fdc72c21e877e5af`.
  Both PDFs 8 pages.
- Note: the task brief named the scratch dir
  `scratch-proof-zh-tw-ru-dec07`; it does not exist. The builder's logs
  live in `hidden_files/w51/scratch-fanout-zh-tw-ru-dec07/`. My own gate
  outputs are in
  `hidden_files/w51/scratch-proof-zh-tw-ru-ind-dec07/` (gates.log,
  freeze-diff*.json, p8-extract.json, p8-compare.json, occlusion.json,
  spill.log, boxtitle.log, head.log, run-copy.log, d2_scan.log,
  cjk_pure.log, notes_compare2.py output, p8-notes-joined.json).

## 1. Target identity — VERIFIED

- `freeze.py diff --strict-cjk` core vs edition: rc=0, **0 added CJK
  characters on all 8 pages**.
- Independent CJK-stream diff (SVG text, per page, core vs edition):
  P1–P6 insert 0 / replace 0 — the edition's CJK is a pure subsequence
  of the core's (deletions are the core's Chinese explanation layer
  only). P7 has one 7-char alignment artifact in the A2 word list
  (`極大期輻射點火流星` — the same four words, listed as vocabulary
  items instead of inside the core's Chinese sentence). P8 has two short
  alignment artifacts in the key list where fill-in keys print
  adjacently once their Chinese notes are replaced by Russian notes
  (e.g. `嵐短袖`, `極大期火流星漲價嵐萊爾富兌換封路金標籤萊爾富法厄同四`)
  — every character is a core key word; no new target text.
- AST literal comparison of build sources (`content*.py` + `bslib4.py`):
  **edition-only pure-CJK literals: 0**. The 130 core-only pure-CJK
  literals are all Chinese explanation-layer strings (glosses, P8 key
  notes, badge `繁體中文正文　繁體中文講解`, footer fragments) — nothing
  that is target content. (The builder's KIT §4 cites 685/283 for these
  counts under a different counting basis; my independent counts are 392
  edition pure-CJK literals total and 130 core-only. The substantive
  result — edition-only set EMPTY — agrees.)
- Captions byte-identical to the core: all 6 image captions + credits
  (Monet Water Lilies, rain, basketball, harbour, books, notes) are
  Chinese as in the core, confirmed by the CJK-stream check (insert 0)
  and by visual check of all 6 cards carrying images. The W50 precedent
  claim is essentially right but imprecise: W50 zh-tw-ru itself fails
  strict-CJK by one character (`賣` ×1 on P7 — a word-list repetition of
  完售, not a caption). This edition is stricter than W50: 0 added CJK.
- Registry: builder's `reg-core.json` / `reg-edition.json` (150 each)
  agree on all 150 (n, page, level, type, key) tuples; `p8.py compare`
  vs core: **CLEAN, missing=[], extra_count=0, keydiff=[]**.
  Ex. 71 key unchanged (`周杰倫`, P5 stem + P8 key 71). Ex. 114 key A
  and ex. 134 key 20 (the core round-2 fixes) confirmed in print.
- Model answer ex. 150: MODELO NCHARS = **140** in both edition and
  core source; printed `150. ✓ Открытое задание — образец выше
  (140 иероглифов)` matches.

## 2. Explanation layer fully Russian — VERIFIED (in print)

- Bands, heads, box titles, keys header, footers, badge
  (`繁體中文正文　Объяснения на русском`), `Страница N из 8` — all
  Russian. Full Latin-token audit of the printed text (102 distinct
  tokens): every Latin token is an intentional keep — exercise option
  letters (A/B/C, a/b/c/d), brand/named entities (LINE, Facebook, HBL,
  IMAX, INFINITY VISION, MIRROR, MrBeast, Spotify Wrapped, ETtoday,
  Threads, YouTube, PTT, TSMC, TPBL, WTT, CTMA Centre, DoReMi),
  masthead furniture inherited from the core (`TAIWAN AND HONG KONG`,
  `THE BIG STORY` — also in the core, line 14; `Next week (VOL.9)` —
  also in the core, line 735), photo credits inherited from the core,
  and the verbatim English TO-FILL paragraph (required carryover).
  No leftover English furniture.
- All 150 Russian P8 notes compared against the core's Chinese notes
  with normalisation (24-hour clock, 萬 → thousands, month words vs
  numbers, comma/thin-space thousands separators, day ranges):
  **0 factual discrepancies** after normalisation. Apparent mismatches
  are all format artifacts (22:00 for 晚上10點 ×7, 06:30 for 早上六點半
  ×2, 02:00 for 凌晨2時, 2.8萬人 → 28 000 ×2, 6萬人 → 60 000,
  10萬袋 → 100 000, февраля for 2月, ноября for 11月, 21:33 for
  晚上9點33分, 23:59 for 晚上11點59分). This matches the builder's §1
  claim and I verified it independently from the printed SVGs, not
  from their notes.

## 3. D2 scan (eaten spaces at Latin/Cyrillic+CJK junctions) — NO DEFECT

- Independent char-level scan (PyMuPDF `rawdict`) of the print PDF:
  **89 Cyrillic/Latin↔CJK abutments with no space glyph**.
- The 10 Cyrillic↔CJK junctions (the D2-relevant class) ALL render
  with a normal word space: gaps 2.48–4.04 pt
  (`50嵐 на севере` ×3, `周杰倫 воз…`, `工展會 бол…`, `萊爾富 сто…`,
  `兌換 и`, `50嵐 на севере` P2/P5/P8). For all 8 distinct bigrams the
  edition source contains the space (`50嵐 на севере`,
  `周杰倫 возглавляет`, `от 萊爾富 стоит`, `на 工展會`, `兌換 и`…);
  `pdftotext` also extracts them with spaces, and the P2/P5/P8 cards
  show the spaces visually. None eaten — unlike the ko sibling's
  `WTT홍콩` (0.8 pt) and the pt sibling's one genuine case.
- The other 79 abutments are Latin↔CJK with gaps −1.79…0.14 pt
  (`IMAX廳`, `LINE刪帳號`, `WTT香港總決賽`, `HBL男子組`, `ETtoday全站`,
  `MrBeast稱霸`, `TPBL本週`, `Facebook、`, `INFINITY VISION」`,
  `Wrapped哪天`…): all 48 distinct bigrams occur identically in the
  core's printed text — they are Chinese-text conventions with no space
  in the source, inherited byte-identically. Negative gaps are normal
  Latin-glyph side-bearing overlap against CJK, not eaten spaces.
- Control: 10 space-glyph Cyrillic/Latin _ CJK junctions present
  (`на 工展會`, `от 萊爾富`…), and the identical phrase renders with
  its space in both PDFs (print/web `pdftotext` byte-identical).
- **D2 verdict: this edition has no eaten space.**

## 4. Facts / dates / numbers — RE-CHECKED against fresh sources

- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon,
  Dec 15 Tue, Dec 16 Wed, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu,
  Dec 30 Wed, Dec 31 Thu — all correct as printed.
- Geminids: IMO peak Dec 14 14:00 UT = **22:00 Taipei**, ZHR **150**,
  moonset ~21:33 on Dec 14, best until ~02:00 Dec 15, parent 3200
  Phaethon — confirmed by fresh search (IMO 2026 calendar via
  kfconcept/madspace/startgaze; 14:00 UT + 8h = 22:00 local).
- Dune 3 **Dec 15** Taiwan / Avengers **Dec 16** Taiwan / both US
  Dec 18 — confirmed by fresh search (yasuee: "Taiwan openings on
  December 15 and 16, respectively"; iddeya/ctribesociety: Dune
  international from Dec 16, US Dec 18).
- Taipei Marathon **Sun Dec 20 06:30**, full 9,000 / half 19,000 /
  ~28,000 total, Gold Label — confirmed by fresh search (official
  regulations via taiwanwhatson/fatmarathoner/asiaruncalendar).
- All other counts/prices/dates in glosses and keys re-checked against
  the core (FINAL, round 3) and agree: Monet Dec 12–2027-04-13 /
  57 works / 53 artists / 400 / 500; Andy Lau 20 shows from Dec 18;
  MIRROR 14 shows Dec 11–26; Taichung carnival Dec 14–Jan 3 / 17 m
  tree; Braves 4–0; lucky bag 249 / 100,000 / draw Feb 19 2027;
  cold-front definition Taipei ≤14 °C / 30-yr average Dec 8; LINE
  deadline Dec 31 23:59; 健康幣 1,000 coins; German Christmas Market
  Taoyuan Dec 18–20 / 73 booths / 15 local vendors / 中正路1188號
  (core round 3 verified against GTO official page + 工商時報）.

## 5. TO-FILL ×1 / F-MAIL / red line / reader-facing rules

- **TO-FILL: exactly 1** — P2 weather box
  (`本週天氣　Погода（待補）`): verified facts only + the English
  paragraph carried over verbatim ("No cold air mass yet as of Dec 7.
  A cooling signal is expected around Dec 14. Daily temperatures
  Dec 14-20: TO-FILL after the CWA weekly forecast."). `TO-FILL`
  occurs 1× in the whole print text. No Dec 14–20 temperature is
  stated anywhere in the issue. Boxed and unfilled, confirmed on the
  P2 card.
- **F-MAIL:** P7 readers' corner prints the editor's example letter
  (labelled 「編輯範例」) + the deferral disclosure (VOL.7 promised
  real letters; none arrived; example repeated; promise rolls to
  VOL.9), with the Russian grey note "Пример редакции, а не
  настоящее письмо. Обещание переносится на VOL.9." No reader letter
  invented. ✓
- **Red line:** no international politics; no Chinese domestic
  politics. Content is meteors / films / exhibition / concerts /
  marathon / sports / year-in-review / weather / LINE / lucky bag. ✓
- **Reader-facing rules:** no internal labels, codes, week numbers
  (only issue number VOL.8 + page furniture 第N版／共8版）, no
  "cover", no language-country kickers beyond the masthead furniture
  inherited from the core; title
  「今晚流星雨，抬頭就能看」 free of the masthead name; 8 pages
  (multiple of 4). P7 quotes: all 8 verbatim from this issue's
  articles with Russian glosses + page refs (с. N) — spot-verified
  against their source pages. ✓
- **Exception — see §8 (the one issue):** `ABSTRACT.txt` is in
  English, not the reader's language.

## 6. Gates re-run by me (final artifacts)

| Gate | Result |
|---|---|
| `freeze.py diff --strict-cjk` (core vs edition) | **rc=0, 0 added CJK** on all 8 pages |
| `freeze.py baseline` (core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged |
| `run.py` on a scratch copy of the edition | **TOTAL 150**, zero warnings; all 8 regenerated SVGs **byte-identical** to the shipped ones |
| `p8.py extract` (edition P8) | **150/150** |
| `p8.py compare` (core vs edition P8) | **CLEAN**, missing=[], extra_count=0, keydiff=[] |
| `occlusion_audit.py` (edition svg) | selftest OK, **0 flags** (incl. fine-line-through-text classes) |
| `checks.py` (edition) | **PASS** — 8 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `spill_sweep.py` | **0 SPILL**, 168 OBSERVE (same non-spill classes as the core's 152) |
| `boxtitle_check.py` | **0 DEFECT / 0 OBSERVE**, 49 titles, 762 body lines |
| `head_check.py` (build log) | **PASS, 0 defects** |
| PyMuPDF font minima, both PDFs | **[12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt** — exactly the core's; 0 spans below 9.75 pt |
| Print vs web `pdftotext -layout` | **byte-identical** (116,897 bytes each) |

## 7. Visual check — all 8 cards viewed

- **P1:** masthead + badge, lead + 2 gloss boxes, rail
  (Метеоры / На этой неделе / Слово недели), quiz
  (Быстрый тест / Слова заголовков), footer "Страница 1 из 8". Clean.
- **P2:** band 生活 Жизнь; weather TO-FILL box; 你呢？ grey para
  2 lines inside its box; Факты недели; rain photo + Chinese caption.
  Clean.
- **P3:** German Christmas Market article present (W50 promise 1);
  match_set 43–46 fits; Monet image + Chinese caption; 4 glosses
  in-box; rail (Фильмы / А ты? / Моне / Концерты). Clean.
- **P4:** Russian chart title + caption clear of the 本週賽程 box;
  詞卡 in place; byline 1 line; HBL para flows across columns with
  the one-line continuation at the top of column 3 (same as the core,
  core round-3 observation 1). Clean.
- **P5:** 福袋小檔 grey para 2 lines inside its box; ex. 71 present
  (stem + key 周杰倫）; match 79–82; harbour photo + Chinese caption.
  Clean.
- **P6:** timeline chart title + caption in Russian, no overlap with
  數字一覽 box; heads По шкале времени / Тест по чтению fit. Clean.
- **P7:** three columns (Метеоры / Цены / Слова о забеге), all heads
  fit; B1 ends 1543/1560, B2 1553/1560 (tight but passing, as in the
  core); error clinic (3 items, Russian notes); sentence frame;
  readers' corner + disclosure; 8 quotes with Russian glosses +
  page refs; VOL.9 preview; books image clear of the quotes hline.
  Clean.
- **P8:** sections A–F with Russian heads; writing strip + 140-char
  model answer; keys header in Russian; all 150 keys with Russian
  notes, page separators — Страница N —; last key (150) well above
  the footer; notes photo + caption. Clean.

## 8. Issue found (1)

### 1. ABSTRACT.txt is in English, not Russian (SOP §9 violation)

- **Location:** `2026-w51-zh-tw-ru/ABSTRACT.txt` (284 bytes).
- **Evidence:** the file reads (verbatim): "Lucerna Traditional
  Chinese Weekly, VOL.8, 14–20 December 2026: the Geminid meteor
  shower, Dune 3 vs Avengers 5, the Taipei Marathon, Monet in Taipei,
  the Hong Kong concert season and the Taichung Christmas carnival —
  150 exercises from A2 to B2 with all explanations in Russian."
  SOP §9 (user instruction 2026-10-22, `SOP-2026-w51.md` line 187 /
  repo `SOP.md` line 187) requires the abstract to be written **in the
  reader's native language** ("用读者母语原生撰写的一段摘要"). The
  W50 zh-tw-ru precedent is Russian ("Еженедельник Lucerna на
  традиционном китайском, VOL.7, для русскоязычных: …"), and all
  eight other W51 zh-tw siblings write theirs in the reader's
  language (de/es/fr/it/ja/ko/nl/pt). This edition is the only
  outlier. The abstract feeds the site's list/page description via
  the md frontmatter `abstract` field, so Russian readers would see
  an English description for a Russian-explained edition.
  The edition's own `WEEKLY-KIT.md` §1 and §3 claim the abstract is
  Russian ("Abstract: Russian, practice framing (ABSTRACT.txt, 284
  bytes)" / "ABSTRACT.txt: 284 bytes (Russian, single line)") — that
  claim is false on its face; the file is English. (The `.text.md`
  H1 in English is NOT part of this issue: it is the house export
  format, identical in the pt sibling and in W50 ru.)
- **Fix:** rewrite `ABSTRACT.txt` in Russian, single line, no ASCII
  double quotes, practice framing, real topics, masthead name,
  target-language name, A2–B2 and 150 exercises — mirroring the W50
  Russian abstract with W51 topics, e.g.:
  "Еженедельник Lucerna на традиционном китайском, VOL.8, для
  русскоязычных: 14–20 декабря 2026 года — пик Геминид, «Дюна:
  часть третья» против «Мстителей: Судный день», Тайбэйский
  марафон, подлинники Моне в Тайбэе, концертный сезон в Гонконге и
  рождественский карнавал в Тайчжуне — 150 упражнений от A2 до B2,
  с объяснениями на русском."
  Then update the two `WEEKLY-KIT.md` byte-count mentions (§1, §3)
  to the new file size. No re-render is needed (the abstract is not
  printed in the PDFs and is not in `.text.md`); per SOP §8 a fix
  still requires a fresh full re-proof round before FINAL.
  I did not edit the file (per task: no edits to edition sources).

## 9. Observations (not defects, no fix)

- P5 gloss for the lucky bag drops the "約231萬元" (approx. NT$2.31M
  prize value) detail present in the core's gloss; the fact remains in
  the P5 article and in P8 key 114's note. Gloss shortening for fit,
  as in the builder's §5.
- P3 glosses drop the clauses the builder lists in §5 (US comparison,
  Water-Lilies mention, AsiaWorld-Expo, carnival theme name); all
  facts remain in the issue's articles and exercises.
- P2/P5/P6 glosses run longer than the core's but their flows end with
  margin — left unshortened deliberately (builder §5); verified on
  the cards.
- Ex. 71 ambiguity noted in core round-3 observation 6 (MrBeast as a
  defensible alternative answer to 周杰倫） carries over unchanged
  from the FINAL core — not a defect of this edition.
- KIT §4 cites 685 pure-CJK literals / 283 removed; my independent
  AST count is 392 / 130 under a stricter purity definition. The
  substantive claim (edition-only set EMPTY) is verified; the counts
  differ by counting basis only. Not a product defect.

**Verdict: NOT FINAL — 1 issues.**

### 1. ABSTRACT.txt is in English, not Russian (SOP §9 violation)

- **Location:** `2026-w51-zh-tw-ru/ABSTRACT.txt` (284 bytes).
- **Evidence:** the file is entirely in English ("Lucerna Traditional Chinese Weekly, VOL.8, 14–20 December 2026: the Geminid meteor shower, Dune 3 vs Avengers 5, the Taipei Marathon, Monet in Taipei, the Hong Kong concert season and the Taichung Christmas carnival — 150 exercises from A2 to B2 with all explanations in Russian."), while SOP §9 (user instruction 2026-10-22) requires the abstract in the reader's native language; the W50 zh-tw-ru precedent is Russian and all eight other W51 zh-tw siblings write theirs in the reader's language. The edition's own WEEKLY-KIT.md §1/§3 falsely claims the abstract is Russian.
- **Fix:** rewrite `ABSTRACT.txt` in Russian, single line, no ASCII double quotes, practice framing, real topics, masthead name, target-language name, A2–B2 and 150 exercises — e.g. "Еженедельник Lucerna на традиционном китайском, VOL.8, для русскоязычных: 14–20 декабря 2026 года — пик Геминид, «Дюна: часть третья» против «Мстителей: Судный день», Тайбэйский марафон, подлинники Моне в Тайбэе, концертный сезон в Гонконге и рождественский карнавал в Тайчжуне — 150 упражнений от A2 до B2, с объяснениями на русском." Then update the two WEEKLY-KIT.md byte-count mentions (§1, §3) to the new file size. No re-render needed; per SOP §8 a fresh full re-proof round is required before FINAL.
