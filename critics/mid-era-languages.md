# 1970s to 1990s language reviewer

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**Payroll + editor review (c, cob85, f90, hs10, py0, js1, j10)**

I found four real bugs plus a spec gap. The fixes change line counts by 0. Nothing in the project was edited.

**How tested:** I compared every column with py3, with C built by gcc -m32, not on V7. That was 50 random editor scripts, 40 random payrolls and about 12 edge cases. On in-spec editor scripts (no trailing-blank patterns), all seven agree with py3. "Fix verified" means I re-ran a patched scratch copy.

**Bugs the tests miss**

1. **cob85/payroll.cob:30: wrong pay.** `GROSS PIC 9(5)V99` silently drops the 100,000s digit.
   - `100 SMITH 999 9998` prints 47820.43; the correct figure is 147820.43. The spec's columns allow this input.
   - Fix: `PIC 9(6)V99`. Verified, 0 lines.

2. **cob85/editor.cob:35-36: line numbers of 1000 or more lose their leading digit.** The cause is `PIC X(3) JUSTIFIED RIGHT`.
   - `P 1 1002` prints lines 1-2, `D 1 1001` deletes line 1, and `A 1000` acts as `A 0`. All should print `?`.
   - Fix: `X(4)` and `9(4)`. Verified up to 9999, 0 lines.

3. **py0/editor.py:63,79: crashes on an unknown command with a word argument.** `X FOO` raises `string.atoi_error`, which is not caught; the spec wants `?`.
   - Fix: `except (Error, string.atoi_error):`. Verified on real 0.9.1, 0 lines.
   - cob85 also aborts on `X FOO`, at line 84, under the harness's `-debug` check. Without `-debug` it should reach `WHEN OTHER` (not run). Fix: do the three MOVEs only if `ARGUMENTS IS NUMERIC`, about 2 lines.

4. **f90/editor.f90:122: relies on undefined behaviour.** Reading three numbers from `D 1 2` hits end-of-file, after which the standard leaves all of `args` undefined (recall). It works in gfortran.
   - Fix: after the read at line 115, add `command(80:80) = '/'`; delete line 120; read from `command(2:)`. A slash ends list-directed input and leaves the remaining zeros alone. Verified, 0 lines net.

**Spec gap**

5. **Patterns ending in a blank: f90 (lines 73, 94) and cob85 (213-214) differ from the rest.** They match the padding of fixed 72-column lines, so `F /CAT /` finds a line ending in `CAT`, and `S 1 /ONE /X/` succeeds where the others print `?`.
   - Fixed-length text is natural in both languages. I would add "`old` and `text` do not end with a blank" to SPEC rather than lengthen the programs.

**Version and portability risks (recall, not verified)**

6. **hs10/payroll.hs:13:** `... * r `div` 2`. I recall early Haskell reports giving `*` infixl 7 but `div` non-associative infix 7, which makes this a syntax error. Hugs cannot show it. Safe fix: `(max 0 (h - 40) * r) `div` 2`, 0 lines.

7. **js1/editor.html:7-12:** Netscape 2 on Windows probably returned `\r\n` from a TEXTAREA. `"Q\r"` would never equal `"Q"`, so the loop would not end. payroll.html already skips `\r`. Fix: strip a trailing `\r` in `nextLine`, about 2 lines.

8. **cob85, every READ:** I recall the standard requiring `AT END` or a USE procedure; many compilers were lenient. Leave it, or footnote it.

I saw no other out-of-version features. py0 runs on real 0.9.1, and j10 compiles against the JDK 1.0 classes.

**Style that affects line counts**

9. **Long lines are the only real unfairness I found.** Lines over 79 columns:

   | File | Lines over 79 | Longest |
   |---|---|---|
   | hs10/editor | 5 | 94 |
   | hs10/payroll | 4 | 93 |
   | j10/payroll | 3 | 97 |
   | py0/editor | 3 | 85 (8-column tabs) |
   | py0/payroll | 2 | 82 |
   | j10/editor | 1 | 82 |

   - c, cob85, f90 and js1 have none. Wrapping at 80 would add roughly 4-5 lines to hs10/payroll (31 lines, about 15%) and 5 to hs10/editor (73, about 7%); the others matter little.
   - Fix: one stated width for all columns, or a note in METHOD.md. Tokens are unaffected.

10. **py0/editor.py:8-11** hand-writes `find`, though 0.9.1 has `string.index`. That raises on failure, so `search` would need a try/except. The net saving is about 1 line; leave it.

**Fine as they are**
- c/payroll, c/editor, f90/payroll, py0/payroll, js1/payroll, j10/payroll and j10/editor: no bugs found, and no padding or golfing beyond the widths above.
- The hand-written helpers in C, JS and Java (`match`, `nextWord`, `pad`) are justified; I know of no library equivalent then (recall).
- COBOL's length is normal for the language.

**Not covered:** growing the text past 100 lines. c and f90 have no check and would overrun their arrays (by reading). The spec does not require handling it.

Fuzzer: (reviewer scratch) fz.py
Patched-copy check: (reviewer scratch) fix.py
