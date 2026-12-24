# Working engineer

An AI reviewer playing this part. Written about the draft in `METHOD-as-reviewed.md`; many points were fixed afterwards (see `REPORT.md`).

**Verdict:** publishable as "source size of small programs", not as effort or productivity. I edited no project files. All ratios are relative to Python 3, over the four programs excluding hello.

**1. The prompt comparison mixes input with source. Right, and the most serious.**
- The prompt's 0.42x lines is what a person types. The Python that runs is about 2.65x (median of 3 tries: primes 24 lines vs 7, sort 10 vs 3, payroll 35 vs 13, editor 96 vs 60).
- In non-blank characters the prompt is 0.76x; payroll is 1.02x and sort 1.21x.
- *Fix:* add a "Python Claude wrote" bar beside the prompt. Caveat: "Someone still has to review and maintain this code."

**2. The hidden system prompt is material. Right.**
- `run_claude.py` adds 33 words (38 tokens by your counter). The visible primes prompt is 21 tokens, sort 28.
- Charging it to every prompt moves tokens from 0.53x to 0.96x. That is an upper bound, since it is reusable boilerplate.
- *Fix:* publish both figures. METHOD mentions the prompt but not its size.

**3. Lines are not effort. Right.**
- Nothing records time, failed runs, test writing or review.
- The editor prompt shows the gap. Its first version failed 3 of 3 on `editor.2.in` line 21, and the fix came from tests with known answers.
- METHOD reports only that edit. Comparing `results/claude/v1` with `programs/claude` shows primes, payroll, words, calc and lisp were also reworded, though all had passed.
- *Fix:* title it "source size", disclose all six edits, and say the tests aren't counted.

**4. "Typical" leans on tiny programs, especially sort. Partly right.**
- Python's sort is 3 lines, so one library call drives the ratios. Without sort: SAP 14.2x→10.4x, COBOL-60 9.0x→6.5x, JavaScript 1.0 5.4x→3.9x, C 3.0x→2.5x.
- SAP's editor alone is 7.1x.
- The ranking is sturdier than the exact ratios. Over nine programs, FORTRAN is 3.3x, C 3.25x, COBOL-60 7.75x, prompt 0.33x.
- None tests files, databases, networking, concurrency or multi-module code.
- *Fix:* show the per-program range, quote rounded ratios, and publish the nine-program check.

**5. Equal test output is not equal error handling. Right.** The spec promises well-formed input, so these are not spec failures. I ran four editors on bad input (C under modern gcc, not V7):

| Input | Python 3 | Java 17 | C | Generated Python (try 1) |
|---|---|---|---|---|
| Ends without `Q` | prints `?` forever | crashes | exits | exits |
| `D 1` | `?` | crashes | `?` | `?` |
| `S 1 /ABC` | `?` | crashes | silently deletes ABC | `?` |

- By reading only: C uses unbounded `gets`; FORTRAN has no check at line 101.
- Some of the generated code's extra length is this hardening, so issue 1 is not pure bloat.
- *Fix:* add this table, and say "equivalent on the supplied tests only" (three for the editor, one each for calc and lisp).

**6. Both measures have unit problems. Right.**
- Lines reward layout: 33 of C's 176 editor lines and 19 of Java 17's 94 are only braces; Python has none.
- Machine-code tokens are hard-coded as 2 per line. `count.py` itself says this is "not comparable" with SAP, yet `stats.py` prints 2.56x beside SAP's 4.38x, making machine code look terser than assembly.
- Prompt lines depend on the 72-column wrap.
- *Fix:* print "n/a" for machine-code tokens, and lead with tokens whenever prompts are compared.

**Do first:** 1, 2 and the machine-code token fix. They change what the chart appears to say, and the data already exists.

**Suggested caveat:** "One AI author, small text programs, equal output on a few tests. This measures how much source was written, not how long it took, how reliable it is, or what it costs to maintain."
