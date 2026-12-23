import pickle,numpy as np,cv2
P='/home/claude/px/vid/'
ld=lambda f:pickle.load(open(P+f+'.pkl','rb'))
def bg(im,m):a=im[...,:3].copy();a[~m]=(16,40,90);return a
o=[]
a=ld('stucktraveller/a/anat')
for n in('wide','med','close'):
    im=np.zeros((520,300,3),np.uint8);im[:]=(16,40,90);x=a[n+'_b'];im[x['m']]=x['im'][x['m']];x=a[n][0];im[x['m']]=x['im'][x['m']];o.append(im)
c=ld('stucktraveller/a/cutw')['im'];o.append(bg(c,c[...,3]>0));s=ld('stucktraveller/a/sec');o.append(s['ok']);o.append(ld('stucktraveller/a/tun')[0])
import sys;
from glob import glob
for f in('fasthair/a/faceA','fasthair/a/faceB'):
    x=ld(f)[0];o.append(bg(x['im'],x['m']))
x=ld('twistedlamp/a/bust');print(type(x), x.keys() if isinstance(x,dict) else [type(i) for i in x])
x=pickle.load(open('/home/claude/px/assets/headm_f.pkl','rb'));q=bg(x['im'],x['m']);print(q.shape);o.append(cv2.resize(q,(300,520*1),interpolation=0))
o=[cv2.resize(i,(300,520),interpolation=0) for i in o]
cv2.imwrite(P+'bothnames/t/l1.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:]+[o[0]*0]*(10-len(o)),1)],0)[...,::-1])
