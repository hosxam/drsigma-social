"""toddler girl from the MakeHuman mesh: real head, hands, feet; pyjamas = shell over the posed body. Body frame: x her left, y head, z front."""
import sys;sys.path.insert(0,'/home/claude/px/vid/stackedcoins')
from kid0 import *
import kid0
from trimesh.remesh import subdivide_loop
HX=np.load
FBODY=F0[G0=='body']
nrm=lambda a:np.asarray(a,float)/np.linalg.norm(a)
BO=list(SKL['bones']);PAR={b:SKL['bones'][b]['parent'] for b in BO}
def W_(n):
    w=np.zeros(len(V0),np.float32);a=np.array(WT[n]);w[a[:,0].astype(int)]=a[:,1];return w
WM=np.stack([W_(b) if b in WT else np.zeros(len(V0),np.float32) for b in BO],1);WM/=WM.sum(1,keepdims=True)+1e-9
_o=[]
while len(_o)<len(BO):_o+=[b for b in BO if b not in _o and (not PAR[b] or PAR[b] in _o)]
BO=_o;WM=np.stack([W_(b) if b in WT else np.zeros(len(V0),np.float32) for b in BO],1);WM/=WM.sum(1,keepdims=True)+1e-9
DIRS={b:nrm(BN[b][1]-BN[b][0]+1e-9) for b in BO}
HSC=1.04
def scl_(b):
    s=b.split('.')[0]
    if s.startswith(('spine','root')):return np.diag([.80,.76,.88])
    if s.startswith('pelvis'):return np.diag([.80,.74,.86])
    if s.startswith('clavicle'):return np.eye(3)*.70
    if s.startswith('shoulder'):return np.eye(3)*.72
    L,R=1,1
    if s.startswith('upperarm'):L,R=.60,.76
    elif s.startswith('lowerarm'):L,R=.58,.74
    elif s.startswith(('wrist','metac','finger')):
        if s.startswith('finger'):L,R=.56,.70
        else:return np.eye(3)*.66
    elif s.startswith('upperleg'):L,R=.54,.74
    elif s.startswith('lowerleg'):L,R=.50,.74
    elif s.startswith('foot'):return np.diag([.80,.74,.56])
    elif s.startswith('toe'):return np.diag([.76,.74,.60])
    elif s.startswith('neck'):return np.diag([.86,.50,.86])
    else:return np.eye(3)*HSC
    d=DIRS[b][:,None];return R*np.eye(3)+(L-R)*(d@d.T)
SC={b:scl_(b) for b in BO}
def axr(ax,a):
    ax=nrm(ax);a=np.radians(a);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def align(a,b,tw=0):
    a,b=nrm(a),nrm(b);c=np.cross(a,b);s=np.linalg.norm(c);R=np.eye(3) if s<1e-6 else axr(c,np.degrees(np.arctan2(s,a@b)));return axr(b,tw)@R
def frame_(u,n):u=nrm(u);n=nrm(np.asarray(n,float)-u*(np.asarray(n,float)@u));return np.stack([u,n,np.cross(u,n)],1)
UD={s:nrm(BN[f'finger3-1.{s}'][0]-BN[f'wrist.{s}'][0]) for s in 'LR'}
def _pn(s):
    a=BN[f'finger2-1.{s}'][0]-BN[f'finger5-1.{s}'][0];n=nrm(np.cross(UD[s],a));return n if s=='L' else -n
DOR={s:_pn(s) for s in 'LR'}   # one face of the hand, sign checked below
for s in 'LR':  # palm = side toward which the thumb tip leans / fingers curl
    t=nrm(BN[f'finger1-3.{s}'][1]-BN[f'wrist.{s}'][0]);DOR[s]=-DOR[s] if DOR[s]@t>0 else DOR[s]   # dorsum away from thumb tip
FTF={s:nrm(BN[f'toe2-1.{s}'][0]*[1,0,1]-BN[f'foot.{s}'][0]*[1,0,1]) for s in 'LR'}
HEADB=set()
for b in BO:
    p=b
    while p:
        if p=='head':HEADB.add(b);break
        p=PAR[p]
WH=WM[:,[i for i,b in enumerate(BO) if b in HEADB]].sum(1)
def pose(P=None,cry=0.,lid=0.,smile=0.,SC=SC):
    """P: world rotations in the body frame. arms: uaR,laR = direction ; haR=(fingers dir, dorsum dir) ; ulR,llR dir ; ftR=(toes dir, up dir) ; curlR=deg ; head=(turn,nod,roll) ; spine=(x,y,z) lean of upper spine"""
    P=P or {};H=head(cry,lid,0,0,0);w=ss(V0[:,1],5.75,6.35)*(np.abs(V0[:,0])<1.4);w=np.maximum(w,WH>.5);V=V0*(1-w[:,None])+H*w[:,None]
    if smile:
        x,y,z=V0.T;fr=ss(z,.7,1.2);ax=np.abs(x);V[:,1]+=smile*fr*(.075*g(ax-.27,.10)*g(y-6.62,.12)+.03*g(ax-.45,.16)*g(y-6.8,.14));V[:,0]+=smile*fr*np.sign(x)*.05*g(ax-.26,.12)*g(y-6.62,.12);V[:,2]+=smile*fr*.03*g(ax-.42,.15)*g(y-6.8,.15)
    x,y,z=V0.T;bel=g(x,1.25)*g(y-2.1,1.25)*ss(z,-.2,.7)*(np.abs(x)<1.9);V[:,2]+=.30*bel
    RW={};HD={}
    hd=P.get('head',(0,0,0));RH=rot(*hd)
    for b in BO:
        p=PAR[b];R=RW[p] if p else np.eye(3);s,sd=(b.split('.')+[''])[:2]
        if s in('spine03','spine02','spine01') and 'spine' in P:a=np.array(P['spine'],float)/3;R=R@axr([1,0,0],a[0])@axr([0,1,0],a[1])@axr([0,0,1],a[2])
        if s in('neck01','neck02','neck03') and 'head' in P:k={'neck01':.25,'neck02':.5,'neck03':.75}[s];R=RW['spine01']@rot(*(np.array(hd)*k))
        if s=='head' and 'head' in P:R=RW['spine01']@RH
        if s=='clavicle' and 'cl'+sd in P:R=R@axr([0,0,1],P['cl'+sd])
        if s=='upperarm01' and 'ua'+sd in P:R=align(DIRS['upperarm02.'+sd],P['ua'+sd],P.get('utw'+sd,0))
        if s=='lowerarm01' and 'la'+sd in P:R=align(DIRS[b],P['la'+sd],P.get('ltw'+sd,0)*.35)
        if s=='lowerarm02' and 'la'+sd in P:R=align(DIRS[b],P['la'+sd],P.get('ltw'+sd,0)*.75)
        if s=='wrist' and 'ha'+sd in P:R=frame_(*P['ha'+sd])@frame_(UD[sd],DOR[sd]).T
        if s.startswith('finger') and 'curl'+sd in P:
            i,j=int(s[6]),int(s[8]);c=P['curl'+sd];c=c if np.isscalar(c) else c[i-1];d=DIRS[b];ax=np.cross(d,-DOR[sd]);R=R@axr(ax,c*(.35 if i==1 else 1)*(1 if j<3 else .7))
        if s.startswith('finger1') and 'th'+sd in P:R=align(RW[p]@DIRS[b],P['th'+sd][int(s[8])-1])@RW[p]
        if s in('upperleg01','upperleg02') and 'ul'+sd in P:
            Q=align(DIRS['upperleg02.'+sd],P['ul'+sd],P.get('ltwist'+sd,0));R=Q if s=='upperleg02' else Q
        if s=='lowerleg01' and 'll'+sd in P:R=align(DIRS[b],P['ll'+sd],P.get('stw'+sd,0))
        if s=='foot' and 'ft'+sd in P:R=frame_(*P['ft'+sd])@frame_(FTF[sd],[0,1,0]).T
        if s.startswith('toe') and 'toe'+sd in P:i,j=int(s[3]),int(s[5]);d=DIRS[b];ax=np.cross(d,[0,1,0]);a=P['toe'+sd];a=a if np.isscalar(a) else a[i-1];R=R@axr(ax,a*(.6 if j==1 else -.5))
        RW[b]=R;h=BN[b][0];HD[b]=h if not p else HD[p]+RW[p]@SC[p]@(h-BN[p][0])
    out=np.zeros_like(V)
    for i,b in enumerate(BO):
        k=WM[:,i]>1e-4
        if k.any():out[k]+=WM[k,i:i+1]*((V[k]-BN[b][0])@(RW[b]@SC[b]).T+HD[b])
    J=lambda b,q=None:HD[b]+RW[b]@SC[b]@((BN[b][1] if q is None else np.asarray(q))-BN[b][0])
    return out,dict(RW=RW,HD=HD,J=J)
c_=V0
def sel(pred):return FBODY[pred(V0[FBODY].mean(1),FBODY)]
_w=lambda *n:sum(WM[:,i] for i,b in enumerate(BO) if b.startswith(n))
WHAND=_w('wrist','metac','finger');WFOOT=_w('foot','toe');WLA=_w('lowerarm');WLL=_w('lowerleg');WHD=_w('head')
_u={b:0 for b in BO}
def along(b0,b1):
    """param 0..1 along the limb from joint b0 head to b1 head, both sides"""
    o=np.zeros(len(V0))
    for s,m in(('L',V0[:,0]>0),('R',V0[:,0]<=0)):a,b=BN[b0+'.'+s][0],BN[b1+'.'+s][0];d=b-a;o[m]=((V0[m]-a)@d)/(d@d)
    return o
UA=along('lowerarm01','wrist');UL=along('lowerleg01','foot')
ARM=_w('lowerarm','wrist','metac','finger')>.5;LEG=_w('lowerleg','foot','toe')>.5
F_HAND=FBODY[((ARM&(UA>.84)))[FBODY].all(1)];F_FOOT=FBODY[(LEG&(UL>.86))[FBODY].all(1)]
SIDE=V0[:,0]>0
F_HEAD=FBODY[((V0[:,1]>5.40)&(np.abs(V0[:,0])<.95)|(V0[:,1]>6.2))[FBODY].all(1)&(_w('clavicle','shoulder')[FBODY].max(1)<.6)]
F_CLO=FBODY[(((ARM&(UA<.99))|(LEG&(UL<.98))|~(ARM|LEG))&~((V0[:,1]>5.95)&(np.abs(V0[:,0])<1.2))&(V0[:,1]<6.6))[FBODY].all(1)]
F_TNG=F0[G0=='helper-tongue']
def sub(V,F,A,n):
    u,i=np.unique(F,return_inverse=True);f=i.reshape(-1,3);v,a=V[u],A[u]
    for _ in range(n):v2,f2=subdivide_loop(v,f,1);a2=np.concatenate([subdivide_loop(a[:,j:j+3] if a.shape[1]>=j+3 else np.pad(a[:,j:],((0,0),(0,3-(a.shape[1]-j)))),f,1)[0] for j in range(0,a.shape[1],3)],1)[:,:a.shape[1]];v,f,a=v2,f2,a2
    return v,f,a
def shell(V,F,off,it=6,n=1):
    A=np.c_[V0,np.zeros(len(V0))];v,f,a=sub(V,F,A,n);m=trimesh.Trimesh(v,f,process=False);o=off(a) if callable(off) else np.full(len(v),off);m.vertices=m.vertices+np.asarray(m.vertex_normals)*o[:,None]
    trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=it);return np.asarray(m.vertices),np.asarray(m.faces),a
def garment(I,up=True,low=True,step=.075,only=None):
    """loose pyjamas: soft union of capsules on the posed joints, flat toddler chest, round tummy"""
    D=I['HD'];J=I['J'];RS=I['RW']['spine02'];RP=I['RW']['root'];ch=(D['upperarm01.L']+D['upperarm01.R'])/2+RS@np.array([0,-.42,.02]);be=D['spine03']*.6+D['spine02']*.4+RS@np.array([0,-.10,.16]);hp=(D['upperleg01.L']+D['upperleg01.R'])/2+RP@np.array([0,.05,.0])
    X=lambda R,x:R@np.array([x,0,0.]);S_=[]   # a,b,r1,r2,k,id,s0
    if only is None:
        S_+=[(ch+X(RS,-.42),ch+X(RS,.42),.70,.70,.3,0),(ch,be,.92,1.0,.5,0),(be+X(RS,-.12),be+X(RS,.12),1.0,1.0,.5,0),(be,hp,.98,.86,.5,0),(hp+X(RP,-.40),hp+X(RP,.40),.76,.76,.45,0),(ch+RS@np.array([0,.45,-.05]),ch+RS@np.array([0,.74,-.02]),.62,.50,.35,0)]
    for sd in 'LR':
        if only is None or only=='arm'+sd:
            sh,el,wr=D['upperarm01.'+sd],D['lowerarm01.'+sd],D['wrist.'+sd];u=nrm(wr-el);S_+=[(sh+(el-sh)*.12,el,.41,.40,.30,1),(el,wr+u*.10,.38,.25,.10,2)]
        if only is None or only=='leg'+sd:
            h,kn,an=D['upperleg02.'+sd],D['lowerleg01.'+sd],D['foot.'+sd];u=nrm(an-kn);S_+=[(h,kn,.66,.50,.28,3),(kn,an-u*.02,.48,.38,.10,4)]
    P=np.array([q for s in S_ for q in s[:2]]);lo=P.min(0)-1.25;hi=P.max(0)+1.25;n=np.ceil((hi-lo)/step).astype(int);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij',sparse=True);d=None
    def cap(a,b,r1,r2):
        a,b=a.astype(np.float32),b.astype(np.float32);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    for a,b,r1,r2,k,i in S_:q=cap(a,b,r1,r2);d=q if d is None else smin(d,q,k)
    for a,b,r1,r2,k,i in S_:                       # flat cut at the cuffs
        if i in(2,4):u=nrm(b-a);c=b+u*.04;e=((x-c[0])*u[0]+(y-c[1])*u[1]+(z-c[2])*u[2]);near=(x-b[0])**2+(y-b[1])**2+(z-b[2])**2<.75**2;d=np.where(near,np.maximum(d,e),d)
    V,F,_,_=marching_cubes(d,0.,spacing=tuple((hi-lo)/(n-1)));V=V+lo;A=np.zeros((len(V),4));best=np.full(len(V),1e9)
    for a,b,r1,r2,k,i in S_:
        ab=b-a;L=np.linalg.norm(ab);t=((V-a)@ab)/(L*L);q=np.clip(t,0,1);dd=np.linalg.norm(V-a-q[:,None]*ab,axis=1)-(r1+(r2-r1)*q);m=dd<best-(.05 if i else 0);best[m]=dd[m];A[m,0]=i;A[m,1]=(t*L)[m];A[m,2]=(L-t*L)[m]
    m=A[:,0]==0;up_=RS@np.array([0,1.,0]);A[m,1]=((V-ch)@up_)[m]
    return V,F,A
def hair2(V):
    """hair pulled back into two buns, uneven baby hairline"""
    x,y,z=V0.T;c=V0[FB].mean(1);ax=np.abs(c[:,0]);a=np.degrees(np.arctan2(ax,c[:,2]-.05));hl=np.interp(a,[0,20,34,46,60,75,100,180],[7.93,7.93,7.86,7.70,7.42,7.30,6.98,6.62])+.035*np.sin(c[:,0]*9+1);k=(c[:,1]>hl)&~((ax>.80)&(c[:,1]<7.36)&(c[:,2]>-.35))
    q=trimesh.Trimesh(V,FB,process=False);av=np.degrees(np.arctan2(np.abs(x),z-.05));hv=np.interp(av,[0,20,34,46,60,75,100,180],[7.93,7.93,7.86,7.70,7.42,7.30,6.98,6.62]);off=.006+.11*ss(y-hv,.02,.55);P=V+np.asarray(q.vertex_normals)*off[:,None];f=FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=3);return m
def build(P,cry=0.,lid=0.,smile=0.,M=np.eye(3),T=(0,0,0),parts='all',nsub=1,foot_n=1,hand_n=1,S=None,legs='LR'):
    """adds the girl to a Scene in world coords (y up kept, flipped on add)"""
    S=S or Scene();V,I=pose(P,cry,lid,smile);T=np.array(T,float);fl=np.array([1,-1,1]);X=lambda v:((v@M.T)+T)*fl;A0=np.c_[V0,np.zeros(len(V0))]
    S.A4=1
    if parts in('all','up'):
        v,f,a=garment(I);S.add(X(v),f,a,1)
        v,f,a=sub(V,F_HEAD,A0,1);S.add(X(v),f,a,3);S.add(X(V),F_TNG,A0,4)
        Rh=I['RW']['head'];hh=I['HD']['head'];hp=BN['head'][0];tf=lambda v:HSC*(v-hp)@Rh.T+hh
        for v,f,d in eyes(0,0,0):S.add(X(tf(v)),f,np.c_[d,np.zeros(len(d))],5)
        m=hair2(head(0,0));h=np.asarray(m.vertices);v,f=subdivide_loop(h,m.faces,1);S.add(X(tf(v)),f,np.c_[v,np.zeros(len(v))],6)
        for s in(1,-1):
            for c,r,pt in(((.80,8.42,-.12),(.37,.36,.35),6),((.66,8.22,-.10),(.22,.16,.22),7)):
                e=trimesh.creation.icosphere(4);v=e.vertices*np.array(r)+np.array(c)*[s,1,1];S.add(X(tf(v)),e.faces,np.c_[v,np.zeros(len(v))],pt)
    if parts in('all','up','hand'):
        v,f,a=sub(V,F_HAND,A0,hand_n);S.add(X(v),f,a,2)
    if parts in('all','foot'):
        v,f,a=sub(V,F_FOOT,A0,foot_n);S.add(X(v),f,a,9)
    if parts=='foot':
        
        for k_ in legs:v,f,a=garment(I,only='leg'+k_,step=.05);S.add(X(v),f,a,1)
    if parts=='hand':
        
        for k_ in legs:v,f,a=garment(I,only='arm'+k_,step=.05);S.add(X(v),f,a,1)
    I['X']=lambda q:(np.asarray(q)@M.T+T);I['V']=V;return S,I
SKB=9;NAIL=45;CUF=46
PAL[NAIL]=hx('7a3434 b06058 d89488 f2beb0 fcdcd0 fff4ec');PAL[SUIT]=hx('4a2006 7c3e0a b0660e dc9018 f6b82c ffd658 ffea94 fff8d0');PAL[TRIM]=hx('4a0e2a 7c1c44 b03462 dc5a84 f48eac ffc4d2');PAL[HAIR]=hx('0a0508 170c10 26151a 3a2224 523230 704840 946654');PAL[CUF]=hx('5c4a3a 8c765c baa486 dcc8a8 f2e4c8 fffaea')
def limbnails(A,fin):
    """nail mask from rest coordinates; fin: 'toe'|'finger'"""
    o=np.zeros(A.shape[:2]);x=np.abs(A[...,0]);P=np.stack([x,A[...,1],A[...,2]],-1)
    for i in range(1,6):
        b=[q for q in BO if q.startswith(f'{fin}{i}-') and q.endswith('.L')][-1];h,t=BN[b];d=nrm(t-h);L=np.linalg.norm(t-h);up=np.array([0,1.,0]) if fin=='toe' else DOR['L']*(1 if i>1 else .4)+(np.array([0,0,0]) if i>1 else -np.cross(UD['L'],DOR['L'])*-.9);up=nrm(up-d*(up@d));sd=np.cross(d,up);q=P-h;a=q@d/L;u=q@up;e=q@sd
        r=(.10 if i>1 else .17) if fin=='toe' else (.075 if i>1 else .095);c=(.78 if fin=='toe' else .62);o=np.maximum(o,((np.abs(e/r)**2.6+np.abs((a-c)/.42)**2.6)<1)*(u>.03))
    return o
def shadeT(q,scale,lid=0.,cry=0.,gaze=(0,0),smile=0.):
    d=shade_(q,scale,gaze,cry,lid);pt,A=q['part'],q['A'];pid,v=d['pid'],d['v'].astype(float)/255;x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);n=vn(np.stack([x*30,y*4,z*30],-1),1.,4);n3=vn(A[...,:3],7.,7);n1=vn(A[...,:3],2.6,3);n4=vn(A[...,:3],20.,3)
    # pyjamas: soft folds, dots, cuffs
    k=pt==1;Pw=q['P']/scale;n5=vn(Pw+50,2.2,3);n6=vn(Pw+50,6.,4);b=light(q['N'],q['ao'],.05*scale*(np.sin(y*5+3*n5)*.35+.9*n5*.6+.45*n6),.05,.17,.57);pid[k]=SUIT;v[k]=b[k]
    st=k&(((y+.03*n6+.1)%.52)<.20);pid[st]=CUF;v[st]=np.clip(b[st]*1.02,0,.99);cf=k&(x>.5)&((np.abs(x-2)<.5)|(np.abs(x-4)<.5))&(z<.24);pid[cf]=TRIM;v[cf]=b[cf];cf=k&(x<.5)&(y>.98);pid[cf]=TRIM;v[cf]=b[cf]
    k=pt==6;b=light(q['N'],q['ao'],.020*scale*n,.25,.12,.56);pid[k]=HAIR;v[k]=np.clip(b+.10*n+.02,0,.99)[k];k=pt==7;pid[k]=TRIM;v[k]=b[k]
    k=(pt==2)|(pt==9);b=light(q['N'],q['ao'],.0014*scale*(n4+.9*n3),.10,.20,.56);b=np.where(pt==9,b*.86+.17,b);pid[k]=SK;v[k]=(b+.02*n1)[k]
    red=np.zeros(pt.shape)
    for fin,p_ in(('toe',9),('finger',2)):
        nl=(limbnails(A,fin)>0)&(pt==p_);pid[nl]=NAIL;v[nl]=np.clip(b[nl]*1.02+.04,0,.99);ne=(cv2.dilate(nl.astype(np.uint8),np.ones((3,3)))>0)&~nl&(pt==p_)&(scale>45);v[ne]*=.72
    ed=edges(q['P'],q['m'],.07*scale)&np.isin(pt,(1,2,6,7,9));pid[ed]=OUTL
    # extremity map for the cold colour: 0 at trunk .. 1 at fingers / toes / lips / nose
    ext=np.where(pt==2,1,np.where(pt==9,1,np.where(pt==3,.45,0)));return dict(pid=pid.astype(np.uint8),v=(np.clip(v,0,1)*255).astype(np.uint8),cheek=d['cheek'],ext=(ext*255).astype(np.uint8),pt=pt.astype(np.int8),A=A.astype(np.float16),P=q['P'].astype(np.float32))
COLD={SK:hx('3a2630 604650 8a7078 b09aa0 c8b6ba dcd0d2 ece4e4 f8f4f2 ffffff'),LIP:hx('3c2434 5e4254 8a6a7c aa8c9a c8b0b8 e2d2d6'),NAIL:hx('4a3a50 7a6a84 a498ae c8c0d0 e2dee8 fafaff')}
def tintT(d,cold=0.,flush=.35):
    """cold 0..1 blends the exposed skin to a grey, mottled pale"""
    v=d['v']/255.;im=color(d['pid'],v,PAL).astype(float)
    if cold>0:
        P2=dict(PAL);P2.update(COLD);k=np.isin(d['pid'],(SK,LIP,NAIL));ic=color(np.where(k,d['pid'],255),v,P2).astype(float);w=(cold*np.where(d['pid']==LIP,.75,.35+.65*d['ext']/255.)*k)[...,None];im=im*(1-w)+ic*w
    c=(d['cheek']/255.)[...,None]*flush*(1-.8*cold);im=im*(1-c)+np.array([226,70,66])*c*(im.mean(-1,keepdims=True)/255*.6+.5);return np.clip(im,0,255).astype(np.uint8)
def lie(yaw=0.):
    """on her back, head to screen left, front up, right side to the viewer"""
    return axr([0,1,0],yaw)@np.array([[0,-1.,0],[0,0,1.],[-1.,0,0]])

AS=1.34;SCA={b:np.eye(3)*AS for b in BO}
SLV,SKA=47,48
PAL[SLV]=hx('062a34 0c4450 146472 1f8894 3aacb2 6accca a4e6de dcfaf4');PAL[SKA]=hx('3e1812 642a1c 8c422a b0603e cc8056 e2a176 f2c39a fcdfbe fff0da')
def ahand(S,sd,at,anchor,u,dor,la,curl=12,M=np.eye(3),n=2,sleeve=.42,thumb=None):
    """adult hand from the same mesh. anchor: bone name whose TIP sits at `at` (world); u finger direction, dor dorsum direction, la forearm direction (world)"""
    P={'ha'+sd:(u,dor),'la'+sd:la,'ua'+sd:la,'curl'+sd:curl};P.update({'th'+sd:thumb} if thumb else {});V,I=pose(P,SC=SCA);J=lambda b:I['HD'][b]+I['RW'][b]@SCA[b]@(BN[b][1]-BN[b][0]);off=np.array(at,float)-J(anchor);m=(V0[:,0]>0)==(sd=='L');k=(ARM&(UA>.50)&m)
    F=FBODY[k[FBODY].all(1)];v,f,a=sub(V+off,F,np.c_[V0,np.zeros(len(V0))],n);S.add(v*np.array([1,-1,1]),f,a,10)
    w,e=I['HD']['wrist.'+sd]+off,I['HD']['lowerarm01.'+sd]+off;uu=nrm(e-w);C=np.array([w+uu*x for x in np.linspace(sleeve,6,40)]);r=np.interp(np.linspace(0,1,40),[0,.04,.08,.12,1],[.60,.64,.62,.60,.95])+.02*np.sin(np.arange(40)*1.1);S.tube(C*np.array([1,-1,1]),r,11,k=26)
    return dict(J=J,off=off,HD=I['HD'])
def shadeA(d,q,scale):
    pt,A=q['part'],q['A'];n1=vn(A[...,:3],2.6,3);n4=vn(A[...,:3],20.,3);n3=vn(A[...,:3],8.,7);b=light(q['N'],q['ao'],.006*scale*(n4+.7*n3),.10,.18,.56);v=d['v'].astype(float)/255;pid=d['pid'];k=pt==10;pid[k]=SKA;v[k]=(b+.02*n1)[k]
    nl=(limbnails(A,'finger')>0)&k;ne=(cv2.dilate(nl.astype(np.uint8),np.ones((3,3)))>0)&~nl&k;v[ne]*=.72;pid[nl]=NAIL;v[nl]=np.clip(b[nl]*1.02+.03,0,.99)
    k=pt==11;P=q['P']/scale;b2=light(q['N'],q['ao'],.05*scale*(vn(P+60,1.8,4)*.7+.3*np.sin(A[...,0]*5+3*vn(P+60,1.2,5))),.05,.17,.56);pid[k]=SLV;v[k]=b2[k];h=k&(A[...,0]<.35);v[h]*=.88;h=k&(np.abs(A[...,0]-.35)<.03);v[h]*=.6
    e=edges(q['P'],q['m'],.09*scale)&np.isin(pt,(10,11));pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);return d
