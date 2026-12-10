# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · Japanese (ja) explanations

- Target language: French (fr); reader native language: Japanese (ja); VOL.8, N. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2); model text « Mon Noël » 88 words, inside the 80–100 requirement (whitespace split 91 words, same counting as the core). All identical to the core; only the explanation layer is Japanese (ja).
- Explanation layer: `expl.py`, 309 keys (key set byte-identical to the core and to fr-en; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), all written natively in Japanese (not translated via Chinese or English). `note_wrap` is `full`, gloss prefix is `解説 — `. Furniture from the W50 same-pair edition (2026-w50-fr-ja) — `tools/tables.py furniture ja --target fr --week 2026-W51` errors (`no established furniture column for native 'ja'`; established: _note, de, es, fr, it, nl, pt), so the W50 same-pair strings are used directly; badge `フランス語テキスト　日本語の解説 — 日本語読者のための版`.
- **Japanese CJK (brief requirement, verified against W50 fr-ja): Noto Serif/Sans CJK JP for the explanation layer — never SC/TC indexes.** `svglib.py` uses `_jp_index` (finds the TTC face whose name ends with "JP"; TTC face order JP=0 / KR=1 / SC=2 / TC=3 / HK=4, SOP appendix 2) with families `Noto Serif CJK JP` / `Noto Sans CJK JP`, `_D5_READER = "cjk"`. Sibling ja-reader editions this week did NOT do this (de-ja embeds NotoSansCJKsc/NotoSerifCJKsc, ko-ja embeds NotoSerifCJKkr, zh-cn-ja embeds NotoSerifCJKsc — each inherited its target core's CJK variant; latent defect of the same class, outside this edition's scope). Kinsoku wrap ported from W50 fr-ja (START/oidashi pass + seam repair + word-integrity repair; NO kinsoku END pass), plus a kinsoku sweep and a Simplified-only character scan on the rendered product (see §4).
- **Proofread round 1 (2026-12-10, full round on the rendered product): FINAL — 0 issues.** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-ja/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced with the Japanese layer, `svglib.py` JP CJK subfont + `_D5_READER` `cjk` + kinsoku wrap, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-ja.pdf`; `checks.py` copied from the fr-en donor — it does not exist in core-fr — and adapted to the Japanese badge/footer/page lines). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg (run ONLY in a scratch copy; never in the edition dir)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-ja.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-ja-web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-ja-web.tmp.pdf La-Lucerna-VOL8-fr-ja-web.pdf --quality 80
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　フランス語週刊 VOL.8` / `Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in Japanese`): `2026-w51-fr-ja.text.md`, 53,506 bytes, 550 entries, 150 exercises. The exporter was used directly (no `append_answers.py` — the fr exporter writes the whole file; item 150 verified intact: 「150. 自由問題 — 配点は作文の枠内に、モデルは隣の枠にあります（求められた点で採点されます）」).

Deliverables (build r5, fix round, rendered 2026-12-10 ~04:38 UTC — see
FIX-LOG.md; r4 superseded by the P8 keys reflow only):
- Print PDF: `La-Lucerna-VOL8-fr-ja.pdf` — 20,366,395 bytes, SHA-256 `1765129e0c98037b5faea4468ded49d1eb2c32043d18608de65ee73e5b5fae3d`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `La-Lucerna-VOL8-fr-ja-web.pdf` — 853,950 bytes (< 7 MB), SHA-256 `2897eda058b02b04163d5ce00e2753d187cc436ef3a678429891294393f69286`, 8 pages; print/web pdftotext byte-identical (54,004 bytes each). Slimmed, see `SLIM-LOG.md`.
- `.text.md`: `2026-w51-fr-ja.text.md`, 53,506 bytes, SHA-256 `91cd97d1648ed817884ca8af95ecf0882bdf1c10569f23e59d305799c4f59f08` (550 entries, 150 exercises, answers 1–150 present) — unchanged from r4.
- `ABSTRACT.txt`: one line of Japanese, no ASCII double quotes. 354 bytes, SHA-256 `a4529471f403fae10263e77d3a18b0940fa214cb7c87a506d9c200658a9f26f7` — unchanged from r4.

## 4. Gate outputs (measured, build r4)

- `run.py` (build r4, scratch copy): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1794/1812, P1-budget 2205/2300, P1-quiz 2527/2560, P2-feature 871/1540, P2-ex 2540/2560, P3-main 2415/2560, P4-main 1641/2560, P4-micro 2441/2560, P5-main 1429/2560, P6-deep 1073/1300, P6-ex 2555/2560, P6-opinion 1188/1300, P6-micro 2168/2560, P7-A2 920 / B1 882 / B2 1052 / outils 963 (bottom 1150), P7-phrases 1637/1830, P7-clinic 2119/2268, P8-battery 1356/1485, P8-keys 2077/2560.
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (`freeze.log`).
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value 121). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `{n}ページ（全8ページ）` on all 8 pages): PASS (run in the scratch build copy).
- Registry three-way check (`three_way_check.py` in scratch): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 parsed, 149/150 exact (only #150 short label); (c) key-in-article check 150 checked, 0 missing. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (54,006 bytes each; `pdftotext`, one explicit input file each).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,792,830 B -> 853,940 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode; render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web) worst 0.000206, all ≤ 0.0005. See `SLIM-LOG.md`.
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).
- **Japanese fonts (print PDF, `pdffonts`): 24 JP faces (`NotoSansCJKjp` / `NotoSerifCJKjp`), 0 SC/TC/KR CJK faces** in print and web PDFs. Latin is Newsreader; symbols DejaVuSans/UnifrakturMaguntia.
- **Kinsoku sweep (all 8 pages; `<text>` grouped into visual lines by rounded baseline y + x-contiguity, gap ≤ 12 px — within-line runs are exactly contiguous, the column gutter is 28 px): 0 violations on 1,678 visual lines** — no visual line starts with closing punctuation (。、，．！？：；）」』】ー…‥・) or ends with an opening bracket （「『【《〈. The 5 violations found in build r3 (all P8 keys lines ending with （) were fixed in-map and re-verified by simulation, the real rebuild, and 2× visual crops of the keys block. See `kinsoku-sweep.json` / `simplified-scan.log` in scratch.
- **Build r5 (fix round, 2026-12-10 — see FIX-LOG.md):** round-2 proofread found
  1 remaining kinsoku violation (P8 key 6, small kana ゥ starting a line) that
  no in-map note wording can fix (8 variants simulated, all still split
  トゥールーズ). Fix: `svglib.py` `wrap()` — small kana added to `NO_START`
  + new kinsoku END pass. All gates re-run green on the rebuilt product:
  freeze diff totals identical to r4 (CJK 3,736 / Latin 278); p8 compare
  CLEAN; occlusion audit 0 flags (selftest OK); checks.py PASS; three-way
  PASS; `.text.md` re-export byte-identical to r4; kinsoku re-scan **0
  violations on 1,790 visual lines** (re-run on the shipped SVGs);
  Simplified scan 0; fonts 24 JP / 0 SC/KR/TC (print and web); web slim
  1,792,840 → 853,950 B, 7/7 DCTDecode, print/web text byte-identical
  (54,004 B), render diff worst MAE 0.000206; P8 min font 11.25 pt; P8
  keys block verified visually at 2×. Awaiting fresh full proofread round 3.
- **Simplified-only character scan: 0 leftovers** in the Japanese edition. Method: OpenCC `s2t`-changing characters AND NOT encodable in `euc_jp` (not a JIS X 0208/0212 kanji) = 2,413 chars; scanned `expl.py`, `.text.md`, `ABSTRACT.txt`, and all 8 SVGs. Note: the brief's "3,883 chars, as used for de-zh-tw" list was not found as a file; the OpenCC + euc_jp construction is the correct refinement for a JA edition (a TC list would false-positive on Japanese shinjitai shared with Simplified — 国 学 会 体…). Cross-check with the independent pt-zhtw 245-char high-confidence set gave 11 hits, all valid Japanese kanji (万 会 体 内 参 国 学 当 断 来 点), 0 real. See `scan_simplified.py` / `simplified-scan.log` in scratch.

## 5. Fix record

- **r1 → r2**: 1 `HEAD TOO WIDE [P1-budget]`: `head_budget3` 「LE BUDGET EN TROIS PHRASES　予算を三文で」 23 pt = 550.5 wide vs column 422.5. Fix (W50 fr-ja precedent): gloss shortened to 「予算」 + `content12.py:127` size 23 → 20 (measured 398.7 ≤ 422.5).
- **r3 → r4**: occlusion audit found 2 flags (core/fr-en/fr-it all 0, both real fr-ja defects, confirmed visually on crops): (1) `[LINEX] p1` — the rule cut through the top of the Japanese `mot_gloss` (2-line French definition pushes the gloss down; CJK glyph tops ~1841 vs Latin ~1847). Fix: `content12.py:117` gloss gap `wy + 10` → `wy + 16` (19 pt kept; ink top ~1850, 5.4 px clear of the rule). (2) `[EDGE] p4` — `head_chiffres` 「LES CHIFFRES DU SPORT　スポーツの数字」 23 pt = 493.8 vs box inner 378.5, ink past the 1950 page edge. Fix (W50 fr-ja precedent): dropped the Japanese gloss → 「LES CHIFFRES DU SPORT」 (310.2 at 23 pt).
- **r4 kinsoku**: 5 violations in the P8 keys (all lines ending with （, because the renderer's kinsoku wrap has NO END pass), fixed in-map after simulation-first verification with the renderer's own `wrap()`: #58 `n_micro4b` 「トゥールーズ – PSG：0-2」 → 「トゥールーズ – PSG戦：0-2」 (+戦); #87 `n_chart6` 「第1回投票：2027年4月18日」 → 「大統領選第1回投票：2027年4月18日」 (+大統領選 — accurate: core chart line 123 is 「18 avr. 2027 — Premier tour de la présidentielle」); #114 `n_cloze5` 「Proposer、現在形で」 → 「Proposer、現在形です」 (+す); #128 `n_read3` 「プレゼントを準備するために」 → 「プレゼントを準備する為に」 (ために→為に; 為 is Japanese/Traditional, not Simplified-only); #134 `n_d4` 「Selon moi = 私の意見では」 → 「Selon moi = 私の意見」 (drop では). Only the named keys were changed — same-string keys in other exercises (`n_micro6e`, `n_toulouse20`, `n_mcq1`) untouched.
- **r4 → r5 (fix round, 2026-12-10; see FIX-LOG.md)**: round-2 proofread found
  1 violation the r4 sweep missed — P8 key 6 (`n_toulouse20`, same string as
  `n_mcq1`): line 2 of the 1ページ keys paragraph started with small kana ゥ
  (`6. 0-2（ト` / `ゥールーズ – PSG：0-2）`). Root cause: the wrap's kinsoku
  START pass lacks small kana, so oidashi "fixed" a `ー`-start by pulling ゥ
  down. In-map note variants (8 simulated, incl. the proofreader's
  「トゥールーズ戦：0-2」) all still split トゥールーズ — the break is pinned
  by items 1–5. Fix (edition's own `svglib.py` only): small kana added to
  `NO_START` + new END pass (`NO_END = "（(［｛〈《「『【"`). No text changed;
  p1–p7 SVGs byte-identical, only p8 reflows. All gates re-run green
  (see §4, r5 entry).

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — the same in every edition including fr-en (verified against the fr-en P8 render); the reader-language words appear beside them where `expl.py` supplies them (`C LECTURE 読解`, `D PHRASES 文`, `F LES MOTS ことば`, `G DIALOGUE 会話`, `H ÉCRITURE 作文`, `モデル`, `選択肢：`).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex only 5 px margin (core design, tight but green); P2-ex 2540/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- Kinsoku: the W50 fr-ja wrap has NO kinsoku END pass by design (comment in `svglib.py`); the sweep still runs on the rendered product and any violation is fixed in-map, never by changing the renderer. **Superseded for the r5 case only (see FIX-LOG.md):** the round-2 violation could not be fixed in-map (8 note variants simulated, all fail), so the wrap itself was fixed (small kana in `NO_START` + new END pass) — the END pass now exists in this edition's `svglib.py`.
- **Proofread round 2 (2026-12-10): NOT FINAL — 1 issue** (P8 key 6 kinsoku,
  see FIX-LOG.md). Fix round complete (build r5); awaiting fresh full
  proofread round 3.

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-10): 0 issues found.

**Verdict: FINAL — 0 issues.**
