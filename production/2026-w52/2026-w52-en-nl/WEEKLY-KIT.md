# WEEKLY KIT — W52 English for Dutch readers (VOL.9, 2026-w52-en-nl)

Fan-out edition (target=en, reader=nl), issue week 2026-12-21–27, VOL.9.
English core frozen; only the explanation layer is Dutch. Takeover build
2026-12-14: predecessor (killed by restart drain) had completed the
translation map, build and gates and died before rendering; takeover
audited the Dutch layer line by line, applied fix3 (see proofread-round1.md),
rebuilt, re-ran all gates and rendered. No insert/commit/push.

## Core (verified, unchanged)
- 2026-w52-en.text.md — 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b — 55,236 B
- The-Lucerna-VOL9-en.pdf — cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de — 802,322 B
- The-Lucerna-VOL9-en.web.pdf — 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c — 352,405 B
- ABSTRACT.txt — 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 — 439 B
- Headline Boxing Day (no US lead). P8 noted 75/150. TO-FILL 7 markers
  (T1×2, T2×2, T3/T4, T5, T6) carried verbatim, byte-identical marker list.

## Spec / contents
8 pages, 150 exercises (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12,
P8 39; A2 60 / B1 68 / B2 22; types in Dutch: Maak de zin af 33, Meerkeuze
45, Herschrijven 16, Koppel de woorden 20, Grafieken lezen 6, Vul de
gouden zin in 8, Verbeter de fout 4, Gatentekst 8, Parafrase 4, Dialoog 5,
Schrijven 1). MODEL 90 words. Contents identical to core-en KIT; Dutch
layer: masthead/kicker (ENGELS WEEKBLAD VOL.9), learners line, furniture,
glosses (Uitleg —), bridges, captions, instr labels (Invullen/Herschrijven/
Verbeter het), registry notes, Readers' Corner paras + disclosure, P8
Opties/Niveaus/ANSWERS subtitle/Pagina N, footer Pagina N van 8.
Dutch number/date forms: 24,9 miljoen, 15.00 uur, 7u49, 26 december,
ma./vr./zo. Weekdays verified with date -d (21 Mon … 26 Sat, 27 Sun,
28 Mon, Jan 3 Sun, Jan 5 Tue).
Images: core PD/CC0 set unchanged (sydney, stonehenge, wembley, rialto,
allypally, johnson, moth).

## Build / repro
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python.
run.py (TOTAL 150, zero warnings) → dump_reg.py → scratch
export_text_fanout.py → render under tools/render.lock.d (atomic mkdir +
owner.txt, available ≥500 MB) render.py → webpdf.py svg/ → flate_to_jpeg.py
--quality 80 on both PDFs. Translation map + apply/fix scripts in scratch
(map.json, fix1.py, fix2.py, fix3.py, render_driver2.sh).

## Measurements / gates (final)
- run.py TOTAL 150, MODEL 90, 0 FLOW OVERFLOW / HEAD TOO WIDE.
  P8 keys flow ends y=2512/2560; answers descender bottom 2562.8 SVG units,
  clear of footer.
- freeze baseline 8/8 core SVGs byte-identical; freeze diff added CJK only
  U+3000 ×10, added Latin strings 321 (Dutch layer).
- p8 compare: core 75 noted = edition 75 noted, CLEAN, missing=[],
  extra=0, keydiff=[150] (Q150 label translated).
- occlusion_audit 0 flags (selftest fired all 6 classes).
- boxtitle 22 titles, 200 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep 36 boxes, 148 candidates, 0 SPILL, 148 OBSERVE.
- pdfinfo both 8 pages 1462.5×2025pt. pdftotext print vs web byte-identical
  45,724 B; q80 text byte-identical to raw both.
- Compression q80 render diff (72dpi mean): print max 0.000203, web max
  0.000294 — both ≤0.0005, q80 kept (no q85 needed).
- Min font 11.25pt (P8 answers). pdffonts web: all embedded/subset/unicode.
- All 8 cards visually inspected: no overflow/overlap, badges + Dutch
  footer on every page.
- Render lock claimed 2026-12-14T19:09:18Z available=1755MB after ~2h
  contention (two drivers killed by exec timeout / runtime restart before
  claiming; no other agent's lock touched). Observation: at cleanup the
  lock owner.txt already named another agent with the same claim second
  (19:09:18Z) — lock was left alone, not deleted.

## Final files (SHA-256 / bytes)
- 2026-w52-en-nl.text.md — ec6a27c7655e1dfc532a6b878f448efc5fad28f6787cfc77cf99a7c2d6d68c80 — 55,142 B
- The-Lucerna-VOL9-en-nl.pdf — 85edef41092664370bc62ed358df741797c6358ba01002ef36caf928396baf2b — 805,815 B
- The-Lucerna-VOL9-en-nl.web.pdf — 286348e2239a350b85bc5adbdb84740d0b32c63fcd7a1b85dd87ef7a39e23910 — 355,903 B
- ABSTRACT.txt — 81142678fbc9d3847e10cb2c9074811f4167fcae0a1bfda4c939838f1ce6940a — 448 B
  (Dutch, single line, no ASCII double quotes)
- SVG sha256 first16: p1 5786d25c1a0f58e8, p2 0d914862d2ce2f0c,
  p3 81ed1369e00c8ba9, p4 a4826f3a1910b306, p5 33150f7c966c4299,
  p6 ed05083df5590cc4, p7 2b0b7178c41b8a2b, p8 0292b312728f0474

## Proofread
Builder self-proofread proofread-round1.md — not a FINAL certification;
independent proofreading is the coordinator's to assign.
