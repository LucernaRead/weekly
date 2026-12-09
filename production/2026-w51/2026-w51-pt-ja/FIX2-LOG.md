# FIX2-LOG — W51 2026-w51-pt-ja (round-2 fix, 2026-12-08)

Agente: fix-pt-ja-q150-dec08. Base: `proofread-round2.md` (round 2, 1 issue
+ 1 non-blocking observation). Nada mais foi alterado. Nenhum commit,
push ou publicação (fora do escopo); core-pt não tocado; nenhuma outra
edição tocada.

## 1. Defeito (round-2, único problema — confirmado pelo coordenador)

- `2026-w51-pt-ja.text.md:1333` (Answers, Q150) imprimia
  `150. [B1] 作文 — Texto modelo abaixo (モデル文は下（100語）)` — a
  chave crua do registry em português exposta ao leitor japonês, sem ✓.
- Correto (igual ao impresso no PDF, que já estava certo):
  `150. ✓ モデル文は下（100語）`.

## 2. Causa raiz

- O export de texto (`scratch-fanout-pt-ja-dec08/export_text_fanout.py`)
  imprimia as 150 respostas com a mesma fórmula
  `{n}. [{level}] {type} — {key} ({note})`, sem ramo de questão aberta.
- O core (`core-pt/text.md:1984`) imprime
  `150. ✓ Texto modelo abaixo (100 palavras)` e o renderizador de
  respostas do PDF (`content8.py:139-140`) tem o ramo
  `if e_["type"] == "作文": txt = f"{n}. ✓ {note}"` — só o export não
  tinha o ramo equivalente. O PDF nunca esteve errado (P8 SVG e os dois
  PDFs já imprimiam `150. ✓ モデル文は下（100語）`); só o text.md
  estava errado.

## 3. Alterações na fonte

- `scratch-fix-pt-ja-q150-export-dec08/export_text_fanout_fix2.py`
  (cópia do export do fan-out, com o fix): ramo aberto adicionado —
  `type == "作文"` imprime `{n}. ✓ {note}`; os outros 149 imprimem a
  fórmula antiga. Nenhuma outra linha do script mudou.
- `content7.py:59` (Q112, observation non-blocking do proofreader):
  nota `«quando»＋未来形は接続法の«estrear»をとる` →
  `«quando»＋未来の接続法は«estrear»をとる` (só polish; resposta B e
  significado inalterados). A nota só aparece no P8 (respostas):
  grep confirma 0 ocorrências em `svg/p7-lingua.svg` e 1 em
  `svg/p8-avaliacao.svg` — por isso só o P8 foi re-renderizado.
- Não alterado: `content8.py` (o ramo ✓ já existia), core-pt, nenhuma
  outra edição, `WEEKLY-KIT.md`, `ABSTRACT.txt`.

## 4. Re-export do text.md (diff exato: 2 linhas)

- Re-export com o script corrigido; diff velho × novo
  (`scratch-fix-pt-ja-q150-export-dec08/2026-w51-pt-ja.text.md.OLD`):
  exatamente 2 linhas mudaram —
  - `:1257` Q112: `…未来形は接続法の…` → `…未来の接続法は…`
  - `:1333` Q150: `150. [B1] 作文 — Texto modelo abaixo (モデル文は下（100語）)`
    → `150. ✓ モデル文は下（100語）`
  - As outras 148 linhas de Answers e todo o resto do ficheiro são
    byte a byte idênticas.
- Registry keydiff vs core: `[]` (page/level/key, 150/150).

## 5. Re-render (só P8 mudou)

- `run.py`: rc=0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150
  (A2 48 / B1 71 / B2 31), model words 100. Log: `run-fix2.log`.
- SVGs: só `p8-avaliacao.svg` mudou de hash
  (`16822640…` → `a42995bf…`); p1–p7 byte a byte idênticas.
  Cards: só `p8-avaliacao.png` mudou (`d58271b2…` → `d615a847…`).
- Render sob a trava partilhada (`tools/render.lock.d/owner.txt`):
  esperou o detentor `fix-pt-es-q150-dec08` (5 tentativas × 5 s),
  tomou a trava às 23:35:16Z, libertou-a às 23:37:27Z. Memória
  disponível 1178 MB (≥500 MB exigidos). Log: `render.log`.
- Print PDF: `Lucerna-VOL8.pdf` · **12.761.019 B** · 8 pp ·
  1462,5×2025 pt · sha256
  `710786b6d55fafe8d5fc87fb25d5f24ee1a6d3fa89b3911b3873573406d43c97`.
- Web PDF: `Lucerna-VOL8.web.pdf` · **1.370.271 B** · 8 pp · 50.862
  bytes de texto · sha256
  `794b69b7e0d504eddfcf61b956b89228a8a2bec1fc8322f5882f4d0597f9aee5`.
- Print vs web `pdftotext` idêntico (simples e `-layout`), 50.862
  bytes cada, diff 0. Logs: `print-fix2*.txt`, `web-fix2*.txt`.
- P8 fonte mínima: **10,125 pt** (PyMuPDF, p. 8; máx. 34,5) — igual
  ao build anterior.

## 6. Verificação no impresso (build fix2)

- [x] Novo print PDF e novo web PDF: nota nova Q112 1 ocorrência,
  nota velha Q112 0, `150. ✓ モデル文は下（100語）` 1 ocorrência,
  `Texto modelo abaixo` 0.
- [x] `Texto modelo abaixo` continua só como chave do registry em
  `content8.py:111` (por desenho — a chave fica em português; o
  keydiff vs core é `[]`); 0 ocorrências em `svg/`, text.md e PDFs.
- [x] Nota velha Q112: 0 ocorrências em `content*.py`, `svg/` e
  text.md (as citações em `proofread-round2.md` são o registo
  histórico da observação, não conteúdo).
- [x] Card P8 visto visualmente: `112. B — «quando»＋未来の接続法は
  «estrear»をとる` e `150. ✓ モデル文は下（100語）` legíveis, sem
  overflow, rodapé intacto. Crops: `qc-p8-q112b.png`,
  `qc-p8-answers-br.png`.

## 7. Portões (re-executados após a correção, sobre os SVGs novos)

- `p8.py extract --total 150`: 150/150. `p8.py compare` vs o p8 do
  core reconstruído (`scratch-fanout-pt-ja-dec08/freeze-true/svg/`):
  **CLEAN**, missing=[] extra_count=0 keydiff=[].
  Logs: `p8-extract-fix2.log`, `p8-compare-fix2.log`.
- `occlusion_audit.py svg`: **0 flags** (selftest OK).
  Log: `occlusion-fix2.log`.
- `freeze.py baseline` (edição, a partir das suas fontes): **8/8**
  SVGs byte a byte idênticos. Log: `freeze-fix2.log`.
- `gates_core.py` NÃO foi re-executado: é o self-check do core-pt
  (mobiliário e explicações em português, leitor pt); não se aplica
  a este fan-out. Os portões aplicáveis ao fan-out são os três acima
  (freeze / p8 / occlusion), os mesmos que o agente do fan-out correu.

## 8. SHAs finais (4 ficheiros)

| ficheiro | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` (NOVO) | 52.010 | `b52f912bf88a37d6f188bf58c9341482d6a709a9a62eeb70ae8209800a009891` |
| `Lucerna-VOL8.pdf` (NOVO) | 12.761.019 | `710786b6d55fafe8d5fc87fb25d5f24ee1a6d3fa89b3911b3873573406d43c97` |
| `Lucerna-VOL8.web.pdf` (NOVO) | 1.370.271 | `794b69b7e0d504eddfcf61b956b89228a8a2bec1fc8322f5882f4d0597f9aee5` |
| `ABSTRACT.txt` (INALTERADO) | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

SHAs anteriores (para referência): text.md `85eb012e…` (52.047 B);
print `7d8ac4e1…` (12.761.027 B); web `14910de4…` (1.370.271 B).
Só o print PDF mudou de tamanho (−8 B, a nota Q112 mais curta);
o web PDF manteve 1.370.271 B com SHA novo.

## 9. Próximo passo

- Após este fix, uma NOVA rodada completa de revisão (round 3,
  SOP §8.4) é obrigatória sobre o novo render — este log não é um FINAL.
- Scratch deste fix:
  `hidden_files/w51/scratch-fix-pt-ja-q150-export-dec08/` (script
  corrigido, logs, SHAs antes/depois, crops de QC, cópia OLD do text.md).
