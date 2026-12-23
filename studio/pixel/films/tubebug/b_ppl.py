"""home sofa, hospital doors, the surgeon's check"""
from who import *
Q.update(dusk=hx('0c0a24 161238 241c50 382a6a 503a80 6c4c90 8c60a0 ac78ac c898bc e2bed0 f6e4e8'))
def grab(d):return {k:v for k,v in pk(d).items() if k in('im','m','k','o')}
def save(n,o):pickle.dump(o,open(ME+f'a/{n}.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def paste(a,q):
    x,y=q['o'];h,w=q['m'].shape;a[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return a
# --------------------------------------------------- sofa at home, evening
def bowl(c,r=.115,hh=.085):
    th=np.linspace(0,2*np.pi,48,endpoint=False);R=lambda q,y:np.stack([c[0]+q*np.sin(th),np.full(48,c[1]+y),c[2]+q*np.cos(th)],1);return loft([R(.001,0),R(r*.62,0),R(r*.80,hh*.35),R(r*.95,hh),R(r*1.06,hh),R(r*1.06,hh-.008),R(r*.97,hh-.012),R(r*.88,hh-.012),R(r*.72,hh*.4),R(r*.5,.012),R(.001,.012)])
def sofa():
    z=-1.0;P=[(BX(-2,2,FY-.05,FY,-1.3,2.6),None,Q['wood'],'floor','floor'),(BX(-2,2,FY,2,-1.3,-1.22),None,Q['wine'],'wall','wall')]
    P.append((cat(rbox(-.80,.80,-.16,-.02,-.30,.24,.05,5)),None,Q['teal'],'cloth','seat'));P.append((cat(rbox(-.80,.01,-.05,.52,-.44,-.22,.08,5),rbox(-.01,.80,-.05,.52,-.44,-.22,.08,5)),None,Q['teal'],'cloth','back'));P.append((cat(rbox(-.96,-.76,-.28,.20,-.44,.26,.07,5),rbox(.76,.96,-.28,.20,-.44,.26,.07,5),rbox(-.84,.84,-.28,-.12,-.40,.20,.03,4)),None,Q['teal'],'cloth','arm'))
    P.append((rbox(.26,.62,-.02,.34,-.24,-.10,.06,5),None,Q['ylw'],'cloth','cush'));P.append((rbox(-.66,-.34,-.02,.30,-.24,-.11,.06,5),None,Q['coral'],'cloth','cush2'))
    P.append((cat(BX(-.46,.52,.46,.51,-1.22,-1.16),BX(-.46,.52,1.02,1.07,-1.22,-1.16),BX(-.46,-.41,.46,1.07,-1.22,-1.16),BX(.47,.52,.46,1.07,-1.22,-1.16),BX(.01,.05,.46,1.07,-1.22,-1.17)),None,Q['cream'],'x','wfr'));P.append((BX(-.42,.48,.50,1.04,-1.22,-1.21),None,Q['dusk'],'x','pane'));return P
SC=camera(-6,11,365,(.0,.215,.05))
def best(P,s,t,rest):
    o=[]
    for x0 in((-70,-20,-120,-20),(-60,10,-130,40),(-90,0,-110,60),(-40,30,-140,20),(-100,-30,-90,-40),(-50,0,-120,-60)):
        A=reach(P,s,t,x0,rest=rest,w=.000002);sd='L' if s>0 else 'R';e=np.linalg.norm(ptk(A,(s*rest[0],rest[1],rest[2]))-t);o.append((e+.0002*abs(A['el'+sd][1])/60,x0,A))
    o.sort(key=lambda a:a[0]);print('best',o[0][:2]);return o[0][2]
def sofas():
    o={};B=dict(SITC,root=(0,.03,-.06),hipL=(-84,0,-7),hipR=(-84,0,7),knL=(80,0,0),knR=(80,0,0))
    def two(P,c,dx=.12):
        for s in(1,-1):P=reach(P,s,np.array(c)+np.array([s*dx,0,0]),(-24,-4,-50,-30))
        P['twL'],P['twR']=80,-80;return P
    d=render(sofa(),SC,aon=16,aol=.3,edge=.02,line=(18,6,20));im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];A=d['A'];b=np.tile(B8+.5,(66,38))[:520,:300];m=nm=='pane';u=(A[...,1]-.50)/.54;sk=hx('ffb070 f07a70 b8588a 6a4698 34307c 1c1c56');im[m]=sk[np.clip((u*6+b*.9).astype(int),0,5)][m]
    hl=m&(u<.20+.10*(np.sin(np.floor(A[...,0]*17)*5.3)));im[hl]=(34,22,58);wn=hl&(np.mod(A[...,0]*60,3)<1)&(np.mod(A[...,1]*50,3)<1)&(np.sin(np.floor(A[...,0]*20)*7+np.floor(A[...,1]*16)*3)>.1);im[wn]=(255,220,120)
    X=d['X'];l=np.clip(1.25-np.hypot(X[...,0]+.75,X[...,1]-.75)/1.1,0,1)*d['m']*~m;l=np.floor(l*6+b)/6;im=im*(np.array([.46,.44,.62])+np.array([.62,.52,.30])*l[...,None])+l[...,None]*np.array([26,14,0]);im[~d['m']]=(12,8,24);o['bg']=im.clip(0,255).astype(np.uint8)
    bc=np.array([0,.075,.235]);kw=dict(edge=.02,aon=14)
    for j,k in enumerate((0.,.45,1.)):
        P=dict(B,waist=(20+22*k,0,0),neck=(8+20*k,0,0));P=two(P,bc+np.array([0,.045,.0]),.125);o['v%d'%j]=grab(shot([(bowl(bc),None,Q['ylw'],'gloss','bowl')]+child2(0,P,(.2,1.,1.)[j],.35),SC,i=0,f=dict(lid=(.2,1.,1.)[j],red=.3),**kw))
    for j,k in enumerate((0.,1.)):
        P=dict(B,waist=(10+3*k,0,0),neck=(12+5*k,0,-3+3*k))
        for s in(1,-1):
            t=tow(P,np.array([[s*.66,8.0,1.35]]))[0]+np.array([s*.004,0,.010]);P=best(P,s,t,(.44,-.05,.02))
        P['twL'],P['twR']=20,-20;o['h%d'%j]=grab(shot(child2(0,P,1.,.5),SC,i=0,f=dict(lid=1.,red=.3),**kw))
    for j,(k,l) in enumerate(((0.,.15),(.45,.45),(1.,1.),(1.04,1.))):
        P=dict(B,waist=(-8-3*k,0,-14*k),neck=(-2+10*k,4,-26*k),shL=(-10,0,-9),shR=(-10,0,12),elL=(-34,-22,0),elR=(-30,22,0));o['q%d'%j]=grab(shot(child2(0,P,l,.34),SC,i=0,f=dict(lid=l,red=.2),**kw))
    save('sofa',o);T=[];
    for n in('v0','v2','h0','h1','q0','q2'):T.append(paste(o['bg'].copy(),o[n]))
    cv2.imwrite(ME+'t/s.png',np.concatenate(T,1)[...,::-1])
# --------------------------------------------------- hospital doors, seen from behind them
DC=camera(6,7,158,(-.16,.12,-.2))
RAW['c_shirt']=(lambda m:trimesh.Trimesh(np.asarray(m.vertices)-np.outer(.026*np.clip((.22-m.vertices[:,1])/.12,0,1)*(np.asarray(m.vertices)[:,2]<-.02)*(np.abs(np.asarray(m.vertices)[:,0])<.2),[0,0,1]),m.faces,process=False))(RAW['c_shirt'])
def shb(P):
    m=cat(*[ball((q*.172,.548,-.028),(.070,.072,.074)) for q in(-1,1)]);v=np.asarray(m.vertices);P=dict(dict(sc=.95,sx=.86),**P);return (trimesh.Trimesh(poser(P)(v,'m_slv'),m.faces,process=False),v,Q['navy'],'cloth','m_slv')
ZD=-1.7
def doors(op):
    P=[(BX(-2.4,2.4,FL-.09,FL,ZD-2.2,3.),None,Q['mint'],'floor','floor')];W_=[BX(-2.4,-.72,FL,2.3,ZD-.12,ZD),BX(.72,2.4,FL,2.3,ZD-.12,ZD),BX(-.72,.72,.92,2.3,ZD-.12,ZD)];P.append((cat(*W_),None,Q['white'],'wall','wall'));P.append((cat(BX(-2.4,-.72,-.16,-.06,ZD,ZD+.02),BX(.72,2.4,-.16,-.06,ZD,ZD+.02)),None,Q['red'],'x','band'))
    P.append((cat(BX(-.78,-.70,FL,.98,ZD-.14,ZD+.04),BX(.70,.78,FL,.98,ZD-.14,ZD+.04),BX(-.78,.78,.90,.98,ZD-.14,ZD+.04)),None,Q['steel'],'gloss','fr'));P.append((rbox(-.70,.70,1.02,1.30,ZD,ZD+.10,.03,3),None,Q['red'],'x','sign'))
    for s in(-1,1):
        x=s*(.35+.62*op);P.append((cat(BX(x-.35,x-.31,FL+.01,.90,ZD-.08,ZD-.05),BX(x+.31,x+.35,FL+.01,.90,ZD-.08,ZD-.05),BX(x-.35,x+.35,FL+.01,FL+.1,ZD-.08,ZD-.05),BX(x-.35,x+.35,.84,.90,ZD-.08,ZD-.05),BX(x-.35,x+.35,-.06,-.02,ZD-.08,ZD-.05)),None,Q['steel'],'gloss','leaf%d'%s));P.append((BX(x-.31,x+.31,FL+.1,.84,ZD-.07,ZD-.06),None,Q['scrub'],'gloss','gl%d'%s))
    P.append((BX(-1.6,1.6,FL,2.2,ZD-2.1,ZD-2.0),None,Q['aqua'],'wall','far'));P.append((cat(rbox(-.35,.35,-.30,-.18,ZD-1.7,ZD-1.0,.03,3),BX(-.33,.33,-.38,-.30,ZD-1.68,ZD-1.02)),None,Q['white'],'cloth','bed'))
    P.append((cyl((-1.02 if 0 else .0,1.62,ZD),(.0,1.62,ZD+.05),.21,44),None,Q['navy'],'x','clock'));P.append((cyl((.0,1.62,ZD+.05),(.0,1.62,ZD+.053),.180,44),None,Q['white'],'flatc','cface'));return P
def hosp():
    o={}
    for j,op in enumerate((0.,.25,.6,1.)):
        d=render(doors(op),DC,aon=12,aol=.35,edge=.03,line=(16,18,36));im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];b=np.tile(B8+.5,(66,38))[:520,:300];X=d['X'];g=np.char.startswith(nm,'gl');im[g]=im[g]*.55+np.array([60,150,190])*.45;k=(X[...,2]<ZD-.2)&d['m'];im[k]=im[k]*1.18+22
        f=nm=='floor';l=np.floor(np.clip(1.5-np.abs(X[...,0])*1.0-np.abs(X[...,2]-ZD-.5)/1.6,0,1)*5+b)/5;im[f]=(im*(.62+.55*l[...,None])+l[...,None]*22)[f];im[~d['m']]=(20,24,40);o['bg%d'%j]=im.clip(0,255).astype(np.uint8)
        if j==0:
            q=proj(DC,np.array([(-.70,1.30,ZD+.10),(.70,1.02,ZD+.10),(0,1.62,ZD+.055)]));o['sign'],o['clock']=q[:2,:2],q[2,:2]
    PL_=(.0,0,.35)
    for j in range(4):
        a=(0,1,0,-1)[j];Pm=dict(root=(-.42,.02*abs(a),.0),rroot=(0,176,0),neck=(6,16,0),shL=(2,0,-10),shR=(-4-2*a,0,20),elR=(-10,0,0),elL=(-12,0,0));Pb=dict(sc=.60,sx=.86,rroot=(0,180,0),root=(.06,FL+.50+.012*abs(a),.0),waist=(8,0,0),neck=(10,-10,-6),hipL=(-14*a,0,0),hipR=(14*a,0,0),knL=(max(0,a)*20+4,0,0),knR=(max(0,-a)*20+4,0,0),shR=(6,0,12),shL=(-6,0,-40),elL=(-6,0,0),elR=(-14,0,0))
        # her hand (image right side) and his meet
        P2=dict(dict(sc=.95,sx=.86),**Pm);hm=poser(P2)(np.array([[-.43,-.09,0],[-.43,-.09,0]]),'h_skinc')[0];Pb=reach(Pb,1,hm+np.array([.0,-.01,-.02]),(-20,10,-10,0),rest=(.41,-.07,0.))
        import place as PL
        w=PL.woman(Pm,'ylw','navy',ph=j/4,amp=.6)+[shb(Pm)];d=render(w,DC,aon=14,aol=.25,line=(20,6,16));o['m%d'%j]=grab(d)
        d=shot(child2(0,Pb),DC,i=0,edge=.02,aon=14);q=grab(d);T=tubew(Pb);t=proj(DC,T);q['tube']=t[:,:2].astype(np.float32);o['b%d'%j]=q
    save('hosp',o);T=[]
    for j in(0,1,3):a=paste(paste(o['bg%d'%j].copy(),o['m%d'%j]),o['b%d'%j]);T.append(a)
    cv2.imwrite(ME+'t/o.png',np.concatenate(T,1)[...,::-1])
# --------------------------------------------------- the surgeon looks for the tube
XC=camera(-4,8,300,(-.10,.30,-.1))
RAW['cap']=shell(lambda c:(c[:,1]>.832-.25*np.clip(-c[:,2],0,.12))&(np.abs(c[:,0])<.14),.013,8)
def surgeon(P):
    P=dict(dict(sc=.95,sx=.86),**P);c=lambda s:armcut('h_skinc',P,*s);return [armcut('h_skinc',P,SKM,'skin',lambda c:~(isarm(c)&((c[:,1]<.12)|(c[:,1]>.36))))[:4]+('skin',),armcut('h_skinc',P,Q['glove'],'cloth',lambda c:isarm(c)&(c[:,1]<.135))[:4]+('glv',),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,Q['scrub'],'cloth'),pose('h_scrub',P,Q['scrub'],'cloth'),pose('cap',P,Q['scrub'],'cloth','cap')]
def check():
    import who;who.FROWN=1.
    o={};P=[(BX(-2,2,FY-.6,FY-.5,-1.3,2.6),None,Q['mint'],'floor','floor'),(BX(-2,2,-.9,2,-1.3,-1.22),None,Q['white'],'wall','wall'),(BX(-2,2,.16,.24,-1.22,-1.20),None,Q['cream'],'x','rail'),(rbox(-.55,1.4,-.16,-.02,-.42,.22,.04,5),None,Q['navy'],'cloth','bed'),(BX(-.55,1.4,-.24,-.16,-.40,.20),None,Q['steel'],'gloss','bf')]
    P.append((rbox(.30,.86,.52,.94,-1.2,-1.12,.02,3),None,Q['navy'],'gloss','scr'));P.append((cat(cyl((.58,.7,-1.2),(.58,.3,-1.2),.02)),None,Q['steel'],'gloss','arm'));P.append((cat(BX(-.95,-.40,.70,.73,-1.22,-1.02),BX(-.95,-.40,.98,1.01,-1.22,-1.02)),None,Q['birch'],'wood','shelf'))
    P.append((cat(*[rbox(x,x+.10,.73,.73+h,-1.18,-1.06,.01,2) for x,h in((-.92,.12),(-.80,.17),(-.66,.10),(-.53,.15))]),None,Q['white'],'x','bx'))
    d=render(P,XC,aon=16,aol=.3,edge=.02,line=(10,20,34));im=d['im'].astype(float);im[~d['m']]=(8,20,30);o['bg']=(im*np.array([.86,.88,.96])).clip(0,255).astype(np.uint8);q=proj(XC,np.array([(.32,.92,-1.11),(.84,.54,-1.11)]));o['scr']=q[:,:2]
    for j,(l,dn) in enumerate(((.05,0),(1.,0),(.05,1))):
        B=dict(SITC,root=(.10,.03,-.05),rroot=(0,8,0),hipL=(-84,0,-7),hipR=(-84,0,7),waist=(0,0,0),neck=(2+2*dn,24,0),shL=(-16,0,-9),shR=(-16,0,9),elL=(-40,-24,0),elR=(-40,24,0));d=shot(child2(0,B,l,.38),XC,i=0,f=dict(lid=l,red=.25,gaze=(-.1,.05)),edge=.02,aon=16);q=grab(d);q['tube']=proj(XC,tubew(B))[:,:2].astype(np.float32);o['b%d'%j]=q
        S=dict(root=(-.56,-.08,-.22),rroot=(0,46,0),waist=(10,0,0),neck=(12+2*dn,4,0),shR=(-4,0,10),elR=(-40,10,0),twL=60);t=tow(B,np.array([[-.98,7.30,.0]]))[0]+np.array([-.02,-.01+.012*dn,.02]);f=lambda A:poser(dict(dict(sc=.95,sx=.86),**A))(np.array([[.45,-.045,.04],[.45,-.045,.04]]),'h_skinc')[0]
        def mk_(a):A=dict(S);A['shL']=(a[0],0,a[1]);A['elL']=(a[2],a[3],0);return A
        if j==0:
            bb=[]
            for x0 in((-50,-10,-50,-20),(-80,-20,-30,-40),(-60,20,-60,-60),(-30,-20,-90,-30),(-70,0,-20,0),(-20,10,-80,-60)):
                r_=minimize(lambda a:900*((f(mk_(a))-t)**2).sum()+.000003*((a-np.array(x0))**2).sum(),x0,method='Nelder-Mead',options=dict(maxiter=1500));A=mk_(r_.x);u=poser(dict(dict(sc=.95,sx=.86),**A))(np.array([[.385,.08,0],[.45,-.045,.04]]),'h_skinc');bb.append((np.linalg.norm(u[1]-t)*20+.5*abs(u[0][1]-u[1][1]+.03),r_.x));print(x0,r_.x.round(0),bb[-1][0].round(3),u.round(2).tolist())
            bb.sort(key=lambda q:q[0]);AX=bb[0][1]
        S=mk_(AX+np.array([1.5*dn,0,-2*dn,0]))
        d=render(surgeon(S),XC,aon=16,aol=.25,line=(10,14,30));d=faceit(d);d=maskit(d,Q['scrub'][2:]);o['s%d'%j]=grab(d)
    save('check',o);T=[]
    for j in range(3):T.append(paste(paste(o['bg'].copy(),o['b%d'%j]),o['s%d'%j]))
    cv2.imwrite(ME+'t/x.png',np.concatenate(T,1)[...,::-1])
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
