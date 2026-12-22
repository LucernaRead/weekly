FINAL

# Independent proofread round 2 — 2026-w53-de-zh-cn (VOL.10)

Whole round, zero findings. Rendered edition checked against FINAL core-de,
W52 de-zh-cn furniture precedent, SOP and proofreader brief. No edition file
modified; not published. Gate logs in `qc/` (no f-prefixed frames).

## Four SHA recomputed — all match KIT verbatim
- text 44,470 B `3bfd26b35e12f15b684c8eb56a564892d56ecdec1c701d4e83b4ed46f890fb88`
- print 808,985 B `7820cd4992d3a68ccfca648f495f94e036baf37682d7fa677cafe06e7153252b`
- web 654,597 B `bd2a76f6e6fc80d6f2dcf9467d42f44dd7d60925bd4bff89accd96e77e72d446`
- ABSTRACT 375 B `92f921311bbfcfb6b2c5de14675f950d872eb6c09f2ab199300171694e3c8059`
  (single line, Simplified Chinese, no ASCII double quotes, VOL.10/A2–B2/150)

## Freeze / explanation layer
- freeze baseline (scratch copy): 8/8 core SVGs byte-identical, core unchanged.
- freeze diff core→edition rc=0: added CJK 1,979 chars, all Simplified Chinese
  explanation layer; added Latin 215 strings adjudicated as gloss headwords,
  numbers, furniture and P8 rewrap fragments — no new German core text;
  removed strings are the German explanation layer/furniture + P8 rewrap only.
  German core text zero drift.
- All 443 CJK lines read: explanation fully Simplified Chinese, no German
  explanation residue (HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / Antworten auf
  Seite 8 = 0); Traditional-only probe {} in .text.md; no simplified/traditional
  mixing. Retained German is core-frozen by design (section bands/box titles,
  chart source lines incl. FOM source line with >5,200 qualifier, match-set
  definitions, P7 lessons/examples, reader letter, teaser, writing prompt).
- Qualifiers kept, incl. source/caption half-clauses: P1 caption
  摄于2021年新年，如每年午夜一样； Glücksbringer 据说能带来好运；
  gesetzt 种子名单中有固定编号； Entwurf 草案，还不是法律；
  556 Milliarden，即5560亿； 每季393欧元； P5/P6 chart source lines verbatim.
- Gloss headwords occur in the articles; captions match crops (P1 Berlin
  fireworks, P3 crowned Sternsinger, P4 1907 jump, P7 reading room,
  P8 darts in board); credits 照片：… — CC0/公共领域 as core.
- Furniture as W52 precedent: 德语周报 VOL.10 女子跳四山 / 德语正文　简体中文讲解 /
  为中文读者编写的版本， gloss prefix 译注｜, footer 正文德语　讲解简体中文 +
  第N版／共8版 8/8, MUSTER 范文（100词）.

## Fonts
- pdffonts print+web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK
  **SC only**, all embedded/subset/unicode; no TC/JP/KR face.
- SVG Han text nodes 443/443 on Noto Sans/Serif CJK SC; no Han on a Latin face.

## Answers / P8 / TO-FILL / excerpt
- Registry vs core: n/page/level/key identical 150/150 (types translated only,
  91 notes carry Simplified Chinese); numbering continuous.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- TO-FILL: 10 markers, whitespace-normalised list identical to core in value
  and order, none pre-written; 10 in .text.md, print pdftotext and web pdftotext.
- Excerpt identical verbatim to donor de-en and de-es frontmatter
  ("Am Montag springen die Frauen in Oberstdorf. … Bischofshofen."),
  exercises=150 in both donors.

## Mechanical gates re-run by proofreader
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 30 titles, 304 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 32 boxes, 96 candidates, 0 SPILL / 96 OBSERVE.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- style_check: 8 pages, P8 min font 9.75 pt, paper #fbfaf6, badges 141
  (A2 66 / B1 62 / B2 13), no badge mismatch, badge text Latin-only
  (extra fills are chart/illustration colours, as core).
- pdftotext print vs web byte-identical, 45,179 B.

## Text layer / dates / cards
- .text.md internal-semantics grep all zero classes: standalone serif/sans,
  hex colours, font names, `saved,`, exercises-so-far/TOTAL/MODEL, `flow[`,
  SOP/proofread/lint/scratch, literal `wrap`; only duplicated long line is the
  legitimately repeated exercise stem (P2/P8).
- Dates/weekdays `TZ='Europe/Berlin' date -d`: 28 Dec Mon, 29 Dec Tue,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed,
  8 Jan Fri (also 18 Dec Fri, 20 Dec Sun, 27 Dec Sun) — all match print/ABSTRACT.
- All 8 cards viewed in full: no overflow, overlap, footer intrusion, tofu or
  CJK↔Latin junction defect; SC glyph forms correct; badge/footer pairing
  visible every page; images credited, captions match.

Verdict: FINAL — zero problems in this independent round.
