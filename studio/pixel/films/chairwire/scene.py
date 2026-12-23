"""the sitting room at night / dawn, the wooden chair, the man whose left arm hangs over its back"""
from room import *
from scipy.optimize import minimize
import functools
P3=dict(P2,wall=hx('0c1a14 14281e 1e3a2c 2a4e3a 38644a 4a7a5c 629070 80a88a a2c0a6 c6d8c4 e8f0e0'),dado=hx('08120e 0e1e18 162e24 204032 2c5442 3c6a54 508068 6c9880 90b29a b8ccba dee8da'),
 wood=hx('1c0a06 34140a 502210 70341a 904a28 ac6238 c47e4e d89a68 e8b688 f4d2ae fceeda'),cur=hx('2a0a12 48121c 6c1e28 902e34 b04440 ca5e50 de7c66 ec9c82 f6bca2 fcd8c6 fff0e6'),
 tee=hx('0c1838 142654 1e3874 2a4c94 3a64b2 4e7eca 6a98dc 8cb2ea b0ccf4 d2e4fa f2f8ff'),trs=hx('14120e 242018 383224 4e4632 665c44 80745a 9a8e74 b4aa92 ccc4b0 e2dccc f4f0e6'),floor=P2['plank'],
 brown=hx('0a0403 160906 22100a 30180f 402216 522e1e 66402a 7e563c 9a7256 b89478 d8b89c'))
SX0=.0;SEAT=-.47;FL=-.915;ZW=-1.15
CB=(.262,.300)          # x of the chair back: it stands at his LEFT side
TOP=SEAT+.545
def chairw():
    p=[rbox(-.24,.27,SEAT-.05,SEAT,-.25,.25,.018,4)]
    for z in(-.225,.225):
        p.append(cyl((.285,FL,z),(.281,TOP-.03,z),.021))
        p.append(cyl((-.21,FL,z*.95),(-.21,SEAT-.02,z*.95),.021))
    for z in(-.225,.225):p.append(cyl((-.21,FL+.2,z*.95),(.283,FL+.2,z),.012))
    for y in(SEAT+.13,SEAT+.26):p.append(rbox(.270,.292,y,y+.055,-.225,.225,.008,3))
    rail=rbox(CB[0],CB[1],TOP-.085,TOP,-.262,.262,.016,5);p.append(rail)
    return [(cat(*p),None,P3['wood'],'wood3','chair')]
CLK=(-.36,1.02);WX=(-1.34,-.70);WY=(.16,1.42)      # clock, window
def roomw():
    P=[];fl=[BX(-2.2,2.2,FL-.05,FL,z,z+.142) for z in np.arange(ZW,1.7,.15)];P.append((cat(*fl),None,P3['floor'],'wood2','floor'));P.append((BX(-2.2,2.2,FL-.08,FL-.02,ZW,1.7),None,P2['dark'],'x','gap'))
    (a,b),(c,d)=WX,WY
    P.append((cat(BX(-2.2,a,.02,2.6,ZW-.05,ZW),BX(b,2.2,.02,2.6,ZW-.05,ZW),BX(a,b,.02,c,ZW-.05,ZW),BX(a,b,d,2.6,ZW-.05,ZW)),None,P3['wall'],'wall','wall'));P.append((BX(-2.2,2.2,FL,.02,ZW-.05,ZW),None,P3['dado'],'wall','dado'))
    P.append((cat(BX(-2.2,2.2,.0,.05,ZW,ZW+.025),BX(-2.2,2.2,FL,FL+.10,ZW,ZW+.018),*[cat(BX(x,x+.02,FL+.18,-.10,ZW,ZW+.014),BX(x+.5,x+.52,FL+.18,-.10,ZW,ZW+.014),BX(x,x+.52,FL+.18,FL+.20,ZW,ZW+.014),BX(x,x+.52,-.12,-.10,ZW,ZW+.014)) for x in(-1.95,-1.32,-.69,-.06,.57,1.2)]),None,P3['dado'],'x','panel'))
    P.append((BX(a-.1,b+.1,c-.1,d+.1,ZW-.16,ZW-.15),None,P2['dark'],'x','sky'))
    P.append((cat(BX(a-.05,a,c-.05,d+.05,ZW-.06,ZW+.03),BX(b,b+.05,c-.05,d+.05,ZW-.06,ZW+.03),BX(a-.05,b+.05,d,d+.05,ZW-.06,ZW+.03),BX(a-.08,b+.08,c-.05,c,ZW-.06,ZW+.07),BX((a+b)/2-.014,(a+b)/2+.014,c,d,ZW-.05,ZW),BX(a,b,(c+d)/2+.10,(c+d)/2+.128,ZW-.05,ZW)),None,P2['white'],'x','win'))
    def cur(x0,x1):return grid(lambda u,v:(lp(x0,x1,u),lp(-.02,1.60,v),ZW+.075+.028*np.sin(u*30+1.2*np.sin(v*3))+.012*np.sin(u*61)),70,20)
    P.append((cat(cur(a-.20,a+.10),cur(b-.09,b+.22)),None,P3['cur'],'cloth','cur'));P.append((cyl((a-.3,1.61,ZW+.075),(b+.3,1.61,ZW+.075),.014),None,P2['brass'],'gloss','rod'))
    P.append((cyl((CLK[0],CLK[1],ZW),(CLK[0],CLK[1],ZW+.05),.185,44),None,P3['wood'],'gloss','clk'));P.append((cyl((CLK[0],CLK[1],ZW+.05),(CLK[0],CLK[1],ZW+.054),.158,44),None,P2['cream'],'flatc','cface'))
    # low cabinet with a lamp and a radio, right
    cx,cz=.82,-.92;P.append((cat(rbox(cx-.36,cx+.36,-.32,-.28,cz-.20,cz+.20,.01,2),rbox(cx-.34,cx+.34,-.78,-.32,cz-.18,cz+.18,.008,2),*[BX(cx+q-.02,cx+q+.02,FL,-.76,cz+w-.02,cz+w+.02) for q in(-.3,.3) for w in(-.15,.15)]),None,P3['wood'],'wood3','cab'))
    P.append((cat(*[rbox(cx+q-.155,cx+q+.155,-.74,-.36,cz+.18,cz+.192,.005,2) for q in(-.168,.168)]),None,P3['wood'],'wood3','drw'));P.append((cat(*[ball((cx+q,-.55,cz+.20),.015) for q in(-.03,.03)]),None,P2['brass'],'gloss','knob'))
    P.append((lathe([(.001,0),(.075,0),(.075,.018),(.03,.04),(.045,.10),(.05,.15),(.02,.22),(.014,.30),(.001,.30)],28,None,(cx+.10,-.28,cz)),None,P2['teal'],'gloss','lbase'));P.append((lathe([(.155,.27),(.095,.50),(.001,.50)],36,None,(cx+.10,-.28,cz)),None,P2['shade'],'x','lshade'))
    P.append((rbox(cx-.32,cx-.08,-.28,-.12,cz-.05,cz+.06,.02,3),None,P2['rust'],'gloss','radio'));P.append((cat(BX(cx-.30,cx-.18,-.26,-.14,cz+.06,cz+.064)),None,P2['cream'],'rug','rgr'))
    # picture frame
    P.append((cat(BX(.38,.78,.62,1.14,ZW,ZW+.025)),None,P2['brass'],'x','pfr'));P.append((BX(.42,.74,.66,1.10,ZW+.025,ZW+.028),None,P2['cream'],'flatc','pic'))
    P.append((grid(lambda u,v:(lp(-.95,.95,u),FL+.012+.003*np.sin(u*80)*np.sin(v*60),lp(-.60,1.05,v)),60,60),None,P3['cur'],'rug','rug'))
    return P
# ---------------------------------------------------------------- him
RAW['c_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.375))|(tors(c)&(c[:,1]>-.02)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.012+.010*np.clip((.40-v[:,1])/.3,0,1),6)
def him3(P):return [pose('h_skinc',P,SKB,'skin','skin'),pose('h_hair',P,P3['brown'],'hair','hair'),pose('h_brow',P,P3['brown'],'x','brow'),pose('c_tee',P,P3['tee'],'cloth','tee'),pose('h_trou',P,P3['trs'],'cloth','trou'),pose('h_boot',P,P2['dark'],'x','boot')]
ROOT=(-.015,SEAT+.085,.02)
SITC=dict(root=ROOT,hipL=(-88,0,-6),hipR=(-88,0,8),knL=(86,0,0),knR=(80,0,0),anL=(0,0,0),anR=(4,0,0))
ejL=np.array([.295,.31,-.03]);axL=np.array([.11,-.24,0]);axL/=np.linalg.norm(axL);dnL=np.array([.9,.4,0]);dnL/=np.linalg.norm(dnL)
def kp(s):m=np.array([s,1,1]);return np.stack([ejL-axL*.02,ejL+axL*.205,ejL+axL*.205+dnL*.03])*m
def solve(base,s,el,wr,dor,w0=1.,seeds=None):
    """angles that bring the elbow and the wrist to world points, back of the hand towards dor"""
    sd='L' if s>0 else 'R';dor=np.array(dor,float);dor/=np.linalg.norm(dor);K=kp(s)
    def ev(q):return poser(dict(base,**{'sh'+sd:q[:3],'el'+sd:q[3:6],'tw'+sd:q[6]}))(K,'h_skinc')
    def f(q):
        a=ev(q);n=a[2]-a[1];n/=np.linalg.norm(n)+1e-9;return (w0*((a[0]-el)**2).sum() if el is not None else 0)*60+((a[1]-wr)**2).sum()*60+.09*(1-n@dor)+9e-6*(q[:6]**2).sum()+2e-6*q[6]**2
    S=seeds or [(0,0,55*s,0,0,-50*s,0),(-20,0,55*s,-20,0,-30*s,60*s),(-60,30*s,30*s,-60,20*s,0,40*s),(-60,0,10*s,-20,0,0,0),(-20,0,60*s,-20,0,0,0),(-80,20*s,0,-10,0,0,60*s),(-40,0,30*s,-60,0,0,-60*s)]
    b=min((minimize(f,np.array(x,float),method='Nelder-Mead',options=dict(maxiter=5000,maxfev=5000,xatol=.02,fatol=1e-9)) for x in S),key=lambda r:r.fun);a=ev(b.x);print(sd,round(b.fun,5),b.x.round(1).tolist(),a.round(3).tolist(),flush=True);return {'sh'+sd:b.x[:3],'el'+sd:b.x[3:6],'tw'+sd:float(b.x[6])}
CW=camera(-32,13,196,(.12,.16,-.12));CM=camera(-32,8,330,(.16,.22,-.05))
PLS=[((-1.0,.95,-.55),1.5,.18),((.55,1.2,1.2),1.5,.15),((.92,.12,-.72),1.0,.15)]     # dawn at the window, soft fill, lamp
_st=[]
def shot(P,cam,aon=10,arm=True,w=300,h=520,**f):
    if not _st:_st.extend(roomw()+chairw())
    d=render(_st+him3(P),cam,w=w,h=h,aon=aon,aol=.35,edge=.02,pls=PLS);paint(d,bd=False,**f);return d
def raw(d):im=pal_(d,d['v']);im[d['e']]=(10,6,14);return im.clip(0,255).astype(np.uint8)
CH=camera(-32,8,272,(-.015,.20,-.12))
_v=None
def fin(d):
    """night and dawn pictures of one frame"""
    N=lights(d,amb=(.30,.36,.60),moon=(.34,.48,.74),red=(0,0,0),lamp=(1.30,.86,.44),gl=2.1,gm=1.3);A=lights(d,amb=(.68,.66,.80),moon=(1.05,.60,.40),red=(.34,.26,.22),lamp=(0,0,0),gm=1.65,gr=1.9)
    n=np.clip(N['n'].astype(int)+N['l'],0,255).astype(np.uint8);a=np.clip(A['n'].astype(int)+A['r'],0,255).astype(np.uint8)
    X=d['X'];sk=np.array(d['names']+[''])[d['pid']]=='sky'
    if sk.any():
        (x0,x1),(y0,y1)=WX,WY;u=(X[...,0]-x0)/(x1-x0);v=(X[...,1]-y0)/(y1-y0);b=BBt(*u.shape)
        s=hx('0a1030 101a48 182a66 24407e');n[sk]=s[np.clip((v*-3+3.2+b*.9).astype(int),0,3)][sk]
        for i in range(22):r=np.random.default_rng(i);n[sk&(np.hypot((u-r.uniform(0,1))*.64,(v-r.uniform(.2,1))*1.26)<.008)]=(230,238,255)
        s=hx('ffe08a ffc06a ff9a62 f07a78 c8689a 8a68b4 5e74c4');q=v*7.6+b*.9;a[sk]=s[np.clip(q.astype(int),0,6)][sk];a[sk&(np.hypot((u-.56)*.64,(v-.17)*1.26)<.085)]=(255,250,214)
        hs=np.array([.10,.16,.12,.24,.20,.10,.30,.52,.34,.14,.20,.11,.17,.26,.13]);h=hs[np.clip((u*15).astype(int),0,14)]*.62+.03;k=sk&(v<h);a[k]=(112,70,112);n[k]=(8,10,30);w=k&((np.floor(u*60)%3)==1)&((np.floor(v*70)%3)==1);r=np.random.default_rng(2);g=r.random((61,71))<.45;w&=g[np.clip((u*60).astype(int),0,60),np.clip((v*70).astype(int),0,70)];n[w]=(250,206,110)
    nm=np.array(d['names']+[''])[d['pid']];cam=dict(R=None)
    k=nm=='lshade';n[k]=np.clip(n[k]*1.2+np.array([90,60,20]),0,255)
    return dict(n=n,a=a,man=np.isin(nm,['skin','hair','brow','tee','trou','boot']),chair=nm=='chair')
