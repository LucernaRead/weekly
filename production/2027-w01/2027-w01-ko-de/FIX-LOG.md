# FIX-LOG — 2027-w01-ko-de, round-2 defects (2026-12-28)

Source: `proofread-round2-independent.md` (NOT FINAL, 7 German-layer defects).
Only German explanation layer changed; Korean core and all 150 keys untouched.
Source edits via exec Python replace script with count assertions (content12/56/7/8.py).
Rebuild: `tools/run_build.py --steps run,render` into scratch
(`hidden_files/w01/scratch-fix-ko-de`), render lock claimed at MemAvailable
1016 MB after 895 1s polls, own lock released; web via `tools/webpdf.py` +
flate_to_jpeg q80; outputs installed into edition dir. No publish, no git.

1. 절기 Sonnenzeitpunkt -> Solarterm (einer der 24 Sonnenabschnitte) (P2 gloss);
   Q25/Q142 notes 소한=Solarterm am 5. Jan. abends.
2. 전망 Aussicht -> Wettervorhersage / Prognose (P2 weather gloss).
3. vereinfachte Steuerdienst -> vereinfachte Steuerjahresausgleich-Dienst (P5
   preview, both occurrences); Q78/Q90 Vereinfachter Steuerjahresausgleich
   ab 15. Jan., Q95 ... 15. Jan. — unified with P6 연말정산 Steuerjahresausgleich.
4. Q75 Zusagen bis 5. Feb. -> Ergebnisbekanntgabe bis 5. Feb.
5. Q80 Bereich -> je nach Person (Subjekt + je nach Person + Verb).
6. P7 -기 전에 note -> heißt „bevor“; die Haupthandlung geschieht zuerst.
7. P7 disclosure -> die Zusage gilt weiter für VOL.12.

## Gates (re-run in full)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / warnings.
- freeze diff: added CJK 5 (P7 날/에/기/팀/전, legitimate), added Latin 481.
- p8 extract 150/150; compare CLEAN missing=[] extra=0 keydiff=[137,138,139].
- occlusion 0 flags (selftest fired), NEW vs core 0.
- boxtitle 97 titles / 1076 lines, 0 DEFECT / 0 OBSERVE.
- spill 53 boxes, 0 SPILL (400 OBSERVE non-spill).
- check_core gloss fails 0, phrases verbatim, orphan 0; check_gloss fails 0.
- pdftotext print = web byte-identical, 51,278 B; 8 pages 1462.5x2025 pt.
- pdffonts print+web: Newsreader, Noto Serif/Sans CJK KR, UnifrakturMaguntia; no SC.
- 8 cards viewed (contact sheet): no overflow/overlap/footer intrusion.
- TO-FILL 11 markers unchanged.

## Four SHA (new)
- text 40,482 B c6063ef428396032970b85b01bfeeeba5d120859b9ed267feb7606b9e3214c97
- print 531,136 B 7abec8aa758862ec8b73555e32e02a905e401c4acb761eda19a6e1e60f250c39
- web 1,210,901 B 2225b6aee275aeecafc7af6123a080fd6967cd0e32edbbc39d38fdd72d829f28
- ABSTRACT 547 B 2268d9dc55e5ca9c5f23feaebd96af6cbee880d2c533c14a84901e504fedd129 (unchanged)

Not final: fresh full independent proofreading round required per SOP §8.
