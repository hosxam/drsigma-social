import sys,time;t0=time.time()
from bike import *
import leg as Lg
A=HERE+'a/';W_=sys.argv[1:] or ['hook','crash','prop','leg','lid','er','foot','hand','nick','pat']
k_=lambda d:dict(im=d['im'],m=d['m']);kn=lambda d:dict(im=d['im'],m=d['m'],nm=d['nm'])
def sv(n,o):pickle.dump(o,open(A+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
ALL=[]
def pr(n,Z,**k):show(Z,HERE+f'a/_{n}.png',k=1)
def lin(a,b,n):return [a+(b-a)*i/(n-1) for i in range(n)]
if 'hook' in W_:
    K=dict(w=300,h=520,aon=16);Z=[]
    for i in range(8):Z.append(shot(bike(36*i/8,-6),rx(-66,0),(0,.05,0),yaw=58,pitch=30,ext=1.72,cen=(-.42,.30,-.27),**K))
    sv('hook',[k_(d) for d in Z]);pr('hook',Z[:2])
if 'crash' in W_:
    Z=[]
    for i in range(16):
        u=i/11;r=-34-50*min(1,u)**2.2 if i<12 else (-84,-77,-80,-84)[i-12];y=34-16*min(1,u)
        Z.append(shot(bike(-26*i,10*min(1,u)),rx(r,0),(0,.0,0),yaw=y,pitch=20,ext=1.95*520/300,cen=(0,.40,0),w=330,h=520,aon=10))
    sv('crash',[k_(d) for d in Z]);pr('crash',Z[::3])
if 'prop' in W_:
    o={};q=dict(ext=2.5,cen=(0,0,0),yaw=24,pitch=-6,w=200,h=260,aon=16)
    for n,p in(('g',None),('g1',1),('g2',-1)):o[n]=k_(shot(guard(p),**q))
    d=shot(watch(),ext=3.1,cen=(0,.18,0),w=200,h=230,aon=24,yaw=0,pitch=0);o['w']=kn(d);o['wc']=[float(x) for x in d['pix'](np.array([0,0,.05]))];o['wr']=float(.855*d['view']['s'])
    d=shot(watch(),ext=3.1,cen=(0,.18,0),w=200*1,h=230,aon=24,yaw=0,pitch=0)
    d=shot(scalpel(),ext=3.3,cen=(0,.80,0),w=90,h=300,yaw=24,pitch=0,aon=24);o['s']=k_(d);o['tip']=[float(x) for x in d['pix'](np.array([-.02,-.72,0]))]
    sv('prop',o);pr('prop',[dict(im=v['im'],m=v['m']) for v in o.values() if isinstance(v,dict)])
BR=dict(broken=1,bendd=9,back=.012,ov=.012,tipz=-16)
if 'leg' in W_:
    a=Lg.scene(trous='torn',yaw=-18,pitch=8,ext=.62,cen=(.165,-.640,-.03),aon=24,**BR);b=Lg.scene(trous='torn',yaw=-22,pitch=8,ext=.33,cen=(.172,-.628,-.03),aon=24,aol=.03,**BR);sv('leg',[k_(a),k_(b)]);pr('leg',[a,b])
if 'lid' in W_:
    K=dict(ext=.40,cen=(.165,-.640,-.03),yaw=0,pitch=6,aon=20,aol=.035);Z=[Lg.scene(lidp=dict(th=x),**K) for x in(0,14,30,48,66,84,100,112)];Z[0]=Lg.scene(window=0,**K);B=Lg.scene(broken=1,bendd=5,back=.012,ov=.006,tipz=-14,**K)
    L=Lg.lid(Lg.PT,55,tilt=0);
    for i,(m,p) in enumerate(zip(L,(Lg.SKN,Lg.SKN,Lg.FAT,Lg.FAT))):O._C[f'L{i}']=[('l',m)]
    fly=[]
    for y in range(0,360,45):
        c=np.concatenate([m.vertices for m in L]).mean(0);fly.append(sprite([(f'L{i}','.',p,s) for i,(p,s) in enumerate(((Lg.SKN,'skin'),(Lg.SKN,'skin'),(Lg.FAT,'wet'),(Lg.FAT,'wet')))],w=180,h=260,ext=.26,cen=tuple(c),yaw=y+20,pitch=20,aon=12,aol=.03))
    c=Z[3]['pix'];sv('lid',dict(L=[k_(d) for d in Z],B=k_(B),fly=[k_(d) for d in fly],bone=[tuple(map(float,c(np.array([x,y,-.01])))) for x,y in((.155,-.60),(.160,-.66),(.163,-.71))]));pr('lid',[Z[0],Z[3],Z[7],B]);pr('fly',fly)
if 'er' in W_:
    K=dict(ext=.62,cen=(.165,-.638,-.03),yaw=0,pitch=8,aon=18);BG=dict(BR,tipz=0,back=.006);S=lambda **k:Lg.scene(trous='cut',**{**K,**k});E={}
    E['open']=S(**BR);E['g']=S(gauze=1,**BG);st=[]
    for x in lin(9,0,8):q=x/9;st.append(S(broken=1,bendd=x,back=.006*q,ov=.012*q,tipz=0,gauze=1,film=0))
    fm=[]
    for x in lin(9,0,8):q=x/9;fm.append(S(broken=1,bendd=x,back=.006*q,ov=.012*q,tipz=0,gauze=1,film=1)['nm']=='film')
    sp_=[S(broken=1,bendd=0,gauze=1,splint=x) for x in(.09,.06,.03,.012,0)];ss_=[S(broken=1,bendd=0,gauze=1,splint=0,strap=x) for x in(.25,.5,.75,1)]
    sv('er',dict(open=k_(E['open']),g=k_(E['g']),gm=E['g']['nm']=='gauze',st=[k_(d) for d in st],fm=fm,sp=[k_(d) for d in sp_],ss=[k_(d) for d in ss_]));pr('er',[E['open'],E['g'],st[3],sp_[0],ss_[-1]])
    K2=dict(ext=.36,cen=(.168,-.632,-.03),aol=.03);c=S(**{**BR,**K2});sv('erc',k_(c));pr('erc',[c])
if 'foot' in W_:
    d=Lg.scene(window=0,yaw=4,pitch=48,ext=.33,cen=(.185,-.850,.03),aol=.03,aon=24);pz=[tuple(map(float,d['pix'](np.array([x,Lg.zf(x,-.86) and -.86 if 0 else y,z])))) for x,y,z in((.155,-.84,.03),(.155,-.88,.09))];o=k_(d);sv('foot',o);pr('foot',[d])
if 'hand' in W_:
    sys.path.insert(0,'/home/claude/px/vid/rvspray');import hnd
    Z=[]
    def H_(C,S,pal,yaw=180,pitch=0,roll=0,ext=3.4,cen=(0,.1,0),w=260,h=420,sl=0):
        m,J=hnd.norm(*hnd.hand(C,S));O._C['hh']=[('h',m)];d=sprite([('hh','.',pal,'skin')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=24,aol=.3,edge=.004);d['tips']={k:tuple(map(float,d['pix'](v[3]))) for k,v in J.items()};d['kn']={k:tuple(map(float,d['pix'](v[0]))) for k,v in J.items()};d['wr']=tuple(map(float,d['pix'](np.zeros(3))));return d
    pul=H_({2:(6,16,10),3:(8,18,10),4:(12,22,12),5:(60,70,40),1:(18,24,20)},{2:0,3:0,4:-1,5:-4,1:-10},Lg.BLU,pitch=-14);pt=H_({2:(3,8,5),3:(66,86,44),4:(72,88,46),5:(74,86,46),1:(26,36,30)},{2:0,3:0,4:-3,5:-7,1:-26},Lg.BLU,pitch=-10)
    pat0=H_({2:(10,18,10),3:(12,20,11),4:(14,24,12),5:(16,26,12),1:(4,10,10)},{2:4,3:1,4:-3,5:-8,1:4},Lg.SKN,pitch=0,ext=2.9,cen=(0,.2,0),w=300)
    gr=H_({2:(34,44,20),3:(66,60,30),4:(74,66,34),5:(76,66,34),1:(26,30,8)},{2:0,3:0,4:-3,5:-7,1:-24},Lg.BLU,yaw=150,pitch=0)
    f=lambda d:dict(im=d['im'],m=d['m'],tips=d['tips'],kn=d['kn'],wr=d['wr']);sv('hand',dict(pul=f(pul),pt=f(pt),gr=f(gr)));pr('hand',[pul,pt,gr])
if 'nick' in W_:
    K=dict(ext=.40,cen=(.165,-.640,-.03),yaw=0,pitch=6,aon=20,aol=.035);d=Lg.scene(window=0,**K);P=d['P'];x,y=P[...,0],P[...,1];z=np.full(8,0)
    b=Lg.scene(broken=1,bendd=0,back=.004,ov=.004,tipz=-2,window=1,**K);bn=np.isin(b['nm'],['up','lo'])
    U,uc,Lo,lc,FU,fuc,FL,flc=Lg.FR;f=Lg.bend(5,back=.004,ov=-.003,pv=np.array([.15,Lg.FY,-.05]));T=[(U,Lg.BON),(T_(f(Lo.vertices,1)+[.007,0,0],Lo.faces,process=False),Lg.BON),(FU,Lg.BON),(T_(f(FL.vertices,1)+[.007,0,0],FL.faces,process=False),Lg.BON)]
    for i,(m,p) in enumerate(T):O._C[f'x{i}']=[(f'x{i}',m)]
    XR=hx('04080e 0a1826 163044 285068 44788e 6aa0b2 98c4d0 c4e2e8 e8f6f8 ffffff ffffff');q=sprite([(f'x{i}','.',XR,'bone') for i in range(4)],w=300,h=520,**K)
    pn=tuple(map(float,d['pix'](np.array([.150,-.612,float(Lg.zf(.150,-.612))]))));sv('nick',dict(leg=k_(d),x=k_(q),pn=pn));pr('nick',[d,q]);print(pn)

if 'pat' in W_:
    sys.path.insert(0,'/home/claude/px/vid/carpal');import handrig as R
    R.SK=Lg.SKN[1:11];R.RD=np.clip(Lg.SKN[1:11].astype(float)*[1.05,.97,.95],0,255).astype(np.uint8)
    c=R.wr+R.u*.25;o=R.shot(R.Rv(R.u,-R.n),c,3.0,300,460,aon=24,curl={2:(10,18,10),3:(12,20,11),4:(14,24,12),5:(16,26,12),1:(4,10,10)},spr={2:4,3:1,4:-3,5:-8,1:4});im=R.view(o);d=dict(im=im,m=o['m'],kn={k:tuple(map(float,v[0])) for k,v in o['jp'].items()},wr=tuple(map(float,o['wr'])));sv('pat',d);pr('pat',[d]);print(d['kn'],d['wr'])

if 'lamp' in W_:
    R=1.;dish=lathe([(0,.30),(.35,.28),(.8,.18),(1.,.02),(1.02,-.04),(.97,-.06),(.93,0.),(0,.02)]);T=[]
    for i in range(7):
        a=i*np.pi/3;r=0 if i==6 else .60;T.append(T_(lathe([(0,.02),(.21,.01),(.235,-.03),(.25,-.03)]).vertices*[1,1,1]+[r*np.cos(a),r*np.sin(a),-.0],lathe([(0,.02),(.21,.01),(.235,-.03),(.25,-.03)]).faces,process=False))
    bulbs=cat(*[ell((0 if i==6 else .60*np.cos(i*np.pi/3),0 if i==6 else .60*np.sin(i*np.pi/3),-.03),(.20,.20,.05),1.) for i in range(7)]);arm=tube(cur([(0,0,.3),(0,.2,.55),(0,1.0,.7),(.1,2.2,.7)],30),.07,14)
    M=rx(0);P=[(dish,MET,'cartilage','d'),(cat(*T),MET,'smooth','r'),(bulbs,GLS,'smooth','b'),(arm,MET,'cartilage','a')];Q=rx(180,1)
    d=shot(P,Q@rx(0),w=300,h=300,ext=3.2,cen=(0,.45,0),yaw=0,pitch=-52,aon=16,aol=.3);sv('lamp',kn(d));pr('lamp',[d])
if 'nurse' in W_:
    d=pickle.load(open('/home/claude/px/assets/headm_f.pkl','rb'));print({k:(v.shape if hasattr(v,'shape') else v) for k,v in d.items()});show([d],A+'_nurse.png',k=1)
