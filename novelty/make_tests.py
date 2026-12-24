"""Tests for the unfamiliar versions. Expected output comes from code written separately from the measured programs, or by hand."""
import os,random,sys
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/tests'; OLD=H+'/../spec/tests'
def t(name,i,o): open(f'{D}/{name}.in','w').write(i); open(f'{D}/{name}.out','w').write(o)
n6=lambda x:f'{x:6d}\n'; old=lambda n:open(f'{OLD}/{n}.in').read()
t('hello.1','','VOTLE, KRAMB\n')
for q,n in enumerate((30,1000,2),1):
    kept=[]
    for k in range(2,n+1):
        if not any((k-1)%s==0 and (k-1)//s>=2 for s in kept): kept.append(k)
    t(f'primes.{q}',n6(n),''.join(f'{k}\n' for k in kept))
for q in (1,2,3):
    s=old(f'sort.{q}'); v=list(map(int,s.split()))[1:]; o=[]
    for d in '0123456789': o+=sorted(x for x in v if str(x)[-1]==d)
    t(f'sort.{q}',s,''.join(f'{x}\n' for x in o))
    s=old(f'words.{q}'); c={}
    for l in s.split('\n')[1:]:
        w=l.split()
        while w: c[w[-1]]=c.get(w[-1],0)+len(w); w.pop()
    o=sorted(c); o.sort(key=c.get,reverse=True); t(f'words.{q}',s,''.join(f'{x} {c[x]}\n' for x in o))
sol=[]
def place(p):
    if len(p)==8: sol.append(p); return
    for c in range(1,9):
        if c not in p and all(p[-d]-c not in(d,-d) for d in(1,2,3) if d<=len(p)): place(p+[c])
place([]); t('queens.1','',' '.join(map(str,sol[0]))+f'\n{len(sol)} SOLUTIONS\n')
for q in range(1,6):
    s=old(f'payroll.{q}'); f=lambda c:f'{c//100}.{c%100:02d}'; o='';last=None;dt=gt=0
    for l in s.split('\n')[1:]:
        if not l.strip(): continue
        d,n,h,r=l.split(); g=sum(int(r)*3//2 if 31<=k<=40 else int(r) for k in range(1,int(h)+1))
        if last not in(None,d): o+=f'DEPT {last} TOTAL {f(dt)}\n'; dt=0
        last=d; dt+=g; gt+=g; o+=f'{d} {n} {h} {f(g)}\n'
    t(f'payroll.{q}',s,o+f'DEPT {last} TOTAL {f(dt)}\nGRAND TOTAL {f(gt)}\n')
def lin(q,A,X):
    b=[sum(a*x if j%2==0 else -a*x for j,(a,x) in enumerate(zip(r,X))) for r in A]
    t(f'linear.{q}',n6(len(A))+''.join(f'{v:10.3f}\n' for r,c in zip(A,b) for v in r+[c]),''.join(f'X {i} = {x:.3f}\n' for i,x in enumerate(X,1)))
random.seed(1961)
lin(1,[[2,1,-1],[-3,-1,2],[-2,1,2]],[2.0,3.0,-1.0]); t('linear.2',old('linear.2'),'SINGULAR\n'); lin(3,[[0,2],[4,0]],[-0.75,2.5])
lin(4,[[random.randint(-9,9)+(25 if i==(j+3)%10 else 0) for j in range(10)] for i in range(10)],[1.25,-2.5,3.75,0.125,-7.0,12.5,6.25,-0.875,4.5,10.0])
E_='ERROR'   # right-hand column worked out by hand, brackets showing the invented order
C=[('2 + 3 * 4',(2+3)*4),('2 * 3 + 4',2*(3+4)),('(2 * 3) + 4',10),('X = 7',None),('X * X - 1',7*(7-1)),('-X + 10',3),('Y',0),('7 / 2',3),('-7 / 2',-3),('1 / 0',E_),('1 / 3 - 3',E_),('2 + ',E_),('(1 + 2',E_),('3 4',E_),
 ('Z = X * X + 1 / 2',None),('Z',7*(7+1)//2),('X = 1 / 0',None),('X',7),('100 - 10 - 1',89),('64 / 4 / 2',8),('100 / 2 + 3 * 4 - 1',(100//(2+3))*(4-1)),('- (3 - 5) * -2',2*-2),('2 * (3 + 4) * 5 - 1',2*7*(5-1)),(')',E_),('5 = X',E_),('A B',E_),('((((1))))',1),
 ('Q=1',None),('Q+Q*Q+Q',4),('X =',E_),('+ 3 $ 4',E_),('10 - 4 / 1 + 1 - 5',(10-4)//(1+1-5)),('8 - 2 * 3 - 1 + 4 / 5',6*6//5)]
out=[E_ if a=='X = 1 / 0' else b for a,b in C]; t('calc.1',n6(len(C))+''.join(a+'\n' for a,_ in C),''.join(f'{b}\n' for b in out if b is not None))
L=[('(QUOTE (A B C))','(A B C)'),('42','42'),('(CONS 1 (CONS 2 3))','(1 2 . 3)'),('(EQ 3 4)','NIL'),('(EQ 5 5)','T'),('(LESSP 1 2)','T'),('((LAMBDA (X Y) (CONS Y X)) 1 2)','(2 . 1)'),
 ('(COND ((EQ 1 2) (QUOTE NO)) (T (QUOTE YES)))','NO'),('(COND ((EQ 1 1) (QUOTE A)) (NIL (QUOTE B)))','B'),('(COND (T 1) (T 2))','NIL'),('(COND (5 1) ((CDR (QUOTE (X))) 2) (NIL 3))','2'),
 ('(DEFINE N 5)','N'),('(PLUS N N)','10'),('(DEFINE FA (LAMBDA (N) (COND ((LESSP 1 N) 1) (NIL (TIMES N (FB N))))))','FA'),('(DEFINE FB (LAMBDA (N) (FA (DIFFERENCE N 1))))','FB'),('(FA 7)','5040'),('(FA N)','120'),
 ('(DEFINE REST CDR)','REST'),('(REST (QUOTE (1 (2 3) 4)))','((2 3) 4)'),('(DEFINE MAP (LAMBDA (F X) (COND (X NIL) (NIL (MAPA F X)))))','MAP'),('(MAP CAR NIL)','NIL'),
 ('(DEFINE MA (LAMBDA (F X) (COND ((ATOM X) (MB F X)) (NIL NIL))))','MA'),('(DEFINE MB (LAMBDA (F X) (CONS (F (CAR X)) (MA F (CDR X)))))','MB'),('(MA (LAMBDA (Z) (TIMES Z Z)) (QUOTE (1 2 3 4)))','(1 4 9 16)'),('(QUOTE (A (B . C) D))','(A (B . C) D)')]
L=[x for x in L if x[0] not in('(MAP CAR NIL)',) and 'DEFINE MAP' not in x[0]]
t('lisp.1',n6(len(L))+''.join(a+'\n' for a,_ in L),''.join(b+'\n' for _,b in L))
def edit(s,flip):
    b=[];was=None;o=[];it=iter(s.split('\n'))
    for l in it:
        if l=='Q': break
        c,a=l[:1],l[2:]; new=None; ok=False
        if c=='A':
            add=[]
            for x in it:
                if x=='.': break
                add.append(x)
            k=int(a)
            if 0<=k<=len(b): new=b[:]; new[k:k]=add; ok=True
        elif c in'DMP' and c:
            v=[int(x) for x in a.split()]; m,n=v[:2]
            if 1<=m<=n<=len(b):
                if c=='P': ok=True; o+=[f'{i} {b[i-1]}' for i in range(m,n+1)]
                elif c=='D': new=[x for i,x in enumerate(b,1) if not m<=i<=n]; ok=True
                elif 0<=v[2]<=len(b) and not m<=v[2]<n:
                    mv=b[m-1:n]; mv=mv[::-1] if flip else mv; new=[]
                    for i in range(len(b)+1):
                        if i and not m<=i<=n: new.append(b[i-1])
                        if i==v[2]: new+=mv
                    ok=True
        elif c=='S':
            k,x=a.split(' ',1); k=int(k); _,p,r,_=x.split('/')
            if 1<=k<=len(b) and p in b[k-1]: i=b[k-1].index(p); new=b[:]; new[k-1]=b[k-1][:i]+r+b[k-1][i+len(p):]; ok=True
        elif c=='F': ok=True; o+=[f'{i} {x}' for i,x in enumerate(b,1) if a[1:-1] in x]
        elif c=='U' and was is not None: b,was=was,b; ok=True
        if not ok: o.append('?')
        if new is not None: was,b=b,new
    return ''.join(x+'\n' for x in o)
norm=lambda s:[' '.join(l.split()) for l in s.split('\n') if l.strip()]
for q in range(1,7):
    s=old(f'editor.{q}'); assert norm(edit(s,0))==norm(open(f'{OLD}/editor.{q}.out').read()),q   # the checker itself agrees with the old tests
    t(f'editor.{q}',s,edit(s,1))
