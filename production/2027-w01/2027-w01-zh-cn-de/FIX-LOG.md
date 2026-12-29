# FIX-LOG — 2027-w01-zh-cn-de round2 修复（2026-12-28）

依据 proofread-round2-independent.md NOT FINAL 7 项，逐项修德语讲解层；
核心简体层不动（freeze diff --strict-cjk 新增 CJK=0），简繁未互译，
TO-FILL-1..7 保留（版面 8 处）。未发布、未 git。

1. P8 F: keine einzige richtige Antwort → nicht nur eine richtige Antwort
2. P5 题: Termine für Junge → Jugendtermine
   （Termine für Jugendliche 溢出框 +29.5px，boxtitle DEFECT，改短名）
3. P4 Anm./词语卡/P8 答案61/62: Heimhalle→Heimspiel,
   Auswärtshalle→Auswärtsspiel
4. P4 赛程注: Paarungen laut amtlichem CBA-Spielplan
   → Paarungen am amtlichen CBA-Spielplan zu prüfen
5. P8 答案41: 6. Feb., Neujahrstag → 6. Feb., Tag des chinesischen Neujahrs
6. P7 B2: Eins zieht … eins gibt → Einer zieht … die andere gibt
7. P2 词语卡/P7 诊所: nicht am kältesten → nicht die kälteste Zeit

## 重建与机械门（全绿）
- run.py TOTAL 150（A2 59/B1 65/B2 26），零 FLOW OVERFLOW/HEAD TOO WIDE。
- freeze diff --strict-cjk 新增 CJK=0；p8 compare CLEAN 150/150 keydiff=[]；
  occlusion_audit selftest OK、0 flags；boxtitle 62 titles/643 body lines
  0 DEFECT/0 OBSERVE/0 marginal；spill_sweep 39 boxes 0 SPILL。
- 渲染持 render 锁（zh-cn-de-fix，avail 2536MB，完后只释放自有锁）：
  render.py + webpdf + flate_to_jpeg q80 + font_dedup。
  pdftotext print=web 逐字节一致各 49,401 B；均 8 页 1462.5x2025pt；
  pdffonts 仅 SC 面 + Newsreader + UnifrakturMaguntia，无 TC/JP/KR。
- P2/P4/P5/P7/P8 cards 目检无溢出/重叠/压页脚。

## 新四 SHA
- text 668c3bd5595619d72e586a4713a6db39eca807cee6aff6d92ed240c79e0b76bd (50,050 B)
- print fb193ad118fbe736abc3e1b3335f03f083e761f6db15c2b38075d4c4927bbb90 (881,235 B)
- web 88893db1bba9c6594b2201e91bc700e3581bfd3c016aeef151fc246e4ff5c1cd (718,904 B)
- ABSTRACT fa92fc2271976423ebef40a0a280468d2644305750df1325d3969f4b75699cb4 (455 B，未变)
