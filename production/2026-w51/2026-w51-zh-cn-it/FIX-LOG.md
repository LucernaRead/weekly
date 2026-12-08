# FIX-LOG — 2026-w51-zh-cn-it

## D2 port (build 1, before first build)

Ported verbatim from `core-ko/svglib.py` (2026-12-07 block: trailing-space
runs advance by unkerned width) into the edition `svglib.py`, after the D1
block. Diff vs core svglib: only the 16-line D2 insertion; file parses OK.

## FIX-1 (build 1 → build 2): P7-b2 head too wide + P8 keys overflow

Build 1: `HEAD TOO WIDE [P7-b2]` (436.1 px vs 422.5 limit) and
`FLOW OVERFLOW [P8-keys]` ×2 (keys flow ended y=2589 vs bottom 2560).

- P7-b2 head: `B2　十个词，一张快照　Un'istantanea` →
  `B2　十个词，一张快照　Istantanea` (398.2 px, fits).
- 11 P8 key notes shortened so every key line fits on one line at 13.3 pt
  (each verified with `svglib.wrap` before applying; all notes stay >12
  chars and accurate). Old → new:
  - Q14: `Il 5 gennaio è la cerimonia di apertura del Festival del Ghiaccio e della Neve, non l'apertura del parco.` → `Il 5 gennaio è la cerimonia del Festival, non del parco.`
  - Q3/Q9: `Le prevendite hanno superato i 100 milioni di ¥ entro il 5 dic., ore 21:06.` → `Prevendite oltre 100 milioni di ¥ entro il 5 dic., ore 21:06.`
  - Q11: `Il Mondo di Ghiaccio e Neve copre 1,25 milioni di m², il più grande finora.` → `Mondo di Ghiaccio e Neve: 1,25 milioni di m², il più grande.`
  - Q59: `Pechino gioca quattro partite questa settimana (14, 16, 18, 20 dic.).` → `Pechino gioca quattro partite (14, 16, 18, 20 dic.).`
  - Q115: `Il 5 gennaio è la cerimonia del festival, non l'apertura del parco.` → `Il 5 gennaio è la cerimonia del festival, non del parco.`
  - Q4: `Avengers 4 ha incassato 4,406 miliardi di ¥ in Cina continentale.` → `Avengers 4: 4,406 miliardi di ¥ in Cina continentale.`
  - Q111: `La sua assenza ha acceso il dibattito; le liste non sono unanimi.` → `Assenza dibattuta; le liste non sono unanimi.`
  - Q60: `Il 20 dic., le donne del Beijing Shougang ospitano lo Zhejiang.` → `Il 20 dic.: Beijing Shougang (donne) ospita lo Zhejiang.`
  - Q107: `Creator stranieri che condividono video di shopping in Cina.` → `Creator stranieri: video di shopping in Cina.`
  - Q38: `La Settimana delle Stelle tocca Hangzhou, Pechino e Haikou.` → `Settimana delle Stelle: Hangzhou, Pechino e Haikou.`
  - Q112: `La decima parola di moda: il risveglio del DNA cinese.` → `La decima parola: il risveglio del DNA cinese.`
- Build 2 result: rc=0, zero warnings, TOTAL 150, P8 keys end y=2476
  (84 px margin).

## FIX-2 (build 2 → build 3): P1 press line spill

Spill sweep on the build-2 render found 1 SPILL (core: 0): P1 press line
last line `orari sono ora di Pechino.` ended y=1364.3, 6.3 px below its box
bottom (1358.0). Shortened the Italian press line from 5 to 4 wrapped lines
(18.5 pt, width 378.5):
`Chiusura: 7 dic. Le finali di e-sport finiscono il 13 dic.; la data di apertura del Mondo di Ghiaccio e Neve è da confermare — risultati da aggiungere prima della chiusura. Tutti gli orari sono ora di Pechino.`
→
`Chiusura: 7 dic. Finali e-sport: 13 dic.; apertura del Mondo di Ghiaccio e Neve da confermare — risultati prima della chiusura. Tutti gli orari sono ora di Pechino.`
Last baseline 1364.3 → 1339.3 (18.7 px clear of the box bottom). Build 3:
rc=0, zero warnings, TOTAL 150; re-render + all gates green, spill 0.

## D2 junction re-test (build 3 render, decision: D3 NOT ported)

All CJK↔Latin junctions with a space at the boundary (160) measured on the
rendered PNG cards with background-adaptive ink detection: min gap 3 px,
median 25 px, 0 eaten spaces — including the 13.3 pt P8 key lines (gaps
4–5 px at y=2234.4, a real space at that size). The D2 port suffices;
the D3 fix (zh-tw-pt `_junction_gap` helpers) is NOT ported — no collapsed
junction remains to fix.
