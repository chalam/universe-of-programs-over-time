# Hacker News commenter

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

Ratios are lines vs Python 3, from `stats.py` plus my own recomputation. No project sources edited; running `stats.py` rewrote `results/summary.json`.

**1. "Your Python baseline is polished. The same model's default Python is as long as FORTRAN."** *Right, and the most damaging.*
- `results/claude/` medians, primes/sort/payroll/editor: 24/10/35/96 lines. Your `py3`: 7/3/13/60.
- Typical is 30.0 vs 11.3 lines (2.65x; tokens 2.04x). FORTRAN is 34.2.
- One author's style moves the result about as much as 50 years of languages.
- **Fix:** plot "Python Claude wrote from the prompt" as its own point, and say the hand versions were polished for idiom.

**2. "A prompt isn't a program. The model supplies the rest, and by characters you barely win."** *Right.*
- Lines 0.42x, tokens 0.53x, characters 0.76x. The payroll prompt has 1.02x Python's characters, sort 1.21x.
- **Fix:** draw it as a hollow, unconnected marker labelled "specification, not program", and publish characters.
- **Caveat:** output varies per run; name the model and give the 3/3 pass counts.

**3. "You tuned the prompt against the tests."** *Partly right.*
- `editor-v1` failed 3/3, then gained a sentence settling exactly that case. METHOD admits this, but not that the primes and payroll prompts were also revised (v1 passed 3/3).
- Primes gained "using a sieve"; payroll only changed its example.
- **Fix:** disclose every revision and publish the `v1` folder. Say first-draft score was 4 of 5 programs. Better: rerun on fresh, unseen tests.

**4. "The years are wrong."** *Right.*
- `py3/payroll.py` uses f-strings (3.6, 2016) and `py3/editor.py` uses `:=` (3.8, 2019), so neither runs on 2008 Python.
- `es6/payroll.js` uses `padStart`/`padEnd` (ES2017).
- `f2/editor.f` uses SUBROUTINE, CALL and COMMON: FORTRAN II, 1958.
- The LISP 1.5 manual is 1962, not 1960.
- C ran on V7 (1979) but is plotted at 1972.
- **Fix:** relabel Python 3.8/2019, JavaScript 2017, FORTRAN II/1958, LISP 1.5/1962, C (V7)/1979. (Dates are from my own knowledge; check before publishing.)

**5. "You're measuring the standard library, not the language."** *Mostly right.*
- Sort is 3 lines in Python and 107 in SAP (36x). Dropping it cuts SAP 14.2x→10.4x, COBOL-60 9.0x→6.5x, FORTRAN 3.0x→2.4x.
- SAP also hand-writes number conversion that SHARE supplied.
- **Fix:** publish the without-sort column and per-program dots, not just the mean.

**6. "LOC is meaningless, and your token count is broken too."** *Half right.*
- Machine code scores 2.56x tokens, *below* its own assembly source (4.38x) and COBOL-60 (4.92x), because `count.py` hard-codes two tokens per word.
- JavaScript 1.0's 5.42x includes HTML; its "hello" is 8 lines, one of them the program.
- **Fix:** drop machine code from the token chart with a note; show JavaScript with and without the page wrapper.

**7. "No APL, Perl, BASIC or Smalltalk: you left out the languages that break the story."** *Right about APL.*
- A 1960s APL would probably beat Python on primes and sort, so "shrinking over time" partly reflects selection. Your own data already isn't monotonic: LISP 1.5 (2.99x) beats Java 1.0 (3.40x), and Common Lisp (1.08x) nearly ties Python.
- **Fix:** add Perl (`/usr/bin/perl` is installed; five short programs). APL needs an interpreter, which I didn't check for.
- **Caveat:** "17 chosen language versions, not a survey; terse languages such as APL are missing."

**Do first:** 1, 4 and 6. They are checkable from your own files, so a commenter will find them.

**Safe headline:** "Most of the drop came by the first high-level languages: assembly to FORTRAN is about 4.7x, FORTRAN to Python about 3x, on five small programs by one LLM author."
