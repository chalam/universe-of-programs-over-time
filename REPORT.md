# How many lines does it take to write a program?

An experiment: the same five programs in 17 language versions, from 1955 machine code to Java 17, and as prompts to Claude.

![Lines by year](charts/lines.png)

## Answer

- **The biggest cut came first.** A typical program took 161 lines of IBM 704 assembly and 35 lines of FORTRAN II: 4.5 times shorter.
- **FORTRAN to Python took fifty years and gave another 3.2 times** (35 lines to 11).
- **There is no steady decline in between.** FORTRAN II, LISP 1.5 and C all come out at 34 or 35 lines. COBOL and early JavaScript are much longer, and Java 1.0 (1996) is longer than FORTRAN. After FORTRAN, what a language was designed for matters more than its date.
- **A Claude prompt is shorter again: about 5 lines**, or 0.43 times the Python. The advantage shrinks to 0.53 times in tokens and 0.75 times in characters. If the hidden instructions sent with every prompt are counted in full, the token advantage nearly disappears (110 against 115).
- **The prompt doesn't remove the code.** The Python that Claude wrote from those prompts is about 30 lines for a typical program, 2.7 times my polished Python and close to FORTRAN's length.

"Typical" is the geometric mean of the four programs larger than hello.

## Results

| Language | Year | Hello | Primes | Sort | Payroll | Editor | Typical | Typical, tokens | Lines vs Python 3 (range) | Nine programs |
|---|---|---|---|---|---|---|---|---|---|---|
| 704 machine code | 1955 | 11 | 78 | 98 | 153 | 412 | **148** | n/a | 13.3x (9.8 to 16.2) | not written |
| 704 assembly (SAP) | 1956 | 10 | 87 | 107 | 168 | 426 | **161** | 507 | 14.4x (10.6 to 17.9) | not written |
| FORTRAN II | 1958 | 4 | 16 | 18 | 31 | 176 | **35** | 250 | 3.2x (2.6 to 3.5) | 3.4x |
| COBOL-60 | 1960 | 11 | 55 | 70 | 111 | 248 | **101** | 568 | 9.1x (6.6 to 11.6) | 7.8x |
| LISP 1.5 | 1962 | 2 | 17 | 16 | 45 | 107 | **34** | 377 | 3.0x (2.5 to 3.6) | 2.6x |
| C (V7 Unix) | 1979 | 4 | 13 | 17 | 36 | 176 | **34** | 223 | 3.1x (2.5 to 3.6) | 3.3x |
| COBOL-85 | 1985 | 5 | 42 | 46 | 84 | 244 | **79** | 354 | 7.1x (5.5 to 8.4) | 6.7x |
| Haskell 1.0 | 1990 | 2 | 6 | 8 | 22 | 60 | **16** | 204 | 1.4x (1.2 to 1.7) | 1.3x |
| Fortran 90 | 1991 | 4 | 14 | 13 | 26 | 123 | **28** | 185 | 2.5x (2.1 to 2.7) | 3.0x |
| Python 0.9 | 1991 | 1 | 8 | 7 | 21 | 75 | **17** | 162 | 1.5x (1.3 to 1.7) | 1.5x |
| Common Lisp | 1994 | 1 | 8 | 2 | 20 | 69 | **12** | 130 | 1.1x (1.0 to 1.3) | 1.2x |
| JavaScript 1.0 | 1996 | 8 | 33 | 45 | 61 | 158 | **62** | 446 | 5.5x (3.9 to 6.9) | 4.6x |
| Java 1.0 | 1996 | 5 | 16 | 25 | 39 | 140 | **38** | 317 | 3.4x (2.6 to 3.9) | 3.5x |
| Haskell 98 | 1998 | 2 | 9 | 6 | 20 | 60 | **16** | 164 | 1.4x (1.3 to 1.6) | 1.2x |
| Python 3 | 2008 | 1 | 7 | 3 | 13 | 57 | **11** | 115 | 1.0x (1.0 to 1.0) | 1.0x |
| JavaScript ES6 | 2015 | 1 | 8 | 3 | 21 | 74 | **14** | 172 | 1.2x (1.1 to 1.3) | 1.3x |
| Java 17 | 2021 | 5 | 14 | 15 | 29 | 94 | **28** | 241 | 2.5x (1.9 to 2.8) | 2.4x |
| Claude prompt | 2026 | 1 | 2 | 2 | 8 | 16 | **4.8** | 61 | 0.4x (0.4 to 0.5) | 0.3x |

The range shows how the ratio moves when any one program is left out. It is the spread across these programs, not a confidence interval. "Nine programs" adds five more that were written for every column except the two 704 ones (word count, eight queens, linear equations, calculator, small Lisp interpreter).

![Tokens by year](charts/tokens.png)

## How it was done

**Programs.** Hello, primes by sieve, sorting integers, a payroll report with department totals, and a line editor with move, substitute, find and undo. `spec/SPEC.md` defines each one. The plan was ten programs. It was cut to five to save time, and these five were chosen to run from trivial to complex with one business job.

**Counting.** A line is a source line that isn't blank or a comment, in the normal layout for the language. Tokens are names, numbers, operators and punctuation. Prompts are wrapped at 72 columns.

**Years.** Each column is plotted at the year of the version actually used, not the year the language family was first conceived. For example, C is at 1979 because the programs use the Unix V7 language; C itself dates from about 1972. A strict "year invented" axis would move C to 1972, FORTRAN to 1957 and LISP to about 1960. It wouldn't change any line count.

**Testing.** Every program passes the same tests, up to six per program. Some tests were generated at random after the code was finished. What each one ran on:

| Language | Ran on |
|---|---|
| 704 machine code | Simulated IBM 704. The octal is what our assembler made from the SAP version, not hand-coded. |
| 704 assembly (SAP) | Simulated IBM 704, assembled by an assembler written for this project. |
| FORTRAN II | IBM's own FORTRAN compiler on a simulated IBM 1401 (a few years later than 1958). The editor needs subroutines, so it ran only on modern gfortran in old mode. |
| COBOL-60 | GnuCOBOL. A checker rejects later features, and a few 1960 spellings are translated. |
| LISP 1.5 | An interpreter written for this project. No original was available, so this is weak evidence. |
| C (V7 Unix) | The original 1979 Unix C compiler on a simulated PDP-11. |
| COBOL-85 | GnuCOBOL. |
| Haskell 1.0 | Hugs, with an adapter for the 1990 input and output system. |
| Fortran 90 | gfortran, restricted to the older standard. |
| Python 0.9 | Real Python 0.9.1, built from its 1991 source. |
| Common Lisp | SBCL, a current Common Lisp. |
| JavaScript 1.0 | Node with a simulated 1996 web form. A checker rejects later features. |
| Java 1.0 | A later Java compiler, checked against Sun's real Java 1.0.2 library. |
| Haskell 98 | Hugs. |
| Python 3 | Current Python. A checker rejects syntax newer than 2008. |
| JavaScript ES6 | Node. A checker rejects common features newer than 2015. |
| Java 17 | Java 21, limited to the features of Java 17. |
| Claude prompt | A fresh Claude with no tools, three tries per prompt. All 15 answers passed. |

So C, Python 0.9.1 and four of the five FORTRAN programs ran on original compilers or interpreters. LISP 1.5 is the weakest: it ran only on an interpreter I wrote from what I know of the manual. The first program ever run on a stored-program computer (Manchester Baby, 1948, in a commonly reproduced 19-instruction version) is in `programs/ssem` as a curiosity. That machine had 32 words of memory and could not hold these programs.

**Prompts.** Each prompt went to a fresh Claude with no tools, three times. All 15 answers passed, including on the later random tests for payroll and the editor.

## What the critics changed

Seven AI reviewers took part: three for the code and four for the method (a Hacker News commenter, a working engineer, a computing historian and a statistician). Two more code reviews were done on the first programs. Their reports are in `critics/`.

| Criticism | What I did |
|---|---|
| Real bugs that the tests missed: COBOL fields too narrow, a wrong last cent in Common Lisp, a crash in Python 0.9, touching columns in 704 assembly | Fixed, and added random tests that catch most of them |
| FORTRAN kept dollars in floating point; a real 704 would have lost a cent in the grand total | Rewritten to keep whole cents (4 more lines) |
| One trend line through all languages implies a steady decline that isn't in the data | Lines join only versions of the same language |
| Years were wrong for five columns | Corrected |
| Python 3 and ES6 programs used features from 2016 to 2019 | Rewritten to fit 2008 and 2015, with a checker |
| Machine code tokens were counted by a different rule | Removed |
| The prompt comparison hides the code it produces | Added the hollow dot and the comparison above |

## Objections that still stand

1. **One author.** One AI wrote every program and prompt, and AI reviewers checked them. The size of Claude's own Python shows that style can move the result about as much as fifty years of language design.
2. **Five small text programs.** No files, databases, networks, concurrency or multi-module code. The ranking holds up better than the exact ratios.
3. **Lines are not effort.** Time, debugging, testing and upkeep weren't measured.
4. **A prompt is not a program in the same sense.** It can give different code each time, and someone still has to check the code. It is on the chart because it is what a person types to get the program.
5. **Some prompts were reworded.** Primes gained "using a sieve", payroll got a new example, and the editor gained one sentence. The first editor prompt failed three out of three because a rule was unclear. The originals are in `results/claude/v1`.
6. **Library help varies.** Python sorts in 3 lines because its library does the work. Leave out sort and assembly falls from 14 to about 11 times Python. The assembly also spells out number conversion that a 1956 shop would have taken from a shared library.
7. **Machine code wasn't hand-coded.** It is the assembler's output, so it matches the assembly by construction. It looks slightly shorter only because storage reservations load no words.
8. **JavaScript 1.0 carries its web page.** Without the HTML a typical program is about 45 lines instead of 62.
9. **Missing languages.** APL would probably have been very short in the 1960s. Perl, BASIC and Smalltalk are also missing.
10. **Equal on tests, not equal in robustness.** The versions handle malformed input differently, and the specification doesn't ask them to.
11. **The editor is a line editor**, like Unix `ed`, not a full-screen one, so that every machine here could run it.
12. **History partly from memory.** The historian checked the main dates against web sources but could open few original manuals. Items it could not source are marked "recall" in its report.
