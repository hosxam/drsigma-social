"""sculpted things: nerve cells, brass thermostat, iron furnace, womb with its lining, gate"""
import sys;sys.path.insert(0,'/home/claude/px/vid/falsefire')
from pr3 import *
import film3 as F3,time
ramp=F3.ramp;OUT='/home/claude/px/vid/falsefire/';t0=time.time()
TEAL=hx('04141c 08262e 0c3c44 12565c 1c7478 309494 54b2ac 86cec2 baE6d8 e6faf0');HOT=hx('3a0606 640c08 94180a c42c0e ea4a16 fc7428 ffa044 ffc874 ffe8b0 fffbe6')
BR=hx('241004 48240a 703c12 985a1c bc7c2c d89e44 ecbe68 f8da98 fff0cc ffffff');IRN=hx('0a1012 121e20 1c2e2e 28403e 385450 4c6c64 688a7e 8ca89a b6ccbc e6f0e4');CU=hx('240a06 48180c 702a14 984222 bc6034 d6804e e8a274 f4c4a0 fce2cc ffffff')
def neuron(i):
    """soma with real tapering dendrites and a thick axon that leaves upward"""
    r=np.random.default_rng(20+i);s=S();s.ell((0,0,0),(.92,.84,.80),1,0);s.ell((.1,-.35,.05),(.72,.62,.66),1,0,.3)
    ax=[(0,.55,0),(.10*(i-1),1.15,-.1),(-.12*(i-1),1.75,-.1),(0,2.5,-.1),(0,3.4,-.1)];s.chain(ax,[.40,.22,.16,.15,.15],1,0,.35)
    for a0,L in zip(((200,250,295,340,160,22),(205,248,292,335,155,30),(198,245,288,338,165,18))[i],r.uniform(1.05,1.55,6)):
        a=math.radians(a0+r.uniform(-8,8));p=np.array([math.cos(a)*.70,math.sin(a)*.62,0]);pts=[p];d=np.array([math.cos(a),math.sin(a),r.uniform(-.25,.25)])
        for j in range(4):d=d+r.normal(0,.22,3);d/=np.linalg.norm(d);p=p+d*L*.27;pts.append(p)
        s.chain(pts,[.27,.17,.115,.085,.05],1,0,.22)
        for j in(2,3):
            b=d+r.normal(0,.7,3);b/=np.linalg.norm(b);q=pts[j];s.chain([q,q+b*.26,q+b*.5+r.normal(0,.07,3)],[.085,.06,.035],1,0,.1)
    sc=30.;o=s.render(150,240,0,.95,sc,3.5,.5);n1=noise(240,150,1.4,3+i);n2=noise(240,150,5,9+i);P=o['P'];nuc=np.exp(-(((P[...,0]+.05)/.36)**2+((P[...,1]-.02)/.34)**2)**3)*(P[...,2]>.2);nl=np.exp(-(((P[...,0]+.12)/.11)**2+((P[...,1]-.06)/.11)**2)**2)*(P[...,2]>.2)
    R=[]
    for p in(TEAL,HOT):im,m=shade(o,{1:(p,.55,1.02)},dz=.75,edge=.25,bump=.012*n2+.004*n1,tint=.03*n1+.05*n2-.17*nuc+.32*nl);R.append(im)
    c=np.array([75.,120+.95*sc]);seat=[(float(c[0]+x*sc),float(c[1]-y*sc)) for x,y in((-.52,.34),(.52,.34),(0,-.52),(-.62,-.22),(.62,-.22))]
    return dict(a=R[0],b=R[1],m=m,c=tuple(c),seat=seat,z=P[...,2])
def thermo():
    s=S()
    s.cone((0,0,-.4),(0,0,.0),2.0,2.0,1,0);s.cone((0,0,-.1),(0,0,.28),1.86,1.74,2,1,.1);s.cone((0,0,.0),(0,0,.9),1.50,1.50,2,1,.06,1)
    for k in range(4):a=math.radians(45+90*k);s.ell((math.cos(a)*1.93,math.sin(a)*1.93,.05),(.12,.12,.10),2,2)
    s.box((0,-2.35,-.05),(.42,.42,.30),.1,1,3);s.ell((0,-2.35,.3),(.20,.20,.12),2,4)
    Z=200;sc=38.;o=s.render(Z,Z+30,0,-.30,sc,3,.6);im,m=shade(o,{1:(CU,.5,.95),2:(BR,.65,1.08)},dz=.7,edge=.14);x,y=o['P'][...,0],o['P'][...,1];r=np.hypot(x,y);q=m&(r<1.50);a=np.degrees(np.arctan2(x,y))
    n=noise(Z+30,Z,2,5);im[q]=ramp(np.clip(.80-.05*x+.06*y+.02*n-.35*np.clip((r-1.36)/.14,0,1),0,.99),hx('6a5a48 a08c70 ccb894 e6d8b8 f6eed8 fffcf0'),.7)[q]
    k=q&(r>1.04)&(r<1.32)&(np.abs(a)<125);seg=np.clip((a+125)/250,0,.999);cols=hx('1c5aa0 2a86c8 36b0b0 46b878 9cc44a f0bc34 f28a24 e6501c c81c1c 9c0c1c');im[k]=cols[(seg*10).astype(int)][k];im[k&(((seg*10)%1)<.10)]=(28,16,14);kk=q&(np.abs(r-1.03)<.022)&(np.abs(a)<126);im[kk]=(28,16,14);kk=q&(np.abs(r-1.33)<.022)&(np.abs(a)<126);im[kk]=(28,16,14)
    g=q&(np.abs((x*.7+y*.7)-1.0)<.10)&(r<1.0);
    return dict(im=im,m=m,c=(Z/2,(Z+30)/2-.30*sc),R=1.02*sc)
def furnace(a):
    """a = door angle 0..1"""
    s=S();s.box((0,-.1,-.6),(2.1,2.3,1.3),.28,1,0);s.box((0,2.35,-.6),(2.3,.22,1.45),.1,1,0,.1);s.box((0,-2.5,-.6),(2.35,.22,1.5),.1,1,0,.1)
    for k in(-1,1):s.ell((k*1.9,-2.85,.3),(.34,.34,.34),1,0,.1)
    s.box((0,-.35,.9),(1.32,1.42,1.6),.25,1,0,.04,1)
    s.box((0,-.35,.74),(1.52,1.62,.10),.2,3,1);s.box((0,-.35,.9),(1.28,1.38,.6),.2,3,1,.03,1)
    s.cone((-.0,2.5,-.6),(0,5.2,-.6),.72,.72,2,2);[s.cone((0,y,-.6),(0,y+.12,-.6),.82,.82,2,2) for y in(2.75,3.9,4.9)]
    # door, hinged on the left
    th=math.radians(-118*a);s.at(rotm(0,th*180/math.pi,0),(-1.42,-.35,.92));s.box((1.42,0,0),(1.42,1.5,.09),.12,3,3)
    for k in range(5):s.box((1.42,-.75+k*.37,.10),(.86,.07,.05),.03,4,3)
    s.ell((2.6,0,.2),(.13,.34,.13),4,3);s.at()
    for yy in(.7,-1.3):s.cone((-1.5,yy,.92),(-1.5,yy+.35,.92),.13,.13,4,4)
    sc=37.;o=s.render(230,330,0,1.0,sc,4.5,.7);n=noise(330,230,1.3,4);n2=noise(330,230,9,6);im,m=shade(o,{1:(IRN,.5,1.1),2:(CU,.6,1.0),3:(IRN,.6,1.25),4:(BR,.7,1.)},dz=.75,edge=.22,bump=.0016*n,tint=.035*n+.05*n2)
    x,y,z=o['P'][...,0],o['P'][...,1],o['P'][...,2];cav=m&(z<.62)&(np.abs(x)<1.36)&(np.abs(y+.35)<1.46)&(o['m']==1);return dict(im=im,m=m,cav=cav,c=(115,165+(-.35+1.0+.0)*0+(1.0+.35)*sc))
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff');CUT=hx('4a1024 74203a 9c3a4c bc5860 d27a78 e49a90 f0b8a6 f8d2bc fee8d4 fff6ea')
LIN=hx('5a0418 8a0c26 b81c36 da3a4a f0626a fa8e8c ffb8ae ffdcd0');CAVT=(26,6,18)
def womb():
    s=S();s.ell((0,.62,0),(1.40,1.20,.95),1,0);s.cone((0,.3,0),(0,-1.55,0),1.02,.60,1,0,.45);s.ell((0,-1.95,0),(.66,.42,.60),1,0,.25)
    for g in(-1,1):
        s.chain([(g*1.05,1.18,0),(g*1.62,1.42,-.05),(g*2.25,1.28,-.08),(g*2.72,.72,0),(g*2.62,.22,.10)],[.26,.15,.14,.18,.24],1,0,.25)
        for j in range(5):a=-1.9+j*.42;s.chain([(g*2.62,.22,.10),(g*2.62+.22*math.cos(a)*1.2,.22+.38*math.sin(a),.2)],[.12,.05],1,0,.08)
        s.ell((g*2.05,-.10,-.05),(.44,.27,.27),2,1,0);s.cone((g*1.1,.2,-.1),(g*1.75,-.05,-.1),.09,.09,1,0,.1)
    s.box((0,-.2,2.0),(1.75,4,2.),.02,1,0,0,1)
    sc=45.;w,h=290,270;o=s.render(w,h,0,-.35,sc,3.5,.5);x,y,z=o['P'][...,0],o['P'][...,1],o['P'][...,2];m=o['m'].copy();n1=noise(h,w,1.3,3);n2=noise(h,w,7,5);n3=noise(h,w,2.4,8);face=(m==1)&(z>-.03)&(o['N'][...,2]>.96)&(np.abs(x)<1.75);o['m']=np.where(face,3,m)
    X,Y=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);wx,wy=(X-w/2)/sc,-(Y-h/2)/sc-.35
    # cavity: triangle with soft corners, neck canal
    from math import hypot
    pts=np.array(bez([(-.78,1.28),(-.25,1.08),(.25,1.08),(.78,1.28)],16)+[]) if 0 else None
    import cv2 as cv;k=8;M=np.zeros((h*4,w*4),np.uint8);T=lambda a,b:(int((a*sc+w/2)*4),int((h/2-(b+.35)*sc)*4));poly=[T(-.86,1.26),T(-.45,1.16),T(0,1.12),T(.45,1.16),T(.86,1.26),T(.52,.45),T(.22,-.45),T(.13,-.95),T(.15,-1.5),T(.11,-2.4),T(-.11,-2.4),T(-.15,-1.5),T(-.13,-.95),T(-.22,-.45),T(-.52,.45)];cv.fillPoly(M,[np.array(poly,np.int32)],1);d=cv.distanceTransform(M,cv.DIST_L2,5)/4.;d2=cv.distanceTransform(1-M,cv.DIST_L2,5)/4.;sd=(d-d2)[2::4,2::4]
    e=np.sqrt((wx/1.4)**2+((wy-.55)/1.25)**2);a=np.arctan2(wy-.5,wx);tw=.085*np.sin(e*38+1.6*np.sin(a*6)+n2)+.05*n1
    im,mm=shade(o,{1:(UT,.45,1.04),2:(hx('4a3630 6e564a 948070 b8a490 d4c4ae e8dcca f6f0e4 ffffff'),.4,1.),3:(CUT,0,.86)},dz=.8,edge=.14,bump=.004*n3,tint=np.where(face,tw,.04*np.sin(x*22+n2*2)+.02*n1))
    out=[]
    for i in range(10):
        g=i/9;q=im.copy();body=np.clip((wy+.75)/.35,0,1);D0=2.6;grow=g*18*body*(1+.20*n2+.09*n3)      # thickness in px, pushes both into wall and cavity
        lin=face&(sd>-(D0+grow*.42))&(sd<(D0*.6+grow*.62));cv_=face&(sd>=(D0*.6+grow*.62))&(sd>0);ed=face&~lin&~cv_&(sd>-(D0+grow*.42+1.3))
        q[ed]=(70,8,26);v=.60+.07*n1+.10*np.sin(sd*1.1+n3*1.2)-.016*(sd+D0)*(1-.4*g)+.08*n3;q[lin]=ramp(np.clip(v,0,.99),LIN,.8)[lin]
        gl=lin&(g>.3)&(np.abs(((a*14+n3*.5)%1)-.5)<.10)&(sd<grow*.45);q[gl]=(150,14,44);q[cv_]=CAVT;rim=cv_&(sd<(D0*.6+grow*.62)+1.4);q[rim]=(120,14,40);out.append(q)
    return dict(f=out,m=mm,c=(w/2,h/2-.35*sc),face=face,line=mm&~(cv2.erode(mm.astype(np.uint8),np.ones((5,5)))>0))
def gate():
    s=S();s.box((0,0,0),(1.75,.36,.55),.12,1,0);s.cone((1.7,0,0),(2.6,0,0),.13,.13,2,1);s.cone((2.55,0,-.0),(2.75,0,0),.62,.62,3,2);s.cone((2.4,0,0),(2.9,0,0),.44,.44,3,2,.02,1);[s.cone((2.65,-.5*math.cos(a),-.5*math.sin(a)),(2.65,.5*math.cos(a),.5*math.sin(a)),.07,.07,3,2) for a in(0,1.57)]
    for k in(-1.4,1.4):s.ell((k,0,.55),(.15,.15,.1),2,3)
    o=s.render(200,60,.45,0,36.,3,.5);im,m=shade(o,{1:(IRN,.6,1.25),2:(BR,.6,1.),3:(hx('3a0608 6a0c10 9c181a cc2c26 ec5440 fc8c70 ffc4ac ffffff'),.6,1.05)},dz=.7,edge=.15);return dict(im=im,m=m,c=(100-.45*36,30))
if __name__=='__main__':
    O={};only=sys.argv[1:]
    f=OUT+'a/sculpt.pkl'
    if os.path.exists(f):O=pickle.load(open(f,'rb'))
    J=dict(nerve=lambda:[neuron(i) for i in range(3)],thermo=thermo,furn=lambda:[furnace(k/7) for k in range(8)],womb=womb,gate=gate)
    for k in(only or J):O[k]=J[k]();print(k,round(time.time()-t0,1),flush=True)
    pickle.dump(O,open(f,'wb'));R=lambda im,m:rgba(im,m)
    show([R(n['a'],n['m']) for n in O['nerve']]+[R(O['nerve'][1]['b'],O['nerve'][1]['m']),R(O['thermo']['im'],O['thermo']['m']),R(O['gate']['im'],O['gate']['m'])],OUT+'tmp/s1.png',1.5)
    show([R(O['furn'][i]['im'],O['furn'][i]['m']) for i in(0,4,7)]+[R(O['womb']['f'][i],O['womb']['m']) for i in(0,9)],OUT+'tmp/s2.png',1.2)
