# Proofread round 1 (self-review) — 2026-w51-fr-zh-cn

**Verdict: FINAL — 0 issues.**

Builder self-review on the final r4 artifacts. Full text read
(`2026-w51-fr-zh-cn.text.md`, 1,103 lines, 550 entries); all 8 cards viewed
(half-size full pages + 2× crops of both fix spots on the final render);
all gates re-run green on the final SVGs/PDFs.

## What was checked

- **All 150 answers** verified one by one against the article text, the
  exercise stems, and French grammar: P1 1–10, P2 11–25, P3 26–43, P4 44–61,
  P5 62–78, P6 79–96, P7 97–108, P8 109–150. No wrong key found.
  - Tricky ones re-checked: 114 `aimé` (COD follows the verb, no agreement);
    53 `moins vite` (note `比踢足球慢`, matches the core's teaching point);
    119 C `jeudi 26` (26 Nov is a Thursday); 63 A (Brieuc eliminated by the
    public's choice — the public saved Félix and Kylian); 134 `vote`
    (subjonctif after `il est prévu que`).
- **Facts / dates / numbers**: every weekday/date pair verified with
  `date -d` (Europe/Paris): 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat,
  20 Sun; 5 Sat, 7 Mon, 9 Wed, 12 Sat; 25 Dec Friday; 4 Jan 2027 Monday;
  18 Apr 2027 Sunday; 11 Dec Friday; 15 Jan 2027 Friday.
  Cross-page consistency verified: Téléthon 83,819,032 € (vs 83,504,259 €
  last year) on P1/P2; prime 152,45–442,11 €; PSG 32 pts / 21 buts / J13;
  Miss France 31 candidates, 21 h 10, 12 Dec; Fête des Lumières 27 œuvres,
  5–8 Dec; handball final 20 Dec Katowice; Star Academy Dec 5 + Dec 11 primes.
  Cinema release dates are core-fr facts already independently verified in
  fr-ru round 2 (Le Chat chapeauté / Wildwood, 9 Dec) and fr-pt round 2
  (prime de Noël range).
- **Chinese layer**: 174 values reused verbatim from W50 fr-zh-cn (French
  source byte-identical); 135 newly translated. Spot-checked list items
  (mots_fetes / mots_photo / mots_tennis), date lines, gloss boxes, and the
  P8 notes. No Traditional characters anywhere in the rendered text
  (0 Traditional forms vs 71 Simplified in the web text layer); no Japanese
  kana. Badge, footer, page lines, and exercise-type labels all in Simplified
  Chinese with the French terms kept where the W50 style keeps them.
- **Reader-facing rules**: no internal labels (no week/language codes, no
  "cover", no SOP/proofread mentions); excerpts in French; abstract frames the
  product as practice using the week's topics.
- **Layout (all 8 cards viewed)**: no overflow, no clipped headings, no
  orphaned punctuation visible. P1 mot_gloss sits cleanly below its rule
  (fix verified at 1×); P8 keys block complete with the 134 `)` attached
  (fix verified at 2×); P3 `LYON ET LE CINÉMA　里昂与电影` head fits at 22 pt;
  P5 cine_note ends with the date, no orphaned `».`; P7 Vaugelas portrait +
  caption present; P8 Atget image + caption present; P8 model essay present.
- **Gates re-run on final r4 artifacts**: run.py 0 warnings, TOTAL 150;
  freeze CJK +2,521 / Latin +259 (expected classes); p8 CLEAN keydiff=[150];
  occlusion 0 flags (selftest OK); checks.py PASS; three-way PASS;
  print/web text layers byte-identical (51,126 B); slim render diff max 0.000206;
  fonts 24 SC faces per PDF, 0 JP/KR/TC; kinsoku sweep 1,872 lines, 0 CJK violations.

## Fixes made during this build (all verified in the final render)

1. P3 head too wide → size 25→22 pt (content34.py:55).
2. P1 mot_gloss struck through by the y=1844 rule → gap 10→16 (content12.py:117).
3. P8 key 134 `)` orphaned at a line start (0.1 px overflow) → n_d5 trimmed
   by one character (expl.py:315).

## Observations (not issues)

- Three French article lines start with `:` (P2 col 3, P4, P6 col 2): the
  renderer wrapping frozen French text before a colon. P4 and P6 are
  byte-identical to core-fr; P2 is the same class. Not edition defects and
  not fixable in-map (core text is frozen).
- P2 feature-column imbalance is normal flow (same as fr-ru).
- The P6 calendar note `参议院 12 月 9 日的投票与 12 月 17 日的决定，容后补充。`
  is a deliberate editorial note, not a TO-FILL; see SYNC-LOG.md.

## Files

- Text: `2026-w51-fr-zh-cn.text.md` SHA-256 `6c97d1e6f6b886c74e2a796d97d444ecfb03c38bd88df462bedf4747cee1149d` (50,922 B)
- Print PDF: `La-Lucerna-VOL8-fr-zh-cn.pdf` SHA-256 `c43e70a2fbc249a1e5eecec293fd6e05df14d8f812b2910b7477a56a3823412b` (16,165,255 B)
- Web PDF: `La-Lucerna-VOL8-fr-zh-cn-web.pdf` SHA-256 `1deea9da175169ef0e81d701178a9b10f4be4da1f709d519e74783033e048e2c` (743,279 B)
- ABSTRACT: SHA-256 `bfffa4c8246c4416623a2f994f7f3ebac07f9a8ac45d281fce26f0ad68c2f1b9` (260 B)
