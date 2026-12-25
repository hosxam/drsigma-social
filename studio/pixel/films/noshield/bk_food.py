"""bowl of fava beans close up at five fill levels, spoon, one big bean turning, lemon"""
from bk_room import *
def beanm(n=4):
    m=icosphere(n);v=np.asarray(m.vertices).copy();x,y,z=v.T;r=v*np.array([1.,.70,.42]);r[:,1]+=.16*(1-x*x)*-1+.10;r[:,1]*=1+.10*x;d=np.exp(-((x-.86)/.16)**2-(z/.5)**2);r[:,0]-=.05*d;return trimesh.Trimesh(r,m.faces,process=False)
def tubeP(P,r,k=14):
    P=np.array(P,float);n=len(P);R=np.broadcast_to(np.asarray(r,float),(n,));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
    if np.allclose(P[0],P[-1]):T[0]=T[-1]=(T[0]+T[-1])/np.linalg.norm(T[0]+T[-1])
    a=np.cross(T,[0.001,.002,1.]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);q=np.linspace(0,2*np.pi,k,endpoint=False);V=(P[:,None]+R[:,None,None]*(a[:,None]*np.cos(q)[None,:,None]+b[:,None]*np.sin(q)[None,:,None])).reshape(-1,3);F=[]
    for i in range(n-1):
        for j in range(k):c,d=i*k+j,i*k+(j+1)%k;F+=[(c,d,c+k),(d,d+k,c+k)]
    V=np.concatenate([V,P[:1],P[-1:]]);
    for j in range(k):F+=[(n*k,(j+1)%k,j),(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
BM_=beanm(3);BM4=beanm(4)
from scipy.spatial.transform import Rotation as RR
def put_(m,R,t,s):
    v=np.asarray(m.vertices);return trimesh.Trimesh((v*s)@R.T+np.array(t),m.faces,process=False),v
def pile(n,lvl,seed,R0=1.,s=.155):
    """beans settled in a bowl: height field dropping"""
    g=np.random.default_rng(seed);M=[];A=[];H_=[]
    for i in range(n):
        a=g.uniform(0,6.28);q=math.sqrt(g.random())*(.70+.12*lvl);x,z=q*math.cos(a),q*math.sin(a);y=.17+.12*q*q+(i/n)*(.40*lvl)*(1-.55*q*q)+.02*g.random();R=RR.from_euler('xyz',[g.uniform(60,120),g.uniform(-35,35),g.uniform(0,360)],degrees=True).as_matrix();R=RR.from_euler('y',g.uniform(0,360),degrees=True).as_matrix()@RR.from_euler('x',g.uniform(60,115),degrees=True).as_matrix();m,r=put_(BM_,R,(x,y,z),s*g.uniform(.88,1.1));M.append(m);A.append(r+np.array([10*i,0,0]))
    return cat(*M),np.concatenate(A)
def beantex(d,nmz=('beans',)):
    im=d['im'];nm=np.array(d['names']+[''])[d['pid']];A=d['A'];h,w=im.shape[:2];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];k=np.isin(nm,nmz);i=np.round(A[...,0]/10);x=A[...,0]-10*i;y,z=A[...,1],A[...,2];v=.09+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.27*d['ac']+.40*np.clip(d['N']@HH,0,1)**34;t=((i*7919)%5)/5.;v=v-.02+.07*(t-.5)+.035*vn(np.stack([x,y,z+i],-1),7,3);wr=np.abs(vn(np.stack([x*1.4,y*3,z*2+i],-1),3.2,9));v=v-.05*(wr<.07)
    PA=[hx('1e1206 3a240c 5c3c16 7e5822 a07634 bf964a d8b46a ecd298 faeccc fffbea'),hx('1e0e06 3e1c0c 623016 864822 a86434 c4844c daa46e ecc69c faE6cc fffaee'.lower()),hx('181606 302c0c 4c4814 6c6620 8c8834 aaa64e c6c270 dedc9c f2f0cc fffff0')]
    for j,p in enumerate(PA):q=k&((i*31%3)==j);im[q]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][q]
    hl=k&(x>.80)&(np.abs(z)<.10)&(np.abs(y-.06)<.30);im[hl]=(26,12,8);im[d['e']&k]=(34,14,8);return d
def scene_(P,cam,w,h,aon=None):
    d=render(P,cam,w,h,aon=AO if aon is None else aon,aol=.35,edge=.03,line=(22,10,16));return beantex(d)
def bowlg():return lat([(.45,-.06),(.50,-.05),(.52,.02),(.80,.16),(.98,.42),(1.04,.60),(1.07,.62),(1.04,.65),(1.0,.62),(.93,.44),(.76,.21),(.001,.12)],90)
Q['oil']=hx('2a1404 5a340a 8a5a14 b88424 daae3c f0d264 fcf0a8');Q['lem']=hx('6a5408 a08410 d4b41c f4dc3c fcf070 fffcc0 ffffee');Q['pars']=hx('08280e 104218 1c6426 2e8a36 4cb04c 84d470 c4f0a4')
def bowltex(d):
    im=d['im'];nm=np.array(d['names']+[''])[d['pid']];X=d['X'];r=np.hypot(X[...,0],X[...,2]);a=np.arctan2(X[...,2],X[...,0]);k=nm=='bowl';b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];v=.09+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.27*d['ac'];p=hx('30344a 666e8c 9aa2ba c4cad8 e2e6ec f6f7f8 ffffff')
    y=X[...,1];out=(r>.80)&(d['N'][...,1]<.75);w=k&((np.abs(y-.50)<.022)|((np.abs(y-.36)<.075)&(np.abs(((a*13/np.pi)%1)-.5)<.5-(np.abs(y-.36)/.075)*.5)));im[w]=p[np.clip(np.floor(np.clip(v+.1,0,.999)*7+b*.8),0,6).astype(int)][w];w=k&(np.abs(r-.88)<.022)&(y<.5)&(d['N'][...,1]>.2);im[w]=p[np.clip(np.floor(np.clip(v+.1,0,.999)*7+b*.8),0,6).astype(int)][w]
    k=nm=='lemon';A=d['A'];q=np.hypot(A[...,0],A[...,1]);t=np.arctan2(A[...,1],A[...,0]);f=k&(np.abs(A[...,2])>.9);w=f&((q>.86)|(np.abs((t*4/np.pi)%1-.5)>.44)|(q<.08));im[w]=(255,252,222);return d
def bowls():
    cam=camera(0,40,118,(0,.30,0));o=[]
    for i,(n,l) in enumerate(((150,1.),(105,.72),(66,.42),(26,.12),(5,.0))):
        m,A=pile(n,l,4+i);P=[(bowlg(),None,Q['bowl'],'gloss','bowl'),(m,A,Q['bean'],'x','beans'),(lat([(.001,.17+.18*l),(.62+.18*l,.18+.18*l)],50),None,Q['oil'],'gloss','oil')]
        if i<3:
            g=np.random.default_rng(2);top=.36+.30*l;P.append((cat(*[ball((g.uniform(-.55,.55),top-.05+.14*g.random()-.15*0,g.uniform(-.5,.5)),(.050,.012,.028)) for _ in range(16)]),None,Q['pars'],'x','pars'))
        d=bowltex(scene_(P,cam,280,230));o.append(grab(d))
    # lemon wedge round
    c=trimesh.creation.cylinder(radius=1.,height=2.,sections=50);v=np.asarray(c.vertices)
    R=RR.from_euler('xyz',[-62,18,0],degrees=True).as_matrix();lm=trimesh.Trimesh((v*np.array([.26,.26,.045]))@R.T,flat(c).faces if 0 else c.faces,process=False)
    f=flat(c);fv=np.asarray(f.vertices);lm=trimesh.Trimesh((fv*np.array([.26,.26,.045]))@R.T,f.faces,process=False);d=bowltex(render([(lm,fv,Q['lem'],'x','lemon')],camera(0,40,118,(0,0,0)),90,90,aon=AO,aol=.3,edge=.03));o2=grab(d)
    W1('bowls',dict(b=o,lem=o2));show_([o[i] for i in(0,1,2,3,4)]+[o2],'bowls',(140,30,40),1.2)
def spoonP(load=1.):
    """side view, bowl of the spoon at the right end, handle to the lower left"""
    z=np.linspace(0,1,24);H0=tubeP([(-2.5+2.15*u,-.55+.58*u+.10*math.sin(u*3.1),0) for u in z],[.085-.04*u for u in z],12);e=icosphere(4);v=np.asarray(e.vertices).copy();u=v[:,1]>-.02;v[:,1]=np.where(u,-.02-(1-np.hypot(v[:,0],v[:,2])**2)*.55,v[:,1]);v*=np.array([.56,.26,.40]);s=trimesh.Trimesh(v+np.array([.12,.06,0]),e.faces,process=False);P=[(cat(H0,s),None,Q['steel'],'gloss','spoon')]
    if load>0:
        M=[];A=[]
        for i,(x,y,zz,a,c,t) in enumerate(((-.14,.10,.10,80,20,.18),(.20,.09,.16,95,-30,.18),(.46,.10,.0,85,60,.17),(.12,.12,-.14,90,110,.18),(.06,.30,.06,70,10,.19),(.32,.27,-.02,105,75,.18),(.18,.45,.04,60,-20,.17))[:int(round(7*load))]):m,r=put_(BM_,RR.from_euler('yx',[c,a],degrees=True).as_matrix(),(x,y,zz),t*1.15);M.append(m);A.append(r+np.array([10*i+30,0,0]))
        P.append((cat(*M),np.concatenate(A),Q['bean'],'x','beans'))
    return P
def spoon():
    o={}
    for n,l,p in(('full',1.,14),('mid',.45,14),('empty',0.,14)):o[n]=grab(scene_(spoonP(l),camera(0,p,58,(-.9,0,0)),220,120))
    W1('spoon',o);show_(list(o.values()),'spoon',(40,110,120),1.5)
def bigbean():
    o=[]
    for i in range(12):
        R=RR.from_euler('xyz',[20,360*i/12,-18],degrees=True).as_matrix();m,r=put_(BM4,R,(0,0,0),1.);o.append(grab(scene_([(m,r+np.array([20,0,0]),Q['bean'],'x','beans')],camera(0,0,62,(0,0,0)),150,150)))
    W1('bean',o);show_(o[::3],'bean',(40,30,60),1.2)
Q['iron']=hx('0e141e 1c2634 2e3c4e 44566c 5e728a 7c92a8 9eb2c4 c2d2de e2ecf2 ffffff')
def key():
    t=np.linspace(0,2*np.pi,60);bow=tubeP([(.0+.42*np.cos(a),1.15+.42*np.sin(a),0) for a in t],.105,14);b2=tubeP([(0,1.15-.42+.0,0),(0,1.15+.42,0)],.05,10);sh=tubeP([(0,.74,0),(0,-1.45,0)],.105,18);col=cat(*[mv(lat([(.001,-.05),(.17,-.05),(.19,0),(.17,.05),(.001,.05)]),(0,y,0)) for y in(.66,.50)]);te=cat(rbox(.05,.62,-1.32,-1.12,-.06,.06,.03),rbox(.05,.50,-1.02,-.86,-.06,.06,.03),rbox(.40,.62,-1.32,-.98,-.06,.06,.03))
    m=cat(bow,sh,col,te);R=RR.from_euler('xyz',[8,-24,-28],degrees=True).as_matrix();q=trimesh.Trimesh(np.asarray(m.vertices)@R.T,m.faces,process=False);d=render([(q,None,Q['iron'],'gloss','key')],camera(0,0,112,(0,0,0)),300,430,aon=AO,aol=.4,edge=.05);v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];n=.6*vn(d['X'],3.2,4)+.4*vn(d['X'],9,7);d['v']=v.astype(np.float32);d['n']=n.astype(np.float32);o=grab(d,('v','n','e'));W1('key',o);show_([o],'key',(120,150,170),1.2)
Q['glass']=hx('1a3844 2c5866 4a7e8c 78a8b2 a8ced4 d2eaec f2fcfc ffffff');Q['cork']=hx('3a1e0c 6a3e1c 98642e bc8a4c d8b078 eed4a6 fcf0d4');Q['rust']=hx('2a0a04 561a08 8a300c bc4c14 e07024 f69a44 ffc880 ffecc4')
def bottle():
    pr=[(.001,-1.0),(.62,-1.0),(.70,-.92),(.70,.10),(.62,.34),(.30,.56),(.25,.66),(.25,.98),(.30,1.0),(.30,1.08),(.24,1.10)];g=lat(pr,70);r=lat([(.001,-.93),(.60,-.93),(.65,-.86),(.65,.02),(.50,.08),(.2,.03),(.001,.10)],60);c=lat([(.001,.92),(.22,.92),(.25,1.10),(.27,1.34),(.24,1.38),(.001,1.38)],40);cam=camera(0,8,88,(0,.17,0));o={}
    a=render([(g,None,Q['glass'],'gloss','g')],cam,200,260,aon=AO,aol=.4,edge=.05);b=render([(r,None,Q['rust'],'x','r')],cam,200,260,aon=AO,aol=.4,edge=.05);k=render([(c,None,Q['cork'],'x','c')],cam,200,260,aon=AO,aol=.4,edge=.05)
    n=vn(b['X'],16,3);im=b['im'];im[b['m']&(n>.45)]=(255,190,110);im[b['m']&(n<-.45)]=(86,24,8);nf=a['N'][...,2]
    im=np.zeros((260,200,3),np.uint8);m=a['m']|k['m'];im[k['m']]=k['im'][k['m']];bb=np.tile(B8+.5,(40,30))[:260,:200];im[a['m']]=a['im'][a['m']];
    q=b['m']&(nf>.35);im[q]=b['im'][q];hl=a['m']&(a['N']@HH>.965);im[hl]=(255,255,255)
    # two versions: with and without the cork; empty glass see-through mask
    o['full']=grab(dict(im=im,m=m));e=a['im'].copy();o['glass']=grab(dict(im=e,m=a['m'],see=a['m']&(nf>.55)&~hl),('see',));o['cork']=grab(k);W1('bottle',o);show_([o['full'],o['glass'],o['cork']],'bottle',(40,40,90),1.2)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
