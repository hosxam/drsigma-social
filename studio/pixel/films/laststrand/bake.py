from geo import *
A=HERE+'a/';WH=sys.argv[1:] or ['front','turn','shift','side','side0','xray'];t0=time.time()
def sv(n,o):pickle.dump(o,open(A+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def two(cam,ORG=ORG,FL=FL):
    """bones+organs, and organs alone; where a bone hides an organ is kept so it can be ghosted"""
    a=sprite(BONE+ORG+FL,**cam);b=sprite(ORG+FL,**cam);f=(a['pid']==0)&b['m'];ip=lambda q:tuple(map(float,a['pix'](np.array(q))))
    return dict(im=a['im'],m=a['m'],org=b['im'],hid=f,pid=a['pid'].astype(np.int8),opid=b['pid'].astype(np.int8),ip=ip)
def cl_(d):d=dict(d);d.pop('ip');return d
TOP=[ORG[0],ORG[3]]                                   # bladder and its two inflow tubes only
if 'front' in WH:
    o=[]
    for s in(0,.10,.22,.40,.60,.80,1.0,1.14):
        setup(1.,s,0,0.,up=.010*max(0,s-.12)/.88 if s>.12 else 0,tear=0);d=two({**FRONT,'ext':.36,'cen':(.004,.045,-.02),'aon':14},TOP,[]);d['tube']=d['ip']((0,-.029+.004*s,-.002));d['bl']=d['ip']((0,.07,.04));d['crk']=[d['ip'](q) for q in((-.040,.012,.03),(-.036,-.012,.012),(.045,.10,-.02))];o.append(cl_(d))
    sv('front',o);show([dict(im=x['im'],m=x['m']) for x in o[::2]]+[dict(im=o[-1]['org'],m=o[-1]['opid']>=0)],HERE+'w/front.png',k=1)
if 'turn' in WH:
    o=[]
    for i in range(18):
        u=i/17;setup(1.,.12,0,0,up=0);d=two(dict(w=300,h=520,ext=.36-.05*u,cen=(.004,.045-.02*u,-.02),yaw=-34+30*u,pitch=52-22*u,aon=10,aol=.04),TOP,[]);d['path']=[d['ip'](q) for q in curve([(0,.012,-.004),(0,-.012,-.004),(0,-.030,-.0025),(0,-.0485,.001)],20,1)];d['bl']=d['ip']((0,.07,.04));o.append(cl_(d))
    sv('turn',o);show([dict(im=x['im'],m=x['m']) for x in o[::4]],HERE+'w/turn.png',k=1)
if 'shift' in WH:
    o=[]
    for s in(.12,.22,.40,.60,.80,1.0,1.14):setup(1.,s,0,0.,up=.010*max(0,s-.12)/.88);d=two(dict(w=300,h=520,ext=.345,cen=(.004,.035,-.02),yaw=-12,pitch=48,aon=12,aol=.04),TOP,[]);d['crk']=[d['ip'](q) for q in((-.040,.012,.03),(.045,.10,-.02))];o.append(cl_(d))
    sv('shift',o);show([dict(im=x['im'],m=x['m']) for x in o[::2]],HERE+'w/shift.png',k=1)
if 'side0' in WH:
    o=[]
    for i in range(8):
        setup(1.,0,1,up=0);d=two({**SIDE,'aon':12,'yaw':-74-22*i/7,'pitch':7-7*i/7});d['path']=[d['ip'](q) for q in curve([(0,.014,-.004),(0,-.012,-.004),(0,-.030,-.0025),(0,-.0425,-.0005)],24,1)];d['bl']=d['ip']((0,.066,.05));d['bone']=d['ip']((-.01,.020,.030));o.append(cl_(d))
    sv('side0',o);show([dict(im=x['im'],m=x['m']) for x in o[::3]],HERE+'w/side0.png',k=1)
if 'side' in WH:
    o=[]
    for f in(1.06,1.0,.93,.84,.74,.64,.54,.44,.34,.26):
        setup(f,0,1,up=.006,tear=.0042);d=two({**SIDE,'aon':14});d['tear']=d['ip']((0,-.0265,-.002));d['bl']=d['ip']((0,.066,.05));d['ct']=d['ip']((0,.070,.02));o.append(cl_(d))
    sv('side',o);show([dict(im=x['im'],m=x['m']) for x in o[::3]],HERE+'w/side.png',k=1)
if 'xray' in WH:
    w,h=600,1040;ext=.36;c=np.array([.004,.045,-.02]);s=h/ext;r=np.random.default_rng(1)
    def th(m,_=0):
        v=(m.vertices-c);X=v[:,0]*s+w/2;Y=h/2-v[:,1]*s;Z=v[:,2];T=np.zeros((h,w))
        for f in m.faces:
            x,y,z=X[f],Y[f],Z[f];a=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(a)<1e-9:continue
            x0,x1,y0,y1=max(0,int(np.ceil(x.min()))),min(w-1,int(np.floor(x.max()))),max(0,int(np.ceil(y.min()))),min(h-1,int(np.floor(y.max())))
            if x1<x0 or y1<y0:continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+1e-5,np.arange(y0,y1+1)+1e-5);l1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/a;l2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/a;k=(l1>=0)&(l2>=0)&(l1+l2<=1);T[y0:y1+1,x0:x1+1]-=np.sign(a)*k*(z[0]+l1*(z[1]-z[0])+l2*(z[2]-z[0]))
        return gaussian_filter(T,.8)
    P=setup(1.,1.,0,0,up=.010);B=th(O._C['l_bone'][0][1],5000000);sp=0
    for n,m in O._load('pelvis'):pass
    L=th(O._C['l_bl'][0][1],1500000);print(B.min(),B.max(),L.max())
    f=lambda q:((np.asarray(q)[:,0]-c[0])*s/2+150,260-(np.asarray(q)[:,1]-c[1])*s/2);x,y=f(P);sv('xray',dict(B=B.astype(np.float32),L=L.astype(np.float32),px=x,py=y))
    v=np.clip(B/.07,0,1);cv2.imwrite(HERE+'w/xr.png',(v*255).astype(np.uint8))
