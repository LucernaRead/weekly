NOT FINAL

# Independent proofread round 2 — 2026-w53-ru-ko

Independent proofreader, 2026-12-22. Whole-round, full-coverage check
on the rendered edition (8 cards viewed in full; P8 notes 1–150
full-coverage enlarged crops in scratch `qc/`), plus text.md,
ABSTRACT, both PDFs, registry, and all mechanical gates re-run by
the proofreader. No edition file was modified; nothing published.

## Verdict basis

The printed edition itself (P1–P8, text.md, ABSTRACT, print/web PDF)
has **zero defects** in this round. The verdict is NOT FINAL solely
because of two wrong gate counts recorded in the edition's own
documentation (WEEKLY-KIT.md, repeated in SYNC-LOG.md /
proofread-round1.md). Both are one-off transcription errors; fixing
them needs no re-render and does not change any of the four SHA.

## Findings (2)

1. **WEEKLY-KIT.md §Gates / SYNC-LOG.md / proofread-round1.md —
   freeze added-CJK count wrong by one.**
   Recorded: "added CJK 2,733 (Korean layer incl. U+3000)".
   Re-run `tools/freeze.py diff --core-svg core-ru/svg
   --edition-svg 2026-w53-ru-ko/svg`: per-page added CJK
   223/363/221/259/262/286/349/771, tool total
   **TOTAL added CJK characters: 2734** (U+3000 ×55 included;
   JSON `cjk_added_total` also sums to 2734).
   Should read: **2,734** in all three files.

2. **WEEKLY-KIT.md §Gates — spill_sweep OBSERVE count wrong by one.**
   Recorded: "spill_sweep: 0 SPILL (277 OBSERVE)".
   Re-run `tools/spill_sweep.py 2026-w53-ru-ko`:
   "37 boxes, 276 candidates, **0 SPILL, 276 OBSERVE**".
   Should read: **276 OBSERVE**. (The 0 SPILL gate result itself
   is correct.)

No other findings. In particular, no page/position/text correction
is required anywhere in the edition.

## Four SHA — recomputed, byte-identical to dispatch and KIT

- `2026-w53-ru-ko.text.md` 72,045 B
  `625de97abf99bb57077f6777076c7dbfe91b42fc1acdaa3a5ee04702dafea9d9`
- `Lucerna-VOL10-ru-ko.pdf` (print) 629,477 B
  `9df80cf49a37161628071d033c8d360cb5feabbc7076be89128333d66bf3c118`
- `Lucerna-VOL10-ru-ko.web.pdf` (web) 915,186 B
  `a74f4ad930f537f61d9e985d7ceea4000ef6ae9517bb1f589d470aa9b5192cf3`
- `ABSTRACT.txt` 534 B
  `12b05f913e787f4a52f023e42746453356f2400ac0343a5ac9cd3f39ce6fbfbf`

## Gates re-run by proofreader

- occlusion_audit (edition dir): selftest OK, **0 flags**.
- boxtitle_check: 90 titles, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- spill_sweep: **0 SPILL**, 276 OBSERVE (see Finding 2).
- p8 compare vs core: **CLEAN**, 150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- freeze diff vs core: added CJK **2,734** (Finding 1), added Latin
  **70**, every one adjudicated as a run-split fragment at a Hangul
  boundary — byline `Lucerna ` ×6, `KHL: 12`, `VOL.11 `, answer
  prefixes (`9. B — 11`, `123. A — 28 935`, …), match letters
  a–d ×5 each, `(Wikimedia Commons)`, `H `. No new Latin or Russian
  core text: the only added Cyrillic strings are the five
  explanation-layer headwords полдень (P7) and
  забег/дистанция/финиш/перерыв (P8 match notes), all already in
  the core body; removed strings are the Russian explanation layer
  plus rewraps. Russian core (articles, headlines, stems, keys,
  match lefts/rights, TO-FILL bodies) shows zero drift; source diff
  vs core is confined to explanation-layer lines in
  content12/34/56/7/8 + furniture/font routing in bslib4/svglib/
  render.
- check_core: GOLDEN 8, golden BAD 0, gloss fails 0 (every gloss
  headword occurs in the same page's body), orphan line-starts [],
  one same-baseline pair (P1 y=1712 полночь/») viewed on the card —
  clean, core-known.
- PDFs: 8 pages each; pdftotext print vs web **byte-identical**
  (65,786 B); TO-FILL ×10 in each; badge/footer
  `본문은 러시아어` ×10 (8 footers + masthead badge + tagline),
  badge visible on P1 card.
- pdffonts (print and web): CJK faces are **KR only**
  (Noto Serif/Sans CJK KR; no SC/TC/JP face anywhere);
  Cyrillic via Noto Serif/Sans + Newsreader; emb/sub/uni
  yes/yes/yes on every font. Korean glyph forms on cards correct.

## Cyrillic seam sweep (whole book, bidirectional, rendered)

- Word–space–word triples across all 8 SVGs: 3,364 measured with
  true-ink bearings; **minimum ink gap 3.0 units (2.25 pt)**,
  0 triples below 0.67 units (0.5 pt) — no space collapse anywhere,
  including the narrow-looking P8 stems (e.g. #113
  «Неделя начинается в понедельник») and P8 notes (#49
  자신에게 하는 약속, #51 메달과 뜨거운 차), all confirmed spaced
  on enlarged crops.
- Source patterns in text.md: paren-space-inside 0,
  space-before-close-paren 0, period-glued (Cyrillic) 0,
  period-glued (Hangul) 0, comma-glued 0, Hangul↔Cyrillic
  adjacency 0, Hangul↔Latin adjacency 0, double-space 0.
  The two `___ .` stems (#91, #93) are the core's own fill-blank
  punctuation, unchanged. Digit–Hangul glue is Korean date/unit
  orthography (12월 31일, 2027미터), as intended.
- P8 notes 1–150: full-coverage enlarged crops read end to end;
  all 150 printed with Korean notes, page separators
  — 1면 — … — 8면 — present, no footer intrusion, caption/image
  clear below #150.

## Korean explanation layer (read in full, page by page)

- 해요체 throughout; 합니다/입니다/됩니다/있습니다/없습니다 count 0.
- Every gloss headword occurs in the body (check_core gloss
  fails 0, plus manual read); qualifiers preserved against the
  core notes for all 150 answer notes (dates, places, units,
  «только один» = 오직 하나, «не» = 아니다, 부정, match
  headwords 체부라슈카/노래/박쥐/스타일 exactly as truncated in
  the core itself).
- Furniture matches the Korean-column precedent (de-ko KIT) and
  W52 ru-ko as evolved by the core: badge
  `본문은 러시아어　해설은 한국어 — 한국인 독자를 위한 판`,
  gloss prefix `해설 — `, footer
  `Lucerna　러시아어 주간지 VOL.10　본문은 러시아어　해설은 한국어`
  + `제 {n} 면 / 총 8 면`, answers pointer 정답은 8면에 있어요.
- ABSTRACT: single line, no ASCII double quotes, native Korean,
  topics/150문제/A2–B2 all from this issue; exercise-frame
  phrasing, no "learn by reading the news" claim.

## Content checks

- Registry (scratch copy, dump_reg): TOTAL 150; by page
  10/18/18/18/18/18/12/38; levels A2 41 / B1 84 / B2 25; types
  문장 완성하기 54, 하나 고르기 55, 짝짓기 20, 문장 만들기 12,
  다시 쓰기 4, 바꿔 말하기 4, 작문 1. Page/level/key identical
  to core 150/150 (#150 writing label excepted, as recorded).
- Answers three-way: registry = text.md Answers = printed P8
  (p8 compare CLEAN, keydiff=[]) — 150/150. All keys re-verified
  against stems/body/chart (incl. 28 935 − 27 093 = 1 842,
  +6.8%; calendar 28–30 work / 31–3 holiday = 4 days).
- TO-FILL ×10: list byte-identical to core, same order, none
  filled, none added, none pre-written in the Korean layer.
- Excerpt seed verbatim against published ru-en frontmatter
  («В четверг, 31 декабря, Новый год придёт одиннадцать раз.
  Сначала полночь наступит на Камчатке. Последним Новый год
  встретит Калининград.»), exercises=150 in donor frontmatter.
- Dates/weekdays verified with `date -d` (Europe/Moscow):
  2026-12-28 Mon, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri,
  01-02 Sat, 01-03 Sun, 01-04 Mon, 01-07 Thu, 01-09 Sat,
  01-10 Sun, 01-11 Mon, 01-14 Thu — all as printed.
- text.md internal-semantics grep: internal-process / font-style /
  placeholder / slug-week-code classes all **0** (exporter
  `## Page N` / `## Answers` headings retained, W52 ru-ko
  precedent, disclosed in KIT).
- Images match captions and credits on P1/P2/P7/P8; no overflow,
  overlap, or footer intrusion on any of the 8 cards.

## Required to reach FINAL

Correct the two recorded counts (2,733 → 2,734 in WEEKLY-KIT.md,
SYNC-LOG.md, proofread-round1.md; 277 → 276 OBSERVE in
WEEKLY-KIT.md), then re-verify those two gate outputs. No edition
content, rendering, or SHA changes. A further full round is not
needed for the printed edition, which was zero-defect in this
round; the coordinator may confirm the two documentation fixes
directly against the gate outputs quoted above.
