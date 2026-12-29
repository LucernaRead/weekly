# FIX-LOG — 2027-w01-en-de (VOL.11)

## 2026-12-28 — das Masters (independent proofread round 2)

Defect (1 class, 2 locations, proofread-round2-independent.md):
German gender/number — the snooker tournament is singular neuter
"das Masters", edition treated it as plural.

- P4 caption: "Die Masters im Snooker öffnen hier am Sonntag,
  10. Januar." -> "Das Masters im Snooker öffnet hier am Sonntag,
  10. Januar."
- Q50 answer note: "die Masters laden sechzehn ein" ->
  "das Masters lädt sechzehn ein" (visible in .text.md lines 919
  and 2441; not printed on P8, same filtering as core).

Change: content34.py only (2 literal replacements, count-asserted,
explanation layer; core layer untouched). Scratch copy re-run of
run.py (TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE;
only p4-sport.svg changed vs shipped), dump_reg (150; A2 60 /
B1 68 / B2 22) + text export regenerated. TO-FILL 6 markers
retained (T1 x2, T2, T3, T4, T5).

Gates re-run, all green:
- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 46 boxes, 0 SPILL (209 OBSERVE).
- p8.py compare vs core-en: CLEAN, 76 noted = 76, missing=[]
  extra_count=0 uncertain=[] keydiff=[150].
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  OK. freeze.py diff: added Latin 359; added CJK 23, all U+3000.
- Render under tools/render.lock.d (foreground polling, avail
  >= 500MB; claimed 2026-12-28T14:58:08Z avail 834MB, owner
  fix-en-de-masters-w01, own lock released): render/webpdf/
  flate-print/flate-web rc 0, flate_to_jpeg --quality 80 both PDFs.
- pdftotext print vs web vs raws: byte-identical, 49,604 B each.
  pdfinfo 8 pages both, 1462.5x2025 pt; pdffonts web emb=yes all.
- 8 cards re-inspected visually: clean, P4 caption reads
  "Das Masters im Snooker öffnet hier am Sonntag, 10. Januar."

Final files (SHA-256 / bytes):
- 2027-w01-en-de.text.md — 61,848 B — bce750744bdc1d9ca181c328a0e15a0dde346d16e8c94494d52b5bc117a2b55d
- The-Lucerna-VOL11-en-de.pdf (print) — 740,986 B — af290fccdf435caf646173e0237b13ec588e7ece2ec3d9087e842cff8754ff7b
- The-Lucerna-VOL11-en-de.web.pdf (web) — 347,785 B — 21543c62ba2ee46eeef00547f62e36835906479edc08918f82d2cce1093871d4
- ABSTRACT.txt — 542 B — 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844 (unchanged)

Not FINAL: fresh full independent proofread round required
(SOP §8.4). No publish, no git.

## 2026-12-28 — Q115 wears (core Q115 sync)

Defect: P8 cloze Q115 "the crowd (115)__ pink" key was "wear"
(note "wear = Plural"), contradicting P7 Q110 correction
"crowd steht mit wears". Core-en fixed first; new core text
51,796 B sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
(print 733,808 B 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7;
web 340,613 B 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46;
ABSTRACT unchanged 425 B 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b).
KIT core SHA updated to these; nothing else changed.

Change: content8.py only, 1 literal replacement (count-asserted):
("A2", "wear", "wear = Plural") -> ("A2", "wears", "wears = dritte Person").
run.py TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE;
only svg/p8-test.svg changed vs shipped. dump_reg 150
(10/17/18/18/18/18/12/39; A2 60 / B1 68 / B2 22) + text export
regenerated; Q115 line reads "115. [A2] Lückentext — wears
(wears = dritte Person)". TO-FILL 6 markers retained.

Gates re-run, all green:
- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 46 boxes, 0 SPILL (209 OBSERVE).
- p8.py compare vs fixed core-en (--total 150): CLEAN, 76 noted = 76,
  missing=[] extra_count=0 uncertain=[] keydiff=[150].
- Render under tools/render.lock.d (avail >= 500MB; claimed
  2026-12-28T16:21:06Z avail 1366MB, owner fix-en-de-q115-w01,
  own lock released): render/webpdf/flate-print/flate-web rc 0,
  flate_to_jpeg --quality 80 both PDFs.
- pdftotext print vs web vs raws: byte-identical, 49,613 B each.
  pdfinfo 8 pages both, 1462.5x2025 pt; pdffonts web emb=yes all.
- P8 card inspected visually: clean, answers read "115. wears
  (wears = dritte Person)".

Final files (SHA-256 / bytes):
- 2027-w01-en-de.text.md — 61,866 B — cabe5858923c1cb1921923e0c6dc1ea8f3d278c6c553a846ca3b27eb88d6ce1d
- The-Lucerna-VOL11-en-de.pdf (print) — 740,997 B — 33eee3a8857199aa1f7c7095c82c70a62818c921d44a0d3141363d363436ccb3
- The-Lucerna-VOL11-en-de.web.pdf (web) — 347,776 B — 6c3a93973365cb49d3e197c2bcdec11bf21873a59de75fbb1281e1285d766c15
- ABSTRACT.txt — 542 B — 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844 (unchanged)

Not FINAL: fresh full independent proofread round required
(SOP §8.4). No publish, no git.
