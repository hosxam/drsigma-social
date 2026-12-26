"""the corner shop in morning sun, the man, his bag"""
from man import *
FO=.925
def lathe(pr,n=40,c=(0,0,0)):
    th=np.linspace(0,2*np.pi,n,endpoint=False);m=loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]);return trimesh.Trimesh(np.asarray(m.vertices)+np.array(c),m.faces,process=False)
P=[]
def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
A(cat(BX(-3,.70,0,3.6,-.1,0),BX(1.55,3,0,3.6,-.1,0),BX(.70,1.55,2.15,3.6,-.1,0)),'teal','x','wall')
A(grid(lambda u,v:(lp(-3,3,u),0,lp(-.1,5,v)),50,80),'cob','x','pave')
A(cat(BX(-3,.62,0,.10,0,.03),BX(1.63,3,0,.10,0,.03)),'linen','x','plinth')
# door: glass, dark inside, frame
A(cat(BX(.62,.70,0,2.2,-.08,.05),BX(1.55,1.63,0,2.2,-.08,.05),BX(.62,1.63,2.12,2.2,-.08,.05)),'linen','x','frame');A(BX(.70,1.55,0,2.12,-.5,-.45),'navy','x','inside');A(cat(BX(.70,.76,.02,2.12,-.05,-.01),BX(1.49,1.55,.02,2.12,-.05,-.01),BX(.70,1.55,.02,.55,-.05,-.01),BX(.70,1.55,2.06,2.12,-.05,-.01)),'saff','x','door')
# awning
def aw(u,v):x=lp(-3,3,u);return (x,2.72-.42*v-.05*np.sin(v*3.1),.02+.95*v)
A(grid(aw,241,20),'white','x','awn')
def val(u,v):x=lp(-3,3,u);return (x,2.30-.17*v*(.55+.45*abs(np.sin(x/.24*np.pi+.0))),.97+.02*v)
A(grid(val,481,8),'white','x','awn')
# fruit stand: two steps of crates
def crate(x0,x1,y,z,tilt=-22,h=.15,dz=.40):
    s=[BX(x0,x1,0,.012,0,dz)]+[BX(x0,x1,a,a+.055,zz,zz+.014) for a in(.01,.085) for zz in(0,dz)]+[BX(xx,xx+.014,a,a+.055,0,dz) for a in(.01,.085) for xx in(x0,x1-.014)];m=cat(*s);R=rot(-tilt,0,0);return trimesh.Trimesh(np.asarray(m.vertices)@R.T+[0,y,z],m.faces,process=False),(lambda q:np.asarray(q)@R.T+[0,y,z])
r=np.random.default_rng(2);FR={'orng':[],'butter':[],'bottle':[],'rose':[]}
def fill(x0,x1,f,k,rad):
    n=int((x1-x0-.04)/(rad*1.95));m=int(.38/(rad*1.9))
    for j in range(m):
        for i in range(n):
            c=f([[x0+.02+rad+(i+.5*(j%2)*.7)*(x1-x0-.04-2*rad)/max(1,n-1)*(.94),.075+r.uniform(0,.03)+.02*(j%2),.035+rad*.8+j*(.34-rad)/max(1,m-1)]])[0];FR[k].append(ball(c,(rad,rad*(.94 if k!='butter' else .82),rad)))
W=[]
for i,(x0,x1,k,rad) in enumerate(((-1.30,-.72,'butter',.040),(-.70,-.12,'orng',.046),(-.10,.48,'bottle',.043))):
    m,f=crate(x0,x1,.72,.16,-24);W.append(m);fill(x0,x1,f,k,rad)
for i,(x0,x1,k,rad) in enumerate(((-1.30,-.72,'rose',.044),(-.70,-.12,'bottle',.043),(-.10,.48,'orng',.046))):
    m,f=crate(x0,x1,.36,.50,-20);W.append(m);fill(x0,x1,f,k,rad)
A(cat(*W),'saff','wood3','crate');A(cat(BX(-1.32,.50,0,.70,.02,.16),BX(-1.32,.50,0,.32,.16,.50)),'slate','x','stand')
for k,L in FR.items():A(cat(*L),K[k] if k!='rose' else hx('3a040a 5e0a12 86121c ae1e26 d03430 e85244 f67a62 fca488 ffcab4 ffe8da ffffff'),'gloss','fruit')
#A(cat(cyl((-.41,1.05,.30),(-.41,1.42,.30),.007,6),rbox(-.60,-.22,1.36,1.60,.29,.31,.008,2)),'linen','x','tag')
CAM=camera(9,10,150,(-.10,1.36,.6))
PLS=[((-2.6,4.6,4.4),7.,.12),((1.1,1.6,.6),.5,.4)]
def look(d,cam=CAM,man=False):
    a=lay(d,(.40,.42,.60),[(.60,.50,.28),(.30,.20,.08)],[1.5,1.2]).astype(float);X=d['X'];x,y,z=X[...,0],X[...,1],X[...,2]
    k=pick(d,'wall')
    if k.any():
        q=.115;u,v=x/q,y/q;g=(np.abs(u-np.round(u))<.055)|(np.abs(v-np.round(v))<.055);t=((np.floor(u)*7+np.floor(v)*13)%6)/6;a[k]*=(.86+.24*t[k])[:,None];uu,vv=u-np.floor(u)-.5,v-np.floor(v)-.5;s=(np.floor(u)+np.floor(v))%4==0;st=k&s&(np.abs(uu)+np.abs(vv)<.30);a[st]=a[st]*.35+np.array([250,226,176])*.55*(d['v'][st][:,None]+.45);a[k&g]*=.62
    k=pick(d,'pave')
    if k.any():
        q=.42;f=(np.floor(z/q)%2)*.5;e=(np.abs(x/q+f-np.round(x/q+f))<.022)|(np.abs(z/q-np.round(z/q))<.03);c=((np.floor(x/q+f)*5+np.floor(z/q)*11)%7)/7;a[k]*=(.92+.20*c[k])[:,None];a[k&e]*=.62
    k=pick(d,'awn')
    if k.any():s=np.floor(x/.24)%2==0;a[k&s]=np.clip(a[k&s]*np.array([1.05,.60,.16]),0,255)
    k=pick(d,'fruit');g=a[k].mean(-1,keepdims=True);a[k]=np.clip(g+(a[k]-g)*2.1+np.array([14,4,-10]),0,255)
    k=pick(d,'inside');a[k]=a[k]*.5+np.array([30,20,16])
    return a
def shoot(L,cam=CAM,op=1.,**k):
    d=render(L,cam,aon=k.pop('aon',14),aol=.35,edge=.03,pls=PLS,**k);a=look(d,cam)
    if pick(d,'skin').any():a=paint(d,a,op)
    d['a']=np.clip(a,0,255).astype(np.uint8);return d
def ov(L,**k):
    d=shoot(L,**k);ys,xs=np.nonzero(d['m']);w=d['m'].shape[1];h=d['m'].shape[0];b=(max(0,xs.min()-1),max(0,ys.min()-1),min(w,xs.max()+2),min(h,ys.max()+2));c=(slice(b[1],b[3]),slice(b[0],b[2]));return dict(im=d['a'][c],m=d['m'][c],o=(b[0],b[1]),v=(d['v'][c]*255).clip(0,255).astype(np.uint8),man=pick(d,'skin','hair','brow','trou','boot','shirt','slv','vest','glass','inner')[c])
# bag
def bag(o,sw=0.,fall=0.):
    """striped carrier; origin = bottom centre; sw = swing deg; fall 0..1 tips over"""
    def f(u,v):
        a=u*2*np.pi;y=.34*v;c,s=np.cos(a),np.sin(a);R=(np.abs(c)**4+np.abs(s)**4)**-.25;w=.155+.012*np.sin(v*3)+.006*np.sin(a*5+v*9);q=.085+.02*np.sin(v*2.6)+.006*np.cos(a*7+v*7);return (c*R*w,y,s*R*q)
    b=grid(f,70,20);bot=grid(lambda u,v:tuple(np.array(f(u,0))*[v,1,v]),70,4);h=[]
    for s in(-1,1):p=[np.array([lp(-.07,.07,u),.33+.17*np.sin(u*np.pi)**.6,s*.05*(1-.7*np.sin(u*np.pi))]) for u in np.linspace(0,1,14)];h+=[cyl(p[i],p[i+1],.006,6) for i in range(13)]
    fr=cat(*[ball((x,.35,z),(.045,.044,.045)) for x,z in((-.09,.0),(.0,.02),(.09,-.01))]);gr=cat(*[cyl((.05+.01*i,.30,-.03+.012*i),(.10+.035*i,.56-.02*i,-.05+.03*i),.010+.002*(i%2),6) for i in range(5)])
    R=rot(0,24,sw+82*fall);T_=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(o)+[0,.085*np.sin(fall*1.57),0],m.faces,process=False);L=[(cat(b,bot),'white','cloth','bag'),(cat(*h),'saff','x','hnd')]
    if fall<.2:L+=[(fr,'orng','gloss','fruit')]
    L+=[(gr,'bottle','x','leek')];return [(T_(m),np.asarray(m.vertices),K[p],s,n) for m,p,s,n in L]
def bagpaint(d,a):return a
_look=look
def look(d,cam=CAM,man=False):
    a=_look(d,cam);k=pick(d,'bag')
    if k.any():s=k&(np.floor(d['A'][...,1]/.045)%2==0);a[s]=np.clip(a[s]*np.array([.30,.62,1.05]),0,255)
    return a
# poses ------------------------------------------------------------
MX,MZ=.22,1.25;RY=-66
B0=dict(root=(MX,FO,MZ),rroot=(0,RY,0))
STAND_=dict(B0,shL=(4,0,-12),shR=(4,0,12),elL=(-16,0,0),elR=(-16,0,0),neck=(5,0,0),waist=(3,0,0),hipL=(3,0,-3),hipR=(-4,0,3))
def gnd(P):
    P=dict(P);r=np.array(P['root'],float);f=poser(P);lo=f(np.asarray(RAW['h_boot'].vertices,float),'h_boot')[:,1].min();r[1]-=lo;P['root']=r;return P
BENT=gnd(dict(B0,shL=(-24,0,-6),elL=(-14,0,0),waist=(58,0,0),neck=(-14,0,0),hipL=(-52,0,-4),hipR=(-42,0,4),knL=(58,0,0),knR=(52,0,0),anL=(-14,0,0),anR=(-18,0,0),rroot=(16,RY,0)))
def bk(P,x=.07,y=.17,z=-.155):return poser(P)(np.array([[x,y,z]]),'vest')[0]
BGX=(-.42,0,1.42)
def fr(k,j):
    """k lift 0..1 ; j hand to the back 0..1"""
    P=gnd(mix(BENT,dict(BENT,waist=(46,0,0),hipL=(-40,0,-4),hipR=(-30,0,4),knL=(44,0,0),knR=(40,0,0),neck=(-20,0,0)),k));h=np.array(BGX)+[0,.50+.16*k,0];P=reach_(P,-1,h,(-60,-4,-12,0));return P
def pain(q=0.):
    P=gnd(dict(BENT,waist=(30+2*q,0,-3),hipL=(-20,0,-4),hipR=(-16,0,4),knL=(26+3*q,0,0),knR=(28+3*q,0,0),neck=(-14-5*q,0,6),rroot=(10,RY,0)));P=reach_(P,1,bk(P),(42,-26,-86,-30),tw=-30.);kn=poser(P)(np.array([[-.14,-.40,.10]]),'h_trou')[0];return reach_(P,-1,kn+np.array([0,.05,0]),(-50,-4,-20,0))

BUST=camera(12,4,760,(MX-.05,FO+.735,MZ))
FRONT=dict(B0,rroot=(0,-14,0),neck=(4,0,-3),shL=(4,0,-10),shR=(4,0,10))
def bust(**k):
    o=[]
    for br,op in((0,1.),(.5,1.),(1.,1.),(.5,.12)):
        Pz=gnd(dict(FRONT,neck=(4+2*br,-4*br,-3)));o.append(ov(man_(Pz),cam=BUST,op=op,**k))
    return o

def sit(q):
    S=dict(root=(MX+.05,.46,MZ),rroot=(0,-52,0),hipL=(-84,0,-8),hipR=(-84,0,8),knL=(82,0,0),knR=(82,0,0),waist=(26+3*q,0,3),neck=(24+3*q,0,8));k=poser(S)(np.array([[.14,-.36,.10],[-.14,-.36,.10],[.0,.80,.12]]),'h_trou');S=reach_(S,1,k[0]+[0,.05,0],(-50,-4,-30,0));S=reach_(S,-1,k[1]+[0,.05,0],(-50,-4,-30,0));return S
BOXS=[(rbox(MX-.16,MX+.28,.0,.40,MZ-.25,MZ+.22,.01,2),None,K['saff'],'wood3','box')]
LEGC=camera(-6,8,410,(MX-.02,.36,MZ))
def legs(k):
    return gnd(dict(STAND_,rroot=(0,-24,0),hipL=(3-22*k,0,-3),hipR=(-4-16*k,0,3+4*k),knL=(4+44*k,0,0),knR=(4+36*k,0,0),anL=(-20*k,0,0),anR=(-16*k,0,0),waist=(3+18*k,0,0)))
if __name__=='__main__':
    t0=time.time()
    if 'test' in sys.argv:
        L=[P+man_(fr(0,0))+bag(BGX),P+man_(pain())+bag(BGX,0,1.),P+BOXS+man_(sit(0))];o=[shoot(x,aon=6)['a'] for x in L]+[shoot(man_(gnd(FRONT)),cam=BUST,aon=6)['a'],shoot(P+man_(legs(1)),cam=LEGC,aon=6)['a']];shw('shop.png',*o,k=1.3)
    else:
        o={};d=shoot(P,aon=18);o['bg']=d['a'];o['wall']=d['m'];o['legbg']=shoot(P,cam=LEGC,aon=14)['a'];print('bg',time.time()-t0,flush=True)
        a,b,c=fr(0,0),fr(1,0),pain(0);b['tw'+'L']=0.;a['twL']=0.
        o['lift']=[ov(man_(gnd(mix(a,b,k)))) for k in np.linspace(0,1,5)];o['hurt']=[ov(man_(gnd(mix(b,c,k)))) for k in (.2,.45,.75)]+[ov(man_(pain(q))) for q in(0,.4,.8,1.)];print('man',time.time()-t0,flush=True)
        s=gnd(STAND_);o['stand']=[ov(man_(gnd(dict(STAND_,neck=(5+2*q,-8*q,0),waist=(3+1.5*q,0,0))))) for q in(0,.33,.66,1.)];o['down']=[ov(man_(gnd(mix(s,a,k)))) for k in np.linspace(.12,1,8)]
        o['bags']=[ov(bag((BGX[0],y,BGX[2]),sw)) for y,sw in((0,0),(.05,3),(.10,-3),(.16,0))]+[ov(bag(BGX,0,f)) for f in(.35,.7,1.)]
        o['sit']=[ov(BOXS+man_(sit(q))) for q in(0,.5,1.)];print('sit',time.time()-t0,flush=True)
        o['bust']=bust();o['legs']=[ov(man_(legs(k)),cam=LEGC) for k in np.linspace(0,1,7)]
        bl=poser(pain(0))(np.array([[.03,.19,-.11]]),'vest');sl=poser(s)(np.array([[.03,.19,-.11]]),'vest')
        o['proj']=dict(back=proj(CAM,bl)[0].tolist(),sback=proj(CAM,sl)[0].tolist(),bag=proj(CAM,np.array([BGX]))[0].tolist());o['cam']=CAM;save('shop',o);print(o['proj'],time.time()-t0)
