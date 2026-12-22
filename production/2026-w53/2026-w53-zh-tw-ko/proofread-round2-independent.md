FINAL

# Proofread round 2 (independent) — 2026-w53-zh-tw-ko (VOL.10)

Independent full round on the rendered product (cards p1–p8 viewed page
by page, SVG text nodes, both PDFs, .text.md), suspicious stance.
Zero findings. No edition file was modified; nothing published.

## Four SHA recomputed — exact match with KIT / dispatch

- `2026-w53-zh-tw-ko.text.md` 54,635 B
  c2da4cfcc1a54275010dac9ff9407c254d06669e780a673b5174634671987d9d
- `Lucerna-VOL10-zh-tw-ko.pdf` 1,204,523 B
  e70d41ac9aa11067046cdfacc667ed8042e9b47b6d36c66b1445add8f3514633
- `Lucerna-VOL10-zh-tw-ko-web.pdf` 968,784 B
  f6c9946d6e2590439f1f1ad0fb04161c5aea86c2c005c435fba53ee27221a81f
- `ABSTRACT.txt` 577 B
  89c65b545ca5a2021a4b80ff7e90bcee3fb32cb15a16162b8dae0fd13321110a

Core four SHA also recomputed and match SYNC-LOG (text c9fc505a…,
print ff50ce79…, web 77853000…, ABSTRACT c087605b…).

## Dual CJK layering / glyphs

- pdffonts print + web: CJK faces are TC (Serif/Sans) + KR (Sans) only,
  no SC/JP face anywhere; every font emb/sub/uni = yes. Both PDFs
  8 pages, 1462.5×2025 pt.
- SVG node census: no Hangul on any TC face; the only Han on a KR face
  is the quoted word-box term 「倒數」 (P1), as KIT discloses; no node
  mixes Hangul and Han. Korean layer therefore carries no 繁/簡
  mixing, and the Traditional core never renders in a KR/SC/JP face.
- Simplified-only scan on TC-face nodes: checks.py SIMP_ONLY_HITS []
  (re-run in scratch copy, CHECKS PASS; golden phrases 8×2, P4 dots and
  P6 bars exact). Broader simplified set hits only 里 (公里, legitimate
  Traditional). Kinsoku: no closing punctuation at any column start.
- Freeze, Traditional zero drift: Noto Serif CJK TC nodes identical to
  core page by page in text sequence — 1,336 nodes (122/203/214/142/
  208/148/122/177), 0 added/removed. Only x/y flow shifts on P2/P5/P7
  where the shorter Korean gloss reflows a column; no character,
  size or wording drift. Sans-TC removals are English-era furniture
  only (英文講解 badge, gloss-bar ｜, word-box Chinese, footer 第/版/共）.
- freeze.py diff rc=0: added CJK 3,839, verified character by
  character to be 100% Hangul (the Korean explanation layer); added
  Latin strings are run fragments (VOL.10, GSAT/TPBL/MRT, TO-FILL,
  numbers), no new core text. Scratch-copy rebuild of both edition
  and core reproduces all 8+8 shipped SVGs byte-identical, no
  FLOW OVERFLOW / HEAD TOO WIDE.

## Korean layer read page by page (qualifiers, transliteration, terms)

- All 해설｜ glosses, furniture, captions/credits, footers
  (제N면 / 총 8면, 繁體中文正文　한국어 해설 badge every page), P7
  expl/clinic/frame/readers' notes, golden-quote translations and
  all 150 P8 answer notes read against the core English layer and
  the Traditional stems. No qualifier that changes truth is dropped
  (dates, times, 約/약, 約/쯤, counts, venues, TO-FILL dates all kept);
  no English explanation residue anywhere.
- Transliterations adjudicated natural/standard: 신베이, 가오슝,
  코즈웨이베이, 메이데이, 얼티밋 송 차트, 침사추이, 센트럴,
  아시아월드엑스포, 난징싼민, 화롄, 룽판공원, 아리산, 신좡, 허핑.
  Pinyin-reading notes (다오수/핀자/수광/산창/쭤커/주창/츠자/서우관)
  are consistent with the word-learning purpose.
- P6 wage terminology consistent throughout: 本薪 = 기본급,
  基本工資 (former name) = 기본임금, 最低工資 = 최저임금;
  급여명세서 / 고정 수당 / 본인 노동보험 부담분 / 초과근무수당으로
  최저임금을 채울 수는 없어요 all match the article's three numbers.
- Gloss headwords occur in the body: word of the week 倒數， P7
  A2/B1/B2 word lists, and every Han fill-in key (拼假/散場/曙光/鬧鐘/
  諧音/躉船/海濱/收官/作客/主場/補報/叱咤/即場投票/戲院/休團/學測/
  試場/最低工資/薪水單…) is present in P1–P7 body text.
- Furniture follows the W52 zh-tw-ko / W53 de-ko Korean precedent
  (해설｜, 빈칸 채우기, 짝 맞추기, 이해했나요?, 당신은요?,
  계산해 보세요, 그림 보고 답하기, 깊이 읽기, 언어 집중, 독자 마당,
  이번 주 문장, 다음 호 예고); 해요체 in glosses, short noun-phrase
  answer notes as W52.

## Answers, numbering, dates

- Registry (scratch copy) vs core: total 150, by page
  10/18/18/18/18/18/12/38, levels A2 44 / B1 74 / B2 32, types and
  MCQ balance A27/B29/C23 identical; n/page/level/type diffs 0,
  key diffs 0 except Q150's open-task label translated; numbering
  continuous 1–150. Three-way (registry = core = P8 printed keys)
  150/150.
- p8.py compare CLEAN: 150 noted both sides, missing=[], extra=0,
  uncertain=[], keydiff=[] — note-set equality 150/150. P8 min font
  9.75 pt (style_check), answer crop viewed, notes 1–150 printed,
  no footer intrusion. Arithmetic spot-verified in full (999−360=639,
  13분14초=794초, 30,900−29,500=1,400, 30,900−20,008=10,892,
  106분=1시간46분, 12/28→1/22=25일, date gaps Q60/Q126 consistent).
- Weekdays verified `TZ='Asia/Taipei' date -d`: 2026-12-28 Mon …
  12-31 Thu, 2027-01-01 Fri, 01-03 Sun, 01-22 Fri, 01-24 Sun —
  all match print (incl. Korean 목요일) and ABSTRACT.

## Mechanical gates re-run by me

- occlusion_audit (positive control fired): 0 flags, NEW vs core 0.
- boxtitle_check: 79 titles, 1,228 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 46 boxes, 0 SPILL (236 OBSERVE, all
  neighbouring headings/credits adjudicated). pdf_edge_scan:
  8 pages, 0 TOUCH / 0 NEAR. style_check: badges 138 (matching
  ranges share a badge), mismatches none, P8 min 9.75 pt.
- Seam bidirectional scan: 1,873 CJK↔Latin/digit/punct junctions,
  advance overlap < −1 unit: 0. Narrowest ink gaps (−0.45 unit at
  P8 Q144 秒）, Hangul→period) crop-viewed in qc/ — glyphs do not
  touch; Korean word spaces are narrow (Newsreader space) but present
  in SVG/PDF text, same as published W52 zh-tw-ko, adjudicated font
  design, not collapsed spaces.
- pdftotext -layout print = web byte-identical (93,736 B each),
  TO-FILL 24 in each.
- TO-FILL: 24 markers, same pages/dates/order as core
  (P1×2 P2×2 P3×1 P4×13 P5×6; 2027-01-01 / 2027-01-03 /
  2026-12-27), equal value, none pre-filled, in SVG, .text.md and
  both PDFs (24 each).
- .text.md internal-semantics grep: 0 hits in every class —
  standalone serif/sans, colour hex, font names, SOP/proofread/lint/
  scratch/freeze/registry/occlusion/cover/excerpt/abstract/insert/
  commit/push, saved (incl. `saved,`), wrap, core/fan-out/builder/
  .py/http/github/discord/index.json; adjacent duplicate lines 0,
  duplicate long lines only the TO-FILL markers themselves; English
  gloss residue 0. (VOL.11 ×2 is the legitimate next-issue preview.)
- Insert seed verified against donor: zh-tw-de frontmatter
  exercises=150 and excerpt 「12月31日星期四午夜，台北101放360秒
  煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接
  2027年；倒數結束，台灣和香港一起放三天連假。」 verbatim as KIT
  records. ABSTRACT Korean single line, no ASCII double quotes,
  facts all from this issue (30,000 대만달러를 넘는 최저임금 is
  accurate for 30,900).
- Images/credits as core, captions match pictures (sunrise stock
  labelled 非台灣實拍， harbour archive photo, basketball archive,
  notebook, books); P7 reader promise deferral to VOL.11 and next
  preview present, no real letter fabricated.

Scratch: hidden_files/w53/scratch-proof-zh-tw-ko/ (gate logs, seam
scan, qc/ crops crop-p8-seam / crop-p7-golden / crop-p2-mrt /
crop-p2-space / crop-p6-wage / crop-p8-notes-top; scratch build
copies removed after verification).

Verdict: FINAL — one full independent round, zero findings.
