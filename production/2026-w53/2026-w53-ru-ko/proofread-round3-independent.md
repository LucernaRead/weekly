FINAL

# Independent proofread round 3 — 2026-w53-ru-ko

Independent proofreader, 2026-12-22. Whole-round, full-coverage
re-proof on the rendered edition (all 8 cards viewed in full; P8
notes 1–150 read on full-coverage enlarged crops in scratch
`qc/`), plus text.md read end to end, ABSTRACT, both PDFs,
registry, and all mechanical gates re-run by the proofreader.
Scratch: `hidden_files/w53/scratch-reproof-ru-ko/` (gate logs,
seam scripts, qc crops; no f-prefix crop names). No edition file
was modified except this report; nothing published.

## Verdict basis

Zero findings in this round. The two documentation counts that
made round 2 NOT FINAL are both corrected and re-verified below;
the printed edition itself is again zero-defect.

## Round-2 findings — closed (re-run by proofreader)

1. **freeze added CJK 2,733 → 2,734: CLOSED.**
   `tools/freeze.py diff --core-svg core-ru/svg
   --edition-svg 2026-w53-ru-ko/svg` rc=0; per-page added CJK
   223/363/221/259/262/286/349/771, `TOTAL added CJK
   characters: 2734`, U+3000 ×55 (12/7/5/7/5/7/7/5, JSON
   `cjk_added_total` U+3000=55, sum 2,734). WEEKLY-KIT.md:87,
   SYNC-LOG.md:10 and proofread-round1.md:20 all read 2,734;
   `2,733` survives only in FIX-LOG.md / round-2 report as the
   change record.
2. **spill OBSERVE 277 → 276: CLOSED.**
   `tools/spill_sweep.py 2026-w53-ru-ko` rc=0, final line
   `37 boxes, 276 candidates, 0 SPILL, 276 OBSERVE`.
   WEEKLY-KIT.md:83 reads `0 SPILL (276 OBSERVE)`; `277
   OBSERVE` survives only in FIX-LOG.md / round-2 report.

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

- occlusion_audit (edition dir): selftest OK (all six planted
  classes fired), **0 flags**.
- boxtitle_check: 90 titles, 1,053 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- spill_sweep: **0 SPILL**, 276 OBSERVE (see closure 2).
- p8 compare vs core: **CLEAN**, 150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[] —
  note-set equality 150/150.
- freeze diff vs core: added CJK **2,734** (closure 1), added
  Latin **70**, every one a run-split fragment at a Hangul
  boundary (`Lucerna ` ×6, match letters a–d ×5 each, answer
  prefixes such as `123. A — 28 935`, `KHL: 12`, `VOL.11 `,
  `(Wikimedia Commons)`, `H `). The only added Cyrillic strings
  are five explanation-layer headwords — полдень (P7) and
  забег/дистанция/финиш/перерыв (P8 match notes) — all already
  in the core body. Russian core (articles, headlines, stems,
  keys, match lefts/rights, TO-FILL bodies) shows zero drift.
- check_core: GOLDEN 8, golden BAD 0, gloss fails 0 (every
  gloss headword occurs in the same page's body), orphan
  line-starts [], one same-baseline pair (P1 y=1712 полночь/»)
  viewed on the card — clean, core-known.
- PDFs: 8 pages each, 1462.5×2025 pt; pdftotext print vs web
  **byte-identical** (65,786 B, cmp clean); TO-FILL ×10 in
  each; badge/footer `본문은 러시아어` ×10 (8 footers +
  masthead badge + tagline), badge visible on P1 card.
- pdffonts (print and web): CJK faces are **KR only**
  (Noto Serif/Sans CJK KR; no SC/TC/JP face anywhere);
  Cyrillic via Noto Serif/Sans + Newsreader; emb/sub/uni
  yes/yes/yes on every font. Korean glyph forms on cards
  correct. P8 minimum font 13.0 units = 9.75 pt.

## Cyrillic seam sweep (whole book, bidirectional, rendered)

- Word–space–word triples reconstructed across all 8 SVGs
  (word run / space run / word run, true-ink bearings):
  **2,856 triples, minimum ink gap 2.96 units (2.22 pt)** at
  P8 `поэтому сказки`; **0 triples below 0.67 units (0.5 pt)**
  — no space collapse anywhere, including the narrow-looking
  P8 stems (#113 «Неделя начинается в понедельник») and notes
  (#80 `письма Деду Морозу`, #49 자신에게 하는 약속,
  #51 메달과 뜨거운 차), all confirmed spaced on the
  enlarged crops.
- Direct cross-script junctions (507 letter/digit): Cyrillic→
  Hangul min ink 16.96 units (U+3000 band titles), Latin→
  Hangul 3.10 (`H 부분에`), digit→Cyrillic 3.15, Latin→
  Cyrillic 5.74, Cyrillic→Latin 6.30; the only sub-gate class
  is digit→Hangul date/unit glue (185, e.g. `2면`, `12월`),
  which is Korean orthography as intended. Excluding that
  class, **0 junctions below 0.5 pt in either direction**.
- Source patterns in text.md: paren-space-inside 0,
  space-before-close-paren 0, period-glued (Cyrillic) 0,
  period-glued (Hangul) 0, comma-glued 0, Hangul↔Cyrillic
  adjacency 0, Hangul↔Latin adjacency 0, double-space 0.
  The two `___ .` stems (#91, #93) are the core's own
  fill-blank punctuation, unchanged.
- P8 notes 1–150: full-coverage enlarged crops (4 columns ×
  2, scratch `qc/p8-ans-col*-*.png`) read end to end; all 150
  printed with Korean notes, page separators — 1면 — …
  — 8면 — present, no footer intrusion, caption/image clear
  below #150.

## Korean explanation layer (read in full, page by page)

- 해요체 throughout; 합니다/입니다/됩니다/있습니다/없습니다
  count 0 in text.md.
- Every gloss headword occurs in the body (check_core gloss
  fails 0, plus manual read); qualifiers preserved against the
  core for all 150 answer notes (dates, places, units,
  «только один» = 오직 하나, «не» = 아니다, 부정, match
  headwords 체부라슈카/노래/박쥐/스타일).
- Furniture matches the Korean-column precedent (de-ko KIT):
  badge `본문은 러시아어　해설은 한국어 — 한국인 독자를 위한
  판`, gloss prefix `해설 — `, footer `Lucerna　러시아어
  주간지 VOL.10　본문은 러시아어　해설은 한국어` +
  `제 {n} 면 / 총 8 면`, answers pointer 정답은 8면에 있어요.
- ABSTRACT: single line, no ASCII double quotes, native
  Korean, topics/150문제/A2–B2 all from this issue;
  exercise-frame phrasing, no "learn by reading the news"
  claim.

## Content checks

- Registry (dump_reg, both editions): TOTAL 150; by page
  10/18/18/18/18/18/12/38; levels A2 41 / B1 84 / B2 25;
  types 문장 완성하기 54, 하나 고르기 55, 짝짓기 20,
  문장 만들기 12, 다시 쓰기 4, 바꿔 말하기 4, 작문 1.
  n/page/level/key identical to core 150/150 except the #150
  writing label, as recorded; only type/note translated.
- Answers three-way: registry = text.md Answers (150/150,
  key+note byte-equal, #150 ✓ line excepted as printed) =
  printed P8 (p8 compare CLEAN, keydiff=[]) — 150/150. All
  keys re-verified against stems/body/chart (incl.
  28 935 − 27 093 = 1 842, +6.8%; calendar 28–30 work /
  31 Dec–3 Jan holiday = 4 days; model text recount = 89
  words).
- TO-FILL ×10: list byte-identical to core, same order, none
  filled, none added, none pre-written in the Korean layer.
- Excerpt seed verbatim against published ru-en frontmatter
  («В четверг, 31 декабря, Новый год придёт одиннадцать раз.
  Сначала полночь наступит на Камчатке. Последним Новый год
  встретит Калининград.»), exercises=150 in donor frontmatter.
- Dates/weekdays verified with `date -d` (Europe/Moscow):
  2026-12-28 Mon, 12-29 Tue, 12-30 Wed, 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon,
  01-07 Thu, 01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu —
  all as printed.
- text.md internal-semantics grep: internal-process
  (proofread/SOP/lint/scratch/registry), font-style (font
  names, standalone serif/sans), placeholder, slug/week-code,
  colour-hex, `saved,`, `exercises so far` classes all **0**
  (exporter `## Page N` / `## Answers` headings and the core's
  `— СТРАНИЦА 8 —` line retained, W52 ru-ko precedent,
  disclosed in KIT).
- Images match captions and credits on P1/P2/P7/P8; no
  overflow, overlap, or footer intrusion on any of the 8
  cards.
