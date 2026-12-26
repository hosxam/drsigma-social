from scene import *
import room as RM,time
t0=time.time();sv=lambda n,o:(pickle.dump(o,open(HERE+f'a/{n}.pkl','wb')),print(n,len(o),round(time.time()-t0),flush=True))
def prev(n,L,k=7):L=L[::max(1,len(L)//k)][:k];cv2.imwrite(HERE+f'tmp/b_{n}.png',np.concatenate([d['im'] for d in L],1)[...,::-1])
S_=lambda x,a,b:float(ss_(np.array(x),a,b))
b0=stand(0,0,.03,20)
RL=solve(1,b0,(PX+.26,rl_(0)-.045,RZ+.015),(0,-1,-.05),(1,-.05,.05),(-50,0,-20,-40,0,-10,60),wn=.25,wf=.15)
def st(P,cm,**f):d=snap_(P,cm,STW,open=f.pop('open',.85),**f);lightw(paints(d));return out(d,P)
def armk(k):return {q:(1-k)*np.array(SWL[q])+k*np.array(RL[q]) for q in SWL}
def hookP(t):
    up=S_(t,-.15,.20);dn=S_(t,.27,.42);h=(.06+.105*S_(t,0,.2))*(1-dn);tr_=.004*math.sin(t*70)*(t>.15)*(t<.3);fx=.125*(1-.9*dn);k=S_(t,.26,.46);b=S_(t,.30,.48);return stand(h+tr_,fx,.012+.045*b-.012*S_(t,.5,.9),6+17*b,armk(k),hang=26*(1-dn))
def b_hook():
    L=[st(hookP(t),CHK) for t in np.linspace(0,.9,24)];P=hookP(.9)
    for i in range(4):Q_=dict(P);Q_['waist']=(23+1.2*math.sin(i*math.pi/2),0,0);L.append(st(Q_,CHK))
    sv('hook',L);prev('hook',L)
def b_rise():
    a=hookP(0.);L=[]
    for i in range(12):q=i/12;h=.06*S_(q,.15,1.);P=stand(h,.125*S_(q,.05,1.),.012,6,None,hang=26*S_(q,.2,1.));L.append(st(P,CHK))
    sv('rise',L);prev('rise',L)
def wideP(t):
    h=.13*S_(t,.15,.5)*(1-S_(t,.80,.95))+.005*math.sin(t*55)*(.5<t<.8);b=S_(t,.82,1.1);return stand(h,.12*S_(t,.15,.5)*(1-S_(t,.8,.95)),.02+.03*b,12+8*b-4*S_(t,.15,.5),RL,hang=22*(h>.02)*S_(t,.15,.4))
def b_wide():
    L=[st(wideP(t),CWD) for t in np.linspace(0,1.2,28)];P=wideP(1.2)
    for i in range(6):Q_=dict(P);a=i*math.pi/3;Q_['waist']=(20+1.3*math.sin(a),0,0);Q_['neck']=(10+2*math.sin(a),0,0);L.append(st(Q_,CWD))
    L[28]['in']=inside(dict(P,neck=(10,0,0)),CWD);sv('wide',L);prev('wide',L)
def b_knee():
    H=him(top='h_shsit');A=him('vio',HR2,P_['skin'],'olive','jean',top='h_shsit');W_=lambda d,w:(paintc(d,w),lightw(d,(.90,.88,.92),(.5,.4,.2),(.6,1.,.8)))[0]
    h=[];
    for i in range(3):P=sit(84,0,1.2*math.sin(i*2.1),2+1.5*math.sin(i*2.1));h.append(out(W_(snap_(P,CKN,CLN,H,open=.8),'mint'),P))
    a=[]
    for i in range(12):q=i/11;kn=84-46*math.sin(math.pi*min(1,q*1.05))**1.3+(6*math.sin(q*9)*(q>.8));P=sit(kn,0,-3*math.sin(math.pi*q),-6*math.sin(math.pi*q));a.append(out(W_(snap_(P,CKN,CLN,A,open=1.,beard=False),'plas'),P))
    sv('knee',dict(h=h,a=a));prev('knee',h+a[::3])
def b_blow():
    L=[]
    for i in range(10):
        k=i/9;P,a,u=blowP(k);M=tubeset(a,u)
        for n,m,p in zip(('x_a','x_b','x_c'),M,('shoe','blue','lamp')):add_(n,m,p,'cartilage')
        d=snap_(P,CBL,['c_wall','x_a','x_b','x_c'],him(top='h_shsit'),open=.75-.35*math.sin(math.pi*k),k=1-1.6*k,mouth=0.,brow=.5*k);paintc(d,'plas');lightw(d,(.84,.84,.95),(.55,.42,.2),(-.5,1.3,.9));o=out(d,P);o['tip']=[float(np.ravel(q)[0]) for q in d['pix'](a+u*.2)];L.append(o)
    sv('blow',L);prev('blow',L)
def b_ward():
    L=[]
    for i in range(4):
        P=dict(RM.S1);d=sprite([('i_pole','.',P_l['steel'],'cartilage')]+ROOM+him(),deform=chest(P,.5+.5*math.sin(i*math.pi/2)),aol=.1,aon=14,**dict(RM.CW,ext=2.75,cen=(.12,.10,-.35)));paint(d,P,beard=True);d['im']=RM.light(d,'day');L.append(out(d,P))
    sv('ward',L);prev('ward',L)
def b_front():
    P=dict(shL=(0,0,4),shR=(0,0,-4),elL=(-14,0,0),elR=(-14,0,0),twL=60.,twR=60.);cm=dict(yaw=0,pitch=2,ext=2.05,cen=(0,0,0),w=300,h=520);d=snap_(P,cm,[],open=.8,aon=20);o=out(d,P);o['Y']=d['P'][...,1].astype(np.float32);o['in']=inside(P,cm);o['s']=520/2.05;sv('front',[o]);prev('front',[o])
if __name__=='__main__':
    for n in sys.argv[1:]:globals()['b_'+n]()
