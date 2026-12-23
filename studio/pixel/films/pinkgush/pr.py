"""things: the rug over the hole (floor cut open, same framing as the wall section), running clogs in a corridor"""
from geo import *
import time;t0=time.time()
from room import pal_,q8
A_='/home/claude/px/vid/pinkgush/a/'
R_=dict(rug=hx('2a0a14 4a1222 701c2e 96293a b83a42 d0564e e0785e eca07a f6c8a0 fce6c8 fffaf0'),wood=hx('1c0e08 321a0e 4e2a16 6c3e20 8a542c a66c3a c0874c d6a366 e8c088 f4dcb0 fff4da'),dark=hx('07060c 0c0a14 14101e 1c1628 261e34 322a42 403650 50465f 665a74 80748c a094aa'),
 wall=hx('0e1a2c 172842 213a5a 2e4e72 406588 567c9c 7296b0 94b0c4 b6cad6 d8e4e8 f4f8f8'),trim=hx('4a4458 6a6478 8a8498 aaa4b4 c4c0cc d8d4dc e8e6ea f4f2f4 fcfcfc ffffff ffffff'),slip=hx('2a2e36 40464f 5a626c 767f8a 929ba5 aeb6be c8ced4 dee2e6 eef0f2 fafafa ffffff'),jean=hx('060a1e 0e1632 182348 243462 34497e 47619a 607cb2 7f99c8 a2b8dc c8d6ec eef4fc'))
r=np.random.default_rng(6);HWd=.158
def jag(z,s):return HWd+.030*np.sin(z*23+s*2)+.018*np.sin(z*61+s)
def floor():
    P=[];b=[];zs=np.arange(-.70,.30,.111)
    for i,z in enumerate(zs):
        z1=z+.107
        for s in(-1,1):
            e=HWd+.022*r.uniform(-1,1) if z>-.36 else .0
            # broken end: splintered teeth
            pts=[];n=7
            for j in range(n):pts.append((s*(e+(.030 if j%2 else -.022)*r.uniform(.4,1.2)),lp(z,z1,j/(n-1))))
            V=[];F=[]
            for x,zz in pts:V+=[(x,0,zz),(s*1.2,0,zz),(x+s*.010,-.045,zz),(s*1.2,-.045,zz)]
            for j in range(n-1):
                a=4*j;c=a+4
                F+=[[a,a+1,c],[c,a+1,c+1],[a+2,c+2,a+3],[c+2,c+3,a+3],[a,c,a+2],[c,c+2,a+2]]
            F+=[[0,2,1],[1,2,3],[4*n-4,4*n-3,4*n-2],[4*n-3,4*n-1,4*n-2]];b.append(flat(trimesh.Trimesh(np.array(V),np.array(F),process=False)))
    P.append((cat(*b),None,R_['wood'],'wood2','boards'))
    P.append((cat(*[BX(s*.42-.035,s*.42+.035,-.22,-.046,-.70,.28) for s in(-1,1)],*[BX(s*.86-.035,s*.86+.035,-.22,-.046,-.70,.28) for s in(-1,1)]),None,R_['wood'],'wood3','joist'))
    P.append((BX(-1.3,1.3,-1.6,-1.5,-.9,.4),None,R_['dark'],'x','deep'));P.append((BX(-1.3,1.3,-1.6,.0,-.76,-.71),None,R_['dark'],'brick','found'))
    P.append((BX(-1.3,1.3,.0,1.3,-.76,-.71),None,R_['wall'],'wall','wall'));P.append((BX(-1.3,1.3,.0,.10,-.71,-.69),None,R_['trim'],'x','skirt'))
    return P
RX=.262
def rugm(sag,cx=.0):
    def y(x,z):q=np.clip(1-np.abs((x-cx)/.122)**2.2,0,1)**1.3*np.exp(-((z-.05)/.24)**2);return .012+.0025*np.sin(x*31+z*9)-sag*q
    def f(u,v):x=lp(-RX,RX,u);z=lp(-.44,.255,v);return (x*(1-.10*sag*abs(x)),y(x,z)+.010,z)
    def g(u,v):x=lp(-RX,RX,u);return (x*(1-.10*sag*abs(x)),y(x,.255)+.010-.016*v,.255+.002*v)
    n=150;m=grid(f,n,n);m2=grid(g,n,4);fr=[]
    for s in(-1,1):
        for z in np.linspace(-.43,.25,54):
            x=s*RX;fr.append(cyl((x,.018,z),(x+s*(.045+.008*math.sin(z*90)),.006,z+.004*math.sin(z*200)),.0042,6))
    return [(cat(m,m2),None,R_['rug'],'x','rug'),(cat(*fr),None,R_['trim'],'x','fringe')],y
def foot(yb,x=.0,z=.05):
    """a slipper and a trouser leg stepping down on it (toe towards us)"""
    sl=rbox(x-.050,x+.050,yb,yb+.030,z-.12,z+.13,.014,4);v=np.asarray(sl.vertices).copy();k=1-.35*np.clip((np.abs(v[:,2]-z)-.06)/.07,0,1)**2;v[:,0]=x+(v[:,0]-x)*k;sl=trimesh.Trimesh(v,sl.faces,process=False)
    up=grid(lambda u,w:(x+.050*math.cos(math.pi*u)*(1-.25*w**3),yb+.024+.056*math.sin(math.pi*u)**.7*(1-.35*w**2),z+.0+.115*w),40,20)
    leg=loft([np.stack([x+(.060+.0035*math.sin(h*47+1.3*math.sin(h*19))*(1+.8*np.sin(th*2+h*9))+.016*h)*np.cos(th),np.full(40,yb+.055+h),z-.055+(.066+.0035*math.sin(h*41+1)+.02*h)*np.sin(th)],1) for h in np.linspace(0,.95,40) for th in [np.linspace(0,2*np.pi,40,endpoint=False)]])
    return [(cat(sl,up),None,R_['slip'],'cloth','slip'),(leg,None,R_['jean'],'cloth','leg')]
CR=camera(0,24,460,(0,.03,0))
PLr=[((-.7,1.1,.7),1.3,.2),((.8,.9,.2),1.0,.25)]
def persian(d,k):
    """pattern woven from room x,z"""
    X=d['X'][...,0]/RX;Z=(d['X'][...,2]+.0925)/.3475;b=np.maximum(np.abs(X),np.abs(Z));t=np.zeros(X.shape);col={}
    L=[((b>.93),2),((b>.90)&(b<.93),9),((b<=.90)&(b>.72)&(np.abs(np.sin(X*19))*np.abs(np.sin(Z*17))>.55),8),((b>.69)&(b<.72),9)]
    dm=np.abs(X)/.62+np.abs(Z)/.62;L+=[((dm<1)&(dm>.90),9),((dm<.62)&(dm>.52),9),((dm<.52),2),((dm<.30),8),((dm<.16),2),((dm<.90)&(dm>.62)&(np.sin(X*34)*np.sin(Z*34)>.45),8)]
    return [(k&q,i) for q,i in L]
def bake(P,cam,pls,ao,line=(16,10,22),ex=None):
    d=render(P,cam,aon=ao,aol=.18,edge=.010,pls=pls,line=line);v=.16+.60*d['v']+.24*np.minimum(d['PL'][0]*1.3,1.1);a=pal_(d,v);p=np.array(d['names']+[''])[d['pid']]
    if ex:
        gold=hx('4a2c10 8a5c22 c8943a eec468 fce6a4');navy=hx('0a1030 16204c 263670 40569a 6a84c0')
        for k,i in persian(d,p=='rug'):
            pl=navy if i==2 else gold;a[k]=pl[np.clip((v[k]*(1. if i==9 else .92)*5).astype(int),0,4)]
        k=p=='rug';w=(np.sin(d['X'][...,0]*1300)*np.sin(d['X'][...,2]*1300)>.3)&k;a[w]=a[w]*.88
    L0=np.minimum(d['PL'][0]*1.4,1.2)[...,None];L1=np.minimum(d['PL'][1],1.)[...,None];a=a*(np.array([.46,.48,.62])+q8(L0[...,0])*np.array([.72,.56,.32])+L1*np.array([.10,.10,.14]));k=(p=='clog')&(d['A'][...,1]<-.880);a[k]=np.array([236,238,244])*np.clip(.6+.5*v[k],0,1)[:,None];a[d['e']]=line;a[~d['m']]=(8,6,14);return np.clip(a,0,255).astype(np.uint8),p
def legs(ph):
    """clogs, scrub trousers and gown hem running along a corridor, seen low from the front quarter"""
    a=2*math.pi*ph;s=math.sin(a);c=math.cos(a);K=lambda s,c:dict(h=-42*s-10,k=max(0,38-70*c*1.)*.9+14)
    P=dict(root=(0,.05+.03*abs(c),0),rroot=(6,0,0),hipL=(-44*s-8,0,-2),hipR=(44*s-8,0,2),knL=(18+62*max(0,-c),0,0),knR=(18+62*max(0,c),0,0),anL=(-10+22*max(0,-s),0,0),anR=(-10+22*max(0,s),0,0),sc=1.,sx=.92)
    SCR=hx('04201c 08322c 0e4a40 166658 208272 309e8a 4cb8a0 78cfb6 a8e2cc d2f2e2 f4fdf6');U=dict(P,waist=(10,0,0),shL=(34*s-6,0,-10),shR=(-34*s-6,0,10),elL=(-70,0,0),elR=(-70,0,0))
    o=[pose('h_trou',P,SCR,'cloth','trou'),pose('h_boot',P,R_['jean'],'gloss','clog'),pose('b_tee',U,SCR,'cloth','tee'),armcut('m_slv',U,SCR,'cloth',lambda c:c[:,1]>.25),armcut('h_skinc',U,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.36))];return o
def corr():
    P=[(BX(-2.4,2.4,FL-.05,FL,-3.2,1.6),None,hx('16222c 243440 364a58 4c6472 66808e 829ca8 a0b6be bccdd2 d6e2e4 ecf2f2 ffffff'),'floor','floor')]
    for s in(1,):P.append((BX(s*1.02-.04,s*1.02+.04,FL,1.6,-3.2,1.6),None,R_['wall'],'wall','w%d'%s));P.append((BX(s*.98-.02,s*.98+.02,FL,FL+.12,-3.2,1.6),None,R_['trim'],'x','s%d'%s));P.append((BX(s*.97-.03,s*.97+.03,-.12,-.04,-3.2,1.6),None,R_['wood'],'wood3','r%d'%s))
    P.append((BX(-1.2,1.2,FL,1.6,-3.3,-3.2),None,R_['dark'],'x','end'));return P
if __name__=='__main__':
    A=sys.argv[1:];ao=5 if 'q' in A else 14
    if 'rug' in A:
        o=[];F_=floor()
        for sag,fy in((0,None),(0,.20),(.005,.035),(.06,None),(.10,None),(.135,None)):
            R,y=rugm(sag);yb=(y(0.,.05)+.014) if fy is None else fy
            P=F_+R+(foot(yb) if not(sag==0 and fy is None) else []);o.append(bake(P,CR,PLr,ao,ex=True)[0]);print(time.time()-t0,flush=True)
        pickle.dump(o,open(A_+'rug.pkl','wb'));cv2.imwrite(HERE+'t/rug.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
    if 'run' in A:
        o=[];cam=camera(38,9,300,(0,-.36,.0))
        for i in range(8):o.append(bake(corr()+legs(i/8),cam,[((-.6,1.2,.9),1.6,.2),((.6,1.,-.8),1.2,.25)],ao)[0]);print(time.time()-t0,flush=True)
        pickle.dump(o,open(A_+'run.pkl','wb'));cv2.imwrite(HERE+'t/run.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1,fy=1,interpolation=0))
