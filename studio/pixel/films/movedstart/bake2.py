from bake import *
from bake import _sp
from scipy.spatial.transform import Rotation as RR
def lathe(prof,n=72,sq=0.):
    V=[];F=[]
    for r,z in prof:
        for a in np.linspace(0,2*np.pi,n,endpoint=False):
            e=(np.abs(np.cos(a))**4+np.abs(np.sin(a))**4)**(-.25) if r>.45 else 1;V.append((r*np.cos(a)*(1+(e-1)*sq),r*np.sin(a)*(1+(e-1)*sq),z))
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);return m
def box(a,b):
    a,b=np.array(a),np.array(b);m=trimesh.creation.box(extents=b-a);m=trimesh.Trimesh(m.vertices+(a+b)/2,m.faces,process=False);return m.subdivide().subdivide()
def mv(m,d):return trimesh.Trimesh(m.vertices+np.array(d),m.faces,process=False)
TEAL=hx('04181c 08282e 0e3e46 165a62 22787e 369698 58b2b0 86ccc6 b4e2da daf4ee ffffff')
def ct():
    # gantry axis = z, isocentre 0,0,0 ; floor at -1.0
    g=lathe([(.36,-.20),(.40,-.25),(.80,-.25),(.88,-.17),(.88,.17),(.80,.25),(.40,.25),(.36,.20),(.36,-.20)],72,.75);O._C['ct_g']=[('ct_g',g)]
    O._C['ct_r']=[('ct_r',lathe([(.405,.252),(.425,.262),(.455,.262),(.475,.252)]))]
    O._C['ct_f']=[('ct_f',box((-.72,-1.02,-.22),(.72,-.72,.22)))]
    o=[]
    for i in range(10):
        dz=lp1(.95,.42,i/9)            # patient slides head first (towards -z)
        O._C['ct_t']=[('ct_t',box((-.21,-.235,dz-1.0),(.21,-.185,dz+1.05)))];O._C['ct_b']=[('ct_b',box((-.17,-1.02,.75),(.17,-.24,1.75)))]
        P=dict(LY,root=(0,-.06,dz));lay=[('ct_g','.',WHT,'cartilage'),('ct_f','.',WHT,'cartilage'),('ct_r','.',TEAL,'x'),('ct_t','.',BLK_,'cartilage'),('ct_b','.',WHT,'cartilage')]
        f=poser(P);d=_sp(layers(2)+lay,deform=lambda v,n:f(v,n) if n[:2]=='h_' else v,cen=(0,-.10,.62),ext=2.55,w=360,h=330,yaw=-52,pitch=12,aol=.12,aon=18);d=dress(d,P,2)
        X=d['P'];nm=np.array(d['names']+['']);o.append(dict(im=d['im'],m=d['m'],view=d['view'],z=X[...,2].astype(np.float32),man=np.char.startswith(nm[d['pid']],'h_')))
    return o
BLK_=hx('0a0c14 141824 20283a 303c54 445470 5c6e8c 7a8ca8 9caabf c0cad8 e0e6ee ffffff')
lp1=lambda a,b,k:a+(b-a)*k
def lungs():
    c=dict(cen=(.004,.500,.0),ext=.36,w=300,h=420,yaw=-6,pitch=3);t=lambda d:{a:d[a] for a in('im','m','view')};o={}
    o['lung']=t(_sp([('lung','.','lung','lung')],aon=24,**c));o['tree']=t(_sp([('bronchus','.','cart','tube'),('trachea','.','cart','cartilage')],aon=20,aol=.02,**c))
    TP=hx('1a0c10 36181c 5a2c2c 80463c a4644e c08664 d6a880 e6c6a0 f2dec0 fbf0de ffffff')
    ico=trimesh.creation.icosphere(subdivisions=5);v=ico.vertices;r=np.random.default_rng(6);o['tum']=[]
    A=r.standard_normal((40,3));A/=np.linalg.norm(A,axis=1)[:,None];amp=r.uniform(.05,.16,40);kk=r.uniform(14,60,40);B_=r.standard_normal((46,3));B_/=np.linalg.norm(B_,axis=1)[:,None]
    f=1+sum(a*np.exp(-k*(1-v@q)) for q,a,k in zip(A,amp,kk));sp=sum(.26*np.exp(-150*(1-v@q)) for q in B_)
    O._C['tm']=[('tm',trimesh.Trimesh(v*(f+sp)[:,None],ico.faces,process=False))]
    for yw in range(0,360,45):o['tum'].append(t(_sp([('tm','.',TP,'lobe')],cen=(0,0,0),ext=4.2,w=130,h=130,yaw=18*np.sin(np.radians(yw)),pitch=8*np.cos(np.radians(yw)),aon=20,aol=.5,edge=.01)))
    return o
def bust(k):
    w,h,s=300,520,1050;d=_sp(layers(k),w=w,h=h,ext=h/s,cen=(0,.665,0.),yaw=0,pitch=0,aon=24,aol=.03);X=d['P'];nm=np.array(d['names']+['']);pid=nm[d['pid']];x,y,z=X[...,0],X[...,1],X[...,2];sk=pid=='h_skinc';im=d['im'];r=np.random.default_rng(4)
    hr=pid=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.6,.55));n/=n.std();q=hr&(n>.6);im[q]=np.clip(im[q]*1.22+10,0,255).astype(np.uint8);q=hr&(n<-.7);im[q]=(im[q]*.62).astype(np.uint8)
    ax=np.abs(x);b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.788,.814])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0125)**2)<1;b=np.where(lip,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b)
    hn=gaussian_filter(r.standard_normal(hr.shape),(1.5,.5));hn/=hn.std();q=sk&(z>.012)&(ax<.0655)&(b>.06)&((hn*.24+.42)<b*.95);v=.30+.13*hn+.50*(im.mean(-1)/255);bb=np.tile(B8,(80,50))[:h,:w];im[q]=GREY[np.clip((v*10+bb*.8).astype(int),1,9)][q]
    # forehead and eye corner lines of age
    for yy,a in((.846,.9),(.858,1.)):q=sk&(np.abs(y-yy-.004*np.cos(x*42))<.0007)&(ax<.036*a);im[q]=(im[q]*.72).astype(np.uint8)
    for j in(-1,0,1):q=sk&(ax>.056)&(ax<.066)&(np.abs(y-.808-(ax-.056)*j*.55)<.0006);im[q]=(im[q]*.74).astype(np.uint8)
    D=DG[k];hh,ww=D.shape;u=(x+(.034 if k==1 else .052))/(.068 if k==1 else .104);vv=(.488-y)/.146;q=(pid=='h_bib')&(u>=0)&(u<1)&(vv>=0)&(vv<1);n=np.zeros(q.shape,bool);n[q]=D[(vv[q]*hh).astype(int),(u[q]*ww).astype(int)];im[n]=(20,24,40)
    return {a:d[a] for a in('im','m','view')}
if __name__=='__main__':
    c=ct();pickle.dump(c,open(HERE+'a/ct.pkl','wb'));l=lungs();pickle.dump(l,open(HERE+'a/lungs.pkl','wb'));b=[bust(1),bust(2)];pickle.dump(b,open(HERE+'a/bust.pkl','wb'))
    show([c[0],c[9],l['lung'],l['tree'],l['tum'][0]]+b,HERE+'t3.png')
