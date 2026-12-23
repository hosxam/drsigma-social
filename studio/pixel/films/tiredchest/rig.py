"""tiredchest: six year old boy on his mother's lap, breathing rig, faces"""
import sys;sys.path.insert(0,'/home/claude/px/vid/tiredchest')
from place import *
import kidm as K,time
from scipy.optimize import minimize
sys.path.append('/home/claude/px/vid/anaphylaxis');import facep
t0=time.time()
AA='/home/claude/px/vid/tiredchest/a/'
def dump(n,o):pickle.dump(o,open(AA+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def load_(n):return pickle.load(open(AA+n+'.pkl','rb'))
Q.update(sun=hx('3a1e08 5e340c 885012 b0701c d0902c e8b044 f6ca64 fcdc8c fee9b4 fff4d8 fffcf0'),chk=hx('12202c 1c3040 2a4456 3c5c70 54788c 7096a6 90b2be b2ccd2 d0e0e2 e8f2f2 fafefe'),
 forest=hx('041412 08241e 0c382c 124e3c 1a664e 288064 429a7e 68b49c 96cebc c4e6da ecf8f4'),cob=hx('08102e 0e1a4a 16286a 203a8c 2e50ae 446aca 6488de 8ca8ec b4c8f4 d8e4fa f6faff'),
 red=hx('24060a 440a12 6c121c 961e28 bc3034 d64c44 e86e5e f29682 f8bea8 fcdcce fff2ea'),slate=hx('10141e 1c2230 2a3346 3c485e 526078 6a7a92 8696ac a4b2c4 c2ccd8 dee4ea f6f8fa'),
 lil=hx('1c1434 2e2250 463670 604e90 7c6aae 9a88c6 b6a6da d0c4ea e4dcf4 f4f0fc ffffff'),grn=hx('06180e 0c2a1a 144028 1e5a38 2c764a 42925e 62ac78 8ac498 b2dabc d6ecda f4faf4'),nav=hx('060a1c 0c142e 142044 1e305c 2c4476 405c90 5a78a8 7a96be 9eb4d2 c4d2e4 e8eef6'))
K.KA=.36;S2=.128;KC=np.array([0,.690,-.012])
SKC=hx('32140e 542618 7c3e26 a05a38 be7a50 d69a6e e8ba90 f4d6b4 fcecd6');HRC=hx('060408 0e0a10 1a141c 2a222c 3e343e 544a54 6e646e')
LIPC=hx('5a1a20 8a3834 b85c50 d88070 eea490 fcc8b4');MOUC=hx('1a0208 34060e 560e18 7c1a24 a03038');TON=hx('6a1a28 9a3442 c45a62 e08084 f4aaa6');EYC=hx('5a2c34 946066 c8a09c ecd4cc faf0ea ffffff')
KP=dict(sc=.60,sx=.86)
def ks(P):P=dict(KP,**P);P.pop('hs',0);return P
def tow(P,V):
    P=ks(P);v=(np.asarray(V,float)-np.array([0,6.6,.1]))*S2+KC;v=v/np.array([P['sx'],1,1]);return poser(P)(v,'g_hair')
def puff(v,b,n=''):
    """b: 0 breath out .. 1 breath in, fighting: chest and shoulders heave up, belly goes the other way. v in rest coords"""
    v=np.array(v,float);x,y,z=v.T;ar=isarm(v);ch=ss_(y,.24,.36)*(1-ss_(y,.60,.68));up=ss_(y,.36,.56)*(1-ss_(y,.63,.67));be=np.exp(-((y-.13)/.085)**2)*(z>-.02)*(~ar)
    v[:,1]+=.030*b*up;v[:,2]+=(.020*b*ch*(z>0)-.034*(b-.35)*be*1.0)*np.where(ar,.3,1);v[:,0]*=1+.045*b*ch;return v
RAW['c_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>.01)&(c[:,1]<.640-.035*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.016+.030*(1-ss_(v[:,1],.06,.19))*(~isarm(v)),6)
_cut_=lambda m,sel:(lambda q:(q.remove_unreferenced_vertices(),q)[1])(trimesh.Trimesh(m.vertices,m.faces[sel(m.triangles_center)],process=False))
_kb=_cut_(RAW['h_skinc'],lambda c:(c[:,1]<.660)|(np.abs(c[:,0])>.10));RAW['k_arm']=_cut_(_kb,lambda c:isarm(c)|(c[:,1]>.612));RAW['k_vest']=_cut_(_kb,lambda c:~(isarm(c)|(c[:,1]>.612)))
def kpose(n,P,pal,st,nm,b=0.):
    m=RAW[n];v=np.asarray(m.vertices,float);P=dict(P);return (trimesh.Trimesh(poser(P)(puff(v,b),n),m.faces,process=False),v,pal,st,nm)
_H={}
def boyhead(P,cry=0.,lid=0.,jaw=0.,sm=0.,b=0.,**_):
    K.JAW=jaw;K.WHO='boy';V=K.head(cry,lid,0,0,0)
    if sm:x,y,z=K.V0.T;q=np.exp(-((np.abs(x)-.25)/.09)**2-((y-6.61)/.10)**2)*(z>1.);V[:,1]+=.050*sm*q;V[:,0]+=np.sign(x)*.02*sm*q
    k=(K.V0[:,1]>5.45)&((np.abs(K.V0[:,0])<.55)|(K.V0[:,1]>6.15));f=K.FB[k[K.FB].all(1)];tg=K.TG[f].all(1);T=lambda v:tow(P,v)+np.array([0,.010*b,0])
    o=[(trimesh.Trimesh(T(V),f[~tg],process=False),K.V0,SKC,'x','k_face'),(trimesh.Trimesh(T(V),f[tg],process=False),K.V0,TON,'x','k_tong')]
    for v,ff,dr in K.eyes(0,0,0):o.append((trimesh.Trimesh(T(v),ff,process=False),dr,EYC,'x','k_eye'))
    if not _H:_H[0]=K.hairmesh(K.head(0,0,0,0,0))
    m=_H[0];h=np.asarray(m.vertices);o.append((trimesh.Trimesh(T(h),m.faces,process=False),h,HRC,'x','k_hair'));return o
def boy(P,b=0.,**f):
    P1=ks(P);return [kpose('k_arm',P1,SKC,'skin','skin',b),kpose('k_vest',P1,Q['red'],'cloth','h_shirt',b),kpose('h_boot',P1,Q['white'],'x','h_boot'),kpose('c_shirt',P1,Q['red'],'cloth','h_shirt',b),kpose('h_trou',P1,Q['nav'],'cloth','h_trou')]+boyhead(P,b=b,**f)
g_=lambda d,w:np.exp(-(d/w)**2)
def stripe(d):
    """two white bands across the red T-shirt (rest coordinates)"""
    nm=np.array(d['names']+['']);k=(nm[d['pid']]=='h_shirt');y=d['A'][...,1];x=np.abs(d['A'][...,0]);tk=k&(x<np.minimum(armb(y)-.018,.158))&(((y>.355)&(y<.400))|((y>.255)&(y<.300)));im=d['im'];l=(im@np.array([.3,.59,.11]))/255.;h,w=l.shape;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];p=Q['white'];im[tk]=p[np.clip((l*1.9*11+bb*.8).astype(int),2,10)][tk];im[d['e']&k&~((y>.28)&(y<.50)&(x>.13))]=(26,6,14);return d
def paintb(d,cry=0.,lid=0.,jaw=0.,gaze=(0,0),red=.3,pale=0.,sm=0.,**_):
    nm=np.array(d['names']+['']);pn=nm[d['pid']];A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];ax=np.abs(x);ppm=d['ppm']*S2*.60;im=d['im'].astype(float);h=pn=='k_face';N=d['N']
    v=.07+.44*np.clip(N@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];q=lambda k,p,w:im.__setitem__(k,p[np.clip(np.floor(np.clip(w,0,.999)*len(p)+b*.75),0,len(p)-1).astype(int)][k]);px=1/ppm
    hk=pn=='k_hair';n=vn(np.stack([x*30,y*4,z*30],-1),1.,4);q(hk,HRC,v+.12*n+.06*np.clip(N@HH,0,1)**20+.04)
    bl=g_(ax-.45,.19)*g_(y-6.88,.17)*(z>.7)*h*red;c=bl[...,None]*.6;im=im*(1-c)+np.array([214,70,60])*c
    sk=h|(pn=='skin');im[sk]=im[sk]*(1-pale)+(im[sk].mean(-1,keepdims=True)*np.array([1.02,.98,1.0]))*pale
    my=6.6075;u=np.clip(ax/.258,0,2);up=.125*np.clip(1-u**2.,0,1)**.8*(1-.20*g_(x,.035));lo=-.105*np.clip(1-u**2.2,0,1)**.7;thr=np.where(y<6.53,1.455,1.50)-1.6*x*x;ins=h&(z<thr)&(ax<.255)&(y>6.40)&(y<6.97)&(z>.0);lp_=h&~ins&(z>1.3)&(u<1)&(y-my-.05*sm*(ax/.25)**2<up)&(y-my-.05*sm*(ax/.25)**2>lo)
    LC=LIPC*(1-.55*pale)+np.array([120,96,124])*.55*pale;q(lp_,LC,v+.06);q(ins,MOUC,v*.7);k=pn=='k_tong';q(k,TON,v+.05)
    if jaw<.02 and cry<.05:s_=h&(np.abs(y-my-.10*sm*(ax/.25)**2)<max(.011,px*.45))&(u<1.02)&(z>1.3);im[s_]=(40,8,16)
    if ppm<26:
        k=(h|(pn=='k_tong')|ins)&(z>1.0)&(np.hypot(x/.40,(y-6.62)/.28)<1);q(k,SKC,np.full_like(v,.55)+.25*(v-.4))
        if jaw>.1:k&=np.hypot(x/.15,(y-6.58)/(.06+.12*jaw))<1;im[k]=(84,20,30)
        else:k&=(ax<.21)&(np.abs(y-6.585-2.4*sm*x*x)<max(.030,px*.42));im[k]=(120,38,42)
    w_=max(.030,px*.7);by=(7.535+.10*(ax-.10)-1.1*np.clip(ax-.30,0,1)**1.6)*(1-cry)+cry*(7.60-.34*(ax-.10)-.5*np.clip(ax-.36,0,1)**1.5);br=h&(z>.9)&(np.abs(y-by)<w_)&(ax>.12)&(ax<.50);im[br]=im[br]*.45+np.array([40,18,16])*.55
    if ppm>60:ns=h&(z>1.2)&(((ax-.075)/.035)**2+((y-6.865)/.020)**2<1);im[ns]*=.45
    k=pn=='k_eye';dl=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0
    if lid<.8:
        gx,gy=gaze;r=np.hypot(x-gx,y-gy);q(k,EYC,.62+.30*d['ac']);ir=k&(r<.60)&(z>0);q(ir,hx('1a0c08 341a10 54301c 7a4a2c a06a42'),.30+.42*np.clip(-(y-gy)*1.6,-.4,1)+.1);im[k&(r<.30)&(z>0)]=(10,4,8);hi=k&(np.hypot(x-gx+.20,y-gy-.22)<max(.14,px/.205*.5))&(z>0);im[hi]=(255,255,255)
        im[k&(y>.42)]*=.72;e=h&(z>1.)&(np.abs(ax-.308)<.215)&(y>7.24-.10*lid)&(y<7.45)&dl;im[e]=(30,10,12)
    else:
        q(k,SKC,v-.02);ln=(h|k)&dl&(np.abs(np.where(k,y+.12,9))<max(.09,px/.205*.4));im[ln]=(44,14,16);shut=1
    ee=d['e'].copy()
    if ppm<26:ee&=~(h&(z>1.1)&(np.hypot(x/.40,(y-6.62)/.28)<1))
    im[ee]=np.array([26,6,14])
    if lid>=.8:lash(im,h,x,y,z,ppm)
    d['im']=im.clip(0,255).astype(np.uint8);d['ins']=ins|(pn=='k_tong');return stripe(d)
def lash(im,h,x,y,z,ppm):
    """closed eyes: one clean curved lash line each, fitted to where the face really is on screen"""
    k=h&(np.abs(x)<.75)&(y>6.85)&(y<7.75)&(z>.95)
    if k.sum()<12:return
    r,c=np.nonzero(k);M_=np.stack([x[k],y[k],np.ones(len(r))],1);S=np.linalg.lstsq(M_,np.stack([c,r],1).astype(float),rcond=None)[0];b=im.clip(0,255).astype(np.uint8).copy()
    for s in(1,-1):
        u=np.linspace(.13,.49,14);P=np.stack([s*u,7.225+1.3*(u-.31)**2,np.ones(14)],1)@S;cv2.polylines(b,[np.round(P).astype(np.int32)],False,(34,8,14),2 if ppm>55 else 1)
        if ppm>55:Q_=np.stack([s*u,7.255+1.3*(u-.31)**2+.07*np.sin((u-.13)/.36*np.pi),np.ones(14)],1)@S;cv2.polylines(b,[np.round(Q_).astype(np.int32)],False,(120,64,44),1)
    im[:]=b
def mouthin(d,jaw):
    I=d['ins'].copy()
    if I.sum()<60:return d
    q=dict(ins=I,blk=np.zeros_like(I),im=d['im']);K.mouth(q,jaw);d['im']=q['im'];return d
def mface(d,o=.9,worry=.8,gaze=(.1,-.12)):
    nm=np.array(d['names']+['']);A=d['A'];sk=nm[d['pid']]=='fskin';im=d['im']
    if d['ppm']<200:
        x=A[...,0]+.006;y=A[...,1];fr=sk&(A[...,2]>.0)
        for s in(-1,1):e=np.abs(x-s*.0365);im[fr&(e<.0085)&(np.abs(y-.764)<.0060)]=(44,20,20);im[fr&(e<.0170)&(np.abs(y-.782-.10*(.0365-np.abs(x)))<.0036)]=(92,48,40)
        im[fr&(np.abs(x)<.016)&(np.abs(y-.699)<.0036)]=(140,56,56);return d
    im=facep.paint(im,A,sk,o,worry,gaze);im[d['e']]=(26,6,14);d['im']=im;return d
# ------------- arm targets
def ptw(P,q,n,kid):
    P=ks(P) if kid else dict(dict(sc=.95,sx=.86),**P);return poser(P)(np.array([q,q],float),n)[0]
def solve(P,s,target,kid,x0,reach=(.355,.03,.0)):
    sd='L' if s>0 else 'R'
    def f(a):
        A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],0);h=ptw(A,(s*reach[0],reach[1],reach[2]),'h_skinc',kid);return 900*((h-target)**2).sum()+.00002*((a-np.array(x0))**2).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500));a=r.x;h=dict(P);h['sh'+sd]=(a[0],0,s*a[1]);h['el'+sd]=(a[2],s*a[3],0);print(sd,a.round(1),round(f(a),3));return h
SEAT=-.50;YW=24;MR=np.array([.02,SEAT+.10,-.38]);_f=rot(0,YW,0)
MP=dict(LAP,rroot=(0,YW,0),root=tuple(MR),waist=(0,0,0),neck=(18,6,0),hipL=(-84,0,-12),hipR=(-84,0,12),shL=(-30,0,-12),shR=(-30,0,12),elL=(-44,-30,0),elR=(-44,30,0),twL=80,twR=-80)
def GR(f=.24,u=.125,x=.10):return tuple(MR+_f@np.array([x,u,f]))
SKM_=(P_['skin']*.62+P_['skindark']*.38).astype(np.uint8)
import place as _pl;_pl.SKM=SKM_
FIGHT=dict(rroot=(0,YW-4,0),root=GR(.27),hipL=(-80,0,-9),hipR=(-80,0,9),knL=(66,0,0),knR=(72,0,0),waist=(20,0,0),neck=(-16,0,0),twL=95,twR=-95)
QUIET=dict(FIGHT,rroot=(0,YW-26,0),root=GR(.30,.115,.09),waist=(-17,0,9),neck=(6,14,16),hipL=(-74,0,-12),hipR=(-74,0,12),knL=(52,0,0),knR=(58,0,0))
UPR=dict(FIGHT,root=GR(.27),waist=(3,0,0),neck=(0,-14,0))
def rig():
    """hands on knees while he fights; limp in the lap when he tires; pointing when he is better"""
    F=dict(FIGHT);G=dict(QUIET);U=dict(UPR)
    for s in(1,-1):
        F=solve(F,s,ptw(F,(s*.135,-.33,.085),'h_trou',1)+np.array([0,.012,0]),True,(-50,-6,-10,-20))
        G=solve(G,s,ptw(G,(s*.11,-.16,.10),'h_trou',1)+np.array([0,.012,.0]),True,(-14,-4,-30,-20))
    U=solve(U,1,np.array(U['root'])+np.array([.26,.20,.24]),True,(-40,-12,-30,10));U=solve(U,-1,ptw(U,(-.12,-.20,.10),'h_trou',1)+np.array([0,.012,0]),True,(-20,-6,-30,-20));U['twL']=70
    o={}
    for n,g,w in(('F',F,.10),('G',G,.16),('U',U,.10)):
        M=dict(MP);M['neck']={'F':(20,20,0),'G':(20,24,-4),'U':(16,22,0)}[n]
        for s in(1,-1):M=solve(M,s,ptw(g,(s*.205,w,.03),'h_shirt',1),False,(-35,-8,-60,-40))
        o[n]=(g,M)
    M=dict(o['F'][1]);return o
def mom(P):return seated(P,'forest','cob')
def nurse(P):
    m=cat(*[ball((q*.172,.548,-.028),(.066,.070,.070)) for q in(-1,1)]);v=np.asarray(m.vertices);P2=dict(dict(sc=.95,sx=.86),**P)
    return woman(P,'nav','lil')+[(trimesh.Trimesh(poser(P2)(v,'m_slv'),m.faces,process=False),v,Q['lil'],'cloth','m_slv')]
