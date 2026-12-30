# board lit-cell count around every PERFECT CLEAR banner onset (flags.json), min over t+0.2..t+1.6 s at 10 fps
import json, subprocess, numpy as np, sys, re
sys.path.insert(0,'/tmp/claude-0/bb/w/chain/bb/seg'); import track as T
from multiprocessing import Pool
V='/tmp/claude-0/bb/video/bB1SgHK_msk.mp4'
F=[f for f in json.load(open('/tmp/claude-0/bb/out/flags.json')) if f['field_or_issue']=='PC banner onset']
C={k:T.coords(v) for k,v in T.X0.items()}
def lit(f):
  t=f['t_s']; p=f['player']
  b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-1.0:.2f}','-i',V,'-t','3.0','-vf','fps=10','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  n=len(b)//(854*480*3); a=np.frombuffer(b,np.uint8)[:n*854*480*3].reshape(n,480,854,3).astype(np.int16)
  xs,ys=C[p]; out=[]
  for fr in a:
    g=np.array([[fr[y-2:y+3,x-2:x+3].mean() for x in xs] for y in ys]); out.append(int((g>90).sum()))
  return out
with Pool(4) as P: R=P.map(lit,F)
res=[]
for f,r in zip(F,R):
  acc='PC = clear' in f['detail']
  res.append(dict(id=f['id'],p=f['player'],t=f['t_s'],acc=acc,len=float(re.search(r'onset, ([\d.]+) s',f['detail']).group(1)),before=min(r[:8]),after=min(r[11:27]),series=r))
json.dump(res,open('/tmp/claude-0/bb/corr/pclit.json','w'))
for x in res: print(x['id'],x['p'],x['t'],'ACC' if x['acc'] else 'rej',x['len'],x['before'],x['after'])
