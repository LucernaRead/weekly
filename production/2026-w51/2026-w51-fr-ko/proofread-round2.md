**Verdict: NOT FINAL — 1 issue.**

# Proofread round 2 — 2026-w51-fr-ko (independent proofread, fresh full round from scratch)

- Edition: 2026-w51-fr-ko (French text, Korean explanations), VOL.8, week of 14–20 December 2026.
- Build reviewed: **r5** (final). Print PDF SHA-256 `3331ddb6948c921d19f5dd6f9daa14259ddee8eb51b1bc66db7be3f2e4f712cf`
  (17,079,865 B); web PDF `37dbc5b8f07a0f825822c9d46d91e89a7e2d826742d2329649bc038572b73df1`
  (686,215 B); `.text.md` `f9d3c9813dfe542e3bd97537ce4a975631189c1306e4439e93f19a7e183b0171` (51,714 B);
  `ABSTRACT.txt` `7ad939e396b8dc675a386b1e98fd056090b60694fbc0a972b25cf4d2eae49eea` (343 B).
  All four SHAs personally re-computed and matched.
- Method: fresh full proofread from scratch, not a delta check. All 8 pages viewed at 110 dpi
  renders; P5 issue site and P8 keys-block wrap sites viewed cropped at 2×; the whole
  `.text.md` (51,714 B) read end-to-end; all 150 answers re-checked against the articles;
  weekday/date pairs verified with `date -d` (Europe/Paris); all 199 Korean lines read in
  order; external facts re-verified by web search (see §5). Builder round 1 was
  `**Verdict: FINAL — 0 issues.**` (proofread-round1.md line 73).

## 1. The issue (1)

**P5, right column, "LE CINÉMA DU MERCREDI" box — orphaned closing guillemet.**
The Korean gloss line (`expl.py:136`, `cine_note`) reads:

> `12월 16일 수요일 개봉; « Avengers : Doomsday »와 « Dune : troisième partie ».`

It wraps so the closing `».` sits **alone on its own line** (confirmed by 2× crop
`crop-p5-acheter.png` in the proofreader's scratch dir). An orphaned closing guillemet
at line start is the same defect class the builder already fixed three times in this
edition's P8 keys (r2→r5: P2 ET VOUS lone ".", P8 key 28 and key 112 `)` line-starts).

Suggested fix for the fix agent: reword/rewrap the note so `».` does not orphan,
simulating with the renderer's own `wrap()` as was done for the P8 keys (e.g. shorten
the gloss or break the line before `« Dune` so the closing pair stays with its text).
No French text is involved — the fix is Korean-layer only.

## 2. Gates re-run (all green)

- **`p8.py compare`: CLEAN** — 121/150 noted both sides, missing=[], extra_count=0,
  keydiff=[150] (only the translated writing label).
- **`occlusion_audit.py`: 0 flags** (selftest 6/6 fired).
- **`freeze.py diff` vs core-fr: CJK 2,687 / Latin 268**, reproducing the builder's totals
  exactly. (A first run with `--core-svg core-fr` gave 2993/1639 — proofreader path error,
  discarded; correct path is `--core-svg core-fr/svg`.) Freeze removed strings on P1–P7 are
  all French explanation-layer/furniture strings replaced by Korean — the expected fan-out
  pattern; no core article text removed.
- **`checks.py`: PASS.**
- Print/web pdftotext **byte-identical** (52,037 B); web PDF 7/7 JPEG, 0 Flate; P8 minimum
  font **11.25 pt**, 0 spans below.

## 3. Korean re-verification (independent)

- **`pdffonts`: 24 CJKkr faces in print, 24 in web, 0 SC/JP/TC in either.** Korean fonts only.
- **Explanation layer, all 8 SVGs rendered-text scan: 0 Hanja, 0 kana** (all Hangul + U+3000
  ideographic space). The only Han characters are `三色蛾` in the moth brand SVG `<title>`
  (not rendered text — same adjudication as W50 fr-ko) and `九` in an `expl.py` docstring only.
  Core P8's 186 "CJK" chars are all U+3000.
- **Hangul line-start/end rules:** all French-text wrap flags from the y-grouped line-start/end
  scan (e.g. P2 y=310 colon line-start; P3 y=951/988/1061/1206 guillemet wraps; P4 y=1533;
  P6 y=385; P7 y=1068) are byte-identical to core-fr's own wraps (same y, same text) and
  appear in the published fr-en donor too — core-level typographic traits, not introduced by
  this fan-out. P8 answers-block wraps where a note's `(` or `(«` ends a line (y=2059, 2348,
  2387; verified by 2× crops) are benign mid-note wraps in dense small print; the same class
  exists in core P8.
- **Text read end-to-end:** all 150 answers re-checked against the articles — all consistent.
  Numbering 1–150 continuous; levels A2 51 / B1 76 / B2 23. Model essay 88 words (within 80–100).
- **All 8 pages viewed** — no overflow, overlap, truncation, missing image, or garbled text;
  footers 제 1–8 면 present throughout.

## 4. Not defects (checked and cleared)

- The wrap flags listed in §3 are core-fr's own, not fan-out defects.
- P8 `(`/`(«` line-end wraps are benign mid-note wraps, same class as core P8.
- P7 "Les vacances scolaires commenceront" / "La finale de handball se jouera" are
  tense-adapted grammar examples (articles use present).
- Q20 (préavis/grève) is intended as written — the article itself glosses
  "un préavis n'est pas une grève".
- Q53/Q89 comparatif items are judgment drills, not errors.
- Q129 is an acceptable reading inference.

## 5. External facts re-verified (web search, 2026-12-10)

All exact against the edition's claims:

- **Téléthon 2026:** 83,819,032 €, 30 hours live, counter stopped night of Sat 5–Sun 6 Dec at
  1h47, 40th edition, Patrick Fiori parrain, donations open to Fri 11 Dec via 36 37;
  2025 counter 83,504,259 € (definitive 100,548,314 €).
- **Fête des Lumières 2026:** Dec 5–8, 27 œuvres, 20 sites, 14 nationalities, hours
  Sat/Mon/Tue 19–23h, Sun 18–22h; Level Up Pac-Man at Jacobins, Twist & Shine ~100 prisms
  at Bellecour, Carnaval des Animaux at Terreaux (Saint-Saëns), Paseo d'hiver rue de la
  République until Jan 3, 2027.
- **Strasbourg Christmas market:** Nov 27–Dec 24, 11:30–21:00 daily (opening day from 14h,
  Dec 24 to 18h, Dec 11/12/18/19 to 22h).
- **Prime de Noël:** 152.45 € (single) to 442.11 € (couple + 4 children) scale, paid from
  Tue 15 Dec 2026.
- **Cofidis/CSA Noël barometer:** 62% fear the economic context will weigh on their
  festivities (vs 48% in 2025); average budget 581 € (+90 € vs 491 € in 2025); 7 gifts
  vs 9; 340 € gifts; 1,009 people surveyed Oct 6–8, 2026.
- **Flu bulletin, Santé publique France, Dec 2, 2026 (week 48, Nov 23–29):** Île-de-France
  and Hauts-de-France in epidemic; 8 other regions in pre-epidemic; type A dominant,
  mostly A(H1N1)pdm09; care-seeking rising mainly in children.
- **School holidays:** Sat Dec 19, 2026 – Mon Jan 4, 2027, all zones A/B/C.
- **Airport strike notice:** CGT + FO, ADP staff, Roissy + Orly, Thu Dec 17 5h – Sun Dec 20
  midnight; announced via AFP Nov 28; demands 20% transport allowance + €1,000 fuel bonus.
  (Air France/Transavia cabin crew also called Dec 17–26.)
- **Ligue 1 MD14 (Dec 11–13):** Fri 20h45 Auxerre–Toulouse; Sat 17h15 PSG–Paris FC (Parc
  des Princes), 20h45 Le Havre–Le Mans, Brest–Troyes, Nice–Lens, Angers–Strasbourg;
  Sun 15h00 Lorient–Lille, 17h15 Rennes–Monaco, 20h45 Lyon–Marseille.
- **Star Academy tour 2027:** starts Mar 6, 2027 in Douai (ends Jun 13 Bordeaux, ~30 dates);
  Noémie and Isabella qualified after the Dec 5 prime (Noémie won the Top 3 battle on
  "Le monde est stone"; Isabella won the discipline challenge with "Carmen", 17.2/20);
  next prime Fri Dec 11 at 21h10 (not Saturday — Miss France is Sat Dec 12).
- **Senate revenue vote:** Sun Nov 29, 194–119 (32 abstentions), first part (recettes) of
  PLF 2027 adopted; deficit 5.1% of GDP vs 5% target.
- **Minute News poll average, Dec 7, 2026** (7 polls, fieldwork Nov 12–Dec 3): Le Pen 32.5%,
  Mélenchon 17.9%, Lisnard 13.1% (+3.1 in a week, 5th→3rd). Presidential first round
  Apr 18, 2027.
- **Intercontinental Cup:** Derby of the Americas Toluca–Palmeiras Wed Dec 9 (Palmeiras won
  2–1); Challenger Cup Sat Dec 12 vs Mamelodi Sundowns, Jassim Bin Hamad, 20h Qatar;
  final Wed Dec 16 vs PSG, Ahmad ben Ali.
- **Cinema:** Astérix: Le Royaume de Nubie Dec 2; Avengers: Doomsday + Dune: Troisième
  partie both Wed Dec 16, 2026 in France (two days before the US Dec 18).
- **Weekday/date pairs** verified with `date -d` (Europe/Paris): 2026-12-14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 25 Fri; Dec 5 Sat, 6 Sun, 7 Mon, 8 Tue, 9 Wed,
  11 Fri, 12 Sat, 13 Sun; Nov 26 Thu, Nov 29 Sun, Dec 2 Wed, Dec 3 Thu; 2027-01-04 Mon,
  2027-01-15 Fri, 2027-04-18 Sun, 2027-03-06 Sat, 2027-01-02/03 Sat/Sun.

## 6. Non-blocking observations (carried from fr-ja round 3, same core)

- Ifop sample 1,694 vs one secondary source 1,820.
- ONF "2055" climate precision not precisely re-verified.
- Old vitraux "à la Cité de l'architecture" not independently confirmed (Pierrefonds confirmed).
- P2 flu "environ un tiers" direction confirmed (child ER visits rising), exact figure not
  precisely re-verified.
- 2025 Fête des Lumières attendance "plus de deux millions" is consistent with reports but
  not precisely re-verified for the 2025 edition.
