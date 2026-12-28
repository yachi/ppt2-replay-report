import subprocess, numpy as np, json
V='/tmp/claude-0/ly/video/Lyd4qt5_60s.mp4'; Y0,H=306,46; FPS=5
S=json.load(open('/tmp/claude-0/ly/scr/spin.json'))
p=subprocess.Popen(['ffmpeg','-v','error','-i',V,'-vf',f'fps={FPS},crop=854:{H}:0:{Y0}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
C=[];I=[];i=0
while True:
  b=p.stdout.read(854*H*3)
  if len(b)<854*H*3: break
  if i<len(S):
    for side,off in ((0,-412),(1,0)):
      if S[i][side]>0.7:
        a=np.frombuffer(b,np.uint8).reshape(H,854,3)
        C.append(a[315-Y0:345-Y0, 455+off:500+off].copy()); I.append((i,side))
  i+=1
np.savez('/tmp/claude-0/ly/scr/mini.npz',C=np.stack(C),I=np.array(I))
print(len(C))
