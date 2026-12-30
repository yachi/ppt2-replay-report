# [bb] digit templates for bB1SgHK_msk (2026-12-29), run in /tmp/claude-0/bb/w/ocr: cells cut from ten frames of the
# rescaled video (300, 1060, 1220, 1480, 1750, 2010, 2150, 2450, 2620, 2720 s -> c0..c9.png) whose scores were read by
# eye, averaged per digit and thresholded at 0.5 -> T.npy (10,23,16), labels '0'..'9'. reader.py reads all 20 back exactly.
import numpy as np
from PIL import Image
XS=[150,168,186,204,223,242,260,279]
LAB=[('00029687','00039369'),('00038434','00036912'),('00120731','00162520'),('00192771','00266884'),('00073425','00103149'),
     ('00079840','00128003'),('00094920','00115043'),('00040115','00043845'),('00136844','00175663'),('00081267','00111536')]
def cell(f,x): return (f[392:415,x-2:x+14].min(2)>190).astype(float)
acc={str(d):[] for d in range(10)}
for i,(a,b) in enumerate(LAB):
  f=np.asarray(Image.open(f'c{i}.png').convert('RGB'))
  for s,dx in ((a,0),(b,411)):
    for x,c in zip(XS,s): acc[c].append(cell(f,x+dx))
T=np.array([(np.mean(acc[str(d)],0)>0.5).astype(float) for d in range(10)])
print({k:len(v) for k,v in acc.items()})
np.save('T.npy',T)
