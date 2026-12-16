# Self-proofread round 1 — W52 zh-cn-ja (builder, not FINAL)

Full read of the Japanese explanation layer against the frozen
Simplified Chinese core (core-zh-cn, independent round 4 FINAL):
masthead/badge, band subs, glosses, heads, rails, P7 teaching
paragraphs/clinic/frame/readers' corner/quotes, all 150 answer
notes, ABSTRACT. Core layer untouched (SC-face census below).

Findings fixed during build:

1. P6 box title 读新闻三问　ニュースを読む3つの問い overflowed its
   cream box by +21.8px (boxtitle DEFECT, regression vs core) —
   shortened to ニュースの三問, keeping 三問; boxtitle then
   56 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
2. Dual-CJK face routing: 〜 (U+301C) and － (U+FF0D) in reader
   strings fell to the SC face — added both codepoints to _is_jp.
   Chinese example 张 in the P7 measure-word note and 越…越… in
   the sentence frame were on the JP face — segmented with
   LAYER_CORE so examples stay SC, explanation stays JP.
3. Defect-class sweep, qualifiers kept (no shorten-dropping):
   Harbin opens Dec 16 10:00, 298 yuan Dec 16-23, 328 yuan from
   Dec 24 (notes Q4/Q9/Q84/Q85/Q90/Q122 keep the from-Dec-24 /
   until-Dec-23 qualifiers); vivo S70 from 3399 yuan, on sale
   Dec 18; Dongzhi Dec 22 (Tue) 04:50 Beijing time; Christmas
   not a public holiday on the mainland; practice budget is
   practice data, ticket line keeps the from-Dec-24 qualifier;
   10053亿元 is a report figure for 2025, not official
   statistics; CBA Dec 23 Tianjin host Shenzhen, later fixtures
   TO-FILL; reader letters deferred to VOL.10, not cancelled,
   editor's example disclosed. Yuan kept as 元, never 円.
4. Dates/weekdays verified with `date -d` Asia/Shanghai:
   Dec 16 Wed, Dec 18 Fri, Dec 21 Mon - Dec 27 Sun, Dec 22 Tue,
   Dec 24 Thu, Dec 25 Fri, Dec 31 Thu, Jan 1 Fri - Jan 3 Sun.
5. Leakage scan: no English explanation strings remain in content
   sources (only proper nouns, photo credits, TO-FILL, code,
   print statements); ABSTRACT is Japanese, single line, no
   ASCII double quotes. TO-FILL-1..9 each exactly once.
6. SC-face census vs core: added chars are only the furniture
   pairing string 简体中文正文 (badge + 8 footers); removed are
   the English badge 英语讲解, footer page line (now Japanese),
   gloss prefix ｜ (now JP), and P7 explanation-layer Chinese
   fragments translated into Japanese. No new target-language
   body text. JP-face nodes 750, 4,357 chars.

Gates at self-proofread: run.py TOTAL 150 zero warnings;
freeze baseline 8/8, diff --strict-cjk rc=1 adjudicated
(added CJK 4,384 = Japanese explanation layer; SC-face census
above proves core frozen); p8 compare CLEAN 150/150
keydiff=[]; occlusion 0 flags (selftest OK); boxtitle
0/0/0; spill 0 SPILL.
Independent full proofread still required (SOP 8.4). NOT FINAL.

Takeover verification (2026-12-15): predecessor died during web
font_dedup; completed it (web 1,010,283 B). Re-verified: pdftotext
print=web byte-identical 48,060 B; 72dpi render diff mean 0.000398
(q80 kept); pdffonts SC+JP both PDFs, 8 pages; keys Q2/Q4/Q7/Q9/
Q113/Q116/Q121/Q122 as briefed; TO-FILL-1..9 once each in source,
SVG and text.md; 8 cards visually checked clean; text.md first line
fixed to masthead/VOL.9/theme and re-exported. NOT FINAL.
