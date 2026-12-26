"""inside the pons: five nerve cables with cream insulation wrapped in turns; the wraps split, uncurl and fall. the cables stay whole"""
from base import *
CR=hx('4a2c1e 7a5236 a87c54 cda678 e4c79c f2dfbe faeed8 fff8ea ffffff ffffff ffffff');AX=hx('4a1802 7a3004 a84c08 d06c10 ea8e20 f8b23c ffd060 ffe898 fff6cc ffffff ffffff')
TE=hx('041c22 083038 0e4850 16626a 208088 34a0a4 58bebc 88d8d0 bceee4 e8fcf6 ffffff')
CAM=camera(-16,8,150,(0,0,0));tl=np.radians(9)
def wp(x,z,y):return np.array([x+np.sin(tl)*y+.03*np.sin(y*2.1+x*5),y,z+.03*np.cos(y*1.7+x*9)])
WX=[(-.86,-.05),(-.44,.16),(.0,.0),(.42,.18),(.84,-.04)];SEG=[(-2.35,-1.12),(-1.02,.10),(.20,1.30),(1.40,2.5)]
def core(x,z):return grid(lambda u,v:wp(x,z,lp(-2.4,2.6,u))+.070*np.array([np.cos(v*6.2832),0,np.sin(v*6.2832)]),90,22)
def wrap(x,z,y0,y1,k,seed):
    r=np.random.default_rng(seed);th0=r.uniform(-.7,.7)-np.pi/2+np.pi;out=[]
    for lay_ in range(2):
        R0=.122+.032*lay_;cut=.05*(1-lay_)*-1
        kk=np.clip(k*1.5-.45*(1-lay_),0,1)           # outer turn goes first
        if kk>=.98 and (lay_>0 or seed%5 in(1,3)):continue
        parts=((0,1,0),) if kk<.12 else ((0,.46,1),(.52,1,-1))
        for a,b,tw in parts:
            ya=lp(y0,y1,a)+.045*lay_*(a==0);yb=lp(y0,y1,b)-.045*lay_*(b==1);sp=lp(2*np.pi*1.04,1.25,kk**.7);rr=R0*(1+.75*kk);dirn=np.array([np.cos(np.pi/2-.0+(r.uniform(-1,1))),0,np.sin(np.pi/2)]);dirn/=np.linalg.norm(dirn);off=dirn*(.16*kk-(rr-R0)*.5)+np.array([(.05+.16*lay_)*tw*kk,-(.18+.5*lay_)*kk**2,0]);ph=r.uniform(0,6)
            def f(u,v):
                y=lp(ya,yb,u)+(.02+.05*kk)*(np.sin(v*11+ph)+.6*np.sin(v*29+2*ph))*(1 if (u<.03 or u>.97) else 0)*(1 if kk>.1 else .15);y=lp((ya+yb)/2,y,1-.55*kk);c=wp(x,z,y);t=np.pi/2+(v-.5)*sp+tw*.4*kk;q=rr*(1+.10*(v-.5))*(1+.10*kk*np.sin(u*9+ph))+.006*np.sin(u*np.pi)**.3;bul=1+.06*np.sin(np.pi*u)*(1-kk)
                return c+off+np.array([np.cos(t)*q*bul,0,np.sin(t)*q*bul])
            out.append(grid(f,36,44))
    return cat(*out) if out else None
r=np.random.default_rng(8);ORD=[[r.uniform(0,.35) for _ in SEG] for _ in WX]
def olig(c,s,arms):
    m=trimesh.creation.icosphere(subdivisions=4);v=np.asarray(m.vertices,float);w=1-.42*s;v=v*(1+.10*(1-s)*0+(.05+.26*s)*vn(v*1.0+c[0],3.2,3)[:,None])*np.array([.17,.15,.13])*w+np.array(c);L=[trimesh.Trimesh(v,m.faces,process=False)]
    for a in arms:
        a=np.array(a);b=np.array(c);P=[lp(b,a,u)+np.array([0,.05*np.sin(u*3.1),.05*np.sin(np.pi*u)]) for u in np.linspace(0,1-.40*s,10)];L+=[cyl(P[i],P[i+1],lp(.034,.012,i/9)*(1-.35*s),10) for i in range(len(P)-1)]+[ball(p,lp(.034,.012,i/9)*(1-.35*s)) for i,p in enumerate(P)]
    return cat(*L)
def frame(k):
    L=[(cat(*[core(x,z) for x,z in WX]),None,AX,'gloss','axon')];W=[]
    for i,(x,z) in enumerate(WX):
        for j,(a,b) in enumerate(SEG):
            q=np.clip((k-ORD[i][j])/.62,0,1);w=wrap(x,z,a,b,q,i*7+j)
            if w is not None:W.append(w)
    if W:L.append((cat(*W),None,CR,'x','wrap'))
    s=ss_(np.array(k),.0,.6);L.append((cat(olig((-.62,.55,.42),s,[wp(-.86,.12,.75),wp(-.44,.32,.35),wp(-.44,.30,.85)]),olig((.24,-.62,.40),s,[wp(.0,.16,-.4),wp(.42,.34,-.8),wp(.42,.34,-.35)])),None,TE,'gloss','olig'));return L
ss_=globals().get('ss_') or (lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)))
PLS=[((-1.6,1.8,2.6),2.6,.15)]
def shoot(k):
    d=render(frame(k),CAM,aon=12,aol=.30,edge=.03,pls=PLS);a=lay(d,(.58,.50,.50),[(.60,.55,.46)],[1.5]);
    h,w=d['m'].shape;Y,X=np.mgrid[0:h,0:w];g=np.clip(.34+.10*vn(np.stack([X/40.,Y/90.,X*0],-1),1.,3)+.06*vn(np.stack([X/7.,Y/26.,X*0],-1),1.,5),0,.99);bg=hx('12061c 200c2e 321442 48205a 622e72')[np.clip(np.floor(g*5+BBt(h,w)*.8),0,4).astype(int)];a[~d['m']]=bg[~d['m']];return a
if __name__=='__main__':
    ks=np.linspace(0,1,14) if len(sys.argv)<2 else [float(x) for x in sys.argv[1:]];F=[shoot(k) for k in ks]
    if len(sys.argv)<2:save('wire',dict(F=F,path=[[proj(CAM,wp(x,z,y))[:2].tolist() for y in np.linspace(2.4,-2.3,60)] for x,z in WX]))
    shw('wire.png',*(F if len(F)<5 else [F[i] for i in(0,3,6,9,13)]),k=1.5)
