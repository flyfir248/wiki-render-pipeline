import sys, numpy as np
from PIL import Image
sys.path.insert(0,'/home/user/wbt')
def cells(path, out, n=24):
    img=Image.open(path).convert('RGB'); a=np.asarray(img,dtype=np.float32)
    y=0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]; g=np.zeros_like(y); g[:,1:]+=np.abs(np.diff(y,axis=1)); g[1:,:]+=np.abs(np.diff(y,axis=0))
    h,w=y.shape; c=max(8,w//n); o=a.copy()
    for i in range(h//c):
        for j in range(w//c):
            gy,yy=g[i*c:(i+1)*c,j*c:(j+1)*c],y[i*c:(i+1)*c,j*c:(j+1)*c]
            if (gy>12).mean()<0.035 and yy.std()<9: o[i*c:(i+1)*c,j*c:(j+1)*c]=o[i*c:(i+1)*c,j*c:(j+1)*c]*0.4+np.array([255,0,0])*0.6
    return Image.fromarray(o.astype('uint8')).resize((w//3,h//3))
ims=[cells(p,None) for p in sys.argv[2:]]
W=sum(i.width for i in ims); H=ims[0].height; s=Image.new('RGB',(W,H)); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width
s.save(sys.argv[1])
