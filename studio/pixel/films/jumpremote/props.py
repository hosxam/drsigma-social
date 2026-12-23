"""ashtray and cigarette, ultrasound probe, the belly slice"""
from room import *
WHT=hx('2c3040 464c5e 646c80 848c9e a4acba c0c6d0 d8dce2 eaedf0 f6f8fa ffffff ffffff');TEAL=hx('04161c 08262e 0e3a42 165058 22686e 348284 4e9c9a 72b8b2 9cd2ca c8e8e0 eefaf6');ORG=hx('3a1a06 5e2e0c 86461a aa602a c87c3e de9a5a eeb67c f8d0a2 fde6c8 fff6e8 ffffff');ASH=hx('1a1a1e 2c2c32 404048 565660 6e6e78 888892 a2a2aa bcbcc2 d4d4d8 ecece e'.replace('ecece e','ececee')+' ffffff');LEATH=hx('160a08 28140e 3e2016 562e1e 6e3e28 885236 a26a48 ba8660 d0a480 e4c6a8 f6e8d6')
def rev(pr,n=60):a=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.sin(a),np.full(n,y),r*np.cos(a)],1) for r,y in pr])
def tb(P,r,n=16):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);U=np.cross(T,[.02,1,.03]);U/=np.linalg.norm(U,axis=1,keepdims=True);W_=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);r=np.broadcast_to(r,len(P));R=[P[i]+r[i]*(np.cos(a)[:,None]*U[i]+np.sin(a)[:,None]*W_[i]) for i in range(len(P))];return loft([R[0]*0+P[0]]+R+[R[-1]*0+P[-1]])
def cig(P,r=.0042,f=.32,ash=.06):
    """filter, paper, ash along a path"""
    P=np.asarray(P,float);n=len(P);i,j=int(n*f),int(n*(1-ash));return [(tb(P[:i+1],r),None,ORG,'x','filt'),(tb(P[i:j+1],r*np.ones(j+1-i)),None,WHT,'cloth','paper'),(tb(P[j:],np.linspace(r*.96,r*.5,n-j)),None,ASH,'cloth','ashend')]
def line(a,b,n=40):u=np.linspace(0,1,n)[:,None];return np.array(a)*(1-u)+np.array(b)*u
CAMA=camera(-18,42,1650,(.004,.012,.004))
def tray(state):
    P=[(BX(-.5,.5,-.03,-.002,-.5,.5),None,LEATH*.55,'wood3','tab'),(rev([(.001,-.002),(.050,-.002),(.058,.008),(.066,.030),(.062,.032),(.054,.026),(.046,.007),(.001,.006)]),None,TEAL,'gloss','tray')]
    r=np.random.default_rng(3);P.append((cat(*[ball((q*np.cos(a),.0075,q*np.sin(a)),(s,s*.45,s)) for q,a,s in zip(r.uniform(0,.036,46),r.uniform(0,6.28,46),r.uniform(.002,.0065,46))]),None,ASH,'cloth','ash'))
    for k,(a,x,z) in enumerate(((.4,-.022,-.018),(2.2,.018,-.026),(3.9,-.010,.024))):
        d=np.array([np.cos(a),.12,np.sin(a)])*.017;c=np.array([x,.013,z]);P+=cig(line(c-d,c+d,24),f=.62,ash=.10)
    if state=='burn':P+=cig(line((.074,.040,.018),(.006,.020,-.010),60),r=.0046);P.append((ball((.0085,.0205,-.009),(.0036,.0036,.0036)),None,hx('a01804 c82c08 ee4c10 ff7420 ffa040 ffcc70 ffe8a8 ffffff'),'flatc','fire'))
    if state=='out':
        u=np.linspace(0,1,70);x=.016-.010*np.sin(u*2.2)+.0045*np.sin(u*15)*(u<.7);y=.013+.030*u**1.1;z=.014-.026*u+.0035*np.cos(u*17)*(u<.7);Q_=np.stack([x,y,z],1)[::-1];rr=.0048*(1+.16*np.sin(np.linspace(0,40,70)));c=cig(Q_,r=.0047,f=.38,ash=.12);P+=c;P.append((cat(*[ball((.016+q*np.cos(a),.0095,.014+q*np.sin(a)),(s,s*.5,s)) for q,a,s in zip(r.uniform(0,.016,24),r.uniform(0,6.28,24),r.uniform(.002,.005,24))]),None,DARK,'cloth','soot'))
    d=render(P,CAMA,aon=20,aol=.05,edge=.0015,pls=[((-.30,.42,-.20),.55,.15),((.6,.18,.25),.6,.1)]);a,b=lit(d,1.9,1.1,warm=(.95,.66,.40));return a,b,proj(CAMA,np.array([.0085,.0205,-.009]))[:2]
def probe():
    """curved belly probe pointing down"""
    n=44;ys=[(.000,.030,.0085),(.004,.031,.0100),(.012,.0315,.0110),(.026,.029,.0115),(.040,.021,.0115),(.056,.0150,.0115),(.085,.0140,.0115),(.112,.0125,.0105),(.120,.0085,.0080),(.150,.0045,.0045),(.240,.0042,.0042)]
    a=np.linspace(0,2*np.pi,n,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p
    ly=np.interp(np.linspace(0,1,70),np.linspace(0,1,len(ys)),[q[0] for q in ys]);I=lambda i:gaussian_filter(np.interp(ly,[q[0] for q in ys],[q[i] for q in ys]),1.2);A_x,A_z=I(1),I(2)
    R=[np.stack([x*sg(np.sin(a),.75),y-(.0105*(1-(x*sg(np.sin(a),.75)/.031)**2) if y<.02 else 0)*max(0,1-y/.02)+0*a,z*sg(np.cos(a),.75)],1) for y,x,z in zip(ly,A_x,A_z)];R=[R[0]*np.array([0,1,0])+np.array([0,0,0])]+R;b=loft(R);c=b.triangles_center
    pt=lambda k:trimesh.Trimesh(b.vertices,b.faces[k],process=False)
    P=[(pt(c[:,1]<.0055),None,hx('10141c 1c222e 2c3444 3e4a5c 526074 687890 8092a8 9cacbe bccad6 dce6ec ffffff'),'gloss','lens'),(pt((c[:,1]>=.0055)&(c[:,1]<.118)),None,WHT,'gloss','body'),(pt(c[:,1]>=.118),None,DARK,'x','cable')]
    d=render(P,camera(-14,8,1500,(0,.10,0)),w=170,h=360,aon=18,aol=.04,edge=.003,pls=[((-.3,.4,.4),.6,.2),((.5,.1,.3),.5,.1)]);a,b=lit(d,1.4,.8,amb=(.72,.70,.80),warm=(.4,.32,.24));return np.clip(a.astype(int)+b//3,0,255).astype(np.uint8),d['m']
# ---------------------------------------------------------------- slice through the belly at the bulge, seen from the feet
def axial():
    import os;os.chdir('/home/claude/px/mesh');import anat as an;from scipy.ndimage import distance_transform_edt as edt,binary_fill_holes
    Y0=.240;S=860.;CW,CH=300,300;C_=(150,176);yy,xx=np.mgrid[0:CH,0:CW].astype(float);nz=lambda s,k:(lambda g:g/g.std())(gaussian_filter(np.random.default_rng(k).standard_normal((CH,CW)),s));n1,n3,n9=nz(.8,1),nz(2.2,2),nz(7,3)
    def polys(ms):
        o=[]
        for m in ms:
            m=trimesh.Trimesh(m.vertices,m.faces,process=True);s=m.section(plane_origin=[0,Y0,0],plane_normal=[0,1,0])
            if s is None:continue
            for d in s.discrete:o.append(np.stack([d[:,0]*S+C_[0],-d[:,2]*S+C_[1]],1))
        return o
    def fill(P):
        m=np.zeros((CH,CW),np.uint8)
        for p in P:cv2.fillPoly(m,[np.round(p).astype(np.int32)],1)
        return m>0
    G=lambda f,rx:[m for n,m in an.organ._load(f) if re.search(rx,n)]
    sk=G('skinm','.')[0];v=belly(np.asarray(sk.vertices));sk=trimesh.Trimesh(v,sk.faces,process=False);P=[p for p in polys([sk]) if np.ptp(p[:,0])>150];body=fill(P);print('body',np.ptp(P[0],axis=0),np.argwhere(body).min(0),np.argwhere(body).max(0))
    d=edt(body);sp=fill(polys(G('spine','vert')));sp=binary_fill_holes(cv2.morphologyEx(sp.astype(np.uint8),1,np.ones((5,5),np.uint8))>0)
    if not sp.any():sp=fill(polys(G('spine','disc')))
    ps=fill(polys(G('psoas','.')));co=fill([p for p in polys(G('colon','(?i)caecum|ascend|transv|descend|flex|sigmoid'))]);sb=fill(polys(G('sbowel','jejunum|ileum')));iv=fill(polys(G(an.BV,'inferior_vena')));print([k.sum() for k in(sp,ps,co,sb,iv)])
    vc=np.argwhere(sp).mean(0);print('spine',vc,np.argwhere(sp).min(0),np.argwhere(sp).max(0))
    im=np.zeros((CH,CW,3),np.uint8)
    BBc=np.tile(B8,(CH//8+1,CW//8+1))[:CH,:CW]
    def rp(k,v,p):p=np.asarray(p,float);im[k]=p[np.clip(np.floor(np.clip(v,.02,.985)*len(p)+BBc*.8),0,len(p)-1).astype(int)][k]
    FT=hx('4a2806 7a500e a87820 cc9c38 e6bc58 f6d886 fdecc0');MU=hx('2a060e 4a0e1a 6e1a26 922c34 b24442 cc6454 e28a72 f4b89c');BO=hx('4a3a30 7a6654 a08a72 c2ae92 dccab0 f0e4d0 fffaf0');GU=hx('3a0e18 641c28 8e3038 b44c4c d07064 e6988a f6c2b0 ffe6d8');VE=hx('0c1030 1a2454 2c4080 4666a8 6c90c8 9cbce0 d0e2f2')
    lt=.0016*(150-xx)-.0014*(yy-150);rp(body,.52+lt+.06*n1+.12*np.sin(n3*2),FT);wob=1.6*n9*.4
    mus=body&(d>15+wob)&(d<27+wob);rp(mus,.50+lt+.12*np.sin((d+n3)*1.5)+.05*n1,MU);cav=body&(d>=27+wob);bk=body&(np.hypot((np.abs(xx-150)-25)/25,(yy-(vc[0]+30))/17)<1)&(d>9);rp(bk,.46+lt+.10*np.sin(xx*.9+n3*2)+.05*n1,MU);cav&=yy<vc[0]+6+3*n9+20*np.clip(np.abs(xx-150)/110,0,1)**2
    rp(cav,.34+lt*.6+.05*n1+.05*n3,hx('2a0a14 4a1620 6e2a2a 94503a b87c4c d8a868 f0cc90'));tpb=body&(np.abs(yy-(vc[0]+18))<5)&(np.abs(xx-150)<38)|(body&(np.hypot((xx-150)/6,(yy-(vc[0]+38))/20)<1));rp(tpb,.60+lt+.06*n1,BO)
    for k,p,b in((ps,MU,.55),(sb&cav,GU,.55),(co&cav,GU,.62)):
        e=edt(k);rp(k,b+lt+.10*np.clip(e/8,0,1)+.05*n3-.0,p);im[k&(e<1.6)]=(40,10,18)
    for k in(sb&cav,co&cav):e=edt(k);q=k&(e>5);rp(q,.16+.05*n3,hx('2a1210 4e2618 7a4626 a87040'));im[q&(edt(q)<1.2)]=(240,170,150)
    e=edt(sp);rp(sp,.62+lt+.10*n1*(e>3)+.05*n3-.25*((e>3)&(n1>1.2)),BO);im[sp&(e<1.6)]=(50,32,34);im[sp&(e>=1.6)&(e<3.4)]=(255,246,226)
    cn=np.hypot((xx-150)/9,(yy-(vc[0]+21))/7)<1;im[cn]=(250,226,140);im[np.abs(np.hypot((xx-150)/9,(yy-(vc[0]+21))/7)-1)<.14]=(60,30,30)
    sk_=body&(d<4.5);rp(sk_,.66+lt+.05*n1,P_['skin']);im[body&(d<1.5)]=(30,10,14);im[body&(d>=4.5)&(d<5.6)]=(120,60,50);im[body&(np.abs(d-15-wob)<.8)]=(70,20,24);im[body&(np.abs(d-27-wob)<.8)]=(50,12,20)
    fr=np.argwhere(sp)[:,0].min();return dict(im=im,m=body,front=int(np.argwhere(body[:,150])[0,0]),spf=int(fr),VE=VE)
if __name__=='__main__':
    b=tray('burn');o=tray('out');p=probe();ax=axial();pickle.dump(dict(burn=b,out=o,probe=p,ax=ax),open(A_+'props.pkl','wb'));print(ax['front'],ax['spf'],time.time()-t0);f=lambda a,b:np.clip(a.astype(int)+b*.6,0,255).astype(np.uint8);show([(f(*b[:2]),None),(f(*o[:2]),None),(p[0],p[1]),(ax['im'],ax['m'])],HERE+'w/props.png',k=2)
