"""places and people: the cage pitch at sunset, his bed, his kitchen, the clinic, the glass man, dial and gauge"""
from anat import *
sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from facem import Man
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
HEAD,HEADC,RUN,HALF,TABLE,MAN2,DOC,BUST=[pk(n) for n in('head','headc','run','half','table','man2','doc','bust')];
for _d in DOC:
    _n=_d['names'];_k=np.isin(np.array(_n+[''])[_d['pid']],['h_under','h_long'])&(np.abs(X_-_d['pts']['chest'][0])>34)&(Y_>200)&(Y_<330);_d['im'][_k]=(92,96,122)
SHOE,KID=pk('shoe'),pk('kidney');TUN=pickle.load(open('/home/claude/px/vid/pe/a/tun.pkl','rb'))['im']
SLEEP,FACE,EYE=[Man(d) for d in BUST]
TLG=np.maximum(TL,.09);WH=(246,241,226);CYN=(50,150,220)
import inspect,facem as _fm
_g=dict(vars(_fm));exec(inspect.getsource(_fm.Man).replace('*2.1-(Y-yb)*(1.5-2*u)','*6.1+1.7*np.sin(X*.8)+1.3*np.sin(X*2.3+Y)-(Y-yb)*(5.2-6*u)'),_g);MANF=_g['Man']
EYE=MANF(BUST[2])
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def paste(im,a,m,x,y,sc=1.,**k):
    """sprite with its centre at x,y plus a dark halo and soft shadow"""
    return put(im,a,m,x,y,sc,**k)
# ------------------------------------------------ ball
def _ball():
    sys.path.insert(0,'/home/claude/px/mesh');cw=os.getcwd()
    import organ as O,trimesh
    O._C['ball']=[('ball',trimesh.creation.icosphere(subdivisions=5))];ph=(1+5**.5)/2;V=np.array([(0,a,b*ph) for a in(-1,1) for b in(-1,1)]+[(a,b*ph,0) for a in(-1,1) for b in(-1,1)]+[(b*ph,0,a) for a in(-1,1) for b in(-1,1)],float);V/=np.linalg.norm(V[0]);o=[]
    C_=[]                                                   # seam directions: hexagon centres
    for i in range(12):
        for j in range(i):
            for k in range(j):
                if V[i]@V[j]>.4 and V[j]@V[k]>.4 and V[i]@V[k]>.4:c=V[i]+V[j]+V[k];C_.append(c/np.linalg.norm(c))
    C_=np.array(C_)
    for i in range(12):
        d=O.sprite([('ball','.',hx('3a3a4c 5a5a6c 7c7c8c 9e9eaa bcbcc6 d6d4d8 eae8e6 f8f6f0 ffffff ffffff ffffff'),'smooth')],w=76,h=76,ext=2.3,cen=(0,0,0),yaw=0,pitch=0,aon=8,aol=.3,edge=.05);P=d['P'];P=P/(np.linalg.norm(P,axis=-1,keepdims=True)+1e-9);a=i*2*math.pi/12;R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])@np.array([[1,0,0],[0,.8,-.6],[0,.6,.8]]);q=P@R;p=(q@V.T).max(-1)
        h=np.sort(q@C_.T,-1);seam=(h[...,-1]-h[...,-2]<.022)&(p<.93);im=d['im'];k=d['m']&(p>.932);im[k]=(im[k]*np.array([.20,.24,.42])).astype(np.uint8);k=d['m']&(np.abs(p-.932)<.008)|d['m']&seam;im[k]=(im[k]*.35).astype(np.uint8);o.append((im,d['m']))
    os.chdir(cw);return o
BALL=cache('ball.pkl',_ball)
def ball(im,x,y,sc,rot):a,m=BALL[int(rot*12)%12];return put(im,a,m,x,y,sc)
# ------------------------------------------------ cage pitch at sunset
def _court():
    im=np.zeros((H,W,3),np.uint8);HZ=356;v=np.clip(1-(Y/HZ),0,1);r=np.random.default_rng(3)
    pt(im,Y<HZ+2,'fff0b0 ffd070 ffa050 f87050 d44a62 a03470 6a2a72 3e2262 241a4a',np.clip(.04+.92*v**.85+.05*n20*(.4+v)+.025*noise(H,W,9,6,4.),0,.99),1.)
    for i in range(9):                                      # long thin clouds
        y,x,w=r.uniform(70,290),r.uniform(0,300),r.uniform(50,130);k=(np.abs(Y-y-4*np.sin(X/23+i))<(5*np.clip(1-np.abs(X-x)/w,0,1)))&(TL<.8);im[k]=np.clip(im[k]*.6+np.array([255,150,120])*.42,0,255)
    d=np.hypot(X-214,Y-300);k=(d<74)&(TL<.85*(1-d/74));im[k]=np.clip(im[k]*.4+np.array([255,236,160])*.62,0,255);im[d<21]=(255,246,206)
    I,d=ID_(im)
    x=-10
    while x<310:                                           # flat roofed houses, a minaret, palms
        w=int(r.integers(22,46));h=int(r.integers(30,86));c=(74,34,86) if r.random()<.5 else (92,42,92);d.rectangle((x,HZ-h,x+w,HZ),fill=c);d.line((x,HZ-h,x+w,HZ-h),fill=(236,120,110))
        for a in range(x+5,x+w-5,9):
            for b in range(HZ-h+8,HZ-8,13):d.rectangle((a,b,a+3,b+5),fill=(255,206,110) if r.random()<.45 else (56,24,72))
        x+=w+int(r.integers(0,6))
    d.rectangle((66,212,74,HZ),fill=(84,38,90));d.rectangle((62,236,78,241),fill=(84,38,90));d.polygon([(64,212),(76,212),(70,190)],fill=(84,38,90));d.line((66,212,66,HZ),fill=(236,120,110))
    for px,py in((128,232),(286,208)):
        P=np.array(bez([(px+6,HZ),(px-3,(HZ+py)/2),(px,py)],12)).astype(int);d.line([tuple(q) for q in P],fill=(50,22,60),width=4)
        for a in np.linspace(-3.5,.4,9):Q=[(px,py),(px+20*math.cos(a),py+16*math.sin(a)-4),(px+36*math.cos(a),py+22*math.sin(a)+9)];d.line([tuple(q) for q in np.array(bez(Q,8)).astype(int)],fill=(50,22,60),width=3)
    for px in(20,):                                        # floodlight
        d.rectangle((px-2,96,px+2,HZ),fill=(40,20,54));d.rectangle((px-18,82,px+18,98),fill=(40,20,54))
        for a in range(3):d.ellipse((px-15+a*11,84,px-7+a*11,92),fill=(255,250,220))
    im=np.array(I);dd=np.hypot(X-20,(Y-88)*1.2);k=(dd<60)&(TL<.5*(1-dd/60))&(dd>8);im[k]=np.clip(im[k]*.6+np.array([255,240,190])*.4,0,255)
    f=im.copy();k=(((X+Y)%17<1.1)|((X-Y)%17<1.1))&(Y>120)&(Y<HZ);f[k]=(f[k]*.42+np.array([30,20,50])*.4).astype(np.uint8)       # chain-link fence
    for a in range(6,300,72):f[122:HZ,a:a+4]=(60,34,74);f[122:HZ,a]=(236,150,130)
    f[118:123]=(60,34,74);f[118]=(236,150,130);k=(Y>HZ-24)&(Y<=HZ);pt(f,k,'0e2434 14384a 1c5262 2a7480',.5+.1*n2-.012*(Y-HZ+24));f[HZ-25:HZ-23]=(12,10,26);return f
COURT=cache('court.pkl',_court);HZ=356
GTX=noise(256,1024,1.2,5)*.5+noise(256,1024,5,6)*.5
def pitch(s=0.,bg=0.):
    im=np.roll(COURT,-int(bg),1);DP=(np.arange(HZ,H)-HZ)/(H-HZ);z=.42+.85*DP;xw=(np.arange(W)[None]-150)/z[:,None]+s;tx=GTX[np.minimum(255,(DP*220/(.3+DP)).astype(int))[:,None],(xw*.9).astype(int)%1024]
    v=.50+.10*tx-.10*DP[:,None]+.18*np.exp(-((X[HZ:]-200)/90)**2);g=ramp(np.clip(v,0,.99),hx('3a0f22 641c2c 923034 bc4a3a dc6c44 f49658 ffc488'),.85);row=np.arange(H-HZ);l=np.abs(row-22)<1.8;g[l]=(250,234,214);k=np.abs((xw+60*DP[:,None])%520-260)<4;g[k]=np.where((TL[HZ:][k]<.9)[:,None],np.uint8([250,234,214]),g[k]);im[HZ:]=g;im[HZ:HZ+3]=(24,10,30);return im
def shadow(im,x,y,rx,ry,k=.5):q=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(TL<.85);im[q]=(im[q]*k).astype(np.uint8)
# ------------------------------------------------ glass body + arteries
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
def glassim(d,dim=.72):
    a=d['im'];g=(a.astype(float)@np.array([.3,.59,.11]))/255.;h,w=g.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];z=GHP[np.clip(np.floor(np.clip(g*dim,0,.99)*8+b*.8-.4),0,7).astype(int)].astype(np.uint8).copy();m=d['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);z[e]=(150,240,255);return z
APAL='3a0610 7a0e1c b81c28 e84036 ff8060 ffc8a0'
def vline(im,P,r0,r1,hot=1.):
    P=np.asarray(P,float);n=len(P)
    for dr,c in((1.6,(16,3,14)),(0,(150,18,34)),(-1.,(226,52,46))):
        for i in range(n-1):
            r=lp(r0,r1,i/(n-1))+dr
            if r>.3:cv2.line(im,tuple(np.round(P[i]).astype(int).tolist()),tuple(np.round(P[i+1]).astype(int).tolist()),c,max(1,int(round(2*r))))
    if r0>2:cv2.polylines(im,[np.round(P-[r0*.35,r0*.35]).astype(np.int32)],False,(255,168,132),1)
S0=HALF[0]['view']['s'];mp=lambda x,y:(150+S0*x,260-S0*(y-.40))
def _tree():
    p=HALF[0]['pts'];r=np.random.default_rng(5);T=[];b=lambda *q:np.array(bez([mp(*a) if len(a)==2 and abs(a[0])<2 else a for a in q],20));q=lambda n:p[n]
    T.append((b((.012,.50),(.010,.56),(.030,.600),(.040,.565),(.022,.50),(.014,.38),(.010,.25),(.008,.125)),7.5,5.2))
    for s,L in((1,'L'),(-1,'R')):
        T.append((b((.028,.585) if s>0 else (.006,.580),(s*.030,.63),(s*.034,.70),(s*.040,.77)),3.2,2.2));T.append((b((s*.040,.77),(s*.055,.82),(s*.040,.87),(s*.015,.89)),1.7,.8));T.append((b((s*.040,.77),(s*.020,.79),(s*.028,.81)),1.4,.8))
        T.append((b((.030,.580) if s>0 else (.004,.575),(s*.08,.592),(s*.14,.575),q('sh'+L),q('cuf'+L),q('el'+L)),4.4,3.0));e=q('el'+L);w=q('wr'+L);T.append((np.array(bez([e,(lp(e[0],w[0],.4)+s*7,lp(e[1],w[1],.4)),(w[0]+s*4,w[1])],12)),2.2,1.3));T.append((np.array(bez([e,(lp(e[0],w[0],.5)-s*5,lp(e[1],w[1],.5)),(w[0]-s*5,w[1])],12)),2.2,1.3))
        T.append((b((.009,.215),(s*.030,.212),(s*.050,.198)),3.0,2.2));T.append((b((.008,.125),(s*.030,.08),(s*.062,.02),(s*.095,-.08),(s*.10,-.22)),4.6,3.6))
    base=list(T)
    for P,r0,r1 in base:                                   # twigs
        n=len(P)
        for i in range(2,n-1,3):
            if r0<1.6:continue
            for s in(-1,1):
                if r.random()<.25:continue
                dv=P[min(n-1,i+1)]-P[i-1];a=math.atan2(dv[1],dv[0])+s*r.uniform(.6,1.2);L=r.uniform(14,34);Q=np.array(bez([P[i],P[i]+L*.5*np.array([math.cos(a),math.sin(a)]),P[i]+L*np.array([math.cos(a+s*.5),math.sin(a+s*.5)])],8));T.append((Q,1.0,.5))
    return T
TREE=_tree()
_bf=asset('brain_front')
def beanpix(im,x,y,s,flip,dead=0.):
    u=(X-x)*flip/s;v=(Y-y)/s;d=np.hypot(u/11.,v/21.);nt=np.hypot((u+11)/6.,v/8.);k=(d<1)&(nt>1);e=(d<1.14)&(nt>.80)&~k;im[e]=(16,4,18);a=ramp(np.clip(.60-.30*(-u*flip*-.0+ (X-x)/s*.5+(Y-y)/s*.45)/15+.05*n2,0,.99),hx('3a0c1c 6a1a2c 98303a c4524c e8826c ffbe9c'),.8);im[k]=a[k]
_gc={}
def glassman(t,cells_=True,organs=1.,face=True,crack=0.,sweep=None,lit=None):
    """front view on canvas coordinates of the 300x520 sprite; face stays real when face=True"""
    i=int(t*3)%4;d=HALF[i];im=NIGHT.copy();z=_gc.setdefault(i,glassim(d));m=d['m'];im[m]=z[m]
    B=.5+.5*math.sin(t*7.2)
    if organs>0:
        put(im,_bf['im'],_bf['m'],*mp(0,.838),S0/_bf['view']['s'],al=.75*organs) if not face else None
        for s in(-1,1):beanpix(im,*mp(s*.062,.198 if s>0 else .185),.92,-s)
    J_=im.copy()
    for P,r0,r1 in TREE:
        if r0>1.5:vline(J_,P,r0,r1)
        else:cv2.polylines(J_,[np.round(P).astype(np.int32)],False,(206,44,46),1)
    mi=cv2.erode(m.astype(np.uint8),np.ones((5,5)))>0;im[mi]=J_[mi]
    if organs>0:A_,m_=HB[int(((t*1.2)%1)*24)];x,y=mp(.012,.4877);put(im,A_,m_,x,y,.2525)
    if cells_:
        for j,(P,r0,r1) in enumerate(TREE):
            if r0<1.5:continue
            for q in range(3):x,y=P[int(((t*1.5+q/3+j*.17)%1)*(len(P)-1))];cv2.circle(im,(int(x),int(y)),2 if r0>2.5 else 1,(255,226,190),-1)
    if crack>0:
        for j in(0,3,4,9,10,15,1,7):
            P=TREE[j%len(TREE)][0];i0=int(len(P)*.35);seg=P[i0:i0+max(3,int(9*crack))];r=np.random.default_rng(j);Q=(seg+r.uniform(-4.5,4.5,seg.shape)).round().astype(np.int32);cv2.polylines(im,[Q],False,(30,4,10),4);cv2.polylines(im,[Q],False,(255,240,170),2)
            if len(Q)>4:
                e=Q[len(Q)//2];cv2.line(im,tuple(map(int,e)),(int(e[0]+r.integers(-10,10)),int(e[1]+r.integers(4,12))),(255,240,170),1)
    if face:k=m&(Y<mp(0,.665)[1]+6*np.sin(X/9));im[k]=d['im'][k]
    if sweep is not None:q=m&(Y<sweep);o=pitch(0);o[m]=d['im'][m];ab=Y<sweep;im2=o;im2[~ab]=im[~ab] if 0 else im2[~ab];im=np.where(((Y>sweep))[...,None],im,o).astype(np.uint8);im[(np.abs(Y-sweep)<1.5)&(TL<.8)]=(220,255,255)
    return im
def _night():
    im=np.clip(pitch(0)*.24+np.array([4,18,44])*.9,0,255).astype(np.uint8);k=((Y.astype(int)%16==0)|(X.astype(int)%16==0))&(TL<.25);im[k]=(50,110,150);return im
NIGHT=_night()
OP=dict(kid=mp(.066,.19),eye=mp(-.0325,.8095),heart=mp(.02,.47),brain=mp(0,.87))
# head-on-ball pose: rough arteries through the joints
def xray(d,t,crack):
    z=glassim(d,.80);p=d['pts'];I=np.zeros_like(z);h,w=z.shape[:2];P=lambda *n:np.array(bez([p[a] if isinstance(a,str) else a for a in n],16));hx_,hy=p['heart'];nk=p['neck'];f=p['fore'];br=p['brain']
    vline(z,P('heart',(hx_-4,hy-30),(hx_-26,hy-28),(hx_-24,hy+20),'navel'),6.5,4.5);
    N=lambda q:np.array(q,float);nk,br,fo=N(nk),N(br),N(f);F=(fo-br)/np.linalg.norm(fo-br);U=(br-nk)/np.linalg.norm(br-nk);at=lambda u,w:nk+(br-nk)*u+F*w
    C=np.array(bez([(hx_-10,hy-28),tuple(nk-U*14-F*13),tuple(at(.22,-22)),tuple(at(.50,-20)),tuple(at(.70,-12))],22));vline(z,C,3.6,2.2);e=C[-1]
    for pts,r in(([(0,0),(8,10),(24,16),(36,28),(30,44)],1.7),([(0,0),(4,14),(10,30),(2,46),(-14,52)],1.9),([(0,0),(-10,8),(-26,14),(-38,26),(-34,40)],1.6),([(8,10),(18,22),(20,36),(14,48)],1.1),([(4,16),(-8,26),(-18,38)],1.1),([(0,0),(12,2),(28,2),(38,8)],1.2)):
        vline(z,bez([tuple(e+F*w*.82+U*v*.72) for w,v in pts],14),r*1.4,1.25)
    for s in('R','L'):vline(z,P((hx_-10,hy-28),'sh'+s,'cuf'+s,'el'+s,'wr'+s),3.8,1.8)
    A_,m_=HB[int(((t*1.6)%1)*24)];put(z,A_,m_,hx_,hy,.235)
    if crack>0:
        r=np.random.default_rng(2);Q=C[5:5+max(3,int(10*crack))].copy();Q[1::2]+= [4,-1];Q[::2]-=[3,-1];Q=Q.round().astype(np.int32);cv2.polylines(z,[Q],False,(40,4,10),6);cv2.polylines(z,[Q],False,(255,244,170),2)
        for e in Q[1:-1:2]:cv2.line(z,tuple(map(int,e)),(int(e[0]+r.integers(6,15)),int(e[1]+r.integers(-6,8))),(255,244,170),1)
    return z,(C[8] if len(C)>8 else C[-1])
# ------------------------------------------------ bed from above, at night
def _bed():
    im=np.zeros((H,W,3),np.uint8);f=np.sin(X*.05+Y*.11+2*n20)+.6*np.sin(X*.13-Y*.05+3*n7);pt(im,np.ones((H,W),bool),'1c2450 2a3670 3e4e92 5a70b4 809ad0 b0c6e8',.50+.10*f+.03*n2);x,y=(X-150)/132.,(Y-150)/104.;r=(np.abs(x)**4+np.abs(y)**4)**.25;k=r<1.03;im[(r<1.10)&~k]=(16,20,48);lt=light((1-r)*110*(r<1),16);pt(im,k,'36407a 566aa6 8098cc aec4ea d8e6fa f8fcff',.60+.25*lt+.07*np.sin(X*.09+Y*.05+2*n7)-.20*np.exp(-(((X-150)/70)**2+((Y-160)/80)**2))+.02*n2);return im
BEDN=cache('bed.pkl',_bed)
def _blank():
    f=np.sin(X*.045+1.4*np.sin(Y*.02)+n7*.5)+.5*np.sin(X*.10+Y*.03);im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'0c2a38 124458 1c647a 2c889c 50b0bc 90d8d8',.46+.17*f+.03*n2);q=((X+6*np.sin(Y*.05))%46<2.4)|((Y+4*np.sin(X*.06))%46<2.4);im[q]=(im[q]*.68).astype(np.uint8);return im
BLNK=_blank()
def sleep(t):
    b=math.sin(t*2.4);im=BEDN.copy();f=SLEEP.face(open=(0,0),smile=1.,mouth=0.,brow=.5);m=SLEEP.m;sh=np.roll(np.roll(m,22,0),7,1)&~m&(Y<330);im[sh]=(im[sh]*.55).astype(np.uint8);put(im,f,m,150,274,.90);e=304+3*b+5*np.sin(X/31.);k=Y>e;im[k]=np.roll(BLNK,int(2*b),0)[k];im[(Y>e-2)&(Y<e+24)]=ramp(np.clip(.7-.02*(Y-e)+.08*np.sin(X*.09+n7),0,.99),hx('3a4c84 6a84bc 9cb6de cfe0f6 ffffff'),.8)[(Y>e-2)&(Y<e+24)];im[np.abs(Y-e+2)<1]=(12,16,40);im[np.abs(Y-e-25)<1]=(8,26,40)
    F=im*np.array([.52,.60,.86]);w=((X+Y*.55)%150);l=((w>30)&(w<108)&(np.abs(w-69)>4)&(Y>20)&(Y>250)&(X>40))|(np.hypot((X-150)/96.,(Y-165)/130.)<1);F=np.where((l&(TL<.9))[...,None],im*np.array([.86,.92,1.06]),F);return np.clip(F,0,255).astype(np.uint8)
# ------------------------------------------------ kitchen and clinic walls (behind the table sprites)
def _home():
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'8a5a2c b47c3c d8a052 f0c474 fce0a0',.56+.05*n20+.03*n2-.0006*(Y-200)+.12*np.exp(-((X-70)**2+(Y-150)**2)/9000));I,d=ID_(im);d.rectangle((14,44,128,216),fill=(120,66,34),outline=(40,18,14),width=2);d.rectangle((22,52,120,208),fill=(150,214,236))
    for i in range(52,208):c=[int(lp(a,b,(i-52)/156)) for a,b in zip((96,176,226),(252,232,190))];d.line((22,i,120,i),fill=tuple(c))
    for x,h in((22,40),(44,66),(70,34),(92,54)):d.rectangle((x,208-h,x+24,208),fill=(190,140,120),outline=(130,84,86));[d.rectangle((x+a,208-h+b,x+a+3,208-h+b+5),fill=(120,150,176)) for a in(5,14) for b in range(8,h-6,12)]
    d.line((71,52,71,208),fill=(120,66,34),width=4);d.line((22,128,120,128),fill=(120,66,34),width=4);d.rectangle((8,214,134,222),fill=(150,88,46),outline=(40,18,14))
    d.rectangle((196,96,300,103),fill=(120,66,34),outline=(40,18,14));
    for x,c,h in((204,(46,130,140),26),(222,(206,84,60),20),(240,(236,196,90),30),(262,(90,120,70),22),(280,(200,210,214),26)):d.rounded_rectangle((x,96-h,x+14,95),3,fill=c,outline=(40,18,14));d.line((x+3,96-h+4,x+3,90),fill=(255,250,230))
    d.polygon([(252,188),(284,188),(279,222),(257,222)],fill=(196,92,56),outline=(40,18,14));im=np.array(I)
    for a in np.linspace(-2.9,-.2,11):P=np.array(bez([(268,190),(268+20*math.cos(a),190+26*math.sin(a)),(268+40*math.cos(a),186+34*math.sin(a)+12)],10)).round().astype(np.int32);cv2.polylines(im,[P],False,(14,40,24),7);cv2.polylines(im,[P],False,(52,140,70),5);cv2.polylines(im,[P-[1,1]],False,(140,210,110),1)
    return im
def _clinic():
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'16324a 1f4a66 2f6a86 4c90a6 7cb8c4 b4dce0',.52+.06*n20+.02*n2+.10*np.exp(-((X-120)**2+(Y-130)**2)/14000));k=((X%30<1.2)|(Y%30<1.2))&(Y>240);im[k]=(im[k]*.72).astype(np.uint8);im[236:242]=(20,40,60);im[236]=(190,230,236)
    q=X>216;f=np.sin(X*.55+.5*np.sin(Y*.02));pt(im,q,'2a1c4c 44306e 644a94 8c6cb8 b89cd8',(.50+.24*f+.03*n2));im[(X>213)&(X<=216)]=(14,12,30)
    I,d=ID_(im);d.rectangle((210,34,300,40),fill=(190,200,210),outline=(20,24,40));d.rectangle((18,60,84,150),fill=(240,236,220),outline=(20,24,40),width=2);im=np.array(I);A_,m_=HB[4];put(im,A_,m_,50,104,.17);return im
HOME=cache('home.pkl',_home);CLIN=cache('clin.pkl',_clinic)
def lcd(im,x,y,s,col,t):
    x,y=int(x),int(y);im[y-20:y+18,x-39:x+40]=(16,22,26);im[y-18:y+16,x-37:x+38]=(24,46,44);im[y-18:y-16,x-37:x+38]=(60,96,90);txt(im,(x+1,y+1),s,VT(32),col,'mm')
def tube_(im,a,b):P=np.array(bez([a,(a[0]-24,a[1]-6),(b[0]-16,b[1]+26),b],14)).round().astype(np.int32);cv2.polylines(im,[P],False,(10,12,20),6);cv2.polylines(im,[P],False,(70,76,92),4);cv2.polylines(im,[P-[1,1]],False,(170,178,196),1)
def tube2(im,a,b):P=np.array(bez([a,(a[0]+26,a[1]-6),(b[0]+18,b[1]+28),b],14)).round().astype(np.int32);cv2.polylines(im,[P],False,(10,12,20),6);cv2.polylines(im,[P],False,(70,76,92),4);cv2.polylines(im,[P-[1,1]],False,(170,178,196),1)
def seat(im,d,t,word=None,col=(120,240,170),y=262,x=150):
    d=dict(d,im=d['im'][:,::-1],m=d['m'][:,::-1]);m=d['m'];s=np.roll(np.roll(m,6,0),8,1)&~m&(Y>180);im[s]=(im[s]*.6).astype(np.uint8);put(im,d['im'],m,x,y,1.);r_=x+150
    if x>150:q=np.flatnonzero(m[:,2]&(np.arange(520)>374));im[q+y-260,:x-148]=d['im'][q,3][:,None]
    if r_<W:q=np.flatnonzero(m[:,298]&(np.arange(520)>374));im[q+y-260,r_-2:]=d['im'][q,296][:,None]
    f=lambda q,dx=0,dy=0:(300-q[0]+dx+x-150,q[1]+dy+y-260);T_=TABLE[0]['pts'];a=f(T_['mon']);tube2(im,f(T_['mon'],50,6),f(d['pts']['cufR'],8,16))
    if word:lcd(im,a[0],a[1],word,col,t)
    return a
def stetho(im,d,x,y,sc):
    p=d['pts'];f=lambda q:((q[0]-150)*sc+x,(q[1]-260)*sc+y);n=f(p['neck']);c=f(p['chest'])
    for s in(-1,1):P=np.array(bez([(n[0]+s*30,n[1]-6),(n[0]+s*34,n[1]+30),(c[0]+s*20,c[1]-16),(c[0]-2,c[1]+6)],14)).round().astype(np.int32);cv2.polylines(im,[P],False,(8,8,16),6);cv2.polylines(im,[P],False,(60,62,84),4);cv2.polylines(im,[P-[1,1]],False,(150,154,180),1)
    cv2.line(im,(int(c[0]-2),int(c[1]+6)),(int(c[0]),int(c[1]+44)),(8,8,16),6);cv2.line(im,(int(c[0]-2),int(c[1]+6)),(int(c[0]),int(c[1]+44)),(60,62,84),4)
    for r,q in((11,(8,8,16)),(9,(150,162,178)),(6,(226,234,240))):cv2.circle(im,(int(c[0]),int(c[1]+50)),r,q,-1)
# ------------------------------------------------ dial and gauge (no numbers: the script gives none)
YV,XV=np.mgrid[0:VH,0:VW].astype(float);TV=TL[:VH,:VW]
def dial(v,cx,cy,R,val,t=0.,word=True):
    """val 0..1 ; .0-.5 fine, .5-.8 high, .8-1 very high"""
    cx,cy=int(cx),int(cy);y0,y1,x0,x1=max(0,cy-R-8),min(VH,cy+R+12),max(0,cx-R-8),min(VW,cx+R+12);s=np.s_[y0:y1,x0:x1];D=np.hypot(XV[s]-cx,YV[s]-cy);A=np.degrees(np.arctan2(YV[s]-cy,XV[s]-cx));q=v[s];o=np.hypot(XV[s]-cx-5,YV[s]-cy-6)<R+4;q[o]=(q[o]*.45).astype(np.uint8)
    q[D<R+4]=(10,12,22);k=D<R+2;b=ramp(np.clip(.55-.35*np.cos(np.radians(A-45)),0,.99),hx('2a3448 4a5870 7e8ea6 b4c2d2 eef6fc'),.8);q[k]=b[k];q[D<R-R*.09]=(10,12,22);k=D<R-R*.09-1.5;q[k]=np.where((TV[s]<.5)[...,None],np.uint8([246,241,226]),np.uint8([238,231,212]))[k]
    a=(A-135)%360;f=a/270;ri,ro=R*.62,R*.80;z=(D>ri)&(D<ro)&(f<=1);q[z&(f<.5)]=(40,170,120);q[z&(f>=.5)&(f<.8)]=(240,160,40);q[z&(f>=.8)]=(216,40,54);q[(np.abs(D-ri)<.8)&(f<=1)]=(22,18,30);z=(D>R*.70)&(D<R*.88)&(f<=1.004)&(np.abs(((f*20+.5)%1)-.5)*D*2*np.pi*.75/20<max(.8,R*.012));q[z]=(22,18,30)
    val=val+.008*math.sin(t*23);g=math.radians(135+270*val);u=np.array([math.cos(g),math.sin(g)]);n=np.array([-u[1],u[0]]);c=np.array([cx,cy]);P=np.array([c+u*R*.80,c+n*R*.055-u*R*.16,c-n*R*.055-u*R*.16]).round().astype(np.int32);cv2.fillPoly(v,[P+[2,3]],(150,140,130));cv2.fillPoly(v,[P],(200,30,44));cv2.polylines(v,[P],True,(40,6,14),1);cv2.circle(v,(cx,cy),max(3,int(R*.10)),(30,30,44),-1);cv2.circle(v,(cx-1,cy-1),max(1,int(R*.05)),(170,180,196),-1)
    if word and R>40:txt(v,(cx,cy+int(R*.46)),'OK' if val<.5 else 'HIGH' if val<.8 else 'HIGH!',VT(32),(20,120,90) if val<.5 else (190,30,44),'mm')
def box(v,x0,y,w,h,col):v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(18,16,24);v[y:y+h,x0:x0+w]=(8,20,28);v[y:y+2,x0:x0+w]=col
def gauge(v,val,t,y=26,kick=0.):
    if y<4:return
    val=cl(val+kick);n=val*17;col=(70,240,170) if val<.5 else (255,190,70) if val<.72 else (255,74,88);x0,w,h=14,242,42;box(v,x0,y,w,h,col);txt(v,(x0+6,y+4),'PRESSURE',SK,(170,216,216));fl=val>.86 and int(t*6)%2
    for i in range(17):
        x=x0+6+i*13+ (0);c=(70,240,170) if i<8.5 else (255,190,70) if i<12.2 else (255,74,88);v[y+17:y+36,x:x+11]=(24,44,54) if not fl else (60,18,28)
        if i<n:v[y+17:y+36,x:x+11]=c;v[y+17:y+19,x:x+11]=tuple(min(255,q+70) for q in c)
    m=x0+6+int(8.6*13);v[y+13:y+38,m-2:m]=WH;txt(v,(x0+w-6,y+4),'TOO HIGH',SK,(255,120,120),'ra')
# ------------------------------------------------ tests
def liquidcup(im,t,q):
    """a clean urine sample pot on the bench"""
    x0,x1,y0,y1=92,208,170,360;u=(X-150)/((x1-x0)/2-(y1-Y)*.0-0.04*(Y-y0));k=(np.abs(u)<1)&(Y>y0)&(Y<y1);im[(np.abs(u)<1.05)&(Y>y0-2)&(Y<y1+4)]=(14,20,34);pt(im,k,'7aa0b0 a8c8d2 d2e6ea f4fcfc',.62-.35*np.abs(u)**2+.10*(u<-.5));lv=lp(y1,238,ss(q,0,.45))+2*np.sin(X/13+t*6)*(1-ss(q,.4,.9));k2=(np.abs(u)<.92)&(Y>lv)&(Y<y1-6);pt(im,k2,'8a5a08 bc8412 e6b02c fcd45c fff0a4',.66-.28*np.abs(u+.2)**1.5+.05*n2-.0012*(Y-240));k=(np.abs(u)<.92)&(np.abs(Y-lv)<2);im[k]=(255,250,206)
    k=(u>-.80)&(u<-.68)&(Y>y0+16)&(Y<y1-16);im[k]=(255,255,250);I,d=ID_(im);d.rounded_rectangle((84,146,216,176),5,fill=(214,72,60),outline=(24,10,20),width=2);d.rectangle((90,150,210,154),fill=(255,150,130));[d.line((x,158,x,172),fill=(150,36,36)) for x in range(94,212,8)];d.rectangle((112,262,190,326),fill=(246,241,226),outline=(22,18,30));im[:]=np.array(I);txt(im,(151,295),'URINE',VT(32),(22,18,30),'mm')
def btube(im,t,q):
    k=(np.abs(X-150)<27)&(Y>140)&(Y<344)|(np.hypot(X-150,Y-344)<27);o=(np.abs(X-150)<30)&(Y>138)&(Y<344)|(np.hypot(X-150,Y-344)<30);im[o]=(14,20,34);u=(X-150)/27;pt(im,k,'86a8b8 b0ccd6 d8eaee f8ffff',.62-.35*np.abs(u)**2);lv=lp(372,196,ss(q,0,.4));r=(np.abs(X-150)<23)&(Y>lv)&(Y<344)|(np.hypot(X-150,Y-344)<23)&(Y>=344);pt(im,r,'3a0410 6a0c1a a01a26 d03034 f06a5a',.62-.30*np.abs(u+.2)**1.4+.05*n2);k=(np.abs(X-150)<23)&(np.abs(Y-lv)<2);im[k]=(255,150,130);k=(u>-.66)&(u<-.5)&(Y>150)&(Y<340);im[k]=(255,240,240);I,d=ID_(im);d.rounded_rectangle((117,104,183,152),6,fill=(126,84,190),outline=(20,12,36),width=2);d.rectangle((122,109,178,114),fill=(200,164,244));d.rectangle((126,232,174,300),fill=(246,241,226),outline=(22,18,30));im[:]=np.array(I);txt(im,(150,266),'ID',VT(32),(22,18,30),'mm')
BEN=bgd('0c2030 14384c 1e5468 2e7888 4ea2a8',8,(150,220,130));_k=Y>352;pt(BEN,_k,'2a3a4c 485e74 7490a4 a8c2ce',.55-.002*(Y-352)+.03*n2+.10*np.sin(X*.04+n20));BEN[351:354]=(10,16,28)
def ecgpaper(t,q):
    im=np.zeros((H,W,3),np.uint8);im[:]=(252,228,220);k=(X%10<1)|(Y%10<1);im[k]=(248,196,188);k=(X%50<1.4)|(Y%50<1.4);im[k]=(232,140,138)
    for j,yy in enumerate((170,300)):
        P=[];amp=(46,58)[j]
        for x in range(0,int(lp(20,320,cl(q/.42)))):
            p=(x/86.+.3*0)%1;g=lambda c,w,a:a*math.exp(-((p-c)/w)**2);y=g(.16,.035,.14)-g(.285,.012,.14)+g(.31,.016,1.)-g(.345,.016,.28)+g(.56,.05,.24);P.append((x,int(yy-amp*y)))
        P=[np.array(P,np.int32)];cv2.polylines(im,P,False,(120,110,150),3);cv2.polylines(im,P,False,(24,20,48),2)
        cv2.circle(im,tuple(map(int,P[0][-1])),4,(214,40,50),-1)
    return im
def eyetest(t,q):
    x=lp(-22,8,ss(q,0,.40));f=EYE.face(open=(1.05,1.05),pup=(2.1-.8*ss(q,.1,.35),)*2,gaze=(0,0),light=(0,1.));im=f.copy();c=EYE.px(36.5,810);lx=c[0]+lp(-190,10,ss(q,0,.36));d=np.hypot(X-lx,Y-c[1]);k=TL<.62*np.exp(-(d/74)**2);im[k]=np.clip(im[k]*.62+np.array([255,232,160])*.48,0,255);k=(np.abs((X-lx)-(Y-c[1])*.55)<(10+.10*(Y-c[1])))&(Y>c[1]+20)&(TL<.34);im[k]=np.clip(im[k]*.6+np.array([255,236,170])*.5,0,255);return im,c
def pills(t,q):
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'0e2a2e 164448 206468 34888a 60b4ae',.44+.08*n20+.03*n2+.12*np.exp(-((X-150)**2+(Y-220)**2)/20000));I,d=ID_(im);d.rounded_rectangle((52,102,256,352),12,fill=(8,22,26));d.rounded_rectangle((44,92,248,342),12,fill=(196,206,214),outline=(18,22,34),width=2);im=np.array(I);k=(X>47)&(X<245)&(Y>95)&(Y<339);pt(im,k,'8494a4 a6b4c2 c8d4de e8f0f6 ffffff',.60+.10*np.sin((X+Y)*.7)+.12*np.sin((X-Y*.6)*.03+n20))
    for r in range(4):
        for c in range(3):
            x,y=84+c*62,126+r*61;gone=r==1 and c==1 and q>.32
            for R,p in((24,'5a6a7a'),(22,'dce6ee')):cv2.circle(im,(x,y),R,tuple(int(p[i:i+2],16) for i in(0,2,4)),-1)
            if not gone:z=np.hypot(X-x,Y-y)<16;im[np.hypot(X-x,Y-y)<17.5]=(90,40,40);pt(im,z,'b4584a dc8068 f8ac8c ffd8bc fff4e4',.62-.030*((X-x)*.5+(Y-y)*.7));im[z&(np.abs(X-x)<1)]=(170,80,64)
            else:cv2.circle(im,(x,y),14,(70,84,98),-1);[cv2.line(im,(x,y),(int(x+16*math.cos(a)),int(y+16*math.sin(a))),(214,226,236),1) for a in np.linspace(0,6,7)]
            cv2.ellipse(im,(x-6,y-9),(7,3),-30,0,360,(255,255,255),-1)
    if q>.32:
        u=q-.32;x,y=146+30*u,187-150*u+260*u*u;s=1+.8*u;z=np.hypot(X-x,Y-y)<17*s;im[np.hypot(X-x-6,Y-y-10)<17*s]=(im[np.hypot(X-x-6,Y-y-10)<17*s]*.6).astype(np.uint8);im[np.hypot(X-x,Y-y)<19*s]=(70,26,30);pt(im,z,'b4584a dc8068 f8ac8c ffd8bc fff4e4',.66-.028*((X-x)*.5+(Y-y)*.7)/s);im[z&(np.abs(X-x)<1.4)]=(170,80,64)
    return im
if __name__=='__main__':
    a=pitch(0);d=HEAD[0];put(a,d['im'],d['m'],150,300,1);ball(a,240,90,.9,0);b=pitch(120);put(b,RUN[3]['im'],RUN[3]['m'],150,300,.8);ball(b,230,410,.36,.3);z,_=xray(HEAD[5],.2,1.);c=NIGHT.copy();put(c,z,HEAD[5]['m'],150,280,1)
    h=HOME.copy();seat(h,TABLE[0],0,'HIGH',(255,120,110));k=CLIN.copy();q=DOC[0];put(k,q['im'],q['m'],226,236,.98);stetho(k,q,226,236,.98);seat(k,MAN2[0],0,'HIGH',(255,120,110),x=122,y=276)
    u=BEN.copy();liquidcup(u,0,1.);w=BEN.copy();btube(w,0,1.);s=BEN.copy();put(s,SHOE['im'],SHOE['m'],150,250,1)
    v=np.zeros((H,W,3),np.uint8);dial(v,135,200,100,.7);gauge(v,.8,0);dial(v,60,380,36,.3)
    o=[s,b,c,sleep(.3),glassman(.2,face=True,crack=1.),glassman(.3,face=False),h,k,u,w,ecgpaper(0,1.),eyetest(0,.4)[0],pills(0,.5),v]
    cv2.imwrite(HERE+'t/sc.png',np.concatenate([np.concatenate(o[:7],1),np.concatenate(o[7:],1)],0)[...,::-1]);cv2.imwrite(HERE+'t/sh.png',s[...,::-1])
