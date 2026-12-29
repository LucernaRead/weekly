FINAL — zero findings in a full independent round; the 7 TO-FILL bridges remain unfilled by design (per dispatch, they do not bar FINAL; fill sweep + re-proofread still required before publication).

# Independent proofread round 3 — 2027-w01 ja-fr (VOL.11), 2026-12-28

Scope: SOP + proofreader brief + KIT + round2 report + FIX-LOG read in full. Rendered product proofread complete: all visible text page by page (Japanese core + French layer against core), all 150 exercises re-derived against stems/text/chart, 8 cards viewed, facts re-searched fresh, weekdays via `date -d` Asia/Tokyo, mechanical gates re-run by me (scratch copy for rebuild; run.py/dump_reg never run in edition dir).

## Round-2 fixes verified (3/3)

1. P4 gloss now reads `開幕 ouverture　準決勝 demi-finale　連覇 titres d’affilée　挑む viser un titre　準々決勝 quart de finale.` in text.md, print text and on the P4 card (3 lines, inside its box, column flow ends y=1437/1440, no overflow). Old clipped forms (`demi-fin.`, bare `suite`/`quart`) absent.
2. P2 gloss now reads `松の内 période des décorations du Nouvel An` (period sense, matching the article) in text.md/print/card. Old `松の内 décorations…` absent.
3. P7 terminal periods present: A2 `初市 premier marché de l’année.` and B2 `範囲 périmètre.` in text.md/print/card, consistent with all other glosses.

## Verified clean

- **150/150 keys re-derived, zero wrong**: registry from scratch-copy rebuild (TOTAL 150; A2 48/B1 75/B2 27; pages 10/18/18/18/18/18/12/38; types Compléter 50/Choix multiple 51/Associer 12/Former une phrase 8/Vrai ou faux ? 11/Texte à trous 13/Traduire 4/Rédaction 1; model 154 chars in 150–200), each key + French note checked against stem/article/chart (incl. 52+52=104, chart 7+2+1=10, names 8+2=10, 36–15). Numbering 1–150 continuous, badges match registry levels, TOC/cross-refs/page lines correct, P7 golden phrases verbatim (PHRASE=1 ×8), VOL.11×10 / VOL.10×0.
- **French layer otherwise clean**: spelling/accents/agreement read in full (glosses, furniture, À vous boxes, error clinic, letter note, ABSTRACT single line, no ASCII quotes); glossed words all occur in the Japanese text; no residual Chinese explanation (freeze diff added CJK = 8×U+3000 furniture spaces only, zero Han/kana added; Latin added 418 = French layer).
- **Dates/weekdays** `date -d` Asia/Tokyo: Dec 31 Thu; Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 16 Sat, 17 Sun, 23 Sat, 24 Sun — all printed weekdays match.
- **Facts re-searched fresh**: JPX daihakkai Mon Jan 4 2027, Tokyo ceremony 8:40–9:00, authorized personnel only, live-streamed (jpx.co.jp release 2026-11-27); Coming of Age Day Jan 11 2027 (2nd Monday), cohort born 2006-04-02–2007-04-01, majority lowered to 18 on 2022-04-01; common test Jan 16–17 2027, first session 9:30, 情報I Jan 17 17:00–18:00, make-up Jan 23–24; 春高バレー 79th, Jan 4–10 Tokyo Gymnasium, 52+52=104, Jan 8 rest, semis Jan 9, finals Jan 10. All match print. Chart labelled 10-municipality sample, not national. P7 letter box discloses non-arrival and defers to VOL.12, theme 『私の今年の漢字』 kept.
- **TO-FILL ×7** (P1 大発会 share movement; P3 二十歳のつどい scenes; P3 紅白 result; P4 春高バレー champions; P4 花園 champion; P4 大学ラグビー champion; P4 箱根駅伝 winner): count 7 in text.md, print text and SVG; wording/positions match KIT list 1–7 exactly, nothing filled or invented.
- **8 cards viewed**: no overflow/overlap/footer intrusion; photos match captions/credits (Tokyo Tower CC0 Syced P1, nishime CC0 Ocdp P2, Kiyomizu CC0 HAGAT hOMSZE P3, microphone CC0 Kelly Sikkema P8); CJK↔Latin junctions space-separated, no collapse; kinsoku line-start hits 0.
- **Mechanical gates re-run by me**: scratch-copy rebuild byte-identical 8/8 SVGs, zero FLOW OVERFLOW/HEAD/BOX TITLE/OPTION/MATCH warnings; occlusion_audit selftest OK, 0 flags, NEW vs core 0; boxtitle_check 35 titles/484 body lines, 0 DEFECT; spill_sweep 0 SPILL (125 OBSERVE); p8.py compare CLEAN 150/150 both sides, keydiff [137–140] translation keys only; freeze diff --strict-cjk fails only on 8×U+3000 (see above); pdftotext print=web byte-identical 53,663 B each, 8 pages both; pdffonts print+web JP faces + Newsreader + UnifrakturMaguntia only, no SC face.
- **Four SHA recomputed, match dispatch/KIT**: text `dc961788da30dc95a57ef476f23c678af3b1b7f0dd29160f568c72498fe146f9` 39,459 B; print `995704de21e89466f1ef412cd8c31f0907a17064bec895f9fdcfa8bdf4bb6480` 746,507 B; web `484ff076be06d21104d4becb5e8ff38a0205a04260d9f03961788f60280acc95` 1,375,550 B; ABSTRACT `3d0465a3da9ff3687e41a81cb162b8b7571a4e734231678b8ed1f5adf84076cc` 460 B. Core-ja text `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804` re-verified.

No files changed except this report; nothing published, no git. Scratch: `hidden_files/w01/scratch-proof-ja-fr-r3/` (edition copy, reg log, gate logs).
