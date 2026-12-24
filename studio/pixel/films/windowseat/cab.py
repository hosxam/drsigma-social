"""the night cabin and the two people in it"""
import sys;sys.path[:0]=['/home/claude/px/vid/windowseat']
import bk_wire as B
from bk_wire import *
from bedr import _c,minimize
import time;t0=time.time()
V=lambda p,m,s,n:(m,None,p,s,n)
FLR=-.555;MTC=-.115;XW=-.76
HX,GX_=-.42,.13           # her seat, his seat
_X0={}
def ik(P,pt_,side,down,palm,key=None):
    s=-1 if side=='R' else 1;H_=_c*np.array([-s,1,1]);tip=H_[H_[:,1]<np.quantile(H_[:,1],.12)].mean(0);wr=H_[H_[:,1]>np.quantile(H_[:,1],.90)].mean(0);mid=lp(wr,tip,.55);A=np.stack([wr,mid,tip,mid+[0,0,.05]]);u=lambda q:np.array(q,float)/np.linalg.norm(q);d0=u(down);n0=u(palm);key=key or side;w=_X0.get(key);x0=np.array([-45,0,0,-60,-10*s,0,0],float) if w is None else w
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');return 900*((q[1]-pt_)**2).sum()+.3*(1-u(q[2]-q[0])@d0)+.3*(1-u(q[3]-q[1])@n0)+.00003*((x-x0)**2).sum()
    k=4 if w is None else 1;r=min((minimize(f,x0+np.random.default_rng(i).normal(0,28,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,adaptive=True)) for i in range(k)),key=lambda r:r.fun);x=r.x;_X0[key]=x;print('ik',key,round(r.fun,3),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
DEF=dict(sc=.95,sx=.78,twL=0.,twR=0.)
def lapm(P,pal,nm,w=1.,drop=-.15,st='cloth',grow=0.):
    s_=np.linspace(0,1,60);pth=lambda s:np.array([0,np.interp(s,[0,.15,.6,.78,1],[.17,.04,.045,.0,drop]),np.interp(s,[0,.15,.6,.78,1],[-.01,.05,.35,.445+grow,.475+grow])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,80,endpoint=False);R_=[]
    for i,s in enumerate(s_):n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);f=(.007*np.sin(th*8+s*5))*min(1,s*3);R_.append(C[i]+np.outer((np.interp(s,[0,.2,1],[.20,.258,.268])*w+f)*np.sin(th),[1,0,0])+np.outer((np.interp(s,[0,.2,1],[.14,.138,.126])*(1+grow)+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);return (trimesh.Trimesh(P['sc']*((v*np.array([P['sx'],1,1]))@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v,pal,st,nm)
def upper(P,tun,hij,skin,nm=''):
    R=[pose('f_skin',P,skin,'skin','fskin'),pose('f_hijab',P,hij,'cloth','hijab'),armcut('h_skinc',P,skin,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,tun,'cloth',lambda c:c[:,1]>-9),bibm(P,hij,'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,tun,'cloth','top'));return R
def seated(P,nm='',tun=K.TUN,hij=K.HIJ,tr=K.NAV,skin=K.SKW,sock=K.SHOE):
    P=dict(DEF,**P);R=upper(P,tun,hij,skin);R.append(lapm(P,tun,'lap',drop=-.13));R.append(pose('h_trou',P,tr,'cloth','trou'));R.append(pose('h_boot',P,sock,'x','shoe'));return [q[:4]+(q[4]+nm,) for q in R]
def standing(P,nm='',tun=K.TUN,hij=K.HIJ,tr=K.NAV,skin=K.SKW,sock=K.SHOE):
    P=dict(DEF,**P);R=upper(P,tun,hij,skin)[:5];m=RAW['tunl'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,tun,'cloth','top'));R.append(pose('h_trou',P,tr,'cloth','trou'));R.append(pose('h_boot',P,sock,'x','shoe'));return [q[:4]+(q[4]+nm,) for q in R]
def man_(P,blanket=True,top=K.GREEN,skin=K.SKD,tr=K.GREY,nm='D'):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);R=[pose('h_skinc',P,skin,'skin','skin'),pose('h_hair',P,K.HAIRP,'hair','hair'),pose('h_brow',P,K.HAIRP,'x','brow'),pose('h_trou',P,tr,'cloth','trou'),pose('h_boot',P,K.STL,'x','shoe'),armcut('m_slv',P,top,'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);v2=v+np.asarray(m.vertex_normals)*.012;R.append((trimesh.Trimesh(poser(P)(v2,'b_tee'),m.faces,process=False),v,top,'cloth','top'))
    if blanket:R.append(lapm(P,K.PLAID,'blk',w=1.12,drop=-.34,st='cloth',grow=.05))
    return [q[:4]+(q[4]+nm,) for q in R]
# ---------------------------------------------------------------- the cabin
def seat(x,z,w=.235):
    """one seat: cushion, back with a wing, cream headrest cloth"""
    def bk(u,v):       # front of the back rest, u across, v up
        X=lp(-w,w,u);Y=lp(-.13,.70,v);b=.045*abs(2*u-1)**3+.028*math.sin(v*3.1)-.05*v;return (x+X*(1-.10*max(0,v-.75)*4*abs(2*u-1)),Y,z-.245+b)
    b=rbox(x-w,x+w,-.16,.72,z-.36,z-.25,.045,5);q=b.vertices.copy();t=np.clip((q[:,1]+.16)/.88,0,1);q[:,2]+=.05*np.sin(t*3.1)-.06*t+.05*np.abs((q[:,0]-x)/w)**4*(q[:,2]>z-.30);b=trimesh.Trimesh(q,b.faces,process=False)
    hq=rbox(x-w*.74,x+w*.74,.50,.735,z-.31,z-.255,.03,4);r=hq.vertices.copy();r[:,2]+=.03*np.abs((r[:,0]-x)/w)**2*1.6+.005;hq=trimesh.Trimesh(r,hq.faces,process=False)
    return [V(K.SEATC,cat(b,rbox(x-w+.01,x+w-.01,-.24,-.115,z-.27,z+.24,.05,5)),'cloth','seat'),V(K.CREAM,hq,'cloth','hdr')]
def arms_(xs,z):return [V(K.STL,cat(*[rbox(x-.026,x+.026,.055,.095,z-.26,z+.17,.016,3) for x in xs],*[rbox(x-.018,x+.018,-.2,.06,z-.24,z-.14,.010,2) for x in xs]),'gloss','arm')]
def base(xs,z):return [V(K.STL,cat(*[cyl((x,-.22,z+d),(x,FLR,z+d*1.25),.018) for x in xs for d in(-.2,.18)],cyl((xs[0],-.23,z+.18),(xs[-1],-.23,z+.18),.016),cyl((xs[0],-.23,z-.2),(xs[-1],-.23,z-.2),.016)),'gloss','leg')]
WZ=(-.92,-.36,.20,.76);WYC=.50
def shellx(y):return XW+np.where(y>.75,.55*(y-.75)**2,0)+.10*np.clip(-.2-y,0,1)**2*4
def se(n,a,b,p=.5):th=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(th),np.sin(th);return a*np.sign(c)*np.abs(c)**p,b*np.sign(s)*np.abs(s)**p
def hull(z0=-2.7,z1=2.6):
    P=[V(K.WALL,grid(lambda u,v:(float(shellx(lp(FLR,1.28,v))),lp(FLR,1.28,v),lp(z0,z1,u)),60,60),'wall','hull')]
    P.append(V(K.WALL,cat(*[grid(lambda u,v,z=z:(float(shellx(lp(FLR,1.22,v)))+.006,lp(FLR,1.22,v),z-.006+.012*u),2,40) for z in(-1.76,-1.2,-.64,-.08,.48,1.04,1.6)]),'x','rib'))
    fr=[];gl=[];sh=[]
    for z in WZ+(-1.48,-2.04,1.32,1.88):
        cz,cy=se(48,.118,.172);R_=[]
        for r,d in((1.34,.004),(1.30,.022),(1.12,.026),(1.0,.006),(.96,-.004)):R_.append(np.stack([np.full(48,XW+d),WYC+cy*r,z+cz*r],1))
        fr.append(loft(R_));g=np.stack([np.full(48,XW+.004),WYC+cy*.99,z+cz*.99],1);gl.append(trimesh.Trimesh(np.concatenate([g,[[XW+.004,WYC,z]]]),[[j,48,(j+1)%48] for j in range(48)],process=False));gl[-1]=cat(gl[-1],trimesh.Trimesh(gl[-1].vertices,gl[-1].faces[:,::-1],process=False))
    P+=[V(K.CREAM,cat(*fr),'x','frame'),V(K.STL,cat(*gl),'flatc','sky')]
    P.append(V(K.CREAM,rbox(XW-.02,XW+.035,-.02,.02,z0,z1,.012,2),'x','ledge'))
    return P
def bins(z0=-2.6,z1=.30,c0=-2.9,c1=.9,b2=-.55):
    P=[]
    def b(u,v):a=v*math.pi*.5;return (lp(-.72,-.30,math.sin(a)),1.12+.30*(1-math.cos(a))*0+.0+.34*(v)**1.5,lp(z0,z1,u))
    P.append(V(K.CREAM,cat(rbox(XW+.05,-.26,1.02,1.40,z0,z1,.07,5)),'x','bin'));P.append(V(K.STL,cat(*[BX(-.262,-.256,1.04,1.38,z-.006,z+.006) for z in np.arange(z0+.3,z1,.62)],*[BX(-.262,-.250,1.10,1.125,z+.25,z+.37) for z in np.arange(z0+.3,z1-.3,.62)]),'x','gap'));P.append(V(K.AMB,BX(XW+.10,-.33,1.010,1.018,z0,z1),'flatc','led'))
    P.append(V(K.CREAM,rbox(.86,1.5,1.02,1.40,z0,b2,.07,5),'x','bin2'));P.append(V(K.WALL,BX(-1.6,2.4,1.62,1.66,c0,c1),'x','ceil'));P.append(V(K.AMB,BX(-.18,.80,1.605,1.615,z0,min(z1,c1)),'flatc','led2'))
    return P
def cabin():
    P=[V(K.CARP,BX(-1,2.6,FLR-.05,FLR,-2.9,3.4),'rug','floor')]+hull()+bins()
    P.append(V(K.AMB,cat(*[BX(.44,.455,FLR,FLR+.012,z,z+.16) for z in np.arange(-2.6,3.2,.30)]),'flatc','strip'))
    P.append(V(K.WALL,BX(-1.6,2.6,FLR,2.0,-2.95,-2.88),'wall','bulk'))
    for i,z in enumerate((0.,-.86,-1.72)):
        for x in(HX,GX_):P+=seat(x,z)
        for x in(1.02,1.55):P+=seat(x,z)
        P+=base((HX-.2,GX_+.2),z)+arms_((HX-.265,(HX+GX_)/2,GX_+.265,.76),z)
    return P
# fill from the front left, amber reading lamp above her, cool window, warm floor strip
PLC=[((-.1,1.3,2.4),2.5,.35),((-.36,1.02,.40),.80,.20),((XW+.12,.52,.30),.55,.30),((.55,-.45,.6),.60,.35)]
def plaid(d):
    nm=np.array(d['names']+['']);k=nm[d['pid']]=='blkD'
    if k.any():
        A=d['A'];u=np.arctan2(A[...,0],.2)*3.2;w=A[...,2]*3.0-A[...,1]*3.0;a_=(u%1<.30);b_=(w%1<.30);d['v']=np.where(k,d['v']-.13*a_-.13*b_,d['v']);c=k&(((u%1)>.60)&((u%1)<.68)|((w%1)>.60)&((w%1)<.68));d['v'][c]+=.16
MASK=None
def mask_(d,up=0.):
    """sleep mask from rest coordinates: over the eyes (0) or pushed up on the forehead (1)"""
    nm=np.array(d['names']+['']);A=d['A'];p=nm[d['pid']];h=np.isin(p,['skinD','hairD','browD']);y0=.8095+.052*up;x,y,z=A[...,0],A[...,1],A[...,2];w=.0185+.004*np.exp(-((np.abs(x)-.033)/.02)**2);w=np.where(z>.035,w,.007);k=h&(np.abs(y-y0)<w);P=hx('0a0c2c 161a4c 262c72 3c4498 5a64b8 8690d4 bcc4ee');v=np.clip(d['v'],0,.99);return k,P[(v*7).astype(int)],(h&(np.abs(np.abs(y-y0)-w)<.0022))
def lit(d,day=0.):
    e=d['e'];plaid(d);nb=np.isin(np.array(d['names']+[''])[d['pid']],['bin','ceil','bin2']);d['PL'][1]=np.where(nb,d['PL'][1]*.12,d['PL'][1]);L=[np.minimum(p*g,1.3) for p,g in zip(d['PL'],(1.35,1.7,1.3,1.3))];a=pal_(d,.12+.66*d['v']+.14*np.minimum(L[0],1)+.16*L[1]);G=(np.array([.27,.33,.56])+q8(L[0])*np.array([.26,.31,.44])+q8(L[1])*np.array([1.0,.72,.38])+q8(L[2])*(np.array([.14,.28,.56])*(1-day)+np.array([.95,.56,.30])*day)+q8(L[3])*np.array([.34,.20,.10]));a=a*G
    if MASK is not None and 'skinD' in d['names']:k,c,r=mask_(d,MASK);a[k]=(c*G)[k];a[r]=(8,8,26)
    a[e]=a[e]*.10+np.array([6,6,18]);nm=np.array(d['names']+['']);p=nm[d['pid']];k=np.isin(p,['led','led2','strip','scr']);a[k]=d['su'][k]*np.array([1.,.93,.8]);a[~d['m']]=(14,18,44);return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],sky=(p=='sky')&~e,z=d['z'].astype(np.float32),p=d['pid'].astype(np.int16),names=d['names'])
def shotx(parts,cam,faces=(),aon=10,w=300,h=520,pls=PLC,lt=lit,man=None):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        r2=dict(d);r2['names']=[('fskin' if n==who else 'zz' if n=='fskin' else n) for n in d['names']];paint(r2,**dict(dict(o=1.,mouth=0.,brow=0.,bd=False,gaze=0.,gy=0.),**kw),who='fskin')
        if m is None:m,c=r2['ovm'].copy(),r2['ovc'].copy()
        else:q=r2['ovm'];m|=q;c[q]=r2['ovc'][q]
    if man is not None:
        global MASK
        MASK=man[2];nm=d['names'];d['names']=[('skin' if n=='skinD' else n) for n in nm];faceit(d,man[0],man[1],who='skin');d['names']=nm
    if m is not None:d['ovm'],d['ovc']=m,c
    return lt(d)
def pt(cam,q,w=300,h=520):return [tuple(float(a) for a in v[:2]) for v in proj(cam,np.array(q,float),w,h)]
SITW=dict(root=(HX,MTC+.095,-.10),rroot=(0,4,0),hipL=(-86,0,-3),hipR=(-86,0,3),knL=(84,0,0),knR=(84,0,0),anL=(0,0,0),anR=(0,0,0),waist=(-2,0,0),neck=(8,0,0),shL=(-24,0,-4),shR=(-24,0,4),elL=(-46,-22,0),elR=(-46,22,0),sc=.95,sx=.78)
SITM=dict(root=(GX_,MTC+.100,-.09),rroot=(0,0,0),hipL=(-84,0,-8),hipR=(-84,0,6),knL=(66,0,0),knR=(74,0,0),anL=(6,0,0),anR=(0,0,0),waist=(-6,0,3),neck=(16,-4,20),shL=(-18,0,0),shR=(-18,0,0),elL=(-58,-34,0),elR=(-58,34,0),sc=1.,sx=.92)
WAKE=dict(SITM,neck=(2,-30,0),waist=(-2,0,0))
def lcl(P,x,y,z):return P['sc']*(np.array([x*P['sx'],y,z])@rot(*P['rroot']).T)+np.array(P['root'])
def hands(P,R=None,L=None,k=''):
    if R:P=ik(P,lcl(P,*R[0]),'R',R[1],R[2],key='R'+k)
    if L:P=ik(P,lcl(P,*L[0]),'L',L[1],L[2],key='L'+k)
    return P
def shift(P,k):return dict(P,hipL=(-86-8*k,0,-3-5*k),anL=(24*k,0,0),knL=(84+4*k,0,0),neck=(8+8*k,-6*k,0))
CW=camera(-30,9,196,(-.16,.27,-.05));CB2=camera(-24,7,370,(-.16,.42,-.02));CL=camera(-24,16,330,(-.18,-.24,.18))
CA=camera(170,5,200,(.52,.33,.55))
def walk(p):
    a=2*np.pi*p;P=dict(neck=(4,0,0),waist=(3,0,1.5*np.sin(a)))
    for s,f in(('L',a),('R',a+np.pi)):
        h=-22*np.sin(f)+2;sw=max(0,np.cos(f));k=6+46*sw**1.4;P['hip'+s]=(h-k*.22,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(-(h-k*.22)-k+(8*np.sin(f+2.6) if np.cos(f)<0 else 10*sw),0,0);P['sh'+s]=(20*np.sin(f),0,-13 if s=='L' else 13);P['el'+s]=(-22-10*np.sin(-f),0,0)
    return P
def mv(L,dz):
    return [(trimesh.Trimesh(np.asarray(q[0].vertices)+[0,0,dz],q[0].faces,process=False),)+q[1:] for q in L]
_AC={}
def aislecab(ph=0.):
    if not _AC:
        g=globals();w0=g['WZ'];g['WZ']=tuple(np.arange(-.55,6,.43));_AC['h']=[q for q in hull(-1.4,6.) if q[4]!='rib'];g['WZ']=w0
        P=[]
        for i in range(7):
            z=-.31+.86*i+.86
            for x in(HX,GX_,1.04,1.57):
                if z<.4 and x>0:continue
                P+=seat(x,z);P+=[V(K.STL,rbox(x-.15,x+.15,.30,.50,z-.375,z-.345,.012,3),'gloss','scf'),V(K.VEIN[3:8],BX(x-.13,x+.13,.32,.48,z-.379,z-.372),'flatc','scr'),V(K.CREAM,rbox(x-.17,x+.17,.02,.24,z-.385,z-.350,.012,3),'x','tray')]
            P+=base((HX-.2,GX_+.2),z)+arms_((HX-.265,(HX+GX_)/2,GX_+.265,.78),z)
        P.append(V(K.AMB,cat(*[BX(x,x+.015,FLR,FLR+.012,z,z+.16) for z in np.arange(-1.14,6.4,.86/3) for x in(.43,.765)]),'flatc','strip'));_AC['m']=P
    fx=[V(K.CARP,BX(-1,2.6,FLR-.05,FLR,-3.2,5.8),'cloth','floor'),V(K.WALL,BX(-1.6,2.8,FLR,2.0,5.7,5.8),'wall','bulk')]+bins(.35,6.,.9,6.,6.)
    return fx+mv(_AC['h'],-ph*.86)+mv(_AC['m'],-ph*.86)
PLW=[((.5,1.5,-1.6),2.4,.35),((.6,1.5,1.2),1.1,.25),((XW+.12,.52,.30),.55,.30),((.60,-.50,.1),.75,.35)]
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0),flush=True)
def prev(n,L,k=1.5):
    o=[]
    for a in L:b=a['im'].copy();b[~a['m']]=(70,60,90);b[a['sky']]=(30,60,120);o.append(b)
    cv2.imwrite(TT+n+'.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def poses():
    f=A_+'poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    H0=hands(SITW,((-.085,.205,.27),(.45,-.12,1),(0,-1,.15)),((.085,.205,.27),(-.45,-.12,1),(0,-1,.15)),'h')
    M0=hands(SITM,((-.055,.17,.175),(1,-.25,.12),(0,-.2,-1)),((.055,.215,.185),(-1,-.25,.12),(0,-.2,-1)),'m')
    T=lcl(M0,-.175,.60,-.02);T1=dict(H0,rroot=(0,14,0),waist=(2,0,-5),neck=(4,30,-4));T1=ik(T1,T,'L',(1,-.10,-.25),(0,-1,0),key='tap')
    o=dict(H=H0,M=M0,T=T1);pickle.dump(o,open(f,'wb'));return o
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 10;CB=cabin();PO=poses();H0,M0,T1=PO['H'],PO['M'],PO['T'];br=lambda k:dict(M0,waist=(-6+1.6*k,0,3),neck=(16+3*k,-4,20))
    WK=dict(M0,neck=(0,-34,4),waist=(-3,0,0));FA=lambda **k:[('fskin',dict(dict(o=1.,brow=-.3,mouth=0.),**k))]
    H=lambda k,**u:seated(dict(shift(H0,k),**u))
    wst=lambda i,n:[r for r in standing(dict(walk(i/n),root=(.60,FLR+.872,0.))) if r[4]!='bib']
    if 't' in A:
        L=[shotx(CB+seated(T1)+man_(WK),CW,FA(brow=.3,mouth=.2),ao,man=(1.,0.,1.)),shotx(CB+seated(dict(H0,neck=(6,24,0)))+man_(br(0)),CB2,FA(gaze=.003),ao,man=(0.,.4,0.)),shotx(aislecab(0)+wst(0,8),CA,[],ao,pls=PLW),shotx(aislecab(.375)+wst(3,8),CA,[],ao,pls=PLW)];prev('cab',L,1.5);print(time.time()-t0)
    if 'wide' in A:
        L={}
        for n,k,b,u,f in(('s0',0,0,{},{}),('s1',.5,.3,{},{}),('s2',1,.6,{},dict(brow=-.6)),('b1',0,1,{},{}),('d0',0,0,dict(neck=(22,-6,0),waist=(3,0,0)),dict(o=.05,brow=0)),('d1',0,1,dict(neck=(23,-6,0),waist=(3.5,0,0)),dict(o=.05,brow=0))):L[n]=shotx(CB+H(k,**u)+man_(br(b)),CW,FA(**f),ao,man=(0.,.4,0.));print(n,round(time.time()-t0),flush=True)
        L['head']=pt(CW,[poser(dict(M0,sc=1.,sx=.92))(np.array([[0,.90,0]]),'h_hair')[0]])[0];L['win']=pt(CW,[(XW,WYC,z) for z in WZ]);dump('wide',L);prev('wide',[L[k] for k in('s0','s2','d1')])
    if 'med' in A:
        L=[]
        for r,ne,g,b in((0,4,0,0),(0,22,.004,.4),(.35,26,.004,.7),(.62,26,.004,1.),(.25,20,.003,.6)):
            P=mix(dict(H0),dict(T1),r) if r else dict(H0);P=dict(P,neck=(6,ne,0),rroot=(0,4+6*r,0));L.append(shotx(CB+seated(P)+man_(br(b)),CB2,FA(gaze=g,brow=-.6),ao,man=(0.,.4,0.)))
        dump('med',dict(L=L,head=pt(CB2,[poser(dict(M0,sc=1.,sx=.92))(np.array([[0,.90,0]]),'h_hair')[0]])[0]));prev('med',L,1)
    if 'low' in A:
        L=[shotx(CB+H(k)+man_(br(0)),CL,[],ao) for k in(0,.5,1.)];P=dict(H0,**DEF);dump('low',dict(L=L,calf=pt(CL,poser(P)(np.array([[.15,-.45,.0],[.155,-.55,-.02],[.165,-.68,-.02],[.17,-.78,-.02]]),'h_trou'))));prev('low',L,1)
    if 'tap' in A:
        L=[]
        for r,mk,w in((0,0.,0),(.5,0.,0),(1.,0.,0),(1.,.6,.6),(.8,1.,1.)):
            P=mix(dict(H0),dict(T1),r);L.append(shotx(CB+seated(P)+man_(mix(M0,WK,w)),CW,FA(brow=.3,mouth=.1,gaze=.003),ao,man=(0. if mk<.5 else 1.,.4*(1-w),mk)));print(r,round(time.time()-t0),flush=True)
        dump('tap',dict(L=L,sh=pt(CW,[lcl(dict(M0,sc=1.,sx=.92),-.175,.60,-.02)])[0]));prev('tap',L,1)
    if 'walk' in A:
        n=8;L=[]
        for i in range(n):
            P=dict(DEF,**dict(walk(i/n),root=(.60,FLR+.872,0.)));o=shotx(aislecab(i/n)+wst(i,n),CA,[],ao,pls=PLW);o['calf']=[pt(CA,poser(P)(np.array([[s*.15,-.47,-.05],[s*.16,-.60,-.06],[s*.17,-.76,-.05]]),'h_trou')) for s in(1,-1)];L.append(o);print(i,round(time.time()-t0),flush=True)
        dump('walk',L);prev('walk',L[::2],1)
