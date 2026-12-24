"""Tests made after all programs and prompts were finished, to check nothing was tuned to the first tests.
The seed is fixed. Expected output comes from the model below, written separately from all the programs."""
import random,os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tests'); r=random.Random(1957)
def pay(n,odd):
    es=[]; depts=sorted(r.sample(range(100,999),max(1,n//3)))
    for d in depts:
        for _ in range(r.randint(1,5)): es.append((d,''.join(r.choice('ABCDEFGHIJKLMNOPRSTUVWXYZ') for _ in range(r.randint(2,10))),r.choice([0,1,39,40,41,r.randint(0,99)]),2*r.randint(0,4999)))
    if odd: es.append((999,'BIGMONEY',999,9998))
    out=[]; m=lambda c:f'{c//100}.{c%100:02d}'; g=0
    for d in dict.fromkeys(e[0] for e in es):
        t=0
        for _,nm,h,c in [e for e in es if e[0]==d]:
            x=h*c+max(0,h-40)*c//2; t+=x; out.append(f'{d} {nm} {h} {m(x)}')
        out.append(f'DEPT {d} TOTAL {m(t)}'); g+=t
    out.append(f'GRAND TOTAL {m(g)}')
    return ['%6d'%len(es)]+['%3d %-10s %3d %4d'%(d,nm,h,c) for d,nm,h,c in es],out
W='THE CAT SAT ON A MAT AND THE DOG RAN TO AN OLD OAK TREE, 12 + 30 = 42.'.split()
def edit(n):
    cmds=[]; out=[]; L=[]; prev=None
    line=lambda: ' '.join(r.choice(W) for _ in range(r.randint(1,9)))[:60].strip()
    def num(lo=0): return r.choice([r.randint(lo,max(lo,len(L))),r.randint(lo,max(lo,len(L))),r.randint(lo,max(lo,len(L))),len(L)+1,0,1001])
    def show(i): out.append(f'{i} {L[i-1]}')
    for _ in range(n):
        c=r.choice('AAADMMSSSPPFFUUUX') if L else 'A'; new=None; bad=False
        if c=='A':
            k=num() if L else 0; txt=[line() for _ in range(r.randint(0,4) if L else 6)]; cmds+=[f'A {k}']+txt+['.']
            bad=k>len(L) or len(L)+len(txt)>90; new=L[:k]+txt+L[k:]
        elif c in 'DP':
            a,b=num(),num(); a,b=(min(a,b),max(a,b)) if r.random()<.8 else (a,b); cmds.append(f'{c} {a} {b}'); bad=not 1<=a<=b<=len(L)
            if c=='P' and not bad: [show(i) for i in range(a,b+1)]
            new=L[:a-1]+L[b:] if c=='D' else None
        elif c=='M':
            a=r.randint(1,len(L)); b=min(len(L)+r.choice([0,0,0,1]),a+r.randint(0,3)); k=num(); cmds.append(f'M {a} {b} {k}')
            bad=not(1<=a<=b<=len(L) and 0<=k<=len(L) and not a<=k<b); blk=L[a-1:b]
            new=[] 
            if not bad:
                keep=[(i,x) for i,x in enumerate(L,1) if not a<=i<=b]; new=(blk if k==0 else [])
                for i,x in enumerate(L,1):
                    if not a<=i<=b: new=new+[x]
                    if i==k and k>0: new=new+blk
        elif c=='S':
            i=num(1); src=L[(i if 1<=i<=len(L) else 1)-1] or 'CAT'; a=r.randrange(len(src)); old=src[a:a+r.randint(1,6)].rstrip() or r.choice(['CAT','ZEBRA'])
            if r.random()<.15: old='ZEBRA'
            nw=r.choice(['','X','BIRD','LONGER TEXT']); cmds.append(f'S {i} /{old}/{nw}/'); bad=not 1<=i<=len(L) or old not in L[i-1]
            if not bad:
                p=L[i-1].index(old); t=L[i-1][:p]+nw+L[i-1][p+len(old):]
                if not t.strip() or len(t)>70: cmds.pop(); continue
                new=L[:i-1]+[t]+L[i:]
        elif c=='F':
            t=r.choice(['CAT','A','THE','OAK TREE','E, 1','ZEBRA','42.']); cmds.append(f'F /{t}/'); [show(i) for i in range(1,len(L)+1) if t in L[i-1]]
        elif c=='U':
            cmds.append('U'); bad=prev is None; new=prev
        else: cmds.append(r.choice(['X 1','Z 1 2'])); bad=True
        if bad: out.append('?')
        elif new is not None or c=='U': prev,L=L,new
    if L: cmds.append(f'P 1 {len(L)}'); [show(i) for i in range(1,len(L)+1)]
    return cmds+['Q'],out
def put(p,i,x):
    for e,l in zip(('in','out'),x): open(f'{T}/{p}.{i}.{e}','w').write('\n'.join(l)+'\n')
put('payroll',4,pay(12,False)); put('payroll',5,pay(6,True))
put('editor',4,edit(40)); put('editor',5,edit(60)); put('editor',6,edit(60))
