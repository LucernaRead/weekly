FINAL — 0 问题
# Independent proofread round 3 — 2027-w01-zh-tw-fr (VOL.11, 2027-01-04–01-10)
2026-12-28. 核心句同步后全轮重校（SOP §8 + brief-proofreader.md）；只校对，未改文件（本报告除外）、未发布、未 git。
## 四 SHA 自算复核（与派单/KIT 一致）
- text 64527b9aeb1fb39ed30327101901f4619e1987f31d881f7bd08cce8618e64a6f / 50,403 B
- print 8d04c6e7b9b29d3ea3e4fa63f74299bdaffe27f1ed4a6893fde2e352dd92cebb / 1,102,221 B
- web cbd1dbe4809635599d481eda94272ad7699c41df3020081a104d89d18f11f233 / 904,851 B
- ABSTRACT d92771a51c8b165df6d258e5c651884584d0c7e16183cf17d2d2a4e4ea24ea3f / 550 B
- 核心 core-zh-tw text 4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d（修复后版，freeze 对它跑）
## 同步句核验
- P6 首段「比連假前多兩天、後多一天，共多三天」逐字在位（折行「後／多一天」），旧句「比連假前後各多一天多」全版 0 处。
- 算术自洽：連假 2/4–2/10，高鐵疏運 2/2–2/11，前多 2/2、2/3 两天，后多 2/11 一天，共多三天（10−7=3）。
## 全文精读（text.md 全量 + 8 卡逐版看图）
- 繁体台湾用法通篇（行事曆/訂票/實名制/試場/刈包/騎樓等），checks.py SIMP_ONLY_HITS []，无简体字形/大陆词汇混入；pdffonts print/web 仅 Noto Serif/Sans CJK tc/TC 面 + Newsreader 等，无 SC/JP/KR 面。
- 讲解层全法语（En français 注、Complète/Associe、图注出处、P8 答案简析、ABSTRACT），无英文讲解残留；报头徽章「繁體中文正文 / Texte en chinois traditionnel, notes en français」及每版页脚「Notes en français」在位。法语拼写/重音/性数/标点逐项核，无重复词、截断句。
- 8 版无溢出/重叠/压页脚/行首标点；照片与图注相符（資料照片+非实拍声明、CC0/PD 出处）；P4 时间轴点 1/5、1/9、1/10 与 P6 长条 7/10/11/21 与标注成比例（checks.py 图表 exact）。
- 本週金句 8 条逐字摘自本期文章、版号（p.1/2/2/3/4/5/5/6）正确；读者园地为编辑范例并明示延期披露，下期预告 VOL.12 在位。
## 答案与事实复核
- 150 题编号连续 1–150（自提取核验），分级 A2 44/B1 74/B2 32，逐题对题面/原文/图表复核无误；算术：10−7=3、21−11=10、2/1–2/11=11 天、1/23–2/4=13 天、18:00–23:00=5 小时、15:00→18:00=3 小时、1/4→1/10 隔 6 天、1/4→1/22=18 天、小寒 1/5→大寒 1/20=15 天；范文 126 字（120–180 内）。
- 日期星期 date -d（Asia/Taipei）核：1/3 週日、1/4 週一–1/10 週日、1/17 週日、1/20 週三、1/21 週四、1/22 週五–1/24 週日、1/23 週六、1/31 週日、2/4 週四、2/6 週六、2/7 週日、2/10 週三，与印刷一致。
- 事实对 trend-zh-tw.md 锚点核：台鐵東部 1/4、西部/高鐵 1/5 零時開賣及可訂範圍/付款期限、連假 2/4–2/10 七天、學測 1/5 09:00 查應考資訊（非看試場，1/21 14:00–16:00）、WinterFest 1/5 收官、網球 1/3–1/10 維園決賽 1/10、YOASOBI 1/9–1/10 大巨蛋實名票、小寒 1/5、尾牙 1/23、迪化街 1/23–2/4、寒假 1/21–2/10 共 21 天、馬拉松 1/17 名額 78,000，均相符，无编造。
## 机械门（本校对员重跑）
- freeze.py diff --strict-cjk（对修复后核心）：8 页 added CJK 0，rc 0。
- p8.py compare：CLEAN，150/150 noted，missing=[] extra=0 keydiff=[]。
- occlusion_audit.py（selftest fired）：0 flags，NEW vs core 0。
- boxtitle_check.py：46 titles、578 body lines、0 DEFECT/0 OBSERVE/0 marginal；spill_sweep：46 boxes、0 SPILL（158 OBSERVE，核心同类）。
- checks.py PASS（金句各 2 处、SIMP_ONLY_HITS []、P4/P6 图表 exact）。
- pdftotext -layout print vs web 逐字节一致，各 107,375 B；两 PDF 均 8 页 1462.5×2025 pts。
## 已裁定项（不作缺陷）
- TO-FILL 31（2026-12-27×4、2027-01-01×6、2027-01-03×9、2027-01-05×2、2027-01-10×10）与 KIT 清单一致，设计内、无答案依赖，不阻塞 FINAL。
- print 1,102,221 B 为 CJK 子集成本，已记 KIT，不阻塞。ABSTRACT 法语单行、无 ASCII 双引号、VOL.11/A2–B2/150 题、真实主题。
## 结论
整轮全量校对零问题 — FINAL。
