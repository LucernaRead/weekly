# Builder self-proofread round 1 — 2026-w52-ko-fr (NOT FINAL)

Date: 2026-12-14. Scope: full read of the 1,135-line text export, all
253 translation-map entries audited, all 150 answer keys/notes checked
against stems/prose/chart, all 8 cards viewed individually (P7/P8
re-viewed after fix rebuild), dates verified with `date -d`, mechanical
gates run personally. Resumed build: inherited translation was audited
before being trusted, not assumed. This is the builder's self-check
only; an independent proofreading round is still required before FINAL.

## Findings and fixes (inherited build → final build)

1. **boxtitle DEFECT, P7.** 「이번 주의 틀　Structure de la semaine」
   overflowed its box by +2.0px right (core −22.0px). First fix
   「Structure hebdomadaire」 was wider (+14.0px); final 「La structure」
   → 0 DEFECT / 0 OBSERVE / 0 marginal.
2. **Split French word, P7 B2 gloss.** 「-이래 depuis …」 wrapped as
   「depui / s…」. Gloss reworded: 「처음으로 pour la 1re fois ·
   -이래 depuis · 오래간만 ça fait longtemps.」 — wraps cleanly.
3. **Mistranslated answer notes 89/95/127.** 「Taux suspect : 54,1
   pour 1 000」 for 의사환자 분율 (suspected-case rate) reads as a
   dubious rate; changed to 「Cas suspects : 54,1 pour 1 000」.
4. **44팀 rendered 「44 artistes」** (notes 2/8/34/73/122/147 +
   ABSTRACT): 팀 are groups/acts, not 44 individuals. Changed to
   「44 groupes」 everywhere.
5. **Note 63 wording.** 「décembre doux, fermé par moments」 →
   「décembre doux, fermeture temporaire」 (임시 휴장); fits one line.
After the fixes: full rebuild (TOTAL 150, zero warnings), text
re-export, re-render under lock, web PDF built, both PDFs compressed,
all gates re-run green (see WEEKLY-KIT.md).

## Checks with no findings

- French layer: glosses match headwords present on the same page
  (check_core gloss fails 0); instructions, furniture, disclosures,
  「Et vous ?」 prompts read naturally; Korean examples inside French
  notes keep Hangul original form (사흘 연휴, 동안, ~는 게 좋아요,
  은/을, 아이데일, 천천히 강렬하게, 기프트) with no mistranslation
  against the Korean stems; no Chinese remains on any reader surface
  (Han ideographs 0 in text.md and print text, 0 U+FFFD).
- Answers: all 150 notes agree with stems/prose/chart, incl. match
  sets 25–28 / 43–46 / 61–64 / 141–144, Q76 = 6 (episode 7 on
  Dec 26), Q87 1,738−441 = 1,297, Q88 68.4%, Q97–100 true/false,
  past-tense rewrites 57–60, word order 79–82 / 133–136, translations
  137–140, model 158 chars in stated 150–200. P8 note-set equals core
  (150 = 150, p8 compare CLEAN; keydiff only 137–139 French keys).
- Dates/weekdays: Dec 21 Mon – Dec 27 Sun; Dongji Tue Dec 22; Eve Thu
  Dec 24; Christmas Fri Dec 25; awards Sat Dec 26; legs Dec 9 Wed /
  Dec 12 Sat; flu release Dec 11 Fri; rink Dec 18 Fri — all verified
  with `date -d` and check_core date table.
- TO-FILL: exactly 7 markers, same positions/wording as core, clean in
  flow on cards p3/p4/p5/p6; no unconfirmed fact asserted in French
  layer (reported/expected wording preserved).
- Layout: 8 cards viewed; no overflow/overlap/truncation/footer
  intrusion; masthead pairing badge and footer pairing present;
  fonts KR + Newsreader only (pdffonts), no SC glyphs, no tofu.
- check_gloss 11 misses are false positives: 8 exercise instruction
  strings parsed as glosses + hyphen headwords -부터/-까지/-이래,
  which occur attached in prose (same class as core).

## Verdict

Self-proofread complete, findings above fixed and re-verified.
**Not FINAL** — independent proofread round required.
