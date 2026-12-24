       IDENTIFICATION DIVISION.
       PROGRAM-ID. PAYROLL.
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CARD-FILE ASSIGN TO CARDIN.
           SELECT PRINT-FILE ASSIGN TO PRINTOUT.
       DATA DIVISION.
       FILE SECTION.
       FD  CARD-FILE.
       01  COUNT-CARD.
           05  CARD-COUNT          PIC Z(5)9.
           05  FILLER              PIC X(66).
       01  EMPLOYEE-CARD.
           05  EMP-DEPT            PIC 9(3).
           05  FILLER              PIC X.
           05  EMP-NAME            PIC X(10).
           05  FILLER              PIC X.
           05  EMP-HOURS           PIC ZZ9.
           05  FILLER              PIC X.
           05  EMP-RATE            PIC ZZZ9.
           05  FILLER              PIC X(49).
       FD  PRINT-FILE.
       01  PRINT-LINE              PIC X(72).
       WORKING-STORAGE SECTION.
       01  EMPLOYEE-COUNT          PIC 9(6) BINARY.
       01  LAST-DEPT               PIC 9(3) VALUE ZERO.
       01  HOURS                   PIC 9(3) PACKED-DECIMAL.
       01  RATE                    PIC 9(4) PACKED-DECIMAL.
       01  GROSS                   PIC 9(6)V99 PACKED-DECIMAL.
       01  DEPT-TOTAL              PIC 9(6)V99 PACKED-DECIMAL
                                   VALUE ZERO.
       01  GRAND-TOTAL             PIC 9(6)V99 PACKED-DECIMAL
                                   VALUE ZERO.
       01  DETAIL-LINE.
           05  DTL-DEPT            PIC 9(3).
           05  FILLER              PIC X VALUE SPACE.
           05  DTL-NAME            PIC X(10).
           05  FILLER              PIC X VALUE SPACE.
           05  DTL-HOURS           PIC ZZ9.
           05  FILLER              PIC X VALUE SPACE.
           05  DTL-GROSS           PIC Z(6)9.99.
       01  DEPT-LINE.
           05  FILLER              PIC X(5) VALUE "DEPT ".
           05  TOT-DEPT            PIC 9(3).
           05  FILLER              PIC X(7) VALUE " TOTAL ".
           05  TOT-GROSS           PIC Z(6)9.99.
       01  GRAND-LINE.
           05  FILLER              PIC X(12) VALUE "GRAND TOTAL ".
           05  GRAND-GROSS         PIC Z(6)9.99.
       PROCEDURE DIVISION.
       MAIN-LOGIC.
           OPEN INPUT CARD-FILE OUTPUT PRINT-FILE
           READ CARD-FILE
           MOVE CARD-COUNT TO EMPLOYEE-COUNT
           PERFORM PROCESS-EMPLOYEE EMPLOYEE-COUNT TIMES
           PERFORM FINISH-DEPT
           MOVE GRAND-TOTAL TO GRAND-GROSS
           WRITE PRINT-LINE FROM GRAND-LINE
           CLOSE CARD-FILE PRINT-FILE
           STOP RUN.
       PROCESS-EMPLOYEE.
           READ CARD-FILE
           IF EMP-DEPT NOT = LAST-DEPT AND LAST-DEPT NOT = ZERO
               PERFORM FINISH-DEPT
           END-IF
           MOVE EMP-DEPT TO LAST-DEPT
           MOVE EMP-HOURS TO HOURS
           MOVE EMP-RATE TO RATE
           COMPUTE GROSS = HOURS * RATE / 100
           IF HOURS > 40
               COMPUTE GROSS = GROSS + (HOURS - 40) * RATE / 200
           END-IF
           ADD GROSS TO DEPT-TOTAL GRAND-TOTAL
           MOVE EMP-DEPT TO DTL-DEPT
           MOVE EMP-NAME TO DTL-NAME
           MOVE HOURS TO DTL-HOURS
           MOVE GROSS TO DTL-GROSS
           WRITE PRINT-LINE FROM DETAIL-LINE.
       FINISH-DEPT.
           MOVE LAST-DEPT TO TOT-DEPT
           MOVE DEPT-TOTAL TO TOT-GROSS
           WRITE PRINT-LINE FROM DEPT-LINE
           MOVE ZERO TO DEPT-TOTAL.
