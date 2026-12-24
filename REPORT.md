# How many lines does it take to write a program?

Claude, an AI, wrote the same five programs in 17 language versions, from 1955 machine code to Java 17, and as prompts to itself. It also wrote this report.

**The original idea is Boris Cherny's.** He asked this question and published [his original experiment](https://github.com/bcherny/universe-of-programs-over-time) and [an essay about it](https://borischerny.com/ai/2026/12/21/software-singularity.html). This separate project builds on his idea with its own versions of five programs. It follows seven languages from an early version to a later one, and [tests whether unfamiliar programs need longer prompts](#testing-the-first-idea). He isn't involved in it and hasn't endorsed it.

![Lines by year](charts/lines.png)

*Blue arrows go from the older to the newer version of the same language. The orange arrow isn't about time: for a typical program, you type a prompt of about 5 lines and Claude writes about 30 lines of Python, which someone still has to run, check and maintain.*

## Answer

- **The biggest cut came first.** A typical program took 161 lines of IBM 704 assembly and 35 lines of FORTRAN II: 4.5 times shorter.
- **FORTRAN to Python took fifty years and gave another 3.2 times** (35 lines to 11).
- **There is no steady decline in between.** FORTRAN II, LISP 1.5 and C all come out at 34 or 35 lines. COBOL and early JavaScript are much longer, and Java 1.0 (1996) is longer than FORTRAN. After FORTRAN, what a language was designed for matters more than its date.
- **A Claude prompt is shorter again: about 5 lines**, or 0.43 times the Python. The advantage shrinks to 0.53 times in tokens and 0.75 times in characters. If the hidden instructions sent with every prompt are counted in full, the token advantage nearly disappears (110 against 115).
- **The prompt doesn't remove the code.** The Python that Claude wrote from those prompts is about 30 lines for a typical program, 2.7 times the polished Python and close to FORTRAN's length.
- **A larger published project finds the same shape**, but much shorter prompts, because its prompts were deliberately cut down. See [the comparison](#compared-with-a-larger-project).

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

## Compared with a larger project

On December 21, 2026 Boris Cherny, who created Claude Code, published [an essay](https://borischerny.com/ai/2026/12/21/software-singularity.html) with a chart from [his original experiment](https://github.com/bcherny/universe-of-programs-over-time): 100 programs in 28 languages and as prompts. Here each language is compared with the same project's own C. Code lines are as each project counted them (neither counts blank lines or comments). Characters and prompts are counted by one rule for both.

![Size relative to C in both projects, from the oldest language to the newest](charts/comparison.png)

*Each point is the geometric mean over that project's own programs. Rows run from oldest to newest by the version year used here, and each arrow goes to the next newer language. An arrow means "next in time", not that one language grew out of the other. The published project dates some languages by their first appearance, which would put Haskell (1990) just before Python (1991). The last orange arrow goes from its prompts as first written to their shortened versions.*

| Size compared with C | Lines, ours | Lines, theirs | Characters, ours | Characters, theirs |
|---|---|---|---|---|
| Assembly (704 / PDP-8) | 4.67x | 6.54x | 3.64x | 3.68x |
| FORTRAN (II / I) | 1.03x | 1.30x | 1.12x | 1.40x |
| COBOL-60 | 2.95x | 2.62x | 5.64x | 4.34x |
| LISP 1.5 | 0.98x | 1.07x | 1.83x | 1.70x |
| Haskell 98 | 0.46x | 0.43x | 1.01x | 0.92x |
| Python (0.9 / 1.0) | 0.50x | 0.55x | 0.97x | 0.75x |
| JavaScript (1996 / 1999) | 1.79x | 0.71x | 2.67x | 0.88x |
| Java 1.0 | 1.12x | 0.95x | 1.94x | 1.43x |
| Prompt, not shortened | 0.10x | 0.15x | 0.48x | 0.60x |
| Prompt, shortened | not done | 0.05x | not done | 0.18x |

Ours covers four programs (all but hello). Theirs covers 98 to 100, except FORTRAN I with 37. Prompts are wrapped at 80 columns in both, so ours count slightly fewer lines here than in the table above.

**What holds up**

- **The shape is the same.** Assembly is far above everything else, COBOL-60 is the longest of the high-level languages compared here, FORTRAN and LISP 1.5 are close to C in lines, and Python and Haskell take about half as many lines.
- **No steady decline.** Their analysis also finds that a language's family explains size much better than its year, with no trend in lines among languages from 1975 on.

**What differs**

- **Prompts, because theirs were shortened.** Their first prompts were written for clarity. They then cut each one to the shortest wording that still passed, and 94 of the 100 ended up shorter. That moved the result from 3.7 lines of early Python per prompt line to 10.6. Ours, never shortened on purpose, gives 4.8. So the length of a prompt depends heavily on how hard someone tries to shorten it, and a single number for "a prompt" is misleading.
- **Short prompts rely on shared knowledge.** Their notes give the example of the echo program, whose prompt became "cat clone". They also report that 10 of the shortened prompts turned out to leave out needed rules and had to be repaired, and 6 went back to the original.
- **Assembly.** Theirs is for a PDP-8, a smaller machine that their notes say needs more instructions than a 704, and each program carries its own number routines. They report 3.7 times C once those routines are left out.
- **JavaScript.** Not a like-for-like pair. Ours is the 1996 version, without array literals and with its web page included. Theirs is the 1999 version run without a page.

**How much this proves**

- **It isn't an independent check on style.** Claude wrote the programs in both projects, so both could share the same habits.
- **The agreement is on averages.** On the four programs that roughly match, the gaps are wider: in lines compared with C, assembly is 9.6 times in theirs and 4.7 in ours, LISP 1.5 is 1.5 against 1.0, and Haskell is 0.7 against 0.5. The specifications differ (their editor is a much fuller `ed` clone, and their sort must be a bubble sort), so this is a loose match.
- **These are their published counts.** Their programs weren't rerun. `harness/compare.py` does the comparison and `results/comparison.json` has every figure.

## Six ideas the essay doesn't make

[The essay](https://borischerny.com/ai/2026/12/21/software-singularity.html) argues that software is becoming faster to build than to plan. These ideas go further. They are this report's, not the essay author's, and "evidence" below says how far the data supports each one. "The larger project" is the one compared above.

1. **Prompt length may measure novelty more than size.** *(Tested below, and not supported as stated.)* The essay uses program length as a rough proxy for friction, the gap between what a person wants and a machine doing it. In the larger project, a program that counts chess moves takes 3,445 characters of Python and a 770-character prompt, 4.5 times shorter. A screen editor takes 10,827 characters and a 7,110-character prompt, only 1.5 times shorter. Chess rules are already known, while that editor's particular rules had to be spelled out. The chess prompt was later cut to 175 characters. The editor's stayed as it was. If this holds, friction falls most for things that already exist and least for new ones.
   *Evidence: two hand-picked examples. A test on ten pairs of programs [did not support it](#testing-the-first-idea) except for small programs with a famous core.*

2. **Prompts hide decisions, which compilers don't.** A compiler fills in mechanical details without changing what the program means. A prompt leaves out choices that have several reasonable answers. The larger project's written specifications total 1.78 times as many characters as its early Python programs. A prompt is short partly because the model makes the remaining choices, often without saying so.
   *Evidence: the 1.78 is measured, though specifications also contain explanation. The conclusion is reasoning.*

3. **The next limit is checking, not planning.** The essay counts checking as part of the remaining work but doesn't treat it as the ceiling. As an illustration, a team that builds 10 changes a day and can properly check 4 adds 30 unchecked changes every five-day week. Building faster only makes that worse.
   *Evidence: reasoning. The numbers are made up to show the arithmetic.*

4. **Plan only what is hard to undo.** The essay's team dropped long-term roadmaps. A sharper rule is to plan when the chance of being wrong, times the cost of undoing it, is more than the cost of planning. A screen layout usually fails that test, so just build it. Stored data, public interfaces and security usually pass it.
   *Evidence: reasoning.*

5. **The request and its tests become the asset, and the code becomes replaceable.** The larger project's reviewer found that two programs generated from the same prompt typically shared about half their lines, and far fewer for the largest programs. In this project, the Python Claude wrote was 2.7 times longer than the polished version, and all of it passed. So keep and review the request and the tests, and treat the code as something that can be made again. This only works if the tests are good, and our reviewers found bugs that the first tests missed.
   *Evidence: the figures are measured. The conclusion is reasoning.*

6. **The singularity should be measurable.** The essay gives no test for whether a team has reached it. Record the hours spent deciding, building, checking and waiting for each piece of work. The line is crossed when building takes less time than deciding, but the benefit arrives only if checking keeps up.
   *Evidence: a proposal, not yet tried.*

**Together they change the claim:** software is becoming faster to build than to plan, so the advantage goes to whoever can decide and check fastest.

**What to try first:** idea 6. Log those four numbers for five pieces of work. If checking takes longest, idea 3 holds and faster building won't help much. If deciding does, the essay's version fits better.

### Testing the first idea

Idea 1 was tested on the ten programs. **As stated, it isn't supported.** The plan, with its pass mark, was committed before any prompt was requested (`novelty/PLAN.md`).

Each program got an unfamiliar twin: one well-known rule was swapped for an invented one, with little change to the code. Fresh Claudes that didn't know the purpose saw one program and wrote the prompt for it. Three wrote each version, and the middle-length prompt was used. It counted only if three more fresh Claudes, seeing just the prompt, all wrote a correct program. All 20 prompts passed that on the first try. The pass mark was the prompt growing more than the program in at least 9 of 10 pairs.

| Program | Invented rule | Prompt, characters | Prompt growth | Python growth | Prompt grew more? | All three unfamiliar prompts longer than all three familiar? |
|---|---|---|---|---|---|---|
| Hello | different text | 79 to 82 | 1.04x | 1.00x | yes | no |
| Primes | crosses out 2i+1, 3i+1 and so on | 132 to 445 | 3.37x | 1.02x | yes | yes |
| Sort | by last digit | 152 to 242 | 1.59x | 1.29x | yes | yes |
| Payroll | only hours 31 to 40 get overtime | 1,054 to 898 | 0.85x | 1.02x | no | no |
| Words | count adds position on the line | 406 to 468 | 1.15x | 1.18x | no | yes |
| Queens | diagonals reach three squares | 377 to 516 | 1.37x | 0.92x | yes | yes |
| Linear | terms alternately added and subtracted | 745 to 968 | 1.30x | 1.03x | yes | yes |
| Calc | `+ -` before `* /` | 1,059 to 978 | 0.92x | 1.00x | no | no |
| Lisp | COND takes the first NIL test | 1,765 to 1,648 | 0.93x | 1.00x | no | no |
| Editor | moved lines are reversed | 1,418 to 1,543 | 1.09x | 1.00x | yes | no |

- **The result is 6 of 10, short of 9.** Hello's "yes" is a three-character difference, which means nothing. Measured against the programs Claude wrote instead of the polished ones, it is 7 of 10, also short.
- **Small programs with a famous core did behave as predicted.** For primes, sort, queens and linear equations, the prompt grew more than the program, and every unfamiliar prompt was longer than every familiar one. Primes went from 132 characters to 445 while the code gained two. This pattern was noticed only after seeing the results, so it needs its own test.
- **For payroll, the calculator and Lisp, the unfamiliar prompt was shorter.** Those prompts are mostly input format, output format and edge cases, which have to be spelled out either way. The longest and shortest of three prompts for the same program typically differed by 14%, enough to hide a one-rule change.

**A possible better version, not yet tested:** being well known saves words on a program's central rule, but not on its format and special cases. As programs grow, the second part takes over.

**Limits.** One changed rule per program is a small dose for the larger ones. The writers were asked to leave out nothing that changes the output, which discourages leaning on shared knowledge. One AI, Claude, chose the rules and did all the writing. The pairs, prompts, answers and tests are in `novelty/`.

**What to do next.** The more useful next step is still logging your own hours spent deciding, building, checking and waiting, because it tests the essay's main claim on real work.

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

So C, Python 0.9.1 and four of the five FORTRAN programs ran on original compilers or interpreters. LISP 1.5 is the weakest: it ran only on an interpreter Claude wrote from what it knows of the manual. The first program ever run on a stored-program computer (Manchester Baby, 1948, in a commonly reproduced 19-instruction version) is in `programs/ssem` as a curiosity. That machine had 32 words of memory and could not hold these programs.

**Prompts.** Each prompt went to a fresh Claude with no tools, three times. All 15 answers passed, including on the later random tests for payroll and the editor.

## What the critics changed

Seven AI reviewers took part: three for the code and four for the method (a Hacker News commenter, a working engineer, a computing historian and a statistician). Two more code reviews were done on the first programs. Their reports are in `critics/`.

| Criticism | What was done |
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
9. **Missing languages.** APL, Perl, BASIC and Smalltalk aren't here. The larger project has them: its 1960s APL takes 0.68 times the lines of C and Perl 0.49.
10. **Equal on tests, not equal in robustness.** The versions handle malformed input differently, and the specification doesn't ask them to.
11. **The editor is a line editor**, like Unix `ed`, not a full-screen one, so that every machine here could run it.
12. **History partly from memory.** The historian checked the main dates against web sources but could open few original manuals. Items it could not source are marked "recall" in its report.
