"""small airway of the lung, painted: ring() looks down it, pipe() cuts it lengthwise.
muscle wraps the whole ring (no cartilage this far down), folded lining, goblet cells, mucus, air sacs outside"""
import sys,os,time,pickle;os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import *
import cv2
W,H=300,520;CX,CY=150,214
Y,X=np.mgrid[0:H,0:W].astype(float);dx,dy=X-CX,Y-CY;r=np.hypot(dx,dy)+1e-6;th=np.arctan2(dy,dx);LX,LY=-.55,-.83;nl=(dx*LX+dy*LY)/r
bb=np.tile(B8+.5,(66,38))[:H,:W];n1=noise(H,W,1.2,2);n2=noise(H,W,4,5);n3=noise(H,W,9,6);L=lambda a,b,k:a+(b-a)*k
MUS=hx('24030c 4a0a16 741420 a0222a c43c38 de6250 f08e74 fcbca0 ffe6d4');SUB=hx('300c22 501a34 7a3048 a24c5e c47076 de969a f0bab4 fcdcd2');SUR=hx('3e0610 6a0e1c 9a2028 c43c3a e06054 f28e7a fcb8a2 ffe2d4')
EP=hx('3a0c1c 66182c 96303e bc5054 da7a72 f0a496 fcccba fff0e2');MUC=hx('2a3408 46560c 6c7c14 94a224 bcc63e dce268 f2f4a2 fdfde0 ffffff');DP=hx('030208 08040e 120818 200e26 341a36 502a48 74425a 9c6274')
AL=hx('0a0a20 101030 181a44 222658 30386e 465084 66709c');LINE=(150,120,168)
def lung(seed=5,sx=34,sy=30):
    """air sacs: dark pockets with thin lacy walls and capillaries"""
    r_=np.random.default_rng(seed);v=.55+.0*X
    im,_,_=cells(H,W,sx,sy,AL,(206,128,150),seed,jit=.40,lw=1.5);e=(im==np.array((206,128,150))).all(-1);k=cv2.dilate(e.astype(np.uint8),np.ones((3,3)))>0
    im[k]=(116,56,92);im[e]=(214,132,150);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o&~k]=(18,10,34);q=e&(n1>.75);im[q]=(232,64,72);s=e&np.roll(~e,1,0)&(n1<-.2);im[s]=(250,196,196);return im
LU=lung()
def angn(k,sd):
    q=np.random.default_rng(sd);return sum(q.uniform(.5,1)*np.cos(j*th+q.uniform(0,6.28)) for j in k)
F1=angn((6,8,11),1)/2.2;F2=angn((3,4),2)/1.6;F3=angn((15,19),3)/1.6
ST=[(q.uniform(-math.pi,math.pi),q.uniform(.1,.9)) for q in [np.random.default_rng(9)] for _ in range(64)]
def ring(con,sw,mu):
    im=LU.copy();sh=np.clip((r-L(128,105,con))/46,0,1);im=(im*(.42+.58*sh)[...,None]).astype(np.uint8)
    Ro=L(130,106,con)+1.6*F2;tm=L(15,29,con);Mo=Ro-6;Mi=Mo-tm;Lt=L(12,17,con)+L(0,25,sw)
    fold=L(.035,.20,con)*(1-.45*sw);Rl=(Mi-Lt)*(1+fold*F1+.05*con*F3);Rl=np.maximum(Rl,6);Ep=Rl+L(8,8.5,con)
    # outer coat
    k=(r<Ro);v=.42+.26*nl+.08*n2+.05*n1;im[k]=ramp(np.clip(v,0,.99),SUB,.8)[k];im[np.abs(r-Ro)<1]=(18,4,16)
    # muscle: spindle bundles that wrap round
    k=(r<Mo)&(r>=Mi);u=(r-Mi)/tm;w=np.sin(u*L(3.2,5.2,con)*2*np.pi+1.6*np.sin(th*7+2*u)+.5*n2);seam=np.sin(th*13+5*u*2.2+1.2*n3);v=L(.42,.50,con)+.20*w+.17*nl*np.cos(np.pi*u)+.05*n1-.24*(w<-.80)-.13*(seam>.95)+.10*np.sin(np.pi*u);im[k]=ramp(np.clip(v,0,.99),MUS,.7)[k]
    for a,q in ST:
        R0=np.interp(a,th[214],r[214]) if False else Mi.mean()+q*tm;x,y=CX+R0*math.cos(a),CY+R0*math.sin(a);d=(-(X-x)*math.sin(a)+(Y-y)*math.cos(a))/5.4;e=((X-x)*math.cos(a)+(Y-y)*math.sin(a))/1.7;g=d*d+e*e;q_=(g<1)&k;im[q_]=(70,18,66);im[q_&(e<-.1)&(g<.6)]=(150,70,130)
    im[np.abs(r-Mo)<.9]=(26,4,14)
    # lining
    k=r<Mi;u=np.clip((r-Ep)/np.maximum(Mi-Ep,1),0,1);fi=np.sin(th*40+3*np.sin(r/6)+1.4*n2);v=.50+.09*fi*(1-.5*sw)+.05*n2+.22*nl*np.cos(np.pi*u)+.13*np.sin(np.pi*u)*sw-.14*np.clip(1-(Mi-r)/6,0,1);v=np.clip(v,0,.99);a_=ramp(v,SUB,.8);b_=ramp(v,SUR,.8);m=bb<sw*.92+.04;a_[m]=b_[m];im[k]=a_[k]
    # vessels in the lining, they fill as it swells; white cells creep in
    for i in range(18):
        a=i*2*math.pi/18+.13*math.sin(i*5);i_=int(CY+60*math.sin(a)),int(CX+60*math.cos(a));m0=float(Mi[i_]);e0=float(Ep[i_]);R0=L(e0,m0,.60);x,y=CX+R0*math.cos(a),CY+R0*math.sin(a);R1=L(2.0,4.8,sw)+(i%3)*.4;g=np.hypot(X-x,Y-y)/R1;f=(g<1)&(r>Ep+1)&(r<Mi-1);im[(g<1.35)&(r>Ep+1)&(r<Mi-1)]=(52,8,22);im[f]=(170,24,40);im[f&(g<.62)]=(232,66,62);im[f&(g<.42)&(X<x)&(Y<y)]=(255,196,176)
    if sw>0:
        q=np.random.default_rng(4)
        for i in range(int(44*sw)):
            a=q.uniform(-math.pi,math.pi);i_=int(CY+60*math.sin(a)),int(CX+60*math.cos(a));R0=L(float(Ep[i_])+3,float(Mi[i_])-3,q.uniform());x,y=CX+R0*math.cos(a),CY+R0*math.sin(a);g=np.hypot(X-x,Y-y);im[g<3.1]=(60,12,40);im[g<2.3]=(255,170,190);im[(np.abs(X-x+.6)<.9)&(np.abs(Y-y)<.9)]=(120,40,140);im[(np.abs(X-x-1)<.7)&(np.abs(Y-y-.6)<.7)]=(120,40,140)
    im[np.abs(r-Mi)<.8]=(40,6,20)
    # epithelium with goblet cells
    k=(r<Ep)&(r>=Rl);u=(r-Rl)/(Ep-Rl);nc=L(96,60,con);cc=(th/(2*math.pi)*nc);c=cc%1;i=np.floor(cc).astype(int);v=.74-.30*u-.16*nl+.03*n1;q=ramp(np.clip(v,0,.99),EP,.6);im[k]=q[k];gob=k&(i%5==0);w=ramp(np.clip(.86-.4*u-.1*nl,0,.99),MUC,.6);im[gob]=w[gob];im[k&(c<.15)]=(88,16,38);nu=k&(np.abs(c-.57)<.24)&(np.abs(u-.68)<.16);im[nu]=(98,36,104);im[np.abs(r-Ep)<.7]=(60,10,30);im[k&(u<.12)&~gob]=(255,232,214)
    # the tube going down
    k=r<Rl;q_=np.clip(r/Rl,1e-3,1);d=1/np.maximum(q_,.05);ri=np.sin(9.*np.log(d)+.4);v=.90*q_**1.2*(.70+.30*ri)-.16*nl*q_+.02*n1;im[k]=ramp(np.clip(v,0,.99),DP,.8)[k];im[(r<Rl)&(r>Rl-1.1)]=(24,3,14)
    if mu>0:
        Rm=np.maximum(Rl*(1-mu*1.04)*(1+.10*np.sin(th*5+1)+.07*np.sin(th*8+3)),0);k=(r<Rl-.4)&(r>=Rm);u=np.clip((r-Rm)/np.maximum(Rl-Rm,1),0,1);v=.50+.24*np.sin(np.pi*u)*(.5-.8*nl*np.cos(np.pi*u))+.10*n2+.10*np.sin(r*.55+th*3+n3)-.10*nl;im[k]=ramp(np.clip(v,0,.99),MUC,.7)[k];im[(np.abs(r-Rm)<.8)&k]=(34,40,8);im[(np.abs(r-Rl)<1.0)&k]=(60,66,14)
        q=np.random.default_rng(12)
        for j in range(16):
            a,p,s=q.uniform(-3.1,3.1),q.uniform(.0,.9),q.uniform(1.6,3.8);i_=int(CY+30*math.sin(a)),int(CX+30*math.cos(a));R0=float(Rl[i_])*p;x,y=CX+R0*math.cos(a),CY+R0*math.sin(a)
            g=np.hypot(X-x,Y-y);f=k&(g<s);im[f&(g>s-1.1)]=(74,84,18);im[f&(g<=s-1.1)]=(232,238,150);im[f&(np.abs(X-x+s*.35)<.8)&(np.abs(Y-y+s*.35)<.8)]=(255,255,255)
    return im
# ------------------------------------------------ lengthwise
PY=230
LU2=lung(11,30,27)
def hw(n,x):return L(66,L(64,13,n),np.exp(-((x-158)/72.)**4*.9))+1.6*np.sin(x/13.)+1.2*np.sin(x/7.+1)
def pipe(n,mu):
    im=(LU2*.86).astype(np.uint8);x=X;h=hw(n,x);dyy=Y-PY;d=np.abs(dyy)-h;sg=np.sign(dyy);sl=np.gradient(h,axis=1);bell=np.exp(-((x-158)/72.)**4*.9);li=L(10,L(10,25,bell),n);mt=L(17,L(17,28,bell),n)
    lit=np.where(sg<0,1,-1)      # upper wall is lit on its top, lower wall on its rim
    e=9.;T=e+li+mt
    k=d<T+8;v=.38+.10*n2+.05*n1+.12*lit;im[k]=ramp(np.clip(v,0,.99),SUB,.8)[k];im[np.abs(d-T-8)<1]=(18,4,16)
    # muscle: the ring is cut across, so its bundles show as a row of rounded ends
    k=(d>e+li)&(d<T);u=(d-e-li)/mt;P=15.;rw=2;ry=u*rw;j=np.floor(ry);fx=((x+3*np.sin(x/19)+j*P/2)/P)%1-.5;fy=ry-j-.5;g=np.hypot(fx/.47,fy/.47);v=.26+.42*np.clip(1-g*g,0,1)**.5-.30*fx*.8-.26*fy*sg*-1*-1+.05*n1+.05*np.sin((x+dyy)*1.3);im[k]=ramp(np.clip(v,0,.99),MUS,.7)[k];im[k&(g>1.02)]=(54,10,26);z=k&(np.hypot(fx+.08,fy)<.13);im[z]=(86,24,80)
    im[np.abs(d-T)<.8]=(26,4,14)
    k=(d>e)&(d<=e+li);u=(d-e)/li;v=.50+.09*np.sin(x/3.1+2*np.sin(d/4)+n2)+.05*n2+.18*lit*np.cos(np.pi*u)*-1*-sg*-1*0+.16*np.sin(np.pi*u);v=np.clip(v,0,.99);a_=ramp(v,SUB,.8);b_=ramp(v,SUR,.8);m=bb<n*bell*.95+.03;a_[m]=b_[m];im[k]=a_[k];im[np.abs(d-e-li)<.8]=(40,6,20)
    for i in range(20):
        x0=8+i*15.5;s=-1 if i%2 else 1;ix=int(min(W-1,x0));y0=PY+s*(h[0,ix]+e+li[0,ix]*.55 if np.ndim(li) else 0);R1=L(1.9,4.2,n*bell[0,ix]);g=np.hypot(X-x0,Y-y0)/R1;im[(g<1.4)&k]=(52,8,22);im[(g<1)&k]=(176,26,42);im[(g<.6)&k]=(236,72,66)
    # tall cells with hairs, goblet cells
    k=(d>0)&(d<=e);u=d/e;c=(x/5.2)%1;i=np.floor(x/5.2).astype(int);v=.74-.30*u-.10*sg+.03*n1;im[k]=ramp(np.clip(v,0,.99),EP,.6)[k];gob=k&(i%6==2);im[gob]=ramp(np.clip(.86-.4*u,0,.99),MUC,.6)[gob];im[k&(c<.18)]=(88,16,38);im[k&(np.abs(c-.58)<.22)&(np.abs(u-.66)<.17)]=(98,36,104);im[np.abs(d-e)<.7]=(60,10,30);im[k&(u<.13)&~gob]=(255,232,214)
    k=(d<=0)&(d>-3)&(((x+sg*1).astype(int))%2==0);cil=k&(i%6!=2)
    k2=d<=0;v=.20+.16*np.clip(-d/40,0,1)+.03*n2;im[k2]=ramp(np.clip(v,0,.99),hx('05040e 0a0a1c 12142e 1c2142 283058 384470'),.9)[k2];im[cil]=(236,186,180);im[np.abs(d)<.6]=(60,10,30)
    if mu>0:
        t_=h*np.clip(mu*1.25*np.exp(-((x-166-6*np.sin(dyy/9))/L(30,62,mu))**4),0,1);k=k2&(np.abs(dyy)>h-t_);v=.52-.30*(dyy/np.maximum(h,1))*.8+.10*n2+.12*np.sin(x*.32+dyy*.16+n3*1.2);im[k]=ramp(np.clip(v,0,.99),MUC,.7)[k];ed=k&~(cv2.erode((k|(np.abs(dyy)<3)*(mu>.95)).astype(np.uint8),np.ones((3,3)))>0);im[ed]=(34,40,8);q=np.random.default_rng(3)
        for j in range(14):
            x0,p,s=166+q.uniform(-56,56),q.uniform(-.9,.9),q.uniform(1.6,3.6);y0=PY+p*h[0,int(x0)];g=np.hypot(X-x0,Y-y0);f=k&(g<s);im[f&(g>s-1.1)]=(74,84,18);im[f&(g<=s-1.1)]=(232,238,150)
    return im
if __name__=='__main__':
    D='/home/claude/px/vid/silentchest/a/';t=time.time()
    if 'test' in sys.argv:
        o=[ring(0,0,0),ring(1,0,0),ring(1,1,0),ring(1,1,1),pipe(0,0),pipe(.75,0),pipe(1,1)];print((time.time()-t)/7);a=[q[60:380] for q in o]
        cv2.imwrite('/tmp/sil/tubes.png',cv2.resize(np.concatenate([np.concatenate(a[:4],1),np.concatenate(a[4:]+[a[0]*0],1)],0)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    else:
        e=lambda k:k*k*(3-2*k)
        R=[ring(i/10,0,0) for i in range(11)]+[ring(1,i/10,0) for i in range(1,11)]+[ring(1,1,i/10) for i in range(1,11)];print(time.time()-t,flush=True)
        Q=[ring(L(1,.12,i/12),L(1,.55,i/12),L(1,.0,min(1,i/9))) for i in range(13)];P_=[pipe(i/8*.80,0) for i in range(9)]+[pipe(.80+.2*i/6,i/6) for i in range(1,7)];pickle.dump(dict(close=R,open=Q,pipe=P_),open(D+'tubes.pkl','wb'));print(time.time()-t)
