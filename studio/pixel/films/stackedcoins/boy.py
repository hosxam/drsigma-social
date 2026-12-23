"""boy of eleven: MakeHuman mesh with child proportions, long-sleeved hoodie and knee-length shorts; only lower legs and feet bare"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stackedcoins')
from cot import *
import tod
from tod import _w
def scb(b,legL=1.,legR=1.):
    s,sd=(b.split('.')+[''])[:2]
    if s.startswith(('spine','root')):return np.diag([.82,.86,.86])
    if s.startswith('pelvis'):return np.diag([.80,.84,.86])
    if s.startswith(('clavicle','shoulder')):return np.eye(3)*.80
    L,R=1,1
    if s.startswith('upperarm'):L,R=.84,.70
    elif s.startswith('lowerarm'):L,R=.84,.74
    elif s.startswith(('wrist','metac','finger')):return np.eye(3)*.80
    elif s.startswith('upperleg'):L,R=.86,.72
    elif s.startswith('lowerleg'):L,R=.86*(legL if sd=='L' else legR),.74
    elif s.startswith(('foot','toe')):return np.eye(3)*.84
    elif s.startswith('neck'):return np.diag([.80,.78,.80])
    else:return np.eye(3)*HSC
    d=DIRS[b][:,None];return R*np.eye(3)+(L-R)*(d@d.T)
def SCB(l=1.,r=1.):return {b:scb(b,l,r) for b in BO}
HOOD,HTR,SHO,SHT2,WHT=60,61,62,63,64
PAL.update({HOOD:hx('3e0a10 661018 921c20 bc3028 dc4c34 f07048 fa9a6c fec8a0 ffe8d0'),HTR:hx('4a3a34 7c6a5c ac9a84 d4c4a8 f0e4cc fffaec'),SHO:hx('0a1026 141e40 20305e 30487e 48669e 6c8cbe 9cb6da ccdcf0')})
PAL[LIP]=hx('5a2418 86402c a85c42 c47a5a dc9a78 f0bc9c')
PAL[HAIR]=hx('080508 140d12 22161a 36221f 4e3226 6c4a34 90684a')
PAL[SK]=hx('3e1814 662c1e 90472c b4663f cf8656 e4a576 f3c49a fcdfbe fff0da')
_ha=[0,20,34,46,60,75,100,180];_hb=[7.92,7.90,7.86,7.76,7.62,7.44,7.12,6.85]
def hairb(V):
    x,y,z=V0.T;c=V0[FB].mean(1);ax_=np.abs(c[:,0]);aa=np.degrees(np.arctan2(ax_,c[:,2]-.05));k=(c[:,1]+.06*np.sin(c[:,0]*31)*(c[:,2]>.6)>np.interp(aa,_ha,_hb))&~((ax_>.80)&(c[:,1]<7.40)&(c[:,2]>-.30))
    q=trimesh.Trimesh(V,FB,process=False);off=.035+.10*ss(y,7.2,8.0);P=V+np.asarray(q.vertex_normals)*off[:,None];f=FB[k];u,i=np.unique(f,return_inverse=True);m=trimesh.Trimesh(P[u],i.reshape(-1,3),process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=4);return m
def cloth(I,step=.07,legs=True,body=True,rolled=.16):
    D=I['HD'];RS=I['RW']['spine02'];RP=I['RW']['root'];mid=(D['upperarm01.L']+D['upperarm01.R'])/2;ch=mid+RS@np.array([0,-.40,.0]);hp=(D['upperleg01.L']+D['upperleg01.R'])/2+RP@np.array([0,.0,.0]);be=D['spine03']+RS@np.array([0,0,.02]);X=lambda R,x:R@np.array([x,0,0.]);S_=[]
    if body:
        S_+=[(ch+X(RS,-.50),ch+X(RS,.50),.72,.72,.4,0),(ch,be,.86,.92,.5,0),(be+X(RS,-.28),be+X(RS,.28),.74,.74,.5,0),(be,hp,.82,.72,.5,0),(hp+X(RP,-.42),hp+X(RP,.42),.74,.74,.45,0),(mid+RS@np.array([0,.10,-.16]),mid+RS@np.array([0,.42,-.12]),.50,.50,.35,5)]+[(mid+RS@np.array([0,.42,-.12]),mid+X(RS,q*.95)+RS@np.array([0,-.10,-.02]),.36,.34,.35,5) for q in(1,-1)]
        for sd in 'LR':sh,el,wr=D['upperarm01.'+sd],D['lowerarm01.'+sd],D['wrist.'+sd];u=nrm(wr-el);S_+=[(sh+(el-sh)*.12+RS@np.array([-.10 if sd=='L' else .10,-.06,0]),el,.40,.37,.34,1),(el,wr+u*.06,.39,.27,.10,2)]
    if legs:
        for sd in 'LR':h,kn=D['upperleg02.'+sd],D['lowerleg01.'+sd];u=nrm(kn-h);S_+=[(h,kn-u*rolled,.66,.60,.26,3)]
    P=np.array([q for s in S_ for q in s[:2]]);lo=P.min(0)-1.25;hi=P.max(0)+1.25;n=np.ceil((hi-lo)/step).astype(int);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij',sparse=True);d=None
    def cap(a,b,r1,r2):
        a,b=a.astype(np.float32),b.astype(np.float32);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    for a,b,r1,r2,k,i in S_:q=cap(a,b,r1,r2);d=q if d is None else smin(d,q,k)
    for a,b,r1,r2,k,i in S_:
        if i in(2,3):u=nrm(b-a);c=b+u*.03;e=((x-c[0])*u[0]+(y-c[1])*u[1]+(z-c[2])*u[2]);near=(x-b[0])**2+(y-b[1])**2+(z-b[2])**2<(.75 if i==2 else 1.0)**2;d=np.where(near,np.maximum(d,e),d)
    V,F,_,_=marching_cubes(d,0.,spacing=tuple((hi-lo)/(n-1)));V=V+lo;A=np.zeros((len(V),4));best=np.full(len(V),1e9)
    for a,b,r1,r2,k,i in S_:
        ab=b-a;L=np.linalg.norm(ab);t=((V-a)@ab)/(L*L);q=np.clip(t,0,1);dd=np.linalg.norm(V-a-q[:,None]*ab,axis=1)-(r1+(r2-r1)*q);m=dd<best;best[m]=dd[m];A[m,0]=i;A[m,1]=(t*L)[m];A[m,2]=(L-t*L)[m]
    m=np.isin(A[:,0],(0,));up_=RP@np.array([0,1.,0]);h=(V-hp)@up_;A[m,1]=h[m];A[:,3]=np.where(np.isin(A[:,0],(0,3,5)),h,9);return V,F,A
F_LEG=FBODY[((_w('upperleg','lowerleg','foot','toe')>.5)&(UL>-.45))[FBODY].all(1)]
def kid(P,lid=0.,smile=0.,M=np.eye(3),T=(0,0,0),S=None,l=1.,r=1.,parts='all',ln=1,side='LR',rolled=.16,cry=0.):
    S=S or Scene();V,I=pose(P,cry,lid,smile,SC=SCB(l,r));T=np.array(T,float);fl=np.array([1,-1,1]);X=lambda v:((v@M.T)+T)*fl;A0=np.c_[V0,np.zeros(len(V0))]
    if parts=='all':
        v,f,a=cloth(I,rolled=rolled);S.add(X(v),f,a,1);v,f,a=sub(V,F_HEAD,A0,1);S.add(X(v),f,a,3);S.add(X(V),F_TNG,A0,4);Rh=I['RW']['head'];hh=I['HD']['head'];hp=BN['head'][0];tf=lambda v:tod.HSC*(v-hp)@Rh.T+hh
        for v,f,d in eyes(0,0,0):S.add(X(tf(v)),f,np.c_[d,np.zeros(len(d))],5)
        m=hairb(head(0,0));v,f=subdivide_loop(np.asarray(m.vertices),m.faces,1);S.add(X(tf(v)),f,np.c_[v,np.zeros(len(v))],6);v,f,a=sub(V,F_HAND,A0,1);S.add(X(v),f,a,2)
    else:v,f,a=cloth(I,body=False,rolled=rolled,step=.05);S.add(X(v),f,a,1)
    sd=V0[F_LEG].mean(1)[:,0]>0;k=np.ones(len(sd),bool) if side=='LR' else (sd if side=='L' else ~sd)
    v,f,a=sub(V,F_LEG[k],A0,ln);S.add(X(v),f,a,9)
    I['X']=lambda q:(np.asarray(q)@M.T+T);I['V']=V;return S,I
def shadeB(q,scale,lid=0.,cry=0.,smile=0.,gaze=(0,0)):
    d=shadeT(q,scale,lid,cry,gaze,smile);d=shadeA(d,q,scale);pt,A=q['part'],q['A'];pid=d['pid'];v=d['v'].astype(float)/255;x,y,z=A[...,0],A[...,1],A[...,2];Pw=q['P']/scale;n5=vn(Pw+50,2.0,3);n6=vn(Pw+50,6.,4);n7=vn(Pw+50,18.,6)
    k=pt==1;i=np.round(x);b=light(q['N'],q['ao'],.05*scale*(np.sin(y*5+3*n5)*.30+.9*n5*.6+.40*n6+.10*n7),.04,.17,.57)
    hh=A[...,3];sh=k&((hh<-.10)|((i==3)&(y>.45)));ho=k&~sh;pid[ho]=HOOD;v[ho]=b[ho];pid[sh]=SHO;v[sh]=b[sh]
    st=ho&(i==0)&(y>1.75)&(y<2.2);pid[st]=HTR;v[st]=b[st];w=ho&(hh<.12);v[w]=np.clip(b[w]*.80+.03*np.sin(np.arctan2(Pw[...,0],1)*90)[w],0,.99)
    c=ho&(i==2)&(z<.20);v[c]*=.80;h=sh&(i==3)&(z<.10);v[h]=np.clip(b[h]*1.25+.05,0,.99);h=sh&(i==3)&(np.abs(z-.12)<.02);v[h]*=.55
    # legs: soft skin only
    e=(edges(q['P'],q['m'],.26*scale)&(pt==1))|(edges(q['P'],q['m'],.09*scale)&(pt==9));pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);d['part']=pt.astype(np.int8);return d
def shotB(S,scale,c,w=300,h=520,R=np.eye(3),aon=12,**k):
    setdim(w,h);q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.0*scale,scale=scale);return shadeB(q,scale,**k),q
def rgb(d,bg=None):im=tintT(d);m=d['pid']!=255;return dict(im=im,m=m,pt=d['part'])
STAND=dict(uaL=(.26,-1,.02),laL=(.10,-1,.20),haL=((.02,-1,.16),(.95,.05,.3)),uaR=(-.26,-1,.02),laR=(-.10,-1,.20),haR=((-.02,-1,.16),(-.95,.05,.3)),curlL=22,curlR=22,ulL=(.10,-1,.02),llL=(.04,-1,-.05),ulR=(-.10,-1,.02),llR=(-.04,-1,-.05),ftL=((.22,0,1),(0,1,0)),ftR=((-.22,0,1),(0,1,0)),head=(0,2,0))
if __name__=='__main__':
    import time;t=time.time();o=[]
    for R in(rot(0,3),rot(-70,4),rot(160,4)):
        S,I=kid(STAND,smile=.3);d,q=shotB(S,33,(0,.6,0),R=R,smile=.3);a=rgb(d);o.append(np.where(a['m'][...,None],a['im'],90));print(time.time()-t,I['V'][:,1].min(),I['V'][:,1].max(),flush=True)
    cv2.imwrite('p.png',cv2.resize(np.concatenate(o,1)[...,::-1].astype(np.uint8),None,fx=1.6,fy=1.6,interpolation=0))
