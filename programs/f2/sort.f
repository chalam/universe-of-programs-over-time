C     READ N INTEGERS, SORT ASCENDING BY EXCHANGES, PRINT
      DIMENSION K(100)
      READ 100, N
      READ 100, (K(I),I=1,N)
      IF (N-1) 45,45,15
   15 M=N-1
      DO 40 I=1,M
      L=I+1
      DO 40 J=L,N
      IF (K(I)-K(J)) 40,40,30
   30 KEEP=K(I)
      K(I)=K(J)
      K(J)=KEEP
   40 CONTINUE
   45 PRINT 200, (K(I),I=1,N)
      STOP
  100 FORMAT (I6)
  200 FORMAT (1H ,I6)
      END
