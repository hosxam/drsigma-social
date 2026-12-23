"""brain scan: real level cuts through the head model (bottom to top). neck scan: bright arteries turning, with the bite out of the inner one"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/secondcoffee']
from organ import *
import organ as O,time
T0=time.time();OUT='/home/claude/px/vid/secondcoffee/a/'
SK=[x for _,x in load('hra/skinm.glb')][0]
B=[(n,m) for n,m in O._load('brain')]
S_=1180.;W0,H0=250,300
def fillsec(m,y,out):
    s=m.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
    if s is None:return
    ps=[]
    for q in s.discrete:ps.append(np.round(np.stack([W0/2-q[:,0]*-S_,H0/2-(q[:,2]-.002)*S_],1)).astype(np.int32))      # viewed from below: his left on our right, face up
    k=np.zeros((H0,W0),np.uint8);cv2.fillPoly(k,ps,1);out|=k>0
def level(y):
    z=lambda:np.zeros((H0,W0),bool);head=z();fillsec(SK,y,head);h8=head.astype(np.uint8);d=cv2.distanceTransform(cv2.morphologyEx(h8,cv2.MORPH_CLOSE,np.ones((15,15))),cv2.DIST_L2,5)
    g=z();w=z();v=z();deep=z();cb=z()
    for n,m in B:
        lo,hi=m.vertices[:,1].min(),m.vertices[:,1].max()
        if not lo<y<hi:continue
        t=w if 'white_matter' in n or 'corpus_callosum' in n or 'peduncle' in n or 'optic_rad' in n else v if 'ventricle' in n or 'aqueduct' in n else deep if re.search('putamen|caudate|thalam|pallidus|nucle|pons|medulla|midbrain|tegment|hippoc|amyg',n) else cb if 'cerebell' in n else g
        fillsec(m,y,t)
    br=g|w|deep|cb|v;br=cv2.morphologyEx(br.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;db=cv2.distanceTransform((~br).astype(np.uint8),cv2.DIST_L2,5)
    n1=gaussian_filter(np.random.default_rng(int(y*1e4)).standard_normal((H0,W0)),.8);n1/=n1.std();a=np.zeros((H0,W0));a[head]=.50;a[head&(d>5)]=.20;a[head&(d>7)&(d<=13)]=.10;a[(db<14)&head]=np.maximum(0,.10);a[br]=.46;a[g]=.42;a[cb]=.44
    a[w]=.70;a[deep]=.54;a[v]=.07;sul=br&(cv2.dilate((~br).astype(np.uint8),np.ones((3,3)))>0);a[sul]*=.7;edge=np.zeros_like(br)
    for t in(g,w,deep,cb):edge|=t&~(cv2.erode(t.astype(np.uint8),np.ones((3,3)))>0)
    a[edge&~v]*=.86;a=gaussian_filter(a,.55)+.030*n1*(a>.02);return np.clip(a,0,1).astype(np.float32),br
def cta():
    from cr_bake import tube,spl
    from bake_head import R
    o=[];P,r=R['ica'];P=np.array(P);r=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(r)),r);t=np.linspace(0,1,len(P));RR=dict(R);rn=r*(1-.62*np.exp(-((t-.115)/.055)**2));RR['ica']=(P,rn)
    # the narrow place sits against the front of the vessel: the back wall keeps its bite
    P2=P.copy();P2[:,2]+=(r-rn)*.8;RR['ica']=(P2,rn);O._C['v2']=[(k,tube(*q)) for k,q in RR.items() if k in('cca','ica','eca','fac','max','thy','mca')]
    BN=[('skinm','.','skin','skin')]
    for i in range(11):
        yaw=-90+(-34+6.8*i);kw=dict(w=300,h=420,ext=420/2500.,cen=(.034,.716,.012),yaw=yaw,pitch=0);d=sprite([('v2','.','bone','smooth')],aon=6,aol=.01,edge=.02,**kw);N=d['m'];g=(d['im']@np.array([.3,.59,.11]))/255.;q=d['pix'](np.array([P[int(.115*len(P))]]));s=sprite(BN,aon=1,edge=.05,**kw) if i in(0,) else None
        o.append(dict(g=np.where(N,.42+.58*g,0).astype(np.float32),m=N,at=(float(np.ravel(q[0])[0]),float(np.ravel(q[1])[0]))))
    return o
if __name__=='__main__':
    ys=np.linspace(.785,.893,18);D=dict(mri=[level(y) for y in ys],ys=ys);print(round(time.time()-T0,1),flush=True);D['cta']=cta();print(round(time.time()-T0,1));pickle.dump(D,open(OUT+'scan.pkl','wb'),4)
    I=[np.pad(D['mri'][i][0],((0,120),(0,2))) for i in(0,4,8,12,15,17)]+[D['cta'][i]['g'] for i in(0,5,10)];cv2.imwrite('/home/claude/px/vid/secondcoffee/t/scan.png',np.concatenate(I,1)*255)
