"""Hand-written inputs and expected outputs (expected values are NOT produced by any graded program)."""
import os, random
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tests')
def t(name,inp,out):
    open(f'{D}/{name}.in','w').write(inp); open(f'{D}/{name}.out','w').write(out)
n6=lambda x:f'{x:6d}\n'
t('hello.1','','HELLO, WORLD\n')
def pr(n): return [k for k in range(2,n+1) if all(k%d for d in range(2,k))]
for i,n in enumerate((30,1000,2),1): t(f'primes.{i}',n6(n),''.join(f'{p}\n' for p in pr(n)))
random.seed(1957)
cases=[[5,-3,99999,0,5,-99999,42],[7],[random.randint(-99999,99999) for _ in range(100)]]
for i,c in enumerate(cases,1): t(f'sort.{i}',n6(len(c))+''.join(map(n6,c)),''.join(f'{v}\n' for v in sorted(c)))
def emp(d,n,h,r): return f'{d:03d} {n:<10} {h:3d} {r:4d}\n'
def pay(es):
    s=n6(len(es))+''.join(emp(*e) for e in es); o='';last=None;dt=gt=0
    f=lambda c:f'{c//100}.{c%100:02d}'
    for d,n,h,r in es:
        if last is not None and d!=last: o+=f'DEPT {last:03d} TOTAL {f(dt)}\n'; dt=0
        g=h*r+max(0,h-40)*r//2; dt+=g; gt+=g; last=d; o+=f'{d:03d} {n} {h} {f(g)}\n'
    return s,o+f'DEPT {last:03d} TOTAL {f(dt)}\nGRAND TOTAL {f(gt)}\n'
a=[(101,'HOPPER',40,250),(101,'BACKUS',45,310),(101,'LOVELACE',0,400),(205,'MCCARTHY',52,276),(300,'KILBURN',38,198),(300,'WILLIAMS',41,202)]
t('payroll.1',*pay(a)); t('payroll.2',*pay([(107,'TURING',1,2)]))
t('payroll.3',*pay([(101+i//9,f'EMP{chr(65+i%26)}{chr(65+i//26)}',random.randint(0,99),2*random.randint(50,4999)) for i in range(40)]))
def wc(ls):
    c={}
    for w in ' '.join(ls).split(): c[w]=c.get(w,0)+1
    return n6(len(ls))+''.join(l+'\n' for l in ls),''.join(f'{w} {k}\n' for w,k in sorted(c.items(),key=lambda x:(-x[1],x[0])))
t('words.1',*wc(['THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG','THE DOG SLEEPS   AND THE FOX RUNS','  A FOX IS A FOX']))
t('words.2',*wc(['ABCDEFGHIJKL ABCDEF ABCDEFGHIJK ABCDEFG B A B']))
voc=[''.join(random.choice('ABCDEFGHIKLMNOPRSTUVWY') for _ in range(random.randint(1,12))) for _ in range(95)]
ls=[]
for _ in range(40):
    l=''
    while True:
        w=random.choice(voc)
        if len(l)+len(w)+1>72: break
        l=(l+' '+w).strip()
    ls.append(l)
t('words.3',*wc(ls))
t('queens.1','','1 5 8 6 3 7 2 4\n92 SOLUTIONS\n')
f10=lambda v:f'{v:10.3f}\n'
def lin(A): return n6(len(A))+''.join(f10(v) for r in A for v in r)
t('linear.1',lin([[2,1,-1,8],[-3,-1,2,-11],[-2,1,2,-3]]),'X 1 = 2.000\nX 2 = 3.000\nX 3 = -1.000\n')
t('linear.2',lin([[1,2,3],[2,4,7]]),'SINGULAR\n')
t('linear.3',lin([[0,2,5],[4,0,-3]]),'X 1 = -0.750\nX 2 = 2.500\n')
X=[1.25,-2.5,3.75,0.125,-7.0,12.5,6.25,-0.875,4.5,10.0]
A=[[(random.randint(-9,9)+(25 if i==(j+3)%10 else 0)) for j in range(10)] for i in range(10)]
t('linear.4',lin([r+[sum(a*x for a,x in zip(r,X))] for r in A]),''.join(f'X {i} = {x:.3f}\n' for i,x in enumerate(X,1)))
c=['2 + 3 * 4','(2 + 3) * 4','X = 7','X * X - 1','-X + 10','Y','7 / 2','-7 / 2','1 / 0','2 + ','(1 + 2','3 4','Z = X * (X + 1) / 2','Z','X = 1 / 0','X','100 - 10 - 1','64 / 4 / 2','- (3 - 5) * -2','2 * (3 + 4) * (5 - 1)',')','5 = X','A B','999 * 1000','((((1))))','Q=1','Q+Q','X =','+ 3 $ 4']
o=['14','20','48','3','0','3','-3','ERROR','ERROR','ERROR','ERROR','28','ERROR','7','89','8','-4','56','ERROR','ERROR','ERROR','999000','1','2','ERROR','ERROR']
t('calc.1',n6(len(c))+''.join(x+'\n' for x in c),''.join(x+'\n' for x in o))
L=[('(QUOTE (A B C))','(A B C)'),('42','42'),('-7','-7'),('NIL','NIL'),('T','T'),('(QUOTE ())','NIL'),('(CAR (QUOTE (A B)))','A'),('(CDR (QUOTE (A)))','NIL'),
('(CONS 1 2)','(1 . 2)'),('(CONS 1 (CONS 2 3))','(1 2 . 3)'),('(CONS (QUOTE A) (QUOTE (B C)))','(A B C)'),('(ATOM (QUOTE X))','T'),('(ATOM (QUOTE (X)))','NIL'),
('(EQ (QUOTE A) (QUOTE A))','T'),('(EQ 3 4)','NIL'),('(EQ 5 5)','T'),('(PLUS 2 (TIMES 3 4))','14'),('(DIFFERENCE 3 10)','-7'),('(LESSP 1 2)','T'),
('((LAMBDA (X Y) (CONS Y X)) 1 2)','(2 . 1)'),('(COND ((EQ 1 2) (QUOTE NO)) (T (QUOTE YES)))','YES'),
('(DEFINE FACT (LAMBDA (N) (COND ((EQ N 0) 1)','' )]
L=L[:-1]+[('(DEFINE N 5)','N'),('(PLUS N N)','10'),
('(DEFINE FACT (LAMBDA (N) (COND ((LESSP N 2) 1) (T (TIMES N (FACT (DIFFERENCE N 1)))))))','FACT')]
L[-1]=('(DEFINE FA (LAMBDA (N) (COND ((LESSP N 2) 1) (T (TIMES N (FB N))))))','FA')
L+=[('(DEFINE FB (LAMBDA (N) (FA (DIFFERENCE N 1))))','FB'),('(FA 7)','5040'),('(FA N)','120'),
('(DEFINE REST CDR)','REST'),('(REST (QUOTE (1 (2 3) 4)))','((2 3) 4)'),
('(DEFINE APP (LAMBDA (X Y) (COND ((EQ X NIL) Y) (T (APPA X Y)))))','APP'),
('(DEFINE APPA (LAMBDA (X Y) (CONS (CAR X) (APP (CDR X) Y))))','APPA'),
('(APP (QUOTE (A B)) (QUOTE (C (D) E)))','(A B C (D) E)'),
('(DEFINE MAP (LAMBDA (F X) (COND ((ATOM X) NIL) (T (MAPA F X)))))','MAP'),
('(DEFINE MAPA (LAMBDA (F X) (CONS (F (CAR X)) (MAP F (CDR X)))))','MAPA'),
('(MAP (LAMBDA (Z) (TIMES Z Z)) (QUOTE (1 2 3 4)))','(1 4 9 16)'),('(QUOTE (A (B . C) D))','(A (B . C) D)')]
assert all(len(a)<=72 for a,_ in L),[a for a,_ in L if len(a)>72]
t('lisp.1',n6(len(L))+''.join(a+'\n' for a,_ in L),''.join(b+'\n' for _,b in L))
t('editor.1','''A 0
THE QUICK BROWN FOX
JUMPED OVER
THE LAZY DOG
.
P 1 3
A 2
AND AROUND
.
P 1 4
S 1 /QUICK/SLOW/
P 1 1
S 1 /CAT/DOG/
D 2 3
P 1 2
U
P 1 4
U
P 1 2
P 1 3
Q
''','''1 THE QUICK BROWN FOX
2 JUMPED OVER
3 THE LAZY DOG
1 THE QUICK BROWN FOX
2 JUMPED OVER
3 AND AROUND
4 THE LAZY DOG
1 THE SLOW BROWN FOX
?
1 THE SLOW BROWN FOX
2 THE LAZY DOG
1 THE SLOW BROWN FOX
2 JUMPED OVER
3 AND AROUND
4 THE LAZY DOG
1 THE SLOW BROWN FOX
2 THE LAZY DOG
?
''')
t('editor.2','''U
P 1 1
A 1
LOST
.
A 0
ONE
TWO
THREE
FOUR
FIVE
.
M 1 2 5
P 1 5
M 4 5 0
P 1 5
M 2 3 1
P 1 5
M 2 4 3
M 2 4 9
M 2 4 4
U
P 2 3
F /E/
F /ZZZ/
F /TH/
D 0 1
D 3 2
D 5 6
S 3 /E/EEE/
S 1 /ONE//
S 1 /X/Y/
S 9 /X/Y/
P 1 5
X 1 2
D 1 5
P 1 1
A 0
S N
.
P 1 1
S 1 /N/A N/
P 1 1
U
U
P 1 1
Q
''','?\n?\n?\n'+'''1 THREE
2 FOUR
3 FIVE
4 ONE
5 TWO
1 ONE
2 TWO
3 THREE
4 FOUR
5 FIVE
1 ONE
2 TWO
3 THREE
4 FOUR
5 FIVE
?
?
2 TWO
3 THREE
1 ONE
3 THREE
5 FIVE
3 THREE
?
?
?
?
?
1
2 TWO
3 THREEEE
4 FOUR
5 FIVE
?
?
1 S N
1 S A N
1 S A N
''')

b=[f'LINE {chr(65+i%26)}{i}' for i in range(100)]
r=b[50:]+b[:50]; num=lambda l,k=1:''.join(f'{i} {x}\n' for i,x in enumerate(l,k))
t('editor.3','A 0\n'+''.join(x+'\n' for x in b)+'.\nM 1 50 100\nP 1 100\nD 2 99\nP 1 2\nU\nP 99 100\nQ\n',num(r)+num([r[0],r[99]])+num(r[98:],99))
