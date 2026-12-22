FINAL
# Proofread round 2 — independent (fr-zh-tw, VOL.10, 2026-12-22)
- 繁體原生：expl 309鍵與core/zh-cn同集、措辭台式（折扣季/近未來式/範例/主機/轉會窗/法國盃）；簡探針{}（SVG/text.md/ABSTRACT）；陸詞探針0命中。
- TC：SVG字體僅Noto Sans/Serif CJK TC（+Newsreader/DejaVu/Unifraktur）；distinct CJK 459，Sans/Serif TC cmap非TC均0；pdffonts print/web僅TC面、無SC/JP/KR。
- kinsoku：CJK視覺行332行（全1546行分欄）行首禁則/行尾開括0違規。
- freeze限定：content12/34/56/7/8、bslib4、dump_reg、run、assets5件與core-fr逐字節相同，僅expl/svglib/render不同；freeze diff rc0，新增CJK2705=講解層，新增Latin270為詞頭/數字/家具/P8重排碎片，無新法語核心文。
- .text.md完整：47,862B，Page1–8齊、Q150在、TO-FILL14；內部語義grep（serif/sans獨立行/hex/字體名/saved,/exercises so far/TOTAL/flow[/SOP/proofread/lint/scratch）全0。
- P8/答案：p8 compare CLEAN，note-set core121=版121、missing[] extra0 uncertain[] keydiff[150]；scratch副本dump_reg（未在版目錄跑run.py，QC在scratch qc/、無f前綴）150題編號1–150連續，頁分布10/15/18/18/17/18/12/42、A2 51/B1 76/B2 23，與core僅note143+#150 key不同（type簡體字為凍結核心內部欄位、不可見，text.md grep0）。
- occlusion：selftest OK，0 flags。
- TO-FILL：text.md/print/web各14，日期集與core逐項相同，未填。
- pdftotext：print=web逐字節相同47,984B；兩PDF均8頁1462.5×2025pt。
- 8頁看圖：逐頁全看，無溢出/重疊/壓頁腳/豆腐；P1配對徽章可見、每頁footer配對+第N版／共8版；圖P1 Arc/P2 Serre Chevalier/P3 galette/P4 Lens–PSG圖注與出處齊、與圖相符；TC字形正確。
- abstract合規：單行、無ASCII雙引號、繁體、含刊名/VOL.10/150道以本週話題為素材的練習題/A2–B2/2026年12月28日至2027年1月3日，無禁用句式。
- excerpt：與donor fr-en frontmatter逐字相同（含「férié : le」冒號前空格），exercises=150。
- 日期星期：TZ=Europe/Paris date -d核28 Mon/31 Thu/1 Jan Fri/3 Sun/6 Wed/18 Apr Sun與版面一致。
## 四SHA（複算=KIT）
- text 47,862B c7665374bc94b77e8ac1a756f762d3da36e4c213ef1ced2d6c471e79cf5703e0
- print 883,353B 3e82ea911244bf38470177d880a7ca44c5fc27a474b5f3843b849bbdc2ebab2a
- web 666,075B ae5ee168deaac4f194d3174be469565eee41e7916a1f3873a75d43f6293c13a2
- ABSTRACT 322B 2201ccc00936f02e3c633184197a40c5ea9f0748854a0818892835fcf45e8ed1
零問題。未改（除本報告）、未發布。
