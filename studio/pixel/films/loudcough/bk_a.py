"""our pool cleaner and his places: pump-room door, pump room, pool deck, outdoor close-ups"""
import sys
from eng import *
import room
from bedr import reach
Qk='q' in sys.argv;AON=4 if Qk else 12;W0=sys.argv[1:]
COB=hx('060a2a 0c1444 142264 1e3488 2a48aa 3c60c8 5880de 7ea2ee a8c4f8 d0e0fc f2f8ff')
GTR=hx('16181c 22262c 30363e 424a54 566070 6c788a 8692a4 a2aebe bec8d4 dbe2ea f4f7fa')
CONC=hx('0c1420 162230 223244 30465a 425c72 587488 728e9e 90a8b2 b0c2c8 d0dcde eef4f4');PVC=hx('2c3448 464f68 646e88 848ea6 a2acc0 bec6d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff')
TNK=hx('041a26 08303e 0c4a5a 126678 1c8496 30a2b0 56bec6 84d4d8 b0e6e6 d8f4f2 ffffff');RED=hx('2a0408 500a10 7c121a a81e26 cc3032 e64c44 f47460 fca088 fec8b4 ffe6dc ffffff')
STE=hx('0a1220 141f32 203048 2e4460 3f5a7a 547394 708eac 92acc4 b4c8d8 d6e2ea f6fafc');WTI=hx('1c2c3c 2c4456 406072 587c8e 7498a6 90b0ba accac9 c6dcd8 deecE6 f0f8f2 ffffff'.lower())
LEAF=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0');OCR=hx('3a1408 5e220c 883612 b04e1a d06a26 e88a38 f6aa54 fcc87c fee0a8 fff2d4 fffcf0')
P2['hair']=DARKH
def collar(P,pal,nm='shirt',low=.545,y1=.650):
    def f(u,v):
        a=u*2*math.pi;y=lp(y1-.012*math.cos(a),low+.03*max(0,math.cos(a)),v);Y_=[.55,.575,.60,.625,.65,.67];rx=np.interp(y,Y_,[.225,.212,.184,.138,.092,.084]);rz=np.interp(y,Y_,[.112,.114,.112,.108,.102,.100]);return (rx*math.sin(a),y,rz*math.cos(a)-.014)
    b=grid(f,110,24);v=np.asarray(b.vertices,float);Z=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z,shR=Z,elL=Z,elR=Z))(v,'b_tee'),b.faces,process=False),v,pal,'cloth',nm)
def trouc(P,tr):
    m=RAW['h_trou'];v=np.asarray(m.vertices,float);f=m.faces[m.triangles_center[:,1]<.0];return (trimesh.Trimesh(poser(P)(v,'h_trou'),f,process=False),v,tr,'cloth','trou')
def thin(d,p):
    A=d['A'];h,w=p.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];k=(p=='skin')&d['ovm']&(d['ovc'].max(-1)<95)&(A[...,1]<.80)&((np.abs(A[...,0])>.031)|(A[...,1]<.722))&(b>.60);d['ovm'][k]=False
def him(P,shirt=COB,tr=GTR):
    return [collar(P,shirt),pose('h_skinc',P,SKD,'skin','skin'),pose('h_hair',P,DARKH,'hair','hair'),pose('h_brow',P,DARKH*.5,'x','brow'),trouc(P,tr),pose('h_boot',P,BOOTS,'gloss','boot'),pose('b_tee',P,shirt,'cloth','shirt')]
MAN=['skin','hair','brow','trou','boot','shirt','hem']
def sh(ps,cam,pls,face=None,W_=None,aon=None,w=300,h=520,edge=.02,tears=0,mask=False,bd=True):
    d=render(ps,cam,w,h,aon=AON if aon is None else aon,aol=.3,edge=edge,pls=pls);nm=np.array(d['names']+['']);p=nm[d['pid']]
    if face is not None:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=bd),**face));A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];sk=(p=='skin')&(z>.02)
        if bd:thin(d,p)
        if tears:
            for s in(-1,1):
                e=(x-s*.0325)*s;k=sk&(np.abs(y-.8095)<.0125)&(np.abs(e)<.020)&(d['ovc'].max(-1)>200);d['ovc'][k]=(246,170,160);b8=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];k=sk&~d['ovm']&(b8<1.15-(((y-.806)/.017)**2+(e/.026)**2)**1.);d['ovm']|=k;d['ovc'][k]=(206,104,84)
        if mask:
            dy=y-.742;dx=x/.052;r=np.hypot(dx,dy/np.where(dy>0,.050,.054));k=(p=='skin')&(z>.0)&(r<1);v=np.clip(.30+.55*np.clip(d['N']@LK,0,1)+.18*(np.abs(r-.45)<.07),0,.99);C=hx('1a5a50 2c7c6e 46a08e 6cc0ac 98dac8 c6f0e2 f0fffa');d['ovm']|=k;d['ovc'][k]=C[np.clip(np.floor(v*7+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,6).astype(int)][k];k=(p=='skin')&(r>=.93)&(r<1.06)&(z>-.01);d['ovm']|=k;d['ovc'][k]=(12,54,52);k=np.isin(p,['skin','hair'])&(z<.05)&(np.abs(y-.752-.10*np.clip(.05-z,0,.1))<.0042)&(np.abs(x)>.040);d['ovm']|=k;d['ovc'][k]=(196,240,226)
    im=lit(d) if W_ is None else lit(d,W_);return dict(e=[(lambda q:tuple(int(i) for i in np.unravel_index(np.argmin(q),q.shape))[::-1])(np.hypot(d['A'][...,0]-s*.0325,d['A'][...,1]-.803)+9*((p!='skin')|(d['A'][...,2]<.02))) for s in(-1,1)],im=im,m=d['m'],p=p,z=d['z'].astype(np.float32),A=d['A'].astype(np.float16))
def kp(o,*k):return {i:o[i] for i in k}
def T_(L,f):cv2.imwrite(TT+f,np.concatenate([np.where(o['m'][...,None],o['im'],np.uint8([90,120,150])) for o in L],1)[...,::-1])
SUNP=[((-2.4,3.0,3.0),3.2,.30),((2.6,.6,2.0),2.4,.35)]
DAY=((.98,.88,.66),(.50,.54,.66),(.40,.62,.70));GRN=((.80,.98,.40),(.36,.48,.40),(.45,.75,.30))
# ---------------------------------------------------------------- the door of the pump room, from outside
CD=camera(-16,8,184,(.10,.0,0));DZ=-.55
def wallset(a):
    P=[(cat(*[BX(x,x+.39,FL-.05,FL,z,z+.39) for x in np.arange(-2.4,2.4,.40) for z in np.arange(DZ,2.2,.40)]),None,CONC,'x','floor'),(BX(-2.4,2.4,FL-.09,FL-.012,DZ,2.2),None,CONC*.4,'x','gap')]
    x0,x1,y1=-.45,.45,1.10;b=[]
    for r,y in enumerate(np.arange(FL,2.3,.20)):
        for x in np.arange(-2.6+(r%2)*.2,2.4,.40):
            a0,a1=x+.008,x+.392
            for c0,c1 in(((a0,min(a1,x0-.07)),(max(a0,x1+.07),a1)) if y<y1 else ((a0,a1),)):
                if c1-c0>.02:b.append(BX(c0,c1,y+.008,y+.192,DZ-.1,DZ))
    P+=[(cat(*b),None,WTI,'wall','wall'),(cat(BX(-2.6,x0-.05,FL,2.4,DZ-.1,DZ-.015),BX(x1+.05,2.6,FL,2.4,DZ-.1,DZ-.015),BX(x0-.1,x1+.1,y1+.05,2.4,DZ-.1,DZ-.015)),None,WTI*.55,'x','grout')]
    P.append((cat(BX(x0-.07,x0,FL,y1+.07,DZ-.1,DZ+.03),BX(x1,x1+.07,FL,y1+.07,DZ-.1,DZ+.03),BX(x0-.07,x1+.07,y1,y1+.07,DZ-.1,DZ+.03)),None,OCR,'gloss','frame'))
    P.append((cat(BX(-1.2,1.2,FL-.02,FL,-2.2,DZ),BX(-1.2,1.2,FL,2.,-2.2,-2.1)),None,CONC*.35,'x','in'));P.append((cat(cyl((-.9,.3,-1.9),(.9,.3,-1.9),.09,20),cyl((.22,FL,-1.8),(.22,1.6,-1.8),.07,20)),None,TNK*.5,'gloss','inp'))
    L=[BX(x0,x1,FL+.02,y1,-.03,.03)];lf=[BX(x0+.10,x1-.10,.52+i*.075,.555+i*.075,.03,.05) for i in range(6)]+[rbox(x0+.07,x1-.07,FL+.12,.36,.03,.045,.01,2)];hd=[cyl((x0+.09,.02,.09),(x0+.09,.22,.09),.018),cyl((x0+.09,.02,.03),(x0+.09,.02,.09),.014),cyl((x0+.09,.22,.03),(x0+.09,.22,.09),.014)]
    R=rot(0,a,0);j=np.array([x1,0,0]);f=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-j)@R.T+j+np.array([0,0,DZ+.03]),m.faces,process=False)
    P+=[(f(cat(*L)),None,STE,'gloss','leaf'),(f(cat(*lf)),None,STE*.8,'gloss','lou'),(f(cat(*hd)),None,PVC,'gloss','hdl')]
    P.append((cat(cyl((-.98,1.35,DZ),(-.98,1.35,DZ+.16),.03),ball((-.98,1.33,DZ+.18),(.10,.08,.10))),None,PVC,'gloss','wl'));P.append((cat(cyl((-1.25,FL,DZ+.07),(-1.25,2.3,DZ+.07),.055,18)),None,TNK,'gloss','pipe'));return P
def stum():
    o=[]
    for i,(x,z,yw,g,w) in enumerate(((.04,-1.05,-8,.1,22),(.04,-.62,-14,.35,30),(.03,-.20,-22,.62,36),(.02,.18,-28,.88,40),(.0,.46,-30,1.05,44))):
        a=26*math.sin(math.pi*2*g);P=dict(root=(x,-.02-.04*abs(math.sin(math.pi*2*g)),z),rroot=(6,yw,0),hipL=(-a-8,0,-3),hipR=(a-8,0,3),knL=(max(0,a)*1.1+14,0,0),knR=(max(0,-a)*1.1+14,0,0),waist=(w,0,-4),neck=(12,6,4),shL=(-30-a*.6,0,-30),elL=(-40,0,0),shR=(-60,0,10),elR=(-100,0,0));o.append(reach(P,(0,.728,.125),'R',across=(1,.3,0)))
    return o
if 'pose' in W0:pickle.dump(stum(),open(AA+'stum.pkl','wb'))
if 'door' in W0:
    B=[sh(wallset(a),CD,SUNP,W_=DAY) for a in((-3,-48,-96,-118) if not Qk else (-96,))];S=pickle.load(open(AA+'stum.pkl','rb'));M_=[sh(him(P),CD,SUNP,dict(o=[.2,.35,.1,.5,.2][i],mouth=[.7,.95,.4,.95,.5][i],brow=-1.),DAY) for i,P in enumerate(S)]
    T_(B+M_,'door.png');pickle.dump(dict(b=[kp(o,'im','z') for o in B],s=[kp(o,'im','m','z') for o in M_]),open(AA+'door.pkl','wb'))
    CF=camera(-16,6,330,tuple(poser(S[3])(np.array([[0,.60,0.]]),'h_hair')[0]));pickle.dump(0,open(AA+'x.pkl','wb'))
# ---------------------------------------------------------------- the pump room inside; two blank containers
def can(x,z,pal,yw,n):
    b=rbox(-.17,.17,0,.44,-.11,.11,.045,5);v=np.asarray(b.vertices);k=v[:,1]>.40;v[k,1]-=.10*np.clip((v[k,0]+.02)/.17,0,1)
    b=trimesh.Trimesh(v,b.faces,process=False);h=cat(cyl((-.10,.42,0),(-.10,.51,0),.022),cyl((.05,.40,0),(.05,.51,0),.022),cyl((-.115,.51,0),(.065,.51,0),.024));c=cat(cyl((.12,.34,0),(.12,.42,0),.042,22));rb=cat(*[rbox(-.125,.125,.07+i*.085,.095+i*.085,.105,.120,.008,2) for i in range(3)])
    R=rot(0,yw,0);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([x,FL,z]),m.faces,process=False);return [(f(cat(b,h,rb)),None,pal,'gloss','can'+n),(f(c),None,CONC*.6,'gloss','cap'+n)]
CI=camera(-20,14,250,(.02,-.32,0))
def plant():
    P=[(cat(*[BX(x,x+.39,FL-.05,FL,z,z+.39) for x in np.arange(-2.,2.,.40) for z in np.arange(-1.2,1.6,.40)]),None,CONC,'x','floor'),(BX(-2.4,2.4,FL-.09,FL-.012,-1.2,1.8),None,CONC*.4,'x','gap'),(BX(-2.4,2.4,FL,2.4,-1.25,-1.2),None,CONC*.8,'wall','bw')]
    P.append((lathe([(.001,1.02),(.10,1.02),(.12,.98),(.26,.92),(.38,.78),(.43,.60),(.44,.38),(.42,.16),(.34,.06),(.30,.0),(.001,0)],60,None,(.62,FL,-.62)),None,TNK,'gloss','tank'));P.append((lathe([(.445,.46),(.46,.47),(.46,.51),(.445,.52)],60,None,(.62,FL,-.62)),None,PVC,'gloss','ring'))
    cc=lambda *p,r=.055:cat(*[cyl(a,b,r,20) for a,b in zip(p,p[1:])],*[ball(q,(r*1.25,)*3) for q in p[1:-1]])
    P.append((cat(cc((-2,.42,-.98),(-.72,.42,-.98),(-.72,-.60,-.98),(.3,-.60,-.98)),cc((.62,.10,-.62),(.62,.62,-.62),(.62,.62,-1.0),(2.2,.62,-1.0)),cc((-.30,2.3,-1.05),(-.30,.10,-1.05),(.2,.10,-1.05),(.2,-.30,-.80))),None,PVC,'gloss','pipe'));P.append((cat(cc((-2,.70,-1.02),(2,.70,-1.02),r=.075)),None,TNK*.8,'gloss','pipe2'))
    P.append((cat(*[trimesh.Trimesh(np.asarray(trimesh.creation.torus(.11,.02,major_sections=30,minor_sections=10).vertices)+np.array(c),trimesh.creation.torus(.11,.02,major_sections=30,minor_sections=10).faces,process=False) for c in((-.72,.05,-.84),(-.30,.70,-.86))],*[cyl((c[0]-.10,c[1],c[2]),(c[0]+.10,c[1],c[2]),.012) for c in((-.72,.05,-.84),(-.30,.70,-.86))],*[cyl((c[0],c[1],c[2]-.12),(c[0],c[1],c[2]+.02),.02) for c in((-.72,.05,-.84),(-.30,.70,-.86))]),None,RED,'gloss','valve'))
    return P+can(-.27,.36,STE,14,'a')+can(.27,.42,PVC,-16,'b')
if 'plant' in W0:
    o=sh(plant(),CI,[((-.4,1.6,.9),1.5,.15),((.9,.6,1.8),1.6,.3)],W_=((.86,.92,.78),(.26,.34,.46),(.20,.42,.50)));T_([o],'plant.png');pickle.dump(kp(o,'im','z'),open(AA+'plant.pkl','wb'))
# ---------------------------------------------------------------- the pool
CP=camera(26,17,182,(.05,-.12,.1))
def palm(x,z,h,sd):
    r=np.random.default_rng(sd);t=cat(*[cyl((x+.10*math.sin(i*.25),FL+i*h/9,z),(x+.10*math.sin((i+1)*.25),FL+(i+1)*h/9,z),.075-.003*i,12) for i in range(9)]);L=[];tx,ty=x+.10*math.sin(2.25),FL+h
    for i in range(13):
        a=i*.4833;ln=r.uniform(.75,1.0);dp=r.uniform(.35,.9)
        def f(u,v,a=a,ln=ln,dp=dp):q=u*ln;s=(v-.5)*.26*math.sin(math.pi*min(1,u*.9+.1))*(1 if int(u*26)%2 else .45);return (tx+q*math.cos(a)-s*math.sin(a),ty+.25*q-dp*q*q-.4*abs(s),z+q*math.sin(a)+s*math.cos(a))
        L.append(grid(f,28,7))
    return [(t,None,PL_['plum'],'wood','trunk'),(cat(*L),None,LEAF,'gloss','leaf')]
def poolset():
    ed=.16;P=[(cat(*[BX(x,x+.29,FL-.06,FL,z,z+.29) for x in np.arange(-3.6,3.,.30) for z in np.arange(-3.,2.4,.30) if not(x>ed-.02 and z>-1.9)]),None,WTI,'x','deck'),(BX(-3.6,ed,FL-.1,FL-.012,-3,2.6),None,WTI*.5,'x','gap'),(BX(-3.6,4.,FL-.1,FL-.012,-3,-1.9),None,WTI*.5,'x','gap2')]
    P.append((cat(BX(ed-.10,ed+.02,FL-.06,FL+.025,-1.9,2.6),BX(ed-.1,4.,FL-.06,FL+.025,-1.96,-1.84)),None,PVC,'gloss','lip'));P.append((cat(*[BX(ed,ed+.01,FL-.30+k*.075,FL-.235+k*.075,z,z+.065) for k in range(3) for z in np.arange(-1.9,2.6,.075)],*[BX(x,x+.065,FL-.30+k*.075,FL-.235+k*.075,-1.85,-1.84) for k in range(3) for x in np.arange(ed,3.6,.075)]),None,STE,'gloss','tile'))
    P.append((BX(ed,4.,FL-.24,FL-.16,-1.9,2.6),None,TNK,'x','water'));P.append((grid(lambda u,v:(lp(-3.6,4,u),FL+lp(0,.95,v)+.04*math.sin(u*70),-2.55+.10*math.sin(u*46+v*9)+.12*(1-abs(2*v-1))),160,20),None,LEAF,'gloss','hedge'))
    P.append((cat(cyl((1.45,FL-.3,-1.80),(1.45,FL+.42,-1.95),.022),cyl((1.72,FL-.3,-1.80),(1.72,FL+.42,-1.95),.022),*[cyl((1.45,FL-.25+i*.12,-1.80),(1.72,FL-.25+i*.12,-1.80),.018) for i in range(3)]),None,PVC,'gloss','lad'));return P+palm(-1.0,-2.0,1.75,3)+palm(.75,-2.75,1.55,5)
def polem(k):
    a=np.array([-.32,.62,.36]);b=np.array([1.15+.10*k,FL-.12,.70-.75*k]);d=(b-a)/np.linalg.norm(b-a);n=[]
    fr=lathe([(.14,0),(.155,.01),(.14,.02)],30);fr=trimesh.Trimesh(np.asarray(fr.vertices)*np.array([1,1,.8])+b+np.array([.10,.03,0]),fr.faces,process=False);return a,d,[(cyl(tuple(a),tuple(b),.016,10),None,PVC,'gloss','pole'),(fr,None,STE,'gloss','net')]
def polepose(k):
    a,d,_=polem(k);P=dict(root=(-.42,0,.10),rroot=(0,62-10*k,0),waist=(14,0,0),neck=(16,0,0),hipL=(-14,0,-5),hipR=(8,0,5),knL=(10,0,0),knR=(8,0,0),shL=(-50,0,-10),shR=(-40,0,10),elL=(-30,0,0),elR=(-50,0,0));P=hold2(P,a+d*.62+[0,.02,0],'L',(d[2],0,-d[0]),(0,-1,0));return hold2(P,a+d*.22+[0,.02,0],'R',(d[2],0,-d[0]),(0,-1,0))
if 'ppose' in W0:pickle.dump([polepose(k) for k in(0,.5,1.)],open(AA+'pp.pkl','wb'))
if 'pool' in W0:
    PP=pickle.load(open(AA+'pp.pkl','rb'));S=poolset();o=[sh(S+him(PP[i])+polem(k)[2],CP,SUNP,dict(o=1.,mouth=0,brow=.2),DAY) for i,k in((0,0),(1,.5),(2,1.))][:1 if Qk else 3];T_(o,'pool.png');pickle.dump([dict(im=x['im'],sky=~x['m'],wat=x['p']=='water') for x in o],open(AA+'pool.pkl','wb'))
# ---------------------------------------------------------------- close-ups
if 'cu' in W0:
    HP=dict(root=(0,0,0),rroot=(0,-14,0),waist=(12,0,0),neck=(10,-6,8));c=poser(HP)(np.array([[0,.735,0.]]),'h_hair')[0];CU=camera(0,3,790,(c[0],c[1]-.045,0));o=[]
    CO=((dict(o=.42,mouth=.95,brow=-1.),1,0,GRN,0),(dict(o=.06,mouth=.35,brow=-1.),1,0,GRN,0),(dict(o=.8,mouth=.45,brow=-.6),1,0,DAY,-6),(dict(o=.95,mouth=.08,brow=-.2),1,0,DAY,-10),(dict(o=.9,mouth=0,brow=-.4),1,1,DAY,-4),(dict(o=.05,mouth=0,brow=-.2),0,1,DAY,-4))
    for f,te,ma,w,nk in CO:P=dict(HP,neck=(10+nk,-6,8 if w is GRN else 14 if ma else 4));o.append(sh(him(P),CU,SUNP,f,w,tears=te,mask=ma,edge=.008))
    T_(o,'cu.png');pickle.dump([kp(x,'im','m','e') for x in o],open(AA+'cu.pkl','wb'))
