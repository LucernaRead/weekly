# Proofread Round 3 — 2026-w50-en-de (target EN, reader DE)

- Proofreader: independent, round 3 (full proofread, SOP §8)
- Date: 2026-12-02
- Artifacts checked (SHA verified before any reading; identical to round 2 / KIT — no file changed since round 2):
  - print `The-Lucerna-VOL7-en-de.pdf` — 16,978,477 B, 8 pages, SHA256 `ebc3f30f5992b1e10a92e6678afffaa2919992f5a00fff451b33edf95a690b99`
  - web `The-Lucerna-VOL7-en-de.web.pdf` — 1,747,561 B, 8 pages, SHA256 `212f61dbfea342db46a79cf523c28d0118e262bd5dd7ed1eeeb960843761b50a`
  - `2026-w50-en-de.text.md` — 54,050 B, 1,333 lines, SHA256 `378fd84909ee1409f6f3034a6433209d8eeb17aeeb049ef6c16bea9aa03400bc`
- Core reference: `production/2026-w50/core-en/` (print SHA `d7ae494e…`, 16,972,595 B)
- Method: 150 exercises re-derived stem-by-stem; all dates re-checked with `date -d` (Europe/London); key facts freshly re-verified against public sources in this round (see below); all 8 cards viewed; `.text.md` read end-to-end (1,333 lines); matching sets re-verified against the printed a–d definition order in the SVGs; mechanical gates re-run independently with the repo venv in a fresh scratch dir. No edition files modified; no render, no render lock taken; `content*.py` never imported.

## Verdict: 定稿 (READY)

Round 1 blocking defect F1 is fixed and verified at all five layers (source / SVG / print PDF / web PDF / `.text.md`). This full round found **0 problems**. Per repo `AGENTS.md`, a full independent proofread round with zero findings is the sign-off condition — met.

## Fix verification — core-en fix1–fix5 + fanout fix, all five layers

Each item checked in `content*.py` (source), `svg/*.svg`, print-PDF text layer, web-PDF text layer, and `.text.md`. Three items needed a normalised check because pdftotext default mode interleaves the two columns (extraction artefact, not a content difference); all three were confirmed present in the raw per-page PDF text (PyMuPDF) and in the SVG:
`Ireland beat Australia 38–14` (P4), `The last darts are the checkout — the darts that win the game.` (P5), `In Northern Ireland, the Christmas holiday runs from Monday, December 21, to Friday, January 1.` (P2).

| Fix | Item | src | SVG | print | web | .text.md |
|---|---|---|---|---|---|---|
| core fix1 F1 | six finals-weekend games named with scores (Italy 23–21 Fiji, Ireland 38–14 Australia, Wales 40–10 Japan, England 8–26 NZ, Argentina 34–26 Scotland, France 40–34 SA) | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 F2 | Rodrigo single "November 6" (Official Charts UK date; source in core KIT) | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 F3 | P7 example "Moyin has won Bake Off." | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 F4 | P5 sidebar "The last darts are the checkout — the darts that win the game." | ✓ | ✓ | ✓* | ✓* | ✓ |
| core fix1 F5 | P8 dialogue price "£2.50" absent (0 occurrences, all layers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 O1 | Matchweek sidebar 4th line "Also: Fulham–Brentford, Ipswich–Newcastle, Arsenal–Bournemouth, Brighton–Everton." | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 O2 | SPEAK UP "three sentences to learn." | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix1 O3 | "will be filled in before printing" (not "are filled in") | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix2 F1 | Zootropolis 2 UK opening "Saturday, November 28" (P5); Q123 option B "Sat, Nov 28", key B; P7 "The film opens on Saturday." | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix2 F2 | "Page 5 has the camp." / "camp" absent (0 occurrences, all layers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix2 F3 | Q37 stem/key "is" (note "be → is") | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix2 F4 | "by Friday = not later than Friday" | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix2 F5 | "France led 20–3" once in P4 article (golden sentence) + once in P7 golden list; no duplicated standalone sentence | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix3 | "In Northern Ireland, the Christmas holiday runs from Monday, December 21, to Friday, January 1." | ✓ | ✓ | ✓* | ✓* | ✓ |
| core fix4 F1 | Q34 stem cue "(open)", key "opens" | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix4 F2 | "85th" ×5 occurrences, "86th" ×0 (all layers; en-de has 5 vs core 6 because the P8 note 47 is German "85. Minute") | ✓ | ✓ | ✓ | ✓ | ✓ |
| core fix5 | SEARCHES subtitle "What the world is searching for" (core) / German "Wonach die Welt sucht" (en-de) | ✓ | ✓ | ✓ | ✓ | ✓ |
| fanout fix | P6 German shortening (P6-main flow end 2501/2560 per KIT); Q99 "Reading enjoyment ___ in 2026 …" fully in place above the footer on the P6 card | ✓ | ✓ | ✓ | ✓ | ✓ |
| fanout fix1 | P1 SEARCHES gloss "Relative Beliebtheit, keine genauen Zahlen."; old "keine genauen Suchzahlen" 0 occurrences, all layers | ✓ | ✓ | ✓ | ✓ | ✓ |

\* confirmed in raw per-page PDF text; default-mode pdftotext interleaves the two columns so the sentence does not appear as one contiguous string there.

## Gates (independently re-run, logs in `scratch-en-de-round3b/`)

| Gate | Result |
|---|---|
| p8 extract | noted set **74/150** (identical set to core and to round 2) |
| p8 compare vs core | **CLEAN**, missing=[] extra=0 keydiff=[150] (Q150 key translated, expected) |
| freeze diff core → edition | CJK +20 (all U+3000 full-width space), Latin +292 — identical to KIT/round 2, per page p1 +21 / p2 +31 / p3 +26 / p4 +28 / p5 +26 / p6 +24 / p7 +57 / p8 +79 |
| occlusion audit | **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent) |
| boxtitle_check | **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 203 body lines) |
| spill_sweep | 1 SPILL, 152 OBSERVE — the SPILL is the known core-inherited P1 `Palace. (p. 5)` BELOW +10.40px; re-run on core-en the same day: identical box, line, +10.40px (34 boxes, 148 candidates, 1 SPILL). Not a finding (see Known items). The fixed SEARCHES gloss now reads ABOVE −36.00px (inside its box) |
| print vs web text layer | pdftotext byte-identical, **48,600 B** each (`cmp` clean); layout mode 103,381 B |
| P8 min font (PyMuPDF, p. 8) | **11.25 pt** overall and answer-zone (target 11.25, floor 9.75), 287 spans; whole-document minimum also 11.25pt |
| P8 model text | **99 words** (target 80–100) — see Observation O1: KIT says 97, actual count is 99 in both core and edition |
| Answers registry | 1–150 continuous in the Answers section; levels A2 59 / B1 67 / B2 24 (matches KIT); all 150 answer keys present in the print-PDF text layer |
| `.text.md` vs PDF text | all 150 registry keys found in the print text layer; all 8 golden sentences verbatim (counts 2, 2, 2, 2, 2, 2, 3, 2 — No.7 ×3, as in core) |
| Dates (`date -d`, Europe/London) | all weekdays match: 2026-12-07 Mon, 12-13 Sun, 12-12 Sat, 12-06 Sun, 12-18 Fri, 12-21 Mon, 12-23 Wed, 12-25 Fri, 12-24 Thu, 11-24 Tue, 11-25 Wed, 11-27 Fri, 11-28 Sat, 11-29 Sun, 11-30 Mon, 11-23 Mon, 11-21 Sat, 2027-01-04 Mon, 01-05 Tue, 01-06 Wed, 01-03 Sun, 12-11 Fri, 12-14 Mon, 11-06 Fri, 12-01 Tue, 11-16 Mon, 12-05 Sat, 12-19 Sat (P7 NEXT WEEK Strictly final), 12-20 Sun |
| Visual check (8 cards) | P1–P8 clean, no overflow/overlap/footer intrusion; only the known P1 IN BRIEF spill (see Known items) |
| TO-FILL T1–T4 | 4/4 present verbatim in source, SVG, print, web, and `.text.md` (see Known items) |
| German explanation layer | no English residue: `Note:` 0, `Page N of 8` 0, `English Weekly` 0, `TODO`/`FIXME` 0 in all layers; footers `Seite N von 8` on all 8 SVGs and 8× in the PDF text layer; section instructions, glosses, all 150 P8 answer notes, Readers' Corner + example-letter disclosure all German. Remaining English is quoted terms being glossed, the English answer text itself, or frozen core content (SAY IT strips, P7 word-example sentences) — as designed |
| ABSTRACT.txt | German, single line, no ASCII double quotes, 322 B |
| §1.1 palette | SVG fill set identical to core-en (no fanout-introduced deviation); VOL.7 count 10× `VOL.7` + 1× `VOL. 7` = 11 in both core and edition SVGs; paper `#fbfaf6` on all 8 pages |

## Content verification (summary)

- **150 exercises re-derived stem-by-stem**: all keys consistent, including matching-letter sets verified against the printed a–d definition order in the SVGs (P2 24–27, P3 38–41, P4 56–59, P5 74–77, P8 141–144 — all 20 correct; P5 def b. wraps across two lines, "three times the number on the / board", and is still unambiguously b), arithmetic (700,000/7 = 100,000/day; practice bill 80+63 = 143/mo → £1,716/yr; +26% ≈ £37/mo → £180/mo; Ofgem 2,166−1,723 = 443, 443/1,723 ≈ 25.7% ≈ 26%; Zootropolis 6/3.6 = +67%), P7 drills word bank (vote/charts/starts/shortlist/was/would/whether/streams, each used exactly once, Q100–107), error clinic Q108–111, cloze Q112–119, dialogue Q145–149, writing Q150.
- **Facts freshly verified 2026-12-02 against public sources** (no discrepancies): SPOTY (Sun Dec 13, 17:45 GMT, Salford, BBC One/iPlayer; shortlist Mon Dec 7 — not yet announced, so T1 is still genuinely open; 5 of 9 awards public vote; new Men's Footballer of the Year, 5 nominees incl. Kane/Bellingham/Mbappé/Rodri/Yamal; voting closed Fri Nov 27, 9 a.m.; Kane Ballon d'Or); Nations Championship final (France 40–34 South Africa, Sun Nov 29, Twickenham, 20–3 HT, Attissogbe 85th-minute winner from an uncontested scrum, 64,017 crowd, France to world No.1 — multiple outlets confirm 85th; one source notes the try at clock 84:45, i.e. the 85th minute by convention, consistent with the fix4 adjudication); Ofgem (+26% cap from 1 Jan 2027, £1,723 → £2,166, +£443, announced Wed Nov 25, Ofgem press release); Bake Off s17 (Moyin Odeniran, 22, Loughton, won Tue Nov 24, beat Tom Whittaker and Mo Mahir; citrus cake, nine crème brûlée doughnuts, British-landscapes showstopper; first in political economy at King's College London); WWC 2035 (confirmed Mon Nov 23, acclamation, sole bid, "All Together", 48 teams, 104 matches, 19 proposed stadiums / up to 22 in 16 cities — the paper's "19 to 22 stadiums" covers both figures, FIFA 4.3/5). Other facts (Strictly, I'm a Celebrity, Christmas No.1, cinema, darts, trains, Royal Mail, schools, curriculum, Poundland, John Lewis advert) were re-verified in full in round 2 on 2026-12-02 and are unchanged historical facts at press time; nothing in this round contradicts them.
- **Golden sentences**: all 8 verified verbatim against the articles (P1, P2, P3×2, P4, P5, P6×2).
- **Cross-references**: IN THIS ISSUE page refs, IN BRIEF (p. 4)/(p. 5), "Page 5 has the dancers/darts", "page 1 has the votes", P3 COMING SOON dates, P4 MATCHWEEK 15 box vs article, P6 chart vs article, P7 NEXT WEEK (Strictly final Sat Dec 19, counting week opens Fri Dec 18, schools break up Fri Dec 18 — all weekdays verified) / Readers' Corner — no pointer errors.

## Known adjudicated items (not findings, not re-litigated)

- TO-FILL T1–T4 kept verbatim (fill-in round is separate; en core was finalized before fill-in). Status unchanged in this round: T1 SPOTY shortlist (Mon Dec 7) and winner (Sun Dec 13) not yet known; T2 Strictly semi-final list (Sun Dec 6 evening) not yet out; T3 I'm a Celebrity final date still unconfirmed by ITV; T4 Matchweek 15 results (Dec 12–14) not yet played. Verified 2026-12-02: the SPOTY shortlist has still not been announced.
- P1 IN BRIEF spill `Palace. (p. 5)` BELOW +10.40px: core-en inherited, verified byte-identical in core-en this round. Fix belongs to the core fill-in round.
- Q126 double correct answer (Ofgem cap £1,723→£2,166, +26% = +£443; options A 26% and B £443 both true; key B): core-en inherited, confirmed present on the P8 card. Fresh Ofgem verification this round re-confirms both options are true.
- Q149 `See you tomorrow!` — `tomorrow`/`soon` both fit (soft ambiguity, recorded in core KIT).
- Q86 answer note `(benachteiligte Schüler: 63 % im Standard)` — `im Standard` is terse German (round 1 observation O1, non-blocking wording nit, carried over unchanged; not a defect on its own).
- Known core observations carried over unchanged: P2 "B WILL" bridge splits across columns; Q62/Q133 blanks wrap to their own line; lower halves of the last columns on P3–P7 are whitespace (structural, same as core).

## Observation

- O1 (non-blocking, KIT documentation only, not an edition defect): the KIT states the P8 model text is 97 words; a direct word count of the model text gives **99 words** in both the core-en and the en-de `.text.md` (same text). Still inside the 80–100 target. The KIT figure (97) should be corrected to 99 in the core and edition KITs; no edition change is needed.

## Process note

- One transient disk-quota write failure (EDQUOT) occurred mid-round while writing gate logs (~15:40 UTC); `df` showed 107G used / 43G avail, i.e. quota, not a full disk. All writes succeeded on retry and every gate log is on disk. No edition file was touched.

## Scratch / evidence

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-de-round3b/`
— `dates.txt`, `print.txt`, `web.txt`, `print-layout.txt`, `p8-extract.log`, `p8-extract-de.json`, `p8-compare.log`, `p8-compare-de.json`, `freeze-diff.log`, `freeze-diff-de.json`, `occlusion.log`, `occlusion-de.json`, `boxtitle.log`, `2026-w50-en-de.json` (boxtitle/spill), `spill.log`, `spill-core.log`, `core-en.json` (spill).
