"""the ward (day, night, morning) with our man and the night nurse; glass man with his airway; air sacs as glass rooms; the empty antidote case"""
import sys
from bk_a import *
import organ
from skimage import measure
MGW=hx('0e2a2c 1c4442 2e605a 447c74 5e988c 7cb2a4 9ccabc bcdece d6ece0 ecf8f0 ffffff')
CW_=camera(76,10,150,(.30,.30,.16));CN=camera(58,12,176,(.30,.36,-.12));CX_=camera(70,8,430,(.0,.62,-.62))
base=[q for q in ward() if q[4] not in('clkh','cal')]
def khim(P,low=.36,k=1.):
    def f(u,v):
        a=u*2*math.pi;y=lp(.655,low+.05*abs(math.sin(a)),v);Y_=[.36,.45,.53,.57,.60,.63,.66];rx=np.interp(y,Y_,[.262,.252,.232,.200,.150,.112,.086])*k;rz=np.interp(y,Y_,[.205,.192,.168,.145,.125,.112,.100]);q=(.010*math.sin(a*7+y*30)+.006*math.sin(a*15-y*40))*v**.6;return ((rx+q)*math.sin(a),y,(rz+q)*math.cos(a)-.012)
    b=grid(f,160,40);v=np.asarray(b.vertices,float);Z=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z,shR=Z,elL=Z,elR=Z))(v,'b_tee'),b.faces,process=False),v,V_['navy'],'cloth','khim')
def gown(P):
    return [collar(P,MGW,'gown'),pose('h_skinc',P,SKD,'skin','skin'),pose('h_hair',P,DARKH,'hair','hair'),pose('h_brow',P,DARKH*.5,'x','brow'),pose('b_tee',P,MGW,'cloth','gown')]
RAW['n_slv']=shell(lambda c:isarm(c)&(c[:,1]>.075)&(c[:,1]<.63),lambda v:.030+.016*ss_(v[:,1],.36,.10)-.012*ss_(v[:,1],.50,.60),45)
def nurse_(P):
    o=[q for q in doc(P) if q[4] not in('dslv','dtop')];P=dict(dict(sc=.98,sx=.88),**P);m=RAW['b_tee'];v=np.asarray(m.vertices,float);f=m.faces[~isarm(m.triangles_center)];return o+[(trimesh.Trimesh(poser(P)(v,'b_tee'),f,process=False),v,PL_['sea'],'cloth','dtop'),armcut('n_slv',P,PL_['sea'],'cloth',lambda c:c[:,1]>-9)[:4]+('dslv',)]
LT=dict(day=((1.05,.90,.62),(.46,.50,.60)),night=((.30,.38,.72),(.23,.27,.50)),morn=((1.15,.78,.50),(.42,.42,.56)))
def wsh(ps,cam,faces,aon=None,edge=.02):
    d=render(ps,cam,aon=AON if aon is None else aon,aol=.3,edge=edge,pls=[((-2.2,2.6,.9),2.6,.35),((-.25,1.55,-.75),1.15,.15),((XW_-.3,1.0,.14),.75,.2)]);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=who=='skin'),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c;thin(d,np.array(d['names']+[''])[d['pid']])
    nm=np.array(d['names']+['']);p=nm[d['pid']];o={};e=d['e'];q9=lambda L:q8(np.minimum(L,1.25))
    gn=(p=='gown')&(np.hypot((d['A'][...,0]*24+.5*(np.floor(d['A'][...,1]*24)%2))%1-.5,(d['A'][...,1]*24)%1-.5)<.20)
    for k,(kc,amb) in LT.items():
        a=pal_(d,.14+.68*d['v']+.22*np.minimum(d['PL'][0]*1.3,1))*(np.array(amb)+q9(d['PL'][0]*1.35)*np.array(kc)*.62)
        if k=='night':a=a+pal_(d,.2+.7*d['v'])*(q9(d['PL'][1]*1.5)*np.array((1.15,.72,.34))+q9(d['PL'][2]*1.2)*np.array((.16,.52,.56)))
        a[gn]*=np.array((.50,.72,.80));a[e]=a[e]*.1+np.array([6,5,14]);o[k]=np.clip(a,0,255).astype(np.uint8)
    f=lambda y0,y1,z0,z1,x:proj(cam,np.array([(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0)]))[:,:2]
    o.update(z=d['z'].astype(np.float32),m=d['m'],lcd=f(UY0,UY1,UZ0,UZ1,XW_-.124),mlcd=p=='lcd',mclk=p=='clkf',clk=np.stack([proj(cam,np.array([(XW_-.04,1.42,-.55),(XW_-.04,1.52,-.55),(XW_-.04,1.42,-.45)]))[:,:2]])[0],p=p);return o
def TW(L,f,k='day'):cv2.imwrite(TT+f,np.concatenate([np.where(o['m'][...,None],o[k],np.uint8([60,60,90])) for o in L],1)[...,::-1])
SE=dict(root=(-W_+.16,MT+.10,.14),rroot=(0,-90,0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(78,0,0),knR=(78,0,0),waist=(8,0,0),neck=(4,14,0),shL=(-22,0,-10),shR=(-22,0,10),elL=(-50,0,0),elR=(-50,0,0))
def bag(x,y,z,op=0.):
    b=rbox(x-.13,x+.13,y,y+.25,z-.22,z+.22,.07,5);R_=cat(*[cyl(p,q,.014,8) for s in(-1,1) for p,q in zip(*(lambda L:(L,L[1:]))([(x+s*.07,y+.24+.13*math.sin(a),z+.11*math.cos(a)) for a in np.linspace(0,math.pi,12)]))]);return [(b,None,RED,'cloth','bag'),(R_,None,RED*.6,'x','bagh'),(BX(x-.012,x+.012,y+.245,y+.262,z-.17,z+.17),None,PVC,'gloss','zip')]
def fbed():return [q for q in hbed() if q[4] not in('pole','ivb')]
CWN=camera(76,10,172,(.30,.27,-.02))
LYQ=dict(PRP,waist=(38,0,0),neck=(10,-30,4))
def nstand(yw,x,z,**k):return dict(dict(root=(x,FL_+.90,z),rroot=(0,yw,0),neck=(6,0,0),shL=(-6,0,-10),shR=(-6,0,10),elL=(-14,0,0),elR=(-14,0,0),sc=.96,sx=.82),**k)
def robeN(P):
    """long loose tunic to the knee so no body shape shows"""
    r=robe(dict(P));v=r[1];f=r[0].faces;c=v[f].mean(1)[:,1];q=trimesh.Trimesh(r[0].vertices,f[(c>-.46)&(c<.50)],process=False);return [(q,v,PL_['sea'],'cloth','dtun')]
def nur(P,k=.86,low=.43):return nurse_(P)+robeN(P)+[khim(P,low,k)]
if 'wpose' in W0:
    o={};P=SE;t=np.array([-W_+.02,MT+.27,.46]);a=[]
    for dz in(-.05,.10):Q_=hold2(P,np.array([-W_+.10,MT+.30,.52+dz]),'L',(0,-.5,1),(0,-1,0));a.append(dict(Q_,shR=(-30,0,12),elR=(-46,0,0)))
    o['sit']=a;N=nstand(180,-.62,1.02);o['stop']=[dict(N,shR=(-72,0,8),elR=(-22,0,0)),dict(N,shR=(-80,0,8),elR=(-30,0,0))]
    N=nstand(-90,.62,.60);o['nw']=[hold2(hold2(dict(N,neck=(k,n,0)),np.array([.40,.36,.50]),'L',(-.4,.3,-.8),(0,1,0)),np.array([.40,.36,.72]),'R',(-.4,.3,.8),(0,1,0)) for k,n in((16,38),(8,14))];pickle.dump(o,open(AA+'wp.pkl','wb'))
if 'ward' in W0:
    wp=pickle.load(open(AA+'wp.pkl','rb'));B=base+fbed()
    def clipb():return [(rbox(.28,.48,.375,.392,.46,.76,.005,2),None,OCR,'x','cb'),(rbox(.295,.465,.393,.398,.475,.74,.002,2),None,PVC,'x','cp')]
    L=[wsh(B+gown(P)+[trouc(P,GTR),pose('h_boot',P,PVC,'x','sock')]+bag(-W_+.16,MT+.01,.60)+nur(n),CW_,[('skin',dict(mouth=m_,brow=b_,o=o_)),('dskin',{})]) for P,n,m_,b_,o_ in((wp['sit'][0],wp['stop'][0],.12,.5,1.),(wp['sit'][1],wp['stop'][1],.0,-.3,1.))]
    TW(L,'w1.png');J=[]
    for w,ne,m_,o_ in((38,8,.15,.9),(44,-2,.95,.35),(40,4,.7,.3)):P=dict(LYQ,waist=(w,0,0),neck=(ne,-40,4));J.append(wsh(B+gown(P)+[(q[0],None,PL_['peri'] if q[4]=='quilt' else q[2])+q[3:] for q in quilt1(P,.02)],CN,[('skin',dict(mouth=m_,brow=.6,o=o_))]))
    TW(J,'w2.png');N=[]
    for i,(b,n) in enumerate(((0.,0),(.5,0),(1.,0),(0.,1))):
        P=dict(LYQ,waist=(34+2.0*b,0,0),neck=(14,-22,6));N.append(wsh(B+gown(P)+[(q[0],None,PL_['peri'] if q[4]=='quilt' else q[2])+q[3:] for q in quilt1(P,-.06,br=b)]+nur(wp['nw'][n])+clipb(),CWN,[('skin',dict(o=.02,mouth=.0)),('dskin',dict(gy=-.002))]))
        if Qk and i==0:break
    TW(N,'w3.png','night');E_=wsh(B,CW_,[]);TW([E_],'w4.png','morn')
    G=lambda o,*k:{i:o[i] for i in k+('lcd','mlcd','mclk','clk')}
    pickle.dump(dict(sit=[G(o,'day') for o in L],joke=[G(o,'day') for o in J],night=[G(o,'night') for o in N],empty=G(E_,'morn','z')),open(AA+'ward.pkl','wb'))
if 'walk' in W0:
    o=[]
    for i in range(3 if Qk else 8):
        q=i/(3 if Qk else 8);g=WALKM(q);P=dict(g,root=(-.55,-.0+.012*math.cos(q*12.57),0),rroot=(0,8,0),waist=(3,0,0),shR=(-4,0,10),elR=(-8,0,0));h=poser(P)(np.array([[-.36,-.02,.0]],float),'h_skinc')[0];o.append(sh(him(P)+[(trimesh.Trimesh(np.asarray(m.vertices)*np.array([1,1,1]),m.faces,process=False),*r) for m,*r in bag(h[0],h[1]-.40,h[2])],camera(76,10,150,(-.55,.0,0)),SUNP,dict(o=1.,mouth=.1,brow=.4),LT['morn']+((.4,.3,.3),)))
    T_(o,'walk.png');pickle.dump([kp(x,'im','m') for x in o],open(AA+'walk.pkl','wb'))
if 'nface' in W0:
    P=dict(nstand(0,0,0),rroot=(0,24,0),neck=(4,6,0));c=poser(P)(np.array([[0,.75,0.]]),'f_skin')[0];cam=camera(0,3,620,(c[0],c[1]-.03,0));o=[]
    for f in(dict(o=1.,gaze=.003,gy=.002),dict(o=.04),dict(o=1.,gaze=-.003,gy=-.002)):
        d=render(nur(P,1.,.36),cam,aon=AON,aol=.3,edge=.008,pls=[((-1.4,1.6,1.6),1.8,.25),((1.6,1.2,1.0),1.5,.2)]);paint(d,**dict(dict(mouth=0.,brow=-.1,bd=False),**f),who='dskin');im=lit(d,((.95,.66,.36),(.24,.28,.50),(.20,.62,.66)));o.append(dict(im=im,m=d['m']))
    T_(o,'nface.png');pickle.dump(o,open(AA+'nface.pkl','wb'))
# ---------------------------------------------------------------- glass man
if 'glass' in W0:
    w,h,ppm,cen=300,520,600,(0,.605,0);cam=camera(0,0,ppm,cen);d=render([(SKN,None,SKD,'x','s')],cam,aon=1);L=dict(w=w,h=h,ext=h/ppm,cen=cen,yaw=0,pitch=0);N_=d['N'];o=dict(rim=(np.clip(1-N_[...,2],0,1)**1.7*d['m']).astype(np.float32),m=d['m'],e=d['e'],sv=(N_@LK).astype(np.float32))
    LU=hx('2a0c20 4a1832 6e2a46 94435c b6626f d28486 e6a6a0 f4c6ba fce2d6 fff4ec ffffff');organ._C['airw']=[(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*.0012,m.faces,process=False)) for n,m in organ._load('lung') if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment',n)]
    a=4 if Qk else 14;o['lung']=sprite([('lung','(?i)segment',LU,'lung')],aon=a,**L);o['tree']=sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('airw','.','cart','cartilage')],aon=a,edge=.006,**L);o['lar']=sprite([('larynx','.','cart','cartilage')],aon=a,**L)
    v=np.concatenate([np.asarray(m.vertices) for _,m in organ._load('trachea')]);o['tr']=[(float((x-cen[0])*ppm+w/2),float(h/2-(y-cen[1])*ppm)) for x,y in((v[:,0].mean(),v[:,1].max()),(v[:,0].mean(),v[:,1].min()))];print(o['tr'])
    for k in('lung','tree','lar'):o[k]={i:o[k][i] for i in('im','m')}
    im=np.zeros((h,w,3),np.uint8);im[o['m']]=(20,60,60)
    for k in('lung','tree','lar'):im[o[k]['m']]=o[k]['im'][o[k]['m']]
    cv2.imwrite(TT+'glass.png',im[...,::-1]);pickle.dump(o,open(AA+'glass.pkl','wb'))
# ---------------------------------------------------------------- air sacs: a cut block of lung, looking into the little rooms
def vnn(P,f,seed):
    from geo import vn
    return vn(P,f,seed)
def worley(P,f,seed):
    q=P*f;i=np.floor(q).astype(int);R=np.random.default_rng(seed).random((16,16,16,3));D1=np.full(P.shape[:-1],9.);D2=D1.copy()
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):j=i+[a,b,c];p=j+R[j[...,0]%16,j[...,1]%16,j[...,2]%16];e=np.sqrt(((q-p)**2).sum(-1));n=np.minimum(D1,e);D2=np.where(e<D1,D1,np.minimum(D2,e));D1=n
    return D2-D1
SACP=hx('1c0814 3a1020 5e1c30 862e40 ac4850 cc6a66 e48e80 f4b29e fcd2be fff0e2 ffffff');CUT=hx('40081c 641028 8c1c34 b23044 d04a54 e87068 f69a88 fec4b0 ffe6d8 fff6f0 ffffff');CAPR=hx('4a0610 7a0e1a a81c26 d03234 ea5648 fa8468 ffb898')
def sacs(CS,th,ppm,cen,n,pitch=16,nt=60.,dep=.54):
    """rooms: cells of a packed foam with thin walls; the block is cut open at z=0"""
    CS=np.array(CS,np.float32);cam=camera(-6,pitch,ppm,cen);hw,hh=185/ppm,310/ppm;x=np.arange(cen[0]-hw,cen[0]+hw,n);y=np.arange(cen[1]-hh,cen[1]+hh,n);zz=np.arange(-dep-.02,.03,n);X=np.stack(np.meshgrid(x,y,zz,indexing='ij'),-1).astype(np.float32)
    def two(X):
        e1=np.full(X.shape[:-1],9.,np.float32);e2=e1.copy();i1=np.zeros(X.shape[:-1],np.int16)
        for i,(a,b,c,r) in enumerate(CS):e=np.sqrt((X[...,0]-a)**2+(X[...,1]-b)**2+(X[...,2]-c)**2)-r;k=e<e1;e2=np.where(k,e1,np.minimum(e2,e));i1[k]=i;e1=np.where(k,e,e1)
        return (e2-e1)/2,i1
    w,_=two(X);w=gaussian_filter(w,1.6*.0065/n)-th;s=np.maximum(np.maximum(w,X[...,2]),-(X[...,2]+dep));v,f,_,_=measure.marching_cubes(s,0.,spacing=(n,n,n));v+=np.array([x[0],y[0],zz[0]]);m=trimesh.Trimesh(v,f[:,::-1],process=False)
    if m.volume<0:m.invert()
    q=render([(m,v,SACP,'x','s')],cam,aon=5 if Qk else 24,aol=.22,edge=.03,line=(26,4,20));Xw=q['X'];cut=q['m']&(Xw[...,2]>-n*.9);b=np.tile(B8,(66,38))[:520,:300]
    lit_=.05+.44*np.clip(q['N']@LK,0,1)+.42*q['ac']-.34*np.clip(-Xw[...,2]/.40,0,1)+.05*vnn(Xw,nt,3)+.35*np.clip(q['N']@HH,0,1)**24;pq=lambda P,v_:P[np.clip(np.floor(np.clip(v_,0,.999)*len(P)+b*.8),0,len(P)-1).astype(int)];im=pq(SACP,lit_)
    wr=worley(Xw,nt*.16,3);cp=q['m']&~cut&(wr<.13);u=1-wr/.13;im[cp]=pq(CAPR,.06+.55*lit_+.38*np.sqrt(np.clip(u,0,1)))[cp];e=cp&(wr>.11);im[e]=(im[e]*.62).astype(np.uint8);im[q['e']]=(26,4,20);im[~q['m']]=(26,4,20)
    R=cam['R'];X2,Y2=np.meshgrid((np.arange(300)+.5-150)/ppm,-(np.arange(520)+.5-260)/ppm);O_=np.stack([X2,Y2,0*X2+3],-1)@R+np.array(cen);D_=np.array([0,0,-1.])@R;F_=O_+(-O_[...,2]/D_[2])[...,None]*D_
    tw_,ID=two(F_.astype(np.float32));mid=np.clip(1-tw_/th,0,1);im[cut]=pq(CUT,.80-.30*mid+.08*vnn(Xw,nt*1.2,5)+.10*(q['N']@LK))[cut];lum=cut&(mid>.42);im[lum]=pq(hx('3a0510 5c0a1a 801424 a42030 c03840'),.55+.10*vnn(Xw,nt*.8,2))[lum];k=cut&(np.abs(mid-.42)<.055);im[k]=(70,8,30)
    ID=np.where(cut,-1,ID).astype(np.int8);print('sac',time.time()-t0,flush=True)
    return dict(im=im.astype(np.uint8),id=ID,cut=cut,lum=lum,mid=mid.astype(np.float32),yb=Xw[...,1].astype(np.float32),zb=Xw[...,2].astype(np.float32),F=F_.astype(np.float32),CS=CS,c=proj(cam,np.stack([CS[:,0],CS[:,1],0*CS[:,0]],1))[:,:2],ppm=ppm,R=R,cen=cen)
def foam(s,seed,r0=.0):
    g=np.random.default_rng(seed);P=[]
    for z,o in((-.10,0.),(-.42,.5)):
        for j in range(-9,10):
            for i in range(-7,8):P.append(((i+o+.5*(j%2))*s+g.normal(0,s*.13),(j+o*.7)*s*.86+g.normal(0,s*.13),z*max(1,s/.30)+g.normal(0,.02),r0+g.uniform(-.02,.02)))
    P=[p for p in P if abs(p[0])<1.1 and abs(p[1])<1.7];return P
if 'sac' in W0:
    B_=[p for p in foam(.60,4) if not(p[2]>-.3*2 and math.hypot(p[0],p[1])<.42)]+[(0,.03,-.14,.10)];n=.015 if Qk else .0065
    o=dict(w=sacs(foam(.38,8),.014,232,(0,0,0),n),b=sacs(B_,.030,262,(0,0,0),n*1.3,14,nt=36.,dep=1.0));cv2.imwrite(TT+'sac.png',np.concatenate([o['w']['im'],o['b']['im']],1)[...,::-1]);pickle.dump(o,open(AA+'sac.pkl','wb'))
if 'case' in W0:
    P=[(BX(-2,2,-.40,-.36,-1.4,1.6),None,STE,'wall','tab'),(BX(-2,2,-.4,2,-1.4,-1.3),None,CONC*.6,'wall','bw')]
    fo=trimesh.boolean if 0 else None;W2,Hh,D2=.62,.26,.40;P.append((cat(BX(-W2,W2,-.36,-.34,-D2,D2),BX(-W2,-W2+.03,-.36,-.36+Hh,-D2,D2),BX(W2-.03,W2,-.36,-.36+Hh,-D2,D2),BX(-W2,W2,-.36,-.36+Hh,D2-.03,D2),BX(-W2,W2,-.36,-.36+Hh,-D2,-D2+.03)),None,PVC,'x','box'))
    n=190;x=np.linspace(-W2+.03,W2-.03,n);z=np.linspace(-D2+.03,D2-.03,n);X,Z=np.meshgrid(x,z,indexing='ij');q=lambda a,b_:np.hypot(np.maximum(np.abs(X)-a,0),np.maximum(np.abs(Z)-b_,0));bd=np.minimum(np.hypot(np.maximum(np.abs(X+.05)-.22,0),np.maximum(np.abs(Z)-.09,0))-.05,np.maximum(np.abs(X-.28)-.10,np.abs(Z)-.055));Y=-.36+Hh-.035-.15*ss_(-bd,-.006,.010)
    V=np.stack([X,Y,Z],-1).reshape(-1,3);F=[]
    for i in range(n-1):
        for j in range(n-1):a=i*n+j;F+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
    P.append((trimesh.Trimesh(V,np.array(F),process=False),None,hx('0c1030 161c4a 222a66 303c84 4252a2 5a6cbc 788ad0 9aaae0 bccaf0 dce6fa ffffff'),'cloth','foam'))
    ld=[rbox(-W2,W2,0,.74,-.03,0,.012,3)];R=rot(-14,0,0);P.append((trimesh.Trimesh(np.asarray(ld[0].vertices)@R.T+np.array([0,-.36+Hh,-D2]),ld[0].faces,process=False),None,PVC,'gloss','lid'))
    cam=camera(-12,30,222,(0,.10,0));o=sh(P,cam,[((-1.2,2.0,1.4),2.0,.2),((1.4,1.2,1.2),1.4,.3)],W_=((.92,.86,.76),(.36,.40,.56),(.25,.45,.55)));o['lid']=proj(cam,np.array([(a,b,.012) for a,b in((-W2+.05,.68),(W2-.05,.68),(W2-.05,.12),(-W2+.05,.12))])@R.T+np.array([0,-.36+Hh,-D2]))[:,:2];T_([o],'case.png');pickle.dump(dict(im=o['im'],lid=o['lid']),open(AA+'case.pkl','wb'))
