"""the classroom, the girl and her two neighbours; the light box hangs on the wall above her"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath']
from bk_ppl import *
from bk_ppl import _c
import col as K
ROOTD='/home/claude/px/vid/sleepybreath/'
BXL=(-.50,.50,1.22,2.40);WZ=-1.10;DT=.115
def fit(P,side,goals,n=4,x0=None,reg=.00003):
    """solve one arm: goals [(rest point, world target, weight)] or (rest a, rest b, direction, weight)"""
    s=-1 if side=='R' else 1;x0=np.array([-50,0,0,-60,-10*s,0,0],float) if x0 is None else np.array(x0,float);A=np.array([q for g in goals for q in (g[:1] if len(g)==3 else g[:2])],float)*np.array([s,1,1])
    def f(x):
        q=poser(dict(P,**{'sh'+side:x[:3],'el'+side:x[3:6],'tw'+side:x[6]}))(A,'h_skinc');i=0;e=0
        for g in goals:
            if len(g)==3:e+=900*g[2]*((q[i]-g[1])**2).sum();i+=1
            else:d=q[i+1]-q[i];d/=np.linalg.norm(d);u=np.array(g[2],float);e+=g[3]*(1-d@(u/np.linalg.norm(u)));i+=2
        return e+reg*((x-x0)**2).sum()+.0006*max(0,x[3])**2+.0004*max(0,-150-x[3])**2
    r=min((minimize(f,x0+np.random.default_rng(i).normal(0,26,7)*(i>0),method='Nelder-Mead',options=dict(maxiter=1800,maxfev=1800,adaptive=True)) for i in range(n)),key=lambda r:r.fun);x=r.x;print('fit',side,round(r.fun,3),x.round().tolist(),flush=True);return dict(P,**{'sh'+side:tuple(x[:3]),'el'+side:tuple(x[3:6]),'tw'+side:float(x[6])})
_H=_c*np.array([-1,1,1]);TIP=_H[_H[:,1]<np.quantile(_H[:,1],.12)].mean(0);WR=_H[_H[:,1]>np.quantile(_H[:,1],.90)].mean(0);PALM=lp(WR,TIP,.5);PN=PALM+[0,0,.05]
ELB=np.array([.295,.31,-.03]);CROOK=np.array([.275,.30,.02]);FA=np.array([.33,.20,.0])
def hand(P,side,pt_,down,palm,**k):return fit(P,side,[(PALM,np.array(pt_,float),1.),(WR,TIP,down,.3),(PALM,PN,palm,.3)],**k)
RAW['yoke2']=trimesh.Trimesh(RAW['b_tee'].vertices+RAW['b_tee'].vertex_normals*-.004,RAW['b_tee'].faces,process=False)
SITC=dict(root=(0,MTC+.095,-.06),rroot=(0,0,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(84,0,0),knR=(80,0,0),anL=(0,0,0),anR=(0,0,0),waist=(6,0,0),neck=(4,0,0),shL=(-30,0,-10),shR=(-30,0,10),elL=(-60,0,0),elR=(-60,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
def headpt(P,q,o=(0,0,0)):return poser(P)(np.array([q],float),'f_skin')[0]+np.array(o)
def chair_(x,z,pl):return [V(pl,cat(rbox(x-.23,x+.23,-.165,-.115,z-.22,z+.22,.024,4),rbox(x-.22,x+.22,.12,.46,z-.27,z-.225,.022,4)),'gloss','ch'),V(K.STL,cat(*[cyl((x+a*.19,-.14,z+b*.18),(x+a*.21,FLR,z+b*.20),.014) for a in(-1,1) for b in(-1,1)],*[cyl((x+a*.17,-.14,z-.20),(x+a*.17,.2,z-.25),.013) for a in(-1,1)]),'gloss','chl')]
def desk_(x,z,w=.40):return [V(K.WOOD,rbox(x-w,x+w,DT-.035,DT,z-.20,z+.20,.012,3),'wood3','dk'),V(K.STL,cat(*[cyl((x+a*(w-.05),DT-.03,z+b*.16),(x+a*(w-.03),FLR,z+b*.17),.015) for a in(-1,1) for b in(-1,1)],cyl((x-w+.04,-.30,z-.165),(x+w-.04,-.30,z-.165),.011)),'gloss','dkl')]
def book(x,z,op=1,w=.115,d=.085,pl=None,yaw=0.):
    """open notebook with ruled lines"""
    y=DT+.004;pg=lambda s:grid(lambda u,v:(x+s*u*w,y+.012*math.sin(math.pi*min(1,u*1.05))**.7+.002,z+(v-.5)*2*d),16,6);L=[V(pl if pl is not None else K.DADO,rbox(x-w-.008,x+w+.008,y-.003,y+.002,z-d-.007,z+d+.007,.002,2),'x','bkc'),V(K.COAT,cat(pg(1),pg(-1)),'x','page')]
    L.append(V(K.NAV[2:],cat(*[BX(x+s*.022 if s>0 else x-w+.012,x+w-.012 if s>0 else x-.022,y+.0135,y+.0155,z+k*.026-.0018,z+k*.026+.0018) for s in(-1,1) for k in(-2,-1,0,1,2)]),'x','rul'));return L
def room_c():
    P=[];T=.36;a=[];b=[]
    for i in range(-8,9):
        for k in range(-4,7):(a if (i+k)%2 else b).append(BX(i*T+.004,(i+1)*T-.004,FLR-.02,FLR,k*T+.004,(k+1)*T-.004))
    P+=[V(K.STL[:7],BX(-3,3,FLR-.06,FLR-.005,-1.5,3),'x','grout'),V(K.FLO,cat(*a),'gloss','ta'),V(np.clip(K.FLO.astype(int)*np.array([.86,.90,.96]),0,255).astype(np.uint8),cat(*b),'gloss','tb'),V(K.WALL,BX(-3,3,.10,4.2,WZ-.12,WZ),'wall','wall'),V(K.DADO,BX(-3,3,FLR,.10,WZ-.12,WZ),'wall','dado'),V(K.COAT,cat(BX(-3,3,.08,.13,WZ,WZ+.025),BX(-3,3,FLR,FLR+.09,WZ,WZ+.02)),'x','rail')]
    x0,x1,y0,y1=BXL;t=.045;P.append(V(K.STL,cat(rbox(x0-t,x1+t,y1,y1+t+.03,WZ,WZ+.13,.018,3),rbox(x0-t,x1+t,y0-t-.02,y0,WZ,WZ+.13,.018,3),rbox(x0-t,x0,y0-t,y1+t,WZ,WZ+.13,.018,3),rbox(x1,x1+t,y0-t,y1+t,WZ,WZ+.13,.018,3)),'gloss','lbx'));P.append(V(hx('b8dcf0 d0ecf8 e4f8fc f4fefe ffffff'),BX(x0,x1,y0,y1,WZ+.04,WZ+.06),'flatc','panel'))
    # cable from the box, low cupboard of books on both sides, paper chain of drawings
    P.append(V(K.STL[:7],cat(cyl((.42,y0-.05,WZ+.02),(.42,.95,WZ+.02),.010),cyl((.42,.95,WZ+.02),(1.2,.92,WZ+.02),.010)),'x','cab'));r=np.random.default_rng(5)
    for sd in(-1,1):
        xs=sd*.98;P.append(V(K.WOOD,cat(rbox(xs-.42,xs+.42,.44,.475,WZ,WZ+.24,.01,2),rbox(xs-.42,xs+.42,.86,.895,WZ,WZ+.24,.01,2),*[BX(xs+q*.42-.014,xs+q*.42+.014,.44,.89,WZ,WZ+.24) for q in(-1,1)]),'wood3','shelf'));x=xs-.39;i=0
        while x<xs+.37:w_=r.uniform(.030,.058);h_=r.uniform(.22,.33);P.append(V((K.MINT,K.LEM,K.TUN,K.DADO,K.HIJ,K.NAV)[int(r.integers(6))],BX(x,x+w_-.004,.475,.475+h_,WZ+.03,WZ+.20),'x','bk%d%d'%(sd,i)));x+=w_;i+=1
    P.append(V(K.LEM,lathe([(.001,0),(.10,0),(.115,.02),(.105,.09),(.05,.125),(.001,.13)],32,None,(0,0,0)),'gloss','bell'));m=P[-1][0];v=np.asarray(m.vertices)@rot(90,0,0).T+np.array([.86,1.32,WZ+.01]);P[-1]=(trimesh.Trimesh(v,m.faces,process=False),)+P[-1][1:]
    return P
def mates():
    X=.70;q=dict(SITC,root=(-X,MTC+.095,-.52),rroot=(0,8,0),neck=(22,6,0),waist=(14,0,0),shL=(-34,0,-6),shR=(-34,0,6),elL=(-52,-16,0),elR=(-52,16,0))
    hh=lambda P,x:hand(hand(P,'L',(x+.12,DT+.035,-.14),(-.7,-.1,.7),(0,-1,0)),'R',(x-.10,DT+.04,-.12),(.6,-.2,.7),(0,-1,0));q=hh(dict(q,shR=(-30,0,10),elR=(-60,0,0)),-X)
    g=[a[:4]+(a[4]+'M',) for a in seated(q,tun=K.LEM,hij=K.DADO,tr=K.NAV)]
    p=dict(q,root=(X,MTC+.095,-.52),rroot=(0,-10,0),neck=(18,-14,0),sc=.97,sx=.9);p=hh(p,X);b=[a[:4]+(a[4]+'B',) for a in man(p,shirt='scrub',tr='jean')]
    return g+b+chair_(-X,-.55,K.MINT)+chair_(X,-.55,K.MINT)+desk_(-X,-.13,.30)+desk_(X,-.13,.30)+book(-X,-.16,pl=K.MINT)+book(X,-.16,pl=K.LEM)
PLC=[((-1.9,2.6,2.2),2.7,.35),((.0,1.7,-.45),1.15,.25),((2.0,1.5,1.2),1.6,.2)]
CWT=camera(0,9,196,(.0,.98,0));CME=camera(-7,8,318,(-.02,.47,0))
def shot(parts,cam,face,aon=10,w=300,h=520):
    fs=[('fskin',face)]
    if any(q[4]=='fskinM' for q in parts):fs.append(('fskinM',dict(o=.0,brow=.2)))
    if any(q[4]=='skinB' for q in parts):parts=[q if q[4]!='skinB' else q[:4]+('skinD',) for q in parts]
    return shotx(parts,cam,fs,aon=aon,w=w,h=h,pls=PLC)
def bag(x,y,z,op=0.):
    """school bag, sky blue, with a flap"""
    L=[V(K.HIJ[1:7],rbox(x-.13,x+.13,y,y+.27,z-.075,z+.075,.035,5),'cloth','bag'),V(K.NAV,cat(rbox(x-.10,x+.10,y+.02,y+.13,z+.065,z+.10,.02,4),cyl((x-.05,y+.27,z),(x-.03,y+.33,z),.009),cyl((x+.05,y+.27,z),(x+.03,y+.33,z),.009),cyl((x-.03,y+.33,z),(x+.03,y+.33,z),.009)),'cloth','bgp')];return L
def poses():
    f=ROOTD+'a/poses.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o={};B=dict(SITC,neck=(24,0,0),waist=(12,0,0));bk=np.array([.0,DT+.03,.30])
    a=hand(B,'L',(.13,DT+.035,.30),(-.7,-.1,.7),(0,-1,0));a=hand(a,'R',(-.06,DT+.055,.33),(.35,-.35,.85),(.5,-.8,-.1));o['write']=a
    o['up']=dict(a,neck=(-2,0,0),waist=(8,0,0));u=hand(hand(dict(B,neck=(0,0,0),waist=(5,0,0)),'L',(.13,DT+.035,.29),(-.7,-.1,.7),(0,-1,0)),'R',(-.13,DT+.035,.29),(.7,-.1,.7),(0,-1,0));o['rest']=u
    # cough into the elbow: head dips, left arm folds across the mouth
    for k,(nk,wa) in enumerate(((4,8),(14,16))):
        c=dict(u,neck=(nk,8,0),waist=(wa,0,0));m=headpt(c,(-.006,.690,.075),(0,-.004,.040));o['cough%d'%k]=fit(c,'L',[(ELB,m+np.array([.135,.000,.015]),1.),(PALM,m+np.array([-.15,.030,.035]),1.),(PALM,PN,(0,-.2,-1),.05)],n=8,x0=[-80,0,-20,-110,-30,0,0])
    c=dict(u,neck=(12,0,6),waist=(8,0,0));o['headache']=hand(c,'R',headpt(c,(-.035,.800,.085),(0,.012,.022)),(.75,.55,.2),(.1,-.1,-1),n=6)
    c=dict(u,neck=(2,0,0),waist=(5,0,0));o['throat']=hand(c,'R',headpt(c,(-.012,.575,.060),(-.012,0,.060)),(.85,.30,.1),(0,.0,-1),n=6)
    c=dict(u,neck=(16,0,12),waist=(14,0,3));o['tired']=hand(c,'L',headpt(c,(.070,.735,.030),(.022,-.02,.03)),(-.05,.95,-.1),(-.8,.1,-.5),n=6)
    c=dict(u,neck=(6,0,0),waist=(16,0,0));t=poser(c)(np.array([[.0,.47,.155]]),'b_tee')[0];o['breath']=hand(c,'R',t+[0,0,.02],(.9,.3,.0),(0,0,-1),n=6)
    c=dict(u,neck=(14,-22,0),waist=(12,-8,0));o['pack']=hand(hand(c,'R',(-.17,DT+.36,.26),(.5,-.75,.2),(.6,.1,-.2)),'L',(.02,DT+.30,.24),(-.7,-.5,.1),(-.4,-.3,-.4),n=6)
    pickle.dump(o,open(f,'wb'));return o
def her_(P):return seated(P)+[pose('yoke2',P,K.TUN,'cloth','top2')]+chair_(0,-.09,K.MINT)
def pencil(P):
    f=poser(P);q=f(np.array([PALM*[-1,1,1]]),'h_skinc')[0];return [V(K.LEM,cyl(q+[.010,.045,.0],np.array([q[0]+.035,DT+.022,q[2]+.055]),.0055,8),'x','pen')]
def save(n,L,k=1.):dump(n,L);prev(n,L,k)
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao_=3 if q else 10;Z=poses();R0=room_c();M_=mates();D0=desk_(0,.32,.42);bk=book(0,.31)
    if 'wide' in A:
        L=[];H_=700
        for n,fc in (('write',dict(o=.0,brow=.1)),('up',dict(o=1.,brow=.4))) if q else (('write',dict(o=.0,brow=.1)),('up',dict(o=1.,brow=.4)),('cough1',dict(o=.05,brow=-.4)),('up',dict(o=.05,brow=.3))):
            L.append(shot(R0+M_+D0+bk+her_(Z[n])+(pencil(Z[n]) if n!='cough1' else [])+bag(.62,FLR,.42),CWT,fc,ao_,300,H_));print(n,round(time.time()-t0),flush=True)
        BK=lambda y:[V(K.MINT,rbox(-.255,-.085,DT+y,DT+y+.21,.315,.338,.004,2),'x','held'),V(K.COAT,BX(-.252,-.088,DT+y+.004,DT+y+.213,.319,.334),'x','hpg')];p=dict(Z['pack']);L.append(shot(R0+M_+D0+her_(p)+BK(.29)+bag(-.17,DT,.33),CWT,dict(o=.3,brow=.4),ao_,300,H_));L.append(shot(R0+M_+D0+her_(dict(p,waist=(9,-4,0),neck=(2,-6,0)))+BK(.13)+bag(-.17,DT,.33),CWT,dict(o=1.,brow=.6),ao_,300,H_))
        x0,x1,y0,y1=BXL;save('wide',L);dump('box',pt(CWT,[(x0,y1,WZ+.06),(x1,y1,WZ+.06),(x1,y0,WZ+.06),(x0,y0,WZ+.06)],300,H_))
    if 'med' in A:
        o={}
        for n,fc in (('up',dict(o=1.,brow=.4)),('blink',dict(o=.05,brow=.3)),('cough0',dict(o=.5,brow=-.4)),('cough1',dict(o=.03,brow=-.8)),('headache',dict(o=.35,brow=-.9)),('throat',dict(o=.9,brow=-.8)),('tired',dict(o=.45,brow=-.3)),('tired2',dict(o=.05,brow=-.2)),('breath',dict(o=1.,brow=-1.,mouth=.5)),('breath2',dict(o=.9,brow=-1.,mouth=.15))):
            p=Z[{'blink':'up','tired2':'tired','breath2':'breath'}.get(n,n)]
            if n=='breath2':p=dict(p,waist=(11,0,0),neck=(8,0,0))
            if n=='tired2':p=dict(p,neck=(20,0,14))
            o[n]=shot(R0+M_+D0+bk+her_(p)+(pencil(p) if n in('up','blink') else []),CME,fc,ao_);print(n,round(time.time()-t0),flush=True)
        dump('med',o);prev('med',list(o.values()),1.)
