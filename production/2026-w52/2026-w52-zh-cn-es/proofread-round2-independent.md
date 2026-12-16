# proofread-round2-independent — 2026-w52-zh-cn-es

VERDICT: FINAL（整轮零问题）

## 四 SHA 复核（sha256sum + wc -c 亲自复算，与构建方逐字一致）
- text 46,557B 792617834f9161548f21b59d738b4a0215b0bda95ca0a3d3ec1a7ef083ae2b67
- print 893,088B 0329806cb851449155d933fb800e7fcb313cc122667a57730bd510df5bf5c7ee
- web 742,894B 91310b10bfdc7ca5d8222b887a09028271c597f7b9f8ab9c6609d998b286eac8
- ABSTRACT 369B 79902742e871d79e85da703fe12e15fffdec6e33e872756a833f6dab12630a20
  （西语单行、无 ASCII 双引号、含刊名/VOL.9/日期/A2–B2/150 题/真实主题）

## 待裁决项裁定（通过，非问题）
- 页脚全西语 + 刊头徽章保留中文配对串：配对在刊头徽章以中西双语
  可见（简体中文正文　西班牙语讲解 — TEXTOS EN CHINO
  SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL），每页页脚以西语标注
  同一配对（TEXTO EN CHINO SIMPLIFICADO　EXPLICACIONES EN
  ESPAÑOL + Página N de 8），满足 SOP badge 可见配对 + 页脚标注
  配对；与 W51 同 slug 家具一致。P1 目检徽章不压蛾标/图框右缘，
  8 页页脚均不触边、不压正文。

## 零问题声明（全量逐项）
- 西语讲解层全文精读（8 卡 + text.md + 双 PDF 上核）：拼写/重音/
  性数/变位/标点无误；全版 tú，usted/vosotros 0 命中；英语残留
  0（Level/Photo/Notes 均已译）；小数逗号/千分点/序数（28.º、
  14.º día del 11.º mes lunar）正确。
- 限定未丢：328 元 desde el 24 dic.（298 hasta el 23 dic.）全版
  一致，P6 图注带 desde el 24 dic.；票房 Más de…al 10 dic.；
  Casi 70、Más de 6,3 millones、según el informe/no estadística
  oficial、Solo datos de práctica/no precios reales、abrió
  primero en esta lista、no es día festivo oficial en el
  continente、Espera el anuncio oficial、Úsala entre amigos；
  时态/情态/范围未弱化强化，讲解未加核心外事实。
- 键复核：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、
  Q122=B；150 题连续，Q84/85/90 题面限定在。
- TO-FILL-1..9 各恰 1 次、到期日同核心；读者园地披露完整
  （示例信非真实来信、截至 12-14 inclusive、顺延 VOL.10 不取消），
  VOL.10 卡面不断行；红线无中国国内/国际政治。
- CJK：freeze diff 新增 CJK 仅徽章西/班/牙各 1 + 每页全角空格 1
  （TOTAL 11），无繁体残留；pdffonts 双 PDF 仅 SC 面
  （NotoSerif/SansCJKsc / Lucerna…SC）+ Newsreader，无 TC/JP/KR；
  接缝断行目检无粘连/豆腐块。
- text 首行 ## 头版　Portada + VOL. 9 + 主题行齐，8 节标题西语
  副题齐，无残留行；KIT 实测数与复算一致。
- 日期星期 date -d（Asia/Shanghai）：12-16 周三、12-18 周五、
  12-21 周一至 12-27 周日、12-22 周二、12-24 周四、12-25 周五、
  12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。

## 门禁摘要（亲自重跑）
- occlusion_audit（selftest 过）：0 flags。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]（note-set 与核心相等）。
- boxtitle_check：56 titles / 628 body lines，0 DEFECT/OBSERVE/marginal。
- freeze diff：added CJK TOTAL 11（仅徽章+全角空格）。
- pdftotext print=web 逐字节一致，各 46,016B；pdfinfo 双 8 页
  1462.5×2025pt；8 卡逐张目检无溢出/重叠/压页脚，7 图注与图相符。
