# WEEKLY-KIT — W52 zh-tw-ru (builder, takeover completion)

Edition: Traditional Chinese text, Russian notes.
VOL.9, 2026-12-21–2026-12-27, 8 pages, 150 exercises
(A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
MCQ A27/B29/C23), TO-FILL 19 (P2 x2 2026-12-21, P3 x1 2026-12-27,
P4 x13: 8x 2026-12-20 + 5x 2026-12-27, P5 x3 2026-12-26),
same order/dates as core, verbatim in SVG and text.md.

Core: production/2026-w52/core-zh-tw, FINAL round 4; four SHA-256
recomputed at takeover and matched KIT (text be28c8dc 49,446 B;
print 392ed9bb 1,137,577 B; web cbd34458 905,689 B;
ABSTRACT b866c129 465 B). Core untouched.

Method: predecessor builder (killed by restart drain) had copied
core sources and applied a count-verified Russian map (264 pairs,
351 replacements); explanation layer only, Traditional Chinese
core byte-frozen. Takeover verified every added string against
core (AST string-multiset diff per file: content12 68, content34
82, content56 82, content7 53, content8 63, bslib4 2, svglib 1
`ru` reader routing, export headings 10) and read all Russian
strings in full. Badge: 繁體中文正文　俄語講解　Текст на
традиционном китайском, пояснения на русском. Gloss prefix
Прим.｜; instructions Заполните / Сопоставьте; вы-address
consistent throughout. Cyrillic runs in Noto Sans (serif-metric
word spacing checked on cards), TC faces only for CJK, no
Simplified residue (checks.py SIMP_ONLY_HITS []).

Takeover fixes (count-verified, 1x each): P6 TRA gloss restored
обычные железные дороги Тайваня (TRA); P6 winter gloss restored
modal + mean (Зима теплее средней всё равно может принести
похолодания); P4 marathon gloss 9 000 участников / полумарафон
19 000 (not лимит on full only); HBL gloss отыгралась с минус 19,
действующих чемпионов; WTT gloss Уго Кальдерано — Сюнсукэ
Тогами. ABSTRACT: Taiwan/Hong Kong holidays disambiguated
(Taiwan 25 Dec Constitution Day; Hong Kong official holidays
Christmas 25 Dec + first Sunday after Christmas 27 Dec, not 26).
Core-copy leftovers (en text.md, core proofread rounds 2–4,
core FIX-LOG) moved to scratch core-leftovers/, not deleted.

Build: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE
(P4-main ends 881, P6-main 819, P8 keys end 2301 / bottom 2560).
Render under render.lock.d claimed 2026-12-15T17:14:57Z,
avail 1458 MB, own lock released; render.py (8 cards + print
raw 8,152,868 B) + tools/webpdf.py (web raw 2,319,041 B,
56,722 text bytes). Slim q80 both: print JPEG 5,923,576 ->
font dedup 1,314,798 B; web JPEG 1,838,447 -> font dedup
1,080,401 B. q80 render diff vs raw at 72 dpi: print max
0.00014, web max 0.000204 (≤0.0005, q80 stands, no q85).

Gates (final build):
- checks.py PASS (8 quotes 2x, SIMP_ONLY_HITS [], chart geometry)
- occlusion_audit 0 flags (positive control fired)
- boxtitle 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal
- spill 0 SPILL, 164 OBSERVE
- p8 compare CLEAN: 150/150 noted, missing [], extra 0, keydiff []
- freeze diff --strict-cjk: added CJK only 俄語 furniture
  (18 chars), per-page CJK totals identical to core
- pdftotext -layout print = web byte-identical (114,255 B each);
  both 8 pages, 1462.5x2025 pts
- fonts: NotoSans/SerifCJKtc (web LucernaNoto*TC), Noto Sans
  Cyrillic, Newsreader, DejaVu Sans, masthead; no SC/JP face
- 8 cards viewed in full: badge/footer pairing on every page,
  no overflow/overlap/footer intrusion, right edge clear;
  P7 readers' disclosure complete, VOL.10 unbroken
- TO-FILL 19 in SVG and text.md, same as core

Outputs:
- 2026-w52-zh-tw-ru.text.md 59,739 B
  sha256 9786bb621f930e5ee52026b4745a2e6549bf547116d96bfb2856af48434b75b1
- Lucerna-VOL9.pdf 1,314,798 B
  sha256 ae6f6185ff94de14471e973b2acbb49657675651f37ea75a3f5617eedc3cc7cd
- Lucerna-VOL9-web.pdf 1,080,401 B
  sha256 f1ac52af03fa9ae4dadf6c0d6eed9a6702e5e4bc8fbcfdeab72491713c165980
- ABSTRACT.txt 1,188 B (Russian, single line, no ASCII quotes)
  sha256 acfc05b27ea29ec2bc473b8123a59262d8683175842b8279b3798110d79f6996

Self-proofread: proofread-round1.md (builder + takeover, not FINAL).
No insert/commit/push; weekly-direct untouched.
