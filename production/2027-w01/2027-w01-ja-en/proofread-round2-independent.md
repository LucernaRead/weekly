FINAL — 2027-w01 ja-en (VOL.11), independent proofread round 2: zero findings (7 by-design TO-FILL bridges excepted per dispatch; fill + re-proofread before publication).

## Scope read
SOP (`weekly-direct/SOP.md`) and proofreader brief in full; WEEKLY-KIT.md, proofread-round1.md, SYNC-LOG.md, ABSTRACT.txt, trend-ja.md, assets/CREDITS.md; full visible text (`.text.md`, 1,089 lines) page by page; all 8 cards viewed full-size; all 150 keys/notes re-checked against articles, chart and registry.

## Text / explanation layer
- Japanese core unchanged: freeze diff vs core-ja `--strict-cjk` added CJK 0 (added Latin 395 = English layer); core text SHA matches dispatch (below).
- English layer fully English, native and accurate; every gloss headword occurs in the Japanese text; no Chinese furniture/explanation residue (footer, page line, `Note —`, P8 `— Page N —` all English). No spelling, truncation, repeated-word or punctuation defects found. CJK↔Latin spacing clean on cards (D2).
- Golden phrases: 8, each verbatim from this issue (`ja-core-checks.py`: PHRASE=1 each, kinsoku [], VOL.11=10, VOL.10=0), English renderings and page refs (1,2,3,4,5,6,7,2) correct.
- ABSTRACT: single English line, no ASCII double quotes, facts (4 Jan shigoto-hajime/Daihakai, nanakusa-gayu, Tōka Ebisu, twenty-year-old ceremonies, Spring High volleyball, Hanazono final, week before Common Test, adult at 18/celebrated at 20, A2–B2, 150 exercises) all match the issue.

## Answers / numbers
- Numbering 1–150 continuous; per page 10/18/18/18/18/18/12/38; levels A2 48 / B1 75 / B2 27, badges match registry.
- All 150 keys re-derived and correct, incl. match sets P2 c/d/b/a, P3 c/d/a/b, P8 c/d/a/b; chart 7+2+1=10, names 8+2=10, volleyball 52+52=104; writing model 154 characters (prompt 150–200), recount exact.
- Translation keys 137–140 in English, correct renderings (W53 precedent per dispatch); p8 keydiff exactly [137,138,139,140].

## Facts / dates / promises
- Dates/weekdays re-verified `date -d` Asia/Tokyo: Jan 4 Mon – Jan 10 Sun, Jan 11 Mon, Jan 16 Sat, Jan 17 Sun, Jan 23 Sat, Jan 24 Sun — all as printed. Facts agree with trend-ja.md (Daihakai 08:40–09:00, first market Jan 5, Shōkan, nanakusa list, Tōka Ebisu Jan 9–11, ceremony cohort 2006-04-02–2007-04-01, Kyoto 2×4,000, Spring High 79th/104 teams/rest Jan 8, Hanazono 106th/51/final Jan 7 14:00, Tōin three in a row, 36–15, soccer 105th/48/final Jan 11 14:05, Common Test Jan 16–17, Informatics day 2 17:00–18:00, make-up Jan 23–24, adult age 18 from 2022-04-01, 10-municipality sample labelled as sample). No invented facts in English layer.
- Promises: Kōhaku and Hakone results carried as TO-FILL bridges (not invented); reader letter / best writing honestly disclosed as not arrived, deferred to VOL.12 with theme kept; VOL.12 preview dates correct.
- TO-FILL = 7, exactly the KIT list (P1 Daihakai share movement; P3 ceremony scenes; P3 Kōhaku; P4 Spring High, Hanazono, university rugby, Hakone winners), Japanese bridges unchanged.

## Pages / images
All 8 cards viewed: no overflow, overlap, footer intrusion, struck text or caption/image mismatch. Four CC0 photos (Tokyo Tower/Syced 2024 P1, osechi/Ocdp P2, Kiyomizu/HAGAT hOMSZE P3, microphone/Kelly Sikkema P8) match captions and credits; chart bars proportional to 7/2/1 with sample-scope caption.

## Mechanical gates (re-run by me; logs in hidden_files/w01/scratch-proof-ja-en-r2/)
- occlusion_audit (with --core): selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT (35 titles, 481 body lines).
- spill_sweep: 0 SPILL (122 OBSERVE).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff [137,138,139,140] only.
- freeze.py diff --strict-cjk: added CJK 0, added Latin 395.
- pdftotext print = web byte-identical, 52,175 B each (>0); 8 pages both, 1462.5×2025 pt.
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader + UnifrakturMaguntia (no SC); web Lucerna-prefixed JP + Newsreader likewise. No wrong-glyph face.

## Four SHA (recomputed, all match dispatch and KIT)
- text `74bbdd7503235b22e85c258993ccee42de6599bc368506945ed06e0db7abec16` (39,138 B)
- print `0fe8e1ef6449bb5cfdd116910228a3428a9868c7882f63d175c93959c0460134` (741,300 B)
- web `44a349238c94079a50411101be58290d041dca74fd9069821324ec76752632c2` (1,369,318 B)
- ABSTRACT `6dd00e6dd44e4aee03ef7ca688d795cbd547a604f9e31e0e4e45f8815d9a2555` (359 B)
- core-ja text `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804` verified.

No files changed except this report; no publish, no git.
