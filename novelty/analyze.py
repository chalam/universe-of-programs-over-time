"""Size comparison defined in PLAN.md. Writes results/summary.json."""
import json,os,sys,math,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../harness')
from run import PROGS
from count import strip
size=lambda f:sum(len(''.join(l.split())) for l in strip('py3',open(f).read()))
R=json.load(open(H+'/results/runs.json')); gm=lambda v:math.exp(sum(map(math.log,v))/len(v)); out={}
for p in PROGS:
    a,b=R[p+'.familiar'],R[p+'.unfamiliar']
    s=lambda e:next(t['size'] for t in e['tried'] if t['prompt']==e['prompt'])
    w=lambda v,e:st.median(size(f"{H}/results/{p}.{v}.prompt{e['prompt']}.answer{g}.py") for g in(1,2,3))
    A,B=size(f'{H}/../programs/py3/{p}.py'),size(f'{H}/programs/{p}.py'); C,D=w('familiar',a),w('unfamiliar',b)
    out[p]=dict(python=[A,B],prompt=[s(a),s(b)],claude_python=[C,D],three_prompts=[sorted(a['sizes']),sorted(b['sizes'])],python_growth=round(B/A,3),prompt_growth=round(s(b)/s(a),3),claude_growth=round(D/C,3),
      prompt_grew_more=s(b)/s(a)>B/A,grew_more_than_claudes=s(b)/s(a)>D/C,every_unfamiliar_prompt_longer=min(b['sizes'])>max(a['sizes']))
tot=dict(prompt_grew_more=sum(v['prompt_grew_more'] for v in out.values()),grew_more_than_claudes=sum(v['grew_more_than_claudes'] for v in out.values()),
  typical_prompt_growth=round(gm([v['prompt_growth'] for v in out.values()]),3),typical_python_growth=round(gm([v['python_growth'] for v in out.values()]),3),typical_claude_growth=round(gm([v['claude_growth'] for v in out.values()]),3),
  same_program_spread=round(gm([max(x)/min(x) for v in out.values() for x in v['three_prompts']]),2))
json.dump(dict(pairs=out,total=tot),open(H+'/results/summary.json','w'),indent=1)
for p,v in out.items(): print(f"{p:8} py {v['python']} x{v['python_growth']:.2f} | prompt {v['prompt']} x{v['prompt_growth']:.2f} {'YES' if v['prompt_grew_more'] else 'no '} | claude {v['claude_python']} x{v['claude_growth']:.2f} {'YES' if v['grew_more_than_claudes'] else 'no'} | all three {v['three_prompts']} {v['every_unfamiliar_prompt_longer']}")
print(tot)
