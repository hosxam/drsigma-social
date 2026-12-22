"""womb, tubes and ovaries: real uterus mesh stood upright, tubes grown from its own stubs"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
D='/home/claude/px/vid/stucktraveller/a/'
def curve(P,n=80,s=2.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(s,0),mode='nearest')
def tube(P,ra,n=18,cap=True,flare=None):
    P=np.asarray(P,float);ra=np.broadcast_to(ra,len(P));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);up=np.array([0,0,1.]);V=[];F=[]
    for p,t,r in zip(P,T,ra):
        a=np.cross(up,t);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a)
        for j in range(n):q=2*np.pi*j/n;V.append(p+r*(a*np.cos(q)+b*np.sin(q)))
    for i in range(len(P)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    if cap:
        for i,s in((0,1),(len(P)-1,-1)):
            V.append(P[i]);c=len(V)-1
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F.append([c,b,a] if s>0 else [c,a,b])
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);return m
def sph(c,r,rot=0,sub=4,bump=0,seed=1):
    m=trimesh.creation.icosphere(sub,1.);v=m.vertices*(1+bump*vn(m.vertices*.05,90,seed)[:,None]);a=np.radians(rot);v=v*r;v=v@np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]);return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
CU=np.array([-.0125,.036,-.056]);_a=np.radians(-58)
def up(v):
    """stand the anteverted womb upright so the front view shows its real pear shape"""
    v=np.asarray(v)-CU;y,z=v[:,1]*np.cos(_a)-v[:,2]*np.sin(_a),v[:,1]*np.sin(_a)+v[:,2]*np.cos(_a);return np.stack([v[:,0],y,z],1)*1.12+np.array([.005,.072,-.030])
CR,CL_=np.array([-.0217,.0892,-.0254]),np.array([.0304,.0897,-.0268])
def tpath(s):
    c=CL_ if s>0 else CR;q=c-np.array([.005,0,0]);P=[(-.007*s,-.001,0),(0,0,0),(.008*s,.004,.002),(.018*s,.010,.003),(.030*s,.013,.004),(.042*s,.010,.006),(.050*s,.001,.008),(.052*s,-.011,.009),(.047*s,-.021,.010)]
    if s<0:P=[(x*.98,y*1.06+.001,z) for x,y,z in P]
    return curve(np.array(P)+c,130,2.5)
SITE=.60
def rad(g=0.,s=1):
    u=np.linspace(0,1,130);r=np.interp(u,[0,.10,.25,.45,.62,.85,.95,1],[.0042,.0030,.0027,.0040,.0056,.0060,.0066,.0088]);r=r*(1+.045*np.sin(u*62)*(u>.2));
    return r+(g*.0062*np.exp(-np.abs((u-SITE)/(.10+.03*g))**2.) if s>0 else 0)
def fimb(s,seed=3):
    P=tpath(s);c=P[-1];t=P[-1]-P[-4];t/=np.linalg.norm(t);a=np.cross([0,0,1.],t);a/=np.linalg.norm(a);b=np.cross(t,a);r=np.random.default_rng(seed);o=[]
    for i in range(13):
        q=2*np.pi*i/13+r.uniform(-.1,.1);d=a*np.cos(q)+b*np.sin(q);L=r.uniform(.010,.016);w=r.uniform(-1,1);e=np.cross(t,d)
        K=[c+d*.0068-t*.003,c+d*.0088+t*.002,c+d*(.0088+L*.42)+t*L*.30+e*w*.002,c+d*(.0088+L*.55)+t*L*.72-e*w*.003,c+d*(.0088+L*.42)+t*L*1.02+e*w*.004];o.append(tube(curve(K,26,1.2),np.linspace(.0029,.0013,26)*(1+.12*np.sin(np.arange(26)*1.3)),9))
    return trimesh.util.concatenate(o)
def ovary(s):
    c=np.array([.005+s*.0555,.0705,-.026]);return sph(c,(.0155,.0092,.0095),-24*s,5,.05,5+s)
def lig(s):
    a=np.array([.005+s*.018,.078,-.030]);b=np.array([.005+s*.0445,.0735,-.027]);return tube(curve([a,(a+b)/2+[0,-.003,0],b],24,1),.0022,10)
def knob(g):
    P=tpath(1);i=int(SITE*129);c=P[i];t=P[i+3]-P[i-3];t/=np.linalg.norm(t);n=np.array([-t[1],t[0],0]);a=np.degrees(np.arctan2(t[1],t[0]));R=.0056+.0098*g
    return sph(c+n*.0030*g+np.array([0,0,.001]),(R*1.24,R*1.0,R),-a,5,.02,9)
def layers(g=0.):
    O._C['kitU']=[('tubeL',tube(tpath(1),rad(g,1),30)),('tubeR',tube(tpath(-1),rad(0,-1),30)),('fimL',fimb(1)),('fimR',fimb(-1,8)),('ovL',ovary(1)),('ovR',ovary(-1)),('lgL',lig(1)),('lgR',lig(-1))]+([('tubeB',knob(g))] if g>.02 else [])
    return [('uterus','.',UT,'wet',up),('kitU','tube',TB,'wet'),('kitU','fim',FM,'wet'),('kitU','ov',OV,'lobe'),('kitU','lg',LG,'smooth')]
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff')
TB=hx('2c0a22 54142e 82263e ac3e4c cc5c5c e27e70 f2a48a fcc8aa ffe2cc fff4e8 ffffff')
FM=hx('34082a 621236 922444 bc3c54 dc5c64 f0827a fcaa94 ffccb4 ffe6d6 fff8f0 ffffff')
OV=hx('342420 5e443a 8a6a56 b08e72 ccac8c e0c6a6 f0dcc0 faeeda fffaf0 ffffff ffffff')
LG=hx('30141c 5a2c30 885048 b07860 cc9a7c e2ba9a f2d6ba fceada fffaf2 ffffff ffffff')
BN=hx('0a1626 10243a 183450 224868 305e80 447898 6094ae 84b0c2 aecbd6 d6e4ea f4fafc')
def bulge(d,g,k):
    """the swollen piece: stretched thin, dusky, with fine vessels over it"""
    if g<=.02:return d
    im=d['im'].astype(float);P=d['P'];t=(d['pid']==d['names'].index('tubeL'))|(d['pid']==d['names'].index('tubeB'));c=tpath(1)[int(SITE*129)];r=np.linalg.norm(P-c,axis=-1);R=.006+.0125*g;w=np.clip(1-(r-R*.55)/(R*.95),0,1)*t*np.clip(g*1.5,0,1);G=(im@np.array([.3,.59,.11]))[...,None]/255.
    h,wd=t.shape;pal=hx('1c0418 3c0a28 641436 8e2444 b43c50 d45e5e ee8a78 fcbca0 ffe6d2');q=pal[np.clip(np.floor(np.clip(G[...,0]*.92,0,.99)*9+np.tile(B8,(h//8+1,wd//8+1))[:h,:wd]*.8),0,8).astype(int)];b=(np.tile(B8+.5,(h//8+1,wd//8+1))[:h,:wd]<w);im[b]=q[b]
    n=vn(P,150,31)+.5*vn(P,330,8);L=(np.abs(n)<.055*(1 if k>3000 else 1.8))&(w>.45);im[L]=im[L]*.35+np.array([120,8,30])*.65;L=(np.abs(n-.42)<.03)&(w>.5);im[L]=im[L]*.5+np.array([255,120,110])*.5;d['im']=np.clip(im,0,255).astype(np.uint8);return d
def mk(d):return dict(im=d['im'],m=d['m'],view=d['view'],site=[float(x) for x in d['pix'](tpath(1)[int(SITE*129)])],tp=np.stack(d['pix'](tpath(1)),1),tr=np.stack(d['pix'](tpath(-1)),1),pid=d['pid'].astype(np.int8),z=d['P'][...,2].astype(np.float16))
VWS=dict(wide=dict(cen=[.005,.066,-.03],ext=.335*520/300),med=dict(cen=[.022,.073,-.03],ext=.150*520/300),close=dict(cen=[.074,.090,-.02],ext=.074*520/300))

if __name__=='__main__':
    import time;t0=time.time();A=sys.argv[1:]
    if 'test' in A:
        o=[]
        for n,g in(('wide',1),('med',1),('close',.45),('close',1.)):
            d=bulge(sprite(layers(g),300,520,aon=10,**VWS[n],yaw=0,pitch=0),g,520/VWS[n]['ext']);o.append(d);print(n,time.time()-t0)
        show(o,'/tmp/st/u.png',k=1.5)
    if 'bake' in A:
        out={}
        for n in VWS:
            b=sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],300,520,aon=14,**VWS[n],yaw=0,pitch=0);out[n+'_b']=dict(im=b['im'],m=b['m'])
            out[n]=[mk(bulge(sprite(layers(g),300,520,aon=16,**VWS[n],yaw=0,pitch=0),g,520/VWS[n]['ext'])) for g in ([0] if 0 else np.linspace(0,1,7 if n!='wide' else 3))];print(n,time.time()-t0,flush=True)
        pickle.dump(out,open(D+'anat.pkl','wb'))
    if 'grow' in A:
        def gr(k):
            def f(v):
                v=up(v);y0=.050;q=np.clip((v[:,1]-y0)/.012,0,1);q=q*q*(3-2*q);x=v[:,0]-.005;y=v[:,1]-y0;z=v[:,2]+.03;H=y.max();c=np.clip(y/H,0,1);R=.062+.052*k;Hh=.055+.245*k;ph=c*np.pi;w=k**.6
                r=np.hypot(x,z)+1e-6;pr=.0135+(.030+.080*k)*np.sin(np.clip(c,0,1)**.80*np.pi)**.75;ro=.0135+.0135*np.sin(np.clip(c,0,1)**.8*np.pi)
                s=1+(pr/ro-1)*q*w;X=.005+x*s;Y=np.where(y>0,y0+y*(1+(Hh/.055-1)*w),v[:,1]);Z=-.03+z*s+.05*k*np.sin(c*np.pi);return np.stack([X,Y,Z],1)
            return f
        V=dict(cen=[.005,.150,-.02],ext=.40*520/300);b=sprite([('pelvis','(?i)compact|sacrum|coccyx',BN,'bone')],300,520,aon=14,**V,yaw=0,pitch=0);o=[]
        for k in np.linspace(0,1,10):
            d=sprite([('uterus','.',UT,'wet',gr(k))],300,520,aon=12,**V,yaw=0,pitch=0);o.append(dict(im=d['im'],m=d['m']))
        pickle.dump(dict(b=dict(im=b['im'],m=b['m']),g=o),open(D+'grow.pkl','wb'));show([o[0],o[4],o[9],b],'/tmp/st/grow.png',k=1.2)
        a=pickle.load(open(D+'anat.pkl','rb'));q=[]
        for n in VWS:
            im=np.zeros((520,300,3),np.uint8);im[:]=(8,20,34);x=a[n+'_b'];im[x['m']]=x['im'][x['m']];x=a[n][-1];im[x['m']]=x['im'][x['m']];q.append(dict(im=im,m=np.ones((520,300),bool)));print(n,x['site'])
        show(q,'/tmp/st/an.png',k=1.4)
