# Vintage-language reviewer

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**Verdict:** the editor logic is sound in all four languages. I found one real FORTRAN payroll bug that the harness hides, some COBOL PICTURE sizes that are too small, and two smaller robustness faults. No fix changes a line count noticeably.

**How I checked:** I ran the four editors against `py3/editor.py` on 60 random 40-command scripts and 24 hand-made cases. I ran payroll against my own exact-cents model on 12 decks. Nothing in the project was edited, and I did not use `run.py`'s results path.

1. **f2/payroll.f lines 14-18, 24: dollars in floating point lose cents on a 704.**
   - The harness compiles with `-fdefault-real-8`, which hides this. A 704 word has a 27-bit fraction and FORTRAN's add truncates (recall).
   - I simulated that arithmetic. The project's own `payroll.3` gives GRAND 106238.85 instead of 106238.86. With 100 random employees the grand total was wrong in 78% of decks; with 200, in 100%.
   - Fix: carry cents as whole floating numbers, which are exact to 1,342,177.28.
     - Line 24: `F4.2` becomes `F4.0`.
     - Print `GROSS/100.`, `DEPT/100.` and `GRAND/100.`. Assign them to variables first, because a FORTRAN II output list takes no expressions (recall). That adds about 3 lines to 27.
   - The simulated fix is exact up to 500,000.00. Above that, a truncated divide can still print a cent low.

2. **cob60/editor.cob lines 28-39 and 45: `S9(3)` drops high digits.** [ran]
   - `D 1 1003` deletes lines 1-3 instead of printing `?`. `A 1001` appends after line 1.
   - Fix: `S9(6)` for ARGUMENT, M, N and K. This allows six-digit arguments and adds no lines.

3. **cob60/payroll.cob lines 61-62: `9(5)V99` is too small for GROSS.** [ran]
   - 999 hours at 99.98 prints 47820.43 instead of 147820.43. The input columns allow it, though no real week does.
   - Fix: `9(6)V99` for GROSS. PREMIUM is halved in place and peaks at 95,880.82, so it fits.
   - **sap/payroll.sap lines 55-59:** on the same card, a six-digit gross runs into the hours (`999147820.43`). Fix: one `CPY` of a blank word, plus its constant. Low priority.

4. **Unknown commands with many arguments overrun tables.** [ran]
   - f2/editor.f lines 21-22 and 31-33: `X 1 /A/B/C/D/E/` or `X 1 2 3 4 5 6` aborts under bounds checking. On a real 704 it would overwrite storage. The spec wants `?`.
   - cob60/editor.cob lines 96-97: the same with four or more slashes. Line 101: `X1 2` uses subscript 0.
   - Fix: test the command letter before scanning. In f2, move lines 38-41 above line 14 and save J under another name, since the scan reuses J. In COBOL, reject unknown letters before line 69.
   - SAP and LISP handled all of these correctly.

5. **cob60/editor.cob lines 52, 53, 92, 150, 207: `*` in column 7 is later than COBOL-60 (recall).** COBOL-60 used NOTE. Fix: use NOTE in the PROCEDURE DIVISION and drop the DATA DIVISION comment. `count.py` skips `*` lines, so make it skip NOTE too, or the count will rise.

6. **The spec is ambiguous about trailing blanks.** [ran]
   - `F / /` and `S 1 /A /X/` match the blank padding in sap, f2 and cob60, which hold fixed 72-column lines. They do not match in lisp15 or py3.
   - Both readings are defensible. Fix: one sentence in SPEC saying that search text does not end in a blank.

7. **Minor**
   - lisp15/editor.lisp line 101: a blank command card takes CAR of NIL, which our interpreter rejects. Ignore it, or test `(NULL L)`.
   - `?` was not in the standard 48-character set (recall). This affects all four editors equally.
   - f2/editor.f uses SUBROUTINE, FUNCTION and COMMON, which are FORTRAN II, 1958 (recall). METHOD labels the column 1957.

**Fine**
- **Editor cases that pass everywhere:** undo and redo, including an undo back to empty text; every move up, down, no-op and bad target; delete all, then undo; bad append still consuming its text; empty append; blank text lines; substitution that lengthens, empties, or falls at column 72; 100 full lines.
- **Overflow past column 72:** sap, f2 and cob60 cut the line at 72, which the spec permits.
- **Payroll:** the first department, department changes, 40 and 41 hours, zero hours, and a department number that returns later are all correct.
- **FORTRAN one-trip DO loops:** gfortran hides these too. By reading, every loop that could be empty is guarded, given a count of at least 1.
- **SAP:** I saw no post-704 instructions. The IOD lines are in the right places.
- **LISP:** I saw nothing outside LISP 1.5 (recall). Our interpreter is not independent evidence.

**Idiom and line counts** (current non-comment lines, payroll / editor): sap 166/426, f2 27/176, cob60 111/248, lisp15 45/107.
- I found no golfing and no padding large enough to matter.
- The only slack is in the SAP editor: one PZE per argument on 17 COPY calls. Packing two arguments into address and decrement would save about 17 lines (4%). The present style is legitimate, so I would leave it.
