"""Cut-away of his right eye. Unit = eyeball radius. Plane of the cut: upper-outer (temple) at the top, lower-inner (nose) at the bottom, cornea on the left.
Polar angle th in degrees, 0 = back of the eye, negative = up."""
import os,sys;os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import *
import cv2,pickle
W,H=300,520;HERE='/home/claude/px/vid/thirstyfield/'
BT=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];Yp,Xp=np.mgrid[0:H,0:W].astype(float)
OL=(20,3,10)
SCLp=hx('4a3c44 7a666a a89290 cdb9ae e6d6c6 f6ebdc fffaf0');CHO=hx('2a040c 4c0a14 74141c 9c2422 c43a2c e25a3c f68a5c');RPE=hx('120608 24100c 3a1c12 54301c 704628')
RET=hx('7a2c14 b04c1c dc7a28 f6a63c ffcc64 ffe89c fffbe0');DEA=hx('2c2438 443a54 625672 847690 a69aac c8bec8 e8e2e6')
GEL=hx('0e1440 1a2664 2a3e8c 4260b0 6a8ace 9cb8e6 d4e4fa');WAT=hx('2a1c06 5a3c0a 8e6410 c49020 e6b83c f8dc74 fff6bc');BAK=hx('0a0610 120a1a 1c1024 28182e 38223a')
FAT=hx('0c0a1c 16122e 221c42 322a58 463c70 5e5288 7a6ea2');MUS=hx('2a0820 4c1238 762050 9e3866 c45a7c e08a98 f8c0bc')
IRI=hx('180a06 341a0c 5a3014 844c1e ae702e d49a48 f0c874');LEN=hx('5a5a4a 86866a aeac86 cecca4 e6e4c4 f6f4e0 ffffff');COR=hx('123a54 20607e 3a88a4 6ab0c4 a2d4de d8f2f4 ffffff')
OD=18.;MAC=-3.;TT=-80.;ORA=-116.;RR=.868          # disc, macula, tear, edge of the retina, radius of the retinal bed
S3=lambda x:(lambda k:k*k*(3-2*k))(np.clip(x,0,1))
def front(k):return np.interp(k,[0,.12,.85,1],[-73,-64,-13,9])
TA=-60.
def lift(th,k,ph=0.):
    """scar pulls the film up into a tent"""
    if k<=0:return np.zeros_like(th)
    d=np.abs(th-TA-3*np.sin(ph));return .36*k*np.clip(1-d/(17+13*k),0,1)**1.5+.012*k*np.exp(-(d/14)**2)*np.sin(th*1.1+ph*2)
def gelr(th,g):
    """radius of the jelly's skin: g 0 fills the eye, 1 shrunk"""
    a=np.abs(th);s=S3((112-a)/60);out=RR-.045-g*(.50*s+.0)+.02*g*s*np.sin(np.radians(th)*9)
    pk=np.exp(-((th-TT)/7.5)**2);return out+(RR-.045-out)*pk*(g<=1)
def make(sc,cx,cy,g=0.,k=0.,torn=0.,pull=0.,ph=0.,dry=0.,scar=0.,seed=5,sw=0.,nv=0.,fib=0.):
    """g jelly shrink, k peel, torn 0..1 hole, dry = fluid gone (film flat again), scar= sealed spots"""
    X=(Xp-cx)/sc;Y=(Yp-cy)/sc;r=np.hypot(X,Y);th=np.degrees(np.arctan2(Y,X));q=sc/200.
    n1=noise(H,W,1.1,seed);n3=noise(H,W,3.2,seed+1);n9=noise(H,W,11,seed+2);L=(-X*.5-Y*.7)/np.maximum(r,.01)      # +1 facing the light
    # orbit fat round the globe
    im,_,_=cells(H,W,17*q**.6,14*q**.6,FAT,(18,6,14),seed+3,warp=6*n9);im=(im*(.62-.26*np.clip((r-1.15)/.8,0,1))[...,None]).astype(np.uint8)
    # muscles (superior and inferior rectus): straps from the globe towards the back
    for s in(-1,1):
        p=bez([(.10,s*1.045),(.5,s*1.20),(1.0,s*1.12),(1.9,s*.80)],20);d,t=polyd(X,Y,p);w=.045+.075*np.sin(np.pi*np.clip(t*1.1,0,1))
        m=d<w+2.2/sc;im[m]=OL;m=d<w;v=.55-.25*(d/w)**2+.16*np.sin((Y-X*.1*s)*95+n3)+.05*n1+.1*(s<0);im[m]=ramp(np.clip(v,0,.99),MUS,.8)[m]
    # optic nerve
    a=np.radians(OD);c,s=np.cos(a),np.sin(a);u=X*c+Y*s;v_=-X*s+Y*c;u2=v_-.10*np.clip(u-1,0,2)**2
    m=(u>.93)&(np.abs(u2)<.150+2/sc);im[m]=OL;m=(u>.93)&(np.abs(u2)<.150);z=.72-1.6*np.abs(u2+.03)+.05*n1;im[m]=ramp(np.clip(z,0,.99),SCLp,.8)[m]
    m=(u>.86)&(np.abs(u2)<.112);z=.62-1.2*np.abs(u2+.03)+.16*np.sin(u2*170+n3*.8)+.05*n1;im[m]=ramp(np.clip(z,0,.99),hx('5a3416 8a5a26 b98a44 dcb46c f2d89c fdf0cc'),.8)[m]
    m=(u>.9)&(np.abs(u2)<.020);im[m]=ramp(np.clip(.6-14*np.abs(u2+.006),0,.99),CHO,.7)[m];m=(u>.9)&(np.abs(u2-.03)<.012);im[m]=(70,96,176)
    # wall of the eye: white coat, vascular coat, pigment
    front_=th*0+np.abs(th);back=front_<146
    im[(r<1+2.4/sc)&back]=OL;m=(r<1)&back;z=.60+.16*L*0+.12*n9+.09*np.sin(r*sc*.9+n3*1.3)*.6+.05*n1+.22*np.clip((r-.93)/.07,0,1)-.10*(Y>0);im[m]=ramp(np.clip(z,0,.99),SCLp,.8)[m]
    m=(r<.945)&back;im[m]=OL;m=(r<.942)&back;z=.40+.10*n3+.05*n1;im[m]=ramp(np.clip(z,0,.99),CHO,.8)[m]
    a_=np.floor(th*sc/200/2.3);cv=(np.abs(r-.916)<.013)&(np.abs((th*q/2.3)%1-.5)<.36)&back;im[cv]=ramp(np.clip(.75+.2*L,0,.99),CHO,.6)[cv];cv&=(r-.916>-.002)&(np.abs((th*q/2.3)%1-.4)<.14);im[cv]=(255,176,140)
    m=(r<.893)&back;z=.45+.35*(np.abs((th*q/.9)%1-.5)<.33)+.05*n1;im[m]=ramp(np.clip(z,0,.99),RPE,.8)[m]
    # inside: clear fluid
    ins=r<RR;z=.30+.07*n9+.05*n3+.16*L*np.clip(r,0,1);liq=ramp(np.clip(z+.08,0,.99),GEL,.85);im[ins]=liq[ins]
    lf=lift(th,k,ph)*(1-dry);rret=RR-lf;th_=.040;onr=(th>ORA)&(th<116)
    # space behind the film: denser blue with bright bubbles
    m=onr&(r<RR)&(r>rret)&(lf>.012);z=.44+.10*n9+.14*np.clip((r-rret)/.1,0,1);im[m]=ramp(np.clip(z,0,.99),WAT,.85)[m]
    # jelly
    gr=gelr(th,g);gr=np.minimum(gr,rret-th_-.004-sw*.145*np.exp(-(np.abs(th-MAC)/7.5)**2.4));gm=(r<gr)&(X>-.60)
    z=.46+.08*n9+.10*L*r+.05*np.sin((X*3+Y*9+n9*.5)*5)+.035*n1+.16*np.clip((r-gr+.05)/.05,0,1)*(g>.02);jel=ramp(np.clip(z,0,.99),GEL,.85);im[gm]=jel[gm]
    lT=float(lift(np.array([TT-5.]),k,ph)[0])*(1-dry)
    if g>.03:
        e=(np.abs(r-gr)<1.3/sc)&(X>-.55)&(np.abs(th)<112);im[e]=(214,248,246)
        for j in range(7):                                    # thin strands from the shrunken jelly to the tug point
            t0=TT+(j-3)*2.2;p=[(np.cos(np.radians(t0+(j-3)*2.6))*(RR-lT-.36*g),np.sin(np.radians(t0+(j-3)*2.6))*(RR-lT-.36*g)),(np.cos(np.radians(TT+(j-3)*.7))*(RR-lT-.05-.05*torn-pull*.06),np.sin(np.radians(TT+(j-3)*.7))*(RR-lT-.05-.05*torn-pull*.06))]
            P=[np.round((np.array(p)*sc+[cx,cy])*8).astype(np.int32)];cv2.polylines(im,P,False,(150,214,220),1,0,3)
    # the film
    hw=5.2;hole=torn>0;gap=hole&(np.abs(th-TT)<hw*torn);rm=onr&~gap&(np.abs(th-OD)>4.6)
    tk=np.where(np.abs(th-MAC)<9,th_*(1-.52*np.exp(-((th-MAC)/2.6)**2)+.22*np.exp(-((np.abs(th-MAC)-5.2)/2.)**2)),th_)*np.clip((116-np.abs(th))/8,.2,1)
    tk=tk+sw*(.125*np.exp(-(np.abs(th-MAC)/7.5)**2.4)+.02*np.exp(-((th-MAC)/2.4)**2))
    rin=rret-tk;m=rm&(r<rret+1.6/sc)&(r>rin-1.8/sc);im[m]=OL;m=rm&(r<rret)&(r>rin);w=(r-rin)/np.maximum(tk,1e-3)
    off=np.clip(lf/.02,0,1);z=.60+.22*(1-w)-.12*(np.abs(w-.42)<.10)-.14*(np.abs(w-.72)<.07)+.05*n1+.08*L;a1=ramp(np.clip(z+.10*np.exp(-((th-MAC)/7)**2),0,.99),RET,.8);a2=ramp(np.clip(z-.08,0,.99),DEA,.8);z=BT<off;a1[z]=a2[z];im[m]=a1[m]
    if q>.8:
        dots=rm&(np.abs(w-.42)<.16)&(np.abs((th*q/.75)%1-.5)<.27);dc=np.where(off[...,None]>.5,np.array([70,58,92]),np.array([150,56,30]));im[dots&m]=dc.astype(np.uint8)[dots&m]
        rods=rm&(w>.78)&(w<1)&(np.abs((th*q/.42)%1-.5)<.24)&m;im[rods]=np.where(off[...,None]>.5,np.array([112,100,128]),np.array([255,240,170])).astype(np.uint8)[rods]
    e=rm&(np.abs(r-rin)<1.0/sc);im[e]=np.where(off[...,None]>.5,np.array([226,220,232]),np.array([255,246,200])).astype(np.uint8)[e]
    if sw>.05:                                            # pockets of fluid inside the swollen centre
        for j,(a_,w_,ra,rw) in enumerate(((0,.50,2.0,.27),(-3.7,.46,1.35,.22),(3.8,.47,1.4,.23),(-6.6,.44,.9,.15),(6.7,.44,.9,.15),(-1.9,.80,.8,.09),(2.1,.80,.8,.09))):
            e=((th-MAC-a_)/(ra*sw))**2+((w-w_)/(rw*sw))**2;k_=m&(e<1.35);im[k_]=OL;k_=m&(e<1);im[k_]=ramp(np.clip(.52+.30*L-.25*(w-w_)/rw*.6+.05*n3,0,.99),WAT,.8)[k_];k_=m&(((th-MAC-a_+ra*.35*sw)/(ra*.25*sw))**2+((w-w_+rw*.45*sw)/(rw*.18*sw))**2<1);im[k_]=(255,255,240)
    # flap of the horseshoe tear: hinge on the front (cornea) side, tugged inwards
    P2=lambda t,rr:np.array([np.cos(np.radians(t))*rr,np.sin(np.radians(t))*rr])
    if hole:
        l0=float(lift(np.array([TT-hw*torn]),k,ph)[0])*(1-dry);r0=RR-l0-.02;tip=P2(TT-hw+hw*1.25*torn,r0-(.115*torn+.05*pull)*(1-.75*dry));p=bez([P2(TT-hw*torn-.4,r0),P2(TT-hw*.6,r0-.012),tip],12);d,t=polyd(X,Y,p);w0=.020*(1-.35*t)
        m=d<w0+2/sc;im[m]=OL;m=d<w0;im[m]=ramp(np.clip(.62+.1*n1-.3*(d/w0)**2+.15*L,0,.99),DEA if k>.02 and dry<.5 else RET,.7)[m]
        if g>.03 and pull>0:
            Q=[np.round((np.array([tip,P2(TT-1,RR-lT-.36*g)])*sc+[cx,cy])).astype(np.int32)];cv2.polylines(im,Q,False,(214,248,246),max(1,int(1.4*q)))
    if scar>0:
        for s_ in(-1,1):
            for j in range(2):
                if scar>(j+(s_>0)*.5)/2:
                    tt=TT+s_*(hw+1.8+3.4*j);m=(np.abs(th-tt)<1.25)&(r<.905)&(r>RR-.03);im[m]=ramp(np.clip(.80-.3*np.abs(th-tt)/1.25+.05*n1,0,.99),hx('8a7a70 bcae9e e0d6c2 f8f2e2 ffffff'),.7)[m]
    pt=lambda t_,r_:(np.array([np.cos(np.radians(t_))*r_*sc+cx,np.sin(np.radians(t_))*r_*sc+cy]))
    lr=lambda t_:RR-float(lift(np.array([float(t_)]),k,ph)[0])*(1-dry)-th_
    if nv>0:                                             # fragile new vessels growing off the film into the jelly
        rv=np.random.default_rng(12)
        for j in range(15):
            t0=TA+rv.uniform(-15,15);a_=rv.uniform(-.5,.5);P=[];r0=lr(t0);l=(.10+.13*rv.random())*nv;tt=t0
            for i in range(13):P.append(pt(tt,r0-l*i/12));a_+=rv.normal(0,.42);tt+=a_*1.25
            Q=[np.round(np.array(P)*8).astype(np.int32)];w_=max(1,int(1.5*q+.6));cv2.polylines(im,Q,False,(48,4,14),w_+2,0,3);cv2.polylines(im,Q,False,(222,48,50),w_,0,3);x,y=P[-1];cv2.circle(im,(int(x),int(y)),w_+1,(48,4,14),-1);cv2.circle(im,(int(x),int(y)),w_,(255,130,100),-1)
    if fib>0:                                            # scar: pale cords from the film to the tent top, tightening
        rv=np.random.default_rng(4);top=pt(TA,lr(TA)-.03-.05*(1-k))
        for j in range(20):
            t0=TA+(-1 if j%2 else 1)*rv.uniform(7,30+6*k);e_=pt(t0,lr(t0)+.004);md=(top+e_)/2+(pt(TA,.45)-top)*(-.10)*(1-k)*rv.uniform(.2,1);top_=top+rv.normal(0,.012*sc,2);P=bez([tuple(e_),tuple(md),tuple(top_)],12);n_=int(12*min(1,fib*1.3+.1*rv.random()))
            if n_>1:Q=[np.round(np.array(P[:n_])*8).astype(np.int32)];w_=max(1,int((1+rv.integers(0,3))*q));cv2.polylines(im,Q,False,(60,48,70),w_+2,0,3);cv2.polylines(im,Q,False,(226,220,232) if j%3 else (255,252,246),w_,0,3)
    # disc cup
    c,s=np.cos(np.radians(OD)),np.sin(np.radians(OD));u=X*c+Y*s;v_=-X*s+Y*c;m=(np.abs(v_)<.074)&(u>.832+.045*np.exp(-(v_/.030)**2)+4*v_**2)&(u<.93);im[m]=ramp(np.clip(.72-2.2*np.abs(v_+.01)+.05*n1,0,.99),hx('8a5a26 b98a44 dcb46c f2d89c fdf0cc fffbe8'),.7)[m]
    # front of the eye: ciliary body, iris, lens, cornea
    for s in(-1,1):
        p=bez([(-.50,s*.78),(-.58,s*.70),(-.655,s*.60)],10);d,t=polyd(X,Y,p);w=.075+.022*np.sin(t*60);m=(d<w+2/sc)&(r<.94);im[m]=OL;m=(d<w)&(r<.94);im[m]=ramp(np.clip(.42+.12*n3+.2*np.sin(t*60)*.4+.1*L,0,.99),MUS,.8)[m]
        p=bez([(-.70,s*.62),(-.74,s*.42),(-.775,s*.20)],10);d,t=polyd(X,Y,p);w=.030;m=d<w+2/sc;im[m]=OL;m=d<w;im[m]=ramp(np.clip(.5+.2*np.sin(t*70)*.5+.1*n1+.1*L,0,.99),IRI,.8)[m]
        for j in range(5):P=[np.round((np.array([(-.60,s*(.62-.02*j)),(-.58-.04*j,s*.43)])*sc+[cx,cy])*8).astype(np.int32)];cv2.polylines(im,P,False,(196,206,220),1,0,3)
    e=((X+.60)/.150)**2+(Y/.44)**2;m=e<1+5/sc;im[m]=OL;m=e<1;z=.58+.10*np.sin(np.sqrt(np.clip(e,0,1))*26)*.5-.55*(X+.62)+-.28*Y+.03*n1;im[m]=ramp(np.clip(z,0,.99),LEN,.8)[m];hl=((X+.665)/.022)**2+((Y+.17)/.12)**2<1;im[hl]=(255,255,255)
    rc=np.hypot(X+.45,Y);co=(X<-.70)&(rc<.735)&(rc>.665);aq=(X<-.67)&(rc<=.665)&(r<1.6)&(e>1+5/sc);qk=aq&(np.abs(im.astype(int)-np.array(OL)).sum(-1)>=0)
    base=qk&(X<-.715-.13*np.clip(.62-np.abs(Y),0,1)*0-.06*(np.abs(Y)<.2)*0)&~((np.abs(Y)>.17)&(X>-.80-.0+.0*X)&(np.abs(X+.70+.10*(.62-np.abs(Y)))<.045));im[base]=ramp(np.clip(.52+.06*n9+.03*n1,0,.99),GEL,.8)[base]
    m=(X<-.68)&(rc<.735+2.2/sc)&(rc>.665-1.6/sc)&(np.abs(Y)<.72);im[m]=OL;co&=np.abs(Y)<.70;im[co]=ramp(np.clip(.55+.25*L+.10*np.sin(rc*sc*1.1)+.04*n1,0,.99),COR,.8)[co]
    return im,gm&(r<rret-.05)
VIEWS=dict(mac=(600,-368,284),top=(300,-6,390),full=(104,158,236),mid=(200,46,330),near=(560,40,690),back=(300,-40,250))
if __name__=='__main__':
    from multiprocessing import Pool
    V=VIEWS;J={}
    for i in range(9):J['nv',i]=('top',dict(nv=i/8+.001))
    for i in range(3):J['fulln',i]=('full',dict(nv=1.,ph=i*2.1))
    for i in range(13):J['scar',i]=('top',dict(nv=1-.6*i/12,fib=min(1,i/5+.12),k=float(S3(np.float64((i-3)/9)))*1.,ph=i*.3))
    for i in range(11):J['sw',i]=('mac',dict(sw=i/10,g=0.))
    J['f0']=('full',dict());J['fsc']=('full',dict(nv=.4,fib=1,k=1.))
    def run(k):v,a=J[k];return k,make(*V[v],**a)
    with Pool(2) as p:o=dict(p.map(run,list(J),2))
    pickle.dump(o,open(HERE+'a/sec.pkl','wb'));b=[o[k][0] for k in(('nv',8),('scar',5),('scar',12),('sw',0),('sw',10),'fsc')]
    cv2.imwrite(HERE+'t.png',cv2.resize(np.concatenate(b,1)[...,::-1],None,fx=1.1,fy=1.1,interpolation=0))
