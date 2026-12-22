# W53 ko-ja — Lucerna 韓国語週刊 VOL.10（韓国語本文・日本語解説）

状態: builder 自校完成、独立校対待ち。FINAL ではない。未発行（insert/commit/push/index.json 未変更）。

## 仕様
- 2026-W53、VOL.10、2026-12-28（月）〜2027-01-03（日）、8ページ、練習150問（P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38）。
- レベル A2 50 / B1 73 / B2 27。タイプ: 穴埋め48 選択問題52 組み合わせ16 文型変換4 文を作る8 正誤4 空所補充13 翻訳4 作文1。
- 見出し: 목요일 밤 종이 서른세 번 울리고, 금요일 아침 첫 해가 뜬다。今週の言葉 제야（P1）。モデル文161字（表示150–200字）。
- 核心 core-ko（FINAL、proofread-round4-independent）韓国語本文は逐字凍結。解説層のみ日本語ネイティブ書き直し（核心の簡体字解説は直訳していない）。
- 家具は W52 ko-ja 同スロット継承（VOL.9→10）: フッター「Lucerna　韓国語週刊 VOL.10　LUCERNA KOREAN WEEKLY　韓国語本文　日本語解説」、ページ表示「第{n}ページ／全8ページ」、訳注｜、タイプ名・指示名・練習指示文は日本語。
- 作文「正解は一つではありません。モデル文は下記。」は W52 *-ja 発行形。
- 用語: 제야=大晦日の夜、연휴=連続した休み（連休不使用）、신정=元日、설날=旧正月（ソルラル）、떡국=トックク（餅のスープ）、보신각=普信閣、간절곶=艮絶岬（カンジョルゴッ）、독도=独島、정동진=正東津、의사환자=医師が疑う患者（分母「外来患者1,000人あたり」明記）。
- Q137–139: 韓国語文→日本語キー（認可済み翻訳キー）。Q140: 日本語文「金曜日から日曜日までは3日間の連続した休みです。→ ___」→韓国語キー凍結。ko-de/ko-en 家族型と同型、裁定記録項目。
- insert種子（発行者用、未使用）: excerpt「12월 31일 목요일 밤, 보신각 종이 울려요. 자정에 서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요。」exercises=150。

## CJK分層・接縫
- 韓国語 KR面、日本語（かな・漢字・日本語約物）JP面。SVGフォント: Newsreader / UnifrakturMaguntia / Noto Serif・Sans CJK KR / Noto Serif・Sans CJK JP のみ。SC/TCなし。
- svglib: JP面ルーティング移植（W52 ko-ja）+ kern-off計測 + Latin→CJK pad 2.5% + JP→Latin pad 0.1em（en-ja型）+ kinsoku小書きかな追加。
- 接縫幾何スキャン全冊8334境界、advance負（<-0.5px）0件。P8全印刷note拡大裁図目検済み（scratch qc/）。

## 門（全て実測）
- run.py TOTAL 150、警告0（FLOW OVERFLOW/HEAD TOO WIDE/BOX TITLE TOO WIDE なし）。flow終端: P1-quiz y2491/2540、P2-feature y1535/1540、P5-ex y2402/2580、P8-keys y2488/2540。
- freeze baseline 8/8 byte-identical、core SVG不変。freeze diff rc0、追加CJK 3369字は全て日本語解説/家具/note、追加Latin 12件は全て核心Latinの再折り返し断片（MBC / TO-FILL断片 / 選択肢断片 / Stray Kids / H区）逐件裁定済み。韓国語本文の削除は練習指示文の日本語化（W52スロット）とQ137–140認可分のみ。
- p8 extract noted 150/150。p8 compare CLEAN missing=[] extra=0 uncertain=[] keydiff=[137,138,139]。
- occlusion 0 flags（core比NEW 0）。boxtitle 80 titles 0 DEFECT/0 OBSERVE。spill 0 SPILL（406 OBSERVE）。
- check_core gloss fails 0、P7金句8文逐字、orphan 0。check_gloss fails 0。
- 描画: render.lock.d 原子取得（自有のみ解放）、available 833MB/732MB（2回描画）。カード8枚全目検、P8 H区・note拡大目検。
- PDF: print/web とも8ページ 1462.5×2025pt。pdffonts KR+JPのみ（SC/TCなし、全埋込subset unicode）。pdftotext print/web 逐字一致 55,210 B、TO-FILL各14件。
- 圧縮: web/print JPEG q80、文字層逐字不変、100dpi描画差 print最悪0.000081 / web最悪0.000289（≤0.0005）。
- 最小フォント: P1–P4・P7 11.62pt、P5–P6 12.75pt、P8 9.98pt。P8最終非フッター基線1887.41pt（フッター1968pt、ページ高2025pt）。
- 日付曜日 date -d（Asia/Seoul）核済み: 12-28月〜01-03日、12-31木、01-01金、01-09土、01-10日、01-15金、02-04木、02-07日。
- .text.md 内部語義漏洩0、独立serif/sans行0、U+FFFD 0、TO-FILL 14件同値同序。
- ABSTRACT 日本語単行、ASCII二重引用符なし、「今週の話題を素材にした150問の練習」枠、事実は本号と逐項対照済み。

## TO-FILL（coreと等値同序、未予書14件）
1. P2 初日の出最終表 [TO-FILL 2026-12-31]
2. P2 DDPカウントダウン開始時刻 [TO-FILL 2026-12-31]
3. P2 初日の出短期予報 [TO-FILL 2026-12-29]
4. P3 受賞結果 [TO-FILL 2026-12-31]
5. P3 SBS演芸大賞開始時刻 [TO-FILL 2026-12-30]
6. P3 SBS演技大賞開始時刻 [TO-FILL 2026-12-31]
7. P3 MBC歌謡大祭典ステージ順 [TO-FILL 2026-12-31]
8. P3 SBS歌謡大戦二夜結果 [TO-FILL 2026-12-25]
9. P3 KBS演芸大賞MC確認 [TO-FILL 2026-12-26]
10. P4 バスケットボール結果 [TO-FILL 2026-12-31]
11. P4 Vリーグ公式対戦・時刻 [TO-FILL 2027-01-01]
12. P5 BTSライブビューイング残席 [TO-FILL 2026-12-29]
13. P6 月家賃税額控除・税法公布 [TO-FILL 2026-12-31]
14. P6 疾病管理庁インフルエンザ第51週数値 [TO-FILL 2026-12-24]

## 裁定・記録項目
- Q137–140翻訳方向（上記、家族型）。
- assets/flu.jpg は核心から複写・未印刷のまま（削除未認可、統括裁定項目）。
- 読者手紙約束は VOL.11 へ繰越（実手紙なし、P7編集部例文明示）—核心通り。

## 再現
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
cd 本ディレクトリ && $PY run.py && $PY dump_reg.py <scratch>/reg.json
$PY textmd.py . 2026-w53-ko-ja 2026-w53-ko-ja.text.md "Lucerna 韓国語週刊 VOL.10 — 大晦日の鐘・初日の出・3日間の連続した休み"
描画は render.lock.d 下で render.py + tools/webpdf.py、圧縮は tools/flate_to_jpeg.py --quality 80 + tools/font_dedup.py（print）。
