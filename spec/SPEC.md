# The ten programs

Common rules (chosen so a 1957 card program and a 2021 script can both obey them naturally)

* Text in, text out. Upper case only. Input lines are at most 72 columns.
* Numbers are right-justified in fixed columns AND separated by blanks, so both `FORMAT(I6)` and `split()` work.
* Input that varies in length starts with a count card, because early FORTRAN could not test for end of file.
* Output is compared line by line after collapsing runs of blanks and dropping blank lines,
  so each language may use its natural formatting. A missing zero before a decimal point is accepted (`.02`).
* Input is well formed unless the program's own rules mention errors. Capacity limits are minimums.

| # | id | Program |
|---|----|---------|
| 1 | hello | Print `HELLO, WORLD`. |
| 2 | primes | Read N (cols 1-6, 2..1000). Print all primes <= N in order, one per line, using a sieve. |
| 3 | sort | Read count (1..100, cols 1-6), then that many integers (-99999..99999), one per card, cols 1-6. Print ascending, one per line. A language's own sort facility is allowed if it had one. |
| 4 | payroll | Read count (cols 1-6), then employee cards: dept (cols 1-3, 100-999), name (cols 5-14), hours (cols 16-18), rate in cents (cols 20-23, always even). Cards are already grouped by dept. Hours over 40 are paid at 1.5x. Per employee print `dept name hours gross` with gross in dollars, two decimals. When the dept changes, and at the end, print `DEPT ddd TOTAL gross`. Finally `GRAND TOTAL gross`. (Totals under 1,000,000.00; no thousands separators.) |
| 5 | words | Read count (cols 1-6), then that many text lines holding upper-case words (letters only, 1-12 long) separated by one or more blanks. Print each distinct word (up to 100) and its frequency, by descending frequency, ties alphabetical. |
| 6 | queens | No input. Find all solutions of the eight queens problem. Print the first in lexicographic order as eight column numbers (row 1 first), then `92 SOLUTIONS` - the count must be computed. |
| 7 | linear | Read n (1..10, cols 1-6), then the n x (n+1) augmented matrix by rows, one number per card (cols 1-10, with decimal point). Solve by Gaussian elimination with partial pivoting. Print `X i = value`, 3 decimals, one per line, or `SINGULAR` if the best pivot is below 1E-4 in magnitude. |
| 8 | calc | Read count (cols 1-6), then that many statements. `V = expr` assigns (V is a single letter) and prints nothing; `expr` prints its value. Integers, `+ - * /` (division truncates toward zero), parentheses, unary minus, usual precedence, left associative, blanks may separate tokens and two adjacent operands are an error. Unset variables are 0. Magnitudes stay under 1,000,000. On a syntax error or division by zero print `ERROR` and assign nothing. |
| 9 | lisp | Read count (cols 1-6), then that many expressions, one per line. Evaluate each and print the result. Data: symbols (up to 6 characters), integers, pairs. Forms: `(QUOTE x)`, `(COND (p e) ...)`, `(LAMBDA (v ...) e)`, `(DEFINE name e)` which prints the name. Functions: CAR CDR CONS ATOM EQ (symbols and integers) PLUS DIFFERENCE TIMES LESSP. NIL, T, LAMBDA forms and the names of built-in functions evaluate to themselves; NIL is `()` and prints `NIL`; `(CONS 1 2)` prints `(1 . 2)`. Functions may be recursive and may be passed as arguments. Errors need not be handled. |
| 10 | editor | A line editor holding up to 100 lines of 72 characters. Commands, one per line, arguments separated by single blanks: `A n` append the following lines after line n until a line holding only `.`; `D m n` delete; `M m n k` move lines m..n to after line k; `S n /old/new/` replace the first occurrence of old on line n; `P m n` print as `number text`; `F /text/` print (numbered) every line containing text; `U` undo the last change (a second `U` redoes it; every valid A, D, M or S counts as a change, even one that leaves the text as it was); `Q` quit. Print `?` and change nothing when a line number is out of range, m > n, the move target k has m <= k < n, `old` is not found, there is nothing to undo, or the command letter is unknown. `n` may be 0 for `A` and `k` may be 0 for `M`. On a bad `A`, the text lines are still consumed. Commands are well formed; `old` and `text` are not empty, contain no `/` and do not end with a blank. Names in payroll are letters only. |
