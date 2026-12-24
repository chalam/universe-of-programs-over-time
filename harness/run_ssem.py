"""Interpreter for the 32-word Manchester Baby; checks the highest-factor program (answer appears in store line 27, negated logic aside)."""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def s32(v): v&=0xffffffff; return v-(1<<32) if v>>31 else v
def run(a,limit=10**7):
    M=[0]*32; P={}
    for l in open(R+'/programs/ssem/hfactor.snp'):
        if l[0]=='*' or not l.strip(): continue
        n,op,*x=l.split(); n=int(n); x=int(x[0]) if x else 0
        if op=='NUM': M[n]=x
        else: P[n]=(op,x)
    F=dict(JMP=0,JRP=1,LDN=2,STO=3,SUB=4,CMP=6,STP=7)
    for n,(o,x) in P.items(): M[n]=x|F[o]<<13
    M[23]=-a; M[24]=a-1; A=0; CI=0; k=0
    while k<limit:
        k+=1; CI=(CI+1)&31; w=M[CI]&0xffffffff; x=w&31; f=(w>>13)&7
        if f==0: CI=M[x]&31
        elif f==1: CI=(CI+M[x])&31
        elif f==2: A=s32(-M[x])
        elif f==3: M[x]=A
        elif f in(4,5): A=s32(A-M[x])
        elif f==6: CI=(CI+1)&31 if A<0 else CI
        else: return M,k
    return None,k
for a in (4,15,49,314,989,1024):
    M,k=run(a); want=max(d for d in range(1,a) if a%d==0)
    print(a,'store 27 =',M and M[27],'want',want,'OK' if M and abs(M[27])==want else 'FAIL',k,'instructions')
