# FIX-LOG — W51 PT core (VOL.8) — correção da rodada 2

- Data: 2026-12-07. Agente de correção: fix-pt-dec07.
- Base: `proofread-round2.md` (revisão independente, 2026-12-07 13:07–13:35 UTC),
  veredicto **NOT FINAL — 1 issue**. Nada mais foi alterado.

## 1. O erro

- P5, artigo «Fuvest: a redação foi sobre a mortalidade», 1ª coluna:
  impresso «São cerca de 31,7 mil convocados para **8.747 vagas** na USP.»
- O número oficial da Fuvest 2027 é **8.147** — «8.747» não existe em
  nenhuma fonte; é uma transposição de dígitos (8.147 → 8.747).
- Origem: o trend pool (`trend-pt.md`, item 8) já trazia «8.747 vagas»;
  a rodada 1 afirmou ter verificado «números Fuvest» e não apanhou o erro.

## 2. Verificação da fonte (feita por este agente, independente do KIT)

- Fuvest 2027: **8.147 vagas** — 4.888 ampla concorrência + 2.053 egressos
  de escolas públicas (EP) + 1.206 EP/PPI = 8.147.
  Total USP 2027: 11.147 (8.147 Fuvest + 1.500 Enem-USP + 1.500 Provão
  Paulista). Confirmado em várias fontes independentes nesta data
  (Biblioteca Jurídica SP, reproduzindo o comunicado da Fuvest;
  portaldasradios; sampanaweb; theinsider; aprovatotal — todas com a
  mesma decomposição 4.888 / 2.053 / 1.206). Soma conferida: 4.888 + 2.053
  + 1.206 = 8.147. ✓
- Nenhum exercício usa o número (ex. 72 pede só «convocados»); nenhuma
  chave muda. Nenhum outro fato foi tocado.

## 3. Alteração na fonte

- `content56.py:17` — única ocorrência de «8.747» nas fontes de produção
  (grep confirmado: 1 ocorrência): «8.747 vagas» → «8.147 vagas».
  Frase corrigida: «São cerca de 31,7 mil convocados para 8.147 vagas
  na USP.»
- `WEEKLY-KIT.md` §2 (P5): «8.747 vagas» → «8.147 vagas» (única
  ocorrência no KIT).
- `WEEKLY-KIT.md` §3 (correção menor, só documentação — o impresso já
  estava certo): o parêntese do texto modelo do ex. 150 atribuía as 100
  palavras a «placar 2 × 1 contado como um item», regra que daria 99
  (101 − 2). Regra correta, por separação por espaços menos o travessão
  isolado: 101 tokens − «—» = 100 palavras. Parêntese corrigido para
  «101 por separação por espaços, menos o travessão isolado «—», que não
  é palavra». O «100 palavras» impresso não mudou.
- NÃO alterado: `proofread-round1.md` (registro histórico da rodada 1 —
  cita o número errado como o que foi verificado então) e `trend-pt.md`
  (arquivo de pesquisa datado; origem do erro, mantido como trilha de
  auditoria). Nenhum outro arquivo de conteúdo foi tocado. TO-FILL do
  Multishow intacto.

## 4. Re-render (build 2)

- Trava (procedimento corrigido, comando único encadeado com `&&`;
  limpeza só se o `mkdir` tivesse sucesso): espera sem nunca tocar na
  trava alheia — fr (13:19:10Z) → nl (13:21:03Z) → zh-cn (13:24:52Z) →
  de-fix (13:31:22Z) → ja (13:35:11Z) → it-fix (13:38:44Z) → en-zh-cn
  (13:42:58Z) → it-fix (13:46:30Z) → fix-es (13:49:52Z) → pt-ru-fill5
  (13:52) → fanout-zh-tw-es (13:57:05Z) → fanout-zh-tw-de (13:59:59Z;
  PID do dono morto no restart do runtime ~14:00, trava órfã ~30 min; liberada por outro agente (novo detentor às
  14:30:29Z)) → fix-zh-cn-r2 (14:30:29Z) →
  zh-tw-en fanout (14:40:52Z) → fix-ko (14:45:27Z) → de-r3-fix
  (14:52:13Z) → nl (14:54:40Z) → zh-tw-it fanout (14:57:43Z).
  Tomada por `fix-pt-dec07` às **15:00:03Z** (trava livre, 1.519 MB
  livres, ≥500 MB exigidos). Log: `scratch-fix-pt-dec07/render-fix.log`.
- Print PDF: `A-Lucerna-VOL8.pdf` · **9.428.192 B** · 8 pp · 1462,5×2025 pt ·
  sha256 `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69` ·
  render 15:01 UTC.
- Web PDF: `2026-w51-pt-pt.web.pdf` · **935.690 B** · 8 pp · 49.551 bytes de
  texto · sha256 `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5` ·
  render 15:03 UTC.
- Trava liberada pelo dono (LOCK-RELEASED-BY-OWNER) logo após o render.
- Build anterior (rodada 2): print 9.428.192 B sha
  `b2d0573c70824c0abb5ad34612a21e928550e8f4dc92151dfa9024ad8f89e795`;
  web 935.701 B sha
  `9ba991e3469445163c45fd03e85f52375440381b7efadb7400fc178a533c51b8`.

## 5. Verificação no impresso (build 2)

- [x] `pdftotext` do novo print PDF, P5: «8.147 vagas» presente (1
      ocorrência). Frase exata extraída do print PDF:
      «São cerca de 31,7 mil convocados para 8.147 vagas na USP.»
- [x] Zero «8.747» no novo print PDF (0), no novo web PDF (0) e nas
      fontes de produção (`content*.py`, `svg/`, `WEEKLY-KIT.md` —
      as duas ocorrências restantes no KIT são o registro histórico
      desta correção; `proofread-round1.md`/`proofread-round2.md`
      citam o erro como registro da revisão, não como fato).
- [x] Print vs web `pdftotext` idêntico (simples e `-layout`),
      49.551 bytes cada, diff 0.
- [x] Card P5 visto visualmente (15:04 UTC): «8.147 vagas na USP.»
      na 1ª coluna; sem overflow, foto + legenda + rodapé intactos.

## 6. Portões (re-executados após a correção, sobre os SVGs novos)

- `run.py`: rc=0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150
  (A2 48 / B1 71 / B2 31), model words 100. Log:
  `scratch-fix-pt-dec07/run-fix.log`.
- `gates_core.py`: 17/17 PASS, FAILURES: none. Log:
  `scratch-fix-pt-dec07/gates-fix.log`.
- `freeze.py baseline`: 8/8 SVGs byte-identical. Log:
  `scratch-fix-pt-dec07/freeze-fix.log`.
- `p8.py extract --total 150`: 150/150. `p8.py compare`: CLEAN,
  missing=[] extra_count=0. Logs: `scratch-fix-pt-dec07/p8-*-fix.log`.
- `occlusion_audit.py svg`: 0 flags (selftest OK). Log:
  `scratch-fix-pt-dec07/occlusion-fix.log`.
- Print vs web pdftotext: idêntico, 49.551 bytes cada (simples e
  `-layout`, diff 0). Logs: `scratch-fix-pt-dec07/print-fix*.txt`,
  `web-fix*.txt`.
- P8 fonte mínima: **10,125 pt** (PyMuPDF, p. 8; máx. 34,5) — igual ao
  build 1; 8 pp em ambos os PDFs.
- Portões re-executados PÓS-render (logs `*-fix2.log`): gates_core 17/17,
  p8 extract 150/150, compare CLEAN, occlusion 0 flags, freeze 8/8
  (só p5 mudou de hash: `b0a63655c38dcd22…`; p1–p4, p6–p8 idênticos).

## 7. Export `.text.md`

- `2026-w51-pt-pt.text.md`: **48.277 B, 1.994 linhas** — exportado dos
  SVGs finais com `scratch-fix-pt-dec07/export_text_pt.py` (adaptado de
  `scratch-core-es-dec07/extract_text2_w51.py`: exportação por ordem de
  leitura a partir dos SVGs, fonte de produção). sha256
  `9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`.
  Contém «8.147 vagas» (linha 951) e 0 «8.747»; 1 TO-FILL (Multishow,
  como esperado). Nota: o core-pt não tinha `.text.md` antes — este é o
  primeiro, criado neste fix a partir do build 2.

## 8. Próximo passo

- Após este fix, uma NOVA rodada completa de revisão (rodada 3, SOP §8.4)
  é obrigatória sobre o novo render — este log não é um FINAL.
- Nada foi commitado nem enviado (commit/push fora do escopo).

---

# FIX-LOG — fan-out 2026-w51-pt-ja (2026-12-08)

Agente: fanout-pt-ja-dec08. Base: core-pt FINAL (round 3, 0 issues) + este FIX-LOG do core acima (histórico herdado por cópia; o fix «8.147 vagas» já estava no core e foi herdado sem alteração).

## 1. SVG p8 do core desatualizado (encontrado 2026-12-08, no CORE — não corrigido aqui, sinalizado ao coordenador)

- `freeze.py baseline` contra os SVGs entregues no core-pt: 7/8 — p8 DIFF (entregue `2e39c0054b2ecf68`, reconstruído `aba91276bff825bb`, que coincide com o hash de p8 registrado no KIT do core). O arquivo entregue foi escrito em 2026-12-07 15:18, depois do render + freeze da rodada 2 (15:01–15:03). A seção de chaves está malformada (281 elementos de texto vs 413 no rebuild; falta a linha `1. 16 —...`); `p8.py extract` não consegue analisá-lo — a primeira execução de `p8.py compare` falhou com PARSE_FAIL.
- Prova de que o arquivo entregue está desatualizado: o print PDF do core, p8 (pdftotext), contém `16 — «Vingadores` — a linha de chave do p8 reconstruído, ausente do SVG entregue.
- Precedente: pt-de teve o mesmo problema nesta semana e resolveu da mesma forma (freeze-shipped.log 7/8 vs freeze-true.log 8/8; p8-compare contra o `core-rebuild`, CLEAN).
- Resolução adotada: o core foi reconstruído a partir das suas próprias fontes em scratch `freeze-true/svg/` e todos os portões de referência rodaram contra esses (o core verdadeiro). O core-pt NÃO foi modificado. O coordenador deve substituir o `core-pt/svg/p8-avaliacao.svg` entregue pelo rebuild (ou re-congelar o core) antes que outro agente o use como referência.

## 2. Fix do type-check do ex. 150 (encontrado 2026-12-08, corrigido via mapa)

- Traduzir o tipo `Escreva` → `作文` quebrou `content8.py:139` (`if e_["type"] == "Escreva":`): o ex. 150 imprimia `150. Texto modelo abaixo — モデル文は下（100語）` em vez do `150. ✓ <nota>` do core. O `run.py` passou (sem overflow), mas a exportação de texto mostrou a linha errada do ex. 150.
- Fix: par de mapa `if e_["type"] == "Escreva":` → `if e_["type"] == "作文":`. Grep confirmou que este é o único ponto de código que compara um nome de tipo traduzido (`gates_core.py` não tem nenhum). O diretório da edição foi refeito a partir do core e o mapa completo de 206 entradas foi reaplicado com verificação de contagem. Após o fix, `p8.py compare` keydiff=[] e o three-way (b) é 149/150 com o ex. 150 como o artefato documentado do en-ja (impresso `✓`, chave do registro `Texto modelo abaixo`; o core analisa de forma idêntica).

## 3. Fixes da revisão do mapa (encontrados 2026-12-08, corrigidos via mapa, antes do build final)

Revisão visual completa de `map.json` (`map-review.txt`, 430 linhas) encontrou 5 itens, todos corrigidos no mapa e regenerados:
- Ponte B2 da P7: separadores «quando»・«se»・«quem» (pontos médios de largura total, no estilo da ponte).
- Nota 90: → `保健省はワクチン接種を促すメッセージをWhatsAppで送信。`
- Washoe → ワショー (legenda da P1).
- Roberto Carlos → ロベルト・カルロス (P1 semana dia a dia + P3).
- Sandy & Junior → サンディ＆ジュニア (ABSTRACT + P3 E VOCÊ).

## 4. Proofread rodada 1 (self, 2026-12-08)

Leitura completa de `2026-w51-pt-ja.text.md` (1333 linhas) — ver `proofread-round1-self.md`. Veredicto CLEAN, 0 issues, nenhum fix necessário desta leitura. Grep de resíduos (16 strings de mobiliário em português): 0 hits (o único «A manchete» é conteúdo do core, idêntico a core-pt content7.py:115).
