from room import *
def dump(n,o):pickle.dump(o,open(HERE+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
t0=time.time();B={};s_=lambda i,n:np.sin(2*np.pi*i/n)
sm=lambda d,cm:(lambda q:dict(day=q['day'],m=q['m'],view=q['view'],pid=q['pid'],names=q['names']))(pack(d,cm))
TR=np.array([0,.10,.17,.24,.31,.38,.45,.52,.59,.66,.74,.82,.91,1.0])
def rise(cm,f=pack,mth=True):
    o=[]
    for i,(q,P) in enumerate(zip(TR,seq([(0,LY),(.42,S1),(.85,dict(SI,waist=(68,0,1),neck=(-14,0,0))),(1,SI)],TR))):o.append(f(cam(ROOM+MAN,P,cm,k=min(1,q*3),open=0. if q<.12 else min(1.15,(q-.05)*4),mouth=0 if q<.1 else 1-.6*max(0,(q-.7)/.3),pale=.35*(1-q)),cm))
    return o
B['c_rise']=lambda:rise(CC,sm)
B['c_talk']=lambda:[sm(cam(ROOM+MAN,mix(SI,SI2,.5-.5*np.cos(2*np.pi*i/6)),CC,k=.5+.5*s_(i,6),mouth=[.1,.8,.3,1,.5,.2][i]),CC) for i in range(6)]
B['c_ang']=lambda:[sm(cam(ROOM+MAN,mix(AN,AN2,.5-.5*np.cos(2*np.pi*i/6)),CC,k=.5+.5*s_(i,6),mouth=[1,.4,1,.2,.9,.6][i],brow=1),CC) for i in range(6)]
B['c_lie']=lambda:[sm(cam(ROOM+MAN,LY,CC,k=.5-.5*np.cos(np.pi*i/4),open=0,pale=.45),CC) for i in range(5)]
B['w_lie']=lambda:[pack(cam(ROOM+MAN,LY,CW,k=1.6*(.5-.5*np.cos(np.pi*i/4)),open=0,pale=.4),CW) for i in range(5)]
B['w_sit']=lambda:[pack(cam(ROOM+MAN,mix(SI,SI2,.5-.5*np.cos(2*np.pi*i/6)),CW,k=.5+.5*s_(i,6)),CW) for i in range(6)]
B['w_slump']=lambda:[pack(cam(ROOM+MAN,P,CW,open=0,pale=.4*i/9),CW) for i,P in enumerate(seq([(0,SI),(.35,SLP),(1,LY)],np.linspace(0,1,10)))]
SITN=dict(root=(CX-.02,FL+.50,CZ),rroot=(0,-80,0),hipL=(-92,0,-4),hipR=(-92,0,4),knL=(88,0,0),knR=(88,0,0),waist=(8,0,0),neck=(8,0,0),shL=(-20,0,-2),shR=(-20,0,2),elL=(-66,0,0),elR=(-66,0,0))
B['n_sit']=lambda:[pack(cam(NUR+[('n_clip','.',P_l['sheet'],'cartilage')],dict(SITN,neck=(8+a,0,0),waist=(8+w,0,0)),CW),CW) for a,w in((0,0),(0,1.5),(12,0),(12,1.5))]
def walk():
    o=[]
    for i in range(10):
        q=i/9;a=np.sin(q*np.pi*3)*22;P=dict(root=(lp_(.80,.98,q),FL+.915,lp_(-.80,-1.75,q)),rroot=(0,lp_(-60,-170,min(1,q*2.5)),0),hipL=(-a,0,0),hipR=(a,0,0),knL=(max(0,a)*1.1+6,0,0),knR=(max(0,-a)*1.1+6,0,0),shL=(a*.7,0,-15),shR=(-a*.7,0,15),elL=(-18,0,0),elR=(-18,0,0),neck=(6,0,0));o.append(pack(cam(NUR,P,CW),CW))
    return o
B['n_walk']=walk
def bust(w=380,h=600,s=1100,cy=.68,cx=0.):
    d=sprite(MAN[:1]+[MAN[1],MAN[5]],w=w,h=h,ext=h/s,cen=(cx,cy,0.),yaw=0,pitch=0,aon=28,aol=.03);X=d['P'];nm=np.array(d['names']+['']);x,y,z=X[...,0],X[...,1],X[...,2];sk=nm[d['pid']]=='h_skinc';im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.4,.55));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.5+12,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.5).astype(np.uint8)
    ax=np.abs(x);b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.788,.814])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0125)**2)<1;b=np.where(lip,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b);b=np.where((y<.717)&(y>.708)&(ax>.012)&(ax<.024),b*.75,b)
    hn=gaussian_filter(r.standard_normal(hr.shape),(1.3,.5));hn/=hn.std();k=sk&(z>-.01)&(b>.06)&((hn*.24+.5)<b*.93);v=.30+.16*hn+.12*(d['im'].mean(-1)/255);pal=hx('0c080a 160e10 241618 36221e 4c322a 664639');bb=np.tile(B8,(80,50))[:h,:w];im[k]=pal[np.clip((v*6+bb*.8).astype(int),0,5)][k];k=nm[d['pid']]=='h_shirt';im[k]=(im[k]*np.array([.80,.46,.42])).astype(np.uint8)
    return d
B['bust']=lambda:{k:v for k,v in bust().items() if k!='pix'}
gh=dict(cen=(.0,.60,.030),ext=.74,w=300,h=520,yaw=72,pitch=2,aol=.03,aon=20)
STEM='medulla|pons|inferior_olive|midbrain_tegmentum|cerebral_peduncle|hindbrain|colliculus'
def swell(k):
    c=np.array([0,.60,-.02])
    def f(v,n):
        if 'VH_M' not in n or 'trachea' in n or 'carina' in n:return v
        v=v.copy();w=np.clip((.60-v[:,1])/.18,0,1);v[:,1]-=.020*k*w;v[:,0]*=1+.075*k*w;v[:,2]+=.018*k*w*np.clip((v[:,2]+.10)/.1,0,1);return v
    return f
def ghost():
    t=lambda d:{a:b for a,b in d.items() if a in('im','m','view')};o={}
    o['skin']=t(sprite([('h_skinc','.','skin','skin'),('h_hair','.',HAIR,'skin'),('skinm','.','skin','skin')],**gh));o['brain']=t(sprite([('brain','.','brain','brain')],**dict(gh,aol=.012)));o['stem']=t(sprite([('brain',STEM,'nerve','smooth')],**dict(gh,aol=.02)));o['tr']=t(sprite([('trachea','.','cart','tube'),('larynx','.','cart','cartilage')],**gh));o['lung']=[t(sprite([('lung','.','lung','lung')],deform=swell(k),**gh)) for k in np.linspace(0,1,8)];return o
B['eyes']=lambda:{k:v for k,v in bust(300,520,2700,.808,-.030).items() if k!='pix'}
B['ghost']=ghost
def mole():
    ico=trimesh.creation.icosphere(subdivisions=3)
    def ball(P,R,H=.0):return trimesh.util.concatenate([trimesh.Trimesh(ico.vertices*r+np.array(p),ico.faces,process=False) for p,r in zip(P,R)])
    a=[2*np.pi*i/6 for i in range(6)];hexa=lambda c,s,tl:[(c[0]+s*np.cos(q),c[1]+s*np.sin(q),c[2]+tl*np.sin(q)) for q in a]
    core=hexa((-.62,.30,0),.42,.1)+hexa((.12,.30,.1),.42,-.1)+hexa((.0,-.40,.2),.42,.12);R=[.30]*len(core)
    O._C['mo_a']=[('mo_a',ball(core,R))];O._C['mo_b']=[('mo_b',ball([(-1.15,.72,0),(.62,-.52,.30),(.70,.72,.0)],[.27,.30,.27]))];O._C['mo_c']=[('mo_c',ball([(.52,-.62,.3),(.92,-.80,.36),(1.30,-.62,.44),(1.62,-.86,.5),(-1.15,.72,0),(.70,.76,0)],[.27,.25,.25,.24,.29,.27]))]
    PU=hx('12041e 260a3c 3e145e 5a2284 7834a8 964cc4 b26cdc cc92ee e2baf8 f4e0ff ffffff');PK=hx('2a0820 4c1038 761c52 a02e6c c44a88 de70a4 ee98be f8c0d8 fce0ec ffffff ffffff');GR=hx('02200e 06401c 0c642c 148c3c 26b44e 48d468 7cea8c acf8ae d4ffd0 f0fff0 ffffff');GY=hx('2a2a04 4a5208 748410 a2b41e ccdc3a e6f266 f2fa98 fafec4 ffffe6 ffffff ffffff')
    o={}
    for nm,p,q,pq in(('op','mo_b',PU,PK),('nx','mo_c',GR,GY)):
        o[nm]=[(lambda d:(d['im'],d['m']))(sprite([('mo_a','.',q,'cartilage'),(p,'.',pq,'cartilage')],64,64,ext=4.0,cen=(.1,0,.1),yaw=22*np.sin(2*np.pi*i/12),pitch=10,roll=30*i,aon=20,aol=.5,edge=.02)) for i in range(12)]
        o[nm+'s']=[(lambda d:(d['im'],d['m']))(sprite([('mo_a','.',q,'cartilage'),(p,'.',pq,'cartilage')],96,96,ext=4.0,cen=(.1,0,.1),yaw=8*np.sin(2*np.pi*i/6),pitch=10,roll=4*np.sin(2*np.pi*i/6),aon=20,aol=.5,edge=.02)) for i in range(6)]
    return o
B['mole']=mole
def recep():
    """seven helices round a pocket, set in a lipid bilayer: front helices left out so the seat is visible"""
    def tube(P,r,n=9):
        P=np.array(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);V=(P[:,None]+r*(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])).reshape(-1,3);k=len(P);F=[]
        for i in range(k-1):
            for j in range(n):q,w=i*n+j,i*n+(j+1)%n;F+=[(q,w,q+n),(w,w+n,q+n)]
        return trimesh.Trimesh(V,np.array(F),process=False)
    A=np.radians([-28,8,48,90,132,172,208]);hs=[]
    def axis(i,s):      # s 0 top .. 1 bottom ; flared at the top
        R=lp_(1.02,.60,min(1,s*1.5)**.8);return np.array([R*np.cos(A[i])*1.05,1.55-3.1*s,-R*np.sin(A[i])*.8+.1])
    for i in range(7):
        s=np.linspace(0,1,260);ph=s*2*np.pi*8.2;c=np.array([axis(i,q) for q in s]);hs.append(tube(c+np.stack([.20*np.cos(ph),0*ph,.20*np.sin(ph)],1),.088))
    O._C['rc_h']=[(f'rc_h{i}',h) for i,h in enumerate(hs)];cv_=lambda a,b,d:[a*(1-u)**2+2*u*(1-u)*((a+b)/2+np.array(d))+b*u*u for u in np.linspace(0,1,24)]
    O._C['rc_l']=[('rc_l',trimesh.util.concatenate([tube(cv_(axis(i,s),axis(i+1,s),(0,.55 if s==0 else -.5,.0)),.075) for i,s in((0,1),(1,0),(2,1),(3,0),(4,1),(5,0))]+[tube(cv_(axis(6,1),axis(6,1)+np.array([-.5,-.7,.3]),(-.3,-.4,0)),.075),tube(cv_(axis(0,0),axis(0,0)+np.array([.55,.45,.2]),(.3,.4,0)),.075)]))]
    r=np.random.default_rng(3);ico=trimesh.creation.icosphere(subdivisions=2);H_=[];T_=[]
    for row,z in enumerate((-1.1,-.55,0,.55)):
        for x in np.arange(-3.3,3.4,.44):
            x+=.22*(row%2)+r.uniform(-.04,.04)
            if abs(x)<1.22 and z>-1.0:continue
            for s in(1,-1):
                y=s*(.98+r.uniform(-.05,.05));H_.append(trimesh.Trimesh(ico.vertices*.215+np.array([x,y,z]),ico.faces,process=False))
                for e in(-.08,.08):yy=np.linspace(y-s*.15,s*.08,10);T_.append(tube(np.stack([x+e+.05*np.sin(yy*9+x*5+e*30),yy,z+0*yy],1),.045,6))
    O._C['rc_m']=[('rc_m',trimesh.util.concatenate(H_))];O._C['rc_t']=[('rc_t',trimesh.util.concatenate(T_))]
    GO=hx('2c1204 52240a 7e3c0e aa5a14 d07c20 ea9e34 f8c054 ffd980 ffecb0 fff8da ffffff');GO2=hx('30080c 581418 862428 b03c34 d25c48 e8805e f4a47e fcc6a4 ffe2ce fff4ea ffffff');LI=hx('041c30 08304c 104a6c 1a688e 2a88ae 46a8c8 70c4dc a0dcec ccf0f8 ecfcff ffffff');TA=hx('1c1428 30223e 463456 5e4a6e 786488 9280a0 ae9eb8 c8bcd0 e0d8e4 f4f0f6 ffffff')
    k=dict(w=300,h=300,ext=5.0,cen=(0,0,0),yaw=0,pitch=9,aon=28,aol=.5,edge=.012)
    a=sprite([('rc_h','.',GO,'cartilage'),('rc_l','.',GO2,'cartilage')],**k);m=sprite([('rc_m','.',LI,'cartilage'),('rc_t','.',TA,'x')],**k);w=sprite([('rc_h','.',GO,'cartilage'),('rc_l','.',GO2,'cartilage'),('rc_m','.',LI,'cartilage'),('rc_t','.',TA,'x')],**k);z=lambda d:((d['P']-d['view']['c'])@d['view']['R'].T)[...,2].astype(np.float16)
    return dict(rec=(a['im'],a['m'],z(a)),mem=(m['im'],m['m'],z(m)),all=(w['im'],w['m'],z(w)))
B['recep']=recep
if __name__=='__main__':
    for k in(sys.argv[1:] or B):dump(k,B[k]())
