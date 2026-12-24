       IDENTIFICATION DIVISION.
       PROGRAM-ID. LISP.
       ENVIRONMENT DIVISION.
       CONFIGURATION SECTION.
       SOURCE-COMPUTER. IBM-7090.
       OBJECT-COMPUTER. IBM-7090.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARD-READER.
           SELECT PRINT-FILE ASSIGN TO PRINTER.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE
           LABEL RECORDS ARE OMITTED
           DATA RECORDS ARE CARD-IN, COUNT-CARD.
       01  CARD-IN.
           02  CARD-CHAR       PICTURE X OCCURS 80 TIMES.
       01  COUNT-CARD.
           02  CARD-COUNT      PICTURE X(6).
           02  CARD-COUNT-N    REDEFINES CARD-COUNT PICTURE 9(6).
           02  FILLER          PICTURE X(74).
       FD  PRINT-FILE
           LABEL RECORDS ARE OMITTED
           DATA RECORD IS PRINT-LINE.
       01  PRINT-LINE.
           02  PRINT-CHAR      PICTURE X OCCURS 80 TIMES.
       WORKING-STORAGE SECTION.
       77  EXPRESSION-COUNT    PICTURE 9(6) COMPUTATIONAL.
       77  CARD-COL            PICTURE 9(4) COMPUTATIONAL.
       77  PRINT-COL           PICTURE 9(4) COMPUTATIONAL.
       77  C                   PICTURE 9(4) COMPUTATIONAL.
       77  I                   PICTURE 9(4) COMPUTATIONAL.
       77  D                   PICTURE 9(4) COMPUTATIONAL.
       77  SYMBOLS-USED        PICTURE 9(4) COMPUTATIONAL VALUE IS 15.
       77  CELLS-USED          PICTURE 9(4) COMPUTATIONAL VALUE IS 100.
       77  NEW-HEAD            PICTURE S9(7) COMPUTATIONAL.
       77  NEW-REST            PICTURE 9(4) COMPUTATIONAL.
       77  X                   PICTURE 9(4) COMPUTATIONAL.
       77  Y                   PICTURE 9(4) COMPUTATIONAL.
       77  P                   PICTURE 9(4) COMPUTATIONAL.
       77  Q                   PICTURE 9(4) COMPUTATIONAL.
       77  F                   PICTURE 9(4) COMPUTATIONAL.
       77  ENV                 PICTURE 9(4) COMPUTATIONAL.
       77  RESULT              PICTURE 9(4) COMPUTATIONAL.
       77  FUNCTION-NO         PICTURE 9(4) COMPUTATIONAL.
       77  ATOM-NUMBER         PICTURE S9(7) COMPUTATIONAL.
       77  NUMBER-FLAG         PICTURE 9.
       01  ONE-CHAR            PICTURE X.
       01  ONE-DIGIT           REDEFINES ONE-CHAR PICTURE 9.
       01  NUMBER-OUT          PICTURE -(7)9.
       01  NUMBER-CHARS        REDEFINES NUMBER-OUT.
           02  NUMBER-CHAR     PICTURE X OCCURS 8 TIMES.
       01  ATOM-NAME.
           02  ATOM-CHAR       PICTURE X OCCURS 12 TIMES.
      *    SYMBOLS 1 TO 15, IN THIS ORDER, ARE NIL, T, THE SPECIAL
      *    FORMS AND THE FUNCTIONS.
       01  FIRST-SYMBOLS.
           02  FILLER          PICTURE X(36) VALUE IS
               "NIL         T           QUOTE       ".
           02  FILLER          PICTURE X(36) VALUE IS
               "LAMBDA      DEFINE      COND        ".
           02  FILLER          PICTURE X(36) VALUE IS
               "CAR         CDR         CONS        ".
           02  FILLER          PICTURE X(36) VALUE IS
               "ATOM        EQ          PLUS        ".
           02  FILLER          PICTURE X(36) VALUE IS
               "DIFFERENCE  TIMES       LESSP       ".
           02  FILLER          PICTURE X(1020) VALUE IS SPACES.
       01  SYMBOL-TABLE        REDEFINES FIRST-SYMBOLS.
           02  SYMBOL-NAME     PICTURE X(12) OCCURS 100 TIMES.
      *    CELLS 1 TO 100 ARE THE SYMBOLS, HEAD BEING THE GLOBAL VALUE.
      *    THE REST ARE PAIRS, OR NUMBERS IF TAIL IS ZERO.
       01  CELL-TABLE.
           02  CELL            OCCURS 9000 TIMES.
               03  HEAD        PICTURE S9(7) COMPUTATIONAL.
               03  TAIL        PICTURE 9(4) COMPUTATIONAL.
      *    FOR READING, LIST-START IS A HEADER CELL AND LIST-END THE
      *    LAST CELL OF EACH OPEN LIST. PRINTING KEEPS THE REST OF
      *    EACH LIST IN LIST-START.
       01  LIST-STACK.
           02  LIST-ENTRY      OCCURS 100 TIMES.
               03  LIST-START  PICTURE 9(4) COMPUTATIONAL.
               03  LIST-END    PICTURE 9(4) COMPUTATIONAL.
               03  LIST-DOT    PICTURE 9.
      *    WHAT TO DO WITH THE NEXT RESULT. STEP 1 DEFINES THE SYMBOL
      *    SAVED, 2 TESTS A CONDITION, 3 ADDS TO THE EVALUATED LIST.
       01  WORK-STACK.
           02  WORK-ENTRY      OCCURS 300 TIMES.
               03  NEXT-STEP   PICTURE 9.
               03  SAVED       PICTURE 9(4) COMPUTATIONAL.
               03  SAVED-ENV   PICTURE 9(4) COMPUTATIONAL.
               03  VALUE-START PICTURE 9(4) COMPUTATIONAL.
               03  VALUE-END   PICTURE 9(4) COMPUTATIONAL.
       PROCEDURE DIVISION.
       BEGIN.
           OPEN INPUT CARD-FILE, OUTPUT PRINT-FILE.
           PERFORM SET-UP-SYMBOL VARYING I FROM 1 BY 1
               UNTIL I IS GREATER THAN 100.
           READ CARD-FILE RECORD AT END GO TO FINISH.
           EXAMINE CARD-COUNT REPLACING LEADING SPACES BY ZEROS.
           MOVE CARD-COUNT-N TO EXPRESSION-COUNT.
           PERFORM DO-EXPRESSION EXPRESSION-COUNT TIMES.
       FINISH.
           CLOSE CARD-FILE, PRINT-FILE.
           STOP RUN.
       SET-UP-SYMBOL.
           MOVE I TO HEAD (I).
           MOVE 1 TO TAIL (I).
       DO-EXPRESSION.
           READ CARD-FILE RECORD AT END GO TO FINISH.
           MOVE ZERO TO CARD-COL, D.
           PERFORM READ-NEXT THRU READ-EXIT.
           MOVE 1 TO ENV.
           MOVE ZERO TO D.
           PERFORM EVALUATE-X THRU EVALUATE-EXIT.
           MOVE SPACES TO PRINT-LINE.
           MOVE 1 TO PRINT-COL.
           MOVE ZERO TO D.
           MOVE RESULT TO X.
           PERFORM PRINT-X THRU PRINT-EXIT.
           WRITE PRINT-LINE.
      *    PUT A NEW CELL IN P.
       MAKE-CELL.
           ADD 1 TO CELLS-USED.
           MOVE CELLS-USED TO P.
           MOVE NEW-HEAD TO HEAD (P).
           MOVE NEW-REST TO TAIL (P).
      *
      *    READ AN EXPRESSION INTO X.
      *
       READ-NEXT.
           ADD 1 TO CARD-COL.
           MOVE CARD-CHAR (CARD-COL) TO ONE-CHAR.
           IF ONE-CHAR IS EQUAL TO SPACE GO TO READ-NEXT.
           IF ONE-CHAR IS EQUAL TO "(" GO TO OPEN-LIST.
           IF ONE-CHAR IS EQUAL TO ")" GO TO CLOSE-LIST.
           IF ONE-CHAR IS EQUAL TO "."
               MOVE 1 TO LIST-DOT (D)
               GO TO READ-NEXT.
           MOVE SPACES TO ATOM-NAME.
           MOVE ZERO TO ATOM-NUMBER, NUMBER-FLAG, C.
           PERFORM TAKE-CHARACTER UNTIL ONE-CHAR IS EQUAL TO SPACE
               OR ONE-CHAR IS EQUAL TO "("
               OR ONE-CHAR IS EQUAL TO ")".
           SUBTRACT 1 FROM CARD-COL.
           IF NUMBER-FLAG IS EQUAL TO 1 GO TO MAKE-NUMBER.
      *    A NEW SYMBOL STAYS AT THE END OF THE TABLE.
           ADD 1, SYMBOLS-USED GIVING I.
           MOVE ATOM-NAME TO SYMBOL-NAME (I).
           PERFORM LOOK-FURTHER VARYING X FROM 1 BY 1
               UNTIL SYMBOL-NAME (X) IS EQUAL TO ATOM-NAME.
           IF X IS EQUAL TO I MOVE I TO SYMBOLS-USED.
           GO TO ADD-X-TO-LIST.
       LOOK-FURTHER.
           EXIT.
       MAKE-NUMBER.
           IF ATOM-CHAR (1) IS EQUAL TO "-"
               MULTIPLY -1 BY ATOM-NUMBER.
           MOVE ATOM-NUMBER TO NEW-HEAD.
           MOVE ZERO TO NEW-REST.
           PERFORM MAKE-CELL.
           MOVE P TO X.
           GO TO ADD-X-TO-LIST.
       OPEN-LIST.
           MOVE 1 TO NEW-HEAD, NEW-REST.
           PERFORM MAKE-CELL.
           ADD 1 TO D.
           MOVE P TO LIST-START (D), LIST-END (D).
           MOVE ZERO TO LIST-DOT (D).
           GO TO READ-NEXT.
       CLOSE-LIST.
           MOVE LIST-START (D) TO P.
           MOVE TAIL (P) TO X.
           SUBTRACT 1 FROM D.
       ADD-X-TO-LIST.
           IF D IS EQUAL TO ZERO GO TO READ-EXIT.
           MOVE LIST-END (D) TO Q.
           IF LIST-DOT (D) IS EQUAL TO 1
               MOVE X TO TAIL (Q)
               GO TO READ-NEXT.
           MOVE X TO NEW-HEAD.
           MOVE 1 TO NEW-REST.
           PERFORM MAKE-CELL.
           MOVE P TO TAIL (Q), LIST-END (D).
           GO TO READ-NEXT.
       READ-EXIT.
           EXIT.
       TAKE-CHARACTER.
           ADD 1 TO C.
           MOVE ONE-CHAR TO ATOM-CHAR (C).
           IF ONE-CHAR IS NUMERIC
               MULTIPLY 10 BY ATOM-NUMBER
               ADD ONE-DIGIT TO ATOM-NUMBER
               MOVE 1 TO NUMBER-FLAG.
           ADD 1 TO CARD-COL.
           MOVE CARD-CHAR (CARD-COL) TO ONE-CHAR.
      *
      *    PRINT X.
      *
       PRINT-X.
           IF X IS GREATER THAN 100 AND TAIL (X) IS GREATER THAN ZERO
               MOVE "(" TO ONE-CHAR
               PERFORM PRINT-CHARACTER
               GO TO PRINT-HEAD.
           PERFORM PRINT-ATOM.
       PRINT-REST.
           IF D IS EQUAL TO ZERO GO TO PRINT-EXIT.
           MOVE LIST-START (D) TO X.
           SUBTRACT 1 FROM D.
           IF X IS EQUAL TO 1 GO TO PRINT-CLOSE.
           ADD 1 TO PRINT-COL.
           IF X IS GREATER THAN 100 AND TAIL (X) IS GREATER THAN ZERO
               GO TO PRINT-HEAD.
           MOVE "." TO ONE-CHAR.
           PERFORM PRINT-CHARACTER.
           ADD 1 TO PRINT-COL.
           PERFORM PRINT-ATOM.
       PRINT-CLOSE.
           MOVE ")" TO ONE-CHAR.
           PERFORM PRINT-CHARACTER.
           GO TO PRINT-REST.
       PRINT-HEAD.
           ADD 1 TO D.
           MOVE TAIL (X) TO LIST-START (D).
           MOVE HEAD (X) TO X.
           GO TO PRINT-X.
       PRINT-EXIT.
           EXIT.
       PRINT-CHARACTER.
           ADD 1 TO PRINT-COL.
           MOVE ONE-CHAR TO PRINT-CHAR (PRINT-COL).
       PRINT-ATOM.
           IF X IS GREATER THAN 100
               MOVE HEAD (X) TO NUMBER-OUT
               PERFORM PRINT-DIGIT VARYING I FROM 1 BY 1
                   UNTIL I IS GREATER THAN 8
           OTHERWISE MOVE SYMBOL-NAME (X) TO ATOM-NAME
               PERFORM PRINT-LETTER VARYING I FROM 1 BY 1
                   UNTIL ATOM-CHAR (I) IS EQUAL TO SPACE.
       PRINT-DIGIT.
           MOVE NUMBER-CHAR (I) TO ONE-CHAR.
           IF ONE-CHAR IS NOT EQUAL TO SPACE PERFORM PRINT-CHARACTER.
       PRINT-LETTER.
           MOVE ATOM-CHAR (I) TO ONE-CHAR.
           PERFORM PRINT-CHARACTER.
      *
      *    FIND THE VALUE OF X IN ENV AND LEAVE IT IN RESULT.
      *
       EVALUATE-X.
           IF X IS GREATER THAN 100 GO TO EVALUATE-FORM.
           MOVE ENV TO P.
       SEARCH-ENV.
           IF P IS EQUAL TO 1
               MOVE HEAD (X) TO RESULT
               GO TO USE-RESULT.
           MOVE HEAD (P) TO Q.
           IF HEAD (Q) IS EQUAL TO X
               MOVE TAIL (Q) TO RESULT
               GO TO USE-RESULT.
           MOVE TAIL (P) TO P.
           GO TO SEARCH-ENV.
       EVALUATE-FORM.
           MOVE X TO RESULT.
           IF TAIL (X) IS EQUAL TO ZERO GO TO USE-RESULT.
           MOVE HEAD (X) TO F.
           MOVE TAIL (X) TO P.
           GO TO EVALUATE-CALL, EVALUATE-CALL, EVALUATE-QUOTE,
               USE-RESULT, EVALUATE-DEFINE, EVALUATE-COND
               DEPENDING ON F.
       EVALUATE-CALL.
           MOVE 1 TO NEW-HEAD, NEW-REST.
           PERFORM MAKE-CELL.
           ADD 1 TO D.
           MOVE 3 TO NEXT-STEP (D).
           MOVE TAIL (X) TO SAVED (D).
           MOVE ENV TO SAVED-ENV (D).
           MOVE P TO VALUE-START (D), VALUE-END (D).
           MOVE F TO X.
           GO TO EVALUATE-X.
       EVALUATE-QUOTE.
           MOVE HEAD (P) TO RESULT.
           GO TO USE-RESULT.
       EVALUATE-DEFINE.
           ADD 1 TO D.
           MOVE 1 TO NEXT-STEP (D).
           MOVE HEAD (P) TO SAVED (D).
           MOVE TAIL (P) TO P.
           MOVE HEAD (P) TO X.
           GO TO EVALUATE-X.
       EVALUATE-COND.
           MOVE 1 TO RESULT.
           IF P IS EQUAL TO 1 GO TO USE-RESULT.
           ADD 1 TO D.
           MOVE 2 TO NEXT-STEP (D).
           MOVE P TO SAVED (D).
           MOVE ENV TO SAVED-ENV (D).
           MOVE HEAD (P) TO P.
           MOVE HEAD (P) TO X.
           GO TO EVALUATE-X.
       USE-RESULT.
           IF D IS EQUAL TO ZERO GO TO EVALUATE-EXIT.
           GO TO DEFINE-SYMBOL, TEST-CONDITION, ADD-ARGUMENT
               DEPENDING ON NEXT-STEP (D).
       DEFINE-SYMBOL.
           MOVE SAVED (D) TO P.
           MOVE RESULT TO HEAD (P).
           MOVE P TO RESULT.
           SUBTRACT 1 FROM D.
           GO TO USE-RESULT.
       TEST-CONDITION.
           MOVE SAVED (D) TO P.
           MOVE SAVED-ENV (D) TO ENV.
           SUBTRACT 1 FROM D.
           IF RESULT IS EQUAL TO 1
               MOVE TAIL (P) TO P
               GO TO EVALUATE-COND.
           MOVE HEAD (P) TO P.
           MOVE TAIL (P) TO P.
           MOVE HEAD (P) TO X.
           GO TO EVALUATE-X.
       ADD-ARGUMENT.
           MOVE RESULT TO NEW-HEAD.
           MOVE 1 TO NEW-REST.
           PERFORM MAKE-CELL.
           MOVE VALUE-END (D) TO Q.
           MOVE P TO TAIL (Q), VALUE-END (D).
           MOVE SAVED-ENV (D) TO ENV.
           MOVE SAVED (D) TO P.
           IF P IS GREATER THAN 1
               MOVE TAIL (P) TO SAVED (D)
               MOVE HEAD (P) TO X
               GO TO EVALUATE-X.
      *    ALL ARE EVALUATED. F IS THE FUNCTION, Q THE ARGUMENTS.
           MOVE VALUE-START (D) TO P.
           SUBTRACT 1 FROM D.
           MOVE TAIL (P) TO P.
           MOVE HEAD (P) TO F.
           MOVE TAIL (P) TO Q.
           IF F IS NOT GREATER THAN 100 GO TO APPLY-FUNCTION.
           MOVE TAIL (F) TO F.
           MOVE HEAD (F) TO Y.
       BIND-VARIABLE.
           IF Y IS EQUAL TO 1
               MOVE TAIL (F) TO F
               MOVE HEAD (F) TO X
               GO TO EVALUATE-X.
           MOVE HEAD (Y) TO NEW-HEAD.
           MOVE HEAD (Q) TO NEW-REST.
           PERFORM MAKE-CELL.
           MOVE P TO NEW-HEAD.
           MOVE ENV TO NEW-REST.
           PERFORM MAKE-CELL.
           MOVE P TO ENV.
           MOVE TAIL (Y) TO Y.
           MOVE TAIL (Q) TO Q.
           GO TO BIND-VARIABLE.
       APPLY-FUNCTION.
           MOVE HEAD (Q) TO X.
           MOVE TAIL (Q) TO Q.
           MOVE HEAD (Q) TO Y.
           MOVE 1 TO RESULT.
           MOVE ZERO TO NEW-REST.
           SUBTRACT 6 FROM F GIVING FUNCTION-NO.
           GO TO APPLY-CAR, APPLY-CDR, APPLY-CONS, APPLY-ATOM,
               APPLY-EQ, APPLY-PLUS, APPLY-DIFFERENCE, APPLY-TIMES,
               APPLY-LESSP DEPENDING ON FUNCTION-NO.
       APPLY-CAR.
           MOVE HEAD (X) TO RESULT.
           GO TO USE-RESULT.
       APPLY-CDR.
           MOVE TAIL (X) TO RESULT.
           GO TO USE-RESULT.
       APPLY-CONS.
           MOVE X TO NEW-HEAD.
           MOVE Y TO NEW-REST.
           GO TO RETURN-CELL.
       APPLY-ATOM.
           IF X IS NOT GREATER THAN 100 OR TAIL (X) IS EQUAL TO ZERO
               MOVE 2 TO RESULT.
           GO TO USE-RESULT.
       APPLY-EQ.
           IF X IS EQUAL TO Y
               OR (TAIL (X) IS EQUAL TO ZERO
               AND TAIL (Y) IS EQUAL TO ZERO
               AND HEAD (X) IS EQUAL TO HEAD (Y))
               MOVE 2 TO RESULT.
           GO TO USE-RESULT.
       APPLY-PLUS.
           ADD HEAD (X), HEAD (Y) GIVING NEW-HEAD.
           GO TO RETURN-CELL.
       APPLY-DIFFERENCE.
           SUBTRACT HEAD (Y) FROM HEAD (X) GIVING NEW-HEAD.
           GO TO RETURN-CELL.
       APPLY-TIMES.
           MULTIPLY HEAD (X) BY HEAD (Y) GIVING NEW-HEAD.
           GO TO RETURN-CELL.
       APPLY-LESSP.
           IF HEAD (X) IS LESS THAN HEAD (Y) MOVE 2 TO RESULT.
           GO TO USE-RESULT.
       RETURN-CELL.
           PERFORM MAKE-CELL.
           MOVE P TO RESULT.
           GO TO USE-RESULT.
       EVALUATE-EXIT.
           EXIT.
