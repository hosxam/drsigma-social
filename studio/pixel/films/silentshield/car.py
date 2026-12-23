"""the car at dusk: rear bench, child seat with harness, the girl, her father at the wheel; everything ray traced from posed meshes"""
from ik import *
AMBC=(.92,.84,.90)
Q.update(seat=hx('0c0a1c 18142e 262044 362e5c 484076 5c5490 746eaa 9290c2 b4b4d8 d6d8ec f4f6fc'),pad=hx('04242a 083a40 0e545a 187276 2a9290 48aea6 72c6ba 9edace c6ece0 e6f8f2 ffffff'),grey=hx('100e18 1c1a26 2a2836 3a3848 4c4a5c 605e72 78768a 9492a4 b2b0c0 d0d0da eeeef4'),strap=hx('0a0a12 16161f 24242f 343441 464655 5c5c6c 767688 9494a6 b6b6c4 d6d6e0 f4f4f8'),
 dash=hx('0a0812 14101e 201a2e 2e2640 3e3454 50446a 665882 80729c 9e92b6 c0b6d0 e2dcea'),dress=hx('4a1204 7a240a aa3c12 d25c1e ee8234 faa654 fcc47c fcdca4 fdeccc fff8ea ffffff'),legg=hx('2a0a2a 481648 6a2868 8c3e88 aa5aa4 c47cbc d8a0d0 e8c2e0 f4deee fcf2fa ffffff'),
 car=hx('04202a 08323e 0c4854 14626c 208086 38a09e 60bcb4 90d4c8 bee8dc e2f6ee ffffff'),dadsh=hx('0a1830 122646 1c3860 2a4e7c 3c6898 5484b0 74a2c6 9abeda c0d8ea e2eef6 ffffff'))
GR0=np.array([0,0,0.])
SITC=dict(rroot=(0,0,0),root=(0,0,0),hipL=(-74,0,-9),hipR=(-74,0,9),knL=(58,0,0),knR=(58,0,0),anL=(8,0,0),anR=(8,0,0),waist=(-8,0,0),neck=(6,0,0),shL=(-14,0,-10),shR=(-14,0,10),elL=(-62,-30,0),elR=(-62,30,0),twL=60,twR=-60)
def tilt(m,a,o=(0,-.05,-.12)):R=rot(a,0,0);o=np.array(o);return trimesh.Trimesh((np.asarray(m.vertices)-o)@R.T+o,m.faces,process=False)
def cseat():
    R=-9;s=[tilt(rbox(-.205,.205,-.10,.56,-.235,-.125,.05,4),R),rbox(-.20,.20,-.17,-.055,-.16,.165,.05,4)]
    s+=[tilt(rbox(x*.225-.035,x*.225+.035,-.12,.17,-.19,.17,.034,4),R*.3) for x in(-1,1)]+[tilt(rbox(x*.225-.03,x*.225+.03,.17,.36,-.20,-.01,.03,4),R) for x in(-1,1)]+[tilt(rbox(x*.225-.036,x*.225+.036,.34,.60,-.20,.02,.035,4),R) for x in(-1,1)]
    p=[tilt(rbox(-.175,.175,-.05,.33,-.15,-.095,.027,4),R),tilt(rbox(-.18,.18,.33,.585,-.155,-.105,.025,4),R),rbox(-.165,.165,-.09,-.035,-.10,.16,.025,4)]
    return [(cat(*s),None,Q['grey'],'cloth','shell'),(cat(*p),None,Q['pad'],'cloth','pad')]
def harness(P):
    """two straps lying on the chest, a buckle on the tummy, a lap strap each side"""
    P1=ks(P);sh=pose('h_shirt',P1,Q['dress'],'cloth')[0];sh=trimesh.Trimesh(sh.vertices,sh.faces[~isarm(RAW['h_shirt'].triangles_center)],process=False);tr=pose('h_trou',P1,Q['dress'],'cloth')[0];m=cat(sh,tr);I=RayMeshIntersector(m)
    def front(x,y):
        o=np.array([[x,y,1.]]);t=I.intersects_first(o,np.array([[0,0,-1.]]))[0]
        if t<0:return None
        a,b,c=m.vertices[m.faces[t]];n=np.cross(b-a,c-a);return 1.-(((o[0]-a)@n)/(n[2]+1e-9)) if abs(n[2])>1e-9 else None
    def ribbon(A,w=.016,off=.011):
        A=np.array(A,float);u=np.linspace(0,1,30);xs=np.interp(u,np.linspace(0,1,len(A)),A[:,0]);ys=np.interp(u,np.linspace(0,1,len(A)),A[:,1]);z=[]
        for x,y in zip(xs,ys):q=front(x,y);z.append(np.nan if q is None else q)
        z=np.array(z);ok=~np.isnan(z);z=np.interp(u,u[ok],z[ok]);z=gaussian_filter(np.maximum(z,gaussian_filter(z,1.5)),1.)+off;d=np.gradient(np.stack([xs,ys],1),axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);nx,ny=-d[:,1],d[:,0]
        V=[];F=[]
        for i in range(30):V+=[(xs[i]-nx[i]*w,ys[i]-ny[i]*w,z[i]),(xs[i]+nx[i]*w,ys[i]+ny[i]*w,z[i]),(xs[i]-nx[i]*w,ys[i]-ny[i]*w,z[i]-.012),(xs[i]+nx[i]*w,ys[i]+ny[i]*w,z[i]-.012)]
        for i in range(29):a=i*4;b=a+4;F+=[(a,a+1,b),(a+1,b+1,b),(a,b,a+2),(b,b+2,a+2),(a+1,a+3,b+1),(a+3,b+3,b+1)]
        return trimesh.Trimesh(np.array(V),np.array(F),process=False)
    by=.085;S=[ribbon([(s*.062,.325),(s*.060,.23),(s*.034,.13),(s*.012,by)]) for s in(1,-1)]+[ribbon([(s*.115,.035),(s*.07,.055),(s*.012,by)],.013) for s in(1,-1)]
    z=front(0,by)+.012;b=rbox(-.026,.026,by-.03,by+.026,z-.012,z+.012,.008,3);r=rbox(-.013,.013,by-.018,by+.008,z+.006,z+.018,.005,3)
    return [(cat(*S),None,Q['strap'],'cloth','strap'),(b,None,Q['grey'],'gloss','buckle'),(r,None,Q['coral'],'gloss','button')]
def rear():
    """back bench, doors with window holes, rear shelf, roof"""
    X=.80;P=[(cat(rbox(-X,X,-.50,-.17,-.26,.17,.06,5),rbox(-X,-.27,-.22,.42,-.44,-.24,.07,5),rbox(.27,X,-.22,.42,-.44,-.24,.07,5),rbox(-.27,.27,-.22,.42,-.46,-.26,.05,4),*[rbox(s*.52-.12,s*.52+.12,.44,.62,-.42,-.31,.05,4) for s in(-1,1)]),None,Q['seat'],'cloth','bench')]
    y0,y1=.30,.86
    d=[]
    for s in(-1,1):
        a,b=sorted((s*X,s*(X+.10)));d+=[BX(a,b,-.6,y0,-.7,1.3),BX(a,b,y1,1.1,-.7,1.3),BX(a,b,y0,y1,-.7,-.42),BX(a,b,y0,y1,.42,.52)]
    P.append((cat(*d),None,Q['dash'],'wall','door'));P.append((cat(*[rbox(*sorted((s*(X-.05),s*(X+.01))),.02,.09,-.25,.35,.02,3) for s in(-1,1)]),None,Q['seat'],'cloth','arm'))
    P.append((cat(BX(-X,X,.36,.42,-.80,-.42),BX(-X,X,.86,1.1,-.82,-.76),BX(-X,-X+.08,.4,.9,-.82,-.76),BX(X-.08,X,.4,.9,-.82,-.76)),None,Q['dash'],'wall','shelf'));P.append((BX(-X-.1,X+.1,1.02,1.1,-.82,1.3),None,Q['dash'],'wall','roof'));P.append((BX(-X,X,-.62,-.55,-.4,1.3),None,Q['dash'],'x','floor'))
    return P
def kidc(P,**f):
    o=[pose('k_body',ks(P),SKC,'skin','skin'),pose('h_boot',ks(P),Q['white'],'x'),pose('h_shirt',ks(P),Q['dress'],'cloth'),pose('h_trou',ks(P),Q['legg'],'cloth')];return o+khead(P,tie=Q['pad'],**{k:v for k,v in f.items() if k in('cry','lid','jaw','smile')})
TTH=hx('8a7a80 c8bcb8 f0e8e0 ffffff');TNC=hx('7c2036 b04456 d86a76 f49a9c')
def mth(d):
    I=d['ins'].copy()
    if I.sum()<6:return d
    q=cv2.connectedComponentsWithStats(cv2.morphologyEx(I.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))));j=1+np.argmax(q[2][1:,4]);ys,xs=np.nonzero(q[1]==j);im=d['im'];x0,x1=xs.min()-.5,xs.max()+.5;y0,y1=ys.min()-.5,ys.max()+.5;cx=(x0+x1)/2;w=max(1.5,(x1-x0)/2);h=max(3.,y1-y0)
    sl=np.polyfit(xs,ys,1)[0]*.6 if len(xs)>30 else 0;Y,X=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(float);u=(X-cx)/w;Yr=Y-sl*(X-cx);uu=np.clip(np.abs(u),0,1);g=lambda e:(lambda a:(np.abs(X-cx)<w+e)&(Yr>y0-e+.20*h*a**2-.06*h)&(Yr<y0+e+h*(.16+.88*np.sqrt(np.clip(1-a**2.4,0,1)))))(np.clip(np.abs(X-cx)/(w+e),0,1))
    M=g(0.);r=max(1.,h*.13);L=g(r)&~M;im[L&(Yr<y0+h*.35)]=(168,82,74);im[L&(Yr>=y0+h*.35)]=(206,112,98)
    if r>1.5:im[L&(Yr>y0+h+r*.2)&(np.abs(u+.1)<.4)]=(238,160,140)
    im[M]=(52,8,20);T=Yr-(y0+.20*h*uu**2-.06*h);k=M&(np.hypot(u/.74,(Yr-y0-h*1.02)/(h*.46))<1);v=np.clip(.80-.4*np.abs(u+.1)-.7*np.clip((Yr-y0-h*.6)/h,0,1),0,.99);im[k]=TNC[(v*4).astype(int)][k]
    if h>10:im[k&(np.abs(u)<.04)&(Yr>y0+h*.72)]=(150,50,66)
    k=M&(T<max(1.6,h*.27))&(np.abs(u)<.88);im[k]=TTH[np.clip(3.7-1.6*np.abs(u),0,3).astype(int)][k]
    if w>14:s=np.arcsin(np.clip(u,-1,1))/.36;im[k&(np.abs(s-np.round(s))<.05)]=(166,136,138)
    e=g(r+.8)&~g(r) if h<8 else g(.5)&~M;im[e]=(96,32,36) if h>=8 else im[e];d['im']=im;return d
def lids(d,P,cam,up=1):
    im=d['im']
    for s in(-1,1):
        u=np.linspace(-1,1,21);q=proj(cam,toworld(P,np.stack([s*.345+u*.175,7.215+(-.075*u*u*up+.03*up),np.full(21,1.46)-.12*(s*u>0)*u*u],1)));p=[np.round(q[:,:2]).astype(np.int32)];cv2.polylines(im,p,False,(44,14,16),2 if cam['ppm']>600 else 1)
        if cam['ppm']>600:
            for i in((0,-3,-2),(20,3,-2)):a=tuple(int(v) for v in p[0][i[0]]);cv2.line(im,a,(a[0]+i[1],a[1]-i[2]),(44,14,16),1)
def go(parts,cam,f=None,P=None,amb=AMBC,dad=False,edge=None,aon=18):
    d=render(parts,cam,edge=edge or(.02 if cam['ppm']<500 else .008),aon=aon,aol=.25)
    if dad:d=beard(faceit(d,gaze=.002))
    if f is not None:
        d=paintk(d,**{k:v for k,v in f.items() if k not in('smile','up')})
        if cam['ppm']>300 and f.get('jaw',0)>.12:d=mth(d)
    if f is not None and P is not None and f.get('lid',0)>.8:lids(d,P,cam,f.get('up',1))
    return dict(im=light(d,amb=amb,lit=np.zeros_like(d['m'])),m=d['m'],z=d['z'].astype(np.float32),pid=d['pid'],names=d['names'],X=d['X'].astype(np.float32),A=d['A'].astype(np.float32))
CW=camera(-20,9,410,(-.045,.17,0))
def CFc(P):return camera(-14,4,1000,tuple(toworld(P,np.array([[0,7.05,.6]]))[0]+np.array([0,-.015,0])))
J8=(.20,.75,.45,.85,.25,.65,.40,.80)
def SING(i,n=8):
    a=2*np.pi*i/n;b=math.sin(a);c=math.cos(a);return dict(SITC,neck=(4-5*abs(b),10*c,9*b),waist=(-8+2*c,0,3*b),knL=(26+22*b,0,0),knR=(26-22*b,0,0),shL=(-20-8*b,0,-15),shR=(-20+8*b,0,15),elL=(-70-14*b,-20,0),elR=(-70+14*b,20,0)),dict(lid=-.3 if i!=5 else .9,jaw=J8[i],smile=.55,gaze=(.06*c,.05),red=.45)
def liverm(P):
    o=[]
    for n,m in O._load('liver'):
        if re.search('capsule|round|falci|caudate|porta|venosum',n):o.append(trimesh.Trimesh(np.asarray(m.vertices,float),m.faces,process=False))
    m=cat(*o);v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(ks(P))(v,'h_hair'),m.faces,process=False),v,P_['liver'],'gloss','liver')
def liverm_(P):
    """liver follows the trunk only (waist bend), never the neck"""
    m=liverm(dict(P,neck=(0,0,0)));return m
FX,FZ=.37,.86
def front():
    X=.80;P=[(cat(rbox(-.64,-.14,-.40,.56,.50,.66,.07,5),rbox(-.52,-.26,.60,.84,.50,.62,.05,4),rbox(.10,.64,-.40,.56,.50,.66,.07,5),rbox(.24,.50,.60,.84,.50,.62,.05,4)),None,Q['seat'],'cloth','fseat')]
    P.append((rbox(-.9,.9,-.55,.02,1.29,1.7,.07,5),None,Q['dash'],'wall','dash'))
    th=np.linspace(0,2*np.pi,60,endpoint=False);R=rot(-24,0,0);c=np.array([FX,.19,1.25]);T=[]
    a=np.stack([.185*np.cos(th),.185*np.sin(th),0*th],1);T+=[cyl(p,q,.0155,10) for p,q in zip(a,np.roll(a,-1,0))]+[ball((0,0,.0),(.055,.050,.03)),cyl((-.18,0,0),(.18,0,0),.016),cyl((0,0,0),(0,-.18,0),.016)]
    m=cat(*T);P.append((trimesh.Trimesh(np.asarray(m.vertices)@R.T+c,m.faces,process=False),None,Q['strap'],'gloss','wheel'));P.append((cyl(c+[0,-.02,-.02],c+[0,-.30,.25],.03),None,Q['strap'],'x','col'))
    P.append((cat(rbox(-.14,.12,1.0,1.075,1.3,1.33,.02,3),cyl((0,1.07,1.31),(0,1.2,1.31),.01)),None,Q['strap'],'gloss','mirror'));return P
def wheelpt(a):R=rot(-24,0,0);return np.array([.185*math.cos(a),.185*math.sin(a),-.01])@R.T+np.array([FX,.19,1.25])
DP=dict(rroot=(0,0,0),root=(FX,.0,FZ),hipL=(-82,0,-8),hipR=(-82,0,8),knL=(60,0,0),knR=(60,0,0),waist=(-6,0,0),neck=(6,0,0),sc=.95,sx=.93)
def dadp(da=0.):
    P=dict(DP)
    for s,a in((1,math.radians(25)+da),(-1,math.radians(155)+da)):P=solve(P,s,wheelpt(a),False,(-52,2,-34,-14))
    P.update(twL=40,twR=-40);return P
def belt():
    A=np.array([(FX+.15,.56,FZ+.02),(FX+.09,.42,FZ+.16),(FX-.02,.24,FZ+.175),(FX-.13,.04,FZ+.16)]);return None
FW=camera(0,7,325,(.12,.40,0));GF=np.array([-.06,.05,0.])
sh_=lambda ps:[(trimesh.Trimesh(np.asarray(m.vertices)+GF,m.faces,process=False),)+tuple(r) for m,*r in ps]
def cabin(i,dad):
    P,f=SING(i);k=dict(P,root=tuple(GF));return kidc(k,**f)+sh_(harness(P)+cseat())+rear()+front()+man(dad,'dadsh','jean'),f
OUTL=None
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,flush=True)
def crop_(q,kid):
    """keep only the moving pixels plus z"""
    m=kid;ys,xs=np.nonzero(m);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(im=q['im'][a:b,c:e],m=m[a:b,c:e],o=(c,a))
def bake():
    N=8;o=dict(W=[],F=[]);bgW=go(cseat()+rear(),CW,None);bgF=go(cseat()+rear(),CFc(SITC),None);o['Wbg']=dict(im=bgW['im'],win=~bgW['m']);o['Fbg']=dict(im=bgF['im'],win=~bgF['m']);o['liv']=[]
    st=[(SING(i)) for i in range(N)]+[(dict(SITC),dict(lid=l,jaw=0.,smile=sm,gaze=(0,.03),red=.45)) for l,sm in((-.33,.75),(1.,.75))]
    for i,(P,f) in enumerate(st):
        for K_,cam in(('W',CW),('F',CFc(SITC))):
            q=go(kidc(P,**f)+harness(P)+cseat()+rear(),cam,f,P);n=q['names'];bg=('shell','pad','bench','door','arm','shelf','roof','floor');kid=q['m']&~np.isin(np.array(n+[''])[q['pid']],bg)
            kid|=(np.abs(q['im'].astype(int)-o[K_+'bg']['im']).sum(-1)>40)&(cv2.dilate(kid.astype(np.uint8),np.ones((15,15)))>0)&q['m'];o[K_].append(crop_(q,kid))
        l=render([liverm_(P)],CW);ys,xs=np.nonzero(l['m']);o['liv'].append((float(xs.mean()),float(ys.mean()),float(np.ptp(xs)),l['m']))
        print(i,flush=True)
    dump('car',o)
def cab():
    o=[];D=[dadp(a) for a in(0.,.10)]
    for i in range(8):
        ps,f=cabin(i,dict(D[0] if i%8<4 else D[1],neck=(6,-3+3*math.sin(i*.785),0)));q=go(ps,FW,f,dict(SING(i)[0],root=tuple(GF)),dad=True,aon=14);o.append(q['im']);print('c',i,flush=True)
        if i==0:win=~q['m']
    dump('cab',dict(im=o,win=win))
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'));c=L('car')
    def cp(b,q):im=b['im'].copy();x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return im
    o=[cp(c['Wbg'],c['W'][i]) for i in(0,2,4,8)]+[cp(c['Fbg'],c['F'][i]) for i in(0,2,3,4,8,9)]
    try:o+=[L('cab')['im'][i] for i in(0,5)]
    except Exception as e:print(e)
    while len(o)%6:o.append(o[0]*0)
    cv2.imwrite('/home/claude/px/vid/silentshield/ref/car.png',np.concatenate([np.concatenate(o[i:i+6],1) for i in range(0,len(o),6)])[...,::-1])
