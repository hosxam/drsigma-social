"""the night city: real nerve cells (soma, branching dendrites, axon to the next cell) with a lit nucleus as the window; night bed; medicine shelf; syringe"""
from bk1 import *
from skimage.measure import marching_cubes
CW,CH=640,1120
# soma centres in canvas px and radius; the first five are the virus' route
SO=[(196,250,40),(430,392,43),(212,560,42),(446,716,44),(218,880,42),(520,150,34),(70,404,30),(600,556,32),(66,722,30),(596,900,34),(420,1030,36),(66,1040,30),(330,92,30)]
AX=[(0,1),(1,2),(2,3),(3,4),(4,10),(5,1),(6,2),(7,3),(8,4),(9,10),(12,0),(5,7),(11,4)]
def sp(P,n=40):
    from scipy.interpolate import splprep,splev
    P=np.array(P,float);t,_=splprep(P.T,s=0,k=min(3,len(P)-1));return np.stack(splev(np.linspace(0,1,n),t),1)
def w(p,z=0.):return np.array([(p[0]-CW/2)/100,(CH/2-p[1])/100,z])
def axon(i,j,r):
    a,b=np.array(SO[i][:2],float),np.array(SO[j][:2],float);d=(b-a);L=np.hypot(*d);d/=L;n=np.array([-d[1],d[0]]);s=1 if (i+j)%2 else -1
    return sp([a+d*SO[i][2]*.7,a+d*L*.30+n*s*L*.10,a+d*L*.62-n*s*L*.06,b-d*(SO[j][2]+4)],60)
def neuron(k):
    """one cell as a smooth solid"""
    x,y,R=SO[k];r=np.random.default_rng(40+k);R/=100;c=w((x,y));S=[];ax=[axon(i,j,0) for i,j in AX if i==k];dirs=[math.atan2(-(a[8]-a[0])[1],(a[8]-a[0])[0]) for a in ax];ind=[math.atan2(-(axon(i,j,0)[-8]-np.array([x,y]))[1],(axon(i,j,0)[-8]-np.array([x,y]))[0]) for i,j in AX if j==k];n=6;a0=r.uniform(0,6.28);A=[]
    for q in range(n):
        a=a0+q*2*math.pi/n+r.uniform(-.25,.25)
        if all(abs((a-b+math.pi)%(2*math.pi)-math.pi)>.42 for b in dirs+ind):A.append(a)
    for a in A:
        p=np.array([math.cos(a),math.sin(a),0.])*R*.72;d=np.array([math.cos(a),math.sin(a),r.uniform(-.2,.2)]);L=R*r.uniform(1.5,2.1);pts=[p]
        for j in range(5):d=d+np.r_[r.normal(0,.20,2),r.normal(0,.08)];d/=np.linalg.norm(d);p=p+d*L*.25;pts.append(p)
        rr=np.linspace(.36,.07,6)*R*1.05;S+=[(pts[j],pts[j+1],rr[j],rr[j+1]) for j in range(5)]
        for j in(2,3,4):
            for sg in(-1,1):
                if r.random()<.72:t=np.array([-d[1],d[0],0])*sg;q0=pts[j];e=d*.7+t*r.uniform(.6,1.1);e/=np.linalg.norm(e);q1=q0+e*L*.20;q2=q1+(e+r.normal(0,.3,3))*L*.16;S+=[(q0,q1,rr[j]*.62,rr[j]*.42),(q1,q2,rr[j]*.42,.022*R/.4)]
    for a in ax:
        P=np.array([w(q)-c for q in a[:14]]);S+=[(P[j],P[j+1],R*(.34-.018*j) if j<10 else R*.16,R*(.34-.018*(j+1)) if j<9 else R*.16) for j in range(13)]
    P=np.array([q for s in S for q in s[:2]]);lo=np.minimum(P.min(0),-R)-.12;hi=np.maximum(P.max(0),R)+.12;st=.020;N=np.ceil((hi-lo)/st).astype(int);G=[np.linspace(lo[i],hi[i],N[i],dtype=np.float32) for i in range(3)];X,Y,Z=np.meshgrid(*G,indexing='ij',sparse=True)
    f=np.sqrt((X/1.0)**2+(Y/.92)**2+(Z/.80)**2)-R*.93
    for a,b,r1,r2 in S:
        a,b=a.astype(np.float32),b.astype(np.float32);ab=b-a;q=np.clip(((X-a[0])*ab[0]+(Y-a[1])*ab[1]+(Z-a[2])*ab[2])/(ab@ab+1e-9),0,1);d=np.sqrt((X-a[0]-q*ab[0])**2+(Y-a[1]-q*ab[1])**2+(Z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q);k_=.10 if r1>.10 else .03;h=np.clip(.5+.5*(d-f)/k_,0,1);f=d*(1-h)+f*h-k_*h*(1-h)
    V,F,_,_=marching_cubes(f,0.,spacing=tuple((hi-lo)/(N-1)));V=V+lo;return trimesh.Trimesh(V+c,F[:,::-1],process=False),V/R
def tubem(P,r,k=9):
    P=np.asarray(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[0,0,1.]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);th=np.linspace(0,2*np.pi,k,endpoint=False);return loft([p+rr*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v) for p,u,v,rr in zip(P,a,b,np.broadcast_to(r,(len(P),)))])
CELL=hx('0a1038 141e58 20307c 2e48a0 4264c0 5a84d8 7aa6ea a2c8f6 cce4fc f0faff');DEAD=hx('0c0e1c 161a2c 22283e 303852 404a66 525e7a 687690 8492a8 a4b0c0 c6ced8')
def city():
    o={};cam=dict(R=np.eye(3),c=np.array([0,0,0.]),ppm=100);P=[];ids=[]
    for k in range(len(SO)):m,v=neuron(k);P.append((m,v,CELL,'x','c%d'%k));print(k,len(m.vertices),round(time.time()-t0,1),flush=True)
    for i,j in AX:
        a=axon(i,j,0);q=np.array([w(p,-.02) for p in a[11:]]);b=w(a[-1]);R=SO[i][2]/100;rr=np.full(len(q),R*.155);s=np.arange(len(q));rr*=1-.38*(np.abs(((s+3)%9)-4)>=4);rr[-4:]=[R*.18,R*.26,R*.32,R*.20];P.append((tubem(q,rr),None,CELL,'gloss','a%d'%i))
    d=render(P,cam,CW,CH,aon=AO,aol=.35,edge=.05,line=(6,6,26));nm=np.array(d['names']+['']);im=d['im'];b=np.tile(B8,(CH//8+1,CW//8+1))[:CH,:CW];g=(im.astype(float)@np.array([.3,.59,.11]))/255.
    dead=DEAD[np.clip(np.floor(np.clip(g*.80+.02,0,.999)*10+b*.8),0,9).astype(int)].astype(np.uint8);dead[d['e']]=(6,6,20);lit=im.copy();X,Y=np.meshgrid(np.arange(CW)+.5,np.arange(CH)+.5);wid=np.full((CH,CW),-1,np.int8)
    WN=hx('7a2c08 b8500c e88418 fcb034 ffd462 fff0a4 fffce0');n=vn(np.stack([X/9,Y/9,0*X],-1),1.,3)
    for k,(x,y,R) in enumerate(SO):
        u,v=(X-x)/R,(Y-y)/R;r=np.hypot(u,v/.96);z=d['m']&(r<.60)&np.isin(d['pid'],[k]);wn=r<.52
        fr=z&~wn;lit[fr]=(24,16,52);dead[fr]=(12,10,26);q=z&wn;val=.80-.62*r-.20*(u+v)*.5+.05*n;lit[q]=WN[np.clip(np.floor(np.clip(val,0,.99)*7+b*.8),0,6).astype(int)][q];dead[q]=hx('0a0c1e 12162c 1c2240 283052')[np.clip(np.floor(np.clip(.55-.4*(u+v)+.1*n,0,.99)*4+b*.8),0,3).astype(int)][q]
        mu=q&((np.abs(u)<.045)|(np.abs(v)<.045));lit[mu]=(70,30,24);dead[mu]=(6,6,18);nu=q&(np.hypot(u+.20,v-.20)<.12);lit[nu]=(196,84,20);dead[nu]=(24,28,54)      # nucleolus
        gl=d['m']&(r>=.60)&(r<1.15)&(d['pid']==k)&~d['e'];a=(np.floor(np.clip(1.15-r,0,.5)*1.3*4+b+.5)/4)[gl][:,None];lit[gl]=np.clip(lit[gl]*(1-.45*a)+np.array([255,170,70])*.5*a,0,255)
    for i,p in enumerate(P):
        k=d['pid']==i;wid[k]=int(p[4][1:])
    o.update(lit=lit,dead=dead,m=d['m'],id=wid,so=SO,ax=[(i,j,axon(i,j,0)) for i,j in AX]);W1('city',o);a=lit.copy();a[~d['m']]=(8,8,30);cv2.imwrite(HERE+'t/city.png',np.concatenate([a,np.where(d['m'][...,None],dead,(8,8,30)).astype(np.uint8)],1)[...,::-1])
CAMN=camera(0,3,640,(0,.40,0))
def bed():
    P=dict(STP,neck=(0,0,3),waist=(0,0,0),shL=(0,0,-6),shR=(0,0,6));f=tow(P,np.array([[0,7.1,0]]))[0];o={}
    pil=rbox(-.205,.205,f[1]-.125,f[1]+.150,-.20,-.03,.075,5);v=np.asarray(pil.vertices);pil=trimesh.Trimesh(v+np.array([0,0,1])*(-.05*np.exp(-((v[:,0]/.13)**2+((v[:,1]-f[1])/.14)**2)))[:,None],pil.faces,process=False)
    R=[(BX(-1,1,-1,1.4,-.40,-.24),None,Q['sky'][2:],'cloth','sheet'),(pil,None,Q['white'],'cloth','pillow'),(cat(BX(-1,1,f[1]+.25,f[1]+.29,-.26,-.10),*[cyl((x,f[1]+.27,-.16),(x,f[1]+.60,-.16),.018,12) for x in np.arange(-.45,.5,.15)],BX(-1,1,f[1]+.58,f[1]+.63,-.24,-.08)),None,Q['birch'],'wood','headb')]
    top=f[1]-.185;bl=grid(lambda u,v:((u-.5)*1.3,top-.95*v+.012*math.sin(u*17+1),.055+.10*math.exp(-((u-.5)/.20)**2)*(1-.35*v)+.012*math.sin(u*25+v*9)+.010*math.sin(v*22+u*5)),70,60);fo=grid(lambda u,v:((u-.5)*1.3,top+.012*math.sin(u*17+1)-.085*v+.0,.072+.10*math.exp(-((u-.5)/.20)**2)+.016*math.sin(math.pi*v)),70,8)
    cam=camera(0,2,620,(0,f[1]-.14,0));B=[(bl,None,Q['plumd'],'cloth','blanket'),(fo,None,Q['white'],'cloth','fold')]
    for n,p,k in(('a',P,dict(lid=OP+.05,gaze=(0,.12))),('b',P,dict(lid=1.)),('c',dict(P,neck=(0,14,4)),dict(lid=OP+.05,gaze=(.2,.1)))):
        d=bshot(p,cam,R+B,aon=AO,frown=.5,**k);o[n]=eyem(dict(im=d['im'],m=d['m'],pid=d['pid'],names=d['names'],o=(0,0)))
    lashes(o['b'],o['a']);o={n:q['im'] for n,q in o.items()};W1('bed',o);cv2.imwrite(HERE+'t/bed.png',np.concatenate([o['a'],o['b'],o['c']],1)[...,::-1])
def shelf2():
    P=[(BX(-2,2,-2,2,-.40,-.34),None,Q['lilac'],'wall','wall'),(cat(BX(-1,1,-.32,-.27,-.34,.10),BX(-1,1,.40,.45,-.34,.10),BX(-1,1,-1.05,-1.0,-.34,.10)),None,Q['white'],'x','shelf')]
    def bot(x,y,h,r,c,cap):return [(cat(cyl((x,y,-.12),(x,y+h,-.12),r,30),cyl((x,y+h,-.12),(x,y+h+.03,-.12),r*.7,30)),None,Q[c],'gloss','bot'),(cyl((x,y+h+.03,-.12),(x,y+h+.09,-.12),r*.8,30),None,Q[cap],'x','cap'),(cyl((x,y+h*.25,-.12),(x,y+h*.72,-.12),r*1.015,30),None,Q['cream'],'x','lab')]
    r=np.random.default_rng(4);C=('sky','red','aqua','must','grape','grass','pink')
    for y in(-.27,.45,-1.0):
        for i,x in enumerate((-.42,-.21,0,.21,.42)):
            if y==-.27 and i==2:continue
            P+=bot(x,y,r.uniform(.22,.38),r.uniform(.065,.082),C[int(r.integers(7))],'white')
    cam=camera(-4,9,310,(0,.03,0));d=render(P,cam,aon=AO,aol=.25,edge=.02,line=(26,16,50));o=dict(bg=d['im']);o['gap']=proj(cam,np.array([(-.07,-.27,-.12),(.07,-.27,-.12),(.07,.02,-.12),(-.07,.02,-.12)]))[:,:2];W1('shelf',o);cv2.imwrite(HERE+'t/shelf.png',d['im'][...,::-1])
def syr():
    th=np.linspace(0,2*np.pi,40,endpoint=False);L=lambda pr:loft([np.stack([r*np.sin(th),np.full(40,y),r*np.cos(th)],1) for r,y in pr]);P=[(L([(.001,.0),(.13,0),(.14,.04),(.14,1.0),(.20,1.0),(.20,1.05),(.001,1.05)]),None,Q['sky'][3:],'gloss','bar'),(L([(.035,1.05),(.035,1.42),(.15,1.42),(.15,1.47),(.001,1.47)]),None,Q['white'],'gloss','pl'),(L([(.05,-.12),(.07,0)]),None,Q['must'],'x','hub'),(cyl((0,-.52,0),(0,-.10,0),.012,10),None,Q['steel'],'gloss','ndl')]
    cam=camera(0,6,150,(0,.45,0));d=render(P,cam,90,330,aon=AO,aol=.3,edge=.04,line=(20,16,50));X=d['X'];nm=np.array(d['names']+[''])[d['pid']];m=(nm=='bar')&(X[...,1]<.72)&(X[...,1]>.05);N=d['N'];b=np.tile(B8+.5,(330//8+1,90//8+1))[:330,:90];p=hx('5a1a4c 96327c c858a4 ec8cc4 ffc6e2');d['im'][m]=p[np.clip((2.6+1.8*(N@LK)-.8+b).astype(int),0,4)][m]
    for i in range(1,8):k=(nm=='bar')&(np.abs(X[...,1]-.08-.12*i)<.007)&(X[...,0]>.01)&(X[...,0]<.09);d['im'][k]=(30,34,80)
    ys,xs=np.nonzero(d['m']);z=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));W1('syr',dict(im=d['im'][z],m=d['m'][z]));a=d['im'].copy();a[~d['m']]=(120,150,190);cv2.imwrite(HERE+'t/syr.png',a[...,::-1])
def virus():
    V=pickle.load(open('/home/claude/px/vid/whitesand/a/virus.pkl','rb'));LM=hx('2a0416 5a0a30 921450 c82468 ee4a7c fc829a ffb8bc ffe2dc ffffff');b8=lambda a:np.tile(B8,(a.shape[0]//8+1,a.shape[1]//8+1))[:a.shape[0],:a.shape[1]]
    f=lambda a:LM[np.clip(np.floor(np.clip((a.astype(float)@np.array([.3,.59,.11]))/255.*1.12+.06,0,.99)*9+b8(a)*.8),0,8).astype(int)].astype(np.uint8);W1('virus',{k:[(f(q[0]),q[1]) for q in V[k]] for k in V})
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
