# SYNC-LOG — W53 ko-ja builder
- 核心 core-ko を複写して版ディレクトリ新設。核心専用ファイル（KIT/proofread/text.md）は scratch core-copies/ へ移動。
- 翻訳map: 252項目・484リテラル置換+5断片、二段階核数（零件で中止・無書込）後に最長優先適用。map.json は scratch。
- 経路修正（count断言置換のみ）: content*.py OUT、render.py BASE、check_core/check_gloss ED を版ディレクトリへ。訳注接頭辞置換。
- svglib JP分層移植（W52 ko-ja）: _jp_index/_JP/_is_jp、serif_jp/sans_jp面、SC除去。
- 接縫修正1: kern-off計測 + Latin→CJK pad 2.5% + kinsoku小書きかな（境界スキャン負169→0）。
- 接縫修正2: JP→Latin pad 0.1em（P8 H区「下に161字」目検）。再構築・再描画・全門再走。
- .py源の改変は全て exec Python 置換スクリプト count断言。append_answers.py 不使用。一プロセス一版。
- 描画ロック: 2回とも原子mkdir取得・owner.txt記録・自有確認後解放。available 833MB / 732MB。
- 未発行: insert/commit/push/index.json 変更なし。
