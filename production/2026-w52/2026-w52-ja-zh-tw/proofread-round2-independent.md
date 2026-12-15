# NOT FINAL — proofread-round2-independent — 2026-w52-ja-zh-tw (VOL.9)

Independent proofread (fresh, skeptical; read-only except this report).
Read SOP, weekly-git AGENTS.md, W52 proofreader brief, KIT, SYNC-LOG,
builder round1, independent round1. Full round re-done (not only the
prior P7 VOL.10 break): text.md in full vs core-ja, 8 cards visually,
all 150 P8 answer notes, gates re-run by me.

## Issue (1)

1. **text.md header export stub is English, not reader language.**
   Line 3: `Slug: 2026-w52-ja-zh-tw — text exported from the source
   manuscript (content*.py); not extracted from PDF.` (textmd.py:306).
   The stub must be Traditional Chinese (cf. sibling en-zh-tw stub:
   版別…英語正文，繁體中文講解…共150題。來源稿匯出…). Fix stub in
   textmd.py, regenerate text.md, update KIT text SHA/size, re-proof.

## Verified clean

- Four SHA recomputed = dispatch/KIT exactly: text 56074479…ee6f
  39,713B; print b318972b…fd3e 1,003,434B; web q80 78887dc1…881b
  1,895,778B; ABSTRACT 1b1c0b77…d084 354B, single-line TC, no ASCII
  double quotes, VOL.9/A2–B2/150題 present.
- Prior issue fixed: P7 TC note 將刊於VOL.10 whole on one line (card +
  pdftotext); VOL.10/VOL.9 unbroken everywhere; letter disclosure
  complete （編輯部範例信/非真實來信/上期最佳作文尚未收到/VOL.10/
  新主題《我的今年漢字》).
- Core frozen: TO-FILL 5 verbatim vs core (diff empty); golden
  phrases 8×1; kinsoku []; VOL.9=10, VOL.8=0; M-1 champion TO-FILL,
  年度漢字「嵐」, 紅白21+21+特別企劃2另計， Q31 A=42組， 優勝=冠軍，
  風物詩=季節性的風物， 冬至， 男女各58校， 167個品目， までに含當日
  (Q19/clinic/frame), Q96 已知範圍到4月為止 — all kept, no dropped
  qualifier, no added facts in glosses/gold sentences/150 notes;
  translation keys 137–140 correct TC. Simplified-leak scan: 0
  (hits are Japanese kanji / TC-valid). Person 你 consistent.
- Numbers: 45,473/218,570=20.8%, /17,076≈2.7, (7.5−5.6)/7.5≈25%,
  21+21=42, model 152 chars. Weekdays TZ=Asia/Tokyo date -d agree
  (Dec14 Mon … Jan10 Sun).
- Gates re-run: occlusion selftest OK, 0 flags, NEW vs core 0;
  boxtitle 35 titles/499 lines 0/0/0; spill 35 boxes/153 cand. 0;
  p8 CLEAN 150/150 missing=[] extra=0 uncertain=[]
  keydiff=[137,138,139,140]; freeze rc=0 added CJK 953 (TC layer),
  added Latin 0 — KIT counts match measured.
- pdfinfo 8+8 pages; pdffonts print+web JP+TC only, no SC;
  pdftotext print==web byte-identical 51,750B 90c979be…e55;
  web q80 diff 0.000187 ≤0.0005 per KIT (q85 not needed).
- Cards P1–P8: badge 正文日語　講解繁體中文 + footer pairing visible,
  no badge/footer line over images, no overflow/overlap/right-edge
  touch, box titles present in text.md, first line 刊名/VOL.9/主題.

Verdict: NOT FINAL — 1 issue (English text.md stub). Fix + full re-proof.
