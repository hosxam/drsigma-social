"""red cells as night traffic: positions precomputed once. every car = (branch or 'side'), distance along the shared road, lane"""
import numpy as np,pickle,math,os
D_='/home/claude/px/vid/sidestreet/'
CT=pickle.load(open(D_+'a/city.pkl','rb'));BRN='abcd'
def arc(p):d=np.r_[0,np.cumsum(np.hypot(*np.diff(p[:,:2],axis=0).T))];return p,d
RO={k:arc(CT['paths'][k]) for k in(*BRN,'main','side')}
L0={k:RO[k][1][-1] for k in BRN};LM=RO['main'][1][-1];LS=RO['side'][1][-1]
wy=lambda y:float(np.interp(-y,-RO['main'][0][:,1],RO['main'][1]))
BR0,BR1=wy(385),wy(232);TURN=wy(425)      # bridge begin/end (canvas y), start of the side street
def pos(k,d,lane):
    """k branch letter: d<0 on the branch, d>=0 on the main road ; 'side': d from its start"""
    if k=='side':p,a=RO['side'];x=d
    elif d<0:p,a=RO[k];x=a[-1]+d
    else:p,a=RO['main'];x=d
    q=np.array([np.interp(x,a,p[:,i]) for i in range(3)]);e=np.array([np.interp(x+4,a,p[:,i]) for i in range(2)])-np.array([np.interp(x-4,a,p[:,i]) for i in range(2)]);e/=np.hypot(*e)+1e-6;return q[0]-e[1]*lane,q[1]+e[0]*lane,q[2],e[0],e[1]
class Sim:
    def __init__(s,seed=1):s.r=np.random.default_rng(seed);s.c=[];s.n=0
    def copy(s):
        q=Sim();q.c=[list(x) for x in s.c];q.n=s.n;q.r=np.random.default_rng(5);return q
    def step(s,dt,a,rate,side=0.,vmax=105.,gate=0.):
        """a scar 0..1 ; rate cars/s per branch ; side probability to turn off"""
        C=s.c
        for k in BRN:
            if s.r.random()<rate*dt and not any(c[0]==k and c[1]<-L0[k]+15 for c in C):s.n+=1;C.append([k,-L0[k],0,s.n%2,0.,s.r.uniform(.9,1.1)])
        C.sort(key=lambda c:-c[1] if c[0]!='side' else -1e6-c[1])
        ms=[c for c in C if c[0]!='side'];sd=[c for c in C if c[0]=='side']
        for i,c in enumerate(ms):
            k,d=c[0],c[1];on=BR0-14<d<BR1-10;nar=a*(1 if on else 0);v=vmax*c[5]
            if on:v*=1-.80*a
            gap=1e9
            for q in ms[:i][::-1]:
                same=q[0]==k or q[1]>-18
                if not same:continue
                need=(12.5 if q[3]==c[3] else 6.3+7*nar) ;gp=q[1]-d-need
                if gp<gap:gap=gp
                if q[1]-d>30:break
            gp_={'a':-86,'b':-74,'c':-74,'d':-86}[k]-7
            if gate and d<=gp_+1:gap=min(gap,max(0,gp_-d))
            v=min(v,max(0.,gap*7.));c[4]=c[4]+(v-c[4])*min(1,dt*9);c[1]+=min(c[4]*dt,max(0,gap)) if gap<1e8 else c[4]*dt
            if side>0 and TURN-4<c[1]<TURN+5 and s.r.random()<side*dt and not any(q[1]<13 for q in sd):c[0]='side';c[1]=0.;c[3]=0
        for i,c in enumerate(sd):
            g=min([q[1]-c[1]-11 for q in sd if q[1]>c[1]]+[1e9]);v=min(66*c[5],max(0,g*6));c[4]+=(v-c[4])*min(1,dt*8);c[1]+=c[4]*dt
        s.c=[c for c in C if c[1]<(LM if c[0]!='side' else LS)-2]
    def snap(s):return [(c[0],round(c[1],1),(-7 if c[3] else 7) if c[0]!='side' else 0,round(c[4],1)) for c in s.c]
def run(c):
    """c: cue times. returns {name:(t0,[snapshots at 30 fps])}"""
    f=D_+'a/traf.pkl';key=tuple(sorted(c.items()))
    if os.path.exists(f):
        k,o=pickle.load(open(f,'rb'))
        if k==key:return o
    ss=lambda t,a,b:(lambda k:k*k*(3-2*k))(min(1,max(0,(t-a)/(b-a))));o={}
    s=Sim(3)
    for i in range(240):s.step(1/30,0,2.3)
    t0=c['think'];A=[];n=int((c['finds']+.4-t0)*30)
    for i in range(n):
        t=t0+i/30;s.step(1/30,ss(t,c['after'],c['full']+.3),2.6,9. if t>c['looks'] else 0);A.append(s.snap())
    o['A']=(t0,A);J=s.copy()
    for i in range(120):J.step(1/30,1,2.6,9.)
    q=J.copy();B=[];t0=c['drug']-.3
    for i in range(int((c['like']-t0+.4)*30)):
        t=t0+i/30;e=ss(t,c['lowers']-.1,c['lowers']+.35)
        q.step(1/30,1-.45*e,2.6*(1-.86*e),9*(1-e),105+190*e,e>.1);B.append(q.snap())
    o['B']=(t0,B);q=J.copy();E=[]
    for i in range(80):q.step(1/30,1,2.6,9.);E.append(q.snap())
    o['C']=(c['jam']-.3,E);pickle.dump((key,o),open(f,'wb'));return o
