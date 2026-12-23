"""bright ward by the sea: aqua walls, raspberry curtain, lilac floor; the man in dotted hospital pyjamas on the edge of his bed, tube from a small opening in the shirt to a bag"""
import time;t0=time.time()
from bedr import *
import geo as GG,room as RM
from bedr import _c
from geo import FL,mix,show,light,camera,proj,render,BX,rbox,cyl,ball,grid,cat,flat
which=sys.argv[1:]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
import pickle
AQ=hx('0a2a34 124450 1e606c 307e88 489ca2 66b6b8 88cccA a8dcd8 c6eae4 e0f6f0 f8fefc');LIL=hx('1c1434 30244e 463868 5e5086 786ca2 9388ba aea4ce c6bede dad4ea ece8f6 fcfaff');RAS=hx('240618 440c2c 681442 8e205a b23472 cc5088 de729e eb96b6 f4bace fbdce6 fff6f8')
WHT=hx('343a56 50587a 70799a 919ab6 aeb6cc c8cede dce0ea ebeef4 f7f8fb ffffff ffffff');STL=GG.Q['steel'];GOWN=hx('3c4468 565f86 757fa4 959fbe b2bbd2 cad2e2 dde3ee ecf0f6 f8fafd ffffff ffffff');PJ=hx('0a1c40 122c5a 1e4078 2e5896 4472b0 5e8cc6 7ea6d8 a0c0e6 c0d6f0 dceaf8 f8fcff')
SKO=hx('240e0c 42201a 643426 864a34 a46244 bc7a56 d0946c e0ae86 eec6a2 f8dec2 fff2e2');GRH=hx('16161e 26262e 3a3a44 52525c 6c6c76 868690 a0a0a8 bababf d2d2d6 e8e8ea ffffff')
AMB=hx('3a1c04 643408 90500c ba7014 dc921e f2b232 fccc54 fee084 fff0b4 fffae0 ffffff')
CLR=hx('4a6c80 6e92a4 92b4c2 b2ced8 cce2e8 e0f0f4 f0f8fa fafeff ffffff ffffff ffffff')
P2['hair']=GRH
def lathe_(pr,c,n=30,A=None):return RM.lathe(pr,n,A,c)
BT=-.33      # mattress top
def ward():
    P=[(BX(-1.9,2.1,FL-.09,FL,-1.25,6.),None,LIL,'floor','floor')]
    x0,x1,y0,y1=-.18,1.02,.34,1.30;z=-1.25
    P.append((cat(BX(-1.9,x0,FL,2.6,z-.09,z),BX(x1,2.1,FL,2.6,z-.09,z),BX(x0,x1,FL,y0,z-.09,z),BX(x0,x1,y1,2.6,z-.09,z)),None,AQ,'wall','wall'))
    P.append((cat(BX(x0-.05,x0,y0-.05,y1+.05,z-.05,z+.03),BX(x1,x1+.05,y0-.05,y1+.05,z-.05,z+.03),BX(x0-.05,x1+.05,y1,y1+.05,z-.05,z+.03),BX(x0-.10,x1+.10,y0-.06,y0,z-.05,z+.09),BX((x0+x1)/2-.02,(x0+x1)/2+.02,y0,y1,z-.06,z-.01),BX(-1.9,2.1,FL,FL+.10,z,z+.02)),None,WHT,'x','win'))
    P.append((BX(x0-.02,x1+.02,y0-.02,y1+.02,z-.085,z-.08),None,WHT,'x','tsky'))
    cur=grid(lambda u,v:(-1.02+.03*np.sin(u*46)+.02*np.sin(v*5+u*9),lp(FL+.16,1.75,v),lp(-1.2,.5,u)),100,14);P.append((cur,None,RAS,'cloth','cur'));P.append((cyl((-1.02,1.77,-1.25),(-1.02,1.77,.6),.014),None,STL,'gloss','rod'))
    # bedside wall rail
    P.append((BX(-.95,-.30,.30,.42,-1.25,-1.21),None,STL,'x','panel'));P.append((cat(*[cyl((x,.36,-1.21),(x,.36,-1.185),.028,18) for x in(-.82,-.68,-.54)]),None,RAS,'gloss','plug'))
    # bed runs left-right behind him
    P.append((rbox(-1.35,1.45,BT-.15,BT,-.62,.16,.05,4),None,WHT,'cloth','matt'))
    P.append((rbox(.86,1.40,BT-.01,BT+.16,-.55,.02,.07,4),None,AQ,'cloth','pil'));P.append((rbox(-.44,-.10,BT-.01,BT+.17,-.30,.12,.075,4),None,RAS,'cloth','pil2'))
    P.append((cat(BX(-1.32,1.42,BT-.24,BT-.16,-.60,.13),*[cyl((x,BT-.2,zz),(x,FL+.07,zz),.024) for x in(-1.2,1.30) for zz in(-.52,.06)],BX(-1.32,1.42,FL+.20,FL+.24,-.10,-.04)),None,STL,'gloss','bed'));P.append((cat(*[ball((x,FL+.055,zz),(.055,.055,.025)) for x in(-1.2,1.30) for zz in(-.52,.06)]),None,P2['dark'],'gloss','whl'))
    r=np.random.default_rng(2);px,pz=1.20,-.98;P.append((lathe_([(.10,0),(.14,.24),(.155,.24),(.155,.28),(.001,.27)],(px,FL,pz)),None,RAS,'gloss','pot'));lv=[]
    for i in range(20):
        a=r.uniform(0,6.28);L=r.uniform(.3,.62);b=r.uniform(.1,.34);w_=r.uniform(.03,.05)
        def f(u,v,a=a,L=L,b=b,w_=w_):q=u*L;rr=b*u**1.6;s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (px+rr*np.cos(a)-s*np.sin(a),FL+.27+q*(1-.3*u*b)+.25*abs(s),pz+rr*np.sin(a)+s*np.cos(a))
        lv.append(grid(f,12,5))
    P.append((cat(*lv),None,GG.Q['leaf'],'gloss','leaf'));return P
RAW['p_top']=shell(lambda c:(isarm(c)&(c[:,1]>.27))|(tors(c)&(c[:,1]>-.07)&(c[:,1]<.628-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.015+.018*np.clip((.36-v[:,1])/.4,0,1)*(~isarm(v))+.008*isarm(v)*np.clip((.45-v[:,1])/.15,0,1),7)
_pv=np.asarray(RAW['p_top'].vertices);_pk=(~isarm(_pv))&(np.abs(_pv[:,0])<armb(_pv[:,1])-.02)&(_pv[:,0]<0);_pi=np.flatnonzero(_pk)[np.argmin(np.linalg.norm((_pv[_pk]-np.array([-.165,.325,.075]))*[.4,1,1],axis=1))];HOLE=_pv[_pi];HN=np.asarray(RAW['p_top'].vertex_normals)[_pi]        # rest coords of the little opening, right side of the chest
def him(P):return [pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,GRH,'hair','hair'),pose('h_brow',P,GRH,'x','brow'),pose('p_top',P,GOWN,'cloth','top'),pose('h_trou',P,PJ,'cloth','trou'),pose('h_boot',P,RAS,'x','slip')]
def smoothc(p,n=70,s=2.2):
    p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];t=np.linspace(0,u[-1],n);c=np.stack([np.interp(t,u,p[:,i]) for i in range(3)],1);return gaussian_filter(c,(s*n/40,0),mode='nearest')
def tubem(P,r,n=12):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
BAG=np.array([-.30,-.665,.235])
def kit(P,fill=.85):
    """tube from the opening in the shirt to the bag hooked on the bed rail"""
    f=poser(P);h=f(np.array([HOLE,HOLE+HN*.008]),'p_top');d=h[1]-h[0];d/=np.linalg.norm(d);s=h[0]+d*.01
    x,y,z=BAG;C=smoothc([s,s+d*.05,s+d*.07+np.array([-.02,-.07,.05]),(-.25,-.10,.34),(-.29,-.30,.36),(x+.02,y+.31,z+.05),(x,y+.20,z)],90,1.3)
    o=[(tubem(C,.0105),None,AMB,'gloss','tube')]
    b=rbox(x-.115,x+.115,y-.19,y+.17,z-.035,z+.035,.03,4);v=np.asarray(b.vertices);yf=y-.19+.33*fill;c=v[np.asarray(b.faces)].mean(1)[:,1];F=np.asarray(b.faces)
    v2=v.copy();bul=np.exp(-((v[:,1]-(y-.08))/.11)**2)*.8;v2[:,2]=z+(v[:,2]-z)*(1+.9*bul);v2[:,0]=x+(v[:,0]-x)*(1+.10*bul-.16*ss_(v[:,1],y+.05,y+.17))
    o+=[(trimesh.Trimesh(v2,F,process=False),v,CLR,'gloss','bag')]
    o.append((cat(rbox(x-.10,x+.10,y+.155,y+.195,z-.012,z+.012,.006,2),*[cyl((x+sx*.075,y+.19,z),(x+sx*.05,y+.27,z-.05),.007) for sx in(-1,1)],cyl((x-.05,y+.27,z-.05),(x+.05,y+.27,z-.05),.007)),None,WHT,'gloss','hang'));return o,C,yf
def tissue(P,k=1.):
    f=poser(P);q=f(np.array([[0,.728,.100],[0,.728,.0]]),'h_hair');c=q[0];d=(q[0]-q[1]);d/=np.linalg.norm(d);u=np.cross([0,1,0],d);u/=np.linalg.norm(u);w=np.cross(d,u);r=np.random.default_rng(3)
    def g(a,b):x=(a-.5)*.175;y=(b-.5)*.150-.012;return c+u*x+w*y+d*(.012+.012*np.sin(a*13+b*5)+.010*np.cos(b*16+a*4)-3.2*(x*x+y*y))
    return (grid(g,26,22),None,WHT,'x','tiss')
def paintbag(d,yf):
    A=d['A'];nm=np.array(d['names']+['']);p=nm[d['pid']];k=(p=='bag')&~d['e'];b=np.tile(B8,(66,38))[:520,:300];px=1/d['ppm'];x=A[...,0]-BAG[0];y=A[...,1]-BAG[1]
    f=k&(A[...,1]<yf);d['ovm']|=f;d['ovc'][f]=AMB[np.clip(np.floor(np.clip(d['v']*.92-.05,0,.999)*10+b*.7),0,9).astype(int)][f];l=k&(np.abs(A[...,1]-yf)<px*.8);d['ovm']|=l;d['ovc'][l]=(255,246,200)
    for i in range(1,8):yy=-.19+i*.04125;q=k&(np.abs(y-yy)<px*.55)&(x>.02)&(x<(.082 if i%2==0 else .055));d['ovm']|=q;d['ovc'][q]=(70,90,130)
    q=k&(x<-.055)&(x>-.075)&(y<.12);d['ovm']|=q;d['ovc'][q]=np.clip(d['ovc'][q]*0+np.array([255,250,226]),0,255)
def paintm(d,o=1.,mouth=0.,smile=0.,brow=0.,gaze=0.,big=None):
    """dots on the pyjamas, the opening with its dressing, stubble, face"""
    A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];nm=np.array(d['names']+['']);p=nm[d['pid']];px=1/d['ppm'];r=np.random.default_rng(5);M_=np.zeros(p.shape,bool);C_=np.zeros(p.shape+(3,));b=np.tile(B8,(p.shape[0]//8+1,p.shape[1]//8+1))[:p.shape[0],:p.shape[1]]
    def put_(k,c):k=k&~d['e'];M_[k]=True;C_[k]=c if np.ndim(c)<2 else c[k]
    pl=lambda P_,g=1.,o_=0.:P_[np.clip(np.floor(np.clip(d['v']*g+o_,0,.999)*len(P_)+b*.7),0,len(P_)-1).astype(int)]
    T=p=='top';ar=isarm(A.reshape(-1,3)).reshape(p.shape);q=np.where(ar,np.arctan2(z+.03,np.abs(x)-.185-(.555-y)*.458)*.05,np.arctan2(x,z)*.165);S=.040;iy=np.floor(y/S);fx=((q/S+.5*(iy%2))%1-.5)*S;fy=(y/S-iy-.5)*S;dot=np.hypot(fx,fy)<max(.0066,px*.95);put_(T&dot,pl(PJ,.95))
    k=T&~ar&(z>0)&(np.abs(x)<max(.0016,px*.5));put_(k,pl(GOWN,.55))
    if px<.006:
        for yy in np.arange(.02,.58,.09):put_(T&~ar&(z>0)&(np.hypot(x,y-yy)<max(.006,px*1.3)),(64,104,170))
    # dressing + slit on the right side
    D=np.hypot(0,0);an=np.arctan2(x,z);h=T&~ar&(x<0);dz=(z-HOLE[2]);dy=y-HOLE[1];k=h&(np.abs(dz)<.034)&(np.abs(dy)<.040);put_(k,pl(WHT,.9,.12));put_(k&((np.abs(np.abs(dz)-.032)<px*.6)|(np.abs(np.abs(dy)-.038)<px*.6)),(90,150,190));put_(h&(np.hypot(dz,dy)<max(.013,px*1.2)),(40,44,84))
    sk0=p=='skin';fr=sk0&(z>.02);X_=np.abs(x);n=r.random(x.shape)
    be=sk0&(z>-.02)&(y<np.interp(X_,[0,.028,.046,.058,.066],[.752,.755,.760,.786,.810]))&(y>np.interp(X_,[0,.03,.055,.07],[.682,.688,.712,.75]))&~(((X_/.0265)**2+((y-.7365)/.0095)**2)<1);put_(be&(n<.52),np.clip(pl(SKO)*.45+np.array([112,112,120])*.50*(d['v'][...,None]+.45),0,255));put_(be&(n>.93),(206,206,210))
    hr=p=='hair';nn=gaussian_filter(r.standard_normal(hr.shape),(1.2,.6));nn/=nn.std();put_(hr&(nn>.8),np.clip(d['im']*1.18+16,0,255));put_(hr&(nn<-.8),d['im']*.6);f2=cv2.dilate(hr.astype(np.uint8),np.ones((3,3)))>0;put_(sk0&f2&(r.random(hr.shape)<.5),(110,96,96))
    ex,ey,my,w_=.0325,.8095,.7365,.0250+.003*smile
    fine=px<.0032
    for s in(-1,1):
        e=(x-s*ex)*s;q=y-ey+e*-.05
        if not fine:
            k=fr&(np.abs(e)<.0165)
            if o<.3:put_(k&(np.abs(q)<max(px*.55,.002)),(34,14,14))
            else:hh=max(.0068,px*.95)*min(1.1,.55+.45*o);put_(k&(np.abs(q)<hh),(236,226,216));put_(k&(np.abs(q)<hh)&(np.abs(x-s*ex-gaze)<max(.0062,px*.7)),(26,12,12));put_(k&(q>=hh*.85)&(q<hh*.85+px),(28,12,12))
        else:
            u=np.clip(1-(e/.0158)**2,0,1);h=.0088*u**.7*max(o,.001);lo=-.0054*u**.8+(.0016*u*smile);t=lo+h*1.35 if o>.08 else lo+.001
            put_(fr&(np.abs(e)<.0175)&(q>=t)&(q<t+.0052),pl(SKO,.86))
            if o>.08:
                op=fr&(np.abs(e)<.0158)&(q<t)&(q>lo);put_(op,(236,228,220));gx=x-s*ex-gaze;put_(op&(np.hypot(gx,q-.0008)<.0066),(84,48,26));put_(op&(np.hypot(gx,q-.0008)<max(.0032,px*.8)),(10,6,8));put_(op&(np.hypot(gx+.0028,q-.0032)<max(.0014,px*.55)),(255,252,240))
            put_(fr&(np.abs(e)<.0166)&(q>=t-px*.2)&(q<t+max(.0020,px*.85)),(30,12,14));put_(fr&(np.abs(e)<.014)&(np.abs(q-lo+.0045)<px*.5),pl(SKO,.62))
            for j in(-1,0,1):put_(sk0&(e>.021)&(e<.030)&(np.abs(q-(e-.021)*j*.6)<px*.5),pl(SKO,.62))
        yb=.0170+.006*max(brow,-.4*brow)+.004*(1-(e/.018)**2)-(.011*np.clip(.010+e,0,.026)/.026)*max(0,-brow);put_(sk0&(z>0)&(np.abs(e)<.021)&(np.abs(q-yb)<max(.0030,px*.55)),(70,68,76))
    u=np.clip(1-(x/w_)**2,0,1);q=y-my+.001-smile*(5.4*x*x-.0012);op_=.0200*mouth*u**.6;up=.0050*u;lo=.0074*u
    if fine:
        put_(fr&(q<up)&(q>-lo-op_),(166,84,76));put_(fr&(q<.0010)&(q>-op_-.0010)&(np.abs(x)<w_*1.03),(44,10,14))
        if mouth>.12:put_(fr&(q<-.0002)&(q>-min(.0058,.02*mouth*.7))&(np.abs(x)<w_*.84),(242,236,224))
        if smile>.3:
            for s in(-1,1):xf=.026+.012*np.clip((.752-y)/.026,0,1)**.8;put_(fr&(np.abs(x*s-xf)<max(.0010,px*.5))&(y>.722)&(y<.752),pl(SKO,.55))
        for s in(-1,1):put_(fr&(((x-s*.0085)/.0046)**2+((y-.7575)/.0025)**2<1),(84,36,30))
        for yy in(.846,.857):put_(sk0&(np.abs(y-yy-.004*np.cos(x*42))<px*.5)&(X_<.036),pl(SKO,.66))
    else:put_(fr&(np.abs(x)<.020)&(np.abs(q)<max(.003+.011*mouth,px*.5)),(70,22,24))
    d['ovm'],d['ovc']=M_,C_;return d
SUNW=np.array([-.55,-.62,.62])
def shot(P,cam,parts=(),aon=8,hold_=None,tis=False,fill=.85,scene=True,**k):
    kp,C,yf=kit(P,fill);ps=(ward() if scene else [])+him(P)+kp+list(parts)+([tissue(P)] if tis else [])
    d=render(ps,cam,aon=aon,aol=.3,edge=.016,shadow=np.array([.55,-.80,-.35]));paintm(d,**k);paintbag(d,yf);p=np.array(d['names']+[''])[d['pid']]
    if parts and 'fskin' in d['names']:
        m0,c0=d['ovm'],d['ovc'].copy();RM.paint(d,1.,.10,-.3,0,who='fskin',bd=False);c0[d['ovm']]=d['ovc'][d['ovm']];d['ovm'],d['ovc']=m0|d['ovm'],c0
    for q in('im','su'):d[q][d['ovm']]=d['ovc'][d['ovm']].astype(np.uint8)
    lit=(d['sh']>0)&(d['N']@(-np.array([.55,-.80,-.35])/1.03@cam['R'].T)>.0);im=d['im']*np.array([.86,.86,.98]);im[lit]=(d['su']*np.array([1.10,1.04,.94]))[lit];im[d['e']]=(24,14,36);im=np.clip(im,0,255).astype(np.uint8)
    man=np.isin(p,['skin','hair','brow','top','trou','slip','tiss']);tb=proj(cam,C)[:,:2];bg=proj(cam,np.array([BAG+[-.13,.17,.03],BAG+[.13,-.19,.03]]))[:,:2]
    return dict(im=im,sky=(p=='tsky')|~d['m'],man=man,bagm=np.isin(p,['bag']),tubem=p=='tube',tube=tb,bag=bg,yf=proj(cam,np.array([BAG[0],yf,BAG[2]+.05]))[1],mouth=proj(cam,poser(P)(np.array([[0,.735,.10]]),'h_hair'))[0,:2],chest=proj(cam,poser(P)(np.array([[-.06,.42,.14]]),'p_top'))[0,:2],hole=tb[0])
S0=dict(root=(.10,BT+.10,.10),rroot=(0,38,0),hipL=(-86,0,-9),hipR=(-84,0,9),knL=(80,0,0),knR=(80,0,0),waist=(4,0,0),neck=(2,-26,0),shL=(-24,0,-12),shR=(-6,0,26),elL=(-34,0,0),elR=(-44,0,0))
WC=camera(-6,9,250,(-.04,-.14,0));CC_=camera(-4,4,470,(.10,.30,.2))
def hold(P,pt,side,dn=.25,down=(0,-1,.2),pn=None,x0=None):
    """palm on a point; down = where the fingers point, pn = where the palm faces"""
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);A=np.stack([wr,lp(wr,tip,.5),tip,lp(wr,tip,.5)+np.array([0,0,.05])]);n_=lambda v:np.array(v,float)/np.linalg.norm(v);d0=n_(down);x0=np.array([-45,0,0,-60,-10*s,0,0] if x0 is None else x0,float)
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');d=n_(q[2]-q[0]);v=1200*((q[1]-pt)**2).sum()+dn*(1-d@d0)+.00003*((x[:6]-x0[:6])**2).sum()+.00001*x[6]**2+.02*max(0,x[3]+5)+.004*max(0,abs(x[6])-100)
        return v+(0 if pn is None else dn*1.3*(1-n_(q[3]-q[1])@n_(pn)))
    r=min((minimize(f,x0+np.random.default_rng(i).normal(0,28,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=2600,maxfev=2600,adaptive=True)) for i in range(7)),key=lambda r:r.fun);x=r.x;print('hold',side,round(r.fun,4),x.round(0).tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
def poses():
    f_=A_+'poses.pkl'
    if os.path.exists(f_) and 'pose' not in which:return pickle.load(open(f_,'rb'))
    o={};P=hold(S0,np.array([-.25,BT+.215,.0]),'R',dn=.4,down=(-.75,-.15,.55),pn=(0,-1,0));q=poser(P)(np.array([[.12,-.25,.085],[.12,-.35,.08]],float),'h_trou');P=hold(P,q[0]+np.array([0,.03,0]),'L',dn=.5,down=q[1]-q[0],pn=(0,-1,0));o['calm']=P
    def mouth(Q,off=.030):q=poser(Q)(np.array([[0,.722,.10+off],[0,.722,0.]]),'h_hair');return hold(Q,q[0],'L',dn=.35,down=(-.80,.55,-.1),pn=q[1]-q[0])
    o['c0']=mouth(dict(P,waist=(10,0,0),neck=(10,-22,0)));o['c1']=mouth(dict(P,waist=(24,0,0),neck=(24,-18,0)))
    Q=dict(P,waist=(12,0,0),neck=(8,-20,0));o['hurt']=hold(Q,poser(Q)(np.array([[-.03,.44,.17]],float),'p_top')[0],'L',dn=.4,down=(-.9,.25,0),pn=(-.5,0,-.85));pickle.dump(o,open(f_,'wb'));return o
DOC=dict(root=(.62,.0,-.02),rroot=(0,-62,0),neck=(16,-10,0),shL=(-20,0,-10),shR=(-28,0,8),elL=(-50,0,0),elR=(-46,0,0),sc=.97,sx=.88)
NAV=hx('0a1030 141c48 202c62 304080 42569e 5a70b8 768cce 98abe0 bac8ee dce4f8 f8faff')
def doctor(P):
    """woman doctor: long white coat over navy, raspberry hijab"""
    R=herb(P,True);o=[]
    for m,rest,pal,st,nm in R:o.append((m,rest,RAS if nm=='hijab' else (WHT if nm in('top','robe') or pal is PL_['peri'] else pal),st,'dtop' if nm=='top' else nm))
    return o
def seq2(a,b,k):return mix(a,b,k)
if __name__=='__main__' and 'test' in which:
    O=poses();T=[shot(O['calm'],WC,aon=3,smile=1.8,o=.9),shot(mix(O['c0'],O['c1'],.3),CC_,aon=3,o=.05,mouth=.8,brow=-1,tis=True)]
    D=hold(DOC,poser(O['calm'])(np.array([[.20,.52,-.02]],float),'p_top')[0]+np.array([.02,.05,0]),'R',dn=.3,down=(-.9,-.2,.2),pn=(0,-1,0));pickle.dump(D,open(A_+'doc.pkl','wb'));T.append(shot(O['calm'],WC,parts=doctor(D),aon=3,smile=.3,o=1.));T.append(shot(O['calm'],camera(-4,5,330,(.22,.20,.2)),parts=doctor(D),aon=3,smile=.3,o=1.))
    cv2.imwrite(HERE+'t/w.png',cv2.resize(np.concatenate([a['im'] for a in T],1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0));print(time.time()-t0)

DC=camera(-4,5,330,(.27,.20,.2))
def br(P,b):return dict(P,waist=np.array(P['waist'])+[-2.2*b,0,0],neck=np.array(P['neck'])+[1.6*b,0,0])
if __name__=='__main__' and 'bake' in which:
    O=poses();D=pickle.load(open(A_+'doc.pkl','rb'));T=[];R={};mxx=lambda k:mix(O['c0'],O['c1'],k);DR_=('X','d')
    def go(n,l):R[n]=l;T.extend(a['im'] for a in l);print(n,round(time.time()-t0),flush=True)
    go('Wsm',[shot(br(O['calm'],b),WC,smile=1.8,o=.85,fill=1.) for b in(0,1)]);go('Wemp',[shot(O['calm'],WC,smile=1.8,o=.85,fill=0.)])
    go('Wco',[shot(mxx(k),WC,o=.05,mouth=.8,brow=-1,tis=True,fill=1.) for k in(0,1)])
    go('Csm',[shot(br(O['calm'],b),CC_,smile=1.8,o=o_,mouth=m_) for b,o_,m_ in((0,.85,.22),(1,.8,.26),(.5,.03,.24))])
    go('Cco',[shot(mxx(k),CC_,o=o_,mouth=.7,brow=-1,tis=True) for k,o_ in((0,.6),(.3,.05),(.65,.05),(1,.05))])
    go('Chu',[shot(br(O['hurt'],b),CC_,o=o_,mouth=m_,smile=-1.4,brow=-1) for b,o_,m_ in((0,.55,.28),(1,.15,.45))])
    go('Dli',[shot(br(O['calm'],b),DC,parts=doctor(D),o=1.,mouth=m_,brow=-.3,gaze=.003) for b,m_ in((0,.05),(1,.45))])
    BC=camera(-6,9,880,tuple(BAG+[.0,.045,0]));go('Bag',[shot(O['calm'],BC,fill=f) for f in(1.,0.)])
    dump('ward',R);cv2.imwrite(HERE+'t/ward.png',cv2.resize(np.concatenate(T[14:],1)[...,::-1],None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA))
