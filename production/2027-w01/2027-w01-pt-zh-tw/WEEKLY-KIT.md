# WEEKLY KIT — 2027-w01-pt-zh-tw（core-pt fan-out，VOL.11），刊期 2027-01-04–01-10

狀態：已構建、渲染、全門綠；獨立校對 round2 1 處（P7 行首「。」）已修、
修後整輪自校零新問題；未定稿，待獨立校對 round3。
未 insert、未 commit、未 push、未動 index.json。

只譯講解層為繁體中文（台灣用法，獨立撰寫，未參照/轉換 zh-cn 版）；
葡萄牙語核心（文章、標題、題幹、選項、答案、事實、範文、14處 TO-FILL）
逐字不動，僅 Q150 答案註與家具/徽章譯出。參照版：2027-w01-pt-ja
（結構/翻譯範圍）、2027-w01-de-zh-tw（繁體家具字串）。趨勢：核心
hidden_files/w01/trend-pt.md（2026-12-28）；星期 date -d 核驗
（America/Sao_Paulo：01-04一…01-10日、01-11一、01-18一、02-01一、03-19五）。

Insert seed（構建員未做）：excerpt「Na segunda, 4, Portugal volta às
aulas e o mercado abre.」；exercises=150。

## 核心參照（構建前後只讀重算，與派單一致）
- text 50,685 B · 4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d
- print 686,802 B · e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150
- web 356,901 B · 83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86
- ABSTRACT 446 B · 424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5

## 規格
- SOP §1.1：1950×2700、新聞紙 #fbfaf6、書衣綠 #37402f、橄欖綠 #46581f、
  鵝黃 #f6e08e；Newsreader（拉丁）+ Noto Serif/Sans CJK **TC** 面
  （svglib _tc_index，_D5_READER=cjk，D1/D2 尾空格修復在核心版內）；
  UnifrakturMaguntia 刊頭 A Lucerna。
- 家具：VOL. 11　第十一期／每週葡萄牙語／2027年1月4日至10日／
  葡萄牙語週報　VOL.11　O RECOMEÇO　A POSSE　A TAÇA／徽章
  葡萄牙語正文　繁體中文講解 — 給繁體中文讀者的版本；頁腳
  A Lucerna　葡萄牙語週報 VOL.11　葡萄牙語正文　繁體中文講解；
  頁碼 第{n}版／共{total}版；講解前綴「講解 — 」。
- 8版，內容/題量同核心（P1 1–10…P8 113–150；A2 47/B1 72/B2 31；
  填空74/選擇49/詞彙配對12/造句7/改寫4/是非3/寫作1；範文80詞）。
  圖同核心6張 PD/CC0，繁體圖注，出處行不動。
- Print：CairoSVG + flate_to_jpeg q80 + font_dedup。Web：tools/webpdf.py
  + q80，文字層與 print 逐字節一致。

## 翻譯範圍
繁體：家具/徽章、頁腳/頁碼、「講解 — 」與全部詞條釋義（P2–P6 各5 +
P1 橋）、題幹說明/標籤（填空/造句/改寫句子/寫作/回答問題/
把詞和定義連起來）、題型名、P7 三橋、本週一詞釋義（P1+P7）、
你呢？（P2–P5）、圖注（P1/P2/P3/P5/P7/P8）、讀者來信標籤+披露、
答案表頭、150條答案講解（3條公式註語言中立不動）、ABSTRACT.txt。
葡語不動：文章、標題、欄目/框題、導讀副題、署名、題幹/選項、配對定義、
答案鍵（149/150；Q150註繁體）、事實框、易錯診所、範例信、金句+釋義行、
下期預告、範文、14處 TO-FILL 原樣。
Map：190條/427處替換（scratch map.json，gen_map.py + 兩階段
apply_map.py，全引號字串範圍）；源碼改動282行（全講解層）+ svglib TC 5行。
自校修3處行首標點（P3/P5圖注、P7披露改寫字句），重建重渲。

## Build / repro
版目錄 /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-zh-tw
Scratch /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-zh-tw
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
cp -r assets *.py <scratch>/build/ && (cd <scratch>/build && python run.py)
python <scratch>/export_text.py
sh <scratch>/render_driver.sh   # 鎖門：render.py + webpdf.py + flate q80 x2
python tools/font_dedup.py <scratch>/build/A-Lucerna-VOL11.pdf <out>
python tools/freeze.py baseline --build <core-pt> --core-svg <core-pt>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
渲染鎖原子 mkdir 取得兩次（2026-12-28T20:37:39Z avail 1454MB；
20:41:26Z avail 862MB，均 ≥500MB，owner.txt 驗自有後釋放，未碰他人鎖）。

## 量測
- run.py（scratch 拷貝）：TOTAL 150，零 FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE。
- freeze baseline 8/8 逐字節一致、核心未動；freeze diff：新增 CJK 2,892字
  =繁體講解層；新增 Latin 325串=CJK邊界重排碎片（源碼282行全講解層裁定）。
- p8 compare：CLEAN 150/150 missing=[] extra=0 keydiff=[]。
- occlusion_audit：0 flags（自檢6/6），NEW vs core 0。boxtitle：20題 0 DEFECT。
  spill_sweep：31框 0 SPILL（83 OBSERVE）。
- gates_core.py：13/17 PASS；4 FAIL 全為葡語家具字串預期
  （P1日期/頁腳頁碼/top-strip/讀者園地披露已譯繁體），非缺陷。
- pdftotext print=web=50,093 B 逐字節一致（cmp）；TO-FILL 14處。
  兩 PDF 8頁 1462.5×2025pt。pdffonts：Newsreader+UnifrakturMaguntia+
  Noto Serif/Sans CJK **TC only，無 SC**，emb/sub/uni 全 yes。
- 渲染差 vs raw：print q80+dedup 最差 0.000128 ≤0.0005；web q80 0.000482 ≤0.0005。
  P8 答案最小字 10.12pt；P8 非頁腳最低 bbox 底 1,904.3pt（頁腳 ~1,968pt）。
- 簡體專用字掃描：0。行首標點（視覺行）：0。8卡全看，徽章 P1 可見，
  無豆腐、重疊、壓頁腳。
- text 49,604 B · cda24806c922f982955afc5547e60d672c9bf15f13668f3e1b322229e7ce5192
- print 974,268 B · 8ec102a6283365141c405fd5c2d24c8feda177cc05fa715e3e7f000a63a32924
- web 788,920 B · 9693c94f1b3d2c538a625c4d362af6fa63ebc3e4f877f1111311c6ed52804cf5
- ABSTRACT 428 B 繁體單行無 ASCII 雙引號 · 602489f3f524d85f6100d9a51ef506ecf080f0dc8513f980b43b9293286ff36c

## TO-FILL（14處，原樣保留，截稿填，無答案依賴之）
P1：轉會期截止1或6二月；Benfica×Sporting 12/29；São Silvestre 12/31冠軍；
Mega da Virada 1/1號碼。P3：Cantar os Reis de Ovar 1/3、5、6時間。
P4：聯賽盃準決賽結果1/5、6；首批正式簽約；青年盃小組晉級；
12/29、31+1/2、3結果；洲際盃決賽+12月葡超；P4註摘要。
P5：玻璃屋城市+Big Day名單1/8。P6：就職典禮時間1/5；Mega號碼/得主/獎金。

## FIX（2026-12-28，round2 1 處）
P7 B1 橋「…foi、trouxe。日期總是…」斷行使「。」落行首；改為
「…foi、trouxe 等。日期總是跟著一起出現。」（content7.py:34，講解層
1 字，核心不動），scratch 重建重渲（鎖 2026-12-28T21:01:53Z
avail 1916MB，前台輪詢，驗自有後釋放）。全版行首標點複掃 0 命中；
整輪自校（8 版文本、150 答案、8 卡）零新問題。詳 FIX-LOG.md。
