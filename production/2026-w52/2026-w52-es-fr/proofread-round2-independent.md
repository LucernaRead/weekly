FINAL — W52 es-fr (VOL.9, 2026-12-21 至 2026-12-27), independent proofread, zero findings.

# 独立校对报告 — 2026-w52-es-fr

## 范围与方法
- 先读 SOP、weekly-git/AGENTS.md、brief-proofreader.md、core-es KIT、本版 KIT + proofread-round1.md + SYNC-LOG.md。
- 全文精读 `2026-w52-es-fr.text.md`（2,042 行，8 版）：西语核心对照冻结核心、法语讲解层逐项对照正文；150 题答案逐题对题面/原文/图表复核；8 张渲染卡逐页目检；机械门自跑（输出在 /tmp/w52-esfr-proof，未改版目录任何文件，除本报告）。

## 四 SHA 复算（与派单/KIT 一致）
- text 54,838 B `e4d357e40dc08639bc91975156959ea8a3f98ddc1205330ea8c24d5e73b333a2`
- print 464,180 B `c24db70e04d8ab8733f2cccd9e717d85fa6ae7ce5e1bad0320cbfba232f1bb3e`
- web 281,081 B `fbdffdf3167c9b4f32867126c59f8c75cd2bc6f64c1417de6365fcb0658c4a1c`
- ABSTRACT 315 B `42d217eecbfce207d3ef87e60fdde72e7d0f94a4b582355c92943a0b49af33b5`
- 核心冻结复核：core text 53,052 B `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f`（print/web/ABSTRACT 亦与 SYNC-LOG 一致）；8 SVG SHA 与本版 KIT §7 逐一一致。

## 机械门（自跑）
- occlusion_audit：阳性对照 OK，0 flags。
- boxtitle_check：47 titles / 337 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- spill_sweep：38 boxes，0 SPILL（172 OBSERVE 为邻框文本，非溢出）。
- p8.py compare：core 150 / edition 150，CLEAN，missing=[] extra=0 uncertain=[]，keydiff=[137, 138]（仅两道西→法翻译参考答案，预期）。
- freeze diff：新增 CJK 9，全部 U+3000 家具空格，无汉字；新增 Latin 480（法语讲解层）。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 138（A2 42/B1 71/B2 25）错配 0，CJK 可见字符 0，P8 最小字号 10.12 pt。pdf_edge_scan：8 页 0 TOUCH 0 NEAR。
- pdftotext print 与 web 逐字节一致（各 55,810 B，cmp identical）；两 PDF 均 8 页；web 字体全部 emb/sub/uni，文字层完整。

## 内容核查
- 西语正文冻结：题号 1–150 连续（答案区 150 条齐全），TO-FILL 10 处与核心同序同文（逐条比对一致：P1×1、P2×2、P3×1、P4×4、P6×2）；29-N 只印状态（12-14 截稿宣告未完成、12-12 JEC 驳回 Vox CERA 申诉并下令宣告），不印任何党派官方席位。
- 讲解全法语原生：徽章 TEXTES EN ESPAGNOL / EXPLICATIONS EN FRANÇAIS、页脚 HEBDOMADAIRE ESPAGNOL VOL.9 + Page N sur 8，8 版齐；无中文讲解残留（P7 Marta 示例信的全角括号为冻结核心西语层原样，核心同）。
- 重点项：模态不弱化（se plantea → envisage/envisagent，P5 数字框与答案 65/79/128 一致）；截止含界（jusqu'au 31 déc. inclus、réclamables jusqu'au 22 mars 2027 inclus）；党团 dans les cinq jours（语义为五天内组建，答案 92 一致）；法语数字格式（400 000 / 125 000 / 15 304 空格千分、8,6 % / 42,7 % 小数逗号、百分比前空格）；日期星期 date -d Europe/Madrid 复核（12-21 周一至 12-27 周日、12-28 周一、12-31 周四、2027-01-05 周二、01-06 周三、2027-03-22 周一）与正文一致。
- 答案复算：176 = 350 绝对多数（176+174=350）；税 400 000−40 000=360 000、20%=72 000、到手 328 000；二奖到手 108 000；概率 1/100 000、每系列 15 304 奖；OCU +8,6%、pularda +72%、almejas +27%；调查数字逐数带机构（Milanuncios/Appinio 56%、Shopfully/YouGov 42,7%、OBS 31%/73%），明示不可拼。金句 8 句西语逐字（正文与 P7 各一次）+ 法语译文一行。
- ABSTRACT：法语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题与本期真实主题。
- KIT 为本版自有（es-fr 规格/实测/SHA），self-proof 报告 proofread-round1.md 在；text.md 8 版框题齐全（Portada/Vida/Cultura/Deporte/Juventud/A fondo/Lengua/Ejercicios y respuestas）。
- 8 页目检：无溢出、重叠、压页脚；图片与图注相符（P1 1890 版画 PD、P3/P5 编辑部线描已标注、P7 祈祷书 PD、P8 天鹅钢笔 PD）；P1 CINCO CLAVES 绿条为核心原设计，非遮挡。

## 观察项判断（不构成问题）
- P1 数字框法语注「205 séries ; 100 000 numéros」未译 1.807 奖金球：同框西语行完整印有「1.807 bolas de premios」，正文亦有「las 1.807 de los premios」；法语注为全版一致的缩略式注（同框 petits prix、2,87 milliards de prix 亦缩略），信息未丢失、未误译，不构成讲解缺失。保留未改，与 KIT §9 观察项一致。

## Verdict
整轮全量校对零问题：FINAL。
