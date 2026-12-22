# FIX-LOG — 2026-w53-nl-ko, .text.md export layer only (2026-12-22)

Addresses proofread-round2-independent.md (NOT FINAL, 5 instances).
No print layout, content source, PDF or ABSTRACT change; nothing published.

## Cause and fix
export_text.py (scratch) collected every string literal in content*.py,
including the wrap(...) height-measurement literals and f-string
fragments. Patched export-side only: exclude the first argument of any
wrap(...) call, and exclude constant fragments of JoinedStr (f-strings).
Clean re-export; diff vs previous .text.md is exactly the 6 removed
lines below, nothing else changed.

## Five instances closed
1. P2 EN JIJ prompt: was lines 313+317, now once at line 315, under
   «EN JIJ?　여러분은요?» (313).
2. P5 EN JIJ prompt: was 1133+1137, now once at line 1133, under the
   EN JIJ header (1131).
3. P7 sterretjes gloss: was 1821+1825, now once at line 1819, in the
   HET WOORD box (header 1817).
4. P7 unprinted variant «편집부 예시 편지예요…편지와 글을 보내 주시면…»
   (was 1833): 0 occurrences. Printed disclosure «예시 편지예요, 실제
   편지가 아니에요. 보내 주시면 VOL.11에 실을게요!» once (1829);
   defer line «마감까지 실제 독자 편지가 도착하지 않아…» once (1825).
5. P8 fragment «— PAGINA» / «. ✓» (was 2271–2273): both 0 occurrences,
   PAGINA substring count 0; «## 정답» now at 2263, answer list 1–150
   intact (150 entries).

## Whole-book re-sweep
- Wrap-literal census (all content files): 4 literal wrap args —
  3 printed prompts/gloss now occur exactly 1×, the unprinted variant
  0×; all other wrap args are non-literal (names/subscripts).
- JoinedStr constants: 0 standalone lines (svg paths, model-essay
  fragments, «— PAGINA », «. ✓ » all absent).
- Duplicate lines >40 chars: 5 pairs, all printed repeats also in
  core-nl/nl-en (page bylines A2/B1, two photo credits ×2, P2+P7
  exercise stem «Op oudejaarsdag eten we ___…» ×2). No export dupes.
  EN JIJ header 2× (P2+P5), each prompt 1× — matches core/nl-en.
- Internal semantics, every class 0: standalone serif/sans, colour
  hex, font names, build-log (incl. saved, / exercises so far),
  SOP/proofread/lint/scratch/registry/freeze/occlusion terms,
  source-file names/assets, Han chars, slug/week, frontmatter/
  index.json/cover, wrap(. TO-FILL 8 sanctioned printed markers.

## Four SHA (recomputed)
- text 2026-w53-nl-ko.text.md 66,289 B
  e167d720fcaaa3b091899c87e98c6b130ddfba0cac21f2b0d0af72da4239581a
  (was 66,828 B e5af6bca…; WEEKLY-KIT updated to measured value)
- print De-Lucerna-VOL10.pdf 916,564 B
  e9ef90a04918e81dab61b5e52986bd57021aa3bc7307fc4a712d1f52837c472d (unchanged)
- web De-Lucerna-VOL10-web.pdf 763,045 B
  93d06e5dcb2748cd36d2d7ea013b8e0fe86d59bacd6e837e9e75aa1c69d238db (unchanged)
- ABSTRACT.txt 654 B
  590733854aeddd2d35b878303964826c38d6627f4faa3c98640405440036f183 (unchanged)

Fresh full zero-finding proofread round still required before insert
(SOP §8.4).
