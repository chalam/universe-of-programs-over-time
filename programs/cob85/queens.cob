       IDENTIFICATION DIVISION.
       PROGRAM-ID. QUEENS.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  PRINT-FILE.
       01  PRINT-LINE              PIC X(72).
       WORKING-STORAGE SECTION.
       01  BOARD.
           05  QUEEN-COL           PIC 9 OCCURS 8 TIMES.
       01  BOARD-LINE.
           05  BOARD-OUT           PIC Z9 OCCURS 8 TIMES.
       01  COUNT-LINE.
           05  COUNT-OUT           PIC Z(3)9.
           05  FILLER              PIC X(10) VALUE " SOLUTIONS".
       01  THIS-ROW                PIC S9(4) BINARY.
       01  R                       PIC S9(4) BINARY.
       01  DISTANCE                PIC S9(4) BINARY.
       01  SOLUTION-COUNT          PIC 9(4) BINARY VALUE ZERO.
       01  SAFE-FLAG               PIC X.
           88  SAFE                VALUE "Y".
           88  ATTACKED            VALUE "N".
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN OUTPUT PRINT-FILE
           MOVE ZEROS TO BOARD
           MOVE 1 TO THIS-ROW
           PERFORM UNTIL THIS-ROW = ZERO
               IF QUEEN-COL(THIS-ROW) = 8
                   MOVE ZERO TO QUEEN-COL(THIS-ROW)
                   SUBTRACT 1 FROM THIS-ROW
               ELSE
                   ADD 1 TO QUEEN-COL(THIS-ROW)
                   PERFORM CHECK-SAFE
                   IF SAFE
                       PERFORM ACCEPT-QUEEN
                   END-IF
               END-IF
           END-PERFORM
           MOVE SOLUTION-COUNT TO COUNT-OUT
           WRITE PRINT-LINE FROM COUNT-LINE
           CLOSE PRINT-FILE
           STOP RUN.
       CHECK-SAFE.
           SET SAFE TO TRUE
           PERFORM VARYING R FROM 1 BY 1 UNTIL R = THIS-ROW
               COMPUTE DISTANCE = QUEEN-COL(R) - QUEEN-COL(THIS-ROW)
               IF DISTANCE = ZERO OR DISTANCE = THIS-ROW - R
                       OR DISTANCE = R - THIS-ROW
                   SET ATTACKED TO TRUE
               END-IF
           END-PERFORM.
       ACCEPT-QUEEN.
           IF THIS-ROW < 8
               ADD 1 TO THIS-ROW
           ELSE
               ADD 1 TO SOLUTION-COUNT
               IF SOLUTION-COUNT = 1
                   PERFORM VARYING R FROM 1 BY 1 UNTIL R > 8
                       MOVE QUEEN-COL(R) TO BOARD-OUT(R)
                   END-PERFORM
                   WRITE PRINT-LINE FROM BOARD-LINE
               END-IF
           END-IF.
