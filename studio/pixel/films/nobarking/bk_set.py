"""plum night nursery with a clear cot on a coral cabinet; hospital door at dusk"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
from hbase import *
AD='/home/claude/px/vid/nobarking/'
CO=PK['coral'];PL_=PK['plum'];IV=PK['ivory'];WH=PK['white']
def lit(d,M):
    e=d['e'];L0=np.minimum(d['PL'][0]*1.5,1.3);L1=np.minimum(d['PL'][1]*1.6,1.3);a=pal_(d,.12+.64*d['v']+.18*np.minimum(L0,1)+.12*L1)
    a=a*(np.array(M[0])+q8(L0)*np.array(M[1])+q8(L1)*np.array(M[2]));a[e]=a[e]*.12+np.array([10,5,16]);return np.clip(a,0,255).astype(np.uint8)
def nur():
    s=390;C=camera(0,7,s,(0,F+.487,0));Z=-.75
    P=[(BX(-4,4,F-.05,F,Z,6),None,PK['oak'][:9],'floor','floor'),(BX(-4,4,F+.36,3,Z-.06,Z),None,PL_,'wall','wall'),(BX(-4,4,F,F+.36,Z-.05,Z+.012),None,PK['blue2'],'wall','dado'),(BX(-4,4,F+.345,F+.375,Z,Z+.03),None,IV,'x','rail')]
    # moon window
    x0,x1,y0,y1=-.33,-.03,F+.78,F+1.13
    P.append((cat(BX(x0-.03,x0,y0-.03,y1+.03,Z,Z+.04),BX(x1,x1+.03,y0-.03,y1+.03,Z,Z+.04),BX(x0,x1,y1,y1+.03,Z,Z+.04),BX(x0-.05,x1+.05,y0-.03,y0,Z,Z+.07),BX((x0+x1)/2-.008,(x0+x1)/2+.008,y0,y1,Z,Z+.03)),None,WH,'x','win'));P.append((BX(x0,x1,y0,y1,Z,Z+.006),None,PK['navy'],'x','tsky'))
    # cabinet
    W2,D2=.27,.17;b=F+.10
    P.append((cat(rbox(-W2,W2,b,F+.42,-D2,D2,.018,3)),None,WH,'gloss','cab'));P.append((cat(*[rbox(-W2+.025,W2-.025,b+.02+.098*i,b+.108+.098*i,D2,D2+.012,.008,2) for i in range(3)]),None,CO,'gloss','drw'));P.append((cat(*[cyl((-.05,b+.066+.098*i,D2+.03),(.05,b+.066+.098*i,D2+.03),.007) for i in range(3)]),None,WH,'gloss','hnd'))
    P.append((cat(*[cyl((sx*.23,F+.05,sz*.12),(sx*.23,b,sz*.12),.012) for sx in(-1,1) for sz in(-1,1)]),None,PK['steel'],'gloss','leg'));P.append((cat(*[ball((sx*.23,F+.032,sz*.12),(.032,.032,.018)) for sx in(-1,1) for sz in(-1,1)]),None,PK['navy'],'gloss','whl'))
    P.append((cat(rbox(-.34,.34,F+.42,F+.45,-.20,.20,.012,3)),None,WH,'gloss','tray'))
    P.append((grid(lambda u,v:(lp(-.315,.315,u),F+.45+.052*(1-abs(2*u-1)**9)*(1-abs(2*v-1)**6)**.6+.002*math.sin(u*40+v*13),lp(-.18,.18,v)),80,40),None,hx('2a2444 463e66 665e8a 8a82ac aca6c8 cac6de e2e0ee f4f2fa ffffff ffffff ffffff'),'cloth','mat'))
    PLs=[((-.7,F+1.7,1.2),1.7,.2),((.75,F+1.2,.2),1.1,.2)]
    d=render(P,C,w=300,h=520,aon=12,aol=.3,edge=.02,pls=PLs);nm=np.array(d['names']+['']);p=nm[d['pid']]
    o=dict(lit=lit(d,((.62,.58,.66),(.52,.46,.36),(.5,.36,.2))),dim=lit(d,((.16,.17,.36),(.14,.17,.34),(.05,.05,.12))),sky=p=='tsky',cab=np.isin(p,['cab','drw','hnd','leg','whl','tray','mat']))
    pr=lambda *q:tuple(float(v) for v in proj(C,np.array([q],float),300,520)[0,:2])
    o['tub']=[pr(-.345,F+.45,.19),pr(.345,F+.45,.19),pr(.375,F+.69,.20),pr(-.375,F+.69,.20)];o['tubb']=[pr(-.345,F+.45,-.19),pr(.345,F+.45,-.19),pr(.375,F+.69,-.20),pr(-.375,F+.69,-.20)];o['mat']=pr(0,F+.50,.02);o['fl']=pr(0,F,-.35);dump('nur',o);return [o['lit'],o['dim']]
def door():
    C=camera(-14,6,172,(-.18,F+1.02,-.3));Z=-1.3;x0,x1,h=-.95,.10,F+1.95
    ST=PK['blue2'];P=[(cat(*[BX(-4+j*.42+.008,-4+(j+1)*.42-.008,F-.05,F,z,z+.40) for j in range(20) for z in np.arange(Z,2.5,.42)]),None,PK['steel'],'x','pav'),(BX(-5,5,F-.09,F-.012,Z,4),None,PK['navy'],'x','gap')]
    P.append((cat(BX(-5,x0,F,3,Z-.08,Z),BX(x1,5,F,3,Z-.08,Z),BX(x0,x1,h,3,Z-.08,Z)),None,PK['sage'],'wall','wall'))
    P.append((cat(BX(x0-.05,x0,F,h+.05,Z-.02,Z+.05),BX(x1,x1+.05,F,h+.05,Z-.02,Z+.05),BX(x0,x1,h,h+.05,Z-.02,Z+.05)),None,ST,'x','frm'));P.append((BX(x0-.4,x1+.4,h+.12,h+.24,Z,Z+.7),None,PK['navy'],'x','cano'))
    P.append((BX(x0-2,x1+2,F,h+1,Z-1.4,Z-1.35),None,PK['butter'],'wall','in'));P.append((BX(x0-2,x1+2,F-.02,F+.002,Z-1.4,Z),None,IV,'x','inf'));P.append((cat(rbox(x0+.55,x0+1.5,F,F+.85,Z-1.2,Z-.9,.02,3)),None,PK['blue2'],'gloss','desk'))
    P.append((cat(lathe([(.001,0),(.13,0),(.16,.30),(.14,.30),(.001,.27)],30,None,(.42,F,Z+.25))),None,ST,'x','pot'));r=np.random.default_rng(3);P.append((cat(*[ball((.42+r.normal(0,.10),F+.45+r.uniform(-.1,.35),Z+.25+r.normal(0,.08)),(.075,.05,.06)) for _ in range(46)]),None,PC['green'],'gloss','leaf'))
    PLs=[((-.45,F+1.9,Z-.5),2.1,.2),((-.45,F+1.7,Z+.6),1.5,.2)]
    d=render(P,C,w=300,h=520,aon=12,aol=.3,edge=.02,pls=PLs);im=lit(d,((.38,.36,.60),(.72,.60,.36),(.6,.42,.2)));nm=np.array(d['names']+['']);p=nm[d['pid']]
    k=np.isin(p,['in','inf','desk']);im[k]=np.clip(im[k]*.80+np.array([26,20,6]),0,255);pr=lambda *q:tuple(float(v) for v in proj(C,np.array([q],float),300,520)[0,:2])
    sk=~d['m'];im[sk]=(60,50,120);dump('door',dict(im=im,sign=pr((x0+x1)/2,h+.42,Z),ds=[pr(x0,F,Z),pr(x1,F,Z),pr(x1,h,Z),pr(x0,h,Z)]));return [im]
if __name__=='__main__':
    L=[]
    for a in sys.argv[1:]:L+=globals()[a]()
    cv2.imwrite(AD+'t/set.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
