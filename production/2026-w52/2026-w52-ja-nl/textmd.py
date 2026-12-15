# -*- coding: utf-8 -*-
"""Export <slug>.text.md from the SOURCE MANUSCRIPT (content*.py literals),
never from PDF/SVG. Collects printed prose strings in source order, grouped
by page (CURPAGE tracking), incl. Dutch box titles/instructions/labels
(seg_title/mark_reader wrappers unwrapped, ex/match_set instr= labels,
e.bridge instructions) and all 150 P8 answer key+note lines (numbered in
registration order, grouped by source page). Excludes furniture
(foot/top band), code strings and file paths. Usage:
  python textmd.py <build_dir> <slug> <out_path> <title_line>
"""
import ast, os, re, sys

HANGUL = re.compile(r"[\uac00-\ud7a3]")
CJK = re.compile(r"[\u4e00-\u9fff]")
CYR = re.compile(r"[\u0400-\u04ff]")
KANA = re.compile(r"[\u3040-\u30ff]")

def _path_slash(s):
    """fix3/M7 (2026-12-01): refine the D7 slash guard — a slash is
    path-like only when a letter touches it ("assets/x", "e/ou"). A
    digit-flanked slash ("PLN 24/2026", "1/2") is printed content, not a
    path, and must be kept: the old \\S/\\S test dropped the P6 chart
    Fonte line ("... (PLN 24/2026), enviado em ...") wholesale."""
    return re.search(r"[^\W\d_]/|/[^\W\d_]", s) is not None

def is_prose(s, short_ok=False):
    if len(s) < 2:
        return False
    # D7 (2026-11-11): reject only path-like slashes (no spaces around "/",
    # e.g. "assets/x"); " / " is a word-block separator in exercise stems
    # (P5/P8 D group: "저는 / 수요일에 / ... → ___") and must be kept.
    if _path_slash(s) or s.endswith((".py", ".pdf", ".svg", ".png", ".jpg", ".md")):
        return False
    if "assets/" in s or s.startswith("~") or s.startswith("hidden_files"):
        return False
    if HANGUL.search(s) or CJK.search(s) or CYR.search(s) or KANA.search(s):
        return True
    # Latin-script explanation prose (fan-outs): multi-word sentence
    if " " in s.strip() and len(s.strip()) >= 8 and re.search(r"[a-zA-Z]{3}", s):
        return True
    # fix2/M6 (2026-11-30): with short_ok (module-level data records only),
    # also admit a 7-letter Latin heading such as "O TETRA" (P1 brief head).
    # The letter-led guard keeps digit-led table codes/values out ("31 AGO.",
    # "R$ 120", "2026"): those are furniture, not headings. (Row cells are
    # admitted separately by is_cell, fix3/M7; this guard only applies to
    # non-row record strings.)
    if short_ok and " " in s.strip() and len(s.strip()) >= 7 and re.search(r"[a-zA-Z]{3}", s) and s.strip()[0].isalpha():
        return True
    return False

def is_exercise_prose(s):
    """fix2/M6 (2026-11-30): exercise items (.ex stems, .match_set terms and
    glosses) are whitelisted by call site, so they need no length test: a
    match term such as "a taça" / "a vela" (6 chars) is real content even
    though it fails the general is_prose Latin minimum. Only the path/code
    guards still apply."""
    if len(s.strip()) < 2:
        return False
    if _path_slash(s) or s.endswith((".py", ".pdf", ".svg", ".png", ".jpg", ".md")):
        return False
    if "assets/" in s or s.startswith("~") or s.startswith("hidden_files"):
        return False
    return True

def is_cell(s):
    """fix3/M7 (2026-12-01): a string element of a data row (a tuple/list
    inside a module-level list: TOC row, calendar row, fixture row,
    timeline step, chart series) is a printed label cell, not furniture:
    the row structure itself is the evidence it is printed (each row is
    rendered cell by cell in a loop over the list). Admission is therefore
    the lax test — length >= 2 plus the path/code guards only. Short
    labels ("Pág. 2", "A2", "SEG 7", "DEZ."), single-word cells
    ("Libertadores", "Brasileirão") and digit-led values ("31 AGO.",
    "4,93%", "R$ 120", "2026") all fail is_prose and were silently
    dropped; as cells they are real content."""
    if len(s.strip()) < 2:
        return False
    if _path_slash(s) or s.endswith((".py", ".pdf", ".svg", ".png", ".jpg", ".md")):
        return False
    if "assets/" in s or s.startswith("~") or s.startswith("hidden_files"):
        return False
    return True

# fix2/M6 (2026-11-30): a page label ("Página n") attached to a P7 quote is
# an annotation of that quote, not body prose: the same label legitimately
# annotates two different quotes, so it must be kept once per record, never
# collapsed by the global dedup below.
PAGE_LABEL = re.compile(r"Página \d+")

# (receiver, method) -> positional arg indexes to collect (str or list-of-str)
CALL_ARGS = {
    ("p", "text"): [2], ("p", "para"): [2], ("p", "paraq"): [2],
    ("p", "band"): [0, 1, 2], ("p", "strip"): [2],
    ("f", "para"): [0], ("f", "lead_para"): [0], ("f", "head"): [0], ("f", "title"): [0],
    ("f", "byline"): [0], ("f", "gloss"): [0], ("f", "glossline"): [0],
    ("f", "section"): [0], ("f", "box"): [0, 1], ("f", "boxq"): [0, 1],
    ("f", "ex"): [4, 5], ("f", "match_set"): [2, 3],
    # F8 (2026-11-30): P7 three-column flows (a/b/c) and the P1 mini-feature
    # (f2) and P2-P6 exercise flows (e) call the same para/head/glossline
    # methods with the string at arg 0, but were silently dropped because
    # only ("p", ...)/("f", ...) receivers were whitelisted. Listed
    # explicitly per receiver (NOT by method name): the P8 answers flow
    # ("af", "para") must stay excluded — its lines are answer keys, and
    # a blanket METHOD_ARGS entry for "para" would collect all 150 of them.
    ("a", "para"): [0], ("a", "head"): [0], ("a", "glossline"): [0],
    ("b", "para"): [0], ("b", "head"): [0], ("b", "glossline"): [0],
    ("c", "para"): [0], ("c", "head"): [0], ("c", "glossline"): [0],
    ("e", "head"): [0], ("e", "glossline"): [0], ("e", "para"): [0],
    ("f2", "para"): [0], ("f2", "head"): [0],
    # fix4/M8 (2026-12-01): Flow.bridge(s) prints a grey bridge line via
    # Flow.para — the P1 lead trailing gloss line (f.bridge, content12:42)
    # and the P7 three-column Chinese grammar explanations (a/b/c.bridge,
    # content7:19/36/52) were silently dropped because no bridge entry was
    # whitelisted. Listed explicitly per receiver (NOT by method name):
    # ("e", "bridge") stays EXCLUDED — e.bridge carries the exercise
    # instruction headers ("读第 N 版文章…", "用动词的…填空。"), which the
    # established export format does not carry (proofread-round4 §7.4).
    # The f-string bridge (content8:108, P8 writing-task note) yields no
    # constant via the AST collector and is untouched by this change.
    ("f", "bridge"): [0],
    ("a", "bridge"): [0], ("b", "bridge"): [0], ("c", "bridge"): [0],
    # ja-nl fix: e.bridge carries the printed exercise instructions
    # (Japanese); excluding it dropped every instruction line.
    ("e", "bridge"): [0],
}

# D7 (2026-11-11): .ex / .match_set are collected by method name, whatever
# the Flow receiver is called. The (receiver, method) table above only
# whitelisted ("f", "ex") / ("f", "match_set"), so the P1 quiz (qf),
# P2-P6 (e) and P7 (a/b/c) exercises were silently dropped (99 items).
METHOD_ARGS = {"ex": [4, 5], "match_set": [2, 3]}

# fix2/M6 (2026-11-30): bare-function calls. caption(p, x, y, w, text,
# credit) prints the picture caption + credit line via p.para, but as a
# plain function call (not a method) it was never collected, so all 5
# captions + credits were missing from .text.md. Args 4/5 are the two
# printed strings (credit defaults to "" when absent). Same signature in
# the ko family (core-ko/bslib4.py) and every fan-out bslib4.py.
FUNC_ARGS = {"caption": [4, 5]}

ENV = {}  # simple module-level str/int assignments (MODELO, NCHARS)
WRAPPERS = {"seg_title", "mark_reader", "seg_pairs", "seg_note", "seg_key"}

def _eval_str(node):
    """Best-effort static string: constant, f-string, concat, ENV name."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        v = ENV.get(node.id)
        return v if isinstance(v, str) else None
    if isinstance(node, ast.JoinedStr):
        out = []
        for v in node.values:
            if isinstance(v, ast.Constant):
                out.append(str(v.value))
            elif isinstance(v, ast.FormattedValue):
                inner = _eval_str(v.value)
                if inner is None and isinstance(v.value, ast.Name) and v.value.id in ENV:
                    inner = str(ENV[v.value.id])
                if inner is None:
                    return None
                out.append(inner)
        return "".join(out)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        a, b = _eval_str(node.left), _eval_str(node.right)
        return a + b if a is not None and b is not None else None
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in WRAPPERS and node.args:
        return _eval_str(node.args[0])
    return None

def strings_from(node):
    """Yield (lineno, str) for string constants inside node (incl. lists).
    ja-nl fix: seg_title()/mark_reader() wrappers and f-strings are printed
    text too — the old Constant-only walk dropped every Dutch box title."""
    ev = _eval_str(node)
    if ev is not None and not isinstance(node, (ast.List, ast.Tuple, ast.Set, ast.Dict)):
        yield (getattr(node, "lineno", 0), ev)
        return
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        yield (node.lineno, node.value)
    elif isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        for el in node.elts:
            yield from strings_from(el)
    elif isinstance(node, ast.Dict):
        for k in node.keys:
            if k is not None:
                yield from strings_from(k)
        for v in node.values:
            yield from strings_from(v)

def collect(build_dir):
    items = []  # (page, lineno, seq, text)
    seq = 0
    ex_n = 0          # exercise registration counter (P8 answer numbering)
    ans_page = None   # last source page emitted in the P8 answer block
    for fname in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
        path = os.path.join(build_dir, fname)
        src = open(path, encoding="utf-8").read()
        tree = ast.parse(src, filename=fname)
        cur = None
        for node in ast.walk(tree):
            # CURPAGE assignment tracking needs order: walk top-level stmts
            pass
        for stmt in tree.body:
            # track simple assignments for f-string resolution (MODELO/NCHARS)
            if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
                v = _eval_str(stmt.value)
                if v is not None:
                    ENV[stmt.targets[0].id] = v
                elif (isinstance(stmt.value, ast.Call) and isinstance(stmt.value.func, ast.Name)
                      and stmt.value.func.id == "len" and stmt.value.args):
                    inner = _eval_str(stmt.value.args[0])
                    if inner is None and isinstance(stmt.value.args[0], ast.Call):
                        # len(MODELO.replace(" ", "")) form
                        call = stmt.value.args[0]
                        base = _eval_str(call.func.value) if isinstance(call.func, ast.Attribute) else None
                        if base is not None and call.func.attr == "replace" and len(call.args) == 2:
                            a, b = _eval_str(call.args[0]), _eval_str(call.args[1])
                            inner = base.replace(a, b) if a is not None and b is not None else None
                    if inner is not None:
                        ENV[stmt.targets[0].id] = len(inner)
            for node in ast.walk(stmt):
                if isinstance(node, ast.Assign):
                    for t in node.targets:
                        if isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id == "CURPAGE":
                            if isinstance(node.value, ast.Constant):
                                cur = int(node.value.value)
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Attribute):
                        recv = node.func.value.id if isinstance(node.func.value, ast.Name) else None
                        key = (recv, node.func.attr)
                        method = node.func.attr
                        idxs = CALL_ARGS.get(key)
                        if idxs is None:
                            idxs = METHOD_ARGS.get(method)
                    elif isinstance(node.func, ast.Name):
                        # fix2/M6: bare-function calls (caption) — see FUNC_ARGS.
                        key, method, idxs = None, None, FUNC_ARGS.get(node.func.id)
                    else:
                        key, method, idxs = None, None, None
                    if idxs is not None:
                        # p.text top band: skip y < 200
                        if key == ("p", "text") and node.args and isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, (int, float)) and node.args[1].value < 200:
                            continue
                        # fix2/M6: exercise items use the lax test (short match
                        # terms are real content); everything else keeps is_prose.
                        is_ex_item = method in METHOD_ARGS if method else False
                        test = is_exercise_prose if is_ex_item else is_prose
                        # ja-nl fix: printed Dutch exercise label (instr=)
                        # precedes the stem; head-dedup keeps one per page.
                        if method in ("ex", "match_set"):
                            for kw in node.keywords:
                                if kw.arg == "instr":
                                    for ln, s in strings_from(kw.value):
                                        if is_exercise_prose(s):
                                            items.append((cur, ln, seq, s, False, False, False, True)); seq += 1
                            # P8 answer block: key + Dutch note, numbered in
                            # registration order, grouped by source page.
                            pairs = []
                            if method == "ex" and len(node.args) >= 4:
                                typ = _eval_str(node.args[1]); key = _eval_str(node.args[2]); note = _eval_str(node.args[3])
                                if key is not None and note is not None:
                                    pairs = [(typ, key, note)]
                            elif method == "match_set" and len(node.args) >= 6:
                                typ = _eval_str(node.args[1])
                                keys = [x for _, x in strings_from(node.args[4])]
                                notes = [x for _, x in strings_from(node.args[5])]
                                pairs = [(typ, k, nt) for k, nt in zip(keys, notes)]
                            for typ, key, note in pairs:
                                ex_n += 1
                                if cur != ans_page:
                                    ans_page = cur
                                    items.append((8, node.lineno, 10000000 + ex_n * 2 - 1,
                                                  f"— Pagina {cur} —", True, False, False, False))
                                txt = (f"{ex_n}. ✓ {note}" if typ == "schrijven"
                                       else f"{ex_n}. {key} — {note}")
                                items.append((8, node.lineno, 10000000 + ex_n * 2,
                                              txt, True, False, False, False))
                        for idx in idxs:
                            if idx < len(node.args):
                                argnode = node.args[idx]
                                wrapped = (isinstance(argnode, ast.Call)
                                           and isinstance(argnode.func, ast.Name)
                                           and argnode.func.id in WRAPPERS)
                                for ln, s in strings_from(argnode):
                                    if method == "gloss":
                                        s = "Uitleg — " + s  # printed prefix (bslib4.gloss)
                                    if test(s):
                                        # R2-1 (2026-11-12): strings from .ex /
                                        # .match_set are exercise items; tag them so
                                        # the dedup below keeps one copy per call
                                        # site (per exercise block), not one per book.
                                        items.append((cur, ln, seq, s, is_ex_item, False, False, method == "head" or wrapped)); seq += 1
                        # keyword body= for .ex (any receiver)
                        for kw in node.keywords:
                            if kw.arg in ("body", "opts") and method == "ex":
                                for ln, s in strings_from(kw.value):
                                    if is_exercise_prose(s):
                                        items.append((cur, ln, seq, s, True, False, False, False)); seq += 1
                        # F8: match_set head= kwarg (P2/P4 "D　짝 맞추기" heading)
                        if method == "match_set":
                            for kw in node.keywords:
                                if kw.arg == "head":
                                    for ln, s in strings_from(kw.value):
                                        if is_prose(s):
                                            items.append((cur, ln, seq, s, False, False, False, True)); seq += 1
                # module-level prose constants (topics, briefs, nums, rows, quotes, letters...)
                if isinstance(node, ast.Assign) and isinstance(node.value, (ast.List, ast.Tuple, ast.Dict)):
                    skip_names = {"OUT"}
                    names = [t.id for t in node.targets if isinstance(t, ast.Name)]
                    if not any(n in skip_names for n in names):
                        if isinstance(node.value, (ast.List, ast.Tuple)):
                            for row in node.value.elts:
                                if isinstance(row, (ast.Tuple, ast.List)):
                                    # fix3/M7 (2026-12-01): a row of a data
                                    # table — every string element is a printed
                                    # label cell (see is_cell); kept once per
                                    # row by the dedup below, never collapsed
                                    # across rows (same date/competition
                                    # legitimately labels several rows).
                                    for ln, s in strings_from(row):
                                        if is_cell(s):
                                            items.append((cur, ln, seq, s, False, True, True, False)); seq += 1
                                    continue
                                for ln, s in strings_from(row):
                                    # fix2/M6: data records — short_ok admits a short
                                    # heading ("O TETRA"); is_rec=True marks the item
                                    # as a record element for the dedup below.
                                    if is_prose(s, short_ok=True):
                                        items.append((cur, ln, seq, s, False, True, False, False)); seq += 1
                        else:  # Dict — no row structure; keep the old path.
                            for ln, s in strings_from(node.value):
                                if is_prose(s, short_ok=True):
                                    items.append((cur, ln, seq, s, False, True, False, False)); seq += 1
                # A1 (D6 fix 2026-11-11): module-level plain-string assignments
                # (wt/lt/lcn/etvous/MODELO...). A top-level `x = "..."` is prose
                # used twice (wrap() for box height + p.para/f.para print); the
                # List/Tuple/Dict branch above never sees it and strings_from()
                # drops ast.Name args, so these were silently missing from text.md.
                if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                    names = [t.id for t in node.targets if isinstance(t, ast.Name)]
                    if names and names[0] in ENV:
                        pass  # ja-nl fix: printed via para(Name/concat); record copy duplicates it
                    elif is_prose(node.value.value, short_ok=True):
                        items.append((cur, node.value.lineno, seq, node.value.value, False, True, False, False)); seq += 1
    # sort by (page, file order approx via seq) — seq already reflects file
    # order; keep seq order, group by page preserving first-seen page order
    # R2-1 (2026-11-12): the old global `seen` dedup (one copy of each
    # normalized string per book) silently dropped exercise items that share
    # a string with an earlier page/block: P2 D Q26, P4 D Q61-63, P8 B
    # Q121/Q126 stems and P8 F Q142. Exercise items (.ex stems/opts and
    # .match_set terms/glosses) are therefore deduped by call site, not by
    # string: each call site is one exercise block, so the same stem/term
    # legitimately re-appears in its own block (re-test questions, match
    # words that also occur in a date box or route map). Plain prose keeps
    # the old global string dedup; exercise items are never added to `seen`
    # either, so a prose line that happens to share an exercise string is
    # still kept in its own place.
    seen = set()
    seen_head = set()
    pages = {}
    for pg, ln, sq, s, is_ex, is_rec, is_cell_item, is_head in sorted(items, key=lambda t: t[2]):
        norm = re.sub(r"\s+", " ", s).strip()
        # sync-C (2026-12-05): a section head repeats verbatim across pages
        # ("D\u3000\ubb38\uc7a5 \ub9cc\ub4e4\uae30" P6+P8, "A\u3000\uc774\ud574" P2/P3/P4/P5...).
        # The global dedup kept only the first copy, so later pages lost
        # their heading in .text.md (ko-de F2: P8 Q133-136 filed under C).
        # Heads are therefore deduped per (page, string): one copy per page.
        if is_head:
            hkey = (pg, norm)
            if hkey in seen_head:
                continue
            seen_head.add(hkey)
            pages.setdefault(pg, []).append(norm)
            continue
        # fix3/M7: a record cell is kept once per row it belongs to (the
        # same date/competition legitimately labels several rows), never
        # collapsed by the global dedup — same rationale as the per-call-site
        # exercise retention above.
        if is_ex or is_cell_item:
            pages.setdefault(pg, []).append(norm)
            continue
        # fix2/M6: a page label that is an element of a data record (P7
        # quotes) annotates that record; keep one copy per record instead
        # of collapsing it into the first occurrence.
        if is_rec and PAGE_LABEL.fullmatch(norm):
            pages.setdefault(pg, []).append(norm)
            continue
        if norm in seen:
            continue
        seen.add(norm)
        pages.setdefault(pg, []).append(norm)
    return pages

def main():
    build_dir, slug, out_path, title = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    pages = collect(build_dir)
    lines = [f"# {title}", "",
             f"Slug: `{slug}` — tekst geëxporteerd uit het bronmanuscript (content*.py); niet uit de PDF gehaald.",
             ""]
    for pg in sorted(pages, key=lambda p: (p is None, p)):
        label = f"Pagina {pg}" if pg else "Voorwerk"
        lines.append(f"## {label}")
        lines.append("")
        for s in pages[pg]:
            lines.append(s)
            lines.append("")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("wrote", out_path, "pages:", sorted([p for p in pages if p]), "items:", sum(len(v) for v in pages.values()))

if __name__ == "__main__":
    main()
