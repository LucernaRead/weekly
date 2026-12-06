# Proofread Round 2 — 2026-w50-en-de (target EN, reader DE)

- Proofreader: independent, round 2 (full proofread, SOP §8)
- Date: 2026-12-02
- Artifacts checked (SHA verified against the brief before any reading):
  - print `The-Lucerna-VOL7-en-de.pdf` — 16,978,477 B, 8 pages, SHA256 `ebc3f30f5992b1e10a92e6678afffaa2919992f5a00fff451b33edf95a690b99`
  - web `The-Lucerna-VOL7-en-de.web.pdf` — 1,747,561 B, 8 pages, SHA256 `212f61dbfea342db46a79cf523c28d0118e262bd5dd7ed1eeeb960843761b50a`
  - `2026-w50-en-de.text.md` — 54,050 B, 1,333 lines, SHA256 `378fd84909ee1409f6f3034a6433209d8eeb17aeeb049ef6c16bea9aa03400bc`
- Core reference: `production/2026-w50/core-en/` (print SHA `d7ae494e…`, 16,972,595 B)
- Method: 150 exercises re-derived stem-by-stem; all dates re-checked with `date -d` (Europe/London); facts freshly re-verified against public sources in this round (see below); all 8 cards viewed; `.text.md` vs PDF text layer checked; mechanical gates re-run independently with the repo venv in a fresh scratch dir. No edition files modified; no render lock taken; `content*.py` never imported.

## Verdict: 定稿 (READY)

Round 1 blocking defect F1 is fixed and verified at all four layers (source / SVG / print PDF / `.text.md`). This full round found **0 problems**. Per repo `AGENTS.md`, a full independent proofread round with zero findings is the sign-off condition — met.

## Fix verification (round1 F1)

- Old string `keine genauen Suchzahlen`: **0 occurrences** in `content12.py`, all 8 SVGs, the print-PDF text layer, and `.text.md` (grep 0 everywhere).
- New string `Relative Beliebtheit, keine genauen Zahlen.` present in `content12.py:85`, `svg/p1-front.svg`, `.text.md:91`, and the print-PDF text layer (1 occurrence).
- `boxtitle_check.py` (independently re-run): **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 203 body lines). The fixed line now reads as an inside-box ABOVE −36.00px in the spill sweep (was +16.5px over the box edge in round 1).
- Visually confirmed on the P1 card: the line sits inside the SEARCHES cream box.

## Gates (independently re-run, logs in `scratch-en-de-round2/`)

| Gate | Result |
|---|---|
| freeze repro (edition determinism, `run.py` in scratch copy) | **8/8 MATCH**, rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze diff core → edition | CJK +20 (all U+3000 full-width space), Latin +292 — matches KIT |
| p8 extract | noted set **74/150** |
| p8 compare vs core | **CLEAN**, missing=[] extra=0 keydiff=[150] (Q150 key translated, expected) |
| occlusion audit | **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent) |
| boxtitle_check | **0 DEFECT** (see above) |
| spill_sweep | 1 SPILL, 152 OBSERVE — the SPILL is the known core-inherited P1 `Palace. (p. 5)` BELOW +10.40px; re-run on core-en the same day: identical box, line, +10.40px (34 boxes, 148 candidates, 1 SPILL). Not a finding (see Known items) |
| print vs web text layer | pdftotext byte-identical, **48,600 B** each; layout mode also identical (103,381 B); PyMuPDF per-page tokens 878/948/1066/892/984/1096/971/1839, posdiff=0 msdiff=0 on all 8 pages |
| P8 min font (PyMuPDF, p. 8) | **11.25 pt** overall and answer-zone (target 11.25, floor 9.75), 134 spans, median 11.25pt |
| P8 model text | **97 words** (target 80–100) |
| Answers registry | 1–150 continuous in the Answers section; levels A2 59 / B1 67 / B2 24 (matches KIT); all 150 answer keys present in the print-PDF text layer |
| `.text.md` vs PDF text | all 150 registry keys found in the print text layer; all 8 golden sentences verbatim in the PDF (whitespace-normalised check; default-mode pdftotext interleaves the two P1 columns, which is an extraction artefact, not a content difference) |
| Dates (`date -d`, Europe/London) | all weekdays match: 2026-12-07 Mon, 12-13 Sun, 12-12 Sat, 12-06 Sun, 12-18 Fri, 12-21 Mon, 12-23 Wed, 12-25 Fri, 12-24 Thu, 11-24 Tue, 11-25 Wed, 11-27 Fri, 11-28 Sat, 11-29 Sun, 11-30 Mon, 11-23 Mon, 11-21 Sat, 2027-01-04 Mon, 01-05 Tue, 01-06 Wed, 01-03 Sun, 12-11 Fri, 12-14 Mon, 11-06 Fri, 12-01 Tue, 11-16 Mon, 12-05 Sat, 2027-01-01 Fri |
| Visual check (8 cards) | P1–P8 clean, no overflow/overlap/footer intrusion; only the known P1 IN BRIEF spill (see Known items) |
| TO-FILL T1–T4 | 4/4 present verbatim in `.text.md` and on the pages (and 4/4 in the print-PDF text layer) |
| German explanation layer | no English residue: `Note:` 0, `Page N of 8` 0, `English Weekly` 0 in `.text.md`; footers `Seite N von 8` on all 8 SVGs and 8× in the PDF text layer; section instructions, glosses, all 150 P8 answer notes, Readers' Corner + example-letter disclosure all German. Remaining English is quoted terms being glossed, the English answer text itself, or frozen core content (SAY IT strips, P7 word-example sentences) — as designed |
| ABSTRACT.txt | German, single line, no ASCII double quotes, 322 B |

## Content verification (summary)

- **150 exercises re-derived stem-by-stem**: all keys consistent, including matching-letter sets (P2 24–27, P3 38–41, P4 56–59, P5 74–77, P8 141–144 — each verified against the printed a–d definition order on the cards), arithmetic (700,000/7 = 100,000/day; practice bill 80+63 = 143/mo → £1,716/yr; +26% ≈ £37/mo → £180/mo; Ofgem 2,166−1,723 = 443, 443/1,723 ≈ 26%; Zootropolis 6/3.6 = +67%), P7 drills word bank (vote/charts/starts/shortlist/was/would/whether/streams, each used exactly once, Q100–107), error clinic Q108–111, cloze Q112–119, dialogue Q145–149, writing Q150.
- **Facts freshly verified 2026-12-02 against public sources** (no discrepancies): SPOTY (Sun Dec 13, 17:45 GMT, Salford, BBC One/iPlayer; shortlist Mon Dec 7; 5 of 9 awards public vote; new Men's Footballer of the Year, 5 nominees incl. Kane/Bellingham/Mbappé/Rodri/Yamal; voting closed Fri Nov 27, 9 a.m.; Kane Ballon d'Or); Nations Championship final (France 40–34 South Africa, Sun Nov 29, Twickenham, 20–3 HT) and all six finals-weekend results (Italy 23–21 Fiji, Ireland 38–14 Australia, Wales 40–10 Japan, England 8–26 New Zealand, Argentina 34–26 Scotland); WWC 2035 (confirmed Mon Nov 23, acclamation, sole bid, "All Together", 48 teams, 104 matches, 19 proposed stadiums / up to 22 in 16 cities, FIFA 4.3/5); Ofgem (+26% cap from 1 Jan 2027, £1,723 → £2,166, +£443, ~20m households, £100 payment bands A–D England, £2.6bn cost, median winter rise £274); curriculum (unveiled Mon Nov 30, daily reading-for-pleasure primary, Year 8 statutory check, halve gap by 2035, 80% target from 75% in 2026, 81% vs 63%, compulsory citizenship, oracy assessment, vocational GCSEs incl. robotics/AI/agriculture from Sep 2029, National Year of Reading → permanent movement +£650,000, reading enjoyment up 2026 first time in five years); Poundland (administration Wed Nov 25, AlixPartners, ~600 shops UK+Ireland, >10,000 jobs at risk, shops open); trains (new timetable Sun Dec 13, 700,000+ extra seats/week on 2,000+ services, Southeastern 1,100, Northern ~70 mostly Sundays 16,000+ seats, Chiltern ~60,000 seats/week); Royal Mail last posting dates (2nd Class Fri Dec 18; Tracked 48 Sat Dec 19; 1st Class/Tracked 24 Mon Dec 21; Special Delivery Wed Dec 23; no collections/deliveries Dec 25–28); schools (most England/Wales break up Fri Dec 18, back Mon Jan 4 2027; NI Dec 21–Jan 1; Scotland back Jan 5/6); Strictly (semi-final Sat Dec 12; Musicals Week ends Sun Dec 6; Blackpool Sat Nov 21, Cach Mercer & Maddie Ingoldsby Jive 39/40 shared top with two other couples; Lacey Turner favourite, Tabby Stoecker second; hosts Willis/Widdicombe/Radebe; final Sat Dec 19); I'm a Celebrity s26 (started Mon Nov 16; final listed Mon Dec 7 9 p.m. ITV1, ITV unconfirmed; first public vote-off Mon Nov 30); Christmas No. 1 (75th; chart week Dec 18–24 11:59 p.m.; revealed Christmas Day Fri Dec 25 on BBC Radio 1, 1–3 p.m.; first Christmas Day reveal since 2020; Rodrigo "take me home (4 christmas)" released Fri Nov 6, debuted No. 8, 13th UK Top 10; Wham! No. 1 2023+2024, bookmakers' favourite; Kylie "XMAS" won 2025); Bake Off s17 (Moyin Odeniran, 22, Loughton, won Tue Nov 24, beat Tom Whittaker and Mo Mahir; citrus cake, nine crème brûlée doughnuts, British-landscapes showstopper; first in political economy at King's College London); cinema (Wicked: For Good £7.7m second weekend Nov 28–30, £32.1m total, opened Nov 21; Zootropolis 2 £6m from 618 cinemas, +67% on £3.6m 2016 opening, $497.2m global in three days, biggest animated opening); darts (Dec 11–Jan 3, Great Hall first time, 128 players, £5m/£1m, Littler defending champion 7–3 vs van Gerwen 2025, 7–1 vs van Veen 2026, draw Mon Nov 30); John Lewis advert "Gloria and Pickles" (launched Nov 3, Sam Fender cover of "You Can't Always Get What You Want").
- **Golden sentences**: all 8 verified verbatim against the articles (P1, P2, P3×2, P4, P5, P6×2).
- **Cross-references**: IN THIS ISSUE page refs, IN BRIEF (p. 4)/(p. 5), "Page 5 has the dancers/darts", "page 1 has the votes", P3 COMING SOON dates, P4 MATCHWEEK 15 box vs article, P6 chart vs article, P7 NEXT WEEK / Readers' Corner — no pointer errors.
- **85th-minute check (sceptical re-verification)**: the detailed minute-by-minute timeline puts Attissogbe's winning try at 84 mins with Ramos's conversion at 85; however the BBC, Reuters and several other outlets report it as an "85th-minute try", so the paper's wording matches the mainstream reporting convention. Not a finding.
- **P8 Q82 £1,716 distractor is by design** (practice-bill arithmetic), as in core.

## Known adjudicated items (not findings, not re-litigated)

- TO-FILL T1–T4 kept verbatim (fill-in round is separate; en core was finalized before fill-in).
- P1 IN BRIEF spill `Palace. (p. 5)` BELOW +10.40px: core-en inherited, verified byte-identical in core-en this round. Fix belongs to the core fill-in round.
- Q126 double correct answer (Ofgem cap £1,723→£2,166, +26% = +£443; options A 26% and B £443 both true): core-en inherited.
- Q149 `See you tomorrow!` — `tomorrow`/`soon` both fit (soft ambiguity, recorded in core KIT).
- Q86 answer note `(benachteiligte Schüler: 63 % im Standard)` — `im Standard` is terse German (round 1 observation O1, non-blocking wording nit, carried over unchanged; not a defect on its own).
- KIT count note (not an edition defect): round 1 noted a KIT "85th ×6" count; the current KIT contains no `85th` mention, and the actual count is **5** in both `.text.md` and the PDF text layer. The edition is internally consistent.

## Scratch / evidence

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-de-round2/`
— `boxtitle.log`, `2026-w50-en-de.json` (boxtitle), `spill.log`, `spill-core.log`, `2026-w50-en-de.json` (spill), `core-en.json` (spill), `occlusion.log`, `occlusion-de.json`, `p8-extract.log`, `p8-extract-de.json`, `p8-compare.log`, `p8-compare-de.json`, `freeze-diff.log`, `freeze-diff-de.json`, `freeze-repro.log`, `print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt` (repro copy removed after the 8/8 match).
