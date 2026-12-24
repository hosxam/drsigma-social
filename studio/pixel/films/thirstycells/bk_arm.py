"""baby's forearm, blue sleeve pushed up, a fold of skin lifted; 6 heights"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thirstycells')
exec(open('/home/claude/px/vid/thirstycells/bb_src.py').read().split("if __name__=='__main__'")[0])
OUT='/home/claude/px/vid/thirstycells/a/'
def arm(k,aon=14,sc=88):
    lo=np.array([-2.3,-1.0,-.95]);hi=np.array([2.0,1.25,.95]);n=(236,124,104);G=[np.linspace(lo[i],hi[i],n[i],dtype=np.float32) for i in range(3)];x,y,z=np.meshgrid(*G,indexing='ij')
    def cap(a,b,r1,r2):
        a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    d=smin(cap((-.95,0,0),(.0,.02,0),.36,.50),cap((.0,.02,0),(1.7,.0,0),.50,.56),.15);d+=.05*np.exp(-((x+.80)/.05)**2)                                     # wrist crease
    top=.44+.36*k;w_=.08+.62*np.clip(top-y,0,1)**1.25;ff=np.maximum(np.abs(x-.12)-w_,np.maximum(np.maximum(y-top+.9*z*z,.22-y),np.abs(z)-.30))*.62;d=gf(smin(d,ff,.16),2.6) if k>.02 else gf(d,2.6)
    # fist
    u=np.array([-1.,0,0]);l=np.array([0,1.,0]);fr=np.array([0,0,1.]);w=np.array([-.98,0,0]);s=1.75
    q=smin(cap(w,w+u*.25*s*.6,.33,.36),cap(w+u*.30*s-l*.13*s,w+u*.30*s+l*.13*s,.18*s,.18*s),.12)
    for j in range(4):
        a=w+u*.44*s+l*(-.165+.11*j)*s;b=a+fr*.15*s+u*.02;e=b-u*.17*s+fr*.03;q=np.minimum(q,np.minimum(cap(a,b,.074*s,.07*s),cap(b,e,.07*s,.06*s)))
    a=w+u*.22*s+l*.21*s;q=smin(q,cap(a,a+u*.05-l*.16*s+fr*.24*s,.075*s,.062*s),.05);d=smin(d,q,.06)
    sl=np.sqrt(y*y+z*z)-(.70+.03*np.sin(x*17+2*np.sin(y*5))+.05*np.exp(-((x-1.12)/.10)**2));sl=np.maximum(sl,1.02-x+.03*np.sin(np.arctan2(z,y)*5));sl=np.maximum(sl,-(np.sqrt(y*y+z*z)-.58))
    S=Scene();fl=np.array([1,-1,1])
    for q,i in((d,2),(sl,1)):V,F,_,_=marching_cubes(np.pad(q,1,constant_values=1.),0.,spacing=tuple((hi-lo)/(np.array(n)-1)));V=V+lo-(hi-lo)/(np.array(n)-1);S.add(V*fl,F,np.c_[V,np.zeros(len(V))],i)
    q=S.cast(R=rot(0,16),c=(-.28,-.05,0),aon=aon,aol=.5*sc,scale=sc);m,pt,A=q['m'],q['part'],q['A'];x,y,z=A[...,0],A[...,1],A[...,2];pid=np.full((H,W),255,np.uint8);n1=vn(A[...,:3],5.,3);n2=vn(A[...,:3],30.,5);n3=vn(A[...,:3],12.,7);ht=np.where(pt==1,(1.3*n3+.7*n1),.25*n2);pi=np.where(pt==1,SUIT,np.where(pt==2,SK,255));sx=(x*2.2+np.floor(y*2.2)%2*.5)%1-.5;sy=(y*2.2)%1-.5;pi[(pt==1)&(np.hypot(sx,sy)<.17)]=TRIM;hem=(pt==1)&(x<1.16);pi[hem]=TRIM
    v=light(q['N'],q['ao'],ht,0,.20,.56)+.03*n1;sp=np.clip(q['N']@HH,0,1);v+=(pt==2)*.12*sp**24;e=edges(q['P'],m,.07*sc);pid[m]=pi[m];pid[e]=OUTL;return dict(pid=pid,v=(np.clip(v,0,1)*255).astype(np.uint8))
if __name__=='__main__':
    PAL[SUIT]=hx('060e34 0c1c58 143082 1e4cb0 3470d4 5c98ec 98c2f8 d8eafe');PAL[TRIM]=hx('8a5a10 c08a24 e8b844 fad878 fdecb4 fffae4')
    o=[arm(k) for k in((0,1.) if 't' in sys.argv else np.linspace(0,1,6))]
    cv2.imwrite(OUT+'../t/arm.png',np.concatenate([np.where((d['pid']==255)[...,None],(200,150,150),color(d['pid'],d['v']/255.,PAL)).astype(np.uint8) for d in o],1)[...,::-1])
    if 't' not in sys.argv:pickle.dump(o,open(OUT+'arm.pkl','wb'))
