"""Compile and run programs/c on the real 1979 C compiler: V7 Unix on a simulated PDP-11/70."""
import subprocess,tarfile,io,os,struct,glob,shutil,json,sys,re
from run import R,T,S,PROGS,norm,tests
D=f'{S}/v7run'+(sys.argv[1].replace(',','_') if len(sys.argv)>1 else ''); os.makedirs(D,exist_ok=True)
ps=[p for p in (sys.argv[1].split(',') if len(sys.argv)>1 else PROGS) if os.path.exists(f'{R}/programs/c/{p}.c')]
b=io.BytesIO(); tf=tarfile.open(fileobj=b,mode='w',format=tarfile.USTAR_FORMAT)
def add(n,data):
    i=tarfile.TarInfo(n); i.size=len(data); i.mode=0o755; i.mtime=1; tf.addfile(i,io.BytesIO(data))
sc=''
for p in ps:
    add(f'{p}.c',open(f'{R}/programs/c/{p}.c','rb').read()); sc+=f'echo "@@ {p} cc"\ncc -o {p} {p}.c -lm 2>&1\n'
    for t in tests(p):
        k=t.split('.')[-2]; add(f'{p}{k}.i',open(t,'rb').read()); sc+=f'echo "@@ {p} {k}"\n./{p} <{p}{k}.i 2>&1\n'
    sc+=f'rm -f {p}\n'
add('go',(sc+'echo "@@ end"\n').encode()); tf.close(); d=b.getvalue()
with open(D+'/t.tap','wb') as f:
    for i in range(0,len(d),10240):
        r=d[i:i+10240].ljust(10240,b'\0'); f.write(struct.pack('<I',len(r))+r+struct.pack('<I',len(r)))
    f.write(bytes(8))
subprocess.run(['cp','--sparse=always',f'{S}/tc/v7a/rp06-0.disk',D+'/d'])
open(D+'/b.ini','w').write('set cpu 11/70\nset cpu 2M\nset rp0 rp06\natt rp0 d\natt tm0 t.tap\nboot rp0\n')
open(D+'/x.exp','w').write('''set timeout 60
log_user 1
spawn pdp11 b.ini
expect ":" ; send "boot\\r" ; expect ": " ; send "hp(0,0)unix\\r" ; expect "# " ; send "\\004"
expect "login:" ; send "root\\r" ; expect "Password:" ; send "root\\r" ; expect "# "
send "stty -echo nl0 cr0; mkdir /tmp/w; cd /tmp/w; echo RA\r" ; expect -re "RA.*# "
send "dd if=/dev/rmt0 of=x bs=10240; echo RC\r" ; expect -re "RC.*# "
send "tar xf x; echo RD\r" ; expect -re "RD.*# "
send "rm x; echo RE\r" ; expect -re "RE.*# "
log_file -noappend out.txt
send "sh go\\r" ; expect "@@ end"
log_file
send "\\005" ; expect "sim>" ; send "quit\\r" ; expect eof
''')
shutil.rmtree(D+'/out.txt',ignore_errors=True)
subprocess.run(['expect','x.exp'],cwd=D,timeout=400,stdout=open(D+'/log','w'))
cur=None;o={}
for l in open(D+'/out.txt',errors='replace').read().replace('\r','').split('\n'):
    m=re.search(r'@@ (\w+) ?(\w*)$',l)
    if m: cur=(m[1],m[2]); o[cur]=''
    elif cur: o[cur]+=l+'\n'
rf=f'{R}/results/results.json'; res=json.load(open(rf)) if os.path.exists(rf) else {}
for p in ps:
    bad=''
    if o.get((p,'cc'),'?').strip(): bad='cc: '+o.get((p,'cc'),'no output')[:600]
    for t in tests(p):
        g,w=norm(o.get((p,t.split('.')[-2]),'')),norm(open(t[:-2]+'out').read())
        if g!=w and not bad:
            k=next((i for i,(a,c) in enumerate(zip(g,w)) if a!=c),min(len(g),len(w))); bad=f'{os.path.basename(t)} line {k+1}: got {g[k:k+3]} want {w[k:k+2]}'
    res[f'c/{p}']=['FAIL',bad] if bad else ['PASS',f'{len(tests(p))} tests on V7 Unix']; print(p,*res[f'c/{p}'])
json.dump(res,open(rf,'w'),indent=1,sort_keys=True)
