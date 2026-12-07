# Independent proofread — round 1 — 2026-w51-en-zh-cn (2026-12-07)

- **Edition:** English target × Chinese (Simplified) reader, VOL.8, week 14–20 December 2026
- **Proofreader:** independent; did not build this edition and did not do the builder's round 1
- **Method:** full fresh round from scratch on the RENDERED product — read the print PDF text end to end, viewed all 8 rendered page cards, re-derived the target-identity proof mechanically (map re-application + aligned.text.md diff + freeze diff), re-ran all three gates myself, re-derived a sample of keys by hand from the stems/articles, and re-checked dates with `date -d` plus one fresh web search. Builder claims were not taken on trust.

## Artifacts verified (SHAs match the brief exactly)

| File | Size | SHA-256 |
|---|---|---|
| `The-Lucerna-VOL8-en-zh-cn.pdf` (print) | 17,480,798 B | `f24b71fca918de41cfba69cde67fc4695db5c73e8120e7d33760376ffffd3049` |
| `The-Lucerna-VOL8-en-zh-cn.web.pdf` (web) | 2,065,294 B | `21505834fc9954650caa0942a948caba339560a231d42a2ed1df1fd03f64c328` |
| `2026-w51-en-zh-cn.text.md` | 50,369 B | `98589a629291025033cce064f12f5f25b6dc95398a16227a4afb9d3f973e7c3a` |

Core reference (FINAL, round 3, 0 issues): print `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783`, web `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c`.

## 1. Target identity — BYTE-IDENTICAL, verified mechanically, not by trust

- **Map re-application (strongest check):** I applied the builder's 162-entry `map.json` to the FINAL core sources myself, plus the three hand fixes (F1 gloss prefix, F2 footer, F3 kicker spacing 19.8). Result: `content12/34/56/7/8.py` and `bslib4.py` reproduce the edition files **exactly, byte for byte**. `render.py` matches modulo the output filename. `dump_reg.py` differs only in the scratch output path (not content). The map contains no article, headline, stem, key, caption, box-body, TO-FILL, model-text, or P7 language-column string — only explanation-layer strings, type names, instr values, notes, and furniture.
- **Aligned.text.md diff:** 203 changed lines (203 removed / 205 added; the +2 are the export header lines). I read every changed pair: all are glosses, bridges, instructions, type names, registry notes, furniture lines, or the export header. **Zero** article paragraphs, headlines, captions, box bodies, TO-FILL lines, stems, keys, or model-text lines differ. Lead "THREE FINALS, TWELVE DAYS" / "Three finals, twelve days." absent from the diff (unchanged); "about 75%" absent from the diff (unchanged).
- **Freeze diff (SVG text multiset, core vs edition):** every removed string is an explanation-layer fragment or a re-wrapped P8 key line whose key is unchanged (notes translated, wrapping shifted). No article/headline/stem/caption/TO-FILL string was removed on any page.
- **CJK containment:** core `.text.md` has 0 CJK lines; edition has 201 CJK lines, none identical to any core line — all CJK sits in changed (explanation) lines only. No Chinese inside target content.
- **Diff line count: 203 changed lines, 0 target-content differences.**

## 2. Explanation layer

- Print text: `译注｜` ×11, `Note: ` ×0 — **F1 fix verified in print**. `第N版／共8版` ×8 (one per page), `Page N of 8` ×0 — **F2 fix verified in print**.
- No English residue in the explanation layer (print-text grep): "Fill in" 0, "Read the page" 0, "Answers on page 8" 0, "Complete the sentence" 0, "Multiple choice" 0, "Match the words" 0, "Options:" 0, "Correct it" 0, "Rewrite with" 0, "Fill in the gaps" 0.
- No internal labels on reader-facing pages (print-text grep): SOP 0, w51 0, 2026-w51 0, 2026-W51 0, proofread 0, registry 0, lint 0. "cover" hits are only the verb "covers" in the Q97 key sentence ("£100 covers less than two weeks…") — identical to the core, legitimate.
- **F3 kicker verified geometrically:** edition kicker left edge x=169.4 vs core x=169.0 (centre-anchored at 975) → width 1611.2 px vs core 1612.0 px; the P1 card shows it spanning the masthead exactly as the core does.

## 3. Keys — 150/150 exact

- Printed keys extracted by me from the edition P8 SVG (`tools/p8.py extract`, my own run) vs the edition registry (`registry.json`): **0 diffs, 150/150**.
- Registry vs the edition `.text.md` ANSWERS section (re-parsed independently, no regex): **0 diffs, 150/150**.
- Registry vs core keys: **149/150** — only Q150, the translated "open question" label (`开放题——见写作框；范文在框内` vs core `open question — see the writing box; model text in the box`). Same as W50; legitimate.
- Registry counts: 150 total, continuous 1–150, by page 10/17/18/18/18/18/12/39, A2 58 / B1 68 / B2 24.
- `p8.py compare` (core vs edition, my run): **EXTRA_ONLY, missing=[], extra 26, keydiff=[150]**, exit 0. The 26 extra noted items are the translated Chinese notes that fit the ≤12-char print rule (adjudicated acceptance per DECISION.md, same as W50).
- **Hand re-derivation sample** (from stems/articles, not from the registry):
- Q1 "The verdict came out on ___, December 6." — P1 article: "On Sunday, December 6, the Premier League published the full verdict" → **Sunday** ✓
- Q7 options A. Dec 7 · B. Dec 13 · C. Dec 6 → **C** ✓
- Q49 "Ireland beat Poland… A. 3–0 · B. 1–0 · C. 2–0" — P4 article: "beat Poland 2–0 – 3–0 on aggregate" → **C** ✓
- Q61 "Ireland (beat) Poland 2–0." → **Ireland beat Poland 2–0.** ✓
- Q80 "Young people (go) online." → **Young people are going online.** (no "still" — core F2 fix intact) ✓
- Q84 "Markets put about… C. 75% on a December rise" — P6 chart: "Markets: about 75% chance of a rise" → **C** ✓
- Q100 "The ___ is 958 pages long." (golden sentence) → **verdict** ✓
- Q106 "If England won in Adelaide, the series ___ stay alive." → **would** ✓
- Q107 "City ___ found guilty of 114 charges." → **were** ✓
- Q112–119 cloze (passage on P8): Monday / writes / opens / break / start / writes / rises / watches ✓
- Q145–149 dialogue: Wednesday / start / 3D / popcorn / tonight ✓
- Model text: byte-identical to core; 99 words (101 tokens incl. 2 standalone em-dashes), matching the core round-3 count.

## 4. TO-FILL — all 6 verbatim, none filled

T1 jungle winner (P1), T2 SPOTY winner (P1), T3 Strictly winner (P3), T4 Ashes 3rd Test result (P4), T5 Matchweek 16 results (P4), T6 BoE decision (P6). All present once each, boxed, in print text and on the cards, with "will be filled in here before printing" and no winner/result/decision stated as fact anywhere. The `` marker inside each box is the core's own box design, byte-identical to the FINAL core (6 markers in both core and edition print) — not a fan-out introduction.

## 5. Layout flag — P8 keys flow end: JUDGED ACCEPTABLE, not a defect

I checked this explicitly and independently, by geometry and by eye:

- **Geometry from the P8 SVG itself:** last answer baseline y=**2558.8**; footer hline at y=**2596** — **37.2 px clear** below the last baseline. The "flow ends y=2571" figure is the flow-box bottom (baseline + leading), 11 over the 2560 guideline but **25 above the footer line**. The lowest answer ink ends around y≈2563, ~33 px above the footer rule.
- **By eye (P8 card + enlarged bottom-strip crop):** the last key line "150. 开放题——见写作框；范文在框内 (按内容要点评分）" is **fully visible, complete, and clear of the footer rule**, with a clean gap to the footer line. No clipping, no touching, no overlap.
- **Occlusion audit** (independent run, selftest OK): 0 flags, including the FOOTER rule (ink below y=2596).
- **Judgment:** the 11 px overshoot is a layout-guideline overshoot with zero visual consequence. SVG text is not clipped by the flow box; the card proves it. **Not a defect, not an issue — no fix needed.**
- **P7 drills bridge wrap:** verified on the P7 card — "用下列词语填空：verdict / Christmas / films" ends column 2 and "/ Adelaide / phone / mortgage / would / were 。" opens column 3; the full sentence reads complete, nothing truncated.

## 6. Facts, F-MAIL, red line

- **Weekdays re-verified with `date -d` (Europe/London):** Dec 6 Sun, Dec 7 Mon, Dec 10 Thu, Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Jan 1 Fri, Jan 4 Mon, Jan 5 Tue, Jan 6 Wed, Nov 19 Thu, Dec 1 Tue — **0 mismatches** against the edition's stated weekdays (matches core round 3).
- **Fresh-source spot check (today, 2026-12-07):** SPOTY shortlist of six (Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston), show Sun Dec 13, Salford, 5:45–7:15pm, hosts Balding/Logan/Scott — confirmed via fresh web search, matches the edition. All six TO-FILL outcomes are still in the future at press time (jungle final tonight Mon Dec 7 9pm; SPOTY Dec 13; Ashes 3rd Test Dec 17–21; Strictly Dec 19; Matchweek 16 Dec 19–21; BoE Dec 17), so leaving them unfilled is correct. The core round 3 already re-verified every other dated claim against fresh search on 2026-12-07; the fan-out changes no fact, and I confirmed the fact-bearing text is byte-identical, so that verification carries over.
- **F-MAIL:** P7 Readers' Corner promise + disclosure printed in Chinese ("VOL.7承诺自VOL.8起刊登读者来信。截稿时未收到来信…真正的来信将自VOL.9起刊登…"; "这封信由编辑部所写，仅作版式示范，并非读者来信…"), example letter body stays English ("Dear Lucerna, I read the Woolworths story…"). No reader letter invented. VOL.7→VOL.8 / VOL.8→VOL.9 rollover present.
- **Red line:** print-text grep — Ukraine 0, Gaza 0, Russia 0, Putin 0, Trump 0, Middle East 0. No international politics.
- **ABSTRACT.txt:** Simplified Chinese, one line, practice framing ("150道以本周话题为素材的练习"), real topics named, VOL.8, A2–B2, 150 exercises. ✓

## 7. Gates — all re-run by me with `tools/venv/bin/python`

- **freeze.py baseline** (core self-reproduction): **8/8 SVGs byte-identical**; core integrity intact (shipped core SVGs unchanged by the run).
- **freeze.py diff** (core vs edition): expected fan-out pattern — added CJK 1701 chars, all explanation-layer; removed strings all explanation-layer or re-wrapped P8 key lines with unchanged keys (see §1).
- **p8.py extract** (edition): noted set 100/150; **compare: EXTRA_ONLY, missing=[], keydiff=[150]**, exit 0.
- **occlusion_audit.py** (edition SVGs): selftest OK (all 6 planted classes fired), **0 flags**.
- **pdftotext print vs web: byte-identical** (layout 99,936 B; raw 45,625 B). Web PDF has a real text layer.
- **All 8 cards viewed** (p1-front, p2-life, p3-culture, p4-sport, p5-youth, p6-deep, p7-lang, p8-test): no overflow, overlap, cut-off text, or footer intrusion on any page. P1 kicker, P1 IN BRIEF, P3/P4/P6 TO-FILL boxes, P5 Q80, P6 "about 75%" chart, P7 six gloss boxes + golden sentences + drills bridge + Readers' Corner, P8 exercises + model text + ANSWERS all read clean.

## Non-defect observations (recorded separately, not issues)

1. **P8 keys flow ends 11 px over the 2560 flow bottom** (2571; last baseline 2558.8, footer hline 2596). Judged acceptable — see §5. The last key line is fully visible with ~33 px clear of the footer rule; occlusion audit passes. No action.
2. **`map.json` count bookkeeping is off by one for two entries** ("Chart reading" expected 6, found 7; "Correct the mistake" expected 4, found 5 — the 7th/5th occurrence is the type-check tuple in `content8.py`). Harmless: the applied result reproduces the edition files byte-exactly (verified in §1). No action.
3. **P5 Ally Pally photo carries the two-letter sliver ("CE.")** at its bottom-left edge — part of the PD source photo itself, present identically in the FINAL core (core round 3 noted it). Not a fan-out defect. No action.
4. **`` markers are visible to readers** inside the six boxes — this is the core's own box design, byte-identical to the FINAL core, not something the fan-out introduced. Noted for the record only. No action.

## Scratch

Logs and intermediates for this round: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-zh-cn-dec07/` (`textmd.diff`, `textmd-aligned.txt`, `srcdiff-content.txt`, `freeze-diff.json`, `p8-extract-ed.json`, `p8-compare.json`, `print.txt`, `web.txt`, `core-print.txt`). No commit, no push, no render lock touched, nothing written outside the edition dir + this scratch dir.

**Verdict: FINAL — 0 issues.**
