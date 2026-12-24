# Computing historian

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**Historian's review: 8 findings, most serious first.** No files edited. PDF hosts were blocked, so sources marked † were seen only as search extracts. "Recall" means I did not source it.

1. **C at 1972 is wrong.**
   - The programs run on the 1979 V7 compiler and use `scanf`, `long`, casts and `qsort`. `long` came after 1972 (cppreference history† lists it under 1973).
   - Ritchie† calls 1972 only the "most creative period" and describes more changes peaking in 1977-79 (csapp.cs.cmu.edu/2e/docs/chistory.html).
   - Fix: label it "C (V7 Unix), 1979".

2. **"Python 3, 2008" and "ES6, 2015" use later features.**
   - `py3/payroll.py` uses f-strings (3.6, 2016 by recall). `py3/editor.py` uses `:=` (3.8, October 2019, docs.python.org whatsnew/3.8†).
   - `es6/payroll.js` uses `padStart`/`padEnd`, which are ES2017 (exploringjs.com/es2016-es2017†).
   - This matters most for Python, because it is the baseline for every ratio.
   - Fix: relabel as "Python 3.8, 2019" and "ES2017, 2017". Ratios don't change.

3. **LISP 1.5 at 1960 is wrong.**
   - The LISP 1.5 manual is dated 17 August 1962 (DTIC AD0406138†). The March 1960 manual was for LISP I (McJones, "History of LISP"†).
   - Fix: 1962.

4. **FORTRAN at 1957 is wrong for the editor.**
   - It uses `SUBROUTINE`, `FUNCTION`, `CALL` and `COMMON`, all new in FORTRAN II (IBM C28-6000-2, 1958, ibiblio.org/apollo†).
   - Hollerith `nH` fields are fine: the 1957 Primer† has them. I could not confirm that 1957 FORTRAN had the `A6` format payroll uses.
   - Fix: label the column "FORTRAN II, 1958". Note that the 1401 compiler used for testing is also later than 1957 (recall).

5. **"704 machine code" is only partly honest.**
   - It is fair as a count of machine words, but not as evidence of how people hand-coded. It was written with symbols, then assembled.
   - It looks shorter than SAP (147.7 vs 160.2 lines) only because `ORG`, `BSS`, `BES` and `END` load no words.
   - Its tokens are fixed at 2 per line, so 295 vs 506 is a counting artefact.
   - Fix: call it "704 machine words (assembled from our SAP)", and drop its token figure.

6. **Starting in 1954 is defensible, but not as "since machine code began".**
   - The Manchester Baby ran on 21 June 1948 (ethw.org Milestones†). EDSAC ran on 6 May 1949, already with one-letter mnemonics and a primitive assembler (Wikipedia, EDSAC†). So symbolic coding predates the study's "machine code" point.
   - The Baby had 32 words, so it could not hold these programs.
   - Fix: say "since the IBM 704" and explain why. Optionally add `programs/ssem` as a separate, non-comparable marker.

7. **704 at 1954 is the announcement year.**
   - Machines were produced 1955-60 (Wikipedia, IBM 704†). I found no primary source for the first delivery date.
   - Fix: use 1955, or write "announced 1954".

8. **JavaScript 1.0 at 1995 is the beta year.**
   - It was announced 4 December 1995 and appeared in Navigator 2.0 betas. The final 2.0 shipped in 1996: TidBITS of 5 February 1996† says "last weekend", while most other sources say March.
   - Fix: 1996.

**Dates that hold**
- Sourced: SAP 1956 (Roy Nutt, distributed by SHARE; Wikipedia†) and COBOL-60 (report April 1960; working compilers late 1960†).
- Recall only: Haskell 1.0 1990, Python 0.9 1991, Fortran 90 1991, ANSI Common Lisp 1994, Java 1.0 January 1996, Java 17 2021.
- Not checked: whether the Haskell, Fortran 90, Common Lisp, COBOL-85 and Java programs contain later features.

**Next step:** change the years and names in `COLS` in `harness/stats.py`, match the X-axis paragraph and run table in `METHOD.md`, then rerun. No program needs rewriting.
