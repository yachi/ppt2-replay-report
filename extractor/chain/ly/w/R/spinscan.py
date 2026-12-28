import subprocess, numpy as np, json
from PIL import Image
V='/tmp/claude-0/ly/video/Lyd4qt5_60s.mp4'; Y0,H=306,46; FPS=5
T=np.asarray(Image.open('/tmp/claude-0/ly/w/chain/ly/w/R/fr/b2.png').convert('RGB'),np.float32)[322:336,482:511]
tt=T-T.mean(); tn=np.sqrt((tt*tt).sum())
p=subprocess.Popen(['ffmpeg','-v','error','-i',V,'-vf',f'fps={FPS},crop=854:{H}:0:{Y0}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[];i=0
while True:
  b=p.stdout.read(854*H*3)
  if len(b)<854*H*3: break
  a=np.frombuffer(b,np.uint8).reshape(H,854,3).astype(np.float32)
  row=[]
  for off in (-412,0):
    best=-1
    for dy in range(-3,4):
      for dx in range(-6,7):
        y=322+dy-Y0; x=482+off+dx
        w=a[y:y+14,x:x+29]; ww=w-w.mean(); s=(ww*tt).sum()/(np.sqrt((ww*ww).sum())*tn+1e-6)
        best=max(best,s)
    row.append(round(float(best),3))
  out.append(row); i+=1
json.dump(out,open('/tmp/claude-0/ly/scr/spin.json','w'))
print(len(out))
