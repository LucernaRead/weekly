FINAL
# Proofread round 3 — independent (2026-w53-pt-zh-cn, VOL.10)
- round2两条+fix2全关闭：ABSTRACT框架「以本周话题为素材的150道练习与答案，简体中文讲解，学葡萄牙语读巴西跨年周」合规、禁用表述0，限定词「预计超过10亿雷亚尔」在，1743雷亚尔；印刷答案注Q6/Q85/Q126三处1743雷亚尔（源content12/56/8各1处），葡语键/题干R$ 1.743保留，全仓「1.743雷亚尔」0。
- KIT实测数全真（自跑）：freeze added CJK 3,031/Latin 304、汉字节点Serif SC 299+Sans SC 278、boxtitle 20 titles/273 body lines、spill 31 boxes/73 OBSERVE、pdftotext plain 51,886B/-layout 105,954B。
- kinsoku全8 SVG视觉行0；SC非SC 0，pdffonts print/web仅Newsreader/UnifrakturMaguntia/Noto Sans+Serif CJK SC，无TC/JP/KR，繁体探针{}、假名/韩文/西里尔0。
- freeze baseline scratch副本8/8逐字节同（run.py未在版目录跑，QC scratch-proof3-pt-zh-cn/qc、无f前缀）；diff葡语零漂移（added Latin 304全CJK边界碎片/词头/家具/P8键重排）；限定词预计约250万/奖金预计超过10亿/busca网上搜索未预订/Q13住宿搜索/Q14旅行社销售/Q90有效票均在。
- .text.md完整（题干含完形/对话、金句出处Página 1–7、TOC Pág.2–8+徽章），内部grep（serif/sans/hex/字体名/saved/TOTAL/MODEL/flow[/SOP/proofread/lint/scratch/TODO/wrap/W53/葡语讲解残留）0，重复长行无。
- P8 compare CLEAN，note-set与核心150/150相等、missing=[] extra=0 uncertain=[] keydiff=[]；150答案逐题复核全对（49+32=81、差17、1743-1621=122≈7.5%、范文90词），编号连续，答案最小字号10.125pt双PDF。
- occlusion selftest OK、0 flags、NEW vs core 0；boxtitle 0 DEFECT/0 OBSERVE；spill 0 SPILL。
- pdftotext print/web逐字节同（plain 51,886B、layout 105,954B），双PDF各8页1462.5×2025pt；TO-FILL text/print/web各14、与KIT 13项一致。
- 8版逐版看图：无溢出/重叠/压页脚/豆腐块，徽章+页脚配对每版可见，图注与图相符（P1科帕卡巴纳/P2伊帕内玛/P3 Terreiro do Paço 1662/P5 Washoe Theater/P7科帕卡巴纳夜/P8科帕卡巴纳1927–1933），出处齐，讲解全简体。
- 日期星期TZ=America/Sao_Paulo date -d：12-28周一至1-3周日、1-4周一、1-5周二、1-11周一、1-18周一，与印刷一致。
- 四SHA复算与KIT/派单一致：text 51,458B 9092087c02023cb6273c78bfc39263d663bd2b0b7f905661b6a97ada1df6f41d；print 1,117,168B 2318e8ecb3214785ca13f61fa53e5d4459a3a09d7213715a7aeaf3ce6cda9402；web 782,900B e5388ad869719f2c5f852a840dd4be37cd1f34ab68d735986aeddfa8c04bcc6d；ABSTRACT 498B 2da7facf9e5356e0edd588f9b7dd9c4cf9e19a914768f2847e9ea438c6c06390。
