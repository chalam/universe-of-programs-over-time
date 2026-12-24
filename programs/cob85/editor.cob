       IDENTIFICATION DIVISION.
       PROGRAM-ID. EDITOR.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  CARD-IN.
           05  COMMAND-LETTER      PIC X.
               88  QUIT            VALUE "Q".
           05  FILLER              PIC X.
           05  COMMAND-TEXT        PIC X(70).
       FD  PRINT-FILE.
       01  PRINT-LINE.
           05  NUMBER-OUT          PIC ZZ9.
           05  FILLER              PIC X.
           05  TEXT-OUT            PIC X(72).
       WORKING-STORAGE SECTION.
      *    BUFFER 1 IS THE TEXT, BUFFER 2 THE TEXT BEFORE THE LAST
      *    CHANGE, BUFFER 3 THE NEW TEXT WHILE IT IS BEING BUILT.
       01  BUFFERS.
           05  BUFFER OCCURS 3 TIMES.
               10  LAST-LINE       PIC S9(4) BINARY.
               10  LINE-TEXT       PIC X(72) OCCURS 100 TIMES.
       01  UNDO-FLAG               PIC X VALUE "N".
           88  CAN-UNDO            VALUE "Y".
       01  ERROR-FLAG              PIC X.
           88  IN-ERROR            VALUE "Y".
           88  NO-ERROR            VALUE "N".
       01  ARGUMENTS.
           05  ARGUMENT OCCURS 3 TIMES.
               10  ARG-TEXT        PIC X(4) JUSTIFIED RIGHT.
               10  ARG-NUMBER REDEFINES ARG-TEXT PIC 9(4).
       01  WORK-NUMBERS.
           05  M                   PIC S9(4) BINARY.
           05  N                   PIC S9(4) BINARY.
           05  K                   PIC S9(4) BINARY.
           05  I                   PIC S9(4) BINARY.
           05  J                   PIC S9(4) BINARY.
           05  COPY-FROM           PIC S9(4) BINARY.
           05  COPY-TO             PIC S9(4) BINARY.
           05  OLD-LENGTH          PIC S9(4) BINARY.
           05  NEW-LENGTH          PIC S9(4) BINARY.
           05  FOUND-AT            PIC S9(4) BINARY.
           05  AFTER-OLD           PIC S9(4) BINARY.
       01  NUMBER-PART             PIC X(70).
       01  OLD-TEXT                PIC X(70).
       01  NEW-TEXT                PIC X(70).
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           MOVE ZERO TO LAST-LINE(1) LAST-LINE(2)
           READ CARD-FILE
           PERFORM UNTIL QUIT
               SET NO-ERROR TO TRUE
               PERFORM READ-ARGUMENTS
               PERFORM EXECUTE-COMMAND
               IF IN-ERROR
                   MOVE "?" TO PRINT-LINE
                   WRITE PRINT-LINE
               END-IF
               READ CARD-FILE
           END-PERFORM
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
       READ-ARGUMENTS.
           MOVE SPACES TO NUMBER-PART OLD-TEXT NEW-TEXT
           MOVE ZERO TO OLD-LENGTH NEW-LENGTH
           UNSTRING COMMAND-TEXT DELIMITED BY "/"
               INTO NUMBER-PART
                    OLD-TEXT COUNT IN OLD-LENGTH
                    NEW-TEXT COUNT IN NEW-LENGTH
           END-UNSTRING
           MOVE SPACES TO ARGUMENTS
           UNSTRING NUMBER-PART DELIMITED BY ALL SPACE
               INTO ARG-TEXT(1) ARG-TEXT(2) ARG-TEXT(3)
           END-UNSTRING
           INSPECT ARGUMENTS REPLACING ALL SPACE BY ZERO
           IF ARGUMENTS IS NUMERIC
               MOVE ARG-NUMBER(1) TO M
               MOVE ARG-NUMBER(2) TO N
               MOVE ARG-NUMBER(3) TO K
           END-IF.
       EXECUTE-COMMAND.
           EVALUATE COMMAND-LETTER
               WHEN "A" PERFORM APPEND-LINES
               WHEN "D" PERFORM DELETE-LINES
               WHEN "M" PERFORM MOVE-LINES
               WHEN "S" PERFORM SUBSTITUTE-TEXT
               WHEN "P" PERFORM PRINT-LINES
               WHEN "F" PERFORM FIND-TEXT
               WHEN "U" PERFORM UNDO-CHANGE
               WHEN OTHER SET IN-ERROR TO TRUE
           END-EVALUATE.
       APPEND-LINES.
           IF M > LAST-LINE(1)
               SET IN-ERROR TO TRUE
               MOVE ZERO TO M
           END-IF
           MOVE 1 TO COPY-FROM
           MOVE M TO COPY-TO
           PERFORM START-COPY
           READ CARD-FILE
           PERFORM UNTIL CARD-IN = "."
               IF NO-ERROR
                   ADD 1 TO LAST-LINE(3)
                   MOVE LAST-LINE(3) TO J
                   MOVE CARD-IN TO LINE-TEXT(3, J)
               END-IF
               READ CARD-FILE
           END-PERFORM
           IF NO-ERROR
               ADD 1 M GIVING COPY-FROM
               PERFORM FINISH-COPY
           END-IF.
       DELETE-LINES.
           PERFORM CHECK-RANGE
           IF NO-ERROR
               PERFORM COPY-BEFORE-M
               ADD 1 N GIVING COPY-FROM
               PERFORM FINISH-COPY
           END-IF.
       MOVE-LINES.
           PERFORM CHECK-RANGE
           IF K > LAST-LINE(1) OR (K NOT < M AND K < N)
               SET IN-ERROR TO TRUE
           END-IF
           EVALUATE TRUE
               WHEN IN-ERROR
                   CONTINUE
               WHEN K < M
                   MOVE 1 TO COPY-FROM
                   MOVE K TO COPY-TO
                   PERFORM START-COPY
                   PERFORM COPY-M-TO-N
                   ADD 1 K GIVING COPY-FROM
                   SUBTRACT 1 FROM M GIVING COPY-TO
                   PERFORM COPY-LINES
                   ADD 1 N GIVING COPY-FROM
                   PERFORM FINISH-COPY
               WHEN OTHER
                   PERFORM COPY-BEFORE-M
                   ADD 1 N GIVING COPY-FROM
                   MOVE K TO COPY-TO
                   PERFORM COPY-LINES
                   PERFORM COPY-M-TO-N
                   ADD 1 K GIVING COPY-FROM
                   PERFORM FINISH-COPY
           END-EVALUATE.
       SUBSTITUTE-TEXT.
           MOVE M TO N
           PERFORM CHECK-RANGE
           IF NO-ERROR
               MOVE M TO I
               PERFORM SEARCH-LINE
               IF FOUND-AT = ZERO
                   SET IN-ERROR TO TRUE
               ELSE
                   PERFORM REPLACE-TEXT
               END-IF
           END-IF.
       REPLACE-TEXT.
           PERFORM COPY-BEFORE-M
           ADD 1 TO LAST-LINE(3)
           ADD FOUND-AT OLD-LENGTH GIVING AFTER-OLD
           MOVE SPACES TO LINE-TEXT(3, M)
           MOVE 1 TO K
           IF FOUND-AT > 1
               STRING LINE-TEXT(1, M)(1:FOUND-AT - 1)
                   DELIMITED BY SIZE INTO LINE-TEXT(3, M) POINTER K
           END-IF
           IF NEW-LENGTH > ZERO
               STRING NEW-TEXT(1:NEW-LENGTH)
                   DELIMITED BY SIZE INTO LINE-TEXT(3, M) POINTER K
           END-IF
           IF AFTER-OLD NOT > 72
               STRING LINE-TEXT(1, M)(AFTER-OLD:)
                   DELIMITED BY SIZE INTO LINE-TEXT(3, M) POINTER K
           END-IF
           ADD 1 M GIVING COPY-FROM
           PERFORM FINISH-COPY.
       PRINT-LINES.
           PERFORM CHECK-RANGE
           IF NO-ERROR
               PERFORM PRINT-ONE-LINE VARYING I FROM M BY 1 UNTIL I > N
           END-IF.
       PRINT-ONE-LINE.
           MOVE SPACES TO PRINT-LINE
           MOVE I TO NUMBER-OUT
           MOVE LINE-TEXT(1, I) TO TEXT-OUT
           WRITE PRINT-LINE.
       FIND-TEXT.
           PERFORM VARYING I FROM 1 BY 1 UNTIL I > LAST-LINE(1)
               PERFORM SEARCH-LINE
               IF FOUND-AT > ZERO
                   PERFORM PRINT-ONE-LINE
               END-IF
           END-PERFORM.
       UNDO-CHANGE.
           IF CAN-UNDO
               MOVE BUFFER(2) TO BUFFER(3)
               PERFORM ADOPT-NEW-TEXT
           ELSE
               SET IN-ERROR TO TRUE
           END-IF.
       CHECK-RANGE.
           IF M < 1 OR M > N OR N > LAST-LINE(1)
               SET IN-ERROR TO TRUE
           END-IF.
       SEARCH-LINE.
           MOVE ZERO TO FOUND-AT
           INSPECT LINE-TEXT(1, I) TALLYING FOUND-AT
               FOR CHARACTERS BEFORE INITIAL OLD-TEXT(1:OLD-LENGTH)
           IF FOUND-AT = 72
               MOVE ZERO TO FOUND-AT
           ELSE
               ADD 1 TO FOUND-AT
           END-IF.
       COPY-BEFORE-M.
           MOVE 1 TO COPY-FROM
           SUBTRACT 1 FROM M GIVING COPY-TO
           PERFORM START-COPY.
       COPY-M-TO-N.
           MOVE M TO COPY-FROM
           MOVE N TO COPY-TO
           PERFORM COPY-LINES.
       START-COPY.
           MOVE ZERO TO LAST-LINE(3)
           PERFORM COPY-LINES.
       COPY-LINES.
           PERFORM VARYING I FROM COPY-FROM BY 1 UNTIL I > COPY-TO
               ADD 1 TO LAST-LINE(3)
               MOVE LAST-LINE(3) TO J
               MOVE LINE-TEXT(1, I) TO LINE-TEXT(3, J)
           END-PERFORM.
       FINISH-COPY.
           MOVE LAST-LINE(1) TO COPY-TO
           PERFORM COPY-LINES
           PERFORM ADOPT-NEW-TEXT.
       ADOPT-NEW-TEXT.
           MOVE BUFFER(1) TO BUFFER(2)
           MOVE BUFFER(3) TO BUFFER(1)
           SET CAN-UNDO TO TRUE.
