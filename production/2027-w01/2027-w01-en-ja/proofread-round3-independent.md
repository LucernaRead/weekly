FINAL — 2027-w01-en-ja independent proofread (round 3, zero findings)

## Scope checked in full
- Read SOP, proofreader brief, WEEKLY-KIT, FIX-LOG, SYNC-LOG, rounds 1–2,
  trend-en.md and w53-promises.md. Full text (2,637 lines, P1–P8 + all 150
  answers) read; Japanese explanation layer native, glossed words occur in
  the English body, no residual English instructions; ABSTRACT single-line
  Japanese, no ASCII double quotes, frame 「今週の話題を素材にした150問の練習」.
- Q115 fix verified: stem "the crowd (115)__ pink in Sydney", options
  A. wears B. wear C. wearing; printed key "115. wears (wears＝三人称単数)",
  consistent with P7 Error Clinic Q110 ("The crowd wears pink on Wednesday",
  crowdにはwears) and P1/P6/P8 model usage. "wear＝複数" absent.
- All 150 answers rechecked against stems/chart: numbering 1–150 continuous,
  A2 60 / B1 68 / B2 22, per page 10/17/18/18/18/18/12/39; arithmetic
  346−228=118, league 5+4+1=10; model text 92 words (80–100).
- Dates/weekdays rechecked with `date -d` Europe/London (2026-12-21 Mon …
  2027-01-25 Mon, incl. Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri,
  10 Sun, 11 Mon, 17 Sun): all printed pairs agree. Facts consistent with
  trend-en.md; no new facts in fan-out; Readers' Corner disclosure (editor's
  example, no real letters) and VOL.12 roll-over present; honours promise
  carried as TO-FILL T4 per design.
- TO-FILL 6 markers (T1×2, T2, T3, T4, T5) present in text/print/web, per
  KIT and dispatch ruling not blocking FINAL; no answer depends on them.

## Gates rerun
- Four SHA-256 recomputed, match dispatch/KIT: text 61,536 B
  f333e3de0019aa2d8fafb70d7fdd2fbf63bcf379b22703e2f752876ea0741e81;
  print 862,097 B ba4071e1c900423b8f8a7a3f6e96044020eb759a8acc218cb4974e1ac89e908a;
  web 744,433 B b2864f7728756567296c13e2368471ac11ce57805a69e116efc808b5d77d3e4b;
  ABSTRACT 595 B df31beb0f6725a07998f2a24147b3108b110df5f12c024c4230a8cae7e932f0d.
  Core-en text rehashed: 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e.
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 333 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- p8.py compare vs core-en: CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] only (translated writing key).
- freeze diff vs core-en: added CJK 2,535 chars = Japanese explanation layer
  (incl. Q115 note 三人称単数); added Latin 333 strings = rewrap fragments at
  CJK boundaries; English core untouched.
- pdftotext print = web byte-identical, 50,281 B each (>0); both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK
  JP faces only, no SC/TC/KR, emb=yes.
- All 8 cards viewed in full: no overflow/overlap/footer intrusion/tofu;
  captions match images with credits; kinsoku clean (no line-start
  。、」small kana — apparent SVG node starts are same-line Latin→CJK
  junctions, D2 seams clean, no eaten spaces).
