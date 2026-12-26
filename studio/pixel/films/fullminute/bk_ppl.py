from ppl import *
import ppl,time;t0=time.time();T='t' in sys.argv;AO=5 if T else 16
def W1(n,o):pickle.dump(o,open(ME+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
g,m=lap();D=lambda d,*ks:dict(im=np.where(d['m'][...,None],d['im'],0).astype(np.uint8),**{k:d[k] for k in ks})
nm_=lambda d:np.array(d['names']+[''])[d['pid']]
def tum(cam,P=g):
    v=np.array([(0,.17,.17),(0,.40,.13),(0,.17,.26)]);return proj(cam,np.array([loc(P,q) for q in v]))[:,:2]
def cough(j,q):
    ppl.JW=j;a=dict(g,neck=(6+16*q,4,0),shL=(g['shL'][0],0,g['shL'][2]-4*q),shR=(g['shR'][0],0,g['shR'][2]+4*q));r=girl2(a,-.35*q,1. if q>.3 else 0.);ppl.JW=0.;return r
face=lambda P,ppm,yaw=0,pitch=2,off=(0,0,0):camera(yaw,pitch,ppm,tuple(tow(dict(dict(sc=SC,sx=.90),**P),np.array([[0,7.0,.5]]))[0]+np.array(off)))
def cup(P):
    """beaker at her lips held in both hands"""
    q=dict(P,neck=(-6,0,0));mth=tow(q,np.array([[0,6.60,1.50]]))[0]+np.array([0,.006,.004]);ax=np.array([0,-.50,.86]);ax/=np.linalg.norm(ax);R_=.030;C=mth+np.array([0,.012,.020]);B=C+ax*.085
    for s in(1,-1):q=solve_(q,s,(C*.45+B*.55)+np.array([s*(R_+.012),-.006,-.004]),(-62,14,-78,-30),(.385,-.055,.012))
    cy=cyl(C,B,R_,28);rim=cat(cyl(C-ax*.001,C+ax*.007,R_*1.07,28),cyl(B-ax*.006,B,R_*1.05,28));return q,[(cy,None,Q['sky'],'gloss','cup'),(rim,None,Q['white'],'gloss','cupr')]
n=2 if T else 7;K_=np.linspace(0,1,n);rm=room();mo=mom(m);S=[]
o=dict(b=[D(rend(rm+mo+girl2(g,k),HC,aon=AO)) for k in K_],blink=D(rend(rm+mo+girl2(g,.2,1.),HC,lid=1.,aon=AO)),t=tum(HC),c=[D(rend(rm+mo+cough(j,q),HC,lid=1. if q>.3 else 0.,jaw=j,aon=AO)) for j,q in((.25,.5),(.5,1.))]);W1('hc',o);S+=[o['b'][0],o['b'][-1],o['c'][-1]]
if 'wc' in sys.argv:pass
o=dict(b=[D(rend(rm+mo+girl2(g,k)+doctor(),WC,aon=AO)) for k in K_[::1 if T else 2]],t=tum(WC));W1('wc',o);S+=[o['b'][-1]]
o=dict(b=[D(rend(rm+mo+girl2(g,k),TC,aon=AO,gaze=(-.12,.02))) for k in K_],blink=D(rend(rm+mo+girl2(g,.2,1.),TC,lid=1.,aon=AO)),t=tum(TC));W1('tc',o);S+=[o['b'][-1]]
# home: drinking, awake; sleepy; blue lips
hr=room('sky','mint',False);gc,cp=cup(g);GG.SMK=.6;GG.FRK=0.
o={};HB=camera(-4,6,560,tuple(np.array(tow(dict(dict(sc=SC,sx=.9),**g),np.array([[0,6.2,.5]]))[0])+np.array([.0,.0,0])))
o['drink']=[D(rend(hr+mo+girl2(gc,k)+cp,HB,aon=AO,red=.5,worry=.1)) for k in(0,.6)]+[D(rend(hr+mo+girl2(gc,.3,1.)+cp,HB,aon=AO,lid=1.,red=.5,worry=.1))]
GG.SMK=1.;o['smile']=D(rend(hr+mo+girl2(g,.2),HB,aon=AO,red=.4,worry=.0));GG.SMK=0.;GG.FRK=.3
gs=dict(g,neck=(16,-10,17));o['sleepy']=[D(rend(rm+mo+girl2(gs,k,1.),face(gs,640),aon=AO,lid=1.,red=.7)) for k in(0,.7)]
lp0=KH.LIPC.copy();KH.LIPC[:]=hx('2c2840 4a4a70 666a98 8488b4 a4aacc c8cee2');o['blue']=D(rend(rm+mo+girl2(g,.4),face(g,900,off=(0,-.02,0)),aon=AO,red=.0));KH.LIPC[:]=lp0;W1('por',o);S+=[o['drink'][0],o['smile'],o['sleepy'][0],o['blue']]
# glass bust, straight in front
P=dict(STP,sc=SC,sx=.90,neck=(0,0,0),waist=(0,0,0),shL=(4,0,-14),shR=(4,0,14),elL=(-10,0,0),elR=(-10,0,0));P['root']=(0,0,0);sk=SKS[0];b=[pose('k_arm',P,sk,'skin','skin'),pose('c_shirt',P,Q['lil'],'cloth','h_shirt'),pose('c_dress',P,Q['lil'],'cloth','h_shirt')]+headp(P,'girl',0.,0.,hair=HRS[1],skin=sk,tie=Q['sun_']);PB=1180.;cb=camera(0,2,PB,(0,.52*SC,0));d=rend(b,cb,aon=AO);n_=nm_(d);k=np.isin(n_,['h_shirt','dress']);o=D(d,'m','e');o['v']=(.25+.6*np.clip(d['N']@LK,0,1)).astype(np.float32)*d['m'];o['nz']=np.abs(d['N'][...,2]).astype(np.float32);o['cl']=k&d['m'];o['s']=PB*SC;W1('bust',o);S+=[o]
cv2.imwrite(ME+'t/p.png',np.concatenate([np.concatenate([s['im'] for s in S[a:a+5]],1) for a in(0,5)],0)[...,::-1])
