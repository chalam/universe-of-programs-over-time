"""Build docs/index.html and docs/programs.js (served by GitHub Pages) from the results. Run after count.py, stats.py, robust.py and compare_chart.py."""
import json,os
from html import escape
from chart import svg,load,CSS,R,PROG
from run import EXT
D=load(); X=json.load(open(f'{R}/results/extra.json')); B=json.load(open(f'{R}/results/robust.json'))
K=sorted(D,key=lambda k:D[k]['year']); ORDER=['hello','primes','sort','payroll','editor']
RAN={ # what each column ran on, and how close that is to the original: 1 original software, 2 modern tool held to old features, 3 our own stand-in
'mc704':(2,'Simulated IBM 704. The octal is what our assembler made from the SAP version, not hand-coded.'),
'sap':(3,'Simulated IBM 704, assembled by an assembler written for this project.'),
'f2':(1,"IBM's own FORTRAN compiler on a simulated IBM 1401 (a few years later than 1958). The editor needs subroutines, so it ran only on modern gfortran in old mode."),
'cob60':(2,'GnuCOBOL. A checker rejects later features, and a few 1960 spellings are translated.'),
'lisp15':(3,'An interpreter written for this project. No original was available, so this is weak evidence.'),
'c':(1,'The original 1979 Unix C compiler on a simulated PDP-11.'),
'cob85':(2,'GnuCOBOL.'),'hs10':(2,'Hugs, with an adapter for the 1990 input and output system.'),
'f90':(2,'gfortran, restricted to the older standard.'),'py0':(1,'Real Python 0.9.1, built from its 1991 source.'),
'cl':(2,'SBCL, a current Common Lisp.'),'js1':(2,'Node with a simulated 1996 web form. A checker rejects later features.'),
'j10':(2,"A later Java compiler, checked against Sun's real Java 1.0.2 library."),'hs98':(2,'Hugs.'),
'py3':(2,'Current Python. A checker rejects syntax newer than 2008.'),'es6':(2,'Node. A checker rejects common features newer than 2015.'),
'j17':(2,'Java 21, limited to the features of Java 17.'),'claude':(1,'A fresh Claude with no tools, three tries per prompt. All 15 answers passed.')}
KIND={1:'Original software',2:'Modern tool or simulator',3:'Partly our own tools'}
f=lambda v:f'{v:.0f}' if v>=9.95 else f'{v:.1f}'.rstrip('0').rstrip('.')
srcs=[]
for k in K:
    for p in ORDER: srcs.append(dict(k=k,p=p,s=open(f'{R}/programs/{k}/{p}.{dict(EXT,claude="txt")[k]}').read().expandtabs(8).rstrip()))
for p in ORDER: srcs.append(dict(k='claudepy',p=p,s=open(f'{R}/results/claude/{p}.1.py').read().rstrip()))
os.makedirs(f'{R}/docs',exist_ok=True)
open(f'{R}/docs/programs.js','w').write('const PROGRAMS=[\n'+',\n'.join(json.dumps(x) for x in srcs).replace('</','<\\/')+'\n];\n')
info={k:dict(n=D[k]['name'],y=D[k]['year'],l=D[k]['lines'],t=D[k]['tokens'] if k!='mc704' else None,lg=f(D[k]['lines_gm4']),tg=f(D[k]['tokens_gm4']),r=RAN[k][1]) for k in K}
opts=''.join(f'<option value="{k}">{escape(D[k]["name"])}, {D[k]["year"]}</option>' for k in K)+'<option value="claudepy">Python that Claude wrote, 2026</option>'
rows=''.join(f'<tr><td class="name">{escape(D[k]["name"])}</td><td>{D[k]["year"]}</td>'+''.join(f'<td>{D[k]["lines"][p]}</td>' for p in ORDER)+f'<td><b>{f(D[k]["lines_gm4"])}</b></td><td>{"n/a" if k=="mc704" else f(D[k]["tokens_gm4"])}</td></tr>' for k in K)
rng=lambda k:f'{B[k]["lines_range"][0]:.1f} to {B[k]["lines_range"][1]:.1f}'
ran=''.join(f'<tr><td>{escape(D[k]["name"])}</td><td>{KIND[RAN[k][0]]}</td><td>{escape(RAN[k][1])}</td></tr>' for k in K)
bars=[('Your prompt',D['claude']['lines_gm4'],'me'),('Prompt plus hidden instructions',B['claude_with_system_prompt']['lines'],'me'),('Polished Python 3',D['py3']['lines_gm4'],''),('Python Claude wrote',X['claude_wrote']['lines_gm4'],'me'),('FORTRAN II, 1958',D['f2']['lines_gm4'],'')]
bh=''.join(f'<div class="b"><span>{n}</span><i class="{c}" style="width:{v/bars[-1][1]*100:.1f}%"></i><b>{f(v)}</b></div>' for n,v,c in bars)
r=lambda a,b,m='lines':D[a][m+'_gm4']/D[b][m+'_gm4']
btn=lambda g,v,t,on:f'<button data-g="{g}" data-v="{v}" aria-pressed="{str(on).lower()}">{t}</button>'
N=json.load(open(f'{R}/novelty/results/summary.json')); NP=sorted(N['pairs'].items(),key=lambda x:x[1]['python'][0])
import math
RULE=dict(hello='different text',primes='crosses out one past each multiple',sort='orders by last digit',words='adds the position on the line',queens='diagonals reach three squares',payroll='overtime only for hours 31 to 40',linear='alternately adds and subtracts',calc='+ and - before * and /',lisp='COND takes the first false test',editor='moved lines come out reversed')
NAME=dict(calc='Calculator',lisp='Lisp interpreter',editor='Text editor',linear='Linear equations',queens='Eight queens',words='Word count',payroll='Payroll report')
gx=lambda v:(math.log(v)-math.log(.8))/(math.log(3.7)-math.log(.8))*100
pairs=''.join(f'<div class="g"><span><b>{NAME.get(p,p.capitalize())}</b><small>{escape(RULE[p])}</small></span><i style="--one:{gx(1):.1f}%"><u style="left:{min(gx(v["prompt_growth"]),gx(v["python_growth"])):.1f}%;width:{abs(gx(v["prompt_growth"])-gx(v["python_growth"])):.1f}%"></u><s style="left:{gx(v["python_growth"]):.1f}%"></s><s class="me" style="left:{gx(v["prompt_growth"]):.1f}%"></s></i><em>{v["prompt_growth"]:.2f}x <span>vs {v["python_growth"]:.2f}x</span></em></div>' for p,v in NP)
# the comparison chart (run compare_chart.py first), with its classes renamed so that they don't meet the page's own
import re
CMP=re.sub(r'<style>.*?</style>','',open(f'{R}/charts/comparison.svg').read(),count=1); CMP=re.sub(r'<svg style="[^"]*"','<svg',CMP,count=1)
CMP=re.sub(r'class="([^"]*)"',lambda m:'class="'+' '.join('c-'+c for c in m[1].split())+'"',CMP)
VC=json.load(open(f'{R}/results/comparison.json'))['vs_c']; vs=lambda k,w,m='lines':VC[k][w][m]
H=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>How many lines does a program take?</title>
<meta name="claude:search" content="An experiment that counts the lines of code needed to write the same five programs in 17 language versions from 1955 machine code to Java 17, and as a prompt to Claude. Has an interactive chart of lines and tokens by year, every program's source code to read, a comparison with a larger published experiment, a follow-up test of familiar against unfamiliar programs, a suggested log of hours, how each was tested, and the critics' objections.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@400;600;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#111814);--ink:light-dark(#17211b,#e8efe9);--mute:light-dark(#56635b,#a3b1a8);--line:light-dark(#c9d3cc,#3a463f);--faint:light-dark(#97a59c,#75847a);--bar:light-dark(#e3f2e4,#1b2a20);--typ:light-dark(#1f5fd0,#6ea2f5);--me:light-dark(#e2521b,#f07a48);--on:light-dark(#fff,#111814)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "IBM Plex Sans",Arial,sans-serif;overflow-x:clip}}
main>*,header>*{{max-width:1240px;margin-inline:auto;padding-inline:clamp(16px,3vw,32px)}}
header{{padding:clamp(28px,5vw,52px) 0 20px}}
h1{{font-size:clamp(32px,5vw,52px);line-height:1.05;margin-block:0 14px;letter-spacing:-.015em}}
header p{{font-size:clamp(18px,2vw,21px);line-height:1.45}}header p{{max-width:1240px;margin-inline:auto}}header p span{{display:block;max-width:44em}}
h2{{font-size:clamp(25px,3vw,32px);line-height:1.12;margin:0 0 14px}}h3{{font-size:19px;margin:0 0 4px}}p{{margin:0 0 12px;max-width:42em}}
.ctl{{display:flex;flex-wrap:wrap;gap:8px 22px;margin-bottom:8px}}.ctl div{{display:flex;flex-wrap:wrap;gap:4px}}
button,select{{font:inherit;font-size:16px;min-height:44px;padding:0 14px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:3px;cursor:pointer}}
button[aria-pressed=true]{{background:var(--ink);color:var(--on);border-color:var(--ink)}}:focus-visible{{outline:3px solid var(--typ);outline-offset:2px}}
.scroll{{overflow-x:auto}}{CSS}.wrap svg{{min-width:860px}}.wrap svg[hidden]{{display:none}}.hit{{cursor:pointer;outline:none}}.hit.on,.hit:focus{{fill:var(--typ);fill-opacity:.12}}
#read{{min-height:5.2em;border-top:2px solid var(--ink);padding-top:10px;margin-top:4px}}#read p{{max-width:none;margin:0}}#read b{{font-size:19px}}
.key{{color:var(--mute);font-size:15px;max-width:47.6em}}
section{{padding-block:clamp(24px,3vw,36px)}}
.three{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:24px 40px}}.three strong{{display:block;font-size:44px;line-height:1.1}}.three p{{margin:4px 0 0}}
.b{{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr) 3em;gap:14px;align-items:center;margin:8px 0}}.b i{{height:24px;background:var(--typ);border-radius:0 4px 4px 0}}.b i.me{{background:var(--me)}}
.g{{display:grid;grid-template-columns:minmax(0,16em) minmax(0,1fr) 8.6em;gap:4px 18px;align-items:center;padding:7px 0;border-bottom:1px solid var(--line)}}.g small{{display:block;font-size:14px;line-height:1.35;color:var(--mute)}}.g>i{{position:relative;height:26px;background:linear-gradient(var(--faint),var(--faint)) var(--one) 0/2px 100% no-repeat}}
.g u{{position:absolute;top:12px;height:2px;background:var(--faint)}}.g s,.dot{{width:15px;height:15px;border-radius:50%;background:var(--typ);border:2px solid var(--bg)}}.g s{{position:absolute;top:5.5px;margin-left:-7.5px}}.g s.me,.dot.me{{background:var(--me)}}.dot{{display:inline-block;vertical-align:-2px;margin-right:4px}}.g em{{font-style:normal;font-weight:600;text-align:right;white-space:nowrap}}.g em span{{font-weight:400;color:var(--mute)}}
.four{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:18px 40px;margin:20px 0}}.four p{{margin:0}}
.c-chart{{display:block;width:100%;min-width:1040px;height:auto;font-family:"IBM Plex Sans",Arial,sans-serif;margin:14px 0 6px}}.c-band{{fill:var(--bar);opacity:.55}}.c-n,.c-k,.c-h{{fill:var(--ink);font-size:16px}}.c-b,.c-h{{font-weight:700}}.c-h{{font-size:18px}}.c-s{{fill:var(--mute);font-size:13px}}.c-i{{fill:var(--ink)}}.c-g{{stroke:var(--line)}}.c-one{{stroke:var(--mute);stroke-width:2}}
@media(min-width:1104px){{.swipe{{display:none}}}}.c-tr{{stroke-width:2;opacity:.75}}.c-ab{{stroke:var(--typ)}}.c-ao{{stroke:var(--me);stroke-dasharray:5 4}}.c-us{{fill:var(--typ);stroke:var(--bg);stroke-width:2}}.c-them{{fill:none;stroke:var(--me);stroke-width:3}}
.two{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:26px 56px}}
pre{{font:14px/1.5 "IBM Plex Mono",Menlo,monospace;margin:12px 0 0;max-height:560px;overflow:auto;padding:0;border:1px solid var(--line);background:repeating-linear-gradient(var(--bg) 0 42px,var(--bar) 42px 84px) local}}pre code{{display:block;padding:0 16px;width:max-content;min-width:100%;overflow-wrap:normal}}
table{{border-collapse:collapse;width:100%;font-size:16px}}th,td{{text-align:right;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}th:first-child,td:first-child,.stack td,.stack th{{text-align:left}}th{{font-weight:600;color:var(--mute)}}th:first-child,td:first-child{{padding-left:0}}th:last-child,td:last-child{{padding-right:0}}@media(min-width:900px){{.stack td:not(:last-child){{white-space:nowrap;padding-right:28px}}}}
a{{color:inherit;text-decoration-thickness:2px;text-underline-offset:3px}}ul{{margin:0;padding-left:1.1em}}li{{margin-bottom:10px;max-width:44em}}
@media(max-width:600px){{table{{font-size:14px}}.b{{grid-template-columns:minmax(0,1fr) 3em}}.b span{{grid-column:1/-1;margin-bottom:-12px}}.g{{grid-template-columns:minmax(0,1fr) auto}}.g>i{{grid-column:1/-1;grid-row:2}}.scroll .name{{position:sticky;inset-inline-start:0;width:34vw;background:var(--bg)}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{border:0;padding:2px 0}}.stack td:first-child{{font-weight:700}}}}
</style></head><body>
<header><h1>The biggest cut in code came first</h1>
<p><span>Claude wrote the same five programs in 17 language versions, from 1955 machine code to Java 17, and as prompts to itself. Assembly to FORTRAN made a typical program {r("sap","f2"):.1f} times shorter. The next fifty years, FORTRAN to Python, made it {r("f2","py3"):.1f} times shorter again. A prompt has less than half the lines of the Python, but it is a different kind of thing.</span></p>
<p style="font-size:18px;line-height:1.5;margin-top:14px"><span style="max-width:46em"><b>The original idea is Boris Cherny's.</b> He asked how much code a program takes and how that has changed, and published <a href="https://github.com/bcherny/universe-of-programs-over-time">his original experiment</a> and <a href="https://borischerny.com/ai/2026/12/21/software-singularity.html">an essay about it</a>. This separate project builds on his idea with its own versions of five programs. It follows seven languages from an early version to a later one, and tests whether unfamiliar programs need longer prompts. He isn't involved in it and hasn't endorsed it.</span></p></header>
<main>
<div><div class="ctl"><div role="group" aria-label="Measure">{btn("m","lines","Lines",1)}{btn("m","tokens","Tokens",0)}</div><div role="group" aria-label="Program">{btn("q","typ","Typical",1)}{"".join(btn("q",p,n,0) for p,n in PROG[::-1])}</div></div>
<div class="scroll wrap">{svg(D,"lines")}{svg(D,"tokens").replace("<svg ","<svg hidden ",1)}</div>
<p class="key">Each doubling is one band of the green-bar paper. Small dots are the five programs. The large dot is the one you selected, and "typical" is the geometric mean of the four larger programs. Blue arrows go from the older to the newer version of the same language. The orange arrow isn't about time: it shows a prompt of about {D['claude']['lines_gm4']:.0f} lines turning into about {X['claude_wrote']['lines_gm4']:.0f} lines of Python, which someone still has to run, check and maintain.</p>
<div id="read" aria-live="polite"><p>Point at a language or tap it to see its five numbers and how it was tested.</p></div></div>

<section><h2>What the numbers show</h2><div class="three">
<div><strong>{D["sap"]["lines_gm4"]:.0f} → {D["f2"]["lines_gm4"]:.0f}</strong><p>Lines for a typical program, 1956 assembly to 1958 FORTRAN. In tokens the drop is {r("sap","f2","tokens"):.1f} times, not {r("sap","f2"):.1f}, because each assembly line says very little.</p></div>
<div><strong>1958 ≈ 1979</strong><p>FORTRAN, LISP 1.5 and C all come out at 34 or 35 lines. Java 1.0 in 1996 is longer. After FORTRAN, length depends more on what a language was designed for than on its date.</p></div>
<div><strong>{D["js1"]["lines_gm4"]:.0f} → {D["es6"]["lines_gm4"]:.0f}</strong><p>JavaScript, 1996 to 2015: the largest leap between versions of one language. About a quarter of the 1996 lines are the web page around the script.</p></div>
<div><strong>{D["sap"]["lines"]["editor"]} → {D["claude"]["lines"]["editor"]}</strong><p>Lines for the text editor, from 1956 assembly to a prompt. COBOL needs {D["cob60"]["lines"]["editor"]}, C {D["c"]["lines"]["editor"]}, Java 17 {D["j17"]["lines"]["editor"]} and Python 3 {D["py3"]["lines"]["editor"]}.</p></div>
</div></section>

<section><h2>Is a prompt a program?</h2>
<p>It is what you type, so it is on the chart. But someone still has to run, check and maintain what comes back. Lines for a typical program:</p>
{bh}
<p style="margin-top:16px">In lines, the prompt is {r("claude","py3"):.2f} times the length of the polished Python. In tokens it is {r("claude","py3","tokens"):.2f} times, and in characters {r("claude","py3","chars"):.2f} times. Count the hidden instructions in full for every program and the token advantage nearly disappears: {B["claude_with_system_prompt"]["tokens"]:.0f} against {D["py3"]["tokens_gm4"]:.0f}.</p>
<p>Claude's own Python is {X["claude_wrote"]["lines_gm4"]/D["py3"]["lines_gm4"]:.1f} times as long as the polished version it is compared with. Style can move these numbers about as much as fifty years of language design.</p></section>

<section><h2>Read the programs</h2><div class="ctl"><label>Program <select id="vp">{"".join(f'<option value="{p}">{n}</option>' for p,n in PROG)}</select></label><label>Language <select id="vk">{opts}</select></label></div>
<pre tabindex="0"><code id="src"></code></pre></section>

<section><h2>Boris Cherny's original experiment took nearly the same path</h2>
<p>Cherny, who created Claude Code, ran <a href="https://github.com/bcherny/universe-of-programs-over-time">the original experiment</a> with 100 programs in 28 languages and as prompts. Here each project's languages are compared with that project's own C, from oldest to newest. Left means shorter.</p>
<p class="key swipe">Swipe the chart sideways to see it all.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Comparison chart, scrolls sideways on small screens">{CMP}</div>
<p class="key">Each point is the geometric mean over that project's own programs, on a log scale. An arrow means "next in time", by the version year used here, not that one language grew out of the other. The published project's own dates would put Haskell just before Python. The last orange arrow goes from its prompts as first written to their shortened versions.</p>
<div class="two" style="margin-top:20px"><p><b>Where they agree.</b> Size drops sharply from assembly to FORTRAN, then goes back and forth for decades, then drops again with prompts. Early Python takes about half the lines of C in both: {vs("Python (early)","ours"):.2f} times here and {vs("Python (early)","theirs"):.2f} times there.</p>
<p><b>Where they don't.</b> JavaScript isn't a like-for-like pair: this project uses the 1996 version with its web page, theirs the 1999 version without one. And their prompts fell from {vs("Prompt (theirs before shortening)","theirs"):.2f} to {vs("Prompt (theirs shortened)","theirs"):.2f} times C once they were cut to the shortest wording that still passed, so a prompt's length depends on how hard someone tries to shorten it.</p></div>
<p>Claude wrote the programs in both projects, so they could share the same habits. This page uses the published counts; those programs weren't rerun.</p></section>

<section><h2>A follow-up idea that failed its test</h2>
<p>The idea was that prompts are short because the programs are well known, so an unfamiliar program should need a longer one. To test it, ten programs were given an unfamiliar twin: one well-known rule swapped for an invented one, with little change to the code. Fresh Claudes that didn't know the purpose wrote the prompts.</p>
<p><b>The prompt grew more than the program in {N["total"]["prompt_grew_more"]} of 10 pairs. The pass mark, fixed beforehand, was 9.</b></p>
<p class="key" style="margin-top:18px;max-width:none"><span class="dot me"></span>Prompt growth &nbsp; <span class="dot"></span>Python growth. The upright line means no change in size. Smallest program at the top, with its invented rule underneath.</p>
{pairs}
<div class="two" style="margin-top:24px"><p><b>Where it held.</b> For primes, sort, eight queens and linear equations, the prompt grew more than the program, and every unfamiliar prompt was longer than every familiar one. The primes prompt went from {N["pairs"]["primes"]["prompt"][0]} characters to {N["pairs"]["primes"]["prompt"][1]}, while the code gained two. This group was noticed only afterwards, so it needs its own test.</p>
<p><b>Where it didn't.</b> Payroll, the calculator and the Lisp interpreter got shorter prompts. Theirs are mostly formats and special cases, which have to be spelled out either way. The writers were also told to leave nothing out, which discourages relying on shared knowledge.</p></div></section>

<section><h2>The more useful next step: log your own hours</h2>
<p>Record the hours you spend deciding, building, checking and waiting, because that tests the main claim of <a href="https://borischerny.com/ai/2026/12/21/software-singularity.html">Boris Cherny's essay on the software singularity</a> on real work. The essay says software is becoming faster to build than to plan. Five pieces of work are enough for a first look.</p>
<div class="four"><div><h3>Deciding</h3><p>Working out what to build and how you'll know it's right.</p></div><div><h3>Building</h3><p>From the first request to a version that runs.</p></div><div><h3>Checking</h3><p>Testing, reviewing and fixing what that turns up.</p></div><div><h3>Waiting</h3><p>For people, approvals or slow tools.</p></div></div>
<p>If building takes less time than deciding, the essay's claim holds for you. If checking takes longest, building faster won't help much until checking speeds up.</p></section>

<section><h2>What the critics said</h2><div class="two"><div><h3>Fixed after review</h3><ul>
<li><b>Bugs.</b> Three code reviewers found faults that the tests had missed in six languages, and weak spots in four more. One was dollars held in floating point, which would have lost a cent on a real IBM 704. They were fixed, and every version passed fresh random tests.</li>
<li><b>A trend line.</b> The first chart drew one line through every language, which suggested a steady decline. The statistician showed there isn't one, so lines now join only versions of the same language.</li>
<li><b>Wrong years.</b> Five languages moved to the year of the version actually used, such as LISP 1.5 to 1962 and C to 1979.</li>
<li><b>Later features.</b> The Python 3 and JavaScript ES6 programs used newer syntax. They were rewritten to fit 2008 and 2015.</li>
<li><b>Machine code tokens.</b> They were counted by a different rule from the rest, so they are gone.</li></ul></div>
<div><h3>Objections that still stand</h3><ul>
<li><b>One author.</b> A single AI wrote every program and every prompt, and AI reviewers checked them. Another author's numbers would differ.</li>
<li><b>Five small programs.</b> Nothing here uses files, databases, networks or several modules. Assembly is roughly {B["sap"]["lines_range"][0]:.0f} to {B["sap"]["lines_range"][1]:.0f} times Python, depending on which program you leave out.</li>
<li><b>Lines are not effort.</b> Nobody measured time, debugging, testing or upkeep.</li>
<li><b>Prompts got a second draft.</b> Three of the five were reworded. The first editor prompt failed all three tries because one rule was unclear.</li>
<li><b>Libraries count for a lot.</b> Python sorts in 3 lines because the library does it. A 1956 shop would also have borrowed its number conversion routines, which the assembly here spells out.</li>
<li><b>Missing languages.</b> APL would probably have been very short in the 1960s. Perl, BASIC and Smalltalk are missing too.</li>
<li><b>Not a full-screen editor.</b> It edits by typed commands, like the Unix editor ed, so that a 1956 machine could run it.</li></ul></div></div></section>

<section><h2>Every count</h2><div class="scroll"><table><thead><tr><th>Lines</th><th>Year</th><th>Hello</th><th>Primes</th><th>Sort</th><th>Payroll</th><th>Editor</th><th>Typical</th><th>Typical, tokens</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="key" style="margin-top:12px">Lines leave out blanks and comments. Prompts are wrapped at 72 columns. Machine code comes out shorter than assembly only because storage reservations aren't counted as words.</p></section>

<section><h2>How each one was tested</h2><p>Every program ran and passed the same tests: up to six per program, including random ones made after the code was finished. None had to be stepped through by hand alone, but not everything ran on original software.</p>
<table class="stack"><thead><tr><th>Language</th><th>Closeness</th><th>Ran on</th></tr></thead><tbody>{ran}</tbody></table></section>
<section><p>Claude wrote the programs, prompts, reviews and this page, building on <a href="https://github.com/bcherny/universe-of-programs-over-time">Boris Cherny's original experiment</a>. The code, tests and full report are <a href="https://github.com/chalam/universe-of-programs-over-time">on GitHub</a>.</p></section>
</main>
<script src="programs.js"></script>
<script>{{
const I={json.dumps(info)},$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],P={json.dumps({p:n for p,n in PROG[::-1]})};
let m='lines',q='typ';
const draw=()=>{{$$('.wrap svg').forEach((s,i)=>s.toggleAttribute('hidden',(i?'tokens':'lines')!==m));$$('.layer').forEach(g=>g.toggleAttribute('hidden',g.dataset.q!==q));$$('button[data-g]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===(b.dataset.g==='m'?m:q)))}};
$$('button[data-g]').forEach(b=>b.addEventListener('click',()=>{{b.dataset.g==='m'?m=b.dataset.v:q=b.dataset.v;draw()}}));
const show=e=>{{const k=e.currentTarget.dataset.k,d=I[k],v=m==='lines'?d.l:d.t;$$('.hit').forEach(h=>h.classList.toggle('on',h.dataset.k===k));
$('#read').innerHTML='<p><b>'+d.n+', '+d.y+'</b></p><p>'+(v?Object.keys(P).map(p=>P[p]+' '+v[p]).join(' · ')+' · Typical '+(m==='lines'?d.lg:d.tg)+' '+m:'Tokens are not comparable for machine code.')+'</p><p class="key">'+d.r+'</p>'}};
$$('.hit').forEach(h=>['pointerenter','focus','click'].forEach(t=>h.addEventListener(t,show)));
const src=()=>{{const x=PROGRAMS.find(x=>x.k===$('#vk').value&&x.p===$('#vp').value);$('#src').textContent=x?x.s:'';$('pre').scrollTo(0,0)}};
$('#vk').value='sap';$('#vp').value='editor';['#vk','#vp'].forEach(i=>$(i).addEventListener('change',src));src();draw();
}}</script></body></html>'''
open(f'{R}/docs/index.html','w').write(H); print(len(H),os.path.getsize(f'{R}/docs/programs.js'))
