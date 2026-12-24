       IDENTIFICATION DIVISION.
       PROGRAM-ID. LISP.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  CARD-IN                 PIC X(72).
       01  COUNT-CARD.
           05  CARD-COUNT          PIC Z(5)9.
           05  FILLER              PIC X(66).
       FD  PRINT-FILE.
       01  PRINT-LINE              PIC X(120).
       WORKING-STORAGE SECTION.
       01  EXPRESSION-COUNT        PIC 9(6) BINARY.
      *    SYMBOLS 1 TO 15, IN THIS ORDER, ARE NIL, T, THE SPECIAL
      *    FORMS AND THE FUNCTIONS.
       01  FIRST-SYMBOLS.
           05  FILLER              PIC X(50) VALUE
               "NIL       T         QUOTE     LAMBDA    DEFINE    ".
           05  FILLER              PIC X(50) VALUE
               "COND      CAR       CDR       CONS      ATOM      ".
           05  FILLER              PIC X(50) VALUE
               "EQ        PLUS      DIFFERENCETIMES     LESSP     ".
           05  FILLER              PIC X(850) VALUE SPACES.
       01  SYMBOL-TABLE REDEFINES FIRST-SYMBOLS.
           05  SYMBOL-NAME         PIC X(10) OCCURS 100 TIMES
                                   INDEXED BY S.
       01  SYMBOLS-USED            PIC 9(4) BINARY VALUE 15.
      *    CELLS 1 TO 100 ARE THE SYMBOLS, HEAD BEING THE GLOBAL VALUE.
      *    THE REST ARE PAIRS, OR NUMBERS IF TAIL IS ZERO.
       01  CELLS-USED              PIC 9(4) BINARY VALUE 100.
       01  CELL-TABLE.
           05  CELL OCCURS 9000 TIMES.
               10  HEAD            PIC S9(7) BINARY.
               10  TAIL            PIC 9(4) BINARY.
       77  NIL                     PIC 9(4) BINARY VALUE 1.
       77  TRUE-SYMBOL             PIC 9(4) BINARY VALUE 2.
       01  CELL-NUMBERS.
           05  I                   PIC 9(4) BINARY.
           05  P                   PIC 9(4) BINARY.
           05  Q                   PIC 9(4) BINARY.
           05  X                   PIC 9(4) BINARY.
           05  Y                   PIC 9(4) BINARY.
           05  F                   PIC 9(4) BINARY.
           05  ENV                 PIC 9(4) BINARY.
           05  RESULT              PIC 9(4) BINARY.
       01  NEW-CELL.
           05  NEW-HEAD            PIC S9(7) BINARY.
           05  NEW-TAIL            PIC 9(4) BINARY.
       01  CARD-POS                PIC 9(4) BINARY.
       01  ATOM-START              PIC 9(4) BINARY.
       01  PRINT-POS               PIC 9(4) BINARY.
       01  ATOM-LENGTH             PIC 9(4) BINARY.
       01  ATOM-TEXT               PIC X(10).
       01  NUMBER-TEXT             PIC X(8) JUSTIFIED RIGHT.
       01  NUMBER-VALUE REDEFINES NUMBER-TEXT PIC 9(8).
       01  NUMBER-OUT              PIC -(7)9.
       01  LIST-DEPTH              PIC 9(4) BINARY.
       01  LIST-STACK.
           05  LIST-ENTRY OCCURS 100 TIMES.
               10  LIST-START      PIC 9(4) BINARY.
               10  LIST-END        PIC 9(4) BINARY.
               10  DOT-FLAG        PIC X.
                   88  DOT-SEEN    VALUE "Y".
       01  WORK-DEPTH              PIC 9(4) BINARY.
       01  WORK-STACK.
           05  WORK-ENTRY OCCURS 300 TIMES.
               10  NEXT-STEP       PIC X.
                   88  DEFINE-STEP VALUE "D".
                   88  COND-STEP   VALUE "C".
                   88  LIST-STEP   VALUE "L".
               10  SAVED           PIC 9(4) BINARY.
               10  SAVED-ENV       PIC 9(4) BINARY.
               10  VALUE-START     PIC 9(4) BINARY.
               10  VALUE-END       PIC 9(4) BINARY.
       01  EVALUATION-STATE        PIC X.
           88  EVALUATE-NEXT       VALUE "E".
           88  HAVE-RESULT         VALUE "R".
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           PERFORM VARYING I FROM 1 BY 1 UNTIL I > 100
               MOVE I TO HEAD(I)
               MOVE NIL TO TAIL(I)
           END-PERFORM
           READ CARD-FILE
           MOVE CARD-COUNT TO EXPRESSION-COUNT
           PERFORM EXPRESSION-COUNT TIMES
               READ CARD-FILE
               PERFORM READ-EXPRESSION
               MOVE NIL TO ENV
               PERFORM EVALUATE-X
               PERFORM PRINT-RESULT
           END-PERFORM
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
      *    STORE NEW-CELL AND PUT ITS NUMBER IN P.
       MAKE-CELL.
           ADD 1 TO CELLS-USED
           MOVE CELLS-USED TO P
           MOVE NEW-CELL TO CELL(P).
      *    READ THE EXPRESSION ON THE CARD INTO X.
       READ-EXPRESSION.
           MOVE 1 TO CARD-POS
           MOVE ZERO TO LIST-DEPTH
           PERFORM WITH TEST AFTER UNTIL LIST-DEPTH = ZERO
               PERFORM UNTIL CARD-IN(CARD-POS:1) NOT = SPACE
                   ADD 1 TO CARD-POS
               END-PERFORM
               EVALUATE CARD-IN(CARD-POS:1)
                   WHEN "("
                       ADD 1 TO CARD-POS LIST-DEPTH
                       MOVE NIL TO NEW-HEAD NEW-TAIL
                       PERFORM MAKE-CELL
                       MOVE P TO LIST-START(LIST-DEPTH)
                                 LIST-END(LIST-DEPTH)
                       MOVE "N" TO DOT-FLAG(LIST-DEPTH)
                   WHEN ")"
                       ADD 1 TO CARD-POS
                       MOVE LIST-START(LIST-DEPTH) TO P
                       MOVE TAIL(P) TO X
                       SUBTRACT 1 FROM LIST-DEPTH
                       PERFORM ADD-X-TO-LIST
                   WHEN "."
                       ADD 1 TO CARD-POS
                       SET DOT-SEEN(LIST-DEPTH) TO TRUE
                   WHEN OTHER
                       PERFORM READ-ATOM
                       PERFORM ADD-X-TO-LIST
               END-EVALUATE
           END-PERFORM.
       ADD-X-TO-LIST.
           IF LIST-DEPTH > ZERO
               MOVE LIST-END(LIST-DEPTH) TO Q
               IF DOT-SEEN(LIST-DEPTH)
                   MOVE X TO TAIL(Q)
               ELSE
                   MOVE X TO NEW-HEAD
                   MOVE NIL TO NEW-TAIL
                   PERFORM MAKE-CELL
                   MOVE P TO TAIL(Q) LIST-END(LIST-DEPTH)
               END-IF
           END-IF.
       READ-ATOM.
           MOVE CARD-POS TO ATOM-START
           UNSTRING CARD-IN DELIMITED BY SPACE OR "(" OR ")"
               INTO ATOM-TEXT COUNT IN ATOM-LENGTH
               WITH POINTER CARD-POS
           ADD ATOM-START ATOM-LENGTH GIVING CARD-POS
           IF ATOM-TEXT(ATOM-LENGTH:1) IS NUMERIC
               MOVE ATOM-TEXT(1:ATOM-LENGTH) TO NUMBER-TEXT
               INSPECT NUMBER-TEXT REPLACING ALL SPACE BY ZERO
                                             "-" BY ZERO
               MOVE NUMBER-VALUE TO NEW-HEAD
               IF ATOM-TEXT(1:1) = "-"
                   MULTIPLY -1 BY NEW-HEAD
               END-IF
               MOVE ZERO TO NEW-TAIL
               PERFORM MAKE-CELL
               MOVE P TO X
           ELSE
               SET S TO 1
               SEARCH SYMBOL-NAME
                   WHEN S > SYMBOLS-USED
                       ADD 1 TO SYMBOLS-USED
                       MOVE ATOM-TEXT TO SYMBOL-NAME(S)
                   WHEN SYMBOL-NAME(S) = ATOM-TEXT
                       CONTINUE
               END-SEARCH
               SET X TO S
           END-IF.
      *    PRINT RESULT. LIST-START HOLDS THE REST OF EACH OPEN LIST.
       PRINT-RESULT.
           MOVE SPACES TO PRINT-LINE
           MOVE 1 TO PRINT-POS
           MOVE ZERO TO LIST-DEPTH
           MOVE RESULT TO X
           IF X > 100 AND TAIL(X) > ZERO
               STRING "(" DELIMITED BY SIZE
                   INTO PRINT-LINE POINTER PRINT-POS
               PERFORM OPEN-LISTS
           ELSE
               PERFORM PRINT-ATOM
           END-IF
           PERFORM UNTIL LIST-DEPTH = ZERO
               MOVE LIST-START(LIST-DEPTH) TO X
               SUBTRACT 1 FROM LIST-DEPTH
               IF X > 100 AND TAIL(X) > ZERO
                   ADD 1 TO PRINT-POS
                   PERFORM OPEN-LISTS
               ELSE
                   IF X NOT = NIL
                       STRING " . " DELIMITED BY SIZE
                           INTO PRINT-LINE POINTER PRINT-POS
                       PERFORM PRINT-ATOM
                   END-IF
                   STRING ")" DELIMITED BY SIZE
                       INTO PRINT-LINE POINTER PRINT-POS
               END-IF
           END-PERFORM
           WRITE PRINT-LINE.
      *    PRINT THE FIRST ATOM IN THE HEAD OF X, OPENING LISTS.
       OPEN-LISTS.
           ADD 1 TO LIST-DEPTH
           MOVE TAIL(X) TO LIST-START(LIST-DEPTH)
           MOVE HEAD(X) TO X
           PERFORM UNTIL X NOT > 100 OR TAIL(X) = ZERO
               STRING "(" DELIMITED BY SIZE
                   INTO PRINT-LINE POINTER PRINT-POS
               ADD 1 TO LIST-DEPTH
               MOVE TAIL(X) TO LIST-START(LIST-DEPTH)
               MOVE HEAD(X) TO X
           END-PERFORM
           PERFORM PRINT-ATOM.
       PRINT-ATOM.
           IF X > 100
               MOVE HEAD(X) TO NUMBER-OUT
               MOVE 1 TO I
               INSPECT NUMBER-OUT TALLYING I FOR LEADING SPACES
               STRING NUMBER-OUT(I:) DELIMITED BY SIZE
                   INTO PRINT-LINE POINTER PRINT-POS
           ELSE
               STRING SYMBOL-NAME(X) DELIMITED BY SPACE
                   INTO PRINT-LINE POINTER PRINT-POS
           END-IF.
      *    FIND THE VALUE OF X IN ENV AND LEAVE IT IN RESULT. THE WORK
      *    STACK SAYS WHAT TO DO WITH RESULTS THAT ARE NOT YET FINAL.
       EVALUATE-X.
           MOVE ZERO TO WORK-DEPTH
           SET EVALUATE-NEXT TO TRUE
           PERFORM UNTIL HAVE-RESULT AND WORK-DEPTH = ZERO
               EVALUATE TRUE
                   WHEN HAVE-RESULT
                       PERFORM USE-RESULT
                   WHEN X > 100 AND TAIL(X) > ZERO
                       PERFORM EVALUATE-FORM
                   WHEN X > 100
                       MOVE X TO RESULT
                       SET HAVE-RESULT TO TRUE
                   WHEN OTHER
                       PERFORM LOOK-UP-SYMBOL
               END-EVALUATE
           END-PERFORM.
       LOOK-UP-SYMBOL.
           SET HAVE-RESULT TO TRUE
           MOVE HEAD(X) TO RESULT
           MOVE ENV TO P
           PERFORM UNTIL P = NIL
               MOVE HEAD(P) TO Q
               IF HEAD(Q) = X
                   MOVE TAIL(Q) TO RESULT
                   MOVE NIL TO P
               ELSE
                   MOVE TAIL(P) TO P
               END-IF
           END-PERFORM.
       EVALUATE-FORM.
           MOVE HEAD(X) TO F
           MOVE TAIL(X) TO P
           IF F > 100
               PERFORM START-LIST
           ELSE
               EVALUATE SYMBOL-NAME(F)
                   WHEN "QUOTE"
                       MOVE HEAD(P) TO RESULT
                       SET HAVE-RESULT TO TRUE
                   WHEN "LAMBDA"
                       MOVE X TO RESULT
                       SET HAVE-RESULT TO TRUE
                   WHEN "DEFINE"
                       ADD 1 TO WORK-DEPTH
                       SET DEFINE-STEP(WORK-DEPTH) TO TRUE
                       MOVE HEAD(P) TO SAVED(WORK-DEPTH)
                       MOVE TAIL(P) TO P
                       MOVE HEAD(P) TO X
                   WHEN "COND"
                       PERFORM START-COND
                   WHEN OTHER
                       PERFORM START-LIST
               END-EVALUATE
           END-IF.
      *    EVALUATE THE FUNCTION AND THE ARGUMENTS IN TURN.
       START-LIST.
           ADD 1 TO WORK-DEPTH
           SET LIST-STEP(WORK-DEPTH) TO TRUE
           MOVE P TO SAVED(WORK-DEPTH)
           MOVE ENV TO SAVED-ENV(WORK-DEPTH)
           MOVE NIL TO NEW-HEAD NEW-TAIL
           PERFORM MAKE-CELL
           MOVE P TO VALUE-START(WORK-DEPTH) VALUE-END(WORK-DEPTH)
           MOVE F TO X.
       USE-RESULT.
           EVALUATE TRUE
               WHEN DEFINE-STEP(WORK-DEPTH)
                   MOVE SAVED(WORK-DEPTH) TO P
                   MOVE RESULT TO HEAD(P)
                   MOVE P TO RESULT
                   SUBTRACT 1 FROM WORK-DEPTH
               WHEN COND-STEP(WORK-DEPTH)
                   MOVE SAVED(WORK-DEPTH) TO P
                   MOVE SAVED-ENV(WORK-DEPTH) TO ENV
                   SUBTRACT 1 FROM WORK-DEPTH
                   IF RESULT = NIL
                       MOVE TAIL(P) TO P
                       PERFORM START-COND
                   ELSE
                       MOVE HEAD(P) TO P
                       MOVE TAIL(P) TO P
                       MOVE HEAD(P) TO X
                       SET EVALUATE-NEXT TO TRUE
                   END-IF
               WHEN LIST-STEP(WORK-DEPTH)
                   PERFORM ADD-RESULT-TO-LIST
           END-EVALUATE.
       START-COND.
           IF P = NIL
               MOVE NIL TO RESULT
               SET HAVE-RESULT TO TRUE
           ELSE
               ADD 1 TO WORK-DEPTH
               SET COND-STEP(WORK-DEPTH) TO TRUE
               MOVE P TO SAVED(WORK-DEPTH)
               MOVE ENV TO SAVED-ENV(WORK-DEPTH)
               MOVE HEAD(P) TO P
               MOVE HEAD(P) TO X
               SET EVALUATE-NEXT TO TRUE
           END-IF.
       ADD-RESULT-TO-LIST.
           MOVE RESULT TO NEW-HEAD
           MOVE NIL TO NEW-TAIL
           PERFORM MAKE-CELL
           MOVE VALUE-END(WORK-DEPTH) TO Q
           MOVE P TO TAIL(Q) VALUE-END(WORK-DEPTH)
           MOVE SAVED-ENV(WORK-DEPTH) TO ENV
           MOVE SAVED(WORK-DEPTH) TO P
           IF P NOT = NIL
               MOVE TAIL(P) TO SAVED(WORK-DEPTH)
               MOVE HEAD(P) TO X
               SET EVALUATE-NEXT TO TRUE
           ELSE
               MOVE VALUE-START(WORK-DEPTH) TO P
               MOVE TAIL(P) TO P
               SUBTRACT 1 FROM WORK-DEPTH
               MOVE HEAD(P) TO F
               MOVE TAIL(P) TO Q
               IF F > 100
                   PERFORM APPLY-LAMBDA
               ELSE
                   PERFORM APPLY-BUILTIN
               END-IF
           END-IF.
       APPLY-LAMBDA.
           MOVE TAIL(F) TO F
           MOVE HEAD(F) TO Y
           PERFORM UNTIL Y = NIL
               MOVE HEAD(Y) TO NEW-HEAD
               MOVE HEAD(Q) TO NEW-TAIL
               PERFORM MAKE-CELL
               MOVE P TO NEW-HEAD
               MOVE ENV TO NEW-TAIL
               PERFORM MAKE-CELL
               MOVE P TO ENV
               MOVE TAIL(Y) TO Y
               MOVE TAIL(Q) TO Q
           END-PERFORM
           MOVE TAIL(F) TO F
           MOVE HEAD(F) TO X
           SET EVALUATE-NEXT TO TRUE.
       APPLY-BUILTIN.
           MOVE HEAD(Q) TO X
           MOVE TAIL(Q) TO Q
           MOVE HEAD(Q) TO Y
           MOVE NIL TO RESULT
           MOVE ZERO TO NEW-TAIL
           EVALUATE SYMBOL-NAME(F)
               WHEN "CAR"
                   MOVE HEAD(X) TO RESULT
               WHEN "CDR"
                   MOVE TAIL(X) TO RESULT
               WHEN "CONS"
                   MOVE X TO NEW-HEAD
                   MOVE Y TO NEW-TAIL
                   PERFORM RETURN-CELL
               WHEN "ATOM"
                   IF X NOT > 100 OR TAIL(X) = ZERO
                       MOVE TRUE-SYMBOL TO RESULT
                   END-IF
               WHEN "EQ"
                   IF X = Y OR (TAIL(X) = ZERO AND TAIL(Y) = ZERO
                           AND HEAD(X) = HEAD(Y))
                       MOVE TRUE-SYMBOL TO RESULT
                   END-IF
               WHEN "PLUS"
                   ADD HEAD(X) HEAD(Y) GIVING NEW-HEAD
                   PERFORM RETURN-CELL
               WHEN "DIFFERENCE"
                   SUBTRACT HEAD(Y) FROM HEAD(X) GIVING NEW-HEAD
                   PERFORM RETURN-CELL
               WHEN "TIMES"
                   MULTIPLY HEAD(X) BY HEAD(Y) GIVING NEW-HEAD
                   PERFORM RETURN-CELL
               WHEN "LESSP"
                   IF HEAD(X) < HEAD(Y)
                       MOVE TRUE-SYMBOL TO RESULT
                   END-IF
           END-EVALUATE.
       RETURN-CELL.
           PERFORM MAKE-CELL
           MOVE P TO RESULT.
