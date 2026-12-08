# Proofread round 2 — independent — 2026-w51-zh-cn-fr (2026-12-08)

Independent round-2 proofread by a fresh-eyes proofreader (not the
builder). Full SOP §8 round, all gates re-run from scratch, all 8 cards
viewed, all 1051 Latin text nodes read, all 150 keys checked numerically
and against the article prose with an independent token-aware check.

Edition: target=zh-cn, native=fr, VOL.8, 2026-12-14–2026-12-20.
Core: `core-zh-cn`, round-3 FINAL. Reference sibling `2026-w51-en-fr`
verified present. Core directory NOT modified (freeze baseline re-hash:
shipped core SVGs unchanged).

## 1. SHA re-verification (all match the coordinator's build SHAs)

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `Lucerna-VOL8-zh-cn-fr.pdf` (print) | 21,609,498 B | `633e88f813d4acd3606a8b72c7dd7261822c74be12fa87a34b7d33dac9898b79` | yes |
| `Lucerna-VOL8-zh-cn-fr.web.pdf` | 2,695,816 B | `84422770abaf30d53caef066156ce7e8a51d9126f3b7b2b81c12d7c595e281e2` | yes |
| `2026-w51-zh-cn-fr.text.md` | 50,517 B | `0ebb3f1714e011de13ddd6572b1534acc2246158fe73321db4e5508d74346461` | yes |
| `ABSTRACT.txt` | 393 B | `02b82417906c8a978bbe1ee98880cf8fe07a9f64bc43a36c31723e674f45d1c8` | yes |

No stale core copies in the edition dir (no `Lucerna-VOL8.pdf`,
no core `.text.md`).

## 2. Gates re-run (my own runs; logs in `scratch-proof-zh-cn-fr-r2-dec08/`)

- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**
  (p1 dc4b09fc, p2 ec069fc6, p3 7c6c273d, p4 3f86eedd, p5 d364b3a9,
  p6 107a53f6, p7 e13002f8, p8 b3eb07a5); core integrity re-hash clean.
- `freeze.py diff --strict-cjk` core vs edition: **TOTAL added CJK = 1
  char: 法 ×1** (p1 badge `法语讲解` replacing `英语讲解`).
  Removed CJK, verified char by char from the SVGs, is furniture only:
  p1 第×1 版×2 英×1 共×1; p2–p8 第×1 版×2 共×1 each (footer
  `第N版…共8版` → French `Page n sur 8`). rc=1 is the strict-cjk flag
  on that single badge char, which is required, not a defect.
  Added Latin strings: 524, scanned — 0 leftover English furniture
  strings. (`Level A2/B1/B2` band label is frozen core furniture,
  byte-identical in the core and also present in W50 zh-cn-fr; see O5.)
- `p8.py extract`: noted set = **150 of 150**. `p8.py compare --total 150`:
  **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 56 titles, 585 body lines, **0 DEFECT**,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 99 candidates, **0 SPILL**, 99 OBSERVE.
- `pdftotext` print vs web: **byte-identical, 106,340 bytes**; both
  8 pages, 1462.5 × 2025 pts.
- D2 eaten-space scan (own run of `eaten_space_scan.py`): align ratio
  **1.0000, 40 intended Latin–CJK spaces, 0 EATEN** in print and web,
  sets identical.
- P8 last baseline from real PDF span origins (own fitz measurement):
  max body yMax **1907.29 pt**, footer baseline **1968.00 pt**,
  gap **60.71 pt**; SVG keys last baseline 2539.2 px; P8 min font
  9.975 pt (≥ 9.75 pt). Matches the builder's claim exactly.
- `checks.py`: **PASS** (8 quotes 2× each, TRAD_ONLY_HITS [],
  P6 bar widths exact).
- Registry (my own AST parse of `content*.py`, edition vs core):
  **150/150, 0 diffs** in page/level/type/key. Levels A2 60 / B1 64 /
  B2 26; by page 10/18/18/18/18/18/12/38; by type 完成句子 69 /
  单选 49 / 词汇配对 20 / 完形单选 11 / 写作 1. Model answer
  **132 chars**, inside the 120–180 range.

## 3. Focus areas re-judged (not taken at face value)

1. **6 wrapped P8 keys (Q21, Q38, Q59, Q60, Q108, Q115) — ACCEPTED
   DESIGN, not defects.** Measured from the P8 SVG: each wrap's second
   line sits exactly 15.4–15.5 px below the first line, the next key a
   normal 28.7 px below the wrap line — the same 1.16 leading the core
   uses for its own 3 wrapped keys (Q11, Q14, Q112). The occlusion
   audit's true-ink TEXTX check reports 0 flags (no ink overlap), and
   I read all six wraps on the rendered P8 card: each is legible with
   clear inter-line space and no collision. Max keys baseline
   2539.2 px, flow fits with margin (bottom < 2560). Q115 (`Le 5 janv.
   est la cérémonie du festival, pas l'ouverture du parc.`) wraps
   after "du" with "parc." on line 2 — readable, no overlap.
2. **Added CJK = 1 char 法 (badge only)** — verified above (§2).
3. **F1 / F2 / F3 re-verified:**
   - F1: P7 heads `Mots neufs` (382.6 px) and `Instantané` (401.0 px)
     fit the 422.5 px column — confirmed visually on the P7 card.
   - F2: P8 keys flow ends 2521.8 px, max keys-column bottom 2554.7 px
     < 2560; 0 overflow on the final build; all 150 keys present.
   - F3: P1 press-time para is 4 lines and ends inside its box with
     clear space below — confirmed visually on the P1 card and by the
     0-SPILL sweep.
4. **D2: 0 EATEN over 40 intended Latin–CJK spaces** — re-measured
   independently (§2).
5. **P8 last baseline: max body yMax 1907.29 pt, gap 60.71 pt to
   footer** — re-measured from PDF span origins (§2).
6. **All gates re-run** — see §2.
7. **Key-in-article check (my own, token-aware, stems and the Answers
   section excluded):** 150 keys parsed independently from the build
   sources. 125/150 directly derivable from the article prose of the
   relevant page. Of the 14 strict-match flags, 11 are artefacts of
   the strict matcher (paraphrased option wording, dialogue-completion
   items, arithmetic derivations such as 五个 from 一半, P8 re-tests)
   and were each verified by hand against the article — all correct.
   The remaining 3 are the adjudicated Q39/Q111/Q112 class (see O1–O3
   below): keys not derivable from the article prose, factually
   correct, core-inherited — NON-BLOCKING observations per the
   coordinator's standing adjudication (2026-12-08 20:10/20:13/20:20
   UTC). Each was confirmed factually correct against live sources
   (see O1–O3).

## 4. Full read (French layer + facts + dates)

- All 1051 Latin text nodes read in document order. French is correct
  throughout: spelling, accents, agreement, punctuation. Furniture,
  glosses, notes, instructions, TO-FILL French forms all read
  naturally. No English furniture strings remain.
- Weekdays verified with `date -d` (Asia/Shanghai): Dec 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 2026; Dec 31 Thu;
  Dec 1 Tue. All French calendar rows, the `12月31日星期四` cross-check,
  and the P3 `12月1日星期二` agree.
- Arithmetic spot-checks all pass: 474−343=131 (Q91), 474−347=127
  (Q92), 347−335=12万 (Q96), 41+3+2=46 (Q34/Q35), 4/343≈1.2% (P6),
  3.47M vs 3.43M +40 000 (Q94/Q77), PMGC 300万 / PGC 150万美元
  (Q51/Q56), 1200万 = 12M (Q20).
- All 150 answers re-checked against the P8 key list and the article
  facts; the 11 P8 true/false + dialogue-cloze re-test items (Q113–
  120, Q147–149) are each consistent with the article and with the
  P1–P7 keys. Numbering continuous 1–150; P8 separators
  `— Page 1 —` … `— Page 8 —` all present.
- P7 attribution checked line by line: clinic notes tight against
  each quote; 8 phrases with correct (p. N) refs; reader letter is
  the editor example + disclosure (`pas de vraies lettres au
  7 décembre. Reporté à VOL.9, pas annulé.`); VOL.9 teaser correct.
- TO-FILL ×3 carried in French, nothing invented (P3 Star Awards,
  P4 PMGC/PGC champions without `Ne rien inventer.` per the core,
  P5 post-exam reactions).
- ABSTRACT.txt: French, single line, no ASCII double quotes, names
  the real topics (Avengers 5, préventes, concours d'entrée, Cité
  des glaces, cuisine chinoise UNESCO, luge, CBA, dix mots),
  VOL.8, A2–B2, 150 exercices.

## 5. Visual check — all 8 cards viewed in full

- P1: masthead, badge, headline, calendar box, `Chiffres de la
  semaine`, `Essaie tout de suite` Q1–6, `Quiz éclair` Q7–10,
  cinema photo + caption, `Brèves`. F3 fix confirmed. No defects.
- P2: feature, notes box, `Et toi?` tu-form, word cards, Q11–28.
  No defects.
- P3: feature, TO-FILL, Q29–46. No defects.
- P4: luge photo right-edge crop (Vancouver banner) is core-identical
  geometry — not a defect. CBA schedule, Q47–64. No defects.
- P5: feature, TO-FILL, Q65–82. No defects.
- P6: chart bars + caption, Q83–100. No defects.
- P7: heads fit, clinic tight, phrases correct, Q101–112. No defects.
- P8: test sections A–F, model answer (132 chars), photo + caption,
  all 150 keys with French notes, footer clear. No defects.

## 6. Non-blocking observations (recorded, not defects)

- **O1 — Q39** (`21`, `La 21e session du comité.`): key not derivable
  from the P3 article prose (the article never states the session
  number). Factually correct, verified live: 12月1日, Xiamen, UNESCO
  ICH Committee 21st session inscribed “中餐”, China's 46th project,
  82 sub-items (Xinhua via Fujian govt / China Daily sources).
  Core-inherited. Non-blocking per standing adjudication.
- **O2 — Q111** (`A`, `Son absence a fait débat ; les listes ne font
  pas l'unanimité.`): key not derivable from the P7 teaching text
  (画地为牢 is never mentioned there). Factually correct, verified
  live: 画地为牢 missed the 2026 top-10 list, netizens debated it,
  《咬文嚼字》 editor-in-chief Huang Anjing responded on Dec 2.
  Core-inherited. Non-blocking per standing adjudication.
- **O3 — Q112** (`中式DNA觉醒`, `Mot nº 10 : l'éveil de l'ADN
  chinois.`): key not derivable from the P7 teaching text (only 5 of
  the 10 words are named there). Factually correct, verified live:
  《咬文嚼字》 2026十大流行语, published Dec 1, lists 中式DNA觉醒
  as #10 (after 词元, 手搓, ××友好型, 新大众××, 夯爆了, 不烧心,
  中国购物开箱, 大结果, 一人公司). Core-inherited. Non-blocking
  per standing adjudication.
- **O4 — 6 wrapped P8 keys vs the core's 3** (Q21, Q38, Q59, Q60,
  Q108, Q115): accepted design — same leading as the core's wraps,
  no ink overlap, flow fits (see §3.1).
- **O5 — `Level A2/B1/B2` band label kept in English:** frozen core
  furniture, byte-identical in the core, also present in W50
  zh-cn-fr; the French `Niveau de lecture` byline is present
  alongside. Not a defect.
- **O6 — P4 luge photo right-edge crop:** core-identical geometry.
  Not a defect.

## 7. Defects

None. Zero edition-layer defects found in this full independent round.

**Verdict: FINAL — 0 issues.**
