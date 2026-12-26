import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from rend import *
import re
P='/home/claude/px/vid/leakyroof/'
HRED,HCRM,HBLK,HSTR=1,2,3,4;OUTC=(14,14,26)
PAL={HRED:hx('4a5876 7488a4 a2b6ca c8d8e4 e4eef4 f8fcfe ffffff ffffff'),HCRM:hx('0a2058 143a92 2060cc 3e8cee 7cbcfc c4e4ff'),HBLK:hx('0a0c18 161a2c 262c44 3c4460 5a6480 8a94ac'),HSTR:hx('0a0a14 1a1a2c 303048 50506c 7c7c98')}
s=open('/home/claude/px/vid/lostmessage/set_.py').read();a=s.index("def helmet(");b=s.index("def hall(");src=s[a:b];src=re.sub(r"    # straps\n.*?(?=def shadeH)","",src,flags=re.S);exec(src)
CRK=[(-.02,1.25),(.10,.95),(.02,.72),(.17,.50),(.10,.26),(.24,.05),(.16,-.16),(.30,-.34)];CR2=[(.17,.50),(.36,.62),(.46,.86)];CR3=[(.24,.05),(.48,.0),(.62,-.10)]
def dl(x,z,p):
    d=np.full(x.shape,9.)
    for (a,b),(c,e) in zip(p,p[1:]):
        u=np.clip(((x-a)*(c-a)+(z-b)*(e-b))/((c-a)**2+(e-b)**2),0,1);d=np.minimum(d,np.hypot(x-a-u*(c-a),z-b-u*(e-b)))
    return d
o={}
for n,(R,sc,sz,crk) in dict(big=(rot(38,30,-6),84,(270,220),1),pre=(rot(38,30,-6),84,(270,220),0),sm=(rot(60,16,0),34,(120,90),1)).items():
    S=Scene();helmet(S,R);w,h=sz;q=S.cast(R=np.eye(3),c=(0,-.25,0),w=w,h=h,aon=22,aol=.6*sc,scale=sc);p=np.where(q['part']<0,255,q['part']);v=light(q['N'],q['ao'],None,.2,.2,.56);shadeH(q,sc,p,v)
    x,z=q['A'][...,0],q['A'][...,2];im0=p==HRED
    if crk:
        d=np.minimum(dl(x,z,CRK),np.minimum(dl(x,z,CR2)+.008,dl(x,z,CR3)+.008));top=(q['part']==HRED)
        k=top&(d<.034);p[k]=HBLK;v[k]=.05;k=top&(d>=.034)&(d<.058);p[k]=HRED;v[k]=.95
    im=color(p,np.clip(v,0,.99),PAL);m=q['m'];e=edges(q['P'],m,.10*sc)&(p==HRED);im[e]=(60,72,100);ol=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[ol]=OUTC;o[n]=dict(im=im,m=m|ol)
pickle.dump(o,open(P+'a/helm.pkl','wb'))
c=np.full((220,660,3),(210,200,180),np.uint8);x=0
for n in o:
    d=o[n];h,w=d['m'].shape;t=c[:h,x:x+w];t[d['m']]=d['im'][d['m']];x+=w
cv2.imwrite(P+'t/helm.png',cv2.resize(c[...,::-1],None,fx=2,fy=2,interpolation=0))
