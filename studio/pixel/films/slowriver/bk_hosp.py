"""small hospital on the river bank, evening light"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowriver')
from geo import *
import pickle
A_='/home/claude/px/vid/slowriver/a/'
WL=hx('3a2430 5e3c48 86585c ae7a70 d09c84 e8be9c f6d8b6 fdecd0 fff8e6 ffffff ffffff');TL=hx('061c24 0c3038 14484e 1e6264 2e7e7a 4a9a90 74b6a6 a2d0be ccE8d8 ecf8f0 ffffff'.lower());DK=hx('0a0c1e 14182e 202642 303858 444e70 5e6a8a 7e8aa6 a2aec2 c6d0dc e6ecf2 ffffff');GD=hx('4a2404 7a420a b06c14 dc9a28 f8c44c ffdc80 ffecb0 fff8dc ffffff ffffff ffffff');RD=hx('2c0610 520e1a 801a26 b02c34 d84a48 ee7060 fa9a82 fec4ae ffe4d8 ffffff ffffff')
P=[];a=lambda m,p,s,n:P.append((m,None,p,s,n))
a(BX(-1.5,1.5,-.9,1.0,-.9,0),WL,'wall','wall');a(BX(-1.62,1.62,1.0,1.10,-1.0,.08),TL,'x','roof');a(BX(-1.62,1.62,-1.0,-.9,-1.0,.7),DK,'x','step');a(BX(-1.51,1.51,.02,.09,-.9,.03),TL,'x','band')
gl=[];fr=[]
for y0 in(.20,):
    for x in(-1.22,-.84,.84,1.22):gl.append(BX(x-.15,x+.15,y0,y0+.58,.0,.012));fr+=[BX(x-.18,x+.18,y0-.04,y0,.0,.045),BX(x-.18,x+.18,y0+.58,y0+.62,.0,.03),BX(x-.012,x+.012,y0,y0+.58,.0,.03)]
for x in(-1.18,-.80,.80,1.18):gl.append(BX(x-.14,x+.14,-.62,-.14,.0,.012));fr+=[BX(x-.17,x+.17,-.66,-.62,.0,.045),BX(x-.012,x+.012,-.62,-.14,.0,.03)]
a(cat(*gl),GD,'flatc','win');a(cat(*fr),WL,'x','frame')
a(BX(-.46,.46,-.14,-.04,.0,.62),TL,'x','canopy');a(cat(cyl((-.40,-.9,.54),(-.40,-.14,.54),.035),cyl((.40,-.9,.54),(.40,-.14,.54),.035)),WL,'x','post')
a(BX(-.36,.36,-.9,-.16,.0,.02),GD,'flatc','door');a(cat(BX(-.38,-.34,-.9,-.16,0,.05),BX(.34,.38,-.9,-.16,0,.05),BX(-.018,.018,-.9,-.16,0,.05),BX(-.38,.38,-.20,-.16,0,.05)),DK,'x','dfr')
a(BX(-.64,.64,.24,.78,.0,.05),RD,'x','sign');a(BX(-.59,.59,.29,.73,.05,.06),WL,'x','sign2')
q='q' in sys.argv;cam=dict(R=nview(-13,8),c=np.array([0,.0,0]),ppm=92);d=render(P,cam,aon=6 if q else 18,aol=.5,edge=.05,pls=[((-3.2,2.6,3.2),4.6,.2),((0,-.35,1.0),1.3,.3)])
e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.2);L1=np.minimum(d['PL'][1]*1.5,1.2);v=.12+.62*d['v']+.24*L0;pl=d['pal'];im=np.zeros(d['im'].shape);bb=np.tile(B8,(66,38))[:520,:300]
for i,p in enumerate(pl):k=d['pid']==i;im[k]=p[np.clip((np.clip(v,0,.99)*len(p)+bb*.8).astype(int),0,len(p)-1)][k]
nm=np.array(d['names']+['']);n=nm[d['pid']];li=np.isin(n,['win','door']);b=im*(np.array([.62,.60,.80])+L0[...,None]*np.array([.42,.30,.10])+L1[...,None]*np.array([.62,.40,.10]));b[li]=(im*1.02)[li];b[e]=b[e]*.15+np.array([16,8,24]);o=dict(im=np.clip(b,0,255).astype(np.uint8),m=d['m'],door=n=='door',win=n=='win',pt={k:tuple(float(x) for x in proj(cam,np.array([w]))[0,:2]) for k,w in dict(sign=(0,.51,.06),door=(0,-.5,.02),base=(0,-1.,.7)).items()});pickle.dump(o,open(A_+'hosp.pkl','wb'));print(o['pt'],time.time()-0 if 0 else '')
c=o['im'].copy();c[~o['m']]=(240,170,120);cv2.imwrite('/home/claude/px/vid/slowriver/t/hosp.png',cv2.resize(c[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
