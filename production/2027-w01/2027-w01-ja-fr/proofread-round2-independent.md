NOT FINAL — 7 TO-FILL bridges unfilled (by design, as core round 3) + 3 French explanation-layer defects below. No other findings in a full independent round.

# Independent proofread round 2 — 2027-w01 ja-fr (VOL.11), 2026-12-28

Scope: SOP + proofreader brief + trend-ja + w53-promises (ja: 仕事始め Mon Jan 4 lead, reader letter + best P8 『私の今年の漢字』 — both present, P7 letter box discloses non-arrival and defers to VOL.12, theme kept) + KIT + round1 read in full. Rendered product proofread complete: all visible text page by page (Japanese core + French layer against core), all 150 exercises re-derived against stems/text/chart, 8 cards viewed, facts re-searched fresh, weekdays via `date -d` Asia/Tokyo, mechanical gates re-run by me (scratch copy for rebuild; run.py/dump never run in edition dir).

## Findings

1. **TO-FILL ×7 unfilled** (P1 大発会 share movement; P3 二十歳のつどい scenes; P3 紅白 result; P4 春高バレー champions; P4 花園 champion; P4 大学ラグビー champion; P4 箱根駅伝 winner). Count 7 in text.md, print text and SVG blob; wording/positions match KIT list 1–7 exactly, nothing filled or invented. Publication requires post-event fill + fresh full re-proofread. This alone bars FINAL.
2. **P4 gloss truncated/incomplete French** — printed: `開幕 ouverture　準決勝 demi-fin.　連覇 suite　挑む viser　準々決勝 quart` (no terminal period). `demi-fin.` is a clipped abbreviation, `quart` alone does not say quart de finale, `suite` alone does not convey 連覇 (suite de titres). Core gloss: 开幕/半决赛/连冠/挑战/四分之一决赛。 Should read e.g. `準決勝 demi-finale　連覇 titres d'affilée　挑む viser (un titre)　準々決勝 quart de finale.`
3. **P2 gloss mistranslates 松の内** — printed `松の内 décorations du Nouvel An`; 松の内 is the period (until Jan 7 in Kantō, per the article itself), not the decorations. Core gloss: 松之内（正月装饰期）. Should read e.g. `période des décorations du Nouvel An`.
4. **Gloss terminal punctuation inconsistent** — P7 A2 gloss ends `初市 premier marché de l'année` and P7 B2 gloss ends `範囲 périmètre`, both without the full stop every other gloss (P1/P2/P3/P5/P6) carries. Minor, fix with 2–3.

## Verified clean

- **150/150 keys re-derived, zero wrong**: registry from scratch-copy rebuild (TOTAL 150; A2 48/B1 75/B2 27; pages 10/18/18/18/18/18/12/38; types as KIT), each key+French note checked against stem/article/chart (incl. 52+52=104, chart 7+2+1=10, names 8+2=10, 36–15, model text 154 chars in 150–200). Numbering 1–150 continuous, badges match registry levels, TOC/cross-refs/page lines correct, P7 golden phrases verbatim (PHRASE=1 ×8), VOL.11×10 / VOL.10×0.
- **French layer otherwise clean**: spelling/accents/agreement read in full (glosses, furniture, À vous boxes, error clinic, letter note, ABSTRACT single line no ASCII quotes); glossed words all occur in the Japanese text; no residual Chinese explanation (freeze diff added CJK = 9×U+3000 furniture spaces only, zero Han/kana added; Latin added 418 = French layer).
- **Dates/weekdays** `date -d` Asia/Tokyo: Jan 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun, 23 Sat, 24 Sun — all printed weekdays match.
- **Facts re-searched fresh**: JPX daihakkai Mon Jan 4 2027, Tokyo ceremony 8:40–9:00, authorized personnel only, live-streamed (jpx.co.jp release 2026-11-27); Coming of Age Day Jan 11 2027 (2nd Monday), cohort born 2006-04-02–2007-04-01, majority lowered to 18 on 2022-04-01; common test Jan 16–17 2027, first session 9:30, 情報I Jan 17 17:00–18:00, make-up Jan 23–24; 春高バレー 79th, Jan 4–10 Tokyo Gymnasium, 52+52=104, Jan 8 rest, semis Jan 9, finals Jan 10. All match print. Chart labelled 10-municipality sample, not national.
- **8 cards viewed**: no overflow/overlap/footer intrusion; photos match captions/credits (Tokyo Tower CC0 Syced P1, nishime CC0 Ocdp P2, Kiyomizu CC0 HAGAT hOMSZE P3, microphone CC0 Kelly Sikkema P8); CJK↔Latin junctions space-separated, no collapse; kinsoku line-start hits 0.
- **Mechanical gates re-run by me**: scratch-copy rebuild byte-identical 8/8 SVGs, zero FLOW OVERFLOW/HEAD/BOX TITLE/OPTION/MATCH warnings; occlusion_audit selftest OK, 0 flags, NEW vs core 0; boxtitle_check 35 titles/485 body lines, 0 DEFECT; spill_sweep 0 SPILL (128 OBSERVE); p8.py compare CLEAN 150/150 both sides, keydiff [137–140] translation keys only; freeze diff --strict-cjk fails only on 9×U+3000 (see above); pdftotext print=web byte-identical 53,619 B each, 8 pages both; pdffonts print+web JP faces + Newsreader + UnifrakturMaguntia only, **no SC face**.
- **Four SHA recomputed, match dispatch/KIT**: text `c612a6bb…e2142` 39,408 B; print `afbf5d6d…3137` 746,414 B; web `69cd1344…6cf4` 1,375,446 B; ABSTRACT `3d0465a3…76cc` 460 B.

No files changed except this report; nothing published, no git. Scratch: `hidden_files/w01/scratch-proof-ja-fr-r2/` (edition copy, reg.tsv, gate logs).
