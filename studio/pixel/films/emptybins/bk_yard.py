"""the back yard of a rose house at first light: a chute from the MUSCLE window, green bins, a cleaner with a cart"""
from base import *;from base import _ax
P=[]
def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
FL=0.;ZB=0.
wx0,wx1,wy0,wy1=-.62,.18,1.75,2.65        # upper window
dx0,dx1,dy1=.62,1.26,1.62                 # back door
A(cat(BX(-2.5,wx0,0,4.6,-.1,ZB),BX(wx1,dx0,0,4.6,-.1,ZB),BX(dx0,dx1,dy1,4.6,-.1,ZB),BX(dx1,3,0,4.6,-.1,ZB),BX(wx0,wx1,0,wy0,-.1,ZB),BX(wx0,wx1,wy1,4.6,-.1,ZB)),'rose','brick','wall')
A(grid(lambda u,v:(lp(-4,5,u),0,lp(-.1,9,v)),60,100),'cob','x','yard')
A(BX(-2.5,3,0,.30,0,.03),'plum','x','plinth')
A(cat(BX(wx0-.07,wx0,wy0-.07,wy1+.07,0,.05),BX(wx1,wx1+.07,wy0-.07,wy1+.07,0,.05),BX(wx0-.07,wx1+.07,wy1,wy1+.09,0,.06),BX(wx0-.12,wx1+.12,wy0-.08,wy0,0,.13),BX(-.235,-.205,wy0,wy1,-.05,0),BX(wx0,wx1,2.18,2.21,-.05,0)),'linen','x','wfr')
A(BX(wx0,wx1,wy0,wy1,-.09,-.08),'butter','x','glow')
# shutters
def shut(x):return cat(rbox(x-.19,x+.19,wy0-.03,wy1+.03,.02,.05,.008,2),*[BX(x-.15,x+.15,y,y+.045,.045,.065) for y in np.arange(wy0+.05,wy1-.05,.075)])
A(cat(shut(wx0-.29)),'bottle','x','shut')
A(cat(BX(dx0-.08,dx0,0,dy1+.08,0,.06),BX(dx1,dx1+.08,0,dy1+.08,0,.06),BX(dx0-.08,dx1+.08,dy1,dy1+.10,0,.08)),'linen','x','dfr')
A(rbox(dx0+.01,dx1-.01,.02,dy1-.01,-.05,-.01,.01,2),'bottle','x','door');A(cat(rbox(dx0+.10,dx1-.10,.18,.70,-.02,.005,.01,2),rbox(dx0+.10,dx1-.10,.84,1.46,-.02,.005,.01,2)),'bottle','x','dpan');A(ball((dx0+.09,.80,.03),.028),'brass','gloss','knob')
A(rbox(dx0-.14,dx1+.14,0,.10,0,.42,.015,2),'cob','x','step')
A(cat(cyl((1.48,.1,.07),(1.48,4.6,.07),.05,20),*[cyl((1.48,y,.07),(1.48,y+.05,.07),.066,20) for y in(.5,1.6,2.7)]),'plum','gloss','pipe')
# chute: from under the window to the left, open end over the yard
c0=np.array([-.22,1.66,.16]);c1=np.array([-.98,.92,.42]);d=(c1-c0)/np.linalg.norm(c1-c0);n=np.array([0,.25,1.]);n-=d*(n@d);n/=np.linalg.norm(n);b=np.cross(d,n)
def half(u,v):a=lp(-1.75,1.75,v);p=c0+(c1-c0)*u;return p-n*np.cos(a)*.19+b*np.sin(a)*.19
A(grid(half,30,24),'steel','gloss','chute');A(cat(*[cat(*[cyl(half(u,i/11)+0*n,half(u,(i+1)/11),.012,8) for i in range(11)]) for u in(0.,.33,.66,1.)]),'steel','gloss','hoop');A(cat(*[cyl(c0+(c1-c0)*u+b*s*.16-n*.1,np.array([(c0+(c1-c0)*u)[0]+s*.0,(c0+(c1-c0)*u)[1]-.12,0.0]),.012) for u in(.35,.8) for s in(-1,1)]),'dark','x','stay')
A(cat(rbox(.34,1.30,2.20,2.56,.02,.05,.01,2),rbox(.37,1.45,1.76,2.10,.02,.05,.01,2)),'linen','x','sign')
# three bins, lids separate
def lathe(pr,c,n=40):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return trimesh.Trimesh(np.asarray(loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]).vertices)+np.array(c),loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in pr]).faces,process=False)
BN=[(-1.02,.62),(-.42,.52),(.16,.62)]
def bins(open_=0.):
    o=[];Rb=[(.001,.03),(.19,.03),(.20,.05)]
    for i,(x,z) in enumerate(BN):
        pr=[(.001,.03),(.185,.03)]+[(lp(.19,.235,k)+.006*(j%2),.05+.55*k) for j,k in enumerate(np.linspace(0,1,14))]+[(.252,.60),(.252,.635),(.225,.635),(.215,.55),(.19,.12),(.001,.12)]
        o.append((lathe(pr,(x,0,z)),K['bottle'],'gloss','bin'));o.append((lathe([(.19,.12+.002),(.001,.122)],(x,0,z)),K['black'],'x','bing'))
        lid=lathe([(.262,0),(.262,.03),(.20,.075),(.10,.10),(.001,.105)],(0,0,0));h=cat(cyl((-.05,.10,0),(-.05,.145,0),.012),cyl((.05,.10,0),(.05,.145,0),.012),cyl((-.056,.145,0),(.056,.145,0),.013));L=cat(lid,h)
        if open_:R=rot(-78,[14,-8,10][i],0);v=np.asarray(L.vertices)@R.T+np.array([x+[.06,.0,-.05][i],.42,z-.30 if z-.30>.12 else .14]);
        else:v=np.asarray(L.vertices)+np.array([x,.635,z])
        o.append((trimesh.Trimesh(v,L.faces,process=False),K['bottle'],'gloss','lid'))
    return [(m,None,p,s,n) for m,p,s,n in o]
# bag
def bag(s=1.,seed=0):
    m=trimesh.creation.icosphere(subdivisions=5);v=np.asarray(m.vertices,float);r=np.random.default_rng(seed);th=np.arctan2(v[:,2],v[:,0]);y=v[:,1]
    R=.98+.05*np.sin(th*3+seed)+.045*np.sin(th*7+y*4+seed)*np.clip(y+.6,0,1)+.03*vn(v+seed,3,seed+1);q=v*R[:,None]*np.array([.20,.185,.19])
    k=np.clip((y-.45)/.55,0,1);q[:,0]*=1-.72*k**1.3;q[:,2]*=1-.72*k**1.3;q[:,1]+=.075*k**1.5;q[:,1]=np.maximum(q[:,1],-.135)
    b=trimesh.Trimesh(q,m.faces,process=False);ears=cat(*[grid(lambda u,w,a=a:((.02+.075*u)*np.cos(a)-(w-.5)*.05*u*np.sin(a),.225+.075*u-.03*u*u*(a%2),(.02+.075*u)*np.sin(a)+(w-.5)*.05*u*np.cos(a)),6,5) for a in(.4,2.6,4.4)]);nk=trimesh.creation.torus(.040,.014) if hasattr(trimesh.creation,'torus') else ball((0,.225,0),(.05,.02,.05))
    if hasattr(trimesh.creation,'torus'):nk=trimesh.Trimesh(np.asarray(nk.vertices)[:,[0,2,1]]+[0,.222,0],nk.faces,process=False)
    f=lambda m_:trimesh.Trimesh((np.asarray(m_.vertices)+[0,.135,0])*s,m_.faces,process=False);return [(f(b),None,K['bag'],'gloss','bag'),(f(ears),None,K['bag'],'x','ear'),(f(nk),None,K['plum'],'x','tie')]
def mv(L,o,ry=0):
    R=rot(0,ry,0);return [(trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array(o),m.faces,process=False),a,p,s,n) for m,a,p,s,n in L]
# cart
def cart(o,ry):
    L=[(cat(rbox(-.30,.30,.20,.24,-.22,.22,.01,2),*[cyl((x,.22,z),(x,.62,z),.014) for x in(-.28,.28) for z in(-.20,.20)],cyl((-.28,.62,-.20),(-.28,.62,.20),.014),cyl((.28,.62,-.20),(.28,.62,.20),.014),cyl((-.28,.42,-.20),(.28,.42,-.20),.012),cyl((-.28,.42,.20),(.28,.42,.20),.012),cyl((.28,.62,-.20),(.46,.92,-.20),.015),cyl((.28,.62,.20),(.46,.92,.20),.015),cyl((.46,.92,-.20),(.46,.92,.20),.018)),None,K['butter'],'gloss','cart'),
       (cat(*[trimesh.creation.cylinder(radius=.10,segment=[(x,.10,z-.02),(x,.10,z+.02)],sections=26) for x in(-.20,.20) for z in(-.23,.23)]),None,K['dark'],'x','cwh')]
    return mv(L,o,ry)
def broom(a,b):
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.linalg.norm(b-a);return [(cyl(a,b,.013),None,K['butter'],'x','stick'),(cat(cyl(b-d*.02,b+d*.05,.055,16),*[cyl(b+d*.04+np.array([x,0,z]),b+d*.20+np.array([x*1.9,0,z*1.4]),.012,6) for x in np.linspace(-.05,.05,7) for z in(-.02,.02)]),None,K['brass'],'x','bristle')]
FO=.925
def cleaner(Pz):
    H=[pose('h_skinc',Pz,SKM,'skin','skin'),pose('h_hair',Pz,Q['hairp'],'hair','hair'),pose('h_brow',Pz,Q['hairp'],'x','brow'),pose('h_trou',Pz,K['navy'],'cloth','trou'),pose('h_boot',Pz,K['dark'],'x','boot'),pose('h_shirt',Pz,K['navy'],'cloth','shirt')];m=RAW['h_shirt'];c=m.triangles_center;ap=shell(lambda c:tors(c)&(c[:,1]>.05)&(c[:,1]<.47)&(np.abs(c[:,0])<.14)&(c[:,2]>-.02),.027,6);v=np.asarray(ap.vertices,float);H.append((trimesh.Trimesh(poser(Pz)(v,'h_shirt'),ap.faces,process=False),v,K['linen'],'cloth','apron'));return H
_v=np.asarray(RAW['h_skinc'].vertices,float);_e=np.array([.295,.31,-.03]);_k=(_v[:,0]>.2)&(_v[:,1]<.35);_w=_v[_k];_u=(_w-_e)@_ax;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0)
from scipy.optimize import minimize
def reach_(base,s,tgt,x0=(-40,0,-10,-50)):
    sd='L' if s>0 else 'R';ps=lambda q:dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],0,0)});L=lambda q:((poser(ps(q))(palm[None]*[s,1,1],'h_skinc')[0]-np.array(tgt))**2).sum()*100+2e-6*((q-np.array(x0))**2).sum()+1e-3*max(0,q[2])**2
    b=min((minimize(L,np.array(x,float),method='Nelder-Mead',options=dict(maxiter=2500)) for x in(x0,(-20,0,-10,-80),(-70,0,10,-30))),key=lambda r:r.fun);return ps(b.x)
CAM=camera(-14,12,88,(.27,1.27,.4))
PLS=[((1.5,3.2,3.2),3.6,.15),((-.22,2.15,.45),.75,.4),((dx0+.32,dy1+.6,.5),.75,.4)]
def look(d,win=1.,lamp=1.,dawn=1.,cam=CAM,out=None):
    a=lay(d,(.50,.44,.62),[(.50*dawn,.40*dawn,.34*dawn),(.9*win,.62*win,.22*win),(.7*lamp,.46*lamp,.16*lamp)],[1.5,1.5,1.5]).astype(float);X=d['X'];x,y,z=X[...,0],X[...,1],X[...,2]
    k=pick(d,'yard');q=.21;f=(np.floor(z/q)%2)*.5;e=(np.abs(((x/q+f)%1)-.5)>.44)|(np.abs((z/q)%1-.5)>.42);c=((np.floor(x/q+f)*7+np.floor(z/q)*13)%5)/5;a[k]*=(.90+.20*c[k])[:,None];a[k&e]*=.60
    k=pick(d,'glow');g=k&(np.hypot((x+.22)/.5,(y-2.1)/.6)<1);a[k]=np.array([250,206,110.])*(.35+.65*win);a[g]=np.array([255,236,170.])*(.35+.65*win)
    return np.clip(a,0,255).astype(np.uint8)
def shoot(L,cam=CAM,aon=14,base=True,**k):d=render((P if base else [])+L,cam,aon=aon,aol=.4,edge=.03,pls=PLS);d['a']=look(d,cam=cam,**k);return d
# where things stand
SWP=dict(root=(.62,FO,1.30),rroot=(0,-38,0),waist=(16,0,0),neck=(14,0,0),hipL=(6,0,-5),hipR=(-6,0,5))
NAP=dict(root=(.98,.52,.55),rroot=(0,-12,0),hipL=(-86,0,-7),hipR=(-86,0,7),knL=(84,0,0),knR=(84,0,0),waist=(-2,0,3),neck=(34,0,16))

CL=[.66,1.,.72]
def ov(L,**k):
    d=render(L,CAM,aon=14,aol=.4,edge=.03,pls=PLS);a=look(d,**k);y=pick(d,'bag','ear');a[y]=np.clip(a[y]*np.array([1.16,1.12,.70]),0,255).astype(np.uint8);ys,xs=np.nonzero(d['m']);b=(max(0,xs.min()-1),max(0,ys.min()-1),min(300,xs.max()+2),min(520,ys.max()+2));return dict(im=a[b[1]:b[3],b[0]:b[2]],m=d['m'][b[1]:b[3],b[0]:b[2]],o=(b[0],b[1]))
def FLEX(k):return dict(root=(-.29,1.69,-.45),sc=.88,rroot=(0,14,0),neck=(4,0,0),shL=(0,0,lp(-10,58,k)),shR=(0,0,-lp(-10,58,k)),elL=(0,0,lp(0,118,k)),elR=(0,0,-lp(0,118,k)))
if __name__=='__main__':
    t0=time.time();o={}
    for n,b in(('shut',0),('open',1)):
        d=render(P+bins(b),CAM,aon=16,aol=.4,edge=.03,pls=PLS);o[n]=look(d);o[n+'_dim']=look(d,win=.25,lamp=.45,dawn=.95);o['glow']=pick(d,'glow')
    print('bg',time.time()-t0,flush=True)
    sw=[]
    for q in(-1,0,1):
        S=dict(SWP,waist=(16,5*q,0));bx=.28+.13*q;S=reach_(S,1,(.50+.03*q,.98,1.58));S=reach_(S,-1,(.40+.05*q,.72,1.72));sw.append(ov(cleaner(S)+broom((.56,1.42,1.45),(bx,.16,1.86+.03*abs(q)))))
    o['sweep']=sw;print('sweep',flush=True)
    nap=[]
    for q in(0,1):
        N=dict(NAP,neck=(34+5*q,0,16+3*q));N=reach_(N,1,(1.12,.62,.95));N=reach_(N,-1,(.86,.62,.95));nap.append(ov(cleaner(N)+[(rbox(.78,1.20,.0,.46,.30,.78,.02,2),None,K['plum'],'x','crate')]))
    o['nap']=nap;print('nap',flush=True)
    wk=[]
    for i in range(4):
        a=[26,8,-26,-8][i];l=[14,40,10,6][i];r_=[10,6,14,40][i];W=dict(root=(-.62,FO,1.75),rroot=(0,82,0),waist=(12,0,0),neck=(4,0,0),hipL=(-a,0,-1),hipR=(a,0,1),knL=(l,0,0),knR=(r_,0,0));W=reach_(W,1,(-.16,.93,1.56));W=reach_(W,-1,(-.16,.93,1.94))
        wk.append(ov(cleaner(W)+cart((.32,0,1.75),180)+mv(bag(1.,1),(.24,.24,1.66),20)+mv(bag(1.,2),(.52,.24,1.84),70)+mv(bag(.95,3),(.38,.50,1.76),140)))
    o['push']=wk;print('push',flush=True)
    o['bag']=[ov(mv(bag(1.,i),(0,0,1.6),i*50)) for i in range(3)]
    fx=[]
    for k,j in((0.,0),(.33,0),(.66,0),(1.,0),(.0,1),(.35,1),(.7,1),(1.,1)):
        T_=FLEX(k);L=[tpose('h_skinc',T_,SKM,'skin','skin',float(j)),pose('h_hair',T_,K['grey'] if j else Q['hairp'],'hair','hair'),pose('h_shirt',T_,K['gown'] if j else Q['coral'],'cloth','shirt')]
        d=render(L,CAM,aon=8,aol=.3,edge=.03,pls=PLS);fx.append((look(d),d['m']))
    G=[]
    for a,m in fx:
        e=np.zeros(a.shape,np.uint8);l=a.mean(-1);bb=BBt(*m.shape);e[:]=(92,34,66);e[(l+bb*70>215)]=(140,58,84);ed=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);e[ed]=(52,16,46);G.append((e,m))
    o['flex']=G;o['proj']={k:proj(CAM,np.array(v,float)).tolist() for k,v in dict(sgM=(.82,2.38,.05),sgK=(.91,1.93,.05),chT=(-.22,1.66,.2),chB=(-.98,.92,.45),floor=(0,0,1.6),b0=(BN[0][0],.62,BN[0][1]),b1=(BN[1][0],.62,BN[1][1]),b2=(BN[2][0],.62,BN[2][1]),win=(-.22,2.2,0)).items()}
    save('yard',o);print(o['proj'],time.time()-t0)
    a=o['shut'].copy()
    def pt(a,s,dx=0,dy=0):
        im,m=s['im'],s['m'];x,y=s['o'][0]+dx,s['o'][1]+dy;h,w=m.shape;x0,x1=max(0,x),min(300,x+w);y1=min(520,y+h);a[y:y1,x0:x1][m[:y1-y,x0-x:x1-x]]=im[:y1-y,x0-x:x1-x][m[:y1-y,x0-x:x1-x]]
    g=o['glow'];f=o['flex'][3];k=g&f[1];a[k]=f[0][k];pt(a,o['sweep'][0]);b=o['open_dim'].copy();f=o['flex'][7];k=g&f[1];b[k]=f[0][k];pt(b,o['nap'][1]);pt(b,o['bag'][0]);c=o['shut'].copy();f=o['flex'][0];k=g&f[1];c[k]=f[0][k];pt(c,o['push'][0]);e=o['open'].copy();pt(e,o['push'][1],60);shw('yard.png',a,b,c,e)
