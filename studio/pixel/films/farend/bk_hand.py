import sys;sys.path.insert(0,'/home/claude/px/vid/farend')
from snuff import *
import paint as PT
sl=lambda o:{k:o[k] for k in('v','m','e','red','nail','ne','a','b')}
vw=lambda o,**k:(lambda i:(i.__setitem__(~o['m'],(20,60,60)),i)[1])(PT.skin(o,**k))
FAR=((2.75,2.7,-1.),25);NEAR=((1.75,1.35,-.6),56)
def slam(flex,roll,ppm=20):
    """thumb-side view, wrist bent back, palm on the ground: image right = fingers, up = back of the hand"""
    R=np.stack([u,-n,lat]);R=R/np.linalg.norm(R,axis=1,keepdims=True)
    if np.linalg.det(R)<0:R[2]*=-1
    a=np.radians(roll);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])@R
    return HR.shot(R,tomh(np.array([0.,2.6,1.])),520/ppm/KS,300,520,18,flex=flex,curl={2:(4,6,4),3:(4,6,4),4:(4,6,4),5:(4,6,4),1:(4,4,4)},spr={2:9,3:2,4:-5,5:-12,1:0},tense=.3)
if __name__=='__main__':
    q=sys.argv[1:] or['thumb','near','slam','fist','splint'];t=time.time();S=[]
    if 'thumb' in q:
        o=[sl(hand(YV,*FAR,**tpose(k))) for k in np.linspace(0,1,8)];save('thumb',o);S+=[vw(o[0]),vw(o[-1])];print('thumb',time.time()-t,flush=True)
    if 'near' in q:
        o=[sl(hand(YV,*NEAR,press=p,**tpose(1))) for p in np.linspace(0,1,5)];save('near',o);S+=[vw(o[0]),vw(o[-1])];print('near',time.time()-t,flush=True)
    if 'pull' in q:
        o=sl(hand(YV,*NEAR,w=560,h=820,**tpose(.8)));save('pull',o);S+=[vw(o)]
    if 'slam' in q:
        o=[sl(slam(f,r)) for f,r in((-20,-8),(-48,-28),(-72,-48))];save('slam',o);S+=[vw(x,sleeve=-.55) for x in o];print('slam',time.time()-t,flush=True)
    if 'fist' in q:
        o=[sl(hand(yw,(3.6,6.2,-2.4),44,w=520,h=460,roll=rl,curl={2:(78,95,50),3:(80,95,50),4:(80,95,50),5:(80,95,50),1:(-8,-6,-10)},spr={**SPR,1:2},tense=0.)) for yw,rl in((-50,96),(-75,96),(-75,120))];save('fist',o);S+=[vw(x,glove=True) for x in o]
    if 'splint' in q:
        kw=tpose(.55);m,r,I=build(**{**kw,'tense':0.});c0=tocm(r.vertices);c=c0[r.faces].mean(1);V=tocm(m.vertices);N_=np.asarray(m.vertex_normals);N_=np.stack([N_@lat,N_@u,-(N_@n)],-1)
        ip=np.array([5.62,7.9,-3.63]);mp=np.array([3.92,5.08,-2.23]);td=(ip-mp)/np.linalg.norm(ip-mp);thm=(c[:,0]-2.55-.12*(c[:,1]-3)>0)&(c[:,1]>2.4)&(c[:,2]<.4-.35*(c[:,0]-2.5));lon=(c-ip)@td
        sel=(c[:,1]>-8.6)&np.where(thm,lon<.15,c[:,1]<7.2);bands=[(-7.6,-6.4),(-4.3,-3.1),(-.9,.3)];st=np.zeros(len(c),bool)
        for a,b in bands:st|=(c[:,1]>a)&(c[:,1]<b)
        st|=thm&(lon>-2.0)&(lon<-1.0);st|=(~thm)&(c[:,1]>4.1)&(c[:,1]<5.1)
        W0=trimesh.Trimesh(V+N_*.27,r.faces,process=False);trimesh.smoothing.filter_laplacian(W0,lamb=.5,iterations=5);pad=trimesh.Trimesh(W0.vertices,r.faces[sel],process=False);pad.remove_unreferenced_vertices()
        BL=hx('0a1226 13203e 1e3258 2c4a7a 3c659c 5283ba 72a2d0 98c0e2 bcd8ee dceaf6 f6fbff');WT_=hx('30344a 4a5068 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff ffffff')
        d=ren([('pad',pad,WT_)],nview(YV,0),*FAR,bump=.6,edge=.25);X=d['X']@nview(YV,0).T;yy=X[...,1]+.10*X[...,0];K=np.zeros(d['m'].shape,bool)
        off=(X[...,0]<3.05)&(yy>5.35)&d['m'];d['m']=d['m']&~off;K&=False;tp=d['m']&np.roll(off,2,0)
        for a,b in((-6.6,-5.5),(-3.7,-2.6),(-.9,.2)):K|=(yy>a)&(yy<b)
        T=np.array([.62,.78]);T/=np.linalg.norm(T);s_=(X[...,0]*T[0]+X[...,1]*T[1]);K|=(X[...,0]>4.3+.0*s_)&(s_>7.6)&(s_<8.5)
        K&=d['m'];ix=np.clip(np.floor(np.clip(d['v']*.95+.02,0,.99)*11+PT.bb(*K.shape)*.7),0,10).astype(int);d['im'][K]=BL[ix][K];e=K&~(np.roll(K,1,0)&np.roll(K,-1,0)&np.roll(K,1,1)&np.roll(K,-1,1));d['im'][e]=(12,22,56);sdw=np.roll(K,3,0)&~K&d['m'];d['im'][sdw]=(d['im'][sdw]*.72).astype(np.uint8);e2=d['m']&~cv2.erode(d['m'].astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);d['im'][e2]=(24,28,48);save('splint',dict(im=d['im'],m=d['m'],y=(d['X'][...,1]).astype(np.float32),x=d['X'][...,0].astype(np.float32),hand=sl(hand(YV,*FAR,**{**kw,'tense':.0}))));o=vw(pickle.load(open(A_+'splint.pkl','rb'))['hand']);o[d['m']]=d['im'][d['m']];S+=[o]
    png(S,'hands.png',1)
