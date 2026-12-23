from fprops import *
import time
T0=time.time();T_='/home/claude/px/vid/yellowlunch/t/'
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
def keep(d):return dict(im=d['im'],su=d['su'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],X=d['X'].astype(np.float16),sh=d['sh'].astype(bool))
FQ['car']=hx('3a0c02 681a04 983006 c44a0a e2661a f28434 fca456 ffc484 ffdeb4 fff2de ffffff');FQ['pea']=hx('0a1c06 14340c 225214 347420 4c942e 6ab044 8cc864 b0dc8c d2ecb8 eef8e0 ffffff')
FQ['tur']=hx('04202c 083646 0c5064 146e84 228ea2 3cacbc 64c6d0 94dce0 c4eeee e8fafa ffffff');FQ['terr']=hx('2a0c08 4a1a10 6c2a1a 904028 b2583a cc7450 e09470 eeb494 f8d2ba fdeade ffffff')
FQ['oli']=hx('0c0a08 1a1610 2a2418 3c3422 52482e 6c603e 8c7e56 aca076 ccc4a0 e8e2cc ffffff');FQ['bread']=hx('3a1a08 5e2e0e 864818 a86426 c48038 d89a4e e6b46a f0ca88 f8dea8 fcecc8 fff8e4');FQ['tom']=hx('300408 54080e 801018 aa1c22 cc3230 e25444 f07e62 f8a88a fccfb8 ffeade ffffff')
FQ['orz']=hx('3a1002 6a2204 9a3a06 c85a0a e87a14 fa9a28 ffb850 ffd080 ffe6b0 fff4dc ffffff')
def olivier(n,seed,R,hs,dome=.055):
    """creamy salad: potato, carrot cubes, peas, egg, all folded in mayonnaise"""
    r=np.random.default_rng(seed);C=[];K=[];P_e=[];pts=[]
    f=lambda q:dome*(1-(q/R)**2)
    for i in range(n*40):
        a=r.uniform(0,6.283);q=np.sqrt(r.uniform())*R*.90;p=np.array([q*np.sin(a),f(q)+r.uniform(-.012,.004)*hs/.02,q*np.cos(a)]);kd=r.choice(3,p=(.44,.26,.30));s=(1.,.72,.62)[kd]
        if all(np.linalg.norm(p-o)>hs*(s+z)*.92 for o,z in pts):
            pts.append((p,s))
            if kd==0:C.append(rcube(p,hs*np.array(r.uniform(.8,1.1,3)),r.uniform(0,360,3)))
            elif kd==1:K.append(rcube(p+[0,hs*.35,0],hs*.66*np.array(r.uniform(.85,1.1,3)),r.uniform(0,360,3),.25))
            else:P_e.append(ball(p+[0,hs*.35,0],(hs*.60,)*3))
        if len(pts)>=n:break
    m=lathe([(R*x,f(R*x)+hs*.16) for x in np.linspace(0.,1,40)],110);v=np.asarray(m.vertices);v[:,1]+=hs*.34*np.sin(v[:,0]/hs*1.3+np.sin(v[:,2]/hs*.7))*np.cos(v[:,2]/hs*1.1)
    return [(m,'mayo','mayo','mayo'),(cat(*C),'pot','mayo','potato'),(cat(*K),'car','gloss','carrot'),(cat(*P_e),'pea','gloss','pea')]
def put3(L,t=(0,0,0),s=1.,yaw=0):return [(mv(m,t,(0,yaw,0),s),None,FQ[p],st,n) for m,p,st,n in L]
def sbowl(t=(0,0,0),s=1.,yaw=0,n=70):
    b=lathe([(0,.0),(.10,0),(.10,.010),(.15,.040),(.196,.100),(.214,.150),(.222,.153),(.226,.148),(.21,.095),(.165,.035),(.11,.0),(0,0)][::-1],110)
    b=lathe([(0,.012),(.11,.014),(.17,.060),(.200,.125),(.208,.150),(.218,.154),(.216,.125),(.186,.052),(.118,.0),(0,0)],110)
    L=[(b,'tur','gloss','bowl')]+[(mv(m,(0,.112,0)),p,st,nn) for m,p,st,nn in olivier(n,4,.196,.021,.060)];return put3(L,t,s,yaw)
def spoon(load_=0,seed=3):
    """bowl of the spoon at the origin, handle along +x"""
    def g(u,v):
        a=2*np.pi*u;r=v;return (.046*r*np.cos(a)*(1+.10*np.cos(a)),-.017*(1-r*r)+.002,.031*r*np.sin(a))
    b=grid(g,60,14);b2=mv(b,(0,-.0030,0));rim=cat(*[ball(np.array(g(u,1.))+[0,-.001,0],(.0022,)*3) for u in np.linspace(0,1,320)])
    h=[]
    for u in np.linspace(0,1,260):h.append(ball((.046+.30*u,.002+.030*np.sin(u*2.6),0),(.006,.0026,.0042+.0050*np.clip((u-.35)/.65,0,1)**1.4+.002*(1-u)**6)))
    L=[(cat(b,b2,rim,*h),'sil','gloss','spoon')]
    if load_:L+=[(mv(m,(0,.001,0)),p,st,nn) for m,p,st,nn in olivier(17,seed,.040,.0095,.022)]
    return L
def fruit():
    r=np.random.default_rng(2);pt=[]
    for i in range(400):
        a=r.uniform(0,6.28);q=.17*np.sqrt(r.uniform());p=np.array([q*np.sin(a),.115+.09*(1-(q/.17)**2),q*np.cos(a)])
        if all(np.linalg.norm(p-u)>.078 for u in pt):pt.append(p)
    return [(lathe([(0,.02),(.08,.02),(.20,.08),(.235,.12),(.24,.12),(.21,.07),(.09,.0),(0,0)],70),'china','gloss','fbowl'),(cat(*[ball(p,(.046,)*3) for i,p in enumerate(pt) if i%3]),'orz','gloss','orange'),(cat(*[ball(p,(.043,.040,.050)) for i,p in enumerate(pt) if i%3==0]),'lem','gloss','lemon')]
def breads():
    r=np.random.default_rng(5);o=[]
    for i in range(7):o.append(mv(ball((0,0,0),(.095,.020,.082)),(.10*np.sin(i*.95),.035+.013*i,.055*np.cos(i*2.1)),(r.uniform(-9,9),i*50,r.uniform(-9,9))))
    k=[];
    for j in range(5):
        for i in range(70):a=2*np.pi*i/70;R=.150+.012*j;k.append(ball((R*np.sin(a),.012+.016*j+.005*np.sin(a*17+j*np.pi),R*np.cos(a)),(.013,.009,.013)))
    return [(cat(*k),'bread','x','basket'),(cat(*o),'bread','rice','flat')]
def greens():
    r=np.random.default_rng(8);tm=[];cu=[]
    for i in range(16):a=i*2.4;q=.035+.033*np.sqrt(i);tm.append(mv(ball((0,0,0),(.030,.026,.030)),(q*np.sin(a),.060+.02*(1-q/.2),q*np.cos(a))))
    for i in range(20):a=i*2.4+1.1;q=.02+.034*np.sqrt(i);cu.append(mv(trimesh.creation.cylinder(radius=.030,height=.010,sections=24),(q*np.sin(a),.066+.03*(1-q/.2),q*np.cos(a)),(70+r.uniform(-25,25),a*57,0)))
    return [(lathe([(0,.012),(.12,.014),(.19,.055),(.20,.055),(.14,.0),(0,0)],70),'china','gloss','gp'),(leafs(0,.045,0,.10,.10,14,3,.10),'chive','gloss','leaf'),(leafs(0,.045,0,.02,.02,9,4,.12),'chive','gloss','leaf2'),(cat(*tm),'tom','gloss','tomato'),(cat(*cu),'pea','gloss','cuke')]
def rice():return [(lathe([(0,.012),(.13,.014),(.20,.050),(.215,.052),(.15,.0),(0,0)],80),'tur','gloss','rp'),(lathe([(0,.120),(.06,.112),(.12,.088),(.17,.055),(.19,.042)],80),'rice','rice','rice'),(cat(*[drum((.075*np.sin(a),.115,.075*np.cos(a)),(14,np.degrees(a)+20,0),0)[1] for a in(0,1.26,2.5,3.8,5.)]),'roast','roast','chick')]
def cup(x,z):return [(mv(lathe([(0,.004),(.030,.004),(.038,.10),(.041,.10),(.034,0),(0,0)],30),(x,0,z)),None,FQ['tur'],'gloss','cup')]
def tablecl(x0,x1,z0,z1,y=-.004):
    f=lambda u,v:(x0+(x1-x0)*u,y+.003*np.sin(u*31+2*np.sin(v*9))*np.sin(v*17),z0+(z1-z0)*v);return (grid(f,70,90),None,FQ['cloth'],'x','cloth')
SUNV=np.array([.62,-.95,.28])
if __name__=='__main__':
    w=sys.argv[1:]
    if 'buffet' in w:
        P=sbowl((0.02,0,.10),1.12)+put3(rice(),(-.36,0,-.30),1.,10)+put3(fruit(),(.40,0,-.36),.86)+put3(greens(),(-.36,0,.50),1.,20)+put3(breads(),(.38,0,.52),1.,0)+put3(platter_((0,0,0)),(0,0,0)) if 0 else sbowl((0.02,0,.06),1.12)+put3(rice(),(-.35,0,-.36),1.05,10)+put3(fruit(),(.36,0,-.40),.88)+put3(greens(),(-.33,0,.50),1.,20)+put3(breads(),(.36,0,.49),1.,0)
        P+=put3([(m,None,None,None) for m in ()])+[(mv(m,(.10,0,-.98)),r,c,st,n) for m,r,c,st,n in platter(yaw=20,s=.80)]+cup(-.02,-.52)+cup(.02,.62)+cup(-.55,.10)+[tablecl(-1.2,1.2,-2.6,1.6)];C_=camera(0,40,275,(0,.03,.0));d=render(P,C_,aon=20,aol=.2,edge=.012,shadow=SUNV);o=keep(d);o['bp']=proj(C_,np.array([.02,.19,.06])).tolist();dump('buffet',o);show([(d['im'],None),(d['su'],None)],T_+'buffet.png',2)
    if 'bowl' in w:
        C_=camera(0,38,560,(0,.085,0));d=render(sbowl(n=80)+[tablecl(-.6,.6,-1.2,.9)],C_,aon=22,aol=.12,edge=.008,shadow=SUNV);o=keep(d);o['c']=proj(C_,np.array([0,.17,0])).tolist();dump('bowl',o);show([(d['im'],None),(d['su'],None)],T_+'bowl.png',2)
    if 'macro' in w:
        L=olivier(150,11,.40,.030,.02);d=render(put3(L),camera(14,38,1000,(0,.02,-.05)),aon=22,aol=.06,edge=.006,shadow=SUNV);dump('macro',keep(d));show([(d['im'],None),(d['su'],None)],T_+'macro.png',2)
    if 'spoon' in w:
        o={}
        for n,l in(('full',1),('empty',0)):
            for k,cam in(('front',camera(-24,18,1500,(.04,.0,0))),('dip',camera(-60,34,900,(.09,.02,0)))):
                d=render(put3(spoon(l)),cam,w=460,h=260,aon=16,aol=.04,edge=.004);o[n+k]=dict(im=d['im'],m=d['m'],c=proj(cam,np.zeros(3),460,260)[:2].tolist())
        dump('spoon',o);show([(o[k]['im'],o[k]['m']) for k in o],T_+'spoon.png',1)
