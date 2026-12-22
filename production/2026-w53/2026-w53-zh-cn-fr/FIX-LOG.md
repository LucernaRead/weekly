# FIX-LOG — 2026-w53-zh-cn-fr（round2 独立校对 NOT FINAL 修复）

日期：2026-12-22。只修+自校，未 insert/commit/push，未动 index.json，
未自认证 FINAL（须再做一整轮独立校对零问题）。

## 问题与裁决

proofread-round2-independent.md 唯一问题：P8 答案简析 Q58 印作
「31 éditions déjà tenues en 2026 ; 2027 sera la 32e.」，把自 1996
已办 31 届误定位在 2026 一年内（核心 already held by 2026）。

修复：content34.py Q58 简析改「31 éditions déjà tenues à ce jour ;
2027 sera la 32e.」，其余不动。改源 → run.py 重建（TOTAL 150，
A2 59 / B1 65 / B2 26，零 overflow 警告）→ dump_reg.py --textmd
重导出 → 持渲染锁重渲 print/web（claim 2026-12-22T14:50:27Z，
MemAvailable 1627MB ≥500MB，只释放自有锁；中间件
tools/scratch/fix-zh-cn-fr-q58，QC 抽帧在 qc/ 子目录、非 f 前缀）。

## 新四 SHA（sha256sum 实测）

- text 2026-w53-zh-cn-fr.text.md：283923e26a0eace6dd2213cd538adc3e7b9c4e88f2efb694fc5c94a11178d4aa（53,073 B）
- print Lucerna-VOL10-zh-cn-fr.pdf：43bc539063bb11e44632077544d2d36b4be0f66f0f62dbf23c7aa17ace2d890b（894,267 B）
- web Lucerna-VOL10-zh-cn-fr-web.pdf：14863dc471e9174478333c125ba45b621daa8176ce32c9cdf336d592aa64ab20（731,844 B）
- ABSTRACT.txt：54de5c8e454cc62671f95c819475f2de353f14430a28ec1afd2b06c43315fa37（578 B，未变）

## 自校全门（复跑全绿）

- freeze baseline 8/8 SVG 逐字节相同、核心未改；freeze diff
  --strict-cjk 新增 CJK 89 字全为家具配对串（P1 12、其余各 11），
  rc=1 为既裁定接受，无新目标语正文。
- p8 compare CLEAN 150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]。
- occlusion_audit（selftest 通过）0 flags，NEW vs core 0；
  boxtitle_check 62 titles / 673 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal；spill_sweep 39 boxes / 145 candidates，0 SPILL。
- style_check rc=0（P8 min 9.98pt，badge mismatches none）；
  pdf_edge_scan 8 页 0 TOUCH / 0 NEAR。
- .text.md grep：standalone serif/sans、色值、字体名、构建碎片
  （FLOW/OVERFLOW/HEAD/TOTAL/.svg/.png）、流标签、英文家具均为 0；
  「tenues à ce jour」1 处、「tenues en 2026」0 处；金句来源
  (p. 1/2/3/4/5/6/6/1) 8 条齐；TO-FILL 7 项（TO-FILL-1 两处、
  其余各一处）。
- print/web 均 8 页 1462.5×2025pt；pdftotext 逐字节一致各
  52,431 B，新句在、旧句零残留；pdffonts print NotoSerif/SansCJKsc
  + Newsreader + UnifrakturMaguntia，web Lucerna* 同族，无
  TC/JP/KR 面，全部 embedded/subset/unicode。
- 渲染差（72dpi web vs print）8 页均值 0.000406（P1 0.001609、
  其余 ≤0.000439），q80 保留。
- 报头裁图（qc/masthead-crop.png）：顶行三串无碰撞、日期串完整、
  徽章行在线下不穿字。8 卡逐张目检：无溢出/重叠/压页脚，图注与
  图面相符、Photo/CC0 齐；P8 下半裁图 Q58 新句单行完整
  「58. 31 – 31 éditions déjà tenues à ce jour ; 2027 sera la
  32e.」，答案末行 baseline y=2539.1px，页脚线 2596px 无侵入。
