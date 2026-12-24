# Universe of programs over time

How many lines of code does it take to write a program, and how has that changed? The same five programs, written in 17 language versions from 1955 machine code to Java 17, and as prompts to Claude.

**The original idea is Boris Cherny's.** He asked this question and published [his original experiment](https://github.com/bcherny/universe-of-programs-over-time), with 100 programs in 28 languages, and [an essay about it](https://borischerny.com/ai/2026/12/21/software-singularity.html). This separate project builds on his idea with its own versions of five programs. It follows seven languages from an early version to a later one, and tests whether unfamiliar programs need longer prompts. He isn't involved in it and hasn't endorsed it.

**Claude, an AI, wrote** all the programs, prompts, reviews and text here.

![Lines of code by year of the language](charts/lines.png)

The biggest cut came first: a typical program took 161 lines of IBM 704 assembly and 35 of FORTRAN II. Python 3 takes 11 and a prompt about 5, though the Python that Claude writes from that prompt is about 30. [REPORT.md](REPORT.md) has the full results, the method and the objections that still stand.

The report also compares these results with Cherny's larger experiment, and adds six ideas that go beyond the essay behind it. One of them was tested on ten pairs of programs and was not supported.

## What is here

- `REPORT.md`: the findings, method and open objections
- `docs/`: the [interactive chart and source viewer](https://chalam.github.io/universe-of-programs-over-time/), served by GitHub Pages. You can also open `docs/index.html` from a download
- `charts/`: the charts as PNG and SVG
- `programs/<language>/`: every program. The main comparison uses hello, primes, sort, payroll and editor; the other five are extras
- `all-programs.txt`: the 90 main programs and prompts in one plain file
- `spec/`: program definitions, tests and the scripts that made them
- `results/`: counts, test results and Claude's answers
- `critics/`: the reviewers' reports, and the draft they reviewed
- `novelty/`: the test of familiar against unfamiliar programs, with its plan, prompts, answers and tests
- `harness/`: Python scripts that run, check, count and draw

## Rerun

    python3 harness/count.py && python3 harness/stats.py && python3 harness/robust.py
    python3 harness/chart.py && python3 harness/build_page.py
    python3 harness/compare.py PATH_TO_CLONE && python3 harness/compare_chart.py   # needs a clone of the larger project
    python3 harness/run.py -c py3,f90,cl -p hello,editor
    python3 harness/run_v7.py hello,editor      # C on 1979 Unix

Counting and drawing need only Python (the PNGs also need Node with Playwright). Running needs the compilers: gfortran, GnuCOBOL, SBCL, Hugs, Node, JDK 8 and JDK 17 or later. The oldest languages also need tools that are not included because they are large or belong to others. Put them in a folder and set `LOC_TOOLS` to it:

- `probe/sims/BIN/i704`: the IBM 704 simulator from github.com/rcornwell/sims, with `harness/i704-halt.patch`
- `probe/opensimh/BIN/i1401` and `f1401/fortran.tap`: open-simh's IBM 1401 and the IBM FORTRAN compiler tape
- `tc/v7a/rp06-0.disk`: a Unix V7 disk image for open-simh's PDP-11
- `probe/py091`: Python 0.9.1 built from source
- `tc/jdk10/lib/classes.zip`: the class library from JDK 1.0.2

## License

[MIT](LICENSE). `harness/i704-halt.patch` changes a simulator that belongs to others, and that code stays under its own license.
