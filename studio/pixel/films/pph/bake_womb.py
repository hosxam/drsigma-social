import sys;sys.path.insert(0,'/home/claude/px/vid/pph')
from pr3 import *
import film3 as F3
ramp=F3.ramp
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff')
CUT=hx('300a1c 5a1628 86283a ae4448 cc625a e08470 f0a68a fac8aa ffe4cc fff6ea')
CAV=hx('1c0412 380a1c 5c1226 861e30 ac323a cc4c46 e4705c f69a7c ffc8a8 fff0dc')
W_,H_=300,400;SC=84.
def uterus(q,cut=True,t=0.):
    """q 0 soft .. 1 hard"""
    lp=lambda a,b:a+(b-a)*q
    s=S();rx,ry=lp(1.42,1.10),lp(1.50,1.16);cy=lp(.52,.50);sag=lp(.16,0)
    s.ell((sag*.6,cy-.05,0),(rx,ry,1.10),1,0);s.ell((-sag*1.6,cy-.45*lp(1,.4),0),(rx*lp(.86,.78),ry*lp(.72,.66),.95),1,0,.4)
    s.cone((0,cy-.75*ry,0),(0,-1.62,0),lp(.86,.66),.46,1,0,lp(.35,.5));s.ell((0,-1.78,0),(.52,.24,.46),1,0,.18)
    for sg in(-1,1):s.chain([(sg*rx*.70,cy+ry*.46,0),(sg*(rx+.16),cy+ry*.50,-.05),(sg*(rx+.52),cy+ry*.16,-.12),(sg*(rx+.9),cy-ry*.1,-.2)],[.15,.085,.075,.07],1,0,.20);cut or s.chain([(sg*rx*.80,cy+ry*.26,.1),(sg*(rx+.10),cy-ry*.05,.16),(sg*(rx+.16),cy-ry*.55,.2),(sg*(rx-.02),cy-ry*1.1,.2)],[.10,.055,.045,.02],1,0,.14)
    if cut:
        s.box((0,0,2.10),(3.6,4,2.),.02,1,0,0,1)
        wx,wy=lp(1.06,.38),lp(1.14,.62);s.ell((sag*.2,cy+.02-.0*q,.10),(wx,wy,lp(.8,.36)),1,0,.03,1);s.cone((0,cy-wy*.7,.12),(0,-1.6,.10),lp(.36,.15),.13,1,0,.10,1);s.cone((0,-1.6,.1),(0,-2.3,.1),.14,.24,1,0,.05,1)
    o=s.render(W_,H_,0,-.02,SC,4,.55);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.6,7)
    if not cut:
        th=x/(1.0+.22*y);f=.05*np.sin(th*30+n2*1.5+.8*np.sin(y*3))+.02*n1;ves=np.zeros_like(x)
        for a,b in((.55,1),(-.62,-1),(.2,1)):
            ves+=np.exp(-((x-a-.13*np.sin(y*5.5+a*9)*b-.10*y)/.022)**2)*(.6 if a!=.2 else .35)
        im,M=shade(o,{1:(UT,.22,1.0)},dz=.8,edge=.12,bump=.004*np.sin(th*30+n2*1.5+.8*np.sin(y*3))+.0015*n3,tint=f*.5-.13*np.clip(ves,0,1))
        return rgba(im,M)
    face=(m>0)&(z>.085)&(o['N'][...,2]>.95);cav=(m>0)&~face&(np.abs(x-0)<wx*1.02+.02)&(((x/(wx*1.02))**2+((y-cy-.02)/(wy*1.03))**2<1)|((np.abs(x)<lp(.40,.30))&(y<cy)))
    m2=m.copy();m2[face]=2;m2[cav]=3;o['m']=m2
    # muscle bundles follow the cavity
    e=np.sqrt((x/rx)**2+((y-cy)/ry)**2);a=np.arctan2(y-cy,x);tw=.075*np.sin(e*lp(34,44)+1.6*np.sin(a*7)+n2*.9)+.045*n1+.03*np.sin(a*30+e*9)
    im,M=shade(o,{1:(UT,.42,1.04),2:(CUT,0,.80),3:(CAV,.55,1.12)},dz=.8,edge=.12,bump=np.where(cav,.012*n3+.004*n1,0),tint=np.where(face,tw,np.where(cav,.035*n3,.03*np.sin(np.arctan2(x,y+1)*40+n2))))
    X_,Y_=np.meshgrid(np.arange(W_),np.arange(H_));S_=[]
    # vessels running through the wall to the site (roof of the cavity)
    for i,dg in enumerate((38,62,86,110,134)):
        r=math.radians(dg);c0=np.array([sag*.2+wx*math.cos(r)*.97,cy+.02+wy*math.sin(r)*.97]);c1=np.array([rx*math.cos(r)*.93,cy-.05+ry*math.sin(r)*.93]);d=c1-c0;L=np.linalg.norm(d);nn=np.array([-d[1],d[0]])/L
        p=[c0+d*u+nn*lp(.016,.055)*math.sin(u*9+i) for u in np.linspace(-.04,1,14)];p=np.array([(b[0]*SC+W_/2,H_/2-(b[1]+.02)*SC) for b in p]);w=lp(.058,.016)*SC;dd,T=F3.polyd(X_.astype(float),Y_.astype(float),p);k=face|(cav&(T<.1));w2=w*(1+.12*np.sin(T*20))
        im[k&(dd<w2+2.2)]=(54,6,22);im[k&(dd<w2+1.2)]=(250,176,140);q2=k&(dd<w2);im[q2]=ramp(np.clip(.52-.05*dd,0,.99),hx('4a0410 860c1a bc1e26 e84434 ff8860'),.8)[q2];S_.append((p[0],w))
    return rgba(im,M),[(float(a[0]),float(a[1]),w) for a,w in S_]
BR=hx('2a1404 54300a 865412 b8801e e0aa36 f8d060 ffec9c fffbdc ffffff');EN=hx('04201e 083c38 0e605a 18908a 34bcae 78e0cc c8fff0 ffffff')
def tap(a,sc=23,z=75,h=93):
    s=S();s.at(rotm(10,-16,0));s.ell((0,1.55,0),(.86,.17,.86),1,0);s.cone((0,1.5,0),(0,.2,0),.40,.36,1,0,.12);s.ell((0,.82,0),(.52,.13,.52),1,0,.05);s.ell((0,.12,0),(.62,.60,.60),1,0,.12);s.cone((0,0,0),(0,-1.0,0),.36,.30,1,0,.14);s.ell((0,-1.05,0),(.43,.14,.43),1,0,.04);s.ell((0,-1.24,0),(.25,.22,.25),1,0,.02,1)
    s.cone((0,.12,.4),(0,.12,1.0),.22,.20,1,1,0)
    for i in range(4):
        r=math.radians(a+45+i*90);dx,dy=math.cos(r),math.sin(r);s.cone((0,.12,1.02),(dx*.74,.12+dy*.74,1.02),.13,.14,2,2,.05);s.ell((dx*.84,.12+dy*.84,1.02),(.23,.23,.20),2,2,.06)
    s.ell((0,.12,1.08),(.27,.27,.2),1,3)
    o=s.render(z,h,0,.18,sc,3,.6);return rgba(*shade(o,{1:(BR,.55,1.05),2:(EN,.5,1.2)},dz=.5,edge=.16,ol=(22,8,10)))
def ball(z=141,sc=62,rot=0.):
    s=S();s.at(rotm(24,rot,-24));s.ell((0,0,0),(1,1,1),1,0);o=s.render(z,z,0,0,sc,3,.5);p=o['P']@rotm(24,rot,-24);x,y,zz=p[...,0],p[...,1],p[...,2];n=noise(z,z,2,3)
    im,m=shade(o,{1:(hx('22040a 460812 74101c a41c26 cc342e e4584a f48a72 ffc4a8 fff0e0'),.7,1.0)},dz=.7,edge=.2,bump=.004*n,tint=.02*n-.10*(np.abs(np.abs(x)-.0)<.0));W=(255,240,214)
    a=np.arctan2(zz,y);k=m&(np.abs(x)<.012);im[k]=(70,8,16)
    for off in(-.17,-.10,.10,.17):
        k=m&(np.abs(x-off)<.022)&(np.sin(a*34+(1 if off>0 else 0))>-.25);im[k]=W;k=m&(np.abs(x-off-.024)<.014);im[k]=(96,12,20)
    k=m&(np.abs(zz)<.010)&(np.abs(x)>.24);im[k]=(96,10,20);return rgba(im,m)
if __name__=='__main__':
    O={};c=[uterus(q) for q in np.linspace(0,1,9)];O['cut']=[a[0] for a in c];O['site']=[a[1] for a in c];O['ext']=[uterus(q,False) for q in np.linspace(0,1,9)];O['tap']=[tap(i*90/8) for i in range(8)];O['ball']=ball()
    pickle.dump(O,open(AD+'womb.pkl','wb'));show([O['cut'][0],O['cut'][8],O['ext'][0],O['ext'][8]],'/tmp/pp1.png',k=1.5);show([O['tap'][0],O['tap'][4],O['ball']],'/tmp/pp2.png',k=3)
