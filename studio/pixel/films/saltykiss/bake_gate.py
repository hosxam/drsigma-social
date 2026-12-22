"""the gate: two halves of six rods each round a pore, two lobes under it, set in a fatty membrane. k 0 shut .. 1 open"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
from organ import *
import organ as O
D='/home/claude/px/vid/saltykiss/assets_local/'
TE=hx('02201e 043a36 08564e 0e786a 1a9c86 34be9e 60d8b4 92eccc c2f8e0 e6fef2 ffffff');TE2=hx('04242e 083e4e 105c72 1c7e96 34a2b8 5cc2d2 8cdce4 b8eef0 dcfafa f4ffff ffffff')
RU=hx('1c0608 36100e 561c16 7a2c20 a0402c c05a3c d67c56 e6a07a f2c4a4 fae2d0 ffffff');RU2=hx('1e1014 38222a 543842 72525c 907078 ac9094 c4acae d8c8c8 eae0de f8f4f2 ffffff')
LI=hx('1c1230 30204c 48326c 64488c 8262aa a082c2 bca4d6 d4c4e6 e8def2 f6f2fa ffffff');TA=hx('2a1218 442028 64323a 86484c a86460 c48478 dba694 ecc6b2 f8e2d2 fff4ea ffffff')
def tube(P,r,n=10):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False);rr=np.broadcast_to(r,(len(P),))[:,None,None];V=(P[:,None]+rr*(np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])).reshape(-1,3);k=len(P);F=[]
    for i in range(k-1):
        for j in range(n):q,w=i*n+j,i*n+(j+1)%n;F+=[(q,w,q+n),(w,w+n,q+n)]
    return trimesh.Trimesh(V,np.array(F),process=False)
ico=trimesh.creation.icosphere(subdivisions=3)
cat=trimesh.util.concatenate
# rods of one half: (x from the pore, z, lean)
RODS=[(.20,-.62,.02),(.24,.10,.0),(.62,-.55,.06),(.66,.32,.05),(1.04,-.25,.10),(1.02,.50,.10)]
def half(sd,k,bad=False):
    hs=[];L=[];ends=[]
    for i,(x,z,ln) in enumerate(RODS):
        s=np.linspace(0,1,230);ph=s*2*np.pi*8+i
        # shut: inner rods lean over the pore at the top ; open: stand apart
        gap=lp(.0,.40,k);pin=(1-k)*(-.17 if i<2 else -.05)
        cx=x+gap+pin*np.exp(-((s-.30)/.26)**2)+ln*2*np.abs(s-.5)+.05*np.sin(s*5+i)
        y=1.42-2.75*s
        if bad:cx=cx+(.10*np.sin(s*9+i*2))-(.06 if i<2 else 0);
        c=np.stack([sd*cx,y,z+0*s],1);rad=.185;p=c+np.stack([rad*np.cos(ph),0*ph,rad*np.sin(ph)],1)
        if bad and ((sd>0 and i==1) or (sd<0 and i==3)):
            m=115;q=p[m+14:]+np.array([sd*.26,-.10,.12]);hs+=[tube(p[:m-6],.088),tube(q,.088)]
        else:hs.append(tube(p,.088))
        ends.append((c[0],c[-1]))
    cv=lambda a,b,d:[a*(1-u)**2+2*u*(1-u)*((a+b)/2+np.array(d))+b*u*u for u in np.linspace(0,1,22)]
    for i,j,top in((0,1,1),(2,3,1),(4,5,1),(1,2,0),(3,4,0)):
        e=0 if top else 1;L.append(tube(cv(ends[i][e],ends[j][e],(0,.55 if top else -.45,.1)),.075))
    r=np.random.default_rng(5);P=[];xc=lp(.86,.62,k);yc=-2.15-(.0 if not bad else .06*sd)
    for a in range(46):
        u=r.standard_normal(3);u/=np.linalg.norm(u);P.append(trimesh.Trimesh(ico.vertices*r.uniform(.17,.25)+np.array([sd*xc,yc,.1])+u*np.array([.50,.44,.46]),ico.faces,process=False))
    P.append(trimesh.Trimesh(ico.vertices*np.array([.55,.5,.5])+np.array([sd*xc,yc,.1]),ico.faces,process=False))
    L.append(tube(cv(ends[1][1],np.array([sd*xc,yc+.4,.2]),(0,-.1,.2)),.075));L.append(tube(cv(ends[5][1],np.array([sd*(xc+.3),yc+.3,.2]),(0,-.1,.2)),.075))
    return cat(hs),cat(L),cat(P)
lp=lambda a,b,k:a+(b-a)*k
def memb():
    r=np.random.default_rng(3);b=trimesh.creation.icosphere(subdivisions=2);H_=[];T_=[]
    for row,z in enumerate((-1.2,-.7,-.2,.3)):
        for x in np.arange(-5.2,5.3,.44):
            x+=.22*(row%2)+r.uniform(-.04,.04)
            if abs(x)<1.80 and z>-1.0:continue
            for s in(1,-1):
                y=s*(1.02+r.uniform(-.05,.05));H_.append(trimesh.Trimesh(b.vertices*.22+np.array([x,y,z]),b.faces,process=False))
                for e in(-.08,.08):yy=np.linspace(y-s*.15,s*.08,10);T_.append(tube(np.stack([x+e+.05*np.sin(yy*9+x*5+e*30),yy,z+0*yy],1),.045,6))
    return cat(H_),cat(T_)
K=dict(w=300,h=300,ext=6.4,cen=(0,-.55,0),yaw=0,pitch=9,aon=16,aol=.5,edge=.012)
def shot(k,bad=False,mem=False,**kw):
    A=half(1,k,bad);B=half(-1,k,bad);O._C['g_h']=[('g_h',cat([A[0],B[0]]))];O._C['g_l']=[('g_l',cat([A[1],B[1]]))];O._C['g_p']=[('g_p',cat([A[2],B[2]]))];p1,p2=(RU,RU2) if bad else (TE,TE2)
    d=sprite([('g_h','.',p1,'cartilage'),('g_l','.',p2,'cartilage'),('g_p','.',p2,'smooth')],**dict(K,**kw));return d['im'],d['m']
if __name__=='__main__':
    H_,T_=memb();O._C['g_m']=[('g_m',H_)];O._C['g_t']=[('g_t',T_)];m=sprite([('g_m','.',LI,'cartilage'),('g_t','.',TA,'x')],**K);o=dict(mem=(m['im'],m['m']))
    ks=[0,1] if sys.argv[1]=='t' else np.linspace(0,1,8)
    o['g']=[shot(k) for k in ks];o['bad']=shot(0,True)
    if sys.argv[1]!='t':
        o['fix']=[]
        for k in np.linspace(0,1,8):o['fix'].append(shot(k,False))
        o.pop('fix');pickle.dump(o,open(D+'gate.pkl','wb'))
    q=[]
    for a in (o['g'][0],o['g'][-1],o['bad']):
        x=np.full((300,300,3),(40,20,50),np.uint8);x[o['mem'][1]]=o['mem'][0][o['mem'][1]];x[a[1]]=a[0][a[1]];q.append(x)
    cv2.imwrite('/tmp/sk/g.png',cv2.resize(np.concatenate(q,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
