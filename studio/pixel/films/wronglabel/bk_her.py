"""her: emerald scarf, long periwinkle dress with a belt. Kitchen, sink, scale, hospital bed"""
import sys;sys.path.insert(0,'/home/claude/px/vid/wronglabel')
from bk_room import *
import ppl
from bedr import _c
SKH=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
EMR=hx('02140e 06261a 0a3c2a 10553a 18704c 288c62 48a87e 74c49c a4dcc0 d2f0e0 f4fcf8')
PER=hx('0e1034 191d52 272e74 384298 4c5abc 6676d6 8596e8 a8b6f2 c8d2f8 e4eafc fafcff')
BLT=hx('2a0a10 481420 6c2030 902e42 b04458 c86474 dc8894 ecacb4 f6ced2 fce8ea ffffff')
WHO['H']=dict(sk=SKH,hj=EMR,dr=PER,sc=.95,sx=.78)
def lse(P,fat,ph=None,amp=0.):
    ys=np.linspace(.640,-.86,110);th=np.linspace(0,2*np.pi,110,endpoint=False);R_=[]
    for y in ys:
        g=1+.34*fat*float(np.exp(-((y-.10)/.34)**2))+.12*fat
        rx=np.interp(y,[-.86,-.4,0,.10,.17,.24,.35,.5,.56,.60,.64],[.290,.246,.222,.196,.172,.186,.200,.196,.168,.112,.04]);rz=np.interp(y,[-.86,-.4,0,.10,.17,.24,.4,.5,.56,.60,.64],[.240,.204,.176,.150,.134,.146,.158,.140,.120,.092,.05]);lo=ss_(np.array(y),.10,-.7)
        fold=(.015*np.sin(th*9+y*3)+.009*np.sin(th*17-y*5))*(lo+.12)+(.010*np.sin(th*13+y*9)*np.exp(-((y-.17)/.10)**2))*(1-fat)
        R_.append(np.stack([(rx*g+fold)*np.sin(th),np.full_like(th,y),(rz*g+fold)*np.cos(th)-.015],1))
    def tr(v):
        q=dict(P);w=np.array(P.get('waist',(0,0,0)),float);u=v.copy();k=ss_(v[:,1],.0,.30)[:,None];j=np.array(J['waist']);u=u*(1-k)+((u-j)@rot(*w).T+j)*k;return P['sc']*(u@rot(*P['rroot']).T)+np.array(P['root'],float)
    m=loft(R_);v=np.asarray(m.vertices);o=[(trimesh.Trimesh(tr(v),m.faces,process=False),v,None,'cloth','robe')]
    g=1+.34*fat*float(np.exp(-((.17-.10)/.34)**2))+.12*fat;B=[]
    for y,e in((.145,.004),(.150,.014),(.190,.014),(.195,.004)):
        drop=-.020*(1-fat);yy=y;rx=float(np.interp(yy,[.10,.17,.24],[.196,.172,.186]));rz=float(np.interp(yy,[.10,.17,.24],[.150,.134,.146]));B.append(np.stack([(rx*g+e+.008)*np.sin(th),y+drop*np.cos(th),(rz*g+e+.008)*np.cos(th)-.015],1))
    b=loft(B);v=np.asarray(b.vertices);o.append((trimesh.Trimesh(tr(v),b.faces,process=False),v,BLT,'gloss','belt'))
    z=.140*g+.020-.015;bk=cat(rbox(-.034,.034,.130,.166,z,z+.012,.005,2));bv=np.asarray(bk.vertices)-np.array([0,.020*(1-fat)-.018*fat*0,0]);bv[:,1]+=.02;o.append((trimesh.Trimesh(tr(bv),bk.faces,process=False),None,PC['yel'],'gloss','buckle'));return o
def HER(P,fat=0.,nm='H'):
    w=WHO['H'];P=dict(dict(sc=w['sc'],sx=w['sx'],twL=110.,twR=-110.,rroot=(0,0,0),root=(0,0,0)),**P);dr=w['dr']
    R=[pose('f_skin',P,w['sk'],'skin','fskin'),pose('f_hijab',P,w['hj'],'cloth','hijab'),armcut('h_skinc',P,w['sk'],'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,dr,'cloth',lambda c:c[:,1]>-9),khim(P,w['hj'],'khim')]
    for q in lse(P,fat):R.append(q[:2]+(dr if q[2] is None else q[2],)+q[3:])
    m=RAW['b_tee'];q=trimesh.Trimesh(np.asarray(m.vertices),m.faces[m.triangles_center[:,1]>.515],process=False);v=np.asarray(q.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),q.faces,process=False),v,dr,'cloth','yoke'))
    for s in(-1,1):
        b=rbox(s*.085-.045,s*.085+.045,-.905,-.845,-.09,.15,.025,3);R.append((trimesh.Trimesh(P['sc']*(np.asarray(b.vertices)@rot(*P['rroot']).T)+np.array(P['root'],float),b.faces,process=False),None,PC['white'],'x','shoe'))
    return R
KPL=[((-3.0,2.6,2.6),4.0,.30),((2.2,1.9,.4),2.4,.12)]
def snap_(parts,cam,w=300,h=520,aon=10,face=None,L=((.40,.36,.32),(.62,.42,.22),(.56,.52,.62)),pls=KPL,keep=True):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls)
    if face is not None:paint(d,**dict(dict(o=1.,mouth=0.,brow=-.3,who='fskin',bd=False,gaze=0.,gy=0.),**face))
    return litp(d,L[0],L[1],L[2])
# ------------------------------------------------ the kitchen: pistachio tiles, butter cupboards, shelves that are full
PIS=hx('3a1620 5a2630 7e3c42 a05654 bc726a d09084 e2ae9e f0cab8 f8e0d2 fdf2ea ffffff');BUT=hx('0a2a2c 103e40 1a5656 28706c 3c8a82 58a498 7cbcae a2d2c4 c6e4d8 e4f4ec fafffc')
TOP=hx('2a2028 44343e 624c56 826872 a0868c bca4a4 d4c0ba e6d8ce f4ece2 fffaf4 ffffff');BRD=hx('3a1606 5e280c 884414 ae6420 cc8434 e2a456 f0c07e f8d8a8 fdecd0 fff8ea ffffff')
def jar(x,y,z,r,h,pal,col):
    a=lathe([(.001,0),(r*.9,0),(r,.02),(r,h*.78)],28,None,(x,y,z));c=lathe([(r*.86,h*.78),(r*.90,h*.79),(r*.90,h),(.001,h)],28,None,(x,y,z));return [(a,None,pal,'gloss','jar'),(c,None,col,'gloss','lid')]
def kitchen():
    F=-.915;Z=-1.05;P=[(BX(-3,3,F-.05,F,-1.6,7),None,TOP,'floor','floor'),(BX(-3,3,F,3,Z-.1,Z),None,PIS,'wall','wall')]
    T=[]                                                   # small tiles between counter and shelf
    for i in range(-14,15):
        for j in range(5):x=i*.145+(j%2)*.0725;y=.06+j*.108;T.append(rbox(x+.004,x+.141,y+.004,y+.104,Z-.01,Z+.012,.006,2))
    P.append((cat(*T),None,PC['cream'],'gloss','tiles'))
    P.append((cat(rbox(-1.75,1.02,F+.08,-.03,Z,-.50,.012,2)),None,BUT,'x','cab'));P.append((cat(*[rbox(x+.02,x+.44,F+.12,-.20,-.505,-.485,.012,2) for x in(-1.75,-1.29,-.83,-.37,.09,.55)]+[rbox(x+.02,x+.44,-.18,-.06,-.505,-.485,.012,2) for x in(-1.75,-1.29,-.83,-.37,.09,.55)]),None,BUT,'x','door'));P.append((cat(*[ball((x+.23,-.12,-.475),(.016,.016,.016)) for x in(-1.75,-1.29,-.83,-.37,.09,.55)]+[ball((x+.38,-.28,-.475),(.016,.016,.016)) for x in(-1.75,-1.29,-.83,-.37,.09,.55)]),None,PC['yel'],'gloss','knob'))
    P.append((rbox(-1.78,1.05,-.03,.02,Z,-.46,.012,2),None,TOP,'gloss','worktop'))
    P.append((cat(rbox(-.98,-.42,.004,.032,-.95,-.55,.02,3)),None,PC['white'],'gloss','sinkr'));P.append((cat(rbox(-.94,-.46,.020,.036,-.91,-.59,.02,3)),None,PC['grey'],'x','sinkh'));tp=[(-.70,.02,-1.0),(-.70,.30,-1.0),(-.70,.36,-.95),(-.70,.36,-.86),(-.70,.32,-.82)];P.append((cat(*[cyl(a,b,.018,12) for a,b in zip(tp,tp[1:])],*[ball(q,(.018,)*3) for q in tp]),None,PC['white'],'gloss','tap'))
    # fridge
    P.append((cat(rbox(1.08,1.75,F+.03,.30,Z,-.38,.04,4),rbox(1.08,1.75,.32,.92,Z,-.38,.04,4)),None,PC['rose'],'gloss','fridge'));P.append((cat(cyl((1.15,-.35,-.35),(1.15,.18,-.35),.014),cyl((1.15,.42,-.35),(1.15,.72,-.35),.014)),None,PC['white'],'gloss','fh'))
    # two shelves, packed
    P.append((cat(*[rbox(-1.7,.98,y-.035,y,Z,Z+.26,.008,2) for y in(.72,1.12,1.50)]),None,BRD,'wood3','shelf'))
    r=np.random.default_rng(5);C=[PC['oran'],PC['red'],PC['yel'],PC['green'],PC['white'],PC['rose'],BRD,PC['teal'],PC['blue']]
    for y in(.72,1.12,1.50):
        x=-1.62
        while x<.92:
            k=r.integers(5);w=r.uniform(.055,.085)
            if k<3:P+=jar(x+w,y,Z+.14,w,r.uniform(.17,.29),C[r.integers(len(C))],C[r.integers(len(C))]);x+=2*w+.02
            elif k==3:h=r.uniform(.2,.30);P.append((rbox(x,x+.15,y,y+h,Z+.05,Z+.22,.012,2),None,C[r.integers(len(C))],'x','boxx'));P.append((rbox(x+.02,x+.13,y+h*.30,y+h*.68,Z+.215,Z+.226,.004,2),None,PC['cream'],'x','boxl'));x+=.17
            else:
                P.append((cat(*[lathe([(.001,0),(.05,0),(.085,.045),(.08,.045),(.001,.02)],24,None,(x+.09,y+.026*j,Z+.14)) for j in range(4)]),None,C[r.integers(len(C))],'gloss','bowls'));x+=.20
    # counter: fruit, bread, cheese, a tray of cakes
    P.append((lathe([(.001,0),(.07,0),(.09,.02),(.19,.10),(.20,.115),(.18,.10),(.001,.05)],40,None,(.20,.02,-.72)),None,PC['blue'],'gloss','bowl'))
    for i in range(11):a=i*2.4;rr=.045*math.sqrt(i);P.append((ball((.20+rr*math.cos(a),.135+.05*(i<4)+.02*(i%2),-.72+rr*math.sin(a)*.8),(.052,.050,.052)),None,(PC['oran'],PC['red'],PC['green'])[i%3],'gloss','fruit'))
    for i in range(3):P.append((ball((-.16+.0*i,.065+.0*i,-.62-.11*i),(.17,.045,.05)),None,BRD,'x','bag'))
    P.append((rbox(.50,.96,.02,.04,-.86,-.56,.01,2),None,PC['white'],'gloss','tray'))
    for i in range(8):P.append((cat(cyl((.56+.11*(i%4),.04,-.78+.16*(i//4)),(.56+.11*(i%4),.085,-.78+.16*(i//4)),.042,18)),None,BRD,'x','cake'));P.append((ball((.56+.11*(i%4),.095,-.78+.16*(i//4)),(.044,.034,.044)),None,(PC['rose'],PC['cream'])[i%2],'x','ice'))
    P.append((rbox(-1.55,-1.12,.02,.30,-.98,-.66,.03,3),None,PC['red'],'gloss','toaster'));P.append((cat(rbox(-1.48,-1.19,.29,.40,-.90,-.86,.03,3),rbox(-1.48,-1.19,.29,.40,-.79,-.75,.03,3)),None,BRD,'x','toast'))
    return P
CW=camera(-10,7,150,(-.18,.22,0));CM=camera(-8,3,330,(.0,.50,0));CS=camera(-14,9,190,(-.62,.16,-.2));CF=camera(0,4,150,(0,-.02,0));CH_=camera(-8,6,212,(.02,.20,0))
ST=dict(shL=(-5,0,-13),shR=(-5,0,13),elL=(-14,0,0),elR=(-14,0,0),waist=(4,0,0),neck=(6,0,0))
mixP=lambda a,b,k:{q:(tuple(lp(np.array(a.get(q,(0,0,0)),float),np.array(b.get(q,(0,0,0)),float),k)) if not np.isscalar(a.get(q,b.get(q))) else lp(float(a.get(q,0.)),float(b.get(q,0.)),k)) for q in set(a)|set(b)}
def cach(n,f):
    p=A_+n+'.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    r=f();pickle.dump(r,open(p,'wb'));return r
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;a=4 if q else 12;B=dict(sc=.95,sx=.78,twL=110.,twR=-110.)
    if 'kit' in A:
        K=kitchen();o={}
        for n,c in(('w',CW),('s',CS)):d=snap_(K,c,aon=a+2);o[n]=dict(im=d['im'],m=d['m'])
        d=snap_(K,CM,aon=a);o['m']=dict(im=d['im'],m=d['m']);d=snap_(K,CH_,aon=a);o['h']=dict(im=d['im'],m=d['m']);sv('kit',o);look([o['w'],o['s'],o['m']],'kit.png',1.6)
    if 'tab' in A:
        P0=dict(B,**dict(ST,rroot=(0,14,0)));P1=cach('mouth',lambda:reach(P0,(-.012,.652,.082),'R',across=(.45,.75,-.1),dn=.4));o=[];KK=(0,.35,.65,.85,1.) if not q else (0,1.)
        for k in KK:
            P=mixP(P0,P1,k);P=dict(P,neck=(6-10*k,0,0));d=snap_(HER(P),CM,aon=a,face=dict(mouth=.75*ss_(np.array(k),.6,.95),brow=.1));h=hpt(P,'R');t=_c*np.array([1,1,1]);tp=t[t[:,1]<np.quantile(t[:,1],.10)].mean(0);f=poser(P)(tp[None],'h_skinc')[0];d['tip']=tuple(float(v) for v in proj(CM,f[None])[0,:2]);o.append(d)
        d=snap_(HER(dict(P0,neck=(-4,0,0))),CM,aon=a,face=dict(mouth=0,brow=.1,o=.05));o.append(d);sv('tab',o);look(o,'tab.png',1.2)
    if 'full' in A:
        o=[snap_(HER(dict(B,**ST),f),CF,aon=a,w=200,h=320,face=dict(brow=-.2-.6*(1-f))) for f in((.5,.4,.3,.2,.1,0) if not q else (.5,0))];sv('full',o);look(o,'full.png',1.6)
        P=dict(B,**dict(ST,waist=(13,0,0),neck=(20,10,4),root=(0,0,0),rroot=(0,8,0)));P=hands_(P,R=((-.03,.17,.19),(.8,-.2,.5),(0,-.2,-1)),L=((.05,.15,.20),(-.8,-.2,.5),(0,-.2,-1)));o=[snap_(HER(dict(P,neck=(20+n,10,4))),CH_,aon=a,face=dict(brow=-1.,o=e)) for n,e in((0,.8),(0,.05),(3,.8))];sv('hung',o);look(o,'hung.png',1.3)
    if 'sink' in A:
        S0=dict(B,**dict(ST,root=(-.72,0,-.12),rroot=(0,150,0),waist=(38,0,0),neck=(20,0,0)));S0=cach('sinkp',lambda:hold(hold(S0,np.array([-.44,.05,-.50]),'L',down=(0,-.4,-1)),np.array([-1.0,.05,-.50]),'R',down=(0,-.4,-1)))
        o=[snap_(HER(dict(S0,waist=(38+w,0,0),neck=(20+n,0,0))),CS,aon=a) for w,n in((0,0),(5,8),(9,16))];sv('sink',o);K=pickle.load(open(A_+'kit.pkl','rb'))['s'] if os.path.exists(A_+'kit.pkl') else None
        if K is not None:
            c=[]
            for d in o:i=K['im'].copy();i[d['m']]=d['im'][d['m']];c.append(dict(im=i,m=d['m']|True))
            look(c,'sink.png',1.4)
