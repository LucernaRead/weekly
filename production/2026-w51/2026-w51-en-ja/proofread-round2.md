# Independent Proofread — Round 2 — 2026-w51-en-ja (target=en, native=ja)

**Proofreader:** independent (fresh agent, no part in building this edition or in the
cascade fix). **Date:** 2026-12-07 (22:00–22:30 UTC). **Method:** full SOP §8 round
on the rendered product after the core build-7 cascade fixes (E1–E4). SHAs/sizes
re-measured on disk; every cascade claim re-verified against fresh sources and
against the shipped artifacts, not against the fix agent's log; all gates re-run
in a scratch copy (never in the edition dir); every date/weekday checked with
`date -d` (Europe/London); all 8 cards viewed, plus full-scale crops of the P7
golden-sentences block and the P8 answers bottom.

**Scratch / gate logs:**
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proofread-en-ja-r2-dec07/`
(`run.log`, `freeze_diff.log/json`, `p8_extract.log/json`, `p8_compare.log/json`,
`occlusion.log/json`, `occlusion_selftest.log`, `boxtitle.log`, `spill.log`,
`print.txt`, `web.txt`, `print_layout.txt`, `web_layout.txt`, `textdiff.txt`,
`p7_golden.png`, `p8_bottom.png`, `copy/` = scratch reproduction of the build).

## 1. SHA / size verification (re-measured on disk)

| File | Size (B) | sha256 | Task's verified value | Result |
|---|---|---|---|---|
| `The-Lucerna-VOL8-en-ja.pdf` (print) | 23,335,594 | `fba6d021fda55e9893dadf48fddc303be73ac87b980a889b7dbbca9b5e2511f5` | match | ✓ |
| `The-Lucerna-VOL8-en-ja.web.pdf` | 2,139,768 | `ecdac8dd30f6ded66a310a0c765ab1b34e4f75e4a75f180b7a40bbda71daea15` | match | ✓ |
| `2026-w51-en-ja.text.md` | 53,231 (1,343 lines) | `d0c7c25188ca13086ab3546f75d53db883c6a9aefcc28900e75227df5e47b86b` | match | ✓ |
| `ABSTRACT.txt` | 441 (1 line, 0 ASCII `"`) | `e730b0d9a4159afade6792c60423dcba19fd324049ebecd0d03e476d67034b15` | match | ✓ |

ABSTRACT.txt is Japanese, practice-framed ("今週の話題を素材にした150問の英語練習、
A2からB2レベル、日本語解説付き、答えは8ページ"), week dates 2026年12月14日～20日
correct, and carries the fixed E1 wording `2本の大作映画が2日間で公開`.

## 2. Cascade fixes E1–E4 — verified independently (each against fresh sources)

- **E1 "two days":** old wording `three days` / `3日間で公開` = **0×** in sources,
  `.text.md`, ABSTRACT, and both PDF text layers (whitespace-insensitive search).
  New `two days` = 4× in each PDF layer (lede "open two days apart", closing
  "Two films, two days", golden sentence, Q102 stem). Fresh sources confirm:
  Avengers: Doomsday UK Wed Dec 16, Dune: Part Three UK Fri Dec 18 — "In the UK,
  Avengers: Doomsday opens 16 December, two days before Dune: Part Three"
  (filmmaking.news; corroborated by movieversalfilm, filmoria, Cineworld listing).
  Dec 16 Wed / Dec 18 Fri confirmed with `date -d`.
- **E2 Tongue/Atkinson + Wood "already":** full sentence present verbatim in
  `.text.md` and both PDF layers (1× each): "Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a knee
  injury." Fresh sources confirm: ECB announced "one change … Josh Tongue
  replacing Gus Atkinson" for the Adelaide Test; "the tourists have already lost
  the services of Mark Wood due to the recurrence of a left knee injury"
  (mrcricketuae; corroborated by cricketnmore, cricadium, tv9english).
- **E3 daylight / red ball:** present verbatim in `.text.md` and both PDF layers
  (1× each): "The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat." Fresh sources
  confirm: Adelaide third Test Dec 17–21, first ball 10am local, "a conventional
  daytime match using the red ball"; "only the third time since 2015 that a red
  Kookaburra will be employed at the ground" (usfijitimes match preview).
  Old `under lights` / `evening session is the hardest` = 0× everywhere.
- **E4 "more than double":** present verbatim in `.text.md` and both PDF layers
  (1× each): "That is more than double the 750,000 it reported at the end of
  June." Fresh sources confirm: Meta's Dec 6, 2026 compliance update —
  1,536,000 accounts (1,059,000 Instagram + 477,000 Facebook) vs "more than
  750,000 reported in our August 2026 update, which covered removals up to
  30 June 2026" (about.fb.com). Arithmetic re-checked: 1,536,000 / 750,000 =
  2.048; 1,059,000 + 477,000 = 1,536,000. Old "That is double the 750,000" = 0×.
- **Core build 7 baseline:** core-en round-4 independent proofread verdict is
  `FINAL — 0 issues`; the four fixes were verified there against fresh sources
  too. My checks above are my own fresh searches, not reliance on that report.

## 3. P7 — verified NOT broken (my own measurement, not the cascade claim)

From `svg/p7-lang.svg`, all 8 golden-sentence attributions are at **x=538.5**
(middle column): y=1487.89, 1627.73, 1767.57, 1907.41, 2047.25, 2187.09,
2326.93, and the 8th at **y=2466.77**, directly below its motto
("The race is open — and the songs are already playing.", y=2379.03).
No text at x>900 in y 2200–2560 — the drills column top is clean (ERROR CLINIC
starts there). Visually confirmed on the P7 card and on a full-scale crop of the
golden-sentences block: every attribution sits directly under its motto in the
same column; nothing is orphaned atop the drills column. The sibling-edition
orphan defect is absent here. P7-main flow end 1871/2560, unchanged.

## 4. P8 — last baseline measured by me (true baseline, not flow cursor)

- From `svg/p8-test.svg` `<text y>`: maximum answer-key baseline **y=2558.78**
  (keys 87–91 row; key 100 "100" on the same line). Footer hline y=2596,
  footer text y=2624 — **37.2 px clear** of the rule.
- Cross-checked on the rendered print PDF (PyMuPDF span origins): max key span
  origin y=1919.09 pt × 4/3 (PDF 1462.5×2025 pt vs SVG 1950×2700 units) =
  **2558.79** — agrees with the SVG measurement.
- Acceptance: 2558.78 is **1.22 px inside the 2560 guide** — tight, but inside,
  and the full-scale P8-bottom crop shows a clean visual gap above the footer
  rule. P8-keys flow end 2454/2560; key 150 itself is at y=2426.5 (as in round 1).
- P8 min font 11.25 pt (measured on PDF spans). Model text 99 words by the
  word count excluding the two standalone em-dash tokens (101 whitespace tokens
  − 2 dashes = 99), matching `run.py` MODEL 99 and the 80–100-word brief.

## 5. Gates re-run (scratch copy, `copy/`)

| Gate | Result (re-measured) | Cascade claim |
|---|---|---|
| `run.py` | rc=0, `MODEL words: 99`, `P8 saved, TOTAL exercises: 150`, zero warnings; flow ends P1-quiz 2487, P2-ex 2231, P3-main 1694, P4-main 1375, P5-main 1375, P6-main 2441, P7-main 1871, P8-keys 2454 — all unchanged | match |
| Scratch reproduction | all 8 SVGs **byte-identical** to the shipped SVGs | match |
| `freeze.py baseline` (core self-reproduction) | rc=0, **8/8 SVGs byte-identical**; core SVGs re-hashed unchanged after the run | match |
| `freeze.py diff` (core-en vs edition) | rc=0; TOTAL added CJK **2095**, added Latin **142** — identical to the pre-cascade baseline | match |
| `p8.py extract` (edition) | rc=0, noted set **76/150** | match |
| `p8.py compare` vs core | rc=0, **EXTRA_ONLY**, `missing=[]`, `extra=[38, 41]`, `keydiff=[]`, `uncertain=[]` | match |
| `occlusion_audit.py --selftest` | rc=0, all 6 planted classes fired, clean controls silent | match |
| `occlusion_audit.py svg/` | rc=0, **0 flags** | match |
| `boxtitle_check.py` | rc=0, 22 titles, 240 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** | match |
| `spill_sweep.py` | rc=0, 36 boxes, 160 candidates, **0 SPILL**, 160 OBSERVE (candidates, not defects) | match |
| `pdftotext` print vs web | **byte-identical, 47,816 B** each (`cmp` clean); `-layout` also byte-identical, 101,547 B each. Web PDF carries a real text layer. | match |

## 6. Frozen English vs core build 7 — verified mechanically, not by trust

- **150/150 answer keys identical** to core-en (mechanical parse of both
  `.text.md` answer appendices; 0 mismatches).
- **Freeze diff audited string by string** (378 unique added, 180 unique
  removed): every added/removed Latin string is explanation-layer only —
  Japanese gloss headwords (`a database = `, `account = `), exercise-type and
  instruction translations, answer-note re-wrappings on P8 (same keys, Japanese
  notes), `VOL.8`/`VOL.9`, page separators (`— Page n —` → `— n ページ —`),
  footer strings. **No article paragraph, stem, option, or key changed.**
  The only English-content differences vs core build 7 are the four cascade
  fixes themselves, which match core build 7 verbatim.
- `.text.md` diff vs core: all changed lines are explanation layer (glosses,
  instructions, notes, answer notes); keys/levels/pages identical 150/150.

## 7. Full-text read (1,343 lines) — facts, language, keys

- **Dates/weekdays** re-checked with `date -d` (Europe/London): Dec 6 Sun,
  Dec 7 Mon, Dec 10 Thu, Dec 13 Sun, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Dec 1 Tue,
  Dec 4 Fri, Dec 5 Sat, Dec 12 Sat, Jan 1 2027 Fri, Jan 3 Sun, Jan 4 Mon —
  all match the edition, including the P8 cloze chain (Dec 7 Mon → Dec 8 Tue →
  Dec 9 Wed → Dec 11 Fri → Dec 12 Sat → Dec 13 Sun) and "THREE FINALS, TWELVE
  DAYS" (Dec 7 → Dec 19 = 12 days). "Four days after the solstice" Dec 21 →
  Dec 25 correct; Strictly Christmas special "six days later" Dec 19 → Dec 25
  correct.
- **Matching exercises verified letter by letter** (all five sets): P2-D
  24c/25d/26a/27b, P3-C 38b/39a/40d/41c, P4-C 56c/57a/58b/59d, P5-C 74c/75b/76d/77a,
  P8-F 141c/142a/143d/144b — every key points at the correct definition.
- **Golden sentences** (P7) each match their article sentence verbatim,
  including the fixed "Two films, two days"; drills 100–107 match the golden
  sentences in order; Q102 key `films` unchanged. Error clinic keys correct
  (verdict→is, City→were, records→were, If England won→would).
- **Japanese layer spot-checked** (grammar notes, glosses, Readers' Corner,
  AND YOU?, example-letter disclosure, answer notes): correct Japanese,
  consistent with the English stems/options/articles; no wrong-language strings.
  Shinjitai per W50 precedent, not defects.
- **No international politics;** EN avoids US news per SOP §2 (all stories UK /
  Australia domestic, sport, culture, finance). No invented reader letter —
  Readers' Corner carries the editor's example plus the disclosure that no real
  letter arrived, with the VOL.9 promise.
- **Reader-facing hygiene:** print-text scan clean — no `2026-w51`, `en-ja`,
  `W51`, `proofread`; `cover` only as the ordinary verb "covers" (Citizens
  Advice sentence, 2×); TO-FILL tags appear 6×, inside their boxes, as in core.
  Title "City Guilty on 114 Charges" contains no masthead name. Excerpt is the
  English headline shared across natives (cover.json, out of this edition's
  scope). Abstract is practice-framed, never news-framed.
- **TO-FILL ×6 verbatim, boxed, unfilled** (T1 jungle, T2 SPOTY, T3 Strictly,
  T4 Ashes result, T5 Matchweek 16, T6 Bank decision) — present in SVG and on
  cards, nothing filled in, no result invented.
- **P8 extras [38, 41]** — re-verified as adjudicated acceptance: edition
  prints "38. b (大ヒット作 b)" and "41. c (決めぜりふ c)"; both are ≤12-char
  Japanese match-set lefts, the W50 pattern; `p8.py compare` EXTRA_ONLY,
  `missing=[]`, `keydiff=[]`.

## 8. Visual review — all 8 cards viewed (`cards/*.png`, 1950×2700)

P1 front: masthead/kicker clean; T1/T2 boxes boxed and unfilled; LIGHTNING QUIZ
fits above the footer. P2 life: no overflow; SAY IT strip and exercises clean.
P3 culture: "two days" twice in the lede, visible; T3 boxed and unfilled; no
overflow. P4 sport: new E2 sentence with "already" and the daylight E3 box
visible; T4/T5 boxed and unfilled; no overflow. P5 youth: "more than double
the 750,000" visible; no overflow. P6 deep: T6 boxed and unfilled; no overflow.
P7 lang: golden sentences + attributions in-column (see §3); drills, error
clinic, toolbox, Readers' Corner, NEXT WEEK all clean. P8 test: battery,
MODEL box (99 words), and answers block fit with a clean footer gap (see §4);
no overflow, overlap, cut-off, footer intrusion, or stray fragments on any page.
Occlusion audit 0 flags corroborates the visual check.

## 9. Notes (not issues)

- P8's last baseline (2558.78) sits only 1.22 px inside the 2560 guide. It
  passes, and the rendered card shows a clean gap above the footer rule
  (37.2 px), but there is almost no spare room — worth knowing if P8 is ever
  re-laid, not a defect now.
- P6, section B COMPREHENSION: the Japanese instruction wraps so a lone "。"
  sits on the second line. Cosmetic widow in the explanation layer, pre-existing
  layout, not a defect.
- My first `boxtitle_check.py` / `spill_sweep.py` calls used no edition-dir
  argument (usage error, rc=2); re-run correctly with the edition dir — results
  in §5. No tool was modified.

**Verdict: FINAL — 0 issues.**
