# FIX-LOG — W52 zh-tw-de round2 修复（2026-12-14 takeover）

前任 fixer 被 restart drain 中断。接手核查：content*.py（15:20–15:25
UTC）、text.md（15:26，50,762 B）、svg、cards 与 raw print
（15:40–15:41，7,974,625 B）已含全部 7 组修复；web PDF 仍为修前
SHA、print 未瘦身。故保留已改源码，全管线重跑验证 + 重渲 +
瘦身，不信旧产物。

## 逐项（PROOFREAD-round2.md 7 组 + 同类扫描）

1. P7 金句页码 `(p. n)` ×8 → `(S. 1/2/2/3/1/4/5/6)`。同类扫描：
   content*.py 无 `(p.` 残留。
2. 事实框 `-Datei` ×5 → Sonnenwende-/Lichter-/Bühnen-/Marathon-/
   Prüfungs-Fakten。无 `Datei` 残留。
3. P2 你呢？`Welches Geschenk fürchtest du zu ziehen?`（补抽签义）。
4. P3 gloss `mit einem Baum von über 22 Metern Höhe`；P8 注 32
   `HK-Baum: über 22 Meter hoch.`；注 127 `HK-Baum über 22 Meter
   hoch.`。
5. P4 `Die letzten acht Jungenteams: [TO-FILL 2026-12-20]. Verlauf
   bei den Mädchen: [TO-FILL 2026-12-27].` TO-FILL 逐字保留。
6. P7 `Vier Kontrastwörter: öffentlicher Feiertag, …`；P7 题 109
   注与 P8 注 109 `Hongkong sagt öffentlicher Feiertag.`（P2/P8
   注 16 的普通 Feiertag 语境正确，保留）。
7. P6 gloss `Der Schnellzug setzt 82 zusätzliche Züge ein
   (24.–28. Dez.), 74 zu Neujahr; die Taiwan Railway 111 und 139
   zusätzliche.`；P8 注 137/138 `HSR/TRA setzt 82/139 zusätzliche
   Züge ein.`；同类 P6 注 93–96、P8 注 125/128 均为 zusätzliche
   Züge 表述。P5 题 66 注与 P8 注 66 `Yonezu: erster japanischer
   Soloact im Dome.` 无 `JP-`、`Züge mehr` 残留。

繁中冻结层未动；核心 core-zh-tw 四 SHA 复算与派单一致，未改。
TO-FILL 19 处逐字保留（text.md `[TO-FILL` ×19，PDF 文字层同）。

## 重跑门禁（2026-12-14，日志在 scratch-fix-zh-tw-de）

- run.py TOTAL 150（A2 44 / B1 74 / B2 32；页 10/18/18/18/18/18/
  12/38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- checks.py PASS（8 金句各 2x、SIMP_ONLY_HITS []、图表值合）。
- export text.md 与前任逐字节同 SHA（确定性复现）。
- occlusion_audit 0 flags（阳性对照 fired）；boxtitle_check 46
  titles / 608 body lines / 0 DEFECT / 0 OBSERVE / 0 marginal；
  spill_sweep 0 SPILL（159 OBSERVE）。
- freeze diff --strict-cjk rc=1 ADJUDICATED PASS：added CJK 18
  全为德/語（徽章+页脚），edition CJK 字符集 − core = 空集；
  added Latin 460 = 德语讲解层。
- p8 compare CLEAN：core/edition 均 150 noted，missing=[]、
  extra=0、keydiff=[]。
- 渲染锁原子抢占 18:51:17Z（available 2,184 MB），render.py +
  webpdf.py 后释放自己的锁。瘦身 q80（print raw 7,974,625 →
  JPEG 5,745,333 → font_dedup 1,145,126 B；web raw 2,148,602 →
  JPEG 1,668,008 → font_dedup 913,264 B）。raw vs final 渲染差
  max print 0.00014 / web 0.000204 ≤ 0.0005，q80 过门、无需 q85。
- pdftotext -layout print vs web 逐字节一致（各 106,993 B）；
  raw vs final 两版文字层亦逐字节一致。两版均 8 页
  1462.5×2025 pt。pdffonts 仅 TC 面 + Newsreader/DejaVu/
  UnifrakturMaguntia，无 SC/JP 面。
- 8 张 cards 逐版目检：无溢出/重叠/压页脚，7 组修复处均入框。

## 新四 SHA

- text `686d5de18e4b405ee21b6b1d08cda3a59e4a7c7bb68dd0ed1a648bd17bf223cb` 50,762 B
- print `abb3072d224702c3a190beed4b935a8c47fa69705f2267167c74f8e1d6cbe1b5` 1,145,126 B
- web `9d6b9a2020e1ffa39b489251cdd0f5777bd11856aeb789817ea5a8f1a122b978` 913,264 B
- ABSTRACT `dfbb8f2e5651e775e25d1c3cddd310b534dc844113b7699728db6514ba123216` 536 B（未改）

NOT FINAL — 按 SOP §8.4 须再做一轮全量独立校对零问题方可定稿。
未 insert/commit/push，未碰 weekly-direct。

## round3 修复（2026-12-14，proofread-round3-independent.md 5 组）

1. P4 `vom Marathon zum HBL-Abschluss`；P7 对比词表末词
   `letzter Tag`（收官=最后一天，与 P8 注 110 Letzter Tag 一致）。
   同类：全版 Finale 残留 0（WTT Finals/Beide Finals 为真决赛，保留）。
2. P3 `Treffen mit dem Weihnachtsmann vom 23. bis 27. Dez. beim
   WinterFest in Hongkong, das an Heiligabend bis 1:30 Uhr
   geöffnet ist.`（1:30 附 WinterFest 冬日小镇，非见面会）。
3. P5 `Studierende lernen über Sonnenwende und Heiligabend
   hinweg, dann …`（时间贯穿，非学习关于）。
4. P7 题 111 注/P8 注 111 `Nicht nummerierte Sitze: keine
   Sitzreservierung nötig.`（仍须购票、不对号；keine Buchung 残留 0）。
5. P6 题 99 注/P8 注 99 `28 zusätzliche Züge nach dem
   Silvester-Countdown.`（Spätzüge/nach Neujahr 弱化残留 0；
   zusätzliche 全覆盖 82/111/74/139/28）。

同类 + zh-tw 家族 sweep：香港 25–27 frei（Verfassungstag/
Weihnachten，无 Boxing Day、未误 26 日）；連假 drei freie Tage；
NT$/HK$ 保留；故宫 Palastmuseum；八強 letzten acht Jungenteams；
答案 66 erster japanischer Soloact im Dome；台铁 Taiwan
Railway/TRA；öffentlicher Feiertag（P7+注 109）；圣诞大餐
Festmahl（平安夜后语境）；沙丘 Dune Part Three + Shaqiu/
Shaqiu Hanzhan；福袋 gloss 作 Geschenkkarten 安全牌语境无误译；
全/半马 Marathon/Halbmarathon 9.000/19.000。繁中冻结层未动，
TO-FILL 19 原样（text.md 与 PDF 文字层各 19）。

门禁：run.py TOTAL 150 零警告；checks.py PASS；occlusion 0 flags
（阳性对照 fired）；boxtitle 46/609、0 DEFECT；spill 0 SPILL
（161 OBSERVE）；freeze strict-cjk rc=1 已裁定（added CJK 18 全
德/語，added Latin 461）；p8 CLEAN keydiff=[]。渲染锁原子抢占
（available 1,287 MB），render+webpdf 后释放自己锁；q80 瘦身
print raw 7,974,756 → 1,145,258 B，web raw 2,148,720 →
913,384 B；raw vs final 渲染差 max print 0.000140 / web
0.000204 ≤0.0005，q80 过门、无需 q85。print/web 均 8 页
1462.5×2025 pt，pdftotext -layout 逐字节一致（各 106,887 B）；
pdffonts 仅 TC 面 + Newsreader/DejaVu/UnifrakturMaguntia，无
SC/JP 面。P3/P4/P5/P7/P8 cards 目检修复处均入框、无溢出压脚。
ABSTRACT 未改（德语单行、无 ASCII 双引号）。

新四 SHA：text e09a9c07b3028075cd807b2409c97a60f4cc694cd7cd0bf8afad002ab7f818ab
50,821 B；print ad5f335e28e5638a65c2611b3fbb98dda6a5e67e52dc6356bac4be118cf9b4fc
1,145,258 B；web 7476c0cad6f3c206426c39a1fe965cdfc800f1f44f36d2a521a23459fba5b903
913,384 B；ABSTRACT dfbb8f2e5651e775e25d1c3cddd310b534dc844113b7699728db6514ba123216
536 B。

NOT FINAL — 按 SOP §8.4 须全新完整独立校对零问题方可定稿。
未 insert/commit/push，未碰 weekly-direct。
