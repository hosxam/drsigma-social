"""bin close-up, hand, blister pack, tablet, mower on tablet wheels, cream tube"""
from kitch import *
import geope as GP
A=sys.argv[1:];OUT=A_+'props.pkl';O_=pickle.load(open(OUT,'rb')) if os.path.exists(OUT) else {}
SIL=hx('20263a 38425c 56627e 7886a0 9caabe bcc8d6 d8e0e8 eef2f6 fcfdff ffffff ffffff');RD=hx('30040e 5a0a18 8c1424 bc2432 e04040 f46a58 fc9880 ffc8b0 ffe8dc ffffff')
def spr(parts,cam,w,h,aon=10,g=.90,b=.03):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.2,edge=.012,line=(16,8,24));a=pal_(d,d['v']*g+b);a[d['e']]=(16,8,24);m=d['m'];o=m&~(cv2.erode(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0);a[o]=(16,8,24);return np.dstack([np.clip(a,0,255),m*255]).astype(np.uint8),d
T=lambda m,R=np.eye(3),t=(0,0,0):trimesh.Trimesh(np.asarray(m.vertices)@np.asarray(R).T+np.array(t),m.faces,process=False)
def tablet(r=.16,h=.085):
    return lathe([(.001,-h/2),(r*.80,-h/2),(r*.94,-h*.40),(r,-h*.25),(r,h*.25),(r*.94,h*.40),(r*.80,h/2),(.001,h/2)],56)
def tabparts(R=np.eye(3),t=(0,0,0),r=.16,h=.085):
    s=[T(rbox(-r*.80,r*.80,h/2-.002,h/2+.0015,-r*.035,r*.035,.001,1),R,t),T(rbox(-r*.80,r*.80,-h/2-.0015,-h/2+.002,-r*.035,r*.035,.001,1),R,t)];return [(T(tablet(r,h),R,t),None,WHT,'gloss','tab'),(cat(*s),None,SIL[:6],'x','score')]
if 'bin' in A:
    bx,bz=0.,.02;CB=camera(-10,33,600,(bx+.02,FLR+.40,bz));d=render(room_()[:7]+bin_(bx,bz,1.),CB,aon=12,aol=.3,edge=.012,pls=PL0);o=day(d);nm=np.array(d['names']+['']);p=nm[d['pid']];X_w=d['X'];rr=np.hypot(X_w[...,0]-bx,X_w[...,2]-bz)
    fr=(p=='bin')&(X_w[...,2]>bz+.004)&(rr>.13*.90);q=proj(CB,np.array([[bx,FLR+.36,bz],[bx,FLR+.1,bz]]));O_['bin']=dict(im=o['im'],front=fr|(p=='ped'),mouth=tuple(q[0,:2]),deep=tuple(q[1,:2]));d2=render(room_()[:7]+bin_(bx,bz,.0),CB,aon=12,aol=.3,edge=.012,pls=PL0);O_['bin']['shut']=day(d2)['im'];cv2.imwrite(HERE+'t/p1.png',np.concatenate([o['im'],O_['bin']['shut'],np.where(fr[...,None],o['im'],0)],1)[...,::-1])
if 'pack' in A:
    def pack():
        w,h=.085,.052;P=[(rbox(-w,w,-.0022,.0022,-h,h,.002,3),None,SIL,'gloss','foil')];H_=[];F_=[];r=np.random.default_rng(1)
        for i in range(4):
            for j in range(2):
                x,z=(-1.5+i)*.040,(-.5+j)*.048;H_.append(T(cyl((0,0,0),(0,.0034,0),.0145,22),t=(x,0,z)))
                for k in range(7):
                    a=k*.9+r.uniform(-.2,.2);c0,s0=math.cos(a),math.sin(a);e=np.array([[x+.0145*math.cos(a-.36),.003,z+.0145*math.sin(a-.36)],[x+.0145*math.cos(a+.36),.003,z+.0145*math.sin(a+.36)],[x+(.013+.012*r.random())*c0,.011,z+(.013+.012*r.random())*s0]]);F_.append(trimesh.Trimesh(e,[[0,1,2],[0,2,1]],process=False))
        return P+[(cat(*H_),None,hx('0a0c1c 10142a 181e3a 20284a'),'x','hole'),(cat(*F_),None,SIL,'gloss','flap')]
    base=pack();o=[]
    for i in range(10):
        q=i/9;R=rot(62-30*q,0,0)@rot(0,20+150*q,0)@rot(0,0,14*math.sin(q*6));o.append(spr([(T(m,R),v,p,s,n) for m,v,p,s,n in base],camera(0,0,760,(0,0,0)),180,150,8)[0])
    O_['pack']=o;o=[]
    for op in(0.,1.):
        cu={2:(lp(38,8,op),lp(42,10,op),lp(20,6,op)),3:(lp(44,14,op),lp(46,14,op),20*(1-op)+6),4:(lp(52,20,op),lp(52,20,op),lp(24,8,op)),5:(lp(58,26,op),lp(56,24,op),lp(26,10,op)),1:(lp(18,-6,op),lp(20,6,op),lp(24,6,op))}
        m,I=GP.hand(cu,{2:lp(2,8,op),3:lp(1,2,op),4:-3*op-1,5:-9*op-2,1:lp(6,-6,op)});h_,f=GP.place(m,I,(0,.12,0),(-.55,-1.,.10),(.62,-.1,1.),.115);sl=GP.sleeve(m,I,0,.16,-.30);sl=trimesh.Trimesh(f(sl.vertices),sl.faces,process=False)
        a,d=spr([(h_,None,SK_,'skin','hand'),(sl,None,PEA,'cloth','slv')],camera(0,0,600,(.03,.06,0)),220,260,10,.92,.04);o.append(a)
    O_['hand']=o;import pr3;pr3.show(O_['pack'][::3]+o,HERE+'t/p2.png',k=1.4,bg=(220,160,70))
if 'mow' in A:
    def mower(i,n=12):
        q=i/n;a=-180*q;P=[];rw=.17;Rz=lambda a:rot(0,0,a);Q_=rot(90,0,0)
        for z in(.27,-.27):P+=[(m,v,p,s,'w%d'%(z>0)) for m,v,p,s,_ in tabparts(Rz(a)@Q_,(0,0,z),rw,.075)]
        P.append((cat(*[cyl((0,0,s*.31),(0,0,s*.325),.035,18) for s in(-1,1)]),None,RD,'gloss','hub'))
        bl=[]
        for k in range(5):
            f=lambda u,v,k=k:(lambda th,r:(.15+r*math.cos(th),-.045+r*math.sin(th),lp(-.215,.215,u)))(math.radians(72*k-144*q)+u*1.5,lp(.035,.118,v));bl.append(grid(f,26,4))
        P.append((cat(*bl),None,SIL,'gloss','reel'));P.append((cyl((.15,-.045,-.22),(.15,-.045,.22),.02,14),None,SIL,'gloss','ax'))
        P.append((cat(grid(lambda u,v:(.10+.20*math.cos(lp(.30,2.9,u)),.0+.20*math.sin(lp(.30,2.9,u)),lp(-.225,.225,v)),30,8),*[cyl((.0,.0,s*.225),(.15,-.045,s*.225),.022,12) for s in(-1,1)]),None,TUR,'gloss','deck'))
        P.append((cat(*[cyl((-.02,.04,s*.17),(-.52,.62,s*.10),.016,12) for s in(-1,1)],cyl((-.36,.435,-.125),(-.36,.435,.125),.012,10)),None,RD,'gloss','hand'));P.append((cyl((-.53,.63,-.20),(-.53,.63,.20),.026,16),None,P2['dark'],'gloss','grip'));P.append((cyl((-.17,-.12,-.20),(-.17,-.12,.20),.045,18),None,P2['dark'],'gloss','roll'));P.append((cyl((-.0,0,-.20),(-.17,-.12,-.20),.014,8),None,RD,'x','arm'));return P
    C_=camera(-32,16,190,(-.12,.20,0));o=[spr(mower(i),C_,190,180,8)[0] for i in range(12)];g=proj(C_,np.array([[0,-.17,0],[.30,-.10,0]]),190,180);O_['mow']=o;O_['mowg']=[tuple(x[:2]) for x in g];pr3=__import__('pr3');pr3.show([o[0],o[3],o[6]],HERE+'t/p3.png',k=2.4,bg=(130,60,130));print(O_['mowg'])
if 'tab' in A:
    o=[]
    for i in range(10):q=i/9;o.append(spr(tabparts(rot(lp(70,35,q),0,lp(-20,10,q))@rot(0,30*q,0),(0,0,0),.16,.085),camera(0,0,300,(0,0,0)),130,130,12)[0])
    def tube(sq):
        def f(u,v):
            a=v*2*math.pi;k=u**1.6;r=.085*(1-.10*sq*math.exp(-((u-.55)/.18)**2)*3);rx=lp(.085,.118,k);ry=lp(r,.006,k);return (lp(-.12,.36,u),ry*math.sin(a),rx*math.cos(a))
        P=[(cat(grid(f,60,60),rbox(.355,.40,-.008,.008,-.12,.12,.004,2)),None,WHT,'gloss','tube')];P.append((lathe([(.085,0),(.070,.03),(.040,.045),(.034,.09),(.001,.09)],40,rot(0,0,90),(-.12,0,0)),None,WHT,'gloss','neck'));b=lambda u,v:(lambda q:(q[0],q[1]*1.02+ (.001 if q[1]>0 else -.001),q[2]*1.006))(f(lp(.16,.34,u),v));P.append((grid(b,20,60),None,LEA,'gloss','band'));return P
    R=rot(52,0,0);R2=rot(0,0,24);tb=[]
    for s in(0,.5,1.):tb.append(spr([(T(m,R2@R),v,p,st,n) for m,v,p,st,n in tube(s)],camera(0,0,330,(.10,.03,0)),230,170,12)[0])
    n_=(R2@R@np.array([-.21,0,0])-[.10,.03,0])*330;O_['tab']=o;O_['tube']=tb;O_['noz']=(115+n_[0],85-n_[1]);pr3=__import__('pr3');pr3.show([o[0],o[5],o[9],tb[0],tb[2]],HERE+'t/p4.png',k=2,bg=(110,170,110))
pickle.dump(O_,open(OUT,'wb'));print(time.time()-T0)
