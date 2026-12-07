# Independent proofread round 4 — 2026-w51-ja-en (cascade rebuild)

Independent proofreader (fresh eyes; did not build this edition or its
cascade). Read the rendered cards (`cards/*.png`, 1950×2700) for all 8
pages from scratch, and re-ran the numeric checks myself with
`tools/venv/bin/python` — nothing below is taken from the builder's
claims without re-measurement. Core reference: core-ja round-7 FINAL
(print SHA `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`,
verified on disk). Scratch:
`hidden_files/w51/scratch-proof-ja-en-r4-dec07/`.

## 1. SHA / size verification — all match the cascade's claims

| File | Size | SHA-256 | Claim |
|---|---|---|---|
| `Lucerna-VOL8-JA-EN.pdf` (print) | 797,219 B | `4d80bc13c782f82112fd5c075578b407a50afd6e00a03a0997627a66bd030a7b` | match |
| `Lucerna-VOL8-JA-EN-web.pdf` (web) | 2,363,776 B | `6c649574372cfb5428676aa73503c3964db9d9ed8d21b1e57542ebd451a81c50` | match |
| `2026-w51-ja-en.text.md` | 53,449 B | `4b4b8bc9b952df27eea6bce09ac29a3aad69b7593c5cbfde8cff3a6e30ac9d1d` | match |
| `ABSTRACT.txt` | 274 B | `dcf074028c5ba80f13369983e2eaef8ad04573b818849036fe389ceec99b4e68` | match |

`proofread-round1.md` exists in the edition dir (4,787 B) — the file set
for the correction commit is complete.

## 2. The two cascade fixes — verified on the rendered product

### Fix 1 — P1 caption `映画館の外観。`

- Read on the rendered P1 card: the caption under the cinema photo
  reads 「映画館の外観。『VIVANT』は、全国443館で公開されました。
  （1面）」. The photo is the ornate pink Opéra facade (arched
  windows, balconies) — an exterior, so 外観 is right.
- `客席`: 0 occurrences in all 8 SVGs, in `.text.md`, and in both
  PDFs' text layers. `映画館の外観`: 1× in `p1-hyoushi.svg`, 1× in
  `.text.md` (line 337), 1× in each PDF text layer.
- `assets/CREDITS.md` reads "Cinema facade (exterior), Reims, France".
- No layout shift: the P1 card is otherwise identical to the
  pre-cascade build (only `p1-hyoushi.svg` changed; see §3).

### Fix 2 — P3 Kiyomizu watermark gone

- Viewed the placed P3 photo at 2× on the rendered card (full photo
  846×580 and bottom strip 846×220, crops in scratch
  `p3-photo-2x.png`, `p3-photo-strip-2x.png`): clean vermilion temple
  gate — roof, pillars, gate interior — with no "REDMI NOTE 13 PRO",
  no "2026.06.18 06:49", no text or remnant anywhere. Temple
  composition intact.
- Placed asset `assets/kiyomizu-red-house.jpg`: 960×668,
  189,926 B, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  — matches the claim. The single JPEG embedded in `p3-bunka.svg`
  decodes to 189,926 B with the identical SHA. Placement unchanged
  (x=1439.5 y=200 w=422.5 h=290).
- No stale watermarked asset remains: the only Kiyomizu file in the
  edition dir is the cropped 960×668 one; no 960×720 image anywhere
  in the edition.

## 3. Cascade scope — only p1 + p3 changed

`cmp` of each SVG against the cascade's pre-cascade backup
(`edition-backup-pre-cascade/`): `p1-hyoushi.svg` DIFFERS,
`p3-bunka.svg` DIFFERS, the other 6 are byte-identical. Current SVG
SHA-256s match `svg-hashes-cascade.txt` exactly (all 8).
`.text.md` diff vs the pre-cascade backup is exactly one line
(`映画館の客席。` → `映画館の外観。`, line 337). `ABSTRACT.txt`
is byte-identical to the backup.

## 4. Full visual read — all 8 cards

- **P1:** masthead (VOL.8 第8号, 14–20 December 2026), lead
  『VIVANT』 ¥5.8B, "Week in numbers", "Word of the week" one-line
  para with a clean gap above the section rule, theatre photo +
  corrected caption + credit line, quiz 7–10, footer + "Page 1 of 8".
  Clean.
- **P2:** band "Year-end money and the lottery", 数字 box ("25日 —
  宝くじは12月25日までです" on one line), "December words" with
  English glosses, "Your turn" with idiomatic English, exercises
  11–28. Clean.
- **P3:** band "Kanji of the year and Kōhaku", both TO-FILL bridges
  (inherited from core, see §8), culture calendar 14 Mon / 17 Thu /
  18 Fri / 19 Sat / 20 Sun / 23 Wed, Kiyomizu photo (watermark gone),
  caption 「清水寺の朝の風景。」, exercises 29–46. The "CUTIE /
  STREET" break falls between the two words of the group name
  (normal line breaking). Clean.
- **P4:** band "The high-school ekiden and the J1", TO-FILL,
  "20日（日）は、駅伝とM-1" strip, table-tennis note (1-8, 11-6),
  exercises 47–64. Clean.
- **P5:** band "The M-1 final and young people's words", TO-FILL,
  microphone photo with correct caption
  「マイク。M-1の決勝は、12月20日です。」, exercises 65–82. Clean.
- **P6:** band "The Bank of Japan and film records", TO-FILL,
  『VIVANT』 whole on one line mid-column ("…の助走です。
  『VIVANT』の記録更新の続報が出続ける見込みです。"), chart
  (58億円 vs 55.2億円, Chiikawa 136-day caveat below it), clear gap
  before 「グラフを読もう」, exercises 83–100. Clean.
- **P7:** A2/B1/B2 columns, error clinic with correct idiomatic
  English ("With 「来週」, use the future tense." / "Join two
  actions with the て-form." / "Use ので to give a reason."),
  frame ("Pattern: go and see …."), readers' corner with the
  shortened English letter note, 8 golden phrases all with "(p. N)"
  refs — phrases 7–8 read "(p. 7)" (both quote sentences that
  appear on P7 itself, so the refs are correct), VOL.9 teaser clear
  of the footer (teaser rect y=2393.94 h=160, ends 2553.94, exactly
  the core value; last teaser text baseline 2506.5). Exercises
  101–112. Clean.
- **P8:** 150 answers with English notes; E-section keys 137–140
  match the P7 quotes verbatim (137 = phrase 1, 138 = phrase 4,
  139 = phrase 5, 140 = phrase 7); model text 166 characters
  (verified by counting the SVG text: "例： " + 166 chars, byte-
  identical to core); Tokyo Tower photo with correct caption;
  last content baseline 2514.92 (true SVG `<text y>`, footer at
  2624 excluded), inside the 2560 guide. Exercises 113–150. Clean.

Exercise numbering: 7–150 all present in the SVG text scan, no gaps
or duplicates. Answer keys spot-checked against the articles
(50: 1-8 → C; 61: ekiden 20th not 19th → ×; 62: girls 5 legs → ○;
63: China 4th straight → ○; 64: Japan lost → ×; 75/76: M-1 20th;
77: Shinmi ~4 months → ○; 78: Mashle 2027 → ×; 87: dearer oil +
weak yen → C; 90: 58 − 55.2 = 2.8 → ✓; 98: rate rise undecided → ×;
113–120 weekday choices all match `date -d`; 129–132 reading
passage; 141–144 matching; 145–148 grammar forms; 149: A
"You're welcome").

## 5. Facts — checked against core-ja and fresh sources

- Weekdays re-checked with `date -d` (Asia/Tokyo): 14 Dec Monday,
  17 Thursday, 18 Friday, 19 Saturday, 20 Sunday, 23 Wednesday,
  24 Thursday, 31 Thursday; also 1 Dec Tuesday, 3 Thursday,
  4 Friday, 6 Sunday, 9 Wednesday, 11 Friday, 12 Saturday,
  16 Wednesday; 2027-03-19 Friday (Mashle release), 2027-01-09
  Saturday (anime S3 start). All as printed.
- VIVANT figures confirmed against fresh sources (Kyodo via
  Mastodon, Toy People, Asia Daily, 2026-12-07): film opened
  4 December 2026 in 443 theatres (65 IMAX); ¥5.8 billion and
  3.58 million admissions in the first 3 days (Dec 4–6); opening
  day ¥1.9 billion / 1.18 million admissions; Demon Slayer:
  Infinity Castle 3-day ¥5.52 billion. All as printed.
- Japanese source text vs core-ja: re-ran `tools/freeze.py diff
  --strict-cjk` myself — totals identical to the cascade record
  (CJK added 22, Latin added 422; per-page JSON byte-identical to
  `freeze-diff-en.json`). All 22 added CJK characters are
  accounted for: 9× U+3000 (re-segmentation spaces where the
  English layer re-splits strings), 興/収 (Japanese-form kanji in
  the word-of-week gloss "興行収入", replacing the simplified
  兴/收 in the core's Chinese gloss — same word), and 週/ス/ク/リ/
  れ/の/給/減/語/価/振 (Japanese terms quoted verbatim inside
  English notes, e.g. 「物価の上振れリスク」 in the #111 note).
  No new Japanese content.
- English explanations: correct, idiomatic, complete. No
  untranslated Japanese fragments in English text except quoted
  exercise stems by design (e.g. 「物価の上振れリスク」,
  「見に行く」, 「ます」-form notes). No machine-translation
  artifacts found.

## 6. P8 geometry and D2 junctions (venv python only)

- P8 last baseline: max SVG `<text y>` below the footer is
  **2514.92** (< 2560 guide; nothing between 2560 and 2624).
- P8 answer-zone min font: re-measured from the print PDF with
  PyMuPDF — **9.98 pt** (min of 775 P8 spans; distinct sizes
  9.98–34.5 pt).
- D2 junction scan re-run (`junction_scan.py`, venv python):
  1914 junctions, 192 trail=True (D2 class), **0 COLLAPSED**,
  tightest D2 junction P8 y=1841.2 "he state is called" →
  "給付金" (raqm 4.3 px, mid 2.8 px) — clearly visible word space
  on the P8 card. These numbers reproduce round 2 exactly. The
  558 AT-RISK / 57 TOUCHING flags are the known model artifacts
  round 2 already adjudicated (raqm prediction positive in every
  case while the BASIC-layout model diverges; e.g. P7 y=1292.5
  "（8面の作文）", P1 y=1166.6 "viewers　上", P6 y=412
  "の助走です。『VIVANT』" — all visually clean on the cards).
  The canonical true-ink audit re-run: `occlusion_audit.py`
  **0 flags, 0 new vs core**; `spill_sweep.py` **0 SPILL**
  (35 boxes, 112 candidates).

## 7. Text-layer agreement and red line

- `pdftotext` print vs web: byte-identical, 51,331 B each.
  `.text.md` vs web PDF text: same character multiset
  (sorted-char equality holds); the only differences are block
  ordering from `pdftotext` extraction order vs SVG export order
  — no content difference.
- Red line: no international politics anywhere (ウクライナ/戦争/
  外交/ロシア/台湾/北朝鮮/ガザ/パレスチナ all 0× in the text
  layer). Japanese domestic politics present (首相, 国会, 参議院,
  自民・維新連立合意 on P2) — allowed.
- No internal labels/codes/week numbers/"cover"/language·country
  kickers in reader-facing text: "2026-w51", "W51", "cover",
  "ja-en", "第51週" all 0× in visible text (the four "w51"
  substring hits in the SVGs are inside base64 JPEG data, not
  text). "Lucerna / VOL.8 / Page N of 8" is the printed masthead
  and footer furniture, as in every edition.

## 8. Notes (not issues — verified inherited / out of scope here)

- **TO-FILL ×5** (P3 ×2, P4, P5, P6 ×1 each): inherited from
  core-ja byte-for-byte (core has the identical 2/1/1/1 counts);
  the cascade introduced none. They are the core's bridges for
  results that land during the issue week (kanji announcement
  Dec 14, ekiden/M-1 winners Dec 20, BoJ decision Dec 18).
- **KIT §D2 line is stale**: it still says "minimum predicted
  mid-gap 4.3 px … zero AT-RISK", which round 2 already corrected
  in writing (mid is 2.8 px; 18/192 trail junctions flag AT-RISK
  under the script's threshold as model artifacts). KIT wording
  only — the edition itself is unaffected, and my re-run confirms
  round 2's corrected numbers.
- **Excerpt / title**: the Japanese excerpt and the edition title
  live in the insert-time frontmatter, which does not exist yet in
  this production dir — nothing to check here. The source for the
  excerpt, the core-ja abstract, is practice-framed in Japanese
  ("…日本語版週報VOL.8、A2〜B2、練習150題。"); the edition's
  English abstract (274 B) is practice-framed ("learn Japanese at
  A2–B2 with 150 exercises — …") and matches the W50 ja-en
  abstract pattern.
- **Web PDF size**: 2,363,776 B vs the recovery build-4 web file's
  2,376,638 B — the 12,862 B difference is font-subset
  non-determinism across `webpdf.py` runs; the text layer is
  verified byte-identical to the print PDF.

## 9. Pre-cascade published defect — confirmed fixed in this build

Nothing in the current build still carries the old caption or the
watermarked asset: `客席` 0× everywhere; the only Kiyomizu asset
is the cropped 960×668 file and the JPEG embedded in `p3-bunka.svg`
hashes to it. The old print PDF (14,897,098 B, SHA `caa392b6…`)
survives only in the cascade scratch backup, not in the edition.

## Issues

None.

**Verdict: FINAL — 0 issues.**
