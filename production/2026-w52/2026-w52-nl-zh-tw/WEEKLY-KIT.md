# WEEKLY-KIT — 2026-w52-nl-zh-tw

荷蘭語目標 × 繁體中文讀者（講解層全繁中、台灣用語）。VOL.9，2026-12-21–2026-12-27。8 版，150 題。
狀態：自校完成（proofread-round1.md），待獨立校對；未宣稱 FINAL。未 insert/commit/push。

## 來源
- 核心版 core-nl（FINAL，proofread-round3-independent 零發現 2026-12-14）。荷語正文凍結逐字；講解層由核心中文講解層以台灣用語原生重寫，簡繁獨立、未由 nl-zh-cn 轉換。
- 核心四 SHA（實測核對）：text 49,537 B `0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40`；print 2,245,521 B `bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe`；web 833,579 B `fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507`；ABSTRACT 506 B `93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176`。
- 版目錄新建（無殘留）：core-nl 複製後移除核心成品。翻譯 map 253 條 / 503 處，兩階段驗證；自校修復 4 處斷行後重建重渲。

## 本版四 SHA（實測）
- text `2026-w52-nl-zh-tw.text.md` 51,945 B `8a54303048380c4abdb9bec912ce496572c99a3b0f4e983f0c4166e7a396c9b5`
- print `De-Lucerna-VOL9-nl-zh-tw.pdf` 1,138,843 B `9b852f205edf09b7b76506672f4609054a1e60193d24bc14ecaa6ba5ba99b54d`
- web `De-Lucerna-VOL9-nl-zh-tw.web.pdf` 950,694 B `0e07b6beee1478c6f5d02cf486a6df086f3c9550a9939d2100f2cd20ce1106e1`
- ABSTRACT `ABSTRACT.txt` 499 B `fb56a2bdb35a9e1d56fa79a48a5eb25aaec8c9ba207e2160531ed4bc34e14d46`（繁中單行，無 ASCII 雙引號）

## 計數（實測，run.py 登記表）
- TOTAL 150；A2 47 / B1 71 / B2 32；頁分布 10/18/18/18/18/18/12/38。
- 題型：完成句子 64、單選 45、詞彙配對 8、判斷對錯 7、造句 8、克漏字單選 13、翻譯 4、寫作 1。範文 92 詞。
- P8 答案最小字級 13.5 SVG 單位；末行基線 y=2548.72（實測 SVG）。
- flow 零 FLOW OVERFLOW / HEAD TOO WIDE 警告。

## TO-FILL（9 處印刷標記，與核心逐字相同）
T1 Serious Request 最終金額（12/24 20:00，NPO 3FM，P1）；T2 Belastingplan 參議院表決（12/15，eerstekamer.nl，P1+P6）；T3 Van Dale 年度詞（12/15，P2+P7）；T4 Top 2000 荷語歌數（12/14 全榜，nporadio2.nl，P3）；T5 荷甲第 17 輪後積分榜（12/20，eredivisie.nl，P4）；T6 NK 滑冰首日領先者（12/27，schaatsen.nl，P4）；T7 荷蘭飛鏢選手進第 3 輪（12/23，P4）。

## 門（實測）
- freeze baseline：核心重建 8/8 SVG 逐字節相同，核心 SVG 未被改動。
- freeze diff：added CJK 1,015 字全屬講解層重寫（map 可溯）；added Latin 24 條全為 CJK 鄰接 run 切分（逐條核對：de boete / NPO Radio 2 / rangtelwoord / tweede / tweeduizendste / F1×3 / PSV / hebben / meegezongen / Bohemian Rhapsody / VOL.10 / 答案行切分等），無新荷語正文。
- p8 compare：CLEAN，note-set 150=150 相等，keydiff=[137,138]（翻譯題中文答案）。
- occlusion_audit：0 flags（核心 0，NEW 0）；boxtitle_check：25 標題 0 DEFECT 0 OBSERVE；spill_sweep：0 SPILL（80 OBSERVE 為盒外正常文字）。
- ink-gap：相鄰 run 1,218 對，負間隙 0；右緣墨跡最大 1862 < 1885。
- PDF：print/web 各 8 頁；pdftotext 兩版逐字節相同（50,734 B）；字體僅 Noto Serif/Sans CJK TC + Newsreader + UnifrakturMaguntia，無 SC 面。
- 壓圖：flate_to_jpeg q80（print 5,473,916→2,328,691，再 font_dedup 4 家族合併→1,138,843；web 2,271,205→950,694）。渲染差（100dpi meanabs/255）：web worst 0.000293、print worst 0.000125，皆 ≤0.0005，未用 q85。
- 渲染：render.lock.d 原子 claim + owner.txt、記憶體門 ≥500MB（claim 時 1,292MB）、只釋放自有鎖。
- 日期星期 date -d Europe/Amsterdam 全核（見 proofread-round1.md）。
- 8 卡目檢全過（修復 P6/P7 標點孤行後重看該兩版）。

## 重建
```
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# text.md 由 scratch export_text.py 匯出（recording-stub，答案附錄自登記表）
# render.py + tools/webpdf.py 須在 render.lock.d + 記憶體門下跑
# flate_to_jpeg.py --quality 80；print 再 font_dedup.py
```
scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-nl-zh-tw/（map.json、export_text.py、render_driver2.py、各門 log）。
