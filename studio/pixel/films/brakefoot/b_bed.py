"""her bedroom at night: petrol wall, lattice window with the moon, a round wall light over the bed, saffron quilt"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
from hbase import *
import time;t0=time.time();HERE='/home/claude/px/vid/brakefoot/'
E_=dict(wall=hx('04141c 082230 0c3244 12445a 1a5870 266e88 38869e 549eb2 7cbac8 aad4dc dceef0'),low=hx('1c0a10 341420 502030 6e3040 8a4450 a45c62 bc7878 d09692 e2b6b0 f0d6d0 fcf2ee'),
 saf=hx('2c1404 502406 7c3a08 a8540c cc7414 e49428 f2b24c f8cb78 fce0a6 fff0d2 fffaf0'),lil=hx('1c1236 2e2050 45336e 5e498c 7a64aa 9680c2 b09cd6 c8b8e6 ded2f2 f0eafa ffffff'),
 em=hx('04180e 08281a 0e3e28 145838 1e744a 309060 4eac7a 78c69a a6deba d2f0da f2fcf4'),lin=PL_['linen'],wood=P2['beam'],brass=P2['brass'],dark=P2['dark'],skin=SKW,terr=hx('240806 420f0a 641c10 86301a a84628 c4603c d87e58 e89e7a f4bea0 fcdcc8 fff2e8'))
SC=np.array([-.27,1.00,-1.23]);WZ=-1.32;WX0,WX1,WY0,WY1=.17,.55,.66,1.08
def room4():
    P=[(cat(*[BX(-2.2,2.2,FL_-.05,FL_,z,z+.142) for z in np.arange(WZ,1.9,.15)]),None,P2['plank'],'wood2','floor'),(BX(-2.2,2.2,FL_-.08,FL_-.02,WZ,1.9),None,P2['dark'],'x','gap')]
    cx=(WX0+WX1)/2;r=(WX1-WX0)/2;th=np.linspace(0,np.pi,22);ar=[(cx-r*np.cos(a),WY1+r*np.sin(a)*1.15) for a in th]
    P.append((cat(BX(-2.2,WX0,FL_,3,WZ-.08,WZ),BX(WX1,2.2,FL_,3,WZ-.08,WZ),BX(WX0,WX1,FL_,WY0,WZ-.08,WZ),*[BX(ar[i][0],ar[i+1][0],min(ar[i][1],ar[i+1][1]),3,WZ-.08,WZ) for i in range(21)]),None,E_['wall'],'wall','wall'))
    P.append((cat(*[cyl((ar[i][0],ar[i][1],WZ),(ar[i+1][0],ar[i+1][1],WZ),.030,10) for i in range(21)],cyl((WX0,WY0,WZ),(WX0,WY1,WZ),.03,10),cyl((WX1,WY0,WZ),(WX1,WY1,WZ),.03,10),rbox(WX0-.08,WX1+.08,WY0-.05,WY0,WZ-.05,WZ+.09,.01,2),BX(-2.2,2.2,FL_,FL_+.1,WZ,WZ+.02),BX(-2.2,2.2,1.72,1.77,WZ,WZ+.03)),None,E_['lin'],'x','frame'))
    # lattice in the lower half of the window
    la=[]
    for i in range(-4,9):
        for s in(1,-1):
            a=np.array([WX0+i*.09,WY0]);b=a+np.array([.22*s,.22])
            for q in np.linspace(0,1,8)[:-1]:
                p0=a+(b-a)*q;p1=a+(b-a)*(q+1/7)
                if min(p0[0],p1[0])>WX0 and max(p0[0],p1[0])<WX1:la.append(cyl((p0[0],p0[1],WZ-.03),(p1[0],p1[1],WZ-.03),.007,6))
    la.append(cyl((WX0,WY0+.22,WZ-.03),(WX1,WY0+.22,WZ-.03),.012,8));P.append((cat(*la),None,E_['wood'],'x','latt'))
    # tall bed niche panel behind the head, wall light on it
    P.append((cat(rbox(-.80,.06,FL_,1.40,WZ-.02,WZ+.03,.02,3)),None,E_['low'],'cloth','nic'));P.append((cat(*[BX(x-.004,x+.004,FL_,1.39,WZ+.03,WZ+.034) for x in np.linspace(-.66,-.08,5)]),None,E_['dark'],'x','seam'))
    P.append((lathe([(.13,0),(.13,.04),(.105,.05),(.10,.03)][::-1],44,rot(90,0,0),tuple(SC+[0,0,-.05])),None,E_['brass'],'gloss','lrim'));m=ball(tuple(SC+[0,0,-.01]),(.10,.10,.05));P.append((m,None,E_['lin'],'x','bulb'))
    nx,nz=.80,-.92;P.append((cat(lathe([(.21,0),(.21,.035),(.001,.035)],40,None,(nx,-.13,nz)),cyl((nx,FL_,nz),(nx,-.13,nz),.025),lathe([(.001,0),(.15,0),(.15,.03),(.03,.05)],30,None,(nx,FL_,nz))),None,E_['wood'],'wood3','ntab'))
    P.append((lathe([(.030,0),(.036,.11),(.032,.11),(.028,.01),(.001,.01)],20,None,(nx+.07,-.095,nz+.02)),None,E_['lin'],'gloss','glass'))
    P.append((grid(lambda u,v:(1.6*math.cos(6.2832*u)*v,FL_+.012,.4+.95*math.sin(6.2832*u)*v),90,24),None,E_['low'],'rug','rug'));return P
def bed4():
    P=[q for q in bedp()];o=[]
    for q in P:o.append(q[:2]+({'head':E_['terr'],'pill':E_['lin'],'matt':E_['lin'],'frame':E_['wood']}[q[4]],)+q[3:])
    return o
def herb4(P):
    P=dict(dict(sc=.97,sx=.84,twL=0.,twR=0.),**P);R=[pose('f_skin',P,SKW,'skin','fskin'),pose('f_hijab',P,E_['lil'],'cloth','hijab'),armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,E_['em'],'cloth',lambda c:c[:,1]>-9),bibm(P,E_['lil'],'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,E_['em'],'cloth','top'));return R
SIT0=dict(root=(0,.0,-.12),rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(62,0,0),neck=(14,0,0),shL=(-14,0,-14),shR=(-20,0,12),elL=(-34,-10,0),elR=(-30,10,0),sc=.97,sx=.84)
def solve():
    f=A_+'poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    B=dict(SIT0,waist=(68,0,0),neck=(18,0,0));fp=poser(B);ch=fp(np.array([[.015,.47,.115],[.015,.47,.215]]),'b_tee');n=ch[1]-ch[0];n/=np.linalg.norm(n)
    F=hold2(B,ch[0]+n*.035,'R',(.92,.38,.1),-n);F=dict(F,shL=(-20,0,-10),elL=(-44,-16,0))
    C=dict(SIT0,waist=(54,0,0),neck=(8,0,0));lapp=np.array([0,.10,.34]);C=hold2(C,np.array([-.09,.115,.22]),'R',(.55,-.1,.8),(0,-1,0));C=hold2(C,np.array([.10,.115,.24]),'L',(-.55,-.1,.8),(0,-1,0));pickle.dump((F,C),open(f,'wb'));return F,C
def mids(F,C):
    f=A_+'mids.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o=[];x=np.r_[F['shR'],F['elR'],F['twR']]
    for k in(.35,.70):
        B=dict(mix(F,C,k),sc=.97,sx=.84);t=lp(np.array([.0,.52,.10]),np.array([-.09,.115,.22]),k)+np.array([-.02,.02,.06*math.sin(math.pi*k)]);B=hold2(B,t,'R',(.80,.10,.45),(.05,-.75,-.6),x0=x);x=np.r_[B['shR'],B['elR'],B['twR']];o.append(B)
    pickle.dump(o,open(f,'wb'));return o
CB=camera(-17,17,222,(.13,.36,-.40));CN=camera(-15,10,400,(.02,.60,-.45))
PLB=[((-1.7,1.9,1.5),1.9,.30),((-.35,1.12,.55),1.25,.15),((.9,.95,-1.10),.9,.2)]
def layb(d,cam):
    e=d['e'];o={};pl=d['PL']
    for k,L,c,amb in(('n',pl[0]*1.3,(.46,.54,.80),(.25,.29,.46)),('a',pl[1]*1.75,(1.,1.,1.),(.05,.05,.05)),('m',pl[2]*1.4,(.42,.58,.90),(0,0,.0))):
        a=pal_(d,.16+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([6,5,14])*(k=='n');o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['bulb']=p=='bulb';o['sky']=~d['m'];o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','bib','top']);o['z']=d['z'].astype(np.float32)
    g=lambda q:tuple(float(a) for a in proj(cam,np.array([q]))[0,:2]);o['pt']=dict(bulb=g(SC),win=[g((WX0,WY1+.3,WZ)),g((WX1,WY0,WZ))]);return o
RM=None
def shot4(P,cam,z0=-.02,aon=10,seed=2.,arms=False,face=None,**kw):
    global RM
    if RM is None:RM=room4()+bed4()
    q=quilt1(P,z0,seed,0.,arms,E_['saf']);her=herb4(P);d=render(RM+q+her,cam,aon=aon,aol=.3,edge=.02,pls=PLB);paint(d,**dict(dict(o=1.,mouth=0.,brow=0.,who='fskin',bd=False,gaze=0.,gy=0.),**kw));L=layb(d,cam);f=poser(P);g=lambda p,n:tuple(float(a) for a in proj(cam,f(np.array([p],float),n))[0,:2]);L['pt'].update(chest=g((.01,.46,.12),'b_tee'),head=g((0,.78,.09),'f_skin'));return L
def flatb(o,t=(1.,.25,.2),w=1.):return np.clip(o['n']*1.+o['a']*np.array(t)*w+o['m']*.8,0,255).astype(np.uint8)
def shb(L,f,ts,k=1.5):cv2.imwrite(HERE+'t/'+f,cv2.resize(np.concatenate([flatb(o,t) for o,t in zip(L,ts)],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
LYE=dict(root=(0,.045,-.03),rroot=(-90,0,0),waist=(14,0,0),neck=(22,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0),sc=.97,sx=.84)
RD,BL=(1.05,.26,.20),(.34,.62,1.0)
if __name__=='__main__':
    q='q' in sys.argv;F,C=solve();F=dict(F,shL=C['shL'],elL=C['elL'],twL=C['twL']);print(time.time()-t0,flush=True);n=4 if q else 12
    MD=mids(F,C);M=lambda k:MD[0] if k<.4 else MD[1] if k<.8 else C
    if q:
        L=[shot4(F,CB,aon=n,brow=-.9,mouth=.4),shot4(C,CB,aon=n),shot4(LYE,CB,-.33,aon=n,arms=True,brow=-.8),shot4(F,CN,aon=n,brow=-.9)];shb(L,'bed.png',(RD,BL,RD,RD));print(time.time()-t0,L[0]['pt'])
    else:
        o={};br=lambda k:dict(F,waist=(68+3.*k,0,0),neck=(18-4*k,0,0),shL=(-20,0,-10-3*k))
        o['fear']=[shot4(br(k),CB,aon=n,brow=-.9,mouth=.25+.4*k) for k in(0,.5,1)];print(time.time()-t0,flush=True)
        o['calm']=[shot4(M(k),CB,aon=n,brow=-.9*(1-k),mouth=.3*(1-k),o=1. if k<.7 else .75) for k in(.35,.7,1)];o['blink']=shot4(C,CB,aon=n,o=.05);print(time.time()-t0,flush=True)
        o['lie']=[shot4(LYE,CB,-.33,aon=n,arms=True,brow=-.9,gaze=g) for g in(-.003,.003)]+[shot4(dict(LYE,neck=(22,18,0)),CB,-.33,aon=n,arms=True,brow=-.9)];print(time.time()-t0,flush=True)
        o['near']=[shot4(br(k),CN,aon=n,brow=-.9,mouth=.2+.4*k) for k in(0,.5,1)];o['ncalm']=[shot4(M(k),CN,aon=n,brow=-.9*(1-k),o=1. if k<.7 else .7) for k in(.35,.7,1)];pickle.dump(o,open(A_+'bed.pkl','wb'));print(time.time()-t0)
