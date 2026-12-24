       IDENTIFICATION DIVISION.
       PROGRAM-ID. CALC.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  CARD-IN.
           05  CARD-CHAR           PIC X OCCURS 72 TIMES.
       01  COUNT-CARD.
           05  CARD-COUNT          PIC Z(5)9.
           05  FILLER              PIC X(66).
       FD  PRINT-FILE.
       01  PRINT-LINE              PIC X(72).
       WORKING-STORAGE SECTION.
       01  STATEMENT-COUNT         PIC 9(6) BINARY.
       01  CARD-POS                PIC 9(4) BINARY.
       01  TOKEN                   PIC X.
           88  END-OF-CARD         VALUE HIGH-VALUE.
           88  OPERATOR            VALUES "+" "-" "*" "/".
       01  DIGIT REDEFINES TOKEN   PIC 9.
       01  LETTERS                 PIC X(26)
                                   VALUE "ABCDEFGHIJKLMNOPQRSTUVWXYZ".
       01  LETTER-TABLE REDEFINES LETTERS.
           05  LETTER              PIC X OCCURS 26 TIMES INDEXED BY L.
       01  VARIABLE-TABLE.
           05  VARIABLE-VALUE      PIC S9(9) BINARY OCCURS 26 TIMES.
       01  TARGET                  PIC 9(4) BINARY.
       01  ERROR-FLAG              PIC X.
           88  IN-ERROR            VALUE "Y".
           88  NO-ERROR            VALUE "N".
       01  STATE-FLAG              PIC X.
           88  WANT-OPERAND        VALUE "1".
           88  WANT-OPERATOR       VALUE "2".
      *    OPERATORS WAITING, "(" LOWEST; "~" IS UNARY MINUS.
       01  OPERATOR-DEPTH          PIC S9(4) BINARY.
       01  OPERATOR-STACK.
           05  OP                  PIC X OCCURS 80 TIMES.
       01  PRIORITY-STACK.
           05  OP-PRIORITY         PIC 9 OCCURS 80 TIMES.
       01  NEW-PRIORITY            PIC 9.
       01  VALUE-DEPTH             PIC S9(4) BINARY.
       01  VALUE-STACK.
           05  VAL                 PIC S9(9) BINARY OCCURS 80 TIMES.
       01  RESULT-OUT              PIC -(7)9.
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           INITIALIZE VARIABLE-TABLE
           READ CARD-FILE
           MOVE CARD-COUNT TO STATEMENT-COUNT
           PERFORM PROCESS-STATEMENT STATEMENT-COUNT TIMES
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
       PROCESS-STATEMENT.
           READ CARD-FILE
           SET NO-ERROR TO TRUE
           PERFORM FIND-TARGET
           MOVE ZERO TO OPERATOR-DEPTH VALUE-DEPTH
           SET WANT-OPERAND TO TRUE
           PERFORM NEXT-TOKEN
           PERFORM UNTIL END-OF-CARD OR IN-ERROR
               IF WANT-OPERAND
                   PERFORM TAKE-OPERAND
               ELSE
                   PERFORM TAKE-OPERATOR
               END-IF
           END-PERFORM
           IF WANT-OPERAND
               SET IN-ERROR TO TRUE
           END-IF
           MOVE 1 TO NEW-PRIORITY
           PERFORM APPLY-OPERATORS
           IF OPERATOR-DEPTH > ZERO
               SET IN-ERROR TO TRUE
           END-IF
           EVALUATE TRUE
               WHEN IN-ERROR
                   MOVE "ERROR" TO PRINT-LINE
                   WRITE PRINT-LINE
               WHEN TARGET > ZERO
                   MOVE VAL(1) TO VARIABLE-VALUE(TARGET)
               WHEN OTHER
                   MOVE VAL(1) TO RESULT-OUT
                   WRITE PRINT-LINE FROM RESULT-OUT
           END-EVALUATE.
       FIND-TARGET.
           MOVE ZERO TO TARGET CARD-POS
           PERFORM NEXT-TOKEN
           SET L TO 1
           SEARCH LETTER
               WHEN LETTER(L) = TOKEN
                   PERFORM NEXT-TOKEN
                   IF TOKEN = "="
                       SET TARGET TO L
                   END-IF
           END-SEARCH
           IF TARGET = ZERO
               MOVE ZERO TO CARD-POS
           END-IF.
       NEXT-TOKEN.
           MOVE SPACE TO TOKEN
           PERFORM UNTIL TOKEN NOT = SPACE
               ADD 1 TO CARD-POS
               IF CARD-POS > 72
                   SET END-OF-CARD TO TRUE
               ELSE
                   MOVE CARD-CHAR(CARD-POS) TO TOKEN
               END-IF
           END-PERFORM.
       TAKE-OPERAND.
           EVALUATE TRUE
               WHEN TOKEN = "-"
                   MOVE "~" TO TOKEN
                   MOVE 4 TO NEW-PRIORITY
                   PERFORM PUSH-OPERATOR
               WHEN TOKEN = "("
                   MOVE ZERO TO NEW-PRIORITY
                   PERFORM PUSH-OPERATOR
               WHEN TOKEN NUMERIC
                   PERFORM TAKE-NUMBER
                   SET WANT-OPERATOR TO TRUE
               WHEN OTHER
                   SET L TO 1
                   SEARCH LETTER
                       AT END SET IN-ERROR TO TRUE
                       WHEN LETTER(L) = TOKEN
                           ADD 1 TO VALUE-DEPTH
                           MOVE VARIABLE-VALUE(L) TO VAL(VALUE-DEPTH)
                           SET WANT-OPERATOR TO TRUE
                   END-SEARCH
           END-EVALUATE
           PERFORM NEXT-TOKEN.
       TAKE-NUMBER.
           ADD 1 TO VALUE-DEPTH
           MOVE ZERO TO VAL(VALUE-DEPTH)
           PERFORM UNTIL TOKEN NOT NUMERIC
               COMPUTE VAL(VALUE-DEPTH) = VAL(VALUE-DEPTH) * 10 + DIGIT
               ADD 1 TO CARD-POS
               IF CARD-POS > 72
                   MOVE SPACE TO TOKEN
               ELSE
                   MOVE CARD-CHAR(CARD-POS) TO TOKEN
               END-IF
           END-PERFORM
           SUBTRACT 1 FROM CARD-POS.
       TAKE-OPERATOR.
           EVALUATE TRUE
               WHEN TOKEN = ")"
                   MOVE 1 TO NEW-PRIORITY
                   PERFORM APPLY-OPERATORS
                   IF OPERATOR-DEPTH = ZERO
                       SET IN-ERROR TO TRUE
                   ELSE
                       SUBTRACT 1 FROM OPERATOR-DEPTH
                   END-IF
               WHEN OPERATOR
                   IF TOKEN = "+" OR "-"
                       MOVE 2 TO NEW-PRIORITY
                   ELSE
                       MOVE 3 TO NEW-PRIORITY
                   END-IF
                   PERFORM APPLY-OPERATORS
                   PERFORM PUSH-OPERATOR
                   SET WANT-OPERAND TO TRUE
               WHEN OTHER
                   SET IN-ERROR TO TRUE
           END-EVALUATE
           PERFORM NEXT-TOKEN.
       PUSH-OPERATOR.
           ADD 1 TO OPERATOR-DEPTH
           MOVE TOKEN TO OP(OPERATOR-DEPTH)
           MOVE NEW-PRIORITY TO OP-PRIORITY(OPERATOR-DEPTH).
       APPLY-OPERATORS.
           PERFORM WITH TEST BEFORE UNTIL IN-ERROR
                   OR OPERATOR-DEPTH = ZERO
                   OR OP-PRIORITY(OPERATOR-DEPTH) < NEW-PRIORITY
               PERFORM APPLY-OPERATOR
               SUBTRACT 1 FROM OPERATOR-DEPTH
           END-PERFORM.
       APPLY-OPERATOR.
           IF OP(OPERATOR-DEPTH) = "~"
               MULTIPLY -1 BY VAL(VALUE-DEPTH)
           ELSE
               SUBTRACT 1 FROM VALUE-DEPTH
               EVALUATE OP(OPERATOR-DEPTH)
                   WHEN "+"
                       ADD VAL(VALUE-DEPTH + 1) TO VAL(VALUE-DEPTH)
                   WHEN "-"
                       SUBTRACT VAL(VALUE-DEPTH + 1)
                           FROM VAL(VALUE-DEPTH)
                   WHEN "*"
                       MULTIPLY VAL(VALUE-DEPTH + 1)
                           BY VAL(VALUE-DEPTH)
                   WHEN "/"
                       DIVIDE VAL(VALUE-DEPTH + 1)
                           INTO VAL(VALUE-DEPTH)
                           ON SIZE ERROR SET IN-ERROR TO TRUE
                       END-DIVIDE
               END-EVALUATE
           END-IF.
