"""posable left hand, palm view / side view; returns shading value + part maps so the film can recolour single fingers"""
import sys;import sys,os,json,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh')
from rt import *
from skin import vn,B8,hx
from scipy.ndimage import gaussian_filter
OUT='/home/claude/px/vid/halfsentence/'
V=[];F=[];g=''
for l in open('mh.obj'):
    if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ':g=l.split()[1]
    elif l[:2]=='f ' and g=='body':
        q=[int(x.split('/')[0])-1 for x in l.split()[1:]];F+=[[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else [])
V=np.array(V);F=np.array(F);S=json.load(open('default.mhskel'));WT=json.load(open('default_weights.mhw'))['weights']
J=lambda n:V[S['joints'][n]].mean(0);B={n:(J(b['head']),J(b['tail'])) for n,b in S['bones'].items()}
kn=[B[f'finger{i}-1.L'][0] for i in range(1,6)];wr=B['wrist.L'][0];u=kn[2]-wr;u/=np.linalg.norm(u);a=kn[1]-kn[4];n=np.cross(u,a);n/=np.linalg.norm(n);lat=np.cross(n,u)
el=B['lowerarm01.L'][0]
def rot(ax,an):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*K+(1-np.cos(an))*K@K
def aff(R,h):A=np.eye(4);A[:3,:3]=R;A[:3,3]=h-R@h;return A
CURL={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};SPR={2:5,3:1,4:-3,5:-7,1:0}
lw=np.zeros(len(V))
for b,w in WT.items():
    if b.endswith('.L') and any(x in b for x in('lowerarm','wrist','metac','finger')):w=np.array(w);lw[w[:,0].astype(int)]+=w[:,1]
KP=lw>.45;FK=F[KP[F].all(1)]
def joints(curl=CURL,spr=SPR,op=(0,0)):
    Wg=np.eye(4);o={}
    for f in(1,5):
        G=Wg.copy();q=[]
        for j in range(1,4):
            h,t=B[f'finger{f}-{j}.L'];d=t-h;d/=np.linalg.norm(d);ax=np.cross(n,d) if f>1 else np.cross(n*.55+lat*.83,d);R=rot(ax,-np.radians(curl[f][j-1]))
            if j==1:R=rot(n,np.radians(spr[f]))@R
            if j==1 and f==1:R=rot(u,np.radians(op[0]))@rot(n,np.radians(op[1]))@R
            G=G@aff(R,h)
            q.append((G[:3,:3]@h+G[:3,3],G[:3,:3]@t+G[:3,3],G[:3,:3]@n))
        o[f]=q
    return o
def build(curl=CURL,spr=SPR,op=(0,0),flex=0.,dev=0.,thenar=0.,sub=2):
    """flex>0 = palmar flexion, dev>0 = towards the little finger; degrees"""
    P=V.copy();M={};Wg=aff(rot(n,np.radians(dev))@rot(lat,np.radians(-flex)),wr)
    for f in range(1,6):
        G=Wg.copy()
        for j in range(1,4):
            nme=f'finger{f}-{j}.L';h,t=B[nme];d=t-h;d/=np.linalg.norm(d);ax=np.cross(n,d) if f>1 else np.cross(n*.55+lat*.83,d);R=rot(ax,-np.radians(curl[f][j-1]))
            if j==1:R=rot(n,np.radians(spr[f]))@R
            if j==1 and f==1:R=rot(u,np.radians(op[0]))@rot(n,np.radians(op[1]))@R
            G=G@aff(R,h);M[nme]=G.copy()
    half=aff(rot(n,np.radians(dev*.5))@rot(lat,np.radians(-flex*.5)),wr)
    acc=np.zeros((len(V),3));ws=np.zeros(len(V))
    for b,w in WT.items():
        if not b.endswith('.L'):continue
        w=np.array(w);ix=w[:,0].astype(int);ww=w[:,1:2];m=M.get(b)
        if m is None and ('wrist' in b or 'metac' in b):m=Wg
        q=V[ix] if m is None else V[ix]@m[:3,:3].T+m[:3,3];acc[ix]+=q*ww;ws[ix]+=ww[:,0]
    k=ws>1e-6;P[k]=acc[k]/ws[k,None]
    if thenar:       # wasted muscle pad at the base of the thumb
        d=V-(wr+u*.36+lat*.25);up,la=d@u,d@lat;e=np.exp(-((up*.8+la*.6)/.27)**2-((-up*.6+la*.8)/.19)**2)*np.clip((d@n)/.10+.35,0,1);P-=(Wg[:3,:3]@n)*(e*thenar)[:,None]
    m=trimesh.Trimesh(P,FK,process=False);r=trimesh.Trimesh(V,FK,process=False);m.remove_unreferenced_vertices();r.remove_unreferenced_vertices()
    for _ in range(sub):
        a_,b_=trimesh.remesh.subdivide_loop(m.vertices,m.faces,1);c_,d_=trimesh.remesh.subdivide_loop(r.vertices,r.faces,1);m=trimesh.Trimesh(a_,b_,process=False);r=trimesh.Trimesh(c_,d_,process=False)
    tr=lambda A,p:A[:3,:3]@p+A[:3,3]
    jp={f:[tr(M[f'finger{f}-{j}.L'],B[f'finger{f}-{j}.L'][0]) for j in(1,2,3)]+[tr(M[f'finger{f}-3.L'],B[f'finger{f}-3.L'][1])] for f in range(1,6)}
    return m,r,dict(jp=jp,W=Wg,nd={f:M[f'finger{f}-3.L'][:3,:3]@n for f in range(1,6)})
# palm creases in (along u, across lat) from the wrist, filled in after looking
PC=[([(.74,.36),(.68,.16),(.52,.00),(.30,-.04),(.10,.03)],.012,1.),([(.73,.35),(.68,.12),(.57,-.10),(.42,-.32)],.010,.8),([(.93,.10),(.82,.02),(.73,-.14),(.69,-.44)],.011,.95),([(.03,.30),(.0,.0),(.03,-.26)],.010,.8),([(-.06,.26),(-.09,0),(-.06,-.24)],.009,.6),([(.90,-.03),(.6,-.05),(.40,-.08)],.007,.35)]
def shot(R,c,ext,w,h,aon=24,seed=1,**kw):
    m,r,I=build(**kw);IR,t,N,P=cast(m,R,np.asarray(c,float),ext,w,h);M=t>=0;s=h/ext;A=ao(IR,t,N,P,.6,aon,seed)
    X=P@R+c;tri=m.faces[np.clip(t,0,None)];p0=np.zeros((h,w,3));k=M
    bc=trimesh.triangles.points_to_barycentric(m.vertices[tri[k]],X[k]);bc=np.clip(np.nan_to_num(bc,nan=.33),0,1);p0[k]=(r.vertices[tri[k]]*bc[...,None]).sum(1)
    T=lambda q:(np.asarray(q)-c)@R.T;pix=lambda q:np.array([T(q)[0]*s+w/2,-T(q)[1]*s+h/2])
    # part map in the rest pose
    best=np.full((h,w),9.);part=np.zeros((h,w),int);side=np.zeros((h,w));cre=np.zeros((h,w));red=np.zeros((h,w))
    nr=np.einsum('ij,ij->i',p0[k]-wr,np.tile(n,(k.sum(),1)))
    for f in range(1,6):
        q=[B[f'finger{f}-{j}.L'][0] for j in(1,2,3)]+[B[f'finger{f}-3.L'][1]]
        for j in range(3):
            d=q[j+1]-q[j];L=np.linalg.norm(d);d=d/L;x=p0-q[j];al=x@d;ac=np.clip(al,0,L*(1.6 if j==2 else 1));dd=np.linalg.norm(x-ac[...,None]*d,axis=-1);z=(dd<best)&M;best[z]=dd[z];st=(0. if j else L*(.36 if f>1 else 2.));pz=np.where((al>st),f,0);part[z]=pz[z]
            sd=np.cross(d,n);sd=sd/np.linalg.norm(sd);side[z]=(x@sd)[z]
        for j in((0,1,2) if f>1 else (1,2)):
            d=q[j+1]-q[j];L=np.linalg.norm(d);d=d/L;x=p0-q[j];al=x@d-(L*.40 if j==0 else 0);rr=np.linalg.norm(x-(x@d)[...,None]*d,axis=-1);e=x@np.cross(d,n);kk=(rr<.15)&M&(np.abs(e)<.12)
            for o_ in((-.012,.016) if j==1 else(0.,)):cre+=kk*np.exp(-((al-o_-.9*e*e)/.0085)**2)*np.exp(-(e/.10)**4)
            red+=kk*np.exp(-(al/.05)**2)*.4
        red+=M*(np.linalg.norm(p0-q[3],axis=-1)<.13)*.45
    nail=np.zeros((h,w),int);ne=np.zeros((h,w),bool)
    for f in range(1,6):
        q=I['jp'][f];d=q[3]-q[2];L=np.linalg.norm(d);d=d/L;D=-I['nd'][f] if f>1 else -(I['W'][:3,:3]@(n*.72-lat*.69));D=D-d*(D@d);D/=np.linalg.norm(D);S2=np.cross(d,D);x=X-q[2];al=x@d;ee=x@S2;up=x@D;Wd=.058 if f in(2,3,4) else .046 if f==5 else .070;a0,a1=L*.22,L*.80;ca=(al-(a0+a1)/2)/((a1-a0)/2);kk=(np.abs(ca)**3.2+np.abs(ee/Wd)**2.6)**(1/2.9);reg=M&(part==f)&(up>.008)&(al>0)&(np.linalg.norm(x,axis=-1)<L*1.5);nail[reg&(kk<1)]=f;ne|=reg&(kk>=1)&(kk<1.22)
    part[(part==1)&((p0-B['finger1-2.L'][0])@((B['finger1-2.L'][1]-B['finger1-2.L'][0]))<.0)]=0
    part[(part==1)&(best>.165)]=0
    x=p0-wr;a_=x@u;b_=x@lat;pn=N@R@I['W'][:3,:3]@n   # rough: which side of the hand
    palm=(np.einsum('...j,j->...',N@R,I['W'][:3,:3]@n)>.12)
    for pts,wd,am in PC:
        for _ in range(3):
            q_=np.array(pts);pts=[tuple(q_[0])]+[tuple(z) for a0,b0 in zip(q_,q_[1:]) for z in(a0*.75+b0*.25,a0*.25+b0*.75)]+[tuple(q_[-1])]
        for (a0,b0),(a1,b1) in zip(pts,pts[1:]):
            vx,vy=a1-a0,b1-b0;q=np.clip(((a_-a0)*vx+(b_-b0)*vy)/(vx*vx+vy*vy),0,1);d=np.hypot(a_-a0-vx*q,b_-b0-vy*q);cre=np.maximum(cre,am*np.exp(-(d/wd)**2)*palm*M)
    bump=.0016*vn(p0,30,1)+.0012*vn(p0,70,2);ht=np.where(M,bump-.017*np.clip(cre,0,1),0);gy,gx=np.gradient(gaussian_filter(ht,.55));N2=N.copy();N2[...,0]-=gx*s*.9;N2[...,1]+=gy*s*.9;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=np.array([-.45,.62,.64]);Lk/=np.linalg.norm(Lk);dif=np.clip(N2@Lk,-.2,1);Hh=Lk+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);sp=np.clip(N2@Hh,0,1)
    v=.10+.62*np.clip(dif*.85+.15,0,1)*(.35+.65*A)+.16*A+.10*np.clip(N2@np.array([.8,-.3,.3]),0,1)+.11*sp**22-.13*np.clip(cre,0,1)+.022*vn(p0,6,5)
    red=np.clip(red,0,1)*.9+.18*vn(p0,9,8)+.10*palm
    z=np.where(M,P[...,2],-9);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&((np.roll(z,(dy,dx),(0,1))-z)>.055);e|=M&~np.roll(M,(dy,dx),(0,1))
    o=dict(nail=nail,ne=ne,v=np.where(M,v,0).astype(np.float32),m=M,e=e,red=red.astype(np.float32),part=part.astype(np.int8),side=side.astype(np.float32),a=a_.astype(np.float32),b=b_.astype(np.float32),jp={f:[pix(p) for p in q] for f,q in I['jp'].items()},wr=pix(wr),el=pix(el))
    W4=I['W'];o['line']={k2:[pix(W4[:3,:3]@p+W4[:3,3]) if ab[0]>0 else pix(p) for p,ab in((wr+u*q[0]+lat*q[1]+n*.12,q) for q in L)] for k2,L in LN.items()}
    return o
LN={}
def Rv(up,z):
    z=z/np.linalg.norm(z);up=up-z*(up@z);up/=np.linalg.norm(up);return np.stack([np.cross(up,z),up,z])
SK=hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8')
RD=hx('340c14 5e1a22 8a3030 ae4840 ca6452 de826a eca088 f6bca4 fcd6c0 ffecdc')
GY=hx('10101e 1e2036 303450 464c6a 5e6684 78829c 949eb4 b0b9ca ccd3de e8ecf2')
def view(o,num=()):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=SK[ix];im=np.where((o['red']+bb*.7>.46)[...,None],RD[ix],im)
    p=o['part'];k=np.isin(p,num)&~((p==4)&(o['side']>0));im=np.where(k[...,None],GY[ix],im);k=o['nail']>0;im[k]=np.clip(im[k]*.75+np.array([255,226,220])*.27,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(34,10,20);im[~o['m']]=(20,60,60);return im.astype(np.uint8)
