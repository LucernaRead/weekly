# NOT FINAL — 2026-w52-pt-ko 独立校对 round2

全量读 text.md/ABSTRACT/KIT/map-ko(200条) 对 core-pt，8卡逐张目检，机械门自跑。
四SHA与派单全同：text fe58fd60…54,348B；print ca72522c…1,026,923B；
web 13149374…777,538B；ABSTRACT 1cfc7d84…560B。TO-FILL 2逐字同核心。
门：p8 CLEAN 150/150 keydiff=[]；occlusion 0；boxtitle 0/20题427行；
spill 0；freeze 新增CJK 3,396/Latin串294 与KIT同；map计数200/427实测同；
print/web各8页、pdftotext各54,565B逐字节同；pdffonts仅KR面；
日期 date -d：2026-12-21周一、12-25周五、2027-01-01周五、01-04周一。
讲解层语义/限定/연휴/학년도/최소 베팅/입장료 없이 무료/150题答案逐题核无误，
除下列问题外零发现。未 insert/commit/push。

## 问题清单
1. text.md首行 `# 2026-w52-pt-ko` 仅slug，缺刊名/VOL.9/主题（应如
   A Lucerna 포르투갈어 주간지 VOL.9 — …主题…）；同族zh-tw版已有正题。
2. 8页页脚均渲染为「해설은한국어」吃空格（源串为「해설은 한국어」），
   与同行「본문은 포르투갈어」间距不一致，韩语空格错误，须修渲染后重渲。
3. CJK↔Latin交界吃空格/句号（卡上目检，源串本有）：P7「vão voltar부정사는」
   （应 voltar. 부정사는）、「tiver시각은」（应 tiver. 시각은）、
   「«quem»뒤에는」；P5图注「Washoe Theater객석」；P8多处
   「começar현재형/terminar과거형」类动词+韩语名词粘连。须全版扫交界修复。
4. P7来信披露：称呼用「여러분의 편지」，与全版person「당신」
   （E VOCÊ?四处）不一致；且披露只有编辑示例+无真实来信+우수 작문
   未到+VOL.10，缺新主题（只说 보내세요/다음 주에 만나요）。
5. P8答案注句末标点不一致：Q104「…Papai Noel입니다」、Q108
   「…가까운 미래입니다」、Q149「감사 인사」均缺句号，其余注有。

结论：NOT FINAL，修1–5后整期重渲并从头再校一轮（SOP §8.4）。
