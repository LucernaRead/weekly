# FINAL — 2026-w52-pt-de 独立校对 round 3（2026-12-14）

完整一轮全新独立校对（怀疑视角）：SOP 全文 + brief + 本版
WEEKLY-KIT/FIX-LOG/SYNC-LOG + 自校 round1 + 独立 round2 先读；
8 卡逐版目检渲染成品；text.md 与核心逐行 diff 全文核讲解层；
150 答案逐题对题面/原文/图表复核；机械门自跑。零问题，FINAL。

## 四 SHA 复核（与派单/KIT 一致）

本版：
- text `2026-w52-pt-de.text.md` 50,717 B
  `5606224db131da09f80f8723e1d6885b25be42c1f44a80e79fbcb4a55abd4afc`
- print `A-Lucerna-VOL9.pdf` 963,172 B
  `e8c20a20b65e31c70ecb64ff104f962c506887be0a9e999463197236df464547`
- web `2026-w52-pt-de.web.pdf` 403,113 B
  `cb9689a49e418709d91f460f5b783eda361bcf64e711ec3b88e6d783366f97c3`
- ABSTRACT `ABSTRACT.txt` 460 B
  `3c123af193ea4200ab630e2760e5f0309876f1f0b9b51a80e0cd552032da3b17`

核心 core-pt 未改，四 SHA 复算与派单一致：text 51,695 B
`9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`；
print 960,965 B
`ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`；
web 400,870 B
`19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`；
ABSTRACT 407 B
`76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`。

## 前缺陷确认

P1 gloss 已修：`feriado prolongado — das lange Wochenende`
（卡 p1、text.md 第 87–91 行跨行），与核心「o feriado colado no
fim de semana」、P7 教学段三天定义、Q116 注
`Langes Wochenende: drei Tage` 一致。同类扫查：全版 text/svg/
ABSTRACT 无 `Feiertag am Wochenende` 残留；其余 feriado 相关德语
（P7 `Für die Pläne an den Feiertagen`、Q116）语义正确，无同类残留。

## 通过项

- **葡语冻结/同串映射**：text.md 与核心逐行 diff，差异全为家具/
  讲解/指令/答案注/图注德语层；文章、标题、题干、选项、配对定义、
  键、事实框、P7 教学段与易错诊所、范文、下期预告无改动。重点核：
  Q134 键仍葡语 `O Natal é na sexta, 25.`、Q146 注德语
  `Weihnachten ist am Fr., 25.`；P5 事实框第三条仍葡语
  `Em Portugal, as aulas voltam na segunda, 4 de janeiro.`
  （卡 p5 目检）、Q68 注德语 `Portugal: Schule ab Mo., 4. Jan.`。
  freeze.py diff：added CJK 仅 6 × U+3000（P1–P6 HINWEIS 后分隔），
  added Latin 415 条全为德语讲解层/重排碎片。
- **讲解层语义**（缺陷类逐项）：例子（P1/P7 chinelo/bota、P7 三桥
  例句 vou viajar/vai fazer calor/vão voltar、em/na 日期例）无误译；
  截止语义（bis zum Redaktionsschluss、Öffnet am 4. Jan., bis
  2. März、El Niño gesamt bis Feb.、葡语 apostas até as 22h 未动）
  准确；首次 vs 顺序（estreia = die erste Aufführung、16./17.
  非同日 Q80、Recife 居首 Q13）准确；模态（janela dürfen、
  pretendem/wollen、deve 等葡语正文未动）无弱化误导；德语数字
  格式（44,6 %、0,4 %、103,7 Milliarden、R$ 1 Milliarde、
  R$ 6,00、50.063.860、55.000、1 zu 50.063.860）正确，
  bilhão/bilhões 未误作 Billion。讲解全德语，无葡语讲解残留
  （葡语仅被讲解词/例句/标题）。
- **150 答案逐题**：编号 1–150 连续无缺重，页序 P1 1–10、P2 11–28、
  P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、
  P8 113–150，级别徽章与卡面一致；逐题对题面/原文/图表复核无误
  （含 79 % + 19 % = 98 %、差 60 点、44,6 %/35 %/0,4 %/103,7/250、
  1 em 50.063.860、88 dias、15 km/55.000、比较级 mais/menos、
  时态变位、配对 a–d）；Q150 Modelltext 实数 86 词，与注一致。
- **TO-FILL 2 处逐字**（卡 p4 目检 + 印刷文本计数恰 2）：
  `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
  与 `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`，
  与核心/KIT 清单一致，无练习依赖其结果。
- **P8 note-set**：p8.py compare CLEAN，core/edition 均 150 noted，
  missing=[]、extra_count=0、uncertain=[]、keydiff=[]。
- **几何门**：occlusion_audit 0 flags（selftest OK 六类全发，
  core 0，NEW vs core 0）；boxtitle_check 0 DEFECT / 0 OBSERVE /
  0 marginal（20 titles、230 body lines）。8 卡目检无溢出、重叠、
  截断、压页脚；图片与德语图注相符，出处齐全（CC0/Domínio público）。
- **徽章/页脚/家具**：刊头 `A Lucerna`、VOL.9、德语刊别与日期行、
  各页 `Seite n von 8` 页脚、A2/B1/B2 徽章均正确；目录页码与
  跨版引用（Página 2/3、Seite 7 Leserbriefe、Seite 8 Antworten）对。
- **日期星期** date -d（America/Sao_Paulo）核：2026-11-29 Sun、
  12-16 Wed、12-18 Fri、12-21 Mon、12-22 Tue、12-24 Thu、
  12-25 Fri、12-26 Sat、12-27 Sun、12-29 Tue、12-30 Wed、
  12-31 Thu、2027-01-01 Fri、01-04 Mon、03-02 Tue、03-20 Sat，
  与印刷一致。
- **PDF**：print/web 均 8 页、1462.5×2025 pt；pdftotext plain
  51,788 B 逐字节同，-layout 107,936 B 逐字节同；无
  TODO/FIXME/VOL.7/W51/U+FFFD 泄漏（唯一 VOL.8 为读者园地披露，
  VOL.10 为下期预告，均正确）。
- **ABSTRACT**：德语单行、460 B、无 ASCII 双引号，含刊名、
  Portugiesisch、A2–B2、150 Übungen 与本期真实主题（Sommerbeginn
  Mo. 21.、Weihnachten Fr. 25.、Panetone、Gramado、Lissabon、
  Encontro de Natal Copacabana、El Niño、Mega da Virada
  über R$ 1 Milliarde、Antworten Seite 8）。
- **KIT 本版**：WEEKLY-KIT 规格/测量/门结果/TO-FILL 清单与实测
  一致；自校报告齐（proofread-round1 自校、round2 独立、
  FIX-LOG F1–F4、SYNC-LOG）。

## 结论

FINAL：完整一轮零问题。本轮只读，未改任何文件（除本报告），
未 insert/commit/push，未碰 weekly-direct。
