# NOT FINAL — 2026-w52-pt-ko 独立校对 round3

全量：8卡逐张目检，韩语层逐条对 core-pt（content12/34/56/7/8 +
bslib4 行对行 diff），150题键/注逐题核，机械门自跑。未 insert/commit/push。
四SHA实算与派单/KIT全同：text 90fcb01f…54,513B；print
84599661…1,027,116B；web q80 c4813087…777,990B；ABSTRACT
1cfc7d84…560B。TO-FILL 2，与核心逐字同（P4两处）。
门：p8 CLEAN 150/150 keydiff=[]；occlusion 0（NEW 0）；
boxtitle 0/20题437行；spill 0 SPILL/84 OBSERVE；
freeze 新增CJK 3,406/Latin串294，与KIT同；
print/web各8页，pdftotext各54,640B逐字节同（cmp OK）；
pdffonts仅 Newsreader/UnifrakturMaguntia/Noto CJK KR面，无SC/TC/JP；
junction扫描691处/min −0.77pt，与KIT同，负值均为助词bbox伪报，
卡上墨迹分离。date -d：2026-12-21周一、12-25周五、2027-01-01周五、
01-04周一，与南半球夏日圣诞/夏始12-21/圣诞周五锚点一致。

前轮5项复验全过：1) text首行刊名/VOL.9/主题齐；
2) 8页页脚「해설은 한국어」空格正常；
3) 交界 voltar. 부정사/tiver. 시각/«quem» 뒤에는/Theater 객석/
começar 현재형类全版分离，无粘连；
4) 来信披露 당신+编辑示例+无真实来信+우수 작문未到+VOL.10+
新主题«새해 첫 주»五件齐，당신全版一致（여러분 0处）；
5) 答案注句末句号齐（Q102/104/108/112/149，碎片注从核心体例）。
韩语层限定复核无误：范围/分母/情态/总数/月份/期限、
연휴/학년도/최소 베팅/입장료 없이 무료、金句/당신은요/接续短串，
无核心外事实添加。text页眉韩语、无英文stub；ABSTRACT单行韩语、
无ASCII双引号。8卡徽章/页脚对图、右缘、孤标点、VOL.9/10断行无误。

## 问题清单（1项）
1. WEEKLY-KIT.md:126-140 SVG sha256两组并列：p1-p8首组与实算全同，
   其后又列p2-p8第二组（d97e1aae…起）与现行SVG不符，为修复前旧值
   未删。应删第二组，仅留首组。版面/PDF/text/ABSTRACT本身零问题。

结论：NOT FINAL，仅KIT旧哈希组待删；删后四SHA不变。
