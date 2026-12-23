"""isolated womb, both tubes opened along their length, whole ovaries, bowel behind. wide + close, and a side view with womb and bowel apart"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller');sys.path.insert(0,'/home/claude/px/mesh')
from pr3 import *
import film3 as F3
D_='/home/claude/px/vid/strayashes/';AD=D_+'a/';ramp=F3.ramp;lp=lambda a,b,k:a+(b-a)*k
UT=hx('1c0a18 3a1226 5c1e34 803040 a4484e c4685e dc8c78 eeb29a fad6c0 fff0e2 ffffff')
CUT=hx('2a0e18 521c28 7c2e36 a24846 c0665a d88a76 ecb098 f8d2bc ffeada fffaf2')
CAV=hx('12060e 260a18 3e1024 58182e 74263a 90363e');TIN=hx('4a1024 7a2034 a83a48 cc6058 e88c74 fab89a ffdcc4')
OV=hx('342a34 584c58 807278 a6979a c4b6b4 dccfc8 ece2d8 f8f2ea ffffff')
BW=hx('1e0a18 401626 662a34 8c4240 ae5e50 ca7e66 e2a284 f2c6a8 fce4cc fff6ea ffffff')
W_,H_=300,520;TUB=[(1.00,2.00,0),(1.42,2.28,0),(1.95,2.36,0),(2.42,2.12,0),(2.62,1.72,0)];TR=[.27,.21,.21,.25,.31];TL=[.10,.095,.10,.13,.20]
from scipy.interpolate import CubicSpline as _CS
def _sp(a,n=15):a=np.array(a,float);return _CS(range(len(a)),a)(np.linspace(0,len(a)-1,n))
TR=list(np.interp(np.linspace(0,4,15),range(5),TR));TL=list(np.interp(np.linspace(0,4,15),range(5),TL));TUB=[tuple(q) for q in _sp(TUB)]
OX,OY=1.98,.92;Z0=-.50
def build():
    s=S();s.ell((0,1.40,0),(1.42,1.20,1.05),1,0);s.cone((0,1.15,0),(0,-.55,0),1.12,.58,1,0,.5);s.cone((0,-.5,0),(0,-1.5,0),.56,.68,1,0,.35);s.ell((0,-1.70,0),(.72,.34,.64),1,0,.2)
    for g in(-1,1):
        s.chain([(g*x,y,z) for x,y,z in TUB],TR,4,0,.10);r=np.random.default_rng(15+g)
        for i in range(9):a=-1+2*i/8;s.chain([(g*(2.62+.18*a),1.62,-.12),(g*(2.64+.36*a),1.36,-.12+.09*(i%2)),(g*(2.60+.44*a),1.14+.10*r.random(),-.12)],[.12,.09,.055],4,0,.06)
        s.ell((g*OX,OY,Z0),(.60,.44,.46),5,0,0,0,(0,0,18*g));s.chain([(g*1.0,1.25,-.3),(g*1.3,1.06,-.4),(g*1.55,.95,-.5)],[.11,.08,.09],1,0,.1)
    # bowel behind: comes in on the right of the picture, folds, runs down behind the womb
    p=bez([(3.6,1.0),(2.9,-.6),(2.5,-1.5),(1.5,-1.3),(.9,-.2),(.1,-.6),(0,-2.2),(0,-3.6)],34) if False else None
    pts=[(3.75,.10,-1.9),(3.1,-.50,-1.9),(2.4,-.92,-1.9),(1.6,-.78,-1.9),(.8,-.50,-1.95),(0,-.55,-1.95),(-.9,-.72,-1.95),(-1.65,-.72,-1.95),(-2.08,-1.12,-1.95),(-1.72,-1.58,-1.9),(-1.0,-1.52,-1.9),(-.2,-1.25,-1.9)];n=130;u=np.linspace(0,len(pts)-1,n);from scipy.interpolate import CubicSpline;q=CubicSpline(range(len(pts)),np.array(pts))(u);rr=.34+.075*np.abs(np.sin(np.arange(n)*.40))
    s.chain([tuple(a) for a in q],list(rr),7,0,.10)
    s.box((0,0,2.),(5,5,2.0),.02,1,0,0,1);z=0.
    s.cone((-.66,1.96,z),(0,.30,z),.24,.18,1,0,0,1);s.cone((.66,1.96,z),(0,.30,z),.24,.18,1,0,0,1);s.cone((-.66,1.94,z),(.66,1.94,z),.24,.24,1,0,.06,1);s.cone((0,1.8,z),(0,.5,z),.50,.20,1,0,.06,1);s.cone((-.34,1.75,z),(.34,1.75,z),.36,.36,1,0,.05,1)
    s.cone((0,.45,z),(0,-.4,z),.19,.10,1,0,.10,1);s.cone((0,-.4,z),(0,-1.3,z),.10,.13,1,0,.1,1);s.cone((0,-1.3,z),(0,-2.4,z),.12,.14,1,0,.06,1)
    for g in(-1,1):
        t=[(.80,1.97,0)]+TUB+[(2.64,1.30,0)];l=[.10]+TL+[.26]
        for i in range(len(t)-1):s.cone((g*t[i][0],t[i][1],0),(g*t[i+1][0],t[i+1][1],0),l[i],l[i+1],1,0,.03,1)
    return s
def paint(CX,CY,SC,levels):
    k_=SC/42.;o=build().render(W_,H_,CX,CY,SC,6,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.4,7);yy,xx=np.mgrid[0:H_,0:W_];X=(xx-W_/2)/SC+CX;Y=(H_/2-yy)/SC+CY;ax=np.abs(X)
    flat=(z>-.035)&(o['N'][...,2]>.93);face=np.isin(m,(1,4))&flat
    # tube coordinates
    d_=np.full(X.shape,9.);w_=np.zeros(X.shape);s_=np.zeros(X.shape);T=[(.80,1.97)]+[(a,b) for a,b,_ in TUB]+[(2.64,1.30)];L=[.10]+TL+[.26]
    for i in range(len(T)-1):
        a,b=np.array(T[i]),np.array(T[i+1]);v=b-a;t=np.clip(((ax-a[0])*v[0]+(Y-a[1])*v[1])/(v@v),0,1);q=np.hypot(ax-a[0]-t*v[0],Y-a[1]-t*v[1]);k=q<d_;d_[k]=q[k];w_[k]=(L[i]+(L[i+1]-L[i])*t)[k];s_[k]=(i+t)[k]
    tin=np.isin(m,(1,4))&~face&(d_<w_*1.15)&(ax>.98)
    cav=np.isin(m,(1,4))&~face&~tin&(z<0)&(((ax<1.15)&(Y>.2)&(Y<2.4)&(ax<.42+.46*np.clip(Y-.2,0,2)))|((ax<.32)&(Y<=.2))|((ax<1.02)&(d_<w_*1.2)))
    m2=m.copy();m2[face&~cav]=2;m2[cav]=3;m2[tin]=6;o['m']=m2;face&=~cav
    e=np.sqrt((X/1.35)**2+((Y-1.4)/1.45)**2);a=np.arctan2(Y-1.4,X);ti=.075*np.sin(e*30+1.6*np.sin(a*6)+n2*.9)+.03*np.sin(a*34+e*9)+.04*n1;cx=face&(Y<-.75);ti=np.where(cx,.05*np.sin(ax*40+n2)+.05+.03*n1,ti);ti=np.where(face&(ax>1.12)&(d_<.5),.05*np.sin(d_*70)+.05+.03*n1,ti)
    tb=np.where(m==5,.045*n3+.03*n1,.03*np.sin(X*9+n2));tb=np.where(m==7,-.10*(np.abs(n2+.5*n3)<.10)*(n1>-.6)+.03*n3,tb)
    im,M=shade(o,{1:(UT,.40,1.04),2:(CUT,0,.84),3:(CAV,.10,.95),4:(UT,.5,1.12),5:(OV,.30,.98),6:(TIN,.2,1.0),7:(BW,.40,.66)},dz=.8,edge=.25,bump=np.where(tin,.012*np.sin(d_*60+s_*3),np.where(m==5,.012*n3,0)),tint=np.where(face,ti,np.where(cav,.05*n3,np.where(tin,.10*np.sin(d_/np.maximum(w_,.01)*9+n2*2)-.06,tb))))
    out=rgba(im,M);cil=tin&(np.abs(d_-w_*.86)<.028)&(np.sin(s_*70)>0);out[cil,:3]=(255,226,200)
    r=np.random.default_rng(4)                      # small follicles under the ovary's skin
    for g in(-1,1):
        for i in range(9):
            q=r.uniform(.2,.75);aa=r.uniform(0,6.28);cx_,cy_=g*OX+.60*q*math.cos(aa),OY+.42*q*math.sin(aa);R=r.uniform(.05,.09);d=np.hypot(X-cx_,Y-cy_)/R;k=(m==5)&(d<1.2);out[k,:3]=(out[k,:3]*.78).astype(np.uint8);k=(m==5)&(d<.95);out[k,:3]=ramp(np.clip(.86-.35*d-.2*(X-cx_)/R*.5,0,.99),hx('9a7478 c4a49c e6ccbc fff0e0'),.6)[k]
    body=cav&(Y>.28);can=cav&(Y<=.28);d=cv2.distanceTransform(cav.astype(np.uint8),cv2.DIST_L2,5)/k_;d=d+1.0*n3*(d>1)
    k=can&(d<2.4);out[k,:3]=ramp(np.clip(.60+.12*np.sin(yy*1.3)+.06*n1,0,.99),hx('7a2434 b04c54 d88470 f4b496 ffe0c4'),.8)[k]
    LN=hx('5a0a28 8c1838 b83450 d85a64 f0867a fcb298 ffd8bc fff2e0');Lv=[];ang=np.arctan2(Y-1.35,X);gy,gx=np.gradient(cv2.GaussianBlur(d.astype(np.float32),(0,0),2));lt=(-gx*.5-gy*.6)*k_;tuft=np.sin(ang*46+.9*np.sin(d*.5)+n2*.6);env=np.clip((Y-.18)/.75,.10,1);env=np.where(ax>1.0,.15,env)
    for q in levels:
        base=lp(1.6,18,q);im2=out.copy();th=(base+q*1.8*tuft)*env;k=body&(d<th);f=d/np.maximum(th,1e-3);v=.40+.32*f+.13*tuft*(f>.15)+.35*lt+.06*n1;im2[k,:3]=ramp(np.clip(v,0,.99),LN,.8)[k];e_=k&(d>th-1.3);im2[e_,:3]=(255,228,200);e2=body&~k&(d<th+1.6);im2[e2,:3]=(26,6,18);k2=k&(tuft<-.88)&(f>.1)&(f<.9);im2[k2,:3]=(110,18,50);Lv.append(im2)
    return dict(im=Lv,cam=(CX,CY,SC),ov=m==5,bow=m==7,body=body)
def side():
    """seen from her left side, cut down the middle: womb leaning forward (left), bowel behind it (right)"""
    SC=74.;out={}
    s=S();Q=[(-.62,.92,0),(-.30,.35,0),(.02,-.45,0),(.16,-1.10,0)]
    s.ell(Q[0],(1.10,1.02,1.0),1,0,0,0,(0,0,28));s.cone(Q[0],Q[2],.92,.52,1,0,.45);s.cone(Q[2],Q[3],.50,.56,1,0,.3);s.ell((.18,-1.28,0),(.60,.34,.55),1,0,.2);s.box((0,0,2.),(5,5,2.),.02,1,0,0,1)
    s.chain([(-1.02,1.35,0),(-.52,.62,0),(-.02,-.42,0),(.14,-1.1,0),(.22,-1.8,0)],[.09,.12,.075,.075,.09],1,0,.05,) if False else [s.cone(a,b,ra,rb,1,0,.05,1) for (a,ra),(b,rb) in zip([((-1.02,1.35,0),.08),((-.52,.62,0),.13),((-.02,-.42,0),.07),((.14,-1.1,0),.07)],[((-.52,.62,0),.13),((-.02,-.42,0),.07),((.14,-1.1,0),.07),((.22,-1.8,0),.09)])]
    b=S();from scipy.interpolate import CubicSpline;p=np.array([(1.35,-4.6,0),(1.46,-3.2,0),(1.55,-2.1,0),(1.52,-1.1,0),(1.40,-.2,0),(1.42,.7,0),(1.62,1.6,0),(1.72,2.6,0),(1.50,3.8,0),(1.4,5.4,0)]);n=150;q=CubicSpline(range(len(p)),p)(np.linspace(0,len(p)-1,n));b.chain([tuple(a) for a in q],list(.54+.10*np.abs(np.sin(np.arange(n)*.235))),7,0,.10)
    HB=760
    for nm,o_,hh,cy in(('womb',s,H_,.10),('bowel',b,HB,.10)):
        o=o_.render(W_,hh,.20,cy,SC,6,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(hh,W_,1.3,3,3.);n2=noise(hh,W_,8,5);n3=noise(hh,W_,2.6,7)
        if nm=='womb':
            flat=(m==1)&(z>-.035)&(o['N'][...,2]>.93);cav=(m==1)&~flat&(cv2.erode((m>0).astype(np.uint8),np.ones((23,23)))>0)&(z<-.02);m2=m.copy();m2[flat]=2;m2[cav]=3;o['m']=m2;d0=cv2.distanceTransform((m>0).astype(np.uint8),cv2.DIST_L2,5)
            ti=.07*np.sin(d0*.55+n2*1.2)+.04*n1+.03*np.sin(x*22+y*14+n2);im,M=shade(o,{1:(UT,.4,1.04),2:(CUT,0,.84),3:(TIN,.1,.9)},dz=.8,edge=.25,tint=np.where(flat,ti,.04*n3));out[nm]=rgba(im,M)
            k=flat&(d0<4.2);out[nm][k,:3]=ramp(np.clip(.72+.1*n1-.05*d0,0,.99),UT,.8)[k]
        else:
            ti=-.09*(np.abs(n2+.5*n3)<.09)+.03*n3+.02*n1;im,M=shade(o,{7:(BW,.36,.74)},dz=.8,edge=.25,tint=ti,bump=.004*n3);k=M&(np.abs(x-1.55-.05*np.sin(y*3))<.055);im[k]=(im[k]*.55+np.array([244,206,170])*.45).astype(np.uint8);out[nm]=rgba(im,M)
    out['cam']=(.20,.10,SC);return out
if __name__=='__main__':
    O=dict(wide=paint(0,-.05,42.,[i/9 for i in range(10)]),near=paint(1.75,1.25,92.,[0,1.]),side=side());pickle.dump(O,open(AD+'womb.pkl','wb'))
    sd=np.zeros((H_,W_,4),np.uint8)
    for n in('womb','bowel'):
        a=O['side'][n];a=a[(a.shape[0]-H_)//2:][:H_];k=a[...,3]>0;sd[k]=a[k]
    show([O['wide']['im'][0],O['wide']['im'][9],O['near']['im'][1],sd],D_+'t/womb.png',k=1.6,bg=(28,30,42))
