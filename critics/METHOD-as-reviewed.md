# How the experiment was done (draft for critics)

**Question.** How many lines does it take to write a program, and how has that changed since machine code?

**Design.** Five programs (hello, primes by sieve, sort integers, departmental payroll report, line text editor with move/substitute/undo) in 17 language versions plus a plain-English prompt to Claude. `spec/SPEC.md` defines them; every version must produce the same output for the same tests in `spec/tests`. (Ten programs were planned. The person who commissioned this cut it to five. The other five exist for every column but the 704 ones and are reported separately.)

**Counting.** A line = non-blank, non-comment source line, in the layout normal for the language. Tokens (names, numbers, operators, punctuation; a string counts by its words) are the second measure. "Typical" = geometric mean over the four programs other than hello. Prompts are wrapped at 72 columns, so their line count depends on that width; tokens do not.

**X-axis.** Year of the language version, 704 machine code 1954, SAP 1956, FORTRAN 1957, LISP 1.5 and COBOL-60 1960, C 1972, COBOL-85, Haskell 1.0 1990, Fortran 90 and Python 0.9 1991, ANSI Common Lisp 1994, JavaScript 1.0 1995, Java 1.0 1996, Haskell 98, Python 3 2008, ES6 2015, Java 17 2021, Claude prompt 2026.

**Who wrote it.** One author, an LLM (Claude), wrote every program and every prompt, then debugged against the same tests. Separate LLM reviewers checked correctness and idiom.

**How each was run**

| Column | Run on |
|---|---|
| 704 machine code, SAP | IBM 704 simulator (rcornwell/sims, one small patch); SAP assembled by our own assembler; machine code is that assembler's output, so it is SAP without comments and storage reservations |
| FORTRAN | hello, primes, sort, payroll on IBM's own 1401 FORTRAN compiler (simulated 1401); the editor only on gfortran in legacy mode plus a checker for later features |
| LISP 1.5 | our own interpreter written from the LISP 1.5 manual as remembered; no original available |
| COBOL-60, COBOL-85 | GnuCOBOL; a checker rejects later features; a few 1960 spellings are translated |
| C | the real C compiler of V7 Unix (1979) on a simulated PDP-11, plotted at 1972 |
| Haskell 1.0 | Hugs with a shim for the 1990 Dialogue I/O |
| Fortran 90 | gfortran -std=f95 plus a checker |
| Python 0.9 | real Python 0.9.1 built from source |
| JavaScript 1.0 | Node with a checker and a fake form page |
| Java 1.0 | modern-ish javac in 1.3 mode against the real JDK 1.0.2 class library |
| others | current implementations |
| Claude | fresh Claude, no tools, 3 tries per prompt; it writes Python 3; output run on the tests |

**Known soft spots.** SAP programs carry their own number conversion, which a 1956 shop would have taken from the SHARE library. JavaScript 1.0 programs include about 14 lines of HTML page. A short hidden system prompt tells Claude to answer in Python 3 reading stdin. One editor prompt failed 3 of 3 at first because a rule was ambiguous; one sentence was added and it then passed 3 of 3. The editor is a line editor like `ed`, not full screen.

**Draft result (typical program, lines, relative to Python 3 = 1).** See `results/summary.json`; run `python3 harness/stats.py`.
