NOT FINAL
# Proofread round 2 — independent (2026-w53-pt-zh-cn, VOL.10)
- 问题1 ABSTRACT.txt:「读新闻学葡萄牙语」为禁用表述（应为「以本周话题为素材的150道练习」式），且「超过10亿雷亚尔」丢限定词「预计」（正文/Q117均为奖金预计超过），「1.743雷亚尔」葡语千分点在中文里应作1743雷亚尔。
- 问题2 WEEKLY-KIT.md 测量数为修复前旧数、与现文件不符：freeze added CJK 3,057→实测3,031、added Latin 305→304、汉字 Serif SC 节点305→299、boxtitle body lines 280→273、spill OBSERVE 78→73、pdftotext -layout 105,636B→105,955B。
- kinsoku: 全8 SVG视觉行扫描0（行首闭合标点/行尾开括号/纯标点行均0），初检10行改措辞后限定词未丢（预计约250万/奖金预计超过10亿/busca网上搜索未预订/Q13住宿搜索/Q14旅行社销售/Q90有效票均在）。
- SC: 汉字节点 Serif SC 299+Sans SC 278、非SC 0；pdffonts print/web仅 Newsreader/UnifrakturMaguntia/Noto Sans+Serif CJK SC，无TC/JP/KR；OpenCC繁体探针{}，假名/韩文/西里尔0。
- freeze: baseline scratch副本8/8 SVG逐字节同（run.py未在版目录跑，QC在scratch-proof-pt-zh-cn-ind/qc、无f前缀）；diff added CJK 3,031=简体讲解层，added Latin 304全为CJK边界碎片/词头/家具/P8键重排，无新葡语核心文本，葡语零漂移；Q134键「O feriado é na sexta, 1º.」葡语已恢复，P5 JANEIRO EM NÚMEROS事实框与核心逐字同。
- .text.md: 题干（含完形/对话）/金句出处（Página 1–7）/TOC页码+徽章齐；内部语义grep（serif/sans/hex/字体名/saved/exercises so far/TOTAL/MODEL/flow[/SOP/proofread/lint/scratch/TODO/wrap/葡语讲解残留短语）0，重复长行无。
- P8: p8 compare CLEAN，note-set与核心150/150相等、missing=[] extra=0 uncertain=[] keydiff=[]；150答案逐题复核对题面/原文/图表全对（49+32=81、差17、1743-1621=122≈7.5%、范文90词），编号连续，答案最小字号10.125pt。
- occlusion: selftest OK，0 flags，NEW vs core 0；boxtitle 20 titles/273 body lines/0 DEFECT/0 OBSERVE；spill 31 boxes/0 SPILL/73 OBSERVE。
- pdftotext print/web逐字节同（plain 51,889B、layout 105,955B），双PDF各8页1462.5×2025pt；TO-FILL text/print/web各14、与KIT 13项清单一致。
- 8版逐版看图: 无溢出/重叠/压页脚/豆腐块，徽章+页脚配对每版可见，图注与图相符（P1科帕卡巴纳/P2伊帕内玛/P3 Terreiro do Paço 1662/P5 Washoe Theater/P7科帕卡巴纳夜/P8科帕卡巴纳1927–1933），出处齐；讲解全简体（P4 Nota、P7诊所/金句葡语为核心原文、与pt-en先例同）。
- 日期星期 TZ=America/Sao_Paulo date -d复核：12-28周一至1-3周日、1-4周一、1-5周二、1-11周一、1-18周一，与印刷一致。
- excerpt donor pt-en逐字核对一致：「Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade.」exercises=150。
- 四SHA复算与KIT一致: text 51,461B 3d78d6fa182b9d5eff322c26f5acc6989dbab2496bbc922c90c98168043a5f3f；print 1,117,166B ade4c4e3719b34501292da79a0844a80d2696de6509dda73577d99d24ed06ced；web 782,896B 4f5a587d83cee0b983d12c4f1fa3872e2592ade9a118a8a13dbf31a2819a3bf6；ABSTRACT 432B df272006758badcda665eff0f87c600ebcd13452797cb1937a9c587700a449a5。
