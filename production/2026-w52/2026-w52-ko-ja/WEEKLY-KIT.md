# WEEKLY KIT — 2026-w52-ko-ja (fan-out from core-ko, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`, 0 findings after 2 boxtitle fixes during
build); **not final** — a fresh full independent proofreading round follows.
No insert, no commit, no push, no index.json change (per brief).

Fan-out of core-ko (round-3 FINAL; core four SHA recomputed before and after
work and matched dispatch/KIT exactly). Only the explanation layer was
translated to Japanese, natively written; all Korean target content
(articles, headlines, stems, keys, facts, captions, model text, TO-FILL
markers) is byte-identical to the core except the three sanctioned
translation keys Q137–139 and the Q140 stem direction change (JA→KO).
Reference editions: 2026-w51-ko-ja KIT (furniture/type names) and
2026-w52-ko-en KIT (build/gates).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia; Korean has no article).
  Foot line: `Lucerna　韓国語週刊 VOL.9　LUCERNA KOREAN WEEKLY　韓国語本文　日本語解説`;
  page line: `第{n}ページ／全8ページ`. Gloss prefix: `訳注｜`.
- Dual CJK font layering: Korean core runs use Noto Serif/Sans CJK **KR**
  faces; Japanese explanation runs (kana + Han + Japanese punctuation
  、。・ー and fullwidth ％／：＝～（）) use Noto Serif/Sans CJK **JP**
  faces (`svglib.py` `_is_jp` / `_jp_index`, TTC JP=0 / KR=1). No SC face,
  no single-face default. Verified in SVG family census (JP sans on all 8
  pages, JP serif on P8) and pdffonts (print + web: Newsreader,
  Noto Serif/Sans CJK KR, Noto Serif/Sans CJK JP, UnifrakturMaguntia only).
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry,
  noted set 150/150. P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed flate_to_jpeg **q80** (no q85 needed;
  raster diff below), text layer byte-identical to print.

## Contents (same as core-ko; Japanese is the explanation layer only)

- **P1 표지 (A2)** — Christmas Friday + 3-day break; SBS Gayo Daejeon 30th,
  first two nights (Dec 24–25, 44 teams, Kintex, six MCs); Dongji, flu
  flash; calendar, contents, word 「연휴」, briefs, lightning quiz 7–10.
- **P2 생활 (A2)** — Dongji Dec 22 05:50, red-bean porridge; Gwanghwamun
  market, Cheonggyecheon lanterns, Hangang market (13:00–21:00); Seoul
  Plaza rink; cake/KTX booking; winter break differs by school.
- **P3 문화 (A2→B1)** — Year-end awards map (Dec 18 → 24·25 → 26 → 29–31);
  two-night lineups by generation; cinema holiday; winter festival 52 days;
  confirmation box in future tense for the two nights.
- **P4 스포츠 (B1)** — Gwangju FC stay up (1–1, then 2–1 a.e.t., agg 3–2,
  winner 延長前半3分); ski resorts' warm-December temporary closures;
  Christmas-day pro games.
- **P5 청년 (B1)** — OTT Christmas releases, tvN drama Dec 26/27, season
  songs, winter break, six MCs (An Yu-jin 5th year; Jisoo first time
  hosting a year-end music festival / Gayo Daejeon).
- **P6 깊이 읽기 (B2)** — KDCA week-49 flu deep read + official bar chart
  (441 / 460 / 930 / 1,361 / 1,738); banner インフルエンザ入院、7年で最多;
  chart note states official data, not practice data.
- **P7 말 공부** — A2 weekday/date -에, B1 -부터 -까지, B2 처음으로/-이래;
  error clinic; pattern ~는 게 좋아요; readers' letters (editorial example
  + disclosure); 8 quotes verbatim with Japanese translations; VOL.10 teaser.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Japanese keys; Q140 JA→KO) / matching / dialogue /
  writing (model 158 chars) + all 150 answers with Japanese notes.

## Translation scope

- Japanese: glosses (`訳注｜` prefix), exercise instructions and glosslines,
  type names （穴埋め 48, 選択問題 52, 組み合わせ 16, 文型変換 4, 文を作る 8,
  正誤 4, 空所補充 13, 翻訳 4, 作文 1), box-title and band glosses,
  furniture, foot/page lines, P7 quote translations, error-clinic and
  pattern notes, reader-letter disclosures, And-you prompts, answer-key
  notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching paragraphs,
  example letter, model text, TO-FILL markers and surrounding wording,
  section heads, box titles' Korean part.
- Map: 257 entries / 495 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-ja/map.json` + `apply_map.py`), plus 2 boxtitle
  shortenings and the P6 banner / ABSTRACT wording fixes (see SYNC-LOG.md).
- Defect-class handling: 연휴 = 連続した休み everywhere glossed (count sweep:
  48 Korean occurrences in source, 16 Japanese gloss/note lines, 連休 0,
  祝日 only in 공휴일 = 公式の祝日）; 공휴일 = 公式の祝日； 처음/처음으로 =
  初めて (order sense kept only for 첫날 = 1日目）; Jisoo notes keep the
  年末の歌謡祭（歌謡大戦） scope; 마감/예약대기 notes state 締切日・出発日 and
  the inclusive 2日前まで bound; 의사환자 분율 notes all carry the
  外来患者1,000人あたり denominator, 접종률 notes carry 対象者全体の割合；
  연장 전반 3분 = 延長前半3分 (both notes + match); 고위험군 = 高リスク群；
  생방송 = 生放送； market hours in 24h form (13時～21時, 22時まで）;
  Japanese number format (1,738人, 54.1人, 21時20分, 第49週, 44チーム, 3対2).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-ja`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-ja`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock only;
1s foreground poll).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w52-ko-ja 2026-w52-ko-ja.text.md \
  "Lucerna 韓国語週刊 VOL.9 — クリスマス・歌謡大戦・冬至"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL9-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2026-w52/core-ko \
  --core-svg ../production/2026-w52/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2026-w52/core-ko/svg \
  --edition-svg ../production/2026-w52/2026-w52-ko-ja/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-14)

- Core (recomputed before/after, matches dispatch): text 39,888 B
  `cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`;
  print 725,160 B
  `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`;
  web 1,494,217 B
  `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`;
  ABSTRACT 320 B
  `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
- Edition print PDF (slimmed): 757,531 B (<1MB),
  sha256 `44b522b98338539ae61c6772091fee4025bd539cfd7281f4ec8a94c262f441c6`.
  Raw render 14,544,612 B → flate_to_jpeg q80 13,436,868 B → font_dedup
  757,531 B.
- Edition web PDF (slimmed, q80): 1,617,333 B (<7MB),
  sha256 `b2e733671f695fc1e640c8599e5c339202de4f61b811c83aba0d300d667d494c`.
  Raw 2,460,610 B → flate_to_jpeg q80 1,617,333 B.
- pdftotext print = web byte-identical, 55,993 B (>0); raw vs slimmed text
  byte-identical for both. Raster mean-abs diff raw vs slimmed at 100dpi:
  print max 0.000083, web max 0.000278 (both ≤0.0005, so web stays q80).
- text.md: 41,492 B, 1,135 lines, 558 items, pages 1–8,
  sha256 `45e28b6feabae875e4cae6bf5a79e2dddbbabb6fc05daa0536b3dfbc0fe6d71d`.
  7 TO-FILL markers, 0 U+FFFD.
- ABSTRACT.txt: 532 B, Japanese single line, no ASCII double quotes,
  sha256 `9ab719f2453a316c86ace9315fe036859bc160be254400063cde08574e0b4b0e`
  (masthead, target language, A2–B2, 150 exercises, real topics; flu figure
  stated as 入院患者1,738人 with the 2020年1月第2週1,956人以来 caliber, no
  record claim).
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type 穴埋め 48, 選択問題 52, 組み合わせ 16, 空所補充 13, 文を作る 8,
  文型変換 4, 正誤 4, 翻訳 4, 作文 1; model 158 chars.
- Flow ends: P1 headline 1765/1828, weekend 2246/2290, quiz 2491/2540;
  P2 feature 1404/1540, ex 2309/2580; P3 feature 1216/1560, ex 2234/2580;
  P4 feature 957/1180, ex 2053/2580; P5 feature 1023/1560, ex 2460/2580;
  P6 feature 994/1180, ex 2312/2580; P7 a2 994, b1 1056, b2 1056
  (bottom 1560), col3 1772.3, teaser 2514.3; P8 ex 531/1252, keys
  2500/2540. Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1897.76 pt = 2530.3 px (footer rule 1935 pt,
  37.2 pt clear). P8 answer min font 9.98 pt (floor 9.75 pt).
- PDFs: 8 pages each, 1462.5×2025 pt.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 3,744 chars, all Japanese explanation layer
  (kana/Han; a few Hangul chars quoted inside Japanese notes on P8);
  added Latin strings 3, all adjudicated explanation-layer runs
  (`SBS` in the P3 confirmation box, `87. C — ` re-wrap, `H` in
  モデル文は本ページH区）. No unexplained Korean-core change: every added
  string is a map value, a re-wrap of one, or a composed answer line.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys only).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
  P8 stem-overprint class checked per section on the card: clean.
- `boxtitle_check.py`: 107 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**
  (first run 2 DEFECTs — P2 インフルエンザ予防の心得 +31.2px, P3
  12月の文化カレンダー +1.6px — shortened to インフル予防の心得 /
  12月文化カレンダー, rebuilt, re-run green).
- `spill_sweep.py`: 52 boxes, **0 SPILL** (387 OBSERVE).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**; orphan 0;
  dates verified (Dec 21 Mon … Dec 27 Sun, Dec 9 Wed, Dec 12 Sat,
  Dec 18 Fri, Dec 31 Thu, Jan 1 Fri; `date -d` Asia/Seoul).
- `check_gloss.py`: 3 misses (-부터/-까지/-이래 hyphen headwords) — same
  false positives as core; the words occur attached in prose.
- CJK boundary negative-gap scan (unkerned per-char measurement,
  `<scratch>/boundary_scan.py`): 7,550 run boundaries checked; advance
  negatives are the inherited kern-pair effect (CairoSVG draws unkerned,
  D2 trailing-space fix already in svglib); ink-box adjudication worst
  −3.1px at inherited Korean/Latin boundaries (`'-까지` etc., same class
  as core), Japanese-layer worst −2.6px （放送時間は|SBS, fullwidth 。 ink
  well clear on card). No visible abutment on any card.
- Leakage scan: 0 hits for 译注 / 韩语周报 / 讲解简体 / 连休 / 圣诞 / 歌谣 /
  参考答案 / VOL.8 / 2026-w51 / ko-zh-cn / TODO / FIXME in sources, text.md
  and ABSTRACT; TO-FILL exactly 7, same order as core.
- Visual: all 8 cards viewed in full — no overflow, overlap, truncation,
  wrong image, or footer intrusion; TO-FILL markers sit cleanly in flow;
  Japanese glyphs render in JP face (kana/kanji shapes checked on P1/P7/P8).

## TO-FILL (carried from core, 7 markers / 6 items, wording unchanged)

1. Gayo Daejeon stage results + broadcast times — P3 rail
   `[TO-FILL 2026-12-25]`.
2. KDCA week-50 flu numbers — P6 `[TO-FILL 2026-12-18]`.
3. Christmas-day V리그/KBL matchups and times — P4 `[TO-FILL 2026-12-25]`.
4. Ski temporary-closure reopening dates — P4 `[TO-FILL 2026-12-20]`.
5. KBS 연예대상 MCs (reported) — P3 `[TO-FILL 2026-12-26]`.
6. Film/OTT release confirmations — P3 `[TO-FILL 2026-12-25]` +
   P5 `[TO-FILL 2026-12-25]`.

## Items needing a coordinator decision

1. **Q140 is now a JA→KO exercise**
   (金曜から日曜までは3日間の連続した休みです。→ ___, key Korean).
   Q137–139 are KO→JA with Japanese keys. Parallel to W51 ko-ja; deliberate,
   flagged for the record.
2. **Render-lock contention (process):** first driver was killed by a
   runtime restart after 240s waiting; second claimed in 11s
   (MemAvailable 1,312MB), render + webpdf rc 0, own lock released.
   No other lock was touched.

## Files

- `2026-w52-ko-ja.text.md` (41,492 B, 558 items)
- `Lucerna-VOL9.pdf` (slimmed print, 757,531 B)
- `Lucerna-VOL9-web.pdf` (slimmed web q80, 1,617,333 B)
- `ABSTRACT.txt` (Japanese, 532 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`, `svglib.py`,
  `run.py`, `render.py`, `dump_reg.py`, `textmd.py`, `check_core.py`,
  `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-ja/` — map.json (257 entries), build/apply/
  render/gate logs, freeze/p8/occlusion/boxtitle/spill outputs, boundary
  scan, core-copies/ (core text.md, proofreads, FIX-LOG moved out of
  edition dir). Raw render PDFs deleted after slimming (reproducible).
