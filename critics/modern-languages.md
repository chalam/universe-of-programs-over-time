# Modern-language and prompt reviewer

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**One real bug, in the Common Lisp payroll. There are also two version violations and one large fairness question about the prompt.** I edited nothing in the project and made no claude CLI calls. Fixes marked [ran] passed my fuzzer in a scratch copy.

**Fuzzing:** I ran 220 random editor scripts (plain text, and text with `$&\*.`). All five editors and the three saved Claude editors agreed with my reference model. I also ran 40 payroll inputs. Only Common Lisp failed, on 11 of the 20 with large totals.

1. **`cl/payroll.lisp` lines 7, 21, 23: wrong money (must fix).**
   - `~10,2F` on a rational goes through single-float in SBCL. Amounts from about 131,072 up can be off by a cent or more, e.g. `217967.30` instead of `217967.29`. The spec allows totals under 1,000,000. Test 3's grand total (106,238.86) falls just below the threshold.
   - Fix [ran]: divide by `100d0` instead of `100` in all three places. Line count is unchanged.
   - Add a test with a grand total above 500,000, and run it on every column.

2. **`py3`: not the 2008 language.** METHOD and `stats.py` date the column 2008 (3.0).
   - f-strings (`payroll.py` 11, 12, 14) need 3.6. The walrus (`editor.py` 84) needs 3.8.
   - Either redate the column to 2019, or use `"{0} {1:10}…".format(...)` (same line count) plus the walrus-free loop in item 5.

3. **`es6/payroll.js` lines 4, 21: `padStart`/`padEnd` are ES2017.**
   - Fix [ran]: drop the padding, since the harness collapses blanks and hs98 doesn't pad either. It stays at 21 lines.
   - Add both names to a reject check in `run.py`, which has none for es6.

4. **The Claude line count omits the system prompt (`run_claude.py`, `SYS`).**
   - It supplies the language, stdin/stdout and "standard library only". That is about 3 lines at 72 columns.
   - Adding it to each program moves the four-program geometric mean from about 4.8 to 8.5 lines. METHOD mentions the prompt but not this effect.
   - Fix: publish both figures, or move "Python 3, standard input to standard output" into each prompt.

5. **`py3/editor.py` lines 1, 77–78, 84: mild padding, plus a hang.**
   - `read_line` reimplements `input()`. At end of file it returns `""` forever, so input without `Q` prints `?` endlessly.
   - Fix [ran]: delete `import sys` and `read_line`, then use `iter(input, ".")` and `for command in iter(input, "Q"):`. This takes it from 60 to 57 lines and removes the walrus.

6. **`j17/editor.java` line 103: crashes on a blank command line.**
   - `charAt(0)` throws `StringIndexOutOfBoundsException`, which isn't caught. The other four print `?`. The spec is borderline here.
   - Fix [ran]: catch `RuntimeException`. Line count is unchanged.

7. **`F /text/` with a slash inside the text is unspecified.**
   - For `F /A/B/`, hs98, es6 and j17 search for `A`, while cl and py3 search for `A/B`. The cl and py3 versions also strip slashes at the ends of the text.
   - Fix: add "text, old and new contain no `/`" to SPEC.

8. **`cl/payroll.lisp` line 15: names are read with the Lisp reader.** `O'BRIEN` crashes it. Reading symbols is idiomatic, so just add "names are letters only" to SPEC.

9. **Line width favours some columns slightly.** Longest payroll line: j17 97, hs98 93, es6 83, cl 76, py3 61; prompts wrap at 72. Rewrapping at 80 would add a few lines to j17 and hs98 payroll. State the limit used, or wrap all at 80.

**Prompts**
- **hello, primes, sort, payroll:** fine. They contain no algorithm hints beyond "using a sieve", which the spec also requires. Omitting card columns and capacity limits is harmless. The payroll example is arithmetically consistent.
- **editor:** complete. The sentence "Every valid A, D, M or S counts as a change…" was added after 3 of 3 failures. That is comparable to debugging the programs against the tests, and METHOD already discloses it. Keep the first-try result (0/3) next to the final one (3/3).

**Fine as they are**
- Both hs98 programs use only Haskell 98 libraries.
- Both j17 programs use only Java 17 features.
- `cl/editor.lisp` and `es6/editor.js` are correct and in-version.
- I found no golfing in any of the ten programs, and no padding beyond item 5.

**Not checked:** the other five programs and all other columns.
