       IDENTIFICATION DIVISION.
       PROGRAM-ID. WORDCNT.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
           SELECT SORT-FILE ASSIGN TO SORTWK.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  CARD-IN                 PIC X(72).
       01  COUNT-CARD.
           05  CARD-COUNT          PIC Z(5)9.
           05  FILLER              PIC X(66).
       FD  PRINT-FILE.
       01  PRINT-LINE.
           05  WORD-OUT            PIC X(13).
           05  COUNT-OUT           PIC Z(5)9.
       SD  SORT-FILE.
       01  SORT-RECORD.
           05  SORT-WORD           PIC X(12).
           05  SORT-COUNT          PIC 9(6).
       WORKING-STORAGE SECTION.
       01  LINE-COUNT              PIC 9(6) BINARY.
       01  CARD-POS                PIC 9(4) BINARY.
       01  THIS-WORD               PIC X(12).
       01  WORDS-USED              PIC 9(4) BINARY VALUE ZERO.
       01  WORD-TABLE.
           05  WORD-ENTRY OCCURS 100 TIMES INDEXED BY W.
               10  WORD-TEXT       PIC X(12).
               10  WORD-TALLY      PIC 9(6).
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           READ CARD-FILE
           MOVE CARD-COUNT TO LINE-COUNT
           PERFORM COUNT-LINE LINE-COUNT TIMES
           SORT SORT-FILE
               ON DESCENDING KEY SORT-COUNT
               ON ASCENDING KEY SORT-WORD
               INPUT PROCEDURE IS RELEASE-WORDS
               OUTPUT PROCEDURE IS PRINT-WORDS
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
       COUNT-LINE.
           READ CARD-FILE
           MOVE 1 TO CARD-POS
           PERFORM UNTIL CARD-POS > 72
               UNSTRING CARD-IN DELIMITED BY ALL SPACE
                   INTO THIS-WORD WITH POINTER CARD-POS
               IF THIS-WORD NOT = SPACES
                   PERFORM ENTER-WORD
               END-IF
           END-PERFORM.
       ENTER-WORD.
           SET W TO 1
           SEARCH WORD-ENTRY
               WHEN W > WORDS-USED
                   ADD 1 TO WORDS-USED
                   MOVE THIS-WORD TO WORD-TEXT(W)
                   MOVE 1 TO WORD-TALLY(W)
               WHEN WORD-TEXT(W) = THIS-WORD
                   ADD 1 TO WORD-TALLY(W)
           END-SEARCH.
       RELEASE-WORDS.
           PERFORM VARYING W FROM 1 BY 1 UNTIL W > WORDS-USED
               RELEASE SORT-RECORD FROM WORD-ENTRY(W)
           END-PERFORM.
       PRINT-WORDS.
           PERFORM WORDS-USED TIMES
               RETURN SORT-FILE
                   AT END CONTINUE
               END-RETURN
               MOVE SORT-WORD TO WORD-OUT
               MOVE SORT-COUNT TO COUNT-OUT
               WRITE PRINT-LINE
           END-PERFORM.
