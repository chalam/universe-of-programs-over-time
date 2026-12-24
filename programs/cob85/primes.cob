       IDENTIFICATION DIVISION.
       PROGRAM-ID. PRIMES.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  CARD-IN.
           05  CARD-N              PIC Z(5)9.
           05  FILLER              PIC X(66).
       FD  PRINT-FILE.
       01  PRINT-LINE.
           05  PRIME-OUT           PIC Z(5)9.
       WORKING-STORAGE SECTION.
       01  N                       PIC 9(6) BINARY.
       01  CANDIDATE               PIC 9(6) BINARY.
       01  MULT-NO                 PIC 9(6) BINARY.
       01  SIEVE.
           05  FILLER              PIC X OCCURS 1000 TIMES.
               88  CROSSED-OUT     VALUE "Y".
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           READ CARD-FILE
           MOVE CARD-N TO N
           MOVE SPACES TO SIEVE
           PERFORM VARYING CANDIDATE FROM 2 BY 1 UNTIL CANDIDATE > N
               IF NOT CROSSED-OUT(CANDIDATE)
                   MOVE CANDIDATE TO PRIME-OUT
                   WRITE PRINT-LINE
                   COMPUTE MULT-NO = 2 * CANDIDATE
                   PERFORM UNTIL MULT-NO > N
                       SET CROSSED-OUT(MULT-NO) TO TRUE
                       ADD CANDIDATE TO MULT-NO
                   END-PERFORM
               END-IF
           END-PERFORM
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
