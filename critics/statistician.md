# Statistician

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**Statistical review.** `summary.json` matches `sizes.json`. METHOD.md states no headline claims, so I tested the ones the data invite. No project files were edited.

**Ratio to Python 3 = 1** (geometric mean of 4 programs; brackets = leave-one-program-out range; 9 = all except hello)

| | Lines | Lines, 9 | Tokens |
|---|---|---|---|
| 704 machine code | 13.1 [9.6–16.2] | – | 2.6 [2.0–3.1]* |
| SAP | 14.2 [10.4–17.8] | – | 4.4 [3.4–5.3] |
| FORTRAN | 3.0 [2.4–3.4] | 3.3 | 2.1 [1.8–2.4] |
| LISP 1.5 | 3.0 [2.5–3.6] | 2.6 | 3.3 [2.8–3.6] |
| COBOL-60 | 9.0 [6.5–11.6] | 7.8 | 4.9 [3.8–6.0] |
| C | 3.0 [2.5–3.6] | 3.3 | 1.9 [1.6–2.2] |
| COBOL-85 | 7.0 [5.4–8.4] | 6.6 | 3.1 [2.7–3.5] |
| Haskell 1.0 | 1.4 [1.1–1.7] | 1.3 | 1.8 [1.6–2.0] |
| Fortran 90 | 2.4 [2.0–2.6] | 2.9 | 1.6 [1.4–1.8] |
| Python 0.9 | 1.5 [1.3–1.7] | 1.5 | 1.4 [1.4–1.5] |
| Common Lisp | 1.1 [1.0–1.3] | 1.2 | 1.1 [1.1–1.2] |
| JavaScript 1.0 | 5.4 [3.9–6.9] | 4.6 | 3.8 [2.9–4.8] |
| Java 1.0 | 3.4 [2.5–3.9] | 3.5 | 2.7 [2.1–3.1] |
| Haskell 98 | 1.4 [1.3–1.6] | 1.2 | 1.4 [1.3–1.5] |
| ES6 | 1.2 [1.1–1.3] | 1.3 | 1.5 [1.4–1.7] |
| Java 17 | 2.4 [1.9–2.8] | 2.4 | 2.1 [1.9–2.3] |
| Claude prompt | 0.42 [0.36–0.49] | 0.33 | 0.53 [0.47–0.62] |

*`count.py` says machine-code tokens aren't comparable.

- **Precision:** SAP's 95% t-interval (n=4) is 4.9–41 for lines. Its per-program ratios run 7–36, because Python's sort is 3 lines. By total lines, SAP is 9.5×.
- **Lines vs tokens:** Kendall tau is 0.74 (20 of 153 pairs flip), or 0.78 without machine code. LISP 1.5 drops from 10th to 15th.
- **Program choice:** lines tau is 0.92 for 4 vs 9 programs, and 0.87 against the five dropped programs alone.
- **Prompt wrap 60/72/100** (list breaks kept): 6.2/4.8/3.7 lines, or 0.55/0.42/0.33× Python. In characters it is 0.76×; the sort and payroll prompts are longer than the Python.

**Post-1957 slope per decade (log-linear)**

| | Lines | Tokens |
|---|---|---|
| With Claude | −21% [−34, −7] | −15% [−25, −5] |
| Without | −17% [−30, −1] | −11% [−22, 0] |
| Without Claude or COBOL | −11% [−24, +5] | −7% [−19, +5] |

These intervals are too narrow: 15 points come from 8 language families. Using first versions only (8 points), the lines slope interval includes zero.

**The baseline is terse.** Claude's own Python answers average 2.6× the lines (2.0× the tokens) of the reference Python by the same author. Against those answers, SAP is 5.4×, not 14×. Style moves results as much as most language gaps do.

**Python 3 is misdated.** Its programs use f-strings (2016) and `:=` (2019), but it is plotted at 2008. ES6 payroll uses `padStart`/`padEnd` (ES2017). Moving Python to 2016 barely changes the slope.

**Survives**
- Assembly to FORTRAN is the big drop: 4.7× in lines, 2.1× in tokens.
- COBOL is long and Python/Common Lisp short, on both measures.
- The prompt is shorter than Python in lines and tokens on these programs.

**Does not survive**
- A steady decline since 1957. FORTRAN, LISP 1.5 and C tie at about 34 lines; Java 1.0 (1996) is longer.
- Any exact multiple, e.g. "13×".
- Fine rankings: Python/Common Lisp/ES6, or FORTRAN/LISP 1.5/C.
- "Machine code is shorter than assembly": a counting artefact, since storage reservations are excluded.
- A prompt line count as a language property.

**Recommendations**
1. No trend line; connect versions within a family only.
2. Log scale, with the four program dots behind each mean.
3. Show tokens beside lines; omit machine-code tokens.
4. Give rounded ranges ("roughly 10–18×"). Call them the spread across programs, not confidence intervals.
5. Mark the Claude point as a different kind of thing: a prompt at 72 columns, with generated code length alongside.
6. State "one LLM author, one style" on the chart, disclose the 2.6× finding, fix the Python/ES6 dates or code, and publish the nine-program result.
