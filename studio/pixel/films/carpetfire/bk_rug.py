"""a sitting room at night; a big rug, and something glowing underneath it. world coordinates kept so the ember ring is painted live"""
from rr import *
import time;t0=time.time()
AA='/home/claude/px/vid/carpetfire/a/';TT='/home/claude/px/vid/carpetfire/t/'
RX,RZ=.98,.74
RP=dict(rug=hx('041a1e 08282e 0e3a40 165056 22686c 328284 4a9c9a 6eb6b0 9accc4 c8e4dc f0f8f4'),cream=hx('4a3420 6e5232 947448 b89660 d2b47e e4cc9c f0deb8 f8ecd2 fdf6e6 ffffff ffffff'),brick=hx('30080c 521014 7a1c1e a02e2a c04838 d8684e ea8c6c f4b092 fbd2bc ffece0 ffffff'),wood=hx('140808 26100c 3c1c12 542a1a 6e3c24 885030 a26840 b98456 cea274 e2c29a f4e2c6'),wall=hx('0e0a24 181236 241c4c 322864 42367c 564894 6c5eaa 867abe a49cd2 c6c0e4 e8e6f6'),sofa=hx('260a1a 401228 5e1e3a 7e2c4e 9c4064 b65a7e ca7a98 dc9cb2 ebbfce f6dfe6 ffffff'),leg=hx('1a0e08 341e10 52321a 704826 8e6236 aa7e4c c29a68 d6b68a e8d2b0 f6ead6 ffffff'))
def f(u,v):x=lp(-RX,RX,u);z=lp(-RZ,RZ,v);return (x,.012+.004*math.sin(x*9+z*5)+.003*math.sin(z*14)+.018*max(0,(x-.6)/.26)**2*max(0,(z-.2)/.42)**2*4,z)
def parts():
    P=[(cat(*[BX(-3,3,-.05,0,z,z+.118) for z in np.arange(-1.6,3.2,.122)]),None,RP['wood'],'wood2','floor'),(BX(-3,3,-.08,-.02,-1.7,3.4),None,P2['dark'],'x','gap'),(BX(-3,3,0,2.4,-1.68,-1.6),None,RP['wall'],'wall','wall'),(BX(-3,3,0,.12,-1.6,-1.57),None,RP['cream'],'x','skirt')]
    m=grid(f,260,190);P.append((m,None,RP['rug'],'x','rug'));fr=[]
    for s in(-1,1):
        for z in np.linspace(-RZ+.01,RZ-.01,74):y=f(1 if s>0 else 0,(z+RZ)/(2*RZ))[1];fr.append(cyl((s*RX,y,z),(s*(RX+.075+.012*math.sin(z*90)),.006,z+.008*math.sin(z*200)),.0062,6))
    P.append((cat(*fr),None,RP['cream'],'x','fringe'))
    z=-1.05;P.append((cat(rbox(-.98,.98,.16,.42,z-.36,z+.34,.07,5),rbox(-1.02,1.02,.40,.86,z-.46,z-.24,.09,5),rbox(-1.16,-.94,.16,.62,z-.42,z+.34,.08,5),rbox(.94,1.16,.16,.62,z-.42,z+.34,.08,5)),None,RP['sofa'],'cloth','sofa'));P.append((cat(rbox(-.92,-.01,.40,.54,z-.24,z+.36,.05,5),rbox(.01,.92,.40,.54,z-.24,z+.36,.05,5)),None,RP['sofa'],'cloth','cush'));P.append((cat(*[cyl((sx*1.02,.17,z+dz),(sx*1.05,0,z+dz*1.05),.030) for sx in(-1,1) for dz in(-.34,.28)]),None,RP['leg'],'wood3','leg'))
    P.append((cat(cyl((-1.42,0,-1.2),(-1.42,.03,-1.2),.16,30),cyl((-1.42,0,-1.2),(-1.42,1.35,-1.2),.016)),None,RP['leg'],'gloss','stand'));return P
CAM=camera(-34,36,172,(.06,.05,.12))
if __name__=='__main__':
    ao=5 if 'q' in sys.argv else 16;d=render(parts(),CAM,aon=ao,aol=.25,edge=.014,pls=[((1.9,2.4,1.6),2.4,.2),((-1.42,1.4,-1.0),1.0,.15)]);X,Z=d['X'][...,0],d['X'][...,2];p=np.array(d['names']+[''])[d['pid']];v=.08+.66*d['v']+.18*np.minimum(d['PL'][0]*1.3,1);a=pal_(d,v);k=p=='rug';u=np.abs(X)/RX;w=np.abs(Z)/RZ;b=np.maximum(u,1-(1-w)*RZ/RX)
    q=lambda pal,m:a.__setitem__(m,pal[np.clip((v[m]*len(pal)+BBt(520,300)[m]*.7).astype(int),0,len(pal)-1)])
    q(RP['brick'],k&(b>.90));q(RP['cream'],k&(b>.86)&(b<.90));t=(X+Z*0)*8.;zz=np.abs(((Z*7.2)%1)-.5)*2
    q(RP['brick'],k&(b<.86)&(b>.70)&(np.abs(((X+Z)*9%1)-.5)<.22));q(RP['cream'],k&(b>.68)&(b<.70));dm=np.abs(((X*3.1)%1)-.5)*2+np.abs(((Z*3.1+.5)%1)-.5)*2;I=k&(b<.68);q(RP['cream'],I&(dm>.92)&(dm<1.06));q(RP['brick'],I&(dm<.46));q(RP['cream'],I&(dm<.18));q(RP['leg'],I&(dm>1.55));a[k&(np.sin(X*900)*np.sin(Z*900)>.35)]*=.88
    L=np.minimum(d['PL'][0]*1.6,1.2);a=a*(np.array([.52,.54,.80])+q8(L)*np.array([.50,.50,.52]));a[d['e']]=(8,6,18);a[~d['m']]=(8,6,16);im=np.clip(a,0,255).astype(np.uint8)
    pickle.dump(dict(im=im,X=X.astype(np.float32),Z=Z.astype(np.float32),rug=k,fr=p=='fringe',fl=p=='floor',cam=CAM),open(AA+'rug.pkl','wb'));show([(im,None)],TT+'rug.png',2);print(time.time()-t0)
