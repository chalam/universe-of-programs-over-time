C     LINEAR EQUATIONS BY ELIMINATION WITH PIVOTING ON COLUMNS
      DIMENSION A(10,11),X(10)
      READ 100, N
      M=N+1
      READ 110, ((A(I,J),J=1,M),I=1,N)
      DO 60 K=1,N
      L=K
      DO 20 I=K,N
      IF (ABSF(A(I,K))-ABSF(A(L,K))) 20,20,10
   10 L=I
   20 CONTINUE
      IF (ABSF(A(L,K))-1.E-4) 90,30,30
   30 DO 40 J=K,M
      T=A(L,J)
      A(L,J)=A(K,J)
   40 A(K,J)=T
      IF (K-N) 50,65,65
   50 L=K+1
      DO 60 I=L,N
      F=A(I,K)/A(K,K)
      DO 60 J=K,M
   60 A(I,J)=A(I,J)-F*A(K,J)
C     BACK SUBSTITUTION
   65 DO 80 K=1,N
      I=N+1-K
      T=A(I,M)
      IF (I-N) 70,80,80
   70 L=I+1
      DO 75 J=L,N
   75 T=T-A(I,J)*X(J)
   80 X(I)=T/A(I,I)
      PRINT 200, (I,X(I),I=1,N)
      STOP
   90 PRINT 210
      STOP
  100 FORMAT (I6)
  110 FORMAT (F10.3)
  200 FORMAT (3H X I2,3H = F9.3)
  210 FORMAT (9H SINGULAR)
      END
