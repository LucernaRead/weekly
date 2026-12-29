FINAL — 0 问题（2027-w01-pt-it 独立校对 round 2，VOL.11，刊期 2027-01-04–2027-01-10）

## 范围与方法
- 读 SOP 全文、校对 brief、WEEKLY-KIT.md、proofread-round1.md、trend-pt.md、w53-promises.md（pt 条）。
- 全量精读 8 版可见文本（.text.md 1,838 行逐行），与核心 pt 文本逐行 diff；150 题答案逐题对题面/原文/图表复核；8 张 cards 逐版看图；机械门全部自跑（未在版目录跑 run.py，未改任何生产文件）。

## 四 SHA 复核（与派单/KIT 一致）
- text `2027-w01-pt-it.text.md` 50,546 B · f6376df6a05c920c40dc24d9ecb5245a62c126a907ef242d9df2f3b05a6353a4 ✓
- print `A-Lucerna-VOL11.pdf` 687,086 B · 728f57339e5f335fc67de4e56e942b2b347d72007e4edc05d1e4ef1464d282df ✓
- web `2027-w01-pt-it.web.pdf` 357,172 B · 718cf5f683989ac8f4eb9695d0d82f442db6c10d869494d93342f8719f9c4a9e ✓
- ABSTRACT.txt 502 B · 1863fccb155ad82d344c5dfe934e8dfed04940464c10e6adeaf53070ce18239e ✓（意大利语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题/本期真实主题）
- 核心基准：core-pt text 4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d 复算一致 ✓

## 文本与讲解层
- 与核心 diff：仅讲解层变更——意大利语家具/徽章（TESTI IN PORTOGHESE　SPIEGAZIONI IN ITALIANO，配对可见）、页脚/Pagina n di 8、P1 桥注 + P2–P6 共 25 条 Nota 释义、题型标签（Completa/Abbina/Forma la frase/Trasforma/Scrivi/Rispondi）、三条 P7 桥、E tu? 提示（P2–P5）、6 条图注、读者园地披露、答案头与 150 条答案简析；葡萄牙语核心（文章/标题/题面/选项/键/事实框/范文）未动，Q150 键注意大利语（Testo modello qui sopra）为唯一键面变更，与 KIT 自述一致。
- 意大利语拼写/重音/性数/变位/标点逐项无误，无葡萄牙语讲解残留（Nota — 前缀意葡同形，合法保留）；释义词（recomeço/período/janela/posse/rumor、saldos/etiqueta/agrupamento/rotina、fava/brinde/janeiras/folia/presépio、meia-final/penáltis/mata-mata/classificado、vitrine/confinamento/votação/vantagem/estreia、mandato/diploma/denominador/fatura）均真实出现在正文。
- 题号 1–150 连续无缺重（P1 1–10 … P8 113–150），级别徽章与目录/跨版引用（Páginas 4 e 6、Pagina 8 指向、P7 金句页码）一致；范文实测 80 词。

## 答案与算术复核
- 150/150 答案对原文复核无误（选择/填空/配对/变换/真伪/写作均含）；p8.py compare：CLEAN，150/150，missing=[] extra=0 keydiff=[]。
- 算术：51,79%−48,21%=3,58 点、合计 100%；R$ 1.743（+R$ 122，约 7,5%）；Mega 概率 1/50.063.860=C(60,6)；Copinha 128 队/32 组/192 场、 saldos 124 天/30 天、42 小时均与正文一致。

## 事实、日期、承诺
- 日期星期 `date -d` 核验：2027-01-04 周一 … 01-10 周日；29/31 Dec、1/11/18 Jan、1 Feb 星期与正文/意大利语简析（lunedì 4 … sabato 9）一致。
- 事实与 trend-pt.md 对照无出入：葡返校 4 Jan/第二学期至 19 Mar、转会窗 4 Jan 开（国内期限 1 Feb vs FIFA 6 Feb 分歧已印）、巴西总统 5 Jan/州长 6 Jan 就职（EC 111/2021）、Taça da Liga 5/6/9 Jan 20h15 Leiria、Copinha、Dia de Reis/bolo-rei/Folia、saldos 规则、BBB 27 Casas de Vidro 8–10 Jan/11 Jan 首播、ENEM 18 Jan/Sisu 19–23 Jan；无国际政治内容。
- 承诺兑现（pt 条）：返校、转会窗正面报道 ✓；读者园地无真实来信——P7 印编辑示例+意大利语披露、承诺顺延 VOL.12，未编造来信 ✓；P7 金句均摘自本期文章 ✓；下期预告 VOL.12/VOL.13 日期无误。
- TO-FILL 14 处与 KIT 清单逐项一致、与核心原文一致，按已定裁决为设计内，不阻塞 FINAL。

## 机械门（自跑）
- freeze diff：added CJK=1（U+3000 徽章分隔，按裁决合法，无汉字新增），added Latin strings=398（讲解层）。
- occlusion_audit：0 flags（selftest 6/6），NEW vs core 0；boxtitle_check：20 titles 0 DEFECT；spill_sweep：31 boxes 0 SPILL（67 OBSERVE）。
- pdftotext print = web = 51,540 B，cmp 逐字节一致；两 PDF 均 8 页 1462.5×2025 pt；pdffonts 全部 embedded/subset/unicode。
- 8 版看图：无溢出/重叠/压页脚/截断；6 图（Terreiro do Paço 1662、Ipanema/Leblon、Folia de Reis、Washoe Theater、Copacabana 夜、Copacabana 1927–1933）图注与图相符、出处（Wikimedia Commons，PD/CC0）齐全；P6 图表条形与 51,79%/48,21% 相符。

## 裁决
整轮全量校对零问题：FINAL。TO-FILL 14 处待到期填数（设计内，不阻塞本裁决）。
