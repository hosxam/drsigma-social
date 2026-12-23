"""her evening room, the clinic, the call, the young man"""
from ppl import *
src=open('/home/claude/px/vid/wronglabel/hbase.py').read().split("# ------------------------------------------------ the clinic by day")
exec(src[0]);from ppl import *
C_.update(wall=hx('0c1420 141f2e 1e2d3e 2a3d50 384f63 496378 5e7a8e 7894a4 98b0bc bccdd4 e4ecee'),low=hx('0e0c1c 18152c 241f40 332c56 453c6e 5a4f88 7266a2 8e82ba aca2d0 cec8e4 eeecf6'),tile=hx('1e1218 321e24 4a2e32 644242 7e5854 987068 b28c80 caa89a dec6b8 eee0d6 faf4ee'),bed=hx('2a1810 48291a 6a3e26 8c5836 ac764a c69462 dcb282 ecccaa f6e2cc fcf2e6 ffffff'),wood=hx('160e10 28191a 3e2826 563a32 704e40 8a6650 a48066 bc9c80 d2b89e e6d4c0 f6ece0'))
def legsof(P,dr,nm):a,b=lap(P);return a,b
def SITW(who,P,nm=None):
    """seated, clothed: scarf, loose top, long skirt"""
    w=WHO[who];nm=who if nm is None else nm;P=dict(dict(sc=w['sc'],sx=w['sx'],twL=-60.,twR=60.),**P);R=lady(P,hij=w['hj'],dr=w['dr'],preg=False,feet=False,skn=w['sk'],nm=nm,shoe=PC['tyre']);R=[q for q in R if not q[4].startswith('bib')];R.append(khim(P,w['hj'],'khim'+nm));return [q[:4]+(q[4] if q[4].endswith(nm) else q[4]+nm,) for q in R]
WHO['D']=dict(sk=SKB,hj=TEALH,dr=COAT,sc=.96,sx=.80)
def ov(d,faces):
    m=c=None
    for who,kw in faces:
        d2=dict(d);d2['names']=['fskin' if n==who and who!='skin' else 'skin' if n==who else 'zz' for n in d['names']];paint(d2,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who='skin' if who=='skin' else 'fskin')
        if m is None:m,c=d2['ovm'].copy(),d2['ovc'].copy()
        else:k=d2['ovm'];m|=k;c[k]=d2['ovc'][k]
    d['ovm'],d['ovc']=m,c
def evening(P,cam,aon=10,**f):
    d=render(room_()+ntable()+SITW('H',P),cam,aon=aon,aol=.3,edge=.02,pls=PLN);ov(d,[('fskinH',dict(dict(brow=-.6),**f))]);return layn(d,cam)
HH_=dict(R=((-.035,.150,.27),(.75,-.15,.62),(0,-1,.1)),L=((.045,.165,.25),(-.80,-.15,.55),(0,-1,.1)))
S0=hands_(dict(SITB,neck=(22,6,0),waist=(14,0,0),sc=.95,sx=.78),**HH_)
# ------------------------------------------------ clinic: warm sand wall, plants, window
SW=hx('241a1c 3a2a2a 54403a 6e564c 8a7060 a48a76 bca48e d0bca8 e2d2c0 f0e6da fcf8f2');CB=hx('0c2420 143a34 1e524a 2c6c60 40887a 5ea494 82beae a8d6c6 cceade ecfaf4 ffffff')
def clinic(k,eye=1.,aon=10):
    w=dict(SITB,root=(-.40,MT+.095,0),rroot=(0,48,0),neck=(14,-8,0),waist=(9,0,0),shL=(-14,0,-10),elL=(-54,-14,0),shR=(-14,0,8),elR=(-54,14,0))
    w=hands_(dict(w,sc=.95,sx=.78),**HH_)
    d=dict(SITB,root=(.72,MT+.095,0),rroot=(0,-48,0),neck=(6+5*k,8,5*k),waist=(12+7*k,0,0),shL=(-24-6*k,0,-6),elL=(-46,-20,0),shR=(-24-14*k,0,6),elR=(-46,20,0))
    P=[(BX(-3,3,FLR-.05,FLR,-1.6,3),None,C_['tile'],'floor','floor'),(BX(-3,3,FLR,3,-1.35,-1.25),None,SW,'wall','wall'),(BX(-3,3,FLR,-.04,-1.25,-1.235),None,CB,'x','dado'),(BX(-3,3,-.05,-.01,-1.25,-1.22),None,C_['lin'],'x','rail')]
    P.append((cat(BX(-.98,-.12,.52,1.52,-1.25,-1.21)),None,C_['lin'],'x','wfr'));P.append((cat(BX(-.94,-.57,.56,1.48,-1.212,-1.205),BX(-.53,-.16,.56,1.48,-1.212,-1.205)),None,hx('5a9ac0 6aaace 7ab8da 8ac6e4 9cd2ec b0dcf2 c4e6f6 d6eefa e6f6fc f4fbfe ffffff'),'flatc','pane'))
    P.append((cat(BX(.36,.98,.62,1.46,-1.25,-1.22)),None,C_['wood'],'x','pfr'));P.append((BX(.40,.94,.66,1.42,-1.222,-1.215),None,C_['lin'],'x','poster'))
    P.append((lathe([(.001,0),(.20,0),(.21,.02),(.001,.025)],36,None,(.17,-.20,-.42)),None,C_['wood'],'wood3','rtab'));P.append((cyl((.17,FLR,-.42),(.17,-.2,-.42),.03),None,C_['wood'],'x','rleg'));P.append((lathe([(.001,0),(.07,0),(.09,.14),(.08,.14),(.001,.12)],24,None,(.17,-.18,-.42)),None,PC['oran'],'gloss','pot'))
    r=np.random.default_rng(4);lv=[]
    for i in range(18):
        a=r.uniform(0,6.28);L_=r.uniform(.22,.44);b=r.uniform(.12,.55)
        def f(u,v,a=a,L_=L_,b=b):rr=b*L_*1.6*u**1.6;s=(v-.5)*.06*np.sin(np.pi*min(1,u*.97+.03))**.8;return (.17+rr*np.cos(a)-s*np.sin(a),-.05+u*L_*(1-.35*u*b),-.42+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,14,5))
    P.append((cat(*lv),None,Q['leaf'],'gloss','leaf'))
    for x,s in((-.40,1),(.72,-1)):
        P.append((rbox(x-.26,x+.26,-.17,-.105,-.26,.26,.03,4),None,PC['oran'],'cloth','seat'));P.append((rbox(x-s*.27-.03,x-s*.27+.03,-.10,.42,-.22,.22,.03,4),None,PC['oran'],'cloth','bk'));P.append((cat(*[cyl((x+a*.2,-.15,b*.2),(x+a*.22,FLR,b*.2),.016) for a in(-1,1) for b in(-1,1)]),None,C_['wood'],'x','legs'))
    P+=SITW('H',w)+SITW('D',d)
    r=render(P,camera(0,8,172,(.16,.26,0)),aon=aon,aol=.3,edge=.02,pls=[((-1.9,2.4,2.2),2.6,.32),((-.5,1.2,-.6),1.4,.25)]);ov(r,[('fskinH',dict(o=eye,brow=-.7)),('fskinD',dict(brow=.3))])
    e=r['e'];v=pal_(r,.12+.72*r['v']+.16*np.minimum(r['PL'][0]*1.4,1)+.10*np.minimum(r['PL'][1],1));v=v*(np.array([.72,.68,.70])+q8(np.minimum(r['PL'][0]*1.3,1.2))*np.array([.40,.34,.24]));v[e]=(24,12,18);return np.clip(v,0,255).astype(np.uint8)
# ------------------------------------------------ the call
def phone(P,side='R'):
    c=hpt(P,side);h=poser(P)(np.array([[(-.118 if side=='R' else .118),.752,-.01],[(-.10 if side=='R' else .10),.70,.05]]),'f_skin');a,b=h;u=(b-a)/np.linalg.norm(b-a);m=rbox(-.036,.036,-.075,.075,-.006,.006,.006,3);z=np.array([1. if side=='L' else -1.,0,0])@rot(*P['rroot']).T;z-=u*(z@u);z/=np.linalg.norm(z);x=np.cross(u,z);v=np.asarray(m.vertices);return (trimesh.Trimesh((a+b)/2+v[:,:1]*x+v[:,1:2]*u+v[:,2:]*z,m.faces,process=False),None,PC['tyre'],'gloss','phone')
def caller(who,side,ry,cx,mood,mouth,brow,aon=10,nk=(8,0,0)):
    w=WHO[who];P=dict(root=(0,0,0),rroot=(0,ry,0),waist=(3,0,0),neck=nk,shL=(-6,0,-13),shR=(-6,0,13),elL=(-16,0,0),elR=(-16,0,0),sc=w['sc'],sx=w['sx'],twL=-50.,twR=50.)
    f=A_+f'call_{who}{side}.pkl'
    if os.path.exists(f):P=pickle.load(open(f,'rb'))
    else:s=-1 if side=='R' else 1;P=reach(P,(s*.132,.745,-.005),side,across=(0,1,-.15),dn=.35);pickle.dump(P,open(f,'wb'))
    p=[q for q in W(who,P)[0]]+[phone(P,side)];cam=camera(cx,3,400,(0,.62,0));return shot(p,cam,300,300,(('fskin'+who,dict(mouth=mouth,brow=brow)),),aon=aon,L=mood)
NIGHT=((.50,.56,.86),(.44,.42,.54),(.62,.52,.60));DAYL=((.70,.60,.54),(.78,.58,.36),(.50,.42,.34))
# ------------------------------------------------ the young man
def young(k,aon=10):
    P=dict(root=(0,-.30,0),rroot=(0,24,0),hipL=(-92,0,-8),hipR=(-92,0,8),knL=(88,0,0),knR=(88,0,0),waist=(20+2*k,0,0),neck=(24+3*k,0,0),shL=(-20,0,-6),shR=(-20,0,6),elL=(-50,-22,0),elR=(-50,22,0));K0=hands_(dict(P,waist=(20,0,0),neck=(24,0,0),sc=1.,sx=1.),R=((-.04,.12,.36),(.75,-.15,.62),(0,-1,.1)),L=((.05,.135,.34),(-.80,-.15,.55),(0,-1,.1)));P=dict(K0,waist=P['waist'],neck=P['neck'])
    HOO=hx('0a1220 121e32 1c2c46 28405e 385678 4c6e92 688aac 8aa8c4 b0c6da d6e2ec f6fafc');p=man(P,'shirt','jean',SKH,'hairp');p=[(q[0],q[1],HOO,q[3],q[4]) if q[4]=='h_shirt' else q for q in p]
    hd=grid(lambda u,v:((.118+.036*math.cos(v*6.2832))*math.sin(u*6.2832),.640+.030*math.sin(v*6.2832)+.02*-math.cos(u*6.2832)-.02,(.122+.036*math.cos(v*6.2832))*math.cos(u*6.2832)-.02),60,20);p.append((trimesh.Trimesh(poser(P)(np.asarray(hd.vertices),'b_tee'),hd.faces,process=False),None,HOO,'cloth','hood'))
    for s in(-1,1):p.append((trimesh.Trimesh(poser(dict(P))(np.asarray(RAW['m_slv'].vertices,float),'m_slv'),RAW['m_slv'].faces,process=False),None,HOO,'cloth','slv'))
    p.append((cat(rbox(-1.2,1.2,-.47,-.40,-.34,.24,.02,2),rbox(-1.2,1.2,-.72,-.47,-.30,.20,.02,2)),None,PC['conc'],'wall','step'))
    return shot(p,camera(0,8,255,(.0,.10,0)),300,400,(('skin',dict(brow=-.7,bd=False)),),aon=aon,L=((.44,.50,.72),(.46,.50,.66),(.60,.44,.40)))
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;a=4 if q else 12
    if 'eve' in A:
        o=[evening(S0,CWD,a),evening(dict(S0,neck=(26,6,0),waist=(16,0,0)),CWD,a,o=.05)]+[evening(dict(S0,neck=(4,0,0)),CWD,a,o=e) for e in(1.,)];sv('eve',dict(o=o,win=[[tuple(float(b) for b in proj(cam,np.array([(x,y,WB)]))[0,:2]) for x,y in((WXA,WYB+.3),(WXB,WYA))] for cam in(CWD,CMD)]));showl(o,'t/eve.png')
    if 'clin' in A:o=[clinic(k,e,a) for k,e in((0,1),(.5,1),(1,1),(1,.05))];sv('clin',o);cv2.imwrite(HERE+'t/clin.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    if 'call' in A:
        o=dict(her=[caller('H','R',24,0,NIGHT,m,-.8,a,(10,0,0)) for m in(0,.35)],doc=[caller('D','L',-24,0,DAYL,m,.3,a) for m in(0,.45)]);sv('call',o);look(o['her']+o['doc'],'call.png',1.4)
    if 'young' in A:o=[young(k,a) for k in(0,1)];sv('young',o);look(o,'young.png')
