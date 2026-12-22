# WEEKLY-KIT — 2026-w53-zh-cn-ja

- Edition: 2026-w53-zh-cn-ja（目标语简体中文，读者母语日语）, VOL.10, 2026-12-28（Mon）–2027-01-03（Sun）, 8 pages, 150 exercises (P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 59 / B1 65 / B2 26; 完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1, model 126 chars, requirement 120–180).
- Headline: 跨年夜全国在路上，南北两头热. Word of week: 拼假 pīnjià (P1).
- Status: independent proofread round2 NOT FINAL (6 items) fixed by fix agent, self-checked, awaiting a fresh full independent proofread round. NOT FINAL, NOT published (no insert/commit/push/index.json changes). See FIX-LOG.md.

## Core (read-only, unchanged, re-verified at end)
Core FINAL: core-zh-cn independent proofread round6 (2026-12-21), zero findings.
- text `2026-w53-zh-cn-zh-cn.text.md` 51,379 B `0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed`
- print `Lucerna-VOL10.pdf` 895,331 B `c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182`
- web `Lucerna-VOL10-web.pdf` 732,926 B `6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc`
- ABSTRACT.txt 418 B `c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830`

## Excerpt seed (zh-cn family, verbatim for publisher; exercises=150)
「12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。」

## Edition four SHA
- text `2026-w53-zh-cn-ja.text.md` 56,099 B `631ddfc67bdb1b6d563e4ad4e6219c3f3728acbde3a75dbf2479e3e244779f14`
- print `Lucerna-VOL10-zh-cn-ja.pdf` 1,167,319 B `9d846b08dae96c04d929db8b896e777361f39da78a57c663721f8b37c889662d`
- web `Lucerna-VOL10-zh-cn-ja-web.pdf` 1,004,979 B `9ede6f9f1604b887041777e99bf922ac858c283280a2f31fb3ee8802949a7b68`
- ABSTRACT.txt 851 B `42138776bc485fa54dc785872942e7707c870aa1167d02d56bbba5d47e60535d` (Japanese single line, no ASCII double quotes, contains 「今週の話題を素材にした150問の練習」; rewritten in round2 fix, see FIX-LOG.md item 3)

## Build method
- Sources copied from core (assets byte-identical, diff -rq clean); svglib.py = W52 zh-cn-ja dual-layer version (Method C: core SC face index 2, reader JP face index 0, in-band layer markers; kana always JP, Han JP only in reader layer). Furniture mirrors W52 zh-cn-ja slot, VOL→10 (gloss prefix 注釈｜, foot `Lucerna　简体中文周报 VOL.10　简体中文正文　日本語解説`, page `第{n}ページ／全8ページ`, badge `简体中文正文　日本語解説　簡体字中国語の本文、日本語の注釈` visible on masthead).
- Translation via scratch map.json (337 entries, 434 replacements, two-phase count-verified apply) + fix1–fix5 count-asserted scripts. Explanation layer fully Japanese; Chinese only as frozen core text / quoted headwords (marker-wrapped SC).
- Pipeline: run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE) → dump_reg.py --textmd → render under atomic lock (claimed 2026-12-22T03:56:58Z, MemAvailable 1192MB ≥500, released own lock only) render.py + webpdf.py → flate_to_jpeg.py --quality 80 → font_dedup.py. Raw print 8,872,951 B → q80 6,909,620 B → final 1,166,142 B; raw web 2,411,287 B → q80 1,892,545 B → final 1,003,800 B.
- Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python; tools in /home/hatch/workspace/weekly-git/tools/.

## Correction record
- P5 pinyin `shàitú`（晒图）, not core's `shàitu`: fixed in-map in explanation layer only, frozen Chinese untouched (same as zh-cn-it/nl/ru). text.md: shàitú ×1, shàitu ×0.

## TO-FILL (markers literal in text with due dates, results never pre-written)
1. TO-FILL-1 (P1+P6, due 2027-01-04) 元旦假期实际出行总量、铁路/民航旅客数
2. TO-FILL-2 (P3, due 2026-12-31) 各台跨年晚会最终节目单与官宣嘉宾
3. TO-FILL-3 (P3, due 2027-01-01) 贺岁档最终票房与《活久久》《沙丘3》首日票房
4. TO-FILL-4 (P4, due 2027-01-03) CBA 12-31/1-01/1-02 官方对阵复核与赛后比分
5. TO-FILL-5 (P4, due 2027-01-02) 全国新年登高实际参与人数与主会场实况
6. TO-FILL-6 (P5, due 2026-12-28) 年度听歌报告分享热度与官方热门歌曲榜
7. TO-FILL-7 (P7, due 2027-01-04) 真实读者来信与最佳 P8 作文（顺延 VOL.11；只有用户直接发送的真实来信才可刊登）

## Gates (all measured this build)
- freeze baseline rc=0, 8/8 SVG byte-identical to core baseline; core integrity unchanged.
- freeze diff --strict-cjk rc=1 adjudicated: added CJK 4,426 chars = Japanese explanation layer (pre-fix measured 4,398; the KIT previously recorded 4,406, an 8-char counting error corrected here; post-fix 4,426 after the 6-item fix lengthened notes); added Latin 169 rewrap fragments. SC-face census: JP nodes 753 / JP chars 4,375; JP-face simplified-only codepoints 0 (275 unique JP-face Han all Japanese kanji; 约/词/爱 etc. absent from JP face); SC added only furniture 简体中文正文 per page + badge + core-quote citations （同程/超级周末/词元/智/周深/『如约』） in notes; SC removed = footer page line + 英语讲解 badge etc. No frozen core text changed.
- p8 compare CLEAN: 150/150, missing=[] extra_count=0 uncertain=[] keydiff=[] (note-set equality, keys identical to core). Registry n/page/level/type/key 150/150 identical to core.
- occlusion_audit 0 flags (selftest OK). boxtitle_check 65 titles / 776 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep 39 boxes / 182 candidates, 0 SPILL.
- kinsoku: 445 reader lines, 0 violations. Junction scan both directions: 2,036 junctions, min gap −1.7 (P7 クン、→AI); negatives mostly −0.07…−0.1 rounding/core-inherited; worst spots + P8 all printed notes enlarged-crop visual check clean (fullwidth 、/。 ink is left-half, advance gap understates visual gap).
- text.md internal-semantics grep 0 (standalone serif/sans, colour codes, font names, process words). English residue only proper names (Lucerna/Wikimedia Commons/Token/Bilibili/photo credits).
- PDF: pdfinfo both 8pp 1462.5×2025pt. pdftotext print=web=raw byte-identical, 54,634 B. pdffonts both: Noto Sans/Serif CJK SC + JP only (no TC/KR), Newsreader, UnifrakturMaguntia; all embedded/subset/ToUnicode yes. style_check rc=0 (P8 min font 9.98pt ≥9.75, badges 135, no mismatches). pdf_edge_scan 0 TOUCH / 0 NEAR. Render diff web vs print 72dpi mean 0.000406 ≤0.0005 (P1 0.001609 large-image downscale, family-typical).
- P8 last answer baseline 2539.1px / 1904.3pt (same as core), footer rule 2596px.
- Visual: all 8 cards viewed — no overflow/overlap/tofu; badge pairing visible; captions match images; P4 schedule incl. Jan 2 four CBA games; P6 chart outline bar to 225% + extension segments; shàitú visible P5.
- Dates/weekdays verified `date -d` Asia/Shanghai: 12-17 Thu, 12-21 Mon, 12-26 Sat, 12-28 Mon, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon, 01-05 Tue, 02-06 Sat.
- Fact calibres preserved in Japanese notes: 同程 month-on-month 超过225%/337%/325%/316%, 美团 year-on-year 约+10%/75%/677%, 去哪儿 约13倍, 央视 as of 12-17 box office 超10亿, 登高 31 held / 2027 32nd, CBA 12-31 2 / 1-01 6 / 1-02 4 games; 430+487=917; 337−325=12, 337−316=21 points; Q91 bound 100; 2+4+3=9. P6: 全部出发 only published as 超过225%, bar drawn to 225% + extension; booking heat ≠ actual passenger flow.
- Images all CC0 (fireworks/shanghai/popcorn/mountain/phone/brush/writing.jpg + lucerna-moth.svg own brand), credits on page.

## Proofread record
Builder self-check (proofread-round1.md); independent proofread round2 NOT FINAL, 6 items (proofread-round2-independent.md), all fixed + re-rendered + self-checked by fix agent (FIX-LOG.md); explicitly NOT FINAL. Awaiting a fresh full independent proofread round.
