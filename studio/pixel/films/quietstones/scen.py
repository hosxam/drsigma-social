import sys;sys.path.insert(0,'/home/claude/px/vid/quietstones')
from kit import *
import kit,facepe
from field import *
from scipy.ndimage import gaussian_filter
A_=Q+'a/';_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
SEC=_l('sec');LIV=_l('liv');ST=_l('stone');HER=_l('her');PR=_l('prop');X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W]
INK=(20,5,12);n1,n2,n6,n20=[noise(H,W,s,i+40) for i,s in enumerate((1,2,6,20))]
_cv=pickle.load(open('/home/claude/px/vid/coveredexit/a/props.pkl','rb'));PROBE=(_cv['probe'][0][::-1],_cv['probe'][1][::-1]);TH0=_cv['thea']
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0)&(BB<.85);im[mm]=(im[mm]*k).astype(np.uint8)
def over(im,d,al=None,tint=None):
    m=d['m'] if al is None else d['m']&(BB<al);a=d['im']
    if tint is not None:a=np.clip(a*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[m]=a[m]
# ---------------------------------------------- places
_f=.5+.5*np.sin(X*.23+.9*np.sin(X*.051)+.25*np.sin(Y*.018));ROOM=ramp(np.clip(.20+.40*_f+.05*n20+.02*n2+.16*np.exp(-(((X-70)/110)**2+((Y-120)/170)**2)),0,.99),hx('0a1e28 123440 1c4e58 2c6c72 468c8c 6caca4 9accbc'),.85)
_g=ramp(np.clip(.30+.04*n20,0,.99),hx('3c2c1c 6a5030 9c7c4c c8a870'),.8);_k=Y<26;ROOM[_k]=ramp(np.clip(.6-.03*(Y-10),0,.99),hx('2a2e3a 5a6270 98a4b0 d8e0e8'),.7)[_k]
_lu=(TH0@np.array([.3,.59,.11]))/255.;THEA=ramp(np.clip(_lu*1.08-.02,0,.99),hx('080c1e 101a36 1c2c52 2e4474 46649a 6c8cbc 9cb8d8 d4e2f0'),.8).astype(np.uint8);_k=_lu>.80;THEA[_k]=TH0[_k];_k=(TH0.max(2).astype(int)-TH0.min(2)<34)&(Y<110);THEA[_k]=TH0[_k]
_fl=Y>430;THEA[_fl]=ramp(np.clip(.44+.10*np.sin(X*.2)*np.sin((Y-430)*.3)+.06*n6-(Y-430)*.002,0,.99),hx('0c1024 1a2442 2c3c62 465c86 6a84ac'),.8)[_fl];THEA[(Y>426)&(Y<431)]=(14,16,30)
VEL=ramp(np.clip(.40+.12*np.sin((X*.5+Y*.9)*.05+2*n20)+.05*n6+.04*n1+.20*np.exp(-(((X-100)/130)**2+((Y-160)/170)**2)),0,.99),hx('12061e 220c36 361650 4e246c 6a3888 8c56a6'),.9)
# ---------------------------------------------- ultrasound
UP=hx('020306 0a0e14 161e28 26323e 3a4a58 56697a 7a90a0 a6b8c4 d2dee4 f6fafc');GX,GY=150.,262.;GA=math.radians(-14)
def _gb(gx=GX):
    u=(X-gx)*math.cos(GA)+(Y-GY)*math.sin(GA);v=-(X-gx)*math.sin(GA)+(Y-GY)*math.cos(GA);w=46*np.sqrt(np.clip(1-(u/86.)**2,0,1))*(1-.30*np.clip(u/86.,-1,1));return u,v,w
_u,_v,_w=_gb();GBM=np.abs(_v)<_w
_sp=lambda s,r:(lambda a:a/a.mean())(np.sqrt(gaussian_filter(np.random.default_rng(s).standard_normal((H,W)),(.7,r))**2+gaussian_filter(np.random.default_rng(s+50).standard_normal((H,W)),(.7,r))**2))
SPK=[_sp(i,1.7) for i in range(5)]
_b=.30+.05*n20+.05*n6;_b+=.22*np.exp(-((Y-150)/14)**2)*(.6+.4*np.sin(X/9.+n20));_b+=.45*np.exp(-((Y-178-6*np.sin(X/40.))/1.8)**2)
for x,y,r in((70,226,9),(238,214,8),(222,330,10),(62,350,11)):
    q=np.hypot((X-x)/1.7,Y-y);_b=np.where(q<r,.05,_b);_b+=.3*np.exp(-((q-r-1)/1.4)**2)
_b+=.42*np.exp(-((Y-408-10*np.sin(X/50.))/3.)**2);_e=np.abs(np.abs(_v)-_w);_b=np.where(GBM,.015,_b);_b+=.75*np.exp(-(_e/2.2)**2)*(np.abs(_u)<86)*(.45+.55*np.abs(np.cos(np.arctan2(_v,_u+1e-6)-1.57)));_b+=.20*((_v>_w)&(_v<_w+90)&(np.abs(_u)<74))   # brighter behind fluid
SX0=np.array([-46.,-20.,6.,32.,56.])
def scan(t,px,rattle=0.,on=1.,ring=None):
    """t drives speckle ; px probe x ; rattle amplitude of the stones"""
    b=_b.copy();ay=-40.;P=[]
    for i,u0 in enumerate(SX0):
        u=u0+rattle*13*math.sin(t*17+i*1.9)*(1 if i%2 else -1);w=46*math.sqrt(max(0,1-(u/86.)**2))*(1-.30*u/86.);r=(12,11,10,9,8)[i];v=w-r+1-rattle*22*abs(math.sin(t*13+i*2.3));P.append((GX+u*math.cos(GA)-v*math.sin(GA),GY+u*math.sin(GA)+v*math.cos(GA),r))
    for x,y,r in P:   # a dark shadow runs away from the probe behind every stone
        dx,dy=x-px,y-ay;L=math.hypot(dx,dy);al=((X-px)*dx+(Y-ay)*dy)/L;ac=np.abs((X-px)*dy-(Y-ay)*dx)/L;k=(al>L)&(ac<r*.92*al/L);b=np.where(k,b*.16,b)
        d=np.hypot(X-x,Y-y);b=np.where(d<r,.34,b);q=((X-x)*dx+(Y-y)*dy)/L;b=np.where((np.abs(d-r+1.5)<2.4)&(q<r*.25),1.25,b)
    i=int(t*14);sp=.6*SPK[0]+.4*SPK[1+i%4];an=np.arctan2(X-px,Y-ay);ds=np.hypot(X-px,Y-ay);fan=(np.abs(an)<.50)&(ds>158)&(ds<158+318*on);v=np.clip(b,0,1.4)*(.30+.72*sp)*np.clip(1.12-.0011*(ds-158),.5,1.2)+.02*sp;v+=.5*np.exp(-((ds-162)/3.)**2);im=np.zeros((H,W,3),np.uint8);im[:]=(6,10,20)
    g=(X%20<1)|(Y%20<1);im[g]=(12,20,34);im[fan]=ramp(np.clip(v,0,.99),UP,.7)[fan];e=(cv2.dilate(fan.astype(np.uint8),np.ones((3,3)))>0)&~fan;im[e]=(60,96,120)
    sw=158+((t*340)%318);k=fan&(np.abs(ds-sw)<1.5);im[k]=np.clip(im[k].astype(int)+40,0,255);put(im,*PROBE,px+9,-84,1.32);return im,P
# ---------------------------------------------- the cut-open bag
class Sim:
    def __init__(s,ev,R):
        """ev: t0 list of spawns [(t,i)], sqf(t),bkf(t),slosh(t), kin [(a,b,fn idx path)]"""
        s.R=np.array(R,float);s.T={}
        dt=1/120.;t0=ev['t0'];n=int((ev['t1']-t0)/dt);p=np.array(ev['p0'],float);v=np.zeros((5,2));a=np.array([0,1.,2.,3.,4.]);s.t0=t0;s.dt=1/60.;s.P=[];s.A=[];s.hit=[]
        for k in range(n):
            t=t0+k*dt;PP,RR=bag(ev['sq'](t),ev['bk'](t));PP=PP[:NB+7];RR=RR[:NB+7];kg=ev['gold'](t);act=[t>=q for q in ev['spawn']];sl=ev['slosh'](t)
            for i in range(5):
                if not act[i]:p[i]=ev['p0'][i];v[i]=0;continue
                if i==4 and kg is not None:
                    q=np.array(kg);v[i]=(q-p[i])/dt*.3;a[i]+=(q[0]-p[i][0])*.06;p[i]=q;continue
                v[i]+=dt*np.array([sl*(1+.3*math.sin(i*2.)),620.]);v[i]*=1-1.6*dt;p[i]+=v[i]*dt
            for it in range(4):
                for i in range(5):
                    if not act[i]:continue
                    for j in range(i):
                        if not act[j]:continue
                        d=p[i]-p[j];L=np.hypot(*d)+1e-6;o=s.R[i]+s.R[j]-.5-L
                        if o>0:
                            u=d/L;wi=0 if (i==4 and kg is not None) else .5;wj=1-wi;p[i]+=u*o*wi;p[j]-=u*o*wj;rv=(v[i]-v[j])@u
                            if rv<0:
                                v[i]-=u*rv*.62*(wi*2 if wi else 0);v[j]+=u*rv*.62
                                if rv<-55 and it==0:s.hit.append((t,-rv,p[i][0]))
                    if i==4 and kg is not None:continue
                    D=np.hypot(*(PP-p[i]).T)-RR;m=int(D.argmin());o=D[m]+s.R[i]
                    if o>0:
                        u=(PP[m]-p[i]);u/=np.hypot(*u)+1e-6;p[i]+=u*o;vn=v[i]@u;vt=v[i]@np.array([-u[1],u[0]])
                        if vn<0:
                            v[i]-=u*vn*1.30
                            if vn<-60 and it==0:s.hit.append((t,-vn,p[i][0]))
                        v[i]*=.996;a[i]+=vt*dt/s.R[i]*(-1)
            if k%2==0:s.P.append(p.copy());s.A.append(a.copy())
    def at(s,t):k=int(cl((t-s.t0)/s.dt,0,len(s.P)-1));return s.P[k],s.A[k]
_pr=np.random.default_rng(12);NP_=110;PS=_pr.uniform(0,1,NP_);PL=_pr.uniform(-.82,.82,NP_);PF=_pr.uniform(0,6.28,NP_);PZ=_pr.random(NP_)
_all=np.concatenate([AX0,CY0,CB0[18:]]);_ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_all,axis=0),axis=1))];_ln/=_ln[-1];_LB=_ln[NB]
def section(t,sq,bk,flow,stones=None,shut=False,num=None,hot=0.):
    """flow = travelled phase of bile ; stones=(pos,ang,active)"""
    im=SEC['f'][int(bk)][int(cl(round(sq*8),0,8))][0].copy();P,R=bag(sq,bk);allR=np.concatenate([R,RB[18:]])
    for i in range(NP_):
        s=PS[i]
        if s>.35 or not shut:s=(PS[i]+flow*(.6+.5*PZ[i]))%1. if not shut else s
        if s<_LB:s=min(s,_LB-.01) if shut else s
        x=np.interp(s,_ln,_all[:,0]);y=np.interp(s,_ln,_all[:,1]);r=np.interp(s,_ln,allR);j=min(len(_all)-2,int(np.searchsorted(_ln,s)));d=_all[j+1]-_all[j];d=d/(np.hypot(*d)+1e-6);o=PL[i]*(r-3)
        x+=-d[1]*o+2.4*math.sin(t*1.1+PF[i]);y+=d[0]*o+2.4*math.cos(t*.9+PF[i]);x,y=int(x),int(y)
        if 0<x<W-3 and 0<y<H-3:
            if PZ[i]>.45:im[y:y+2,x:x+2]=(222,226,96);im[y,x]=(255,255,206)
            else:im[y,x]=(196,208,84)
    # main pipe always trickles
    for i in range(16):
        u=(i/16+t*.32)%1;j=u*49;x=np.interp(j,np.arange(50),CB0[:,0])+4*math.sin(i*2.4);y=np.interp(j,np.arange(50),CB0[:,1]);im[int(y):int(y)+2,int(x):int(x)+2]=(232,232,120)
    if stones is not None:
        p,a,act=stones
        for i in range(5):
            if not act[i]:continue
            f=ST['s'][i][int(a[i]/(2*math.pi)*24)%24];x,y=p[i];k=(X-x-3)**2/ (ST['R'][i]*1.1)**2+(Y-y-5)**2/(ST['R'][i]*1.05)**2<1;k&=BB<.7;im[k]=(im[k]*.55).astype(np.uint8);put(im,f[0],f[1],x,y)
            if i==4 and hot>0:cv2.circle(im,(int(x),int(y)),int(16+3*math.sin(t*9)),(255,232,130),1);cv2.circle(im,(int(x),int(y)),int(18+3*math.sin(t*9)),(40,16,8),1)
    return im
# ---------------------------------------------- her
YSC=hx('5a3c10 8a6416 bc941e e2bc34 f6da62 fff0a0')
def blink(t):b=max(0,1-abs(((t+1.0)%2.7)-.10)/.10);return 1-b
def face(t,which='face',worry=0.,smile=0.,o=.95,gaze=(0,0),yel=0.,pale=0.,bg=None):
    im=(ROOM if bg is None else bg).copy();d=HER[which];sc=facepe.SC
    if yel>0:facepe.SC=np.array([lp(np.array(a),np.array(b),yel) for a,b in zip(sc,YSC)])
    a=paint_(d,max(.05,o*blink(t)),worry,gaze,smile,pale);facepe.SC=sc
    if yel>0:
        k=d['face']&(BB<.9);w=.20*yel;a=a.astype(float);a[k]=a[k]*(1-w)+np.array([236,190,50])*w;a=a.astype(np.uint8)
    dy=(1.6 if which!='eye' else .8)*math.sin(t*1.6);shadow(im,d['m'],150,260+dy,1.,0,10);put(im,a,d['m'],150,260+dy);return im
def paint_(d,o,worry,gaze,smile,pale):return facepe.paint(d['im'],d['P'],d['face'],o=o,worry=worry,gaze=gaze,smile=smile,pale=pale)
GHP=hx('04122a 08244a 0e3e70 1a629a 3090c4 66c2e4 b0ecfa f2ffff')
_td=HER['torso'];_a=paint_(_td,.95,0.,(0,0),.3,0);_gg=(_a.astype(float)@np.array([.3,.59,.11]))/255.;GLS=ramp(np.clip(_gg*.55,0,.99),GHP,.8).astype(np.uint8);_e=_td['m']&(cv2.erode(_td['m'].astype(np.uint8),np.ones((3,3)))==0);GLS[_e]=(150,240,255)
RUQ=(96,388)
def torso(t,glass=0.,pain=0.,worry=0.,smile=.3,o=.95):
    im=ROOM.copy() if glass<.5 else np.clip(ROOM*.45,0,255).astype(np.uint8);d=_td;a=paint_(d,max(.05,o*blink(t)),worry,(0,0),smile,0);shadow(im,d['m'],150,260,1.,0,10);im[d['m']]=a[d['m']]
    if glass>0:
        r=glass*330;k=d['m']&(np.hypot(X-RUQ[0],Y-RUQ[1])+6*n6<r)&(Y>215);im[k]=GLS[k];e=d['m']&(np.abs(np.hypot(X-RUQ[0],Y-RUQ[1])+6*n6-r)<2)&(Y>215);im[e]=(200,250,255);L=HER['liv'];m=L['m']&k;s=np.roll(np.roll(m,5,0),4,1)&k&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=L['im'][m]
        if pain<=0:
            g=HER['gb'];q=(cv2.dilate(g['m'].astype(np.uint8),np.ones((3,3)))>0)&~g['m']&m
            if int(t*6)%2:im[q]=(250,255,170)
    if pain>0:
        x,y=RUQ
        for i in range(3):
            q=(t*1.3+i/3)%1;r=8+46*q;k=np.abs(np.hypot(X-x,(Y-y))-r)<2.2*(1-q)+.8;k&=BB<(1.1-q)*pain;im[k]=(255,70,60)
        k=np.hypot(X-x,Y-y)<30*(1+.1*math.sin(t*8));k&=BB<.55*pain*np.exp(-(np.hypot(X-x,Y-y)/22)**2)*1.6;im[k]=(255,90,64)
    return im
# ---------------------------------------------- small things
def tick(v,x,y,q,s=1.):
    if q<=0:return
    k=min(1,q/.14);p=np.array([(-12,0),(-4,9),(13,-11)])*s*(1+.4*(1-k))+np.array([x,y]);
    for th,c in((9,(8,40,26)),(5,(70,226,140)),(2,(214,255,224))):cv2.polylines(v,[p.astype(np.int32)],False,c,th)
def zzz(v,x,y,t,n=3,c=(236,232,255)):
    for i in range(n):
        q=(t*.55+i/n)%1
        if q<.9:txt(v,(int(x+8*math.sin(q*5)+10*q),int(y-40*q)),'Z' if q>.4 else 'z',VT(32),c if q<.7 else (150,140,190),'mm',(20,12,36))
def clock(im,x,y,r,h,face=(246,241,226)):
    ol=(12,14,22);cv2.circle(im,(x+4,y+5),r+3,(10,10,18),-1);cv2.circle(im,(x,y),r+3,ol,-1);cv2.circle(im,(x,y),r+1,(214,54,60),-1);cv2.circle(im,(x,y),r-1,(255,130,110),1);cv2.circle(im,(x,y),r-5,ol,-1);cv2.circle(im,(x,y),r-6,face,-1)
    p=lambda a,q:(int(round(x+math.sin(a)*q)),int(round(y-math.cos(a)*q)))
    for i in range(12):a=i*math.pi/6;cv2.line(im,p(a,r-9),p(a,r-(12 if i%3 else 17)),ol,2 if r>30 else 1)
    for L,a,w,c in((r*.42,h*math.pi/6,5 if r>30 else 3,ol),(r*.66,h*2*math.pi,3 if r>30 else 2,(214,54,60))):cv2.line(im,(x,y),p(a,L),c,w)
    cv2.circle(im,(x,y),max(2,r//14),ol,-1)
def pie(im,x,y,r,f,c=(255,190,70)):
    a=np.degrees(2*math.pi*f);m=np.zeros((im.shape[0],im.shape[1]),np.uint8);cv2.ellipse(m,(x,y),(r-7,r-7),-90,0,a,1,-1);k=(m>0)&(np.tile(B8+.5,(66,38))[:im.shape[0],:im.shape[1]]<.55);im[k]=c
def thermo(t,q):
    im=ramp(np.clip(.26+.08*n20+.30*np.exp(-(((X-150)/90)**2+((Y-270)/170)**2))*(.5+.5*q),0,.99),hx('14060e 2c0c18 4c1420 76222a a43a34 d05e44'),.9).astype(np.uint8);x0=108;top,bot=70,318;d=np.minimum(np.where((Y>top)&(Y<bot),np.abs(X-x0),np.hypot(X-x0,Y-np.clip(Y,top,bot))),np.hypot(X-x0,Y-bot-12)-17)
    k=np.roll(np.roll(d<24,9,0),7,1);im[k]=(im[k]*.5).astype(np.uint8);im[d<24]=INK;k=d<22;im[k]=ramp(np.clip(.62-.018*(X-x0)+.02*n2-.012*np.abs(d-11),0,.99),hx('3a5068 6a88a0 9cb8ca c8dce6 ecf6fa ffffff'),.7)[k]
    for i in range(18):y=84+i*12;L=12 if i%5==0 else 7;im[y:y+2,x0+8:x0+8+L]=(40,50,70)
    lev=lp(270,104,q)+1.5*math.sin(t*9);c=(np.abs(X-x0)<5.5)&(Y>76)&(Y<326);im[c]=(34,30,44);c=(np.abs(X-x0)<4.5)&(Y>lev)&(Y<330)|(np.hypot(X-x0,Y-bot-12)<21);im[c]=ramp(np.clip(.62-.045*(X-x0),0,.99),hx('5a0410 960c1c d02030 f4504c ffa090'),.6)[c];im[(np.abs(X-x0+12)<1.5)&(Y>78)&(Y<308)]=(255,255,255);return im
def waves(v,t,k):return v
def entrance():
    r=np.random.default_rng(2);im=ramp(np.clip(.30+.12*n20+.02*n2+.45*(Y/330.),0,.99),hx('10081e 221036 3c1c50 643064 a04a68 d87860'),.9).astype(np.uint8);I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(10,8,18)
    d.rectangle((14,96,286,402),fill=(226,214,196),outline=ol);d.rectangle((14,96,286,104),fill=(250,244,230))
    for yy in range(114,186,34):
        for xx in range(26,270,32):f=r.random()<.6;d.rectangle((xx,yy,xx+20,yy+22),fill=(255,214,120) if f else (62,84,122),outline=ol);d.line((xx+10,yy,xx+10,yy+22),fill=ol)
    d.rectangle((44,192,256,240),fill=ol);d.rectangle((47,195,253,237),fill=(24,116,122));d.rectangle((47,195,253,198),fill=(120,220,210));d.rectangle((34,240,266,254),fill=(180,190,204),outline=ol);d.rectangle((78,254,222,402),fill=(255,236,180),outline=ol,width=2)
    im=np.array(I);k=Y>400;im[k]=ramp(np.clip(.34+.05*n6+.03*n1+.55*np.exp(-((X-150)/(46+np.maximum(Y-400,0)*.8))**2)*np.clip(1.1-(Y-400)/150,0,1),0,.99),hx('120e20 241e36 40364e 6a5862 b08c74 f0cc90'),.9)[k];txt(im,(151,217),'HOSPITAL',VT(48),(250,255,250),'mm',(6,40,44));return im
ENT=entrance()
def doors(t,q):
    im=ENT.copy();w=int(lp(70,8,q));
    for s in(0,1):
        x0=80 if s==0 else 220-w;im[256:401,x0:x0+w]=(150,196,206);im[258:399,x0+2:x0+max(3,w-2)]=(196,232,234);im[256:401,(x0+w-2) if s==0 else x0:(x0+w) if s==0 else x0+2]=(40,60,76)
        if w>30:
            for j in range(3):cv2.line(im,(x0+8+j*9,390),(x0+min(w-6,40+j*9),270),(240,252,252),2)
    return im
def flag(v,x,y,t,q):
    if q<=0:return
    h=int(34*min(1,q/.12));cv2.line(v,(x,y),(x,y-h),INK,5);cv2.line(v,(x,y),(x,y-h),(230,226,214),2)
    if q>.1:
        P=[(x+2+i*3,y-34+2*math.sin(t*9-i*.6)) for i in range(11)];P+=[(a,b+19) for a,b in P[::-1]];P=[np.array(P,np.int32)];cv2.fillPoly(v,P,(226,34,52));cv2.polylines(v,P,True,INK,2);cv2.line(v,(x+5,y-30),(x+28,y-30),(255,130,130),1)
def grasp(im,x,y,shut,rot=0.,sc=1.):
    d=PR['gshut' if shut else 'gopen'];h,w=d['m'].shape;tx,ty=PR['gtip'];A=cv2.getRotationMatrix2D((tx,ty),rot,sc);A[0,2]+=x-tx;A[1,2]+=y-ty;a=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(m,8,0),6,1)&~m&(BB<.8);im[s]=(im[s]*.5).astype(np.uint8);im[m]=a[m]
def clip(im,x,y,a,q):
    if q<=0:return
    k=min(1,q/.10);L=13;g=lp(8,2.2,k);c,s=math.cos(a),math.sin(a)
    for sd in(-1,1):
        P=[(x+c*u-s*sd*g*(1 if u<L*.7 else .4),y+s*u+c*sd*g*(1 if u<L*.7 else .4)) for u in(-L,0,L)];P=[np.array(P,np.int32)];cv2.polylines(im,P,False,INK,6);cv2.polylines(im,P,False,(176,196,214),4);cv2.polylines(im,[P[0]-1],False,(250,254,255),1)
def painbar(v,t,fn,q=1.,span=4.2):
    if q<=0:return
    y=int(lp(-46,22,q));x0,x1,h=16,254,38
    if y<2:return
    v[y+3:y+h+5,x0+3:x1+5]=(8,6,12);v[y-2:y+h+2,x0-2:x1+2]=(16,12,20);v[y:y+h,x0:x1]=(28,16,28)
    for i in range(62,x1-x0,12):v[y:y+h,x0+i]=(48,28,44)
    for j in range(8,h,10):v[y+j,x0+62:x1]=(48,28,44)
    now=fn(t);hot=now>.12;v[y:y+h,x0:x0+58]=(206,34,50) if hot else (24,112,96);txt(v,(x0+30,y+h//2+1),'PAIN',VT(32),(255,246,236),'mm');n=x1-x0-66
    P=[(x0+62+i,int(y+h-7-(h-14)*fn(t-(n-i)/n*span)-(1.2*math.sin((t-(n-i)/n*span)*5)))) for i in range(n)];P=[np.array(P,np.int32)];col=(255,84,84) if hot else (84,232,176);cv2.polylines(v,P,False,tuple(int(c*.4) for c in col),4);cv2.polylines(v,P,False,col,2);x,yy=P[0][-1];cv2.circle(v,(int(x),int(yy)),3,(255,250,240),-1)
def steam(im,t,x,y):
    for i in range(3):
        for j in range(26):
            u=(j/26+t*.5)%1;xx=int(x+i*34-34+8*math.sin(u*7+i+t*2));yy=int(y-70*u)
            if u<.95 and (j+int(t*20))%3:im[yy:yy+3,xx:xx+3]=np.clip(im[yy:yy+3,xx:xx+3].astype(int)+int(70*(1-u)),0,255)
