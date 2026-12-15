# Proofread round 2 (independent) — 2026-w52-pt-it

Verdict: FINAL — full round, zero findings.

## Scope
Read SOP.md, weekly-git AGENTS.md, W52 proofreader brief, WEEKLY-KIT.md,
builder round 1. Compared the full text.md against frozen core-pt
(2026-w52-pt-pt.text.md, 51,695 B) line by line via diff; read all
Italian explanation strings in context (furniture, 25 glosses + P1
bridge, instruction bridges/labels, E tu? P2–P5, captions P1/P2/P3/
P5/P7/P8, P7 teaching bridges, word of week, reader-letter disclosure,
P8 head + all 150 answer notes, ABSTRACT). Viewed all 8 cards.
Re-ran mechanical gates myself; did not modify any other file.

## Four SHA (recomputed, all match builder report)
- text 51,897 B 5be04a0e569a3ef557a082de44f0c59d24ea5931a5b32260df7a10f3666927e5
- print 959,890 B acaf3c86f1b529871a3e433465f34e1fbb15728d0c13f8d0d75098fed27bc0c7
- web 399,798 B 70d867769042800054f29c7b0839c1e2366dec45b460167f9be961d23320b523
- ABSTRACT 450 B f77fa8bccba7bb87e6041e74abaaaec8fabf412992759e2dcea671b1a42190cf

## Findings
Zero. Specifically verified:
- Qualifiers kept in shortened Italian: 44,6% / circa il 35% / stima
  R$ 103,7 miliardi / 250 voli extra a dicembre / oltre 400 attività /
  probabilità totale fino a febbraio 100% / in media quattro / premio
  stimato oltre R$ 1 miliardo / giocata semplice R$ 6,00 / in molti
  stati (ano letivo) / finestra 4 gennaio–2 marzo. No scope, modality,
  denominator, total or month dropped; gold quotes, E tu?, teasers and
  A PRÓXIMA SEMANA match core verbatim where frozen.
- Italian native: preposition+article forms clean (con il panetone,
  al Palco Rio, alla redazione, da spiaggia, in infradito); tu person
  consistent across instructions, E tu?, P7 bridges, P8 head
  (cerca/Guarda/Leggi); ABSTRACT impersonal, no clash. No added facts,
  no contradiction with frozen Portuguese.
- Dates by date -d: 2026-12-21 Monday, 12-25 Friday, 12-16 Wednesday,
  12-22 Tuesday, 12-27 Sunday — all as printed.
- text.md: slug head, VOL.9, 8 sections, no residual lines; reader
  letter disclosure complete (example, VOL.8 letters not arrived,
  promise to VOL.10), VOL.10 unbroken on P7 card.
- TO-FILL = 2 on P4, verbatim vs core (Copa Intercontinental final
  16 Dec; Liga Portugal 21/22/27 Dec); no exercise depends on them.
- 8 cards: badges/footers clear of images, box right edges inside
  page, no overflow or clipped caption.

## Gates (re-run by me)
- freeze.py diff: p1 +30/−27 p2 +32/−32 p3 +36/−35 p4 +30/−30
  p5 +34/−35 p6 +23/−24 p7 +38/−37 p8 +190/−190; added CJK = 1 ×
  U+3000 only. Matches KIT exactly.
- p8.py compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK; NEW vs core 0).
- boxtitle_check.py: 20 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 31 boxes, 0 SPILL, 62 OBSERVE (= core count).
- pdftotext print vs web: 52,976 B each, byte-identical; print 8 pp,
  1462.5×2025 pt.
