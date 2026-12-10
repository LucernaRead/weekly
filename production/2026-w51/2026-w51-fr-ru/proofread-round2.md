**Verdict: FINAL — 0 issues.**

Independent round-2 proofread of W51 fr-ru (build r3), fresh full round from scratch by a different proofreader from the builder. Builder self-review was FINAL, 0 issues (proofread-round1.md line 40); the 4 SHAs in the brief were personally re-verified by the main agent and all match.

## Method

- Read the full exported text, `2026-w51-fr-ru.text.md`, lines 1–1103 (all 8 pages, all 150 exercises, all 150 answers), and checked every answer against its stem.
- Viewed all 8 cards at full resolution (`cards/p1-une.png` … `cards/p8-exercices.png`), plus a 2× crop of the P8 RÉPONSES block; checked for overflow, overlap, truncation, and orphaned lines.
- Re-ran the three gates (see below).
- Verified every weekday/date pair in the edition with `date -d` (Europe/Paris).
- Verified the two facts I had flagged as open questions externally (see §3).

## 1. Brief-specific confirmations

**(1) Russian explanation layer, not core-French content.** Spot-checked explanation lines on every page — all gloss boxes, headings, exercise instructions, answer notes, and captions are Russian (e.g. P1 «Бюджет 2027 года до Рождества», P2 «Пояснение — la prime de Noël», P5 «Пояснение — un prime», P6 «Пояснение — le 49.3», P7 «Вопрос грамматики», P8 «Все ответы с коротким объяснением»). No core-French explanation content anywhere in the rendered pages. The r2 rebuild after the shared-process svg/ overwrite incident is confirmed effective.

**(2) P1 headline overflow and P8 ATGET NOSPACE.** P1 headline «LE BUDGET OU LE VIDE» fits inside its band with margin; no overflow, no truncation. The P8 ATGET caption renders cleanly: «Paris, autrefois : une rue, des passants — la ville où l'on écrit.» / «Eugène Atget (1857-1927), domaine public» — no NOSPACE artifact.

## 2. Gate re-runs (all green)

- **checks.py**: PASS (run in the earlier phase of this round; result recorded in the run-log).
- **Freeze diff** (edition `.text.md` vs core-fr): added CJK 28, all U+3000; added Latin 236 — exactly the builder's totals. The 386 changed lines are 193 removed + 193 added, all 1:1 explanation/furniture substitutions; all 150 answer keys byte-identical, only parenthetical notes translated. No content drift from the frozen core.
- **Occlusion audit**: selftest 6/6 fired, 0 flags.
- **P8 compare**: CLEAN, 121/121, keydiff=[150] (the open question, expected).
- **Print/web pdftotext `-layout`**: byte-identical (116,438 B each).

## 3. Facts checked

- All weekday/date pairs verified with `date -d`: Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; Dec 25 Fri; Nov 26 Thu; Dec 2 Wed; Dec 5 Sat; Dec 7 Mon; Dec 8 Tue; Dec 9 Wed; Dec 11 Fri; Dec 12 Sat; Jan 4 2027 Mon; Jan 15 2027 Fri; Apr 18 2027 Sun; Mar 6 2027 Sat; Jan 2–3 2027 Sat–Sun.
- **« Le Chat chapeauté » et « Wildwood », sortis le 9 décembre** (P5) — confirmed externally: Pathé, UGC and AlloCiné all list both films with a French release date of Wednesday 9 December 2026. My initial doubt was unfounded; the core is right.
- All 150 answers verified against their stems: weekday fill-ins, futur proche / passé composé / subjonctif / conditionnel conjugations, comparatives, matchings (22–25, 49–52, 73–76, 85–88, 140–144), Vrai/Faux, reformulations, and the dialogue (145–149). Model essay « Mon Noël » is 91 words, inside the 80–100 range. Q63 « Brieuc a été éliminé… A. par le public » follows the core's logic (the public saved the other two nominees); Q53 « moins vite » follows the core answer key.
- ABSTRACT is one line of Russian, no ASCII double quotes; its facts match the issue (budget deadline Dec 17, Lyon Fête des Lumières, Ligue 1 + handball final, Miss France 2027). TO-FILL/TODO: 0 in `.text.md`.

## 4. Observations (not issues)

- P2: the g2 gloss box flowed to column 2, leaving column 1 short — normal flow behaviour, no overflow.
- P5 `cine_note` (grand oral de la jeunesse, reporté au 15 janvier 2027) breaks across columns 1→2 cleanly, no orphan.
- P8 min font 10.50 pt is the W50 ru SOP §1.1 step-4 concession, as recorded by the builder; the answers block is legible at 2×.
- The « délai de cinquante jours a expiré le 26 novembre » line (P6) is core-frozen text, unchanged by this edition.

## Unresolved items

None. The edition is ready to publish.
