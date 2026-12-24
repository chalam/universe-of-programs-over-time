       IDENTIFICATION DIVISION.
       PROGRAM-ID. LINEAR.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  COUNT-CARD.
           05  CARD-N              PIC Z(5)9.
           05  FILLER              PIC X(66).
       01  VALUE-CARD.
           05  CARD-VALUE          PIC -(6)9.999.
           05  FILLER              PIC X(61).
       FD  PRINT-FILE.
       01  PRINT-LINE              PIC X(72).
       WORKING-STORAGE SECTION.
       01  N                       PIC S9(4) BINARY.
       01  N-PLUS-1                PIC S9(4) BINARY.
       01  I                       PIC S9(4) BINARY.
       01  J                       PIC S9(4) BINARY.
       01  K                       PIC S9(4) BINARY.
       01  P                       PIC S9(4) BINARY.
       01  FACTOR                  PIC S9(7)V9(10) PACKED-DECIMAL.
       01  BIGGEST                 PIC 9(7)V9(10) PACKED-DECIMAL.
       01  SAVED-ROW               PIC X(110).
       01  MATRIX.
           05  MATRIX-ROW OCCURS 10 TIMES.
               10  A               PIC S9(9)V9(10) PACKED-DECIMAL
                                   OCCURS 11 TIMES.
       01  SINGULAR-FLAG           PIC X VALUE "N".
           88  SINGULAR            VALUE "Y".
       01  ANSWER-LINE.
           05  FILLER              PIC X(2) VALUE "X ".
           05  I-OUT               PIC Z9.
           05  FILLER              PIC X(3) VALUE " = ".
           05  X-OUT               PIC -(6)9.999.
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           READ CARD-FILE
           MOVE CARD-N TO N
           COMPUTE N-PLUS-1 = N + 1
           PERFORM VARYING I FROM 1 BY 1 UNTIL I > N
               PERFORM VARYING J FROM 1 BY 1 UNTIL J > N-PLUS-1
                   READ CARD-FILE
                   MOVE CARD-VALUE TO A(I, J)
               END-PERFORM
           END-PERFORM
           PERFORM ELIMINATE-COLUMN
               VARYING K FROM 1 BY 1 UNTIL K > N OR SINGULAR
           IF SINGULAR
               MOVE "SINGULAR" TO PRINT-LINE
               WRITE PRINT-LINE
           ELSE
               PERFORM SUBSTITUTE-BACK VARYING I FROM N BY -1
                   UNTIL I = ZERO
               PERFORM VARYING I FROM 1 BY 1 UNTIL I > N
                   MOVE I TO I-OUT
                   COMPUTE X-OUT ROUNDED = A(I, N-PLUS-1)
                   WRITE PRINT-LINE FROM ANSWER-LINE
               END-PERFORM
           END-IF
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
       ELIMINATE-COLUMN.
           MOVE ZERO TO BIGGEST
           PERFORM VARYING I FROM K BY 1 UNTIL I > N
               IF A(I, K) > BIGGEST OR A(I, K) < - BIGGEST
                   MOVE A(I, K) TO BIGGEST
                   MOVE I TO P
               END-IF
           END-PERFORM
           IF BIGGEST < 0.0001
               SET SINGULAR TO TRUE
           ELSE
               MOVE MATRIX-ROW(K) TO SAVED-ROW
               MOVE MATRIX-ROW(P) TO MATRIX-ROW(K)
               MOVE SAVED-ROW TO MATRIX-ROW(P)
               ADD 1 K GIVING I
               PERFORM ELIMINATE-ROW VARYING I FROM I BY 1 UNTIL I > N
           END-IF.
       ELIMINATE-ROW.
           COMPUTE FACTOR ROUNDED = A(I, K) / A(K, K)
           PERFORM VARYING J FROM K BY 1 UNTIL J > N-PLUS-1
               COMPUTE A(I, J) ROUNDED = A(I, J) - FACTOR * A(K, J)
           END-PERFORM.
       SUBSTITUTE-BACK.
           COMPUTE J = I + 1
           PERFORM VARYING J FROM J BY 1 UNTIL J > N
               COMPUTE A(I, N-PLUS-1) ROUNDED =
                   A(I, N-PLUS-1) - A(I, J) * A(J, N-PLUS-1)
           END-PERFORM
           COMPUTE A(I, N-PLUS-1) ROUNDED = A(I, N-PLUS-1) / A(I, I).
