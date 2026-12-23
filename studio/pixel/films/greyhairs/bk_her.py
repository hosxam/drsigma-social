"""the teacher: long violet dress, ivory hijab, books held to her side"""
from her_geo import *
OUT='/home/claude/px/vid/greyhairs/'
Q['terra']=hx('16062a 260c44 3a1660 50247e 68369a 824eb4 9c6ac8 b68ad8 ceaee6 e6d2f2 f8f0fc')
CH=hx('0a0a10 1a1a26 2b2b3a 3f3f52 5a5a70 7e7e94 a8a8ba')
BK1=hx('3a0c0c 6a1818 982828 c23c38 e05c50 f08474 f8b0a0 fcd4c8 ffffff');BK2=hx('0a2c30 145058 20767c 34989a 5cb8b4 90d4cc c4ece4 ffffff')
def frame_(p,yaw=-62,w=300,h=360,ext=2.02,aon=12,arm=1.,cen=(0,.02,0),P=None):
    a=math.sin(2*math.pi*p);P=P or dict(rroot=(1,0,0),neck=(2,0,0),shL=(-8+2*a,0,-8),elL=(-78,-22,0),shR=(-24*a*arm,0,13),elR=(-22,0,0),root=(0,.02+.012*abs(math.cos(2*math.pi*p)),0));M=mother(P,p,1.)
    f=poser(P);s=.95;bx=[]
    for i,(pl,dy) in enumerate(((BK1,0),(BK2,.0),(Q['cream'],0))):
        m=rbox(.085+i*.034,.115+i*.034,.185,.45-.02*i,.10,.31,.006,2);v=m.vertices*np.array([.9,1,1])*s+np.array(P.get('root',(0,0,0)));bx.append((trimesh.Trimesh(v,m.faces,process=False),None,pl,'x','bk%d'%i))
    ph=[]
    for sd in(1,-1):
        q=math.sin(2*math.pi*p)*sd;m=ball((sd*.075,-.812+.02*max(0,-q),.05+.17*q),(.042,.036,.120));ph.append((m,None,CH,'x','shoe'))
    cam=dict(R=nview(yaw,4),c=np.array(cen,float),ppm=h/ext);d=render(M+bx+ph,cam,w=w,h=h,aon=aon,aol=.12,edge=.02);faceit(d,1.,0.,who='fskin');q=f(np.array([[0,.17,-.03]]*3),'h_x')[0];z=proj(cam,q,w,h);return dict(im=np.clip(d['im'].astype(float)*.92,0,255).astype(np.uint8),m=d['m'],pts=dict(sp=(float(z[0]),float(z[1]))))
if __name__=='__main__':
    t=time.time()
    if sys.argv[1]=='t':
        o=[frame_(p,aon=5) for p in(0,.25,.6)];cv2.imwrite(OUT+'t/her.png',cv2.resize(np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([200,150,130])) for x in o],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    else:
        o=[frame_(i/12) for i in range(12)];pickle.dump(o,open(OUT+'a/her.pkl','wb'))
    print(time.time()-t)
if sys.argv[1]!='t':
    P=dict(rroot=(0,0,0),shL=(-62,0,-6),shR=(-62,0,6),elL=(-20,0,0),elR=(-20,0,0),root=(0,0,0));M=[m for m in mother(P,None,0.)];d=render(M,dict(R=nview(-90,0),c=np.array((0,.20,.008))*.95,ppm=520/(.52*.95)),w=300,h=520,aon=10,aol=.12,edge=.02);pickle.dump(dict(im=d['im'],m=d['m']),open(OUT+'a/herg.pkl','wb'))
