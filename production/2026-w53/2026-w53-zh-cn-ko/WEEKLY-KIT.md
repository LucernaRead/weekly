# WEEKLY-KIT — 2026-w53-zh-cn-ko

- Edition: 2026-w53-zh-cn-ko（目标语简体中文，读者母语韩语）, VOL.10,
  2026-12-28（Mon）–2027-01-03（Sun）, 8 pages, 150 exercises
  (P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 59 / B1 65 / B2 26;
  完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1, model
  126 chars, requirement 120–180).
- Headline: 跨年夜全国在路上，南北两头热. Word of week: 拼假 pīnjià (P1).
- Status: builder self-check round1 done; independent proofread round2
  NOT FINAL (5 findings); all 5 fixed per ruling and whole issue
  re-rendered (FIX-LOG.md), awaiting a fresh full independent proofread
  round. NOT FINAL, NOT published (no insert/commit/push/index.json).

## Core (read-only, unchanged, re-verified)
Core FINAL: core-zh-cn independent proofread round6, zero findings.
Four SHA recomputed, match core KIT:
- text 51,379 B `0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed`
- print 895,331 B `c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182`
- web 732,926 B `6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc`
- ABSTRACT 418 B `c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830`

## Excerpt seed (zh-cn family, verbatim for publisher; exercises=150)
「12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。」

## Edition four SHA
- text `2026-w53-zh-cn-ko.text.md` 55,166 B `98dad2ca64c4e26f65cc8a551893b12e12a064a752165bd28b8039615ad260f1`
- print `Lucerna-VOL10-zh-cn-ko.pdf` 964,284 B `46869727fd0cfcaf83bf60b8a80ebd820f0ed4d0e2d5379a1bcf2227de26ba32`
- web `Lucerna-VOL10-zh-cn-ko-web.pdf` 801,944 B `7ebcd0b264d8bb294bbc4063915dac9987c92011d5904aef715cd8a23ea076fe`
- ABSTRACT.txt 577 B `60706fb5a9a9cd4c642954254aad62183479d3e39bc7d0552336bf3be74676d6`
  (Korean single line, no ASCII double quotes, exercise-frame phrasing
  이번 주 화제를 소재로 한 연습 150문제)

## Build method
- Sources copied from core (assets byte-identical, diff -rq clean);
  svglib.py = W52 zh-cn-ko dual-layer version (Hangul → Noto Serif/Sans
  CJK KR face TTC index 1, Han → SC face index 2, Latin → Newsreader,
  _D5_READER="cjk", Hangul↔ASCII-alnum 0.12em boundary pad, Hangul
  word-token wrapping; D1/D2 run-advance fixes inherited). Furniture
  mirrors W52 zh-cn-ko slot, VOL→10, register 해요체 (de-ko precedent):
  badge `중국어 간체 텍스트　한국어 해설 — 한국어 독자를 위한 판` visible
  on masthead, gloss prefix 참고｜, foot `Lucerna　简体中文周报 VOL.10
  LUCERNA — 간체 중국어 주간지` + `제{n}면／전체 8면`, answers pointer
  답은 8면에 있어요, 여러분은요? prompts.
- Translation via scratch map.json (279 entries, 432 replacements,
  two-phase count-verified apply_map.py) + count-asserted fix scripts.
  Explanation layer fully Korean; Chinese only as frozen core text /
  quoted headwords and titles in notes. Photo credits kept as core.
- Pipeline: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE) →
  dump_reg.py --textmd → render under atomic lock → render.py +
  webpdf.py → flate_to_jpeg.py --quality 80 → font_dedup.py.
  Print raw 8,039,098 B → q80 6,075,767 B → final 964,284 B;
  web raw 2,132,394 B → q80 1,613,652 B → final 801,944 B.
  (Round2 fix re-render, 2026-12-22.)
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-zh-cn-ko-builder pid=46473 2026-12-22T06:11:25Z`, MemAvailable
  1969MB; final re-render pid=57939 2026-12-22T06:25:10Z, 2391MB),
  released own lock only; foreign locks never touched.
- Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python;
  scratch: hidden_files/w53/scratch-zh-cn-ko/ (build_map.py, map.json,
  apply_map.py, checks.py, seam.py, qc/, gate logs, fat/raw PDFs).

## Correction record
- P5 pinyin `shàitú`（晒图）, not core's `shàitu`: fixed in-map in the
  explanation layer only, frozen Chinese untouched (same as zh-cn-ja/it/
  nl/ru). text.md + pdftotext: shàitú ×1, shàitu ×0.

## TO-FILL (markers literal in text with due dates, results never pre-written; 8 occurrences, TO-FILL-1 ×2)
1. TO-FILL-1 (P1+P6, due 2027-01-04) 元旦假期实际出行总量、铁路/民航旅客数
2. TO-FILL-2 (P3, due 2026-12-31) 各台跨年晚会最终节目单与官宣嘉宾
3. TO-FILL-3 (P3, due 2027-01-01) 贺岁档最终票房与《活久久》《沙丘3》首日票房
4. TO-FILL-4 (P4, due 2027-01-03) CBA 12-31/1-01/1-02 官方对阵复核与赛后比分
5. TO-FILL-5 (P4, due 2027-01-02) 全国新年登高实际参与人数与主会场实况
6. TO-FILL-6 (P5, due 2026-12-28) 年度听歌报告分享热度与官方热门歌曲榜
7. TO-FILL-7 (P7, due 2027-01-04) 真实读者来信与最佳 P8 作文（顺延 VOL.11）

## Gates (all measured this build)
- freeze baseline rc=0, 8/8 core SVGs byte-identical; core unchanged.
- freeze diff --strict-cjk rc=1 adjudicated (re-measured after round2
  fix): added CJK 3,615 chars =
  3,581 Hangul (Korean explanation layer) + 34 Han/book-title marks
  quoted in Korean notes （《活久久》《沙丘3》《如约》《原神》智/词元）;
  added Latin 168 rewrap fragments (pinyin, dates, VOL.10, CBA/AI);
  removed Han = footer/badge furniture + resegmentation only. Frozen
  Simplified core text unchanged (freeze diff zero for core text).
- p8 compare CLEAN: 150/150, missing=[] extra_count=0 uncertain=[]
  keydiff=[] (note-set equality). Registry level/type/key 150/150
  identical to core (AST extract).
- occlusion_audit 0 flags (selftest OK). boxtitle_check 107 titles /
  917 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal (initial P1
  calendar subtitle +8.7px defect shortened and re-verified).
  spill_sweep 39 boxes / 199 candidates, 0 SPILL. style_check rc=0
  (P8 min font 9.98pt ≥9.75, badges 135, no mismatches).
  pdf_edge_scan 0 TOUCH / 0 NEAR.
- Seam scan bidirectional (SVG run coordinates, whole book): 4,242
  junctions incl. Hangul↔Latin/digit/punct and Han↔Hangul both ways;
  advance-gap minimum −0.10 units (rounding, core-inherited), Hangul↔
  alnum junctions carry the 0.12em pad; P1 badge, P7 heads and full P8
  answers enlarged crops (scratch qc/) visually clean, no sticking/tofu.
- text.md internal-semantics grep 0 (standalone serif/sans, colour
  codes, font names, process words, build paths). English residue only
  proper names (Lucerna/CBA/AI/Token/BGM/QQ/Wikimedia Commons credits).
- PDF: pdfinfo both 8pp 1462.5×2025pt. pdftotext print=web
  byte-identical, 53,901 B, TO-FILL ×8 each. pdffonts both: Noto
  Serif/Sans CJK SC + KR only (no TC/JP), Newsreader,
  UnifrakturMaguntia; every font emb/sub/uni = yes/yes/yes.
  Render diff web vs print 72dpi mean 0.000338 ≤0.0005 (P1 0.001070
  large-image downscale, family-typical; q80 kept).
- P8 last answer baseline 1892.8pt (2523.7 units), footer rule 1947pt,
  no intrusion; answers 1–150 all printed (qc crop viewed).
- Visual: all 8 cards viewed — no overflow/overlap/tofu; badge pairing
  visible P1, footer pairing every page; captions match images; P4
  schedule incl. Jan 2 four CBA games; P6 chart outline bar to 225% +
  extension segments; shàitú visible P5.
- Dates/weekdays verified `date -d` Asia/Shanghai: 12-17 Thu, 12-21
  Mon, 12-26 Sat, 12-28 Mon, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-04 Mon, 01-05 Tue, 02-06 Sat.
- Fact calibres preserved in Korean notes: 퉁청 month-on-month
  超过225%/337%/325%/316%, 메이퉀 year-on-year 约+10%/75%/677%,
  去哪儿 约13倍 (core text), CCTV as of 12-17 box office 超10亿,
  登高 31 held / 2027 32nd, CBA 12-31 2 / 1-01 6 / 1-02 4 games;
  430+487=917; 337−325=12, 337−316=21 points; Q91 bound 100;
  2+4+3=9. Booking heat ≠ actual passenger flow.
- Images all CC0 (fireworks/shanghai/popcorn/mountain/phone/brush/
  writing.jpg + lucerna-moth.svg own brand), credits on page.

## Proofread record
Builder self-check round1 (proofread-round1.md): 8 fixes applied
(P1 calendar subtitle overflow, 周深 transcription 저우션, P7 three
English heads, P8 three English notes) and whole issue re-rendered.
Independent proofread round2 (proofread-round2-independent.md):
NOT FINAL, 5 findings — (1) 跨年夜 mistranslated 섣달그믐 밤 (lunar
New Year's Eve) at 8 logical places, all changed to 새해 전날 밤,
whole-book grep 섣달그믐 = 0; (2) P7 golden-sentence Korean restored
subject/object (연휴는 짧지만, 연차를 붙인 사람들이 길게 만들어요);
(3) Q14/Q115 notes narrowed 새해에는 → 원단 연휴에는; (4) Q90/Q91
percentage-point unit and syntax fixed (21퍼센트포인트 /
100%포인트 미만…); (5) freeze counts above re-measured after the fix
(3,615 = 3,581 Hangul + 34 Han; Latin 168). Explanation layer only,
frozen Simplified core untouched (Han deficit furniture-only, excess
only the 34 quoted chars). Whole issue re-rendered, all gates re-run
(FIX-LOG.md). Explicitly NOT FINAL. Awaiting a fresh full
independent proofread round.
