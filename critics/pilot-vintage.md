# Pilot review: vintage languages (hello, primes, sort)

SAP, FORTRAN II, COBOL and LISP pass their tests here. I read C but did not run it. Replacements marked **[tested]** were run on a scratch copy and pass the same tests. Claims marked **(recall)** are from memory: I found no primary source.

## Must fix

**1. cob85 primes, sort: `FUNCTION NUMVAL` is not in 1985 COBOL.** Intrinsic functions came with ANSI X3.23a-1989. Use de-editing MOVE, new in COBOL-85 (recall). **[tested]** 29→31, 37→39 lines.

    01  CARD-IN.
        05  CARD-NUMBER         PIC Z(5)9.      (sort: PIC -(5)9.)
        05  FILLER              PIC X(66).
    ...
        MOVE CARD-NUMBER TO N                   (sort also: TO SORT-NUMBER)

**2. cob60 vs cob85: different I/O styles.** cob60 declares files (SELECT, FD, OPEN, READ, WRITE, CLOSE); cob85 uses ACCEPT/DISPLAY. Much of the apparent 55→29 drop in primes is that choice, not the language. A COBOL-85 shop would also read a file. A file version of cob85 primes is 44 lines (I ran only test 2, which passes, with `-std=default`; `-std=cobol85` does not map KEYBOARD to stdin), or 42 if the harness injects the two `ORGANIZATION LINE SEQUENTIAL` lines as it does for cob60. Use files in cob85 for everything except hello:

    ENVIRONMENT DIVISION.
    INPUT-OUTPUT SECTION.
    FILE-CONTROL.
        SELECT CARD-FILE ASSIGN TO KEYBOARD.
        SELECT PRINT-FILE ASSIGN TO DISPLAY.
    DATA DIVISION.
    FILE SECTION.
    FD  CARD-FILE.
    01  CARD-IN.
        05  CARD-NUMBER   PIC Z(5)9.
        05  FILLER        PIC X(74).
    FD  PRINT-FILE.
    01  PRINT-LINE.
        05  PRIME-OUT     PIC Z(5)9.
    ...
        OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
        READ CARD-FILE AT END MOVE ZERO TO CARD-NUMBER END-READ
        ... WRITE PRINT-LINE ...
        CLOSE CARD-FILE PRINT-FILE

**3. f2 sort: loops around I/O.** Anyone writing FORTRAN used the I/O list. **[tested]** 20→18.

          READ 100, (K(I),I=1,N)
    ...
       45 PRINT 200, (K(I),I=1,N)

**4. f2 primes: hand-built loop where DO works.** Variable DO limits and increments were legal. The guard is needed because DO runs at least once. **[tested]** 17→16. Replace `J=I+I` through `GO TO 30`:

          M=I+I
          IF (M-N) 30,30,40
       30 DO 35 J=M,N,I
       35 K(J)=1

**5. sap sort: padded outer-loop test.** Six cards do the job of one TXL, which the same program uses at ENDP. **[tested]** 112→106. Delete `STO N` and `N BSS 1`, add `STD LAST` after `STD ENDP`, and replace `PXD 0,1` through `DONE WEF 2` with:

    LAST   TXL OUTER,1,**
           WEF 2

mc704/sort must be regenerated.

**6. lisp15 primes: not a sieve.** It filters by REMAINDER, which is trial division; the spec asks for a sieve and readers will say so. Strike multiples by addition. **[tested]** 16→17.

    (STRIKE (LAMBDA (M P L) (COND
      ((NULL L) NIL)
      ((LESSP M (CAR L)) (STRIKE (PLUS M P) P L))
      ((EQUAL M (CAR L)) (STRIKE (PLUS M P) P (CDR L)))
      (T (CONS (CAR L) (STRIKE M P (CDR L)))))))

In SIEVE, call `(STRIKE (CAR L) (CAR L) (CDR L))`.

**7. ssem: wrong claim in the header.** Secondary sources say the original of 21 June 1948 had 17 instructions and is lost; the 19-instruction text is a later version from Tootill's notebook. I could not open the Manchester page to check. Replace the first two lines with:

    * Highest proper factor - Manchester Baby, 1948. Surviving 19-instruction
    * version (Tootill notebook); the 17-instruction original is lost.

It is not one of the ten programs and count.py ignores it. If charted, use a separate marker: 19 instructions plus 5 constants.

## Disclose on the chart

- **SAP carries its own number conversion.** In primes, the BIN and PRINT routines are 40 of 86 cards before their constants. C gets scanf and qsort free; FORTRAN gets FORMAT. A 704 shop would normally have pulled SHARE library routines (recall). Self-contained is defensible, but say so.
- **mc704 is shorter than sap** (77 vs 86, 102 vs 112) only because ORG, BSS, BES and END load no words. It is assembler output, not hand-written octal.
- **Dates.** The C is V7 (1979), with stdio and qsort; do not plot it at 1972. These three f2 programs would also pass as 1957 FORTRAN; any using SUBROUTINE or FUNCTION subprograms needs 1958.

## Harness and counting

- `C60BAD` in run.py rejects `ACCEPT` and level `88`. I believe both were in COBOL-60 (recall). Check the April 1960 report before the larger programs; banning 88 could lengthen them.
- count.py skips `*` in column 7 for cob60. That comment form is later (recall); COBOL-60 used NOTE. No pilot program uses it.
- mc704 tokens are fixed at 2 per word, while SAP counts operation, address, tag and decrement separately. Do not compare those two by tokens.
- LISP primes packs about 12 tokens per line against 6.5 for C. Show tokens beside lines.

## Minor, no material change

- sap/hello uses `*` in column 1 for a remark. I associate that with FAP; `REM`, as in the other two, is safer (recall).
- SAP printing leaves column 1 to data. On a program-controlled printer, `H` or `-` would act as carriage control. FORTRAN handles this with `1H `.
- No SAP program tests for tape redundancy (RTT) after reading. Real ones did.
- cob60 primes EXAMINEs a numeric field for SPACES. The REDEFINES used in cob60 sort is cleaner (+1 line).
- lisp15 at N=1000 recurses about 1000 deep. That may overflow a real 7090 pushdown list; I am not certain.

## Clean

mc704/hello, f2/hello, cob60/hello, cob85/hello, lisp15 hello and sort, and all three C programs read as period code. I found no wrong output within the spec in any program.
