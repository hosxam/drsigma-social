"""a small sunny courtyard: rose plaster wall, teal door in an arch, bougainvillea, teal bench; she sits on it with her handbag"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thincoat')
from base_ import *
from ward import _c
F=FL0;ZW=-.86;SUNY=np.array([.62,-.86,-.52])
RS=hx('3a1420 5a2230 7c3444 9c4a56 ba656a d28480 e4a298 f0bcae f8d2c4 fde6da fff4ec');TL=hx('02201f 053432 0a4a47 11625d 1c7c75 2f988e 4db2a5 78cabb a6dfd1 d0f0e6 f2fcf8')
BG=hx('38042a 5c0840 86105a ae1c74 d03090 e852aa f47cc2 faa4d6 fdc8e6 ffe4f3 ffffff');LF=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0')
IND=hx('08082a 101044 1a1a60 26267c 343498 4444b2 585ac8 7072da 8a8ee8 a6acf4 c4ccfc');AQ=hx('2c3a44 46586400 64788400 8298a2 a0b4bc bccdd2 d2dfe2 e4edee f1f6f6 fafcfc ffffff'.replace('46586400','465864').replace('64788400','647884'))
MUS=hx('3a1c04 5e3006 8c4e0a b46c10 d88e1c f0ac34 fac65a ffdb88 ffebb4 fff8dc ffffff');TER=hx('24080a 3e1010 5c1c18 7c2c22 9c402e b6583e cc7452 de946e ecb490 f6d2b6 fdeedc')
WHO['T']=dict(sk=SKO,hj=AQ,dr=IND,sc=.92,sx=.78)
def yard():
    P=[(BX(-4,4,F-.05,F,ZW-.4,5),None,TER,'x','floor')];ax0,ax1,ay=-.98,-.36,.52
    # wall with an arch
    seg=[BX(-4,ax0,F,2.6,ZW-.10,ZW),BX(ax1,4,F,2.6,ZW-.10,ZW)];r=(ax1-ax0)/2;cx=(ax0+ax1)/2;n=26;th=np.linspace(0,np.pi,n+1)
    for a,b in zip(th,th[1:]):
        x0,x1=cx+r*np.cos(b),cx+r*np.cos(a);y=ay+r*np.sin((a+b)/2);seg.append(BX(x0,x1,y,2.6,ZW-.10,ZW))
    P.append((cat(*seg),None,RS,'wall','wall'));P.append((BX(ax0-.02,ax1+.02,F,1.0,ZW-.14,ZW-.10),None,TL,'wood','door'))
    P.append((cat(*[rbox(cx+s*.155-.125,cx+s*.155+.125,y0,y1,ZW-.105,ZW-.085,.008,2) for s in(-1,1) for y0,y1 in((F+.12,-.25),(-.18,.50))],BX(cx-.012,cx+.012,F,.84,ZW-.10,ZW-.075)),None,TL,'x','panel'))
    P.append((cat(*[ball((cx+s*.05,-.12,ZW-.05),(.018,.018,.018)) for s in(-1,1)]),None,PK['brass'],'gloss','knob'))
    tr=[]
    for a,b in zip(th,th[1:]):
        c,d=(a+b)/2,(b-a)*.44;V=np.array([[cx+R_*np.cos(q),ay+R_*np.sin(q),z] for R_ in(r,r+.075) for q in(c-d,c+d) for z in(ZW-.02,ZW+.025)]);tr.append(trimesh.convex.convex_hull(V))
    P.append((flat(cat(*tr,BX(ax0-.075,ax0,F,ay,ZW-.02,ZW+.025),BX(ax1,ax1+.075,F,ay,ZW-.02,ZW+.025))),None,PK['cream'],'x','arch'))
    P.append((BX(-4,4,F,F+.13,ZW,ZW+.02),None,TL,'x','skirt'))
    # bench: slats, arms
    B=[rbox(-.62,.62,-.485,-.455,-.60+i*.095,-.60+i*.095+.08,.010,2) for i in range(5)]+[rbox(-.62,.62,-.36+i*.105,-.36+i*.105+.075,-.66,-.635,.010,2) for i in range(4)]+[rbox(x-.022,x+.022,F,.05,-.67,-.625,.010,2) for x in(-.60,.60)]+[rbox(x-.022,x+.022,F,-.24,-.20,-.155,.010,2) for x in(-.60,.60)]+[rbox(x-.030,x+.030,-.245,-.215,-.66,-.13,.012,2) for x in(-.60,.60)]+[BX(-.60,.60,-.53,-.485,-.22,-.19)]
    P.append((cat(*B),None,TL,'wood3','bench'))
    # bougainvillea: stems + bracts, spilling from the top right
    q=np.random.default_rng(11);st=[];br=[];lv=[]
    for i in range(26):
        x0=q.uniform(.10,1.05);y0=q.uniform(.62,1.0);L=q.uniform(.30,.72);dx=q.uniform(-.40,.14);p=[np.array([x0+dx*u+.03*np.sin(u*7+i),y0+.06*np.sin(u*3)-L*u**1.6,ZW+.06+.17*np.sin(u*2.2)+.03*np.sin(i)]) for u in np.linspace(0,1,9)]
        st+=[cyl(a,b,.006,6) for a,b in zip(p,p[1:])]
        for k in range(22):
            u=q.uniform(.0,1)**.8;c=p[int(u*8)]+q.normal(0,.045,3);
            if c[2]<ZW+.02:c[2]=ZW+.03
            s=q.uniform(.028,.044);R0=rot(*q.uniform(-70,70,3));m=grid(lambda a,b:((b-.5)*2*s*np.sin(np.pi*min(1,a*.94+.05))**.7,(a-.3)*2*s,.35*s*(2*b-1)**2),5,4);m=trimesh.Trimesh(np.asarray(m.vertices)@R0.T+c,m.faces,process=False);(br if q.random()<.74 else lv).append(m)
    P+=[(cat(*st),None,PK['oak'],'x','stem'),(cat(*br),None,BG,'x','bract'),(cat(*lv),None,LF,'x','leaf')]
    # pot with a leafy plant at the right, small cactus pot left
    px,pz=.86,-.48;P.append((lathe([(.10,0),(.15,.24),(.17,.24),(.17,.29),(.14,.29),(.001,.27)],36,None,(px,F,pz)),None,MUS,'gloss','pot'));lv=[]
    for i in range(22):
        a=q.uniform(0,6.28);L=q.uniform(.26,.55);b=q.uniform(.10,.34);w_=q.uniform(.03,.05)
        def f(u,v,a=a,L=L,b=b,w_=w_):g=u*L;rr=b*u**1.6;s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),F+.28+g*(1-.35*u*b)+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,12,5))
    P.append((cat(*lv),None,LF,'gloss','plant'));return P
HB=(-.36,-.045,-.40)
def hbag(c=HB,s=1.0,op=False):
    b=[list(q) for q in bag(c,s)];b[0][2]=MUS;b[1][2]=PK['oak'];b[2][2]=PK['brass'];return [tuple(q) for q in b]
ST_=dict(hipL=(-86,0,-5),hipR=(-86,0,5),knL=(80,0,0),knR=(80,0,0))
RT=np.array([.12,-.355,-.30]);KNR=(-.10,.045,.47)
def her(L,R,**kw):
    b=dict(dict(sc=.92,sx=.78,twL=0.,twR=0.,root=tuple(RT),rroot=(0,-14,0),waist=(4,0,0),neck=(6,0,0),shL=(-22,0,-6),shR=(-22,0,6),elL=(-46,0,0),elR=(-46,0,0)),**ST_);b.update(kw);return hands_(b,L=L,R=R)
KL=((.090,.095,.345),(-.10,-.45,.9),(0,-1,.1));LAP=((-.09,.085,.26),(.6,-.15,.7),(0,-1,.0))
POSE=dict(
 pill0=lambda:her(KL,waist=(10,0,0),R=((-.10,.44,.30),(.35,.75,.35),(.3,-.2,1.)),neck=(9,4,0)),
 pill=lambda:her(KL,waist=(10,0,0),R=((-.055,.575,.235),(.30,.85,-.25),(.3,.1,-1.)),neck=(0,3,0)),
 belly=lambda:her(KL,((-.015,.245,.185),(.9,-.10,.15),(0,-.1,-1.)),waist=(14,0,0),neck=(16,2,3)),
 pillh=lambda:mixp(POSE['pill0'](),POSE['pill'](),.5),
 calm=lambda:her(((.10,.085,.26),(-.6,-.15,.7),(0,-1,.0)),LAP,neck=(3,-6,0),waist=(1,0,0)),
 both=lambda:her(KL,((.055,.115,.40),(.35,-.45,.8),(0,-1,.1)),waist=(20,0,0),neck=(18,0,0)))
C1=camera(-16,11,300,(.06,-.17,-.2));C2=camera(-16,9,455,(.10,.05,-.1))
CAMS=dict(w=C1,m=C2)
LSY=dict(n=(0,.4,(.20,.16,.12),(.50,.48,.66)))
def soft(L):
    o=[]
    for q in L:
        if q[4] in('top','m_slv'):m=q[0].copy();trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=5);q=(m,)+tuple(q[1:])
        o.append(q)
    return o
def mixp(a,b,k):
    o={}
    for q in set(a)|set(b):
        u,v=a.get(q,0.),b.get(q,0.);o[q]=float(lp(float(u),float(v),k)) if np.isscalar(u) and np.isscalar(v) else tuple(lp(np.array(u,float)*np.ones(3),np.array(v,float)*np.ones(3),k))
    return o
def fmark(d):
    """round pebbled tiles on the floor"""
    p=np.array(d['names']+[''])[d['pid']]=='floor';u=d['X'][...,0]/.30;w=d['X'][...,2]/.30;a=u-np.floor(u)-.5;b=w-np.floor(w)-.5;ck=(np.floor(u)+np.floor(w))%2;gr=np.maximum(np.abs(a),np.abs(b))>.465;return p,ck>0,gr
def shot(k,cam,aon=12,bagon=True):
    P=None;L=yard()+(hbag() if bagon else [])
    if k!='bg':P=POSE[k]();h,P=woman('T',P,sit=True,extra=False);L=L+soft(h)
    d=render(L,CAMS[cam],w=WP,h=HP,aon=aon,aol=.3,edge=.016,shadow=SUNY,pls=[((1.2,1.2,2.2),3.,.3)]);p,ck,gr=fmark(d);v=d['v']
    lit=(d['sh']>0)&(np.clip(d['N']@(CAMS[cam]['R']@(-SUNY/np.linalg.norm(SUNY))),0,1)>.10)
    a=pal_(d,.10+.62*v);b=pal_(d,.20+.80*v)
    for q in(a,b):q[p&ck]=q[p&ck]*np.array([1.12,1.10,1.02])+14;q[p&gr]*=.62
    im=np.where(lit[...,None],b*np.array([1.10,1.02,.86]),a*np.array([.66,.60,.86]));im[d['e']]=im[d['e']]*.12+np.array([12,4,16]);nm=np.array(d['names']+['']);pi=nm[d['pid']]
    o=dict(im=np.clip(im,0,255).astype(np.uint8),z=d['z'].astype(np.float32),lit=lit,f=fmap(d) if P is not None else None,brac=np.isin(pi,['bract','leaf']),her=np.isin(pi,['fskin','hijab','h_skinc','m_slv','top','robe','bib']))
    if P is not None:
        pt=lambda q:tuple(float(x) for x in proj(CAMS[cam],np.array([q]),WP,HP)[0,:2]);f=poser(P)
        o['hR']=pt(hpt(P,'R'));s=-1;H_=_c*np.array([1,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.08)].mean(0);o['tR']=pt(f(tip[None],'h_skinc')[0]);o['kn']=pt(f(np.array([[-.125,-.375,.10]]),'h_trou')[0]);o['knL']=pt(f(np.array([[.125,-.375,.10]]),'h_trou')[0]);o['st']=pt(f(np.array([[.02,.23,.12]]),'b_tee')[0]);o['mo']=pt(f(np.array([[-.006,.699,.06]]),'f_skin')[0]);o['bag']=pt(np.array(HB)+[0,-.25,.06])
    return o
if __name__=='__main__':
    q=sys.argv[1]=='q';ks=sys.argv[2:];I=[]
    for z in ks:
        k,c=z.split(':');o=shot(k,c,4 if q else 12);im=o['im'].copy();print(z,round(time.time()-t0,1),[(a,tuple(round(x) for x in o[a])) for a in('hR','tR','kn','st','mo') if a in o],flush=True)
        for a,cl_ in(('tR',(255,255,0)),('kn',(255,0,0)),('st',(0,255,0)),('mo',(0,255,255))):
            if a in o and q:cv2.circle(im,tuple(int(x) for x in o[a]),3,cl_,-1)
        I.append(im)
        if not q:dump('y_%s_%s'%(k,c),o)
    saveim(I,'yard.png',1.5)
