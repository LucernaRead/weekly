# Proofread round 2 (independent) — 2027-w01-en-zh-tw (VOL.11)
FINAL — 整輪零問題（TO-FILL 6 處為設計內攜帶，不阻塞）。

## 範圍與方法
- 依 brief-proofreader.md + SOP 全文；text.md 全量精讀（2,639 行）、8 版卡逐版目檢、150 題答案逐題對題面/原文/圖表複核。
- 核心 core-en（Q115 wears 修正態）對照：freeze baseline/diff、p8 compare；事實對 trend-en.md + 承諾清單 en 條核；日期星期 `date -d`（Europe/London）新驗。
- 未改任何版文件、未發布、未 git；機械門在 scratch-proof-en-zh-tw-r2 跑，run.py 未在版目錄跑。

## 四 SHA 自算（與 KIT 及派單一致）
- text 58,075 B `e877c73cc36d54111c67adc2f6f49a07aea41fbbf9ca968543f9daa0585e40b0`
- print 937,014 B `7728a39efcfdbc929df4915347f290332de4150f67ecb4251add104f5f8d886c`
- web 719,680 B `5de4762ea23414ba875a973a295781a8495d28ae0b0fcfa24d2d6a16ba1d8a7f`
- ABSTRACT 327 B `774aafb8a816aa060349714f2c690b3eeea6b37f268a94291be05bc16bd44d9e`
- 核心四 SHA 自算亦全合 KIT：text `22b450cb…ff6e`（51,796 B）等。

## 內容核對
- 英文核心凍結：核心長英文行缺失逐字者僅 10 行，皆註解/圖說/說明層（已譯繁體）；文章、題幹、選項、範文（92 詞）逐字保留。金句 8 句各恰 2 次且出處版號正確。
- 答案 1–150 連續無缺重，級別 A2 60 / B1 68 / B2 22 與 KIT 合；逐題複核全對，含圖表數（346−228=118、32 場、18 國、1,157 人、31 天）與聯賽 5+4+1=10。
- Q115=wears（第三人稱單數）題面選項 A、答案、P7 Q110 crowd用wears 三處一致；Q150 開放題鍵已譯繁體。
- 講解層全繁體台灣用法（週報/學期/國定假日/護理師/盃賽/準決賽/雪梨/司諾克），簡體字探針零命中；詞條註解均帶繁體釋義，註解詞皆真出正文，無他語講解殘留；未參 zh-cn（KIT/SYNC 自述 + 用詞獨立）。
- 日期星期全合：1/3 Sun、1/4 Mon、1/5 Tue、1/6 Wed、1/7 Thu、1/8 Fri、1/10 Sun、1/11 Mon、1/17 Sun、1/25 Mon；12/25 Fri、12/26 Sat、12/27 Sun、12/28 Mon、12/30 Wed。
- 承諾兌現：W53 結果（Wham! 三連冠、Canada 7-3、Tribeca LOYAL、Boxing Day 七比分）已報；Honours 2027 P6 框 + TO-FILL T4；讀者園地編輯示例 + 無真實來信披露，承諾順延 VOL.12；下期預告在 P7。
- TO-FILL 恰 6 處（T1×2、T2、T3、T4、T5），text/print/web 一致，與 KIT 清單合，無答案依賴。
- 圖 6 張與核心 assets 逐字節相同，圖說繁體與圖相符，出處 PD/CC0 via Wikimedia Commons 逐圖標示。
- ABSTRACT 繁體單行、無 ASCII 雙引號、含刊名/分級/150 道練習框架，事實皆本期內容。

## 機械門（自跑）
- freeze baseline：8/8 SVG 逐字節一致，核心完整性 OK。
- freeze diff：新增 CJK 1,902 字＝繁體講解層；移除長拉丁字串皆講解/圖說/說明或重排碎片，無核心文章/題幹/鍵遺失。
- p8.py compare：CLEAN，76=76 noted，missing=[] extra=0 uncertain=[] keydiff=[150]（寫作鍵已譯，屬預期）。
- occlusion_audit：selftest OK，0 flags。boxtitle_check：30 titles / 310 body lines，0 DEFECT / 0 OBSERVE。
- spill_sweep：46 boxes，0 SPILL（209 OBSERVE）。
- pdftotext print=web 逐字節一致，各 48,281 B（>0）；兩 PDF 皆 8 頁、1462.5×2025 pt。
- pdffonts print/web：Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK TC 面 only，無 SC/JP/KR，emb=yes。
- 8 版目檢：無溢出/重疊/壓頁腳/豆腐，徽章（英語正文　繁體中文講解）P1 可見、頁腳每版在，CJK↔Latin 交界無吃空格，kinsoku 無異常。
- text.md 中「——出自本期第」「— 第」為匯出順序碎片，版面 P7/P8 實印完整，非印刷缺陷。

## 結論
FINAL。零問題；TO-FILL 6 處按設計到期填數，不阻塞定稿。
