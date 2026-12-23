"""platelets, red cells, the fibrin net, the bucket"""
from b_floor import *
def spr(S,scale,pal,w,h,R=RF,c=(0,0,0),gloss=.4,tex=None,aon=10,oth=.12):
    q=S.cast(R=R,c=c,w=w,h=h,aon=aon,aol=scale*.8,scale=scale);A=q['A'];v=light(q['N'],q['ao'],None,gloss,.20,.56);pid=np.where(q['m'],q['part'],255)
    if tex:v,pid=tex(q,v,pid)
    e=edges(q['P'],q['m'],oth*scale);pid[e]=200;pid[ringm(q['m'])]=200;P=dict(pal);P[200]=hx('1c060e 1c060e');return dict(im=color(pid,np.clip(v,0,.99),P),m=pid!=255,A=A.astype(np.float16),P=q['P'].astype(np.float32))
def ringm(m):return (cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
PLT={1:hx('2a1a4c 4c3a7c 7a68ac a89ad0 d0c4ea ece6fa ffffff'),2:hx('5a1a5c 8c3488 c060b4 e89cd8')}
PLD={1:hx('1c1c22 34343c 50505a 70707a 94949c b8b8be dcdce0'),2:hx('2a2a30 44444c 606068 808088')}
def platelet(seed,rd=False):
    r=np.random.default_rng(seed);e=trimesh.creation.icosphere(5);v=np.asarray(e.vertices).copy();n=7;d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);b=np.zeros(len(v))
    if not rd:
        for u in d:b+=.55*np.exp(-((1-v@u)/.045))
    b+=.10*vn(v+9,2.,seed);s=.40;p=v*(1+b)[:,None]*np.array([1,.68 if not rd else .42,1])*s;S=Scene();gr=np.zeros(len(v))
    for u in r.normal(size=(9,3)):u=u/np.linalg.norm(u);gr=np.maximum(gr,np.exp(-((1-v@u)/.012)))
    S.add(p*[1,-1,1],e.faces,np.c_[v,gr],1)
    def tex(q,v_,pid):pid=pid.copy();pid[(q['A'][...,3]>.45)&q['m']]=2;return v_,pid
    return [spr(S,SC,p_,44,44,tex=tex) for p_ in(PLT,PLD)]
def rbc(i,sz):
    e=trimesh.creation.icosphere(5);v=np.asarray(e.vertices).copy();r=np.hypot(v[:,0],v[:,2]);v[:,1]*=.36*(1-.62*np.exp(-(r/.5)**2));R=axr([1,0,0],40*np.sin(i*1.3))@axr([0,0,1],i*45);S=Scene();S.add((v@R.T)*.52*[1,-1,1],e.faces,np.zeros((len(v),4)),1);return spr(S,SC*sz,{1:hx('3c040c 780c18 b01c24 dc3c38 f46c58 ffa488 ffd8c4')},int(34*sz)+6,int(34*sz)+6,gloss=.5)
def bucket(k,full=True):
    """k swing angle"""
    S=Scene();n=30;a=np.linspace(0,2*np.pi,n+1);P=[];
    for y,r in((-.50,.0),(-.50,.33),(.42,.46),(.46,.50),(.46,.44),(.30,.42)):P.append(np.stack([r*np.cos(a),np.full(n+1,y),r*np.sin(a)],1))
    P=np.array(P);S.grid(P[:,::-1]*[1,-1,1],np.zeros((6,n+1,4)),1)
    if full:y=.36;P=np.array([np.stack([r*np.cos(a),np.full(n+1,y+.10*np.cos(r*4)),r*np.sin(a)],1) for r in(.01,.2,.42)]);S.grid(P[::-1]*[1,-1,1],np.zeros((3,n+1,4)),2)
    t=np.linspace(0,np.pi,16);S.tube(np.stack([.47*np.cos(t),-(.42+.62*np.sin(t)),0*t],1),.035,3);M=axr([0,0,1],k);S.V=[((v*[1,-1,1]-[0,1.04,0])@M.T+[0,1.04,0])*[1,-1,1] for v in S.V]
    return spr(S,SC,{1:hx('0c2030 1c4058 346a84 5c98ac 98c8d0 d8f0f0'),2:hx('c88a10 f6c428 ffe870 fffbd8'),3:hx('20202c 5a5a70 a8a8bc')},50,64,c=(0,-.2,0),aon=8)
def net():
    """irregular fibrin mesh domed over the plug, pegged to the wall all round"""
    from scipy.spatial import Voronoi
    r=np.random.default_rng(12);P=[(0,0)]
    for k,n in((.62,6),(1.22,11),(1.85,16),(2.5,20),(3.3,22)):
        for i in range(n):a=2*np.pi*(i+r.uniform(-.25,.25))/n+k;P.append((k*np.cos(a)+r.normal(0,.05),k*np.sin(a)+r.normal(0,.05)))
    V=Voronoi(np.array(P));hgt=lambda x,z:.42+1.02*np.clip(1-(np.hypot(x,z)/2.05)**2,0,1)**.7;S=Scene();rng_=np.random.default_rng(3);ends=[]
    for a,b in V.ridge_vertices:
        if a<0 or b<0:continue
        p,q=V.vertices[a],V.vertices[b];
        if min(np.hypot(*p),np.hypot(*q))>2.25 or max(np.hypot(*p),np.hypot(*q))>3.4:continue
        t=np.linspace(0,1,9);x=p[0]+(q[0]-p[0])*t;z=p[1]+(q[1]-p[1])*t;R_=np.hypot(x,z);y=hgt(x,z)-.09*np.sin(np.pi*t)+.0;y=np.where(R_>2.25,np.maximum(.30,.42-.1*(R_-2.25)),y);S.tube(np.stack([x+HO[0],-(y+GYf(x+HO[0])),z+HO[2]],1),rng_.uniform(.050,.085),1,at=rng_.random(),k=7)
    for i in range(10):
        a=2*np.pi*(i+.3)/10;p0=np.array([2.05*np.cos(a),0,2.05*np.sin(a)]);p1=np.array([2.95*np.cos(a),0,2.95*np.sin(a)]);t=np.linspace(0,1,8)[:,None];C=p0*(1-t)+p1*t;C[:,1]=.42+(.36-.42)*t[:,0];C=C+HO;C[:,1]+=GYf(C[:,0]);S.tube(C*[1,-1,1],.075,1,at=.5,k=7);e=trimesh.creation.icosphere(2,.17);S.add((np.asarray(e.vertices)*[1,.8,1]+C[-1])*[1,-1,1],e.faces,np.zeros((len(e.vertices),4)),2)
    q=S.cast(R=RF,c=(0,0,0),w=300,h=540,aon=10,aol=16,scale=SC);v=light(q['N'],q['ao'],None,.55,.24,.56)+.07*np.sin(q['A'][...,0]*40);pid=np.where(q['m'],q['part'],255);pid[ringm(q['m'])]=200;im=color(pid,np.clip(v,0,.99),{1:hx('5a2c04 98560a d4901a f8c83c ffe67c fff8d0'),2:hx('6a3208 b46a12 f0b030 ffe684'),200:hx('2a0c06 2a0c06')});return dict(im=im[20:],m=(pid!=255)[20:],x=(q['P'][...,0]+150)[20:].astype(np.float16))
if __name__=='__main__':
    o=dict(pl=[platelet(s) for s in range(8)],pr=[platelet(s,True) for s in range(4)],rb={z:[rbc(i,z) for i in range(8)] for z in(.7,1.,1.35)},bk={f:[bucket(k,f) for k in(-24,-12,0,12,24)] for f in(True,False)},net=net());pickle.dump({k:v for k,v in o.items()},open('a/bits.pkl','wb'));print(time.time()-T0)
    F=pickle.load(open('a/floor.pkl','rb'));im=np.where(F['m'][...,None],F['im'],30).astype(np.uint8);im[o['net']['m']]=o['net']['im'][o['net']['m']];x=0
    for d in [a[0] for a in o['pl']]+[o['pl'][0][1]]+[a[0] for a in o['pr']]+o['rb'][1.][:5]+[o['bk'][True][0],o['bk'][True][2],o['bk'][False][2]]:
        h,w=d['m'].shape;X=x%280;Y=(x//280)*60+10
        if X+w>300:x+=300-X;X=x%280;Y=(x//280)*60+10
        im[Y:Y+h,X:X+w][d['m']]=d['im'][d['m']];x+=w
    cv2.imwrite('w/t8.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
