"""She was buttering toast. An ovary hangs on a stalk like a lamp on a cord, and this morning it swung round."""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe');sys.path.insert(0,'/home/claude/px/vid/lampcord')
from geo import *
import kit
from facepe import paint
AD='/home/claude/px/vid/lampcord/a/';_l=lambda n,d=AD:pickle.load(open(d+n+'.pkl','rb'))
PR=_l('props');BO=_l('body')+[_l('calm')];FA=_l('face');AN=_l('anat');SP_=_l('props','/home/claude/px/vid/stucktraveller/a/');CA=_l('app')[0]
C,DUR=cues('lampcord',dict(pain=('then a',0,-.08),threw=('she threw',0,-.12),what=('what just',0,-.08),inn=('happened in',0,.12),ov=('an ovary',0,-.10),like=('like a',0,-.10),vess=('and its',0,-.08),cyst=('hers has',0,-.08),heavy=('heavy',0,-.10),morn=('and this',0,-.08),sw=('swung',0,-.02),once=('once',0,-.06),twice=('twice',0,-.06),veins=('the soft',0,-.10),close=('close first',0,-.08),art=('but the',0,-.08),drain=('and nothing',0,-.08),swell=('so the',0,-.08),dark=('turns dark',0,-.05),soon=('soon',0,-.08),either=('either',0,-.08),app=('could it',0,-.08),could=('it could',0,-.05),but=('but that',0,-.08),this1=('this one',0,-.08),slap=('slap',0,-.03),preg=('a pregnancy',0,-.30),us=('then an',0,-.08),still=('still shows',0,-.10),fine=('flowing',0,.02),clear=('clear her',0,-.12),flow=('a twisted',0,-.08),only=('you only',0,-.08),call=('so call',0,-.08),key=('through a',0,-.08),turn=('turn it',0,-.05),leave=('and leave',0,-.05),even=('even if',0,-.06),rec=('it often',0,-.05),cord=('the cord',0,-.10),fin=('she can',0,-.10)),1.15)
c=C;LOOP=DUR-.40;PI2=2*math.pi;RN=np.random.default_rng(11).random((90,4));CB=(70,160,235)
_b=kit._b
def kf(t,*q):return keys(t,list(q))
def add2(a,b):return [x+y for x,y in zip(a,b)]
def spr(im,s,x,y,sc=1.,rot=0.,al=None,k=1.):return put(im,s[...,:3] if k==1. else (s[...,:3]*k).astype(np.uint8),s[...,3]>0,x,y,sc,rot,al)
def gl(im,x,y,r,col=(255,214,110),a=.9):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X[s]-x,Y[s]-y)/r;k=RIM[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=(R[k]*.45+np.array(col)*.55).astype(np.uint8)
# ---------------------------------------------------------------- what the stalk is doing
def phi(t):
    if t>=c['turn']-.05:return 2*PI2*(1-ss(t,c['turn']-.05,c['leave']-.10))
    a=ss(t,c['once']-.12,c['once']+.34);b=ss(t,c['twice']-.10,c['twice']+.36);q=t-c['once']-.34;z=t-c['twice']-.36
    return PI2*(a+b)+PI2*(.05*math.sin(q*18)*math.exp(-q*7)*(q>0)*(z<-.4)+.06*math.sin(z*17)*math.exp(-z*6)*(z>0))
def st(t):
    """pinch of veins, pinch of arteries, swelling, congestion, dusk"""
    pv=ss(t,c['close']-.25,c['close']+.45);pa=ss(t,c['soon']+.1,c['either']);sw=.35*ss(t,c['drain'],c['swell'])+.65*ss(t,c['swell']+.1,c['dark']);cg=ss(t,c['drain'],c['dark']-.1);dd=ss(t,c['dark']-.05,c['dark']+.50)
    if t>=c['turn']:u=c['leave'];k=ss(t,u-.1,u+.3);pv*=1-k;pa*=1-k;dd=1-ss(t,c['rec']-.05,c['rec']+.45);cg=1-.62*ss(t,c['rec']+.30,c['cord']);sw=1-.45*ss(t,c['rec'],c['cord'])
    return pv,pa,sw,cg,dd
def supply(t):
    if t>=c['turn']:return .95*ss(t,c['leave']-.05,c['cord']-.1)
    return 1-.25*ss(t,c['close'],c['close']+.4)-.25*ss(t,c['drain'],c['swell'])-.28*ss(t,c['swell'],c['soon'])-.22*ss(t,c['soon']+.1,c['either']+.05)
_T=np.arange(0,DUR+1,.02);_S=np.array([st(x)[:2] for x in _T]);_FA=np.cumsum(2.0*(1-_S[:,1])*(1+.6*np.maximum(0,np.sin(_T*7.5)))*.02);_FV=np.cumsum(1.6*(1-_S[:,0])*.02)
fa=lambda t:float(np.interp(t,_T,_FA));fv=lambda t:float(np.interp(t,_T,_FV))
# ---------------------------------------------------------------- the pelvis
BG=bgd('0e0716 190e26 271638 38204e 4c2e66 624080',5,(110,220,130));PLM=hx('10081a 1c1030 2c1a46 40285e 563a78 6e4e92 8a6aac aa8cc6')
def motes(im,t,n=26,col=(170,130,206)):
    for i in range(n):a,b,e,f=RN[(i*7+3)%90];x=int((a*W+t*9*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
def _pel(n):
    im=BG.copy();b,m=AN[n]['b'];g=(b@np.array([.3,.59,.11]))/255.;q=ramp(np.clip(g*.72,0,.99),PLM,.8);im[m]=q[m];return im
PBG={n:_pel(n) for n in('med','wide')}
def organs(im,n):
    a,m=AN[n]['d'];s=np.roll(np.roll(m,7,0),5,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=a[m]
def ax_path(P,k=1.6):
    p=bez(P,60) if len(P)<=4 else np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=int(L[-1]*k)+4;u=np.linspace(0,L[-1],n);return np.stack([np.interp(u,L,p[:,0]),np.interp(u,L,p[:,1]),0*u],1)
def pelvis(t,sw=0.,k=.60):
    """womb in the middle; her right ovary hangs on its stalk from the side wall"""
    im=PBG['med'].copy();motes(im,t);E=(84+34*math.sin(sw),238+4*(1-math.cos(sw)),0);B=Buf();ax=ax_path([(-26,96),(34,120),(84,170),E[:2]]);ribbon(B,ax,0,.62,0,0,0,0,fa(t),fv(t),20,None);B.draw(im);organs(im,'med')
    B=Buf();lx,ly=AN['med']['lg'];P=ax_path([(lx,ly),(lx-24,ly+14),(E[0]+26,E[1]+16)]);tube(B,P,np.full(len(P),4.2),PN['ov'],lambda v,p,u:(v*.86+.04*np.sin(u*6),p));ovary(B,E,.25*math.sin(t*1.3),-sw,k);B.draw(im);return im,E
def _close():
    im=PBG['med'].copy();organs(im,'med');A=np.float32([[2.3,0,150-2.3*96],[0,2.3,230-2.3*230]]);z=cv2.warpAffine(im,A,(W,H),flags=1,borderMode=cv2.BORDER_REPLICATE);z=cv2.GaussianBlur(z,(0,0),5)*.42+BG*.34;return (np.floor((z+BB[...,None]*14)/12)*12).clip(0,255).astype(np.uint8)
CBG=_close()
def stage(im,t,x=150,y0=-14,yE=196,k=1.42,p=None,s=None,a=None,cyst=1.,bf=True,w0=20.,z=(.34,.86)):
    """the ovary on its stalk, near"""
    p=phi(t) if p is None else p;pv,pa,sw,cg,dd=s or st(t);a=.03*math.sin(t*2.1) if a is None else a;R=yE-y0-10*k*min(1,abs(p)/12.6);E=(x+R*math.sin(a),y0+R*math.cos(a),0);B=Buf();ax=line((x,y0,0),E,bend=-14*a*k);ribbon(B,ax,p,k,pv,pa,cg*.8,dd*.9,fa(t),fv(t),w0,z0=z[0],z1=z[1],beads=bf);C_=ovary(B,E,p+.12*math.sin(t*1.1),-a,k,sw,cg,dd,.04*math.sin(t*1.7),cyst);B.draw(im);return E,C_
# ---------------------------------------------------------------- the kitchen
def pend(im,t,x,y0,yE,k,p=0.,a=0.,on=1.,gr=None):
    R=yE-y0;E=(x+R*math.sin(a),y0+R*math.cos(a),0);B=Buf();cordc(B,line((x,y0,0),E,bend=-10*a),p,k*.9);cc=lamp2(B,E,p,on,k,-a);B.draw(im,7);cv2.ellipse(im,(int(x),int(y0)),(int(15*k),int(8*k)),0,0,180,(30,16,14),-1);cv2.ellipse(im,(int(x),int(y0)),(int(13*k),int(6*k)),0,0,180,(204,150,48),-1);glow(im,cc,on*.8,gr or 74*k);return cc
def dust(im,t,n=24):
    for i in range(n):
        a,b,e,f=RN[(i*5+2)%90];x=int((a*200+60+t*7)%W);y=int((b*300+t*9)%330+60);im[y,x:x+1+(i%5==0)]=(255,250,214)
def woman(im,i,x,y,sc,t):
    a,m,h=BO[10 if i==10 else int(round(cl(i,0,9)))];put(im,a,m,x,y+1.2*math.sin(t*2.2),sc);return x+(h[0]-200)*sc,y+(h[1]-260)*sc
TB=PR['table'];TM=TB[...,3]>0
def tabletop(im,t,q=9.,kn=None,mug=True):
    """q seconds since the knife hit"""
    im[TM]=TB[TM][:,:3];b=5*abs(math.sin(q*15))*math.exp(-q*7) if q>=0 else 0
    for x,y,rx,ry in((152,452,76,30),(262,446,24,9),(36,424,44,12)):k=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(RIM<.55);im[k]=(im[k]*.5).astype(np.uint8)
    spr(im,PR['dish'],36,408,.50);spr(im,PR['mug'],262,412,.62);wob=2.2*math.sin(q*31)*math.exp(-q*5) if q>=0 else 0;spr(im,PR['plate'],150,440,.62,wob);spr(im,PR['toast'],136,426-b*1.4,.62,wob*2)
    for i in range(3):
        u=(t*.45+i/3)%1;x=258+5*math.sin(t*2+i*2+u*5);y=int(380-46*u)
        if u<.85:cv2.ellipse(im,(int(x),y),(int(2+4*u),2),0,0,360,(255,250,236),1)
    if 0<=q<.5:
        for i in range(16):a,b_,e,f=RN[i+30];x=int(180+(a-.5)*150*q*2.4);y=int(424-190*q*b_+420*q*q);im[max(0,min(H-2,y)):y+2,max(0,min(W-3,x)):x+2]=(214,140,60)
def knife(im,t):
    s=PR['knife'];f=.22
    if t<f:u=t/f;spr(im,s,lp(206,196,u),lp(250,430,u*u),.72,lp(64,-16,u))
    else:q=t-f;spr(im,s,196,430-34*abs(math.sin(q*11))*math.exp(-q*6),.72,-16+15*math.sin(q*14)*math.exp(-q*5))
KIT=PR['kit']
def hook(t):
    im=KIT.copy();dust(im,t);pend(im,t,212,6,54,.62,0,.05*math.sin(t*2.2),1.);i=3*ss(t,.30,.95);woman(im,i,lp(118,104,i/9),lp(296,286,i/9),.84,t);tabletop(im,t,t-.22);knife(im,t);return im
def cnt(t,i,x=116,y=270,sc=.86,on=1.,a=0.):
    im=PR['cnt'].copy();dust(im,t);pend(im,t,226,6,60,.66,0,a,on);h=woman(im,i,x,y,sc,t);return im,(h[0]+16,h[1])
def sink(t):
    """she's bent over the sink, water running"""
    im=PR['kit'].copy();dust(im,t);q=t-c['threw'];h=5*math.sin(q*17)*math.exp(-q*1.6)+4*math.sin(q*5);a,m,_=BO[9 if q>.12 else 8];put(im,(a*.96).astype(np.uint8),m,66,312+h,1.05)
    spr(im,PR['tap'],242,338,.95);x0=267
    for i in range(3):x=x0+i*3;v=(np.arange(326,420)*.23-t*9+i)%1;im[326:420,x-1:x+3]=np.where((v<.6)[:,None,None],np.array([206,240,252]),np.array([120,190,226])).astype(np.uint8)
    im[404:]=ramp(np.clip(.70+.05*noise(H,W,1.6,8)-.001*(Y-404),0,.99),hx('5a6470 8894a0 b4c0c8 d8e2e6 f6fafa'),.8)[404:];im[402:405]=(255,255,255);im[400:402]=(40,50,64);im[414:417]=(120,134,148)
    for i in range(12):a_,b,e,f=RN[i+8];u=(t*2.4+a_)%1;xx=int(min(W-4,268+(b-.5)*70*u));yy=int(402-26*u*(1-u)*4*e);im[yy:yy+2,xx:xx+2]=(226,248,255)
    return im
FB=cv2.GaussianBlur(cv2.resize(PR['cnt'][40:330,0:167],(W,H)),(0,0),7);FB=(np.floor((FB*.86+BB[...,None]*18)/14)*14).clip(0,255).astype(np.uint8)
def face(t,eye,worry,gaze=(0,0),smile=0.,sc=1.,dx=0,dy=0,pale=0.):
    if (t*.42)%1>.955:eye=.1
    d=FA[0];a=paint((d['im']*np.array([.95,.90,.86])).astype(np.uint8),d['P'],d['face'],eye,worry,gaze,1.,smile=smile,pale=pale);im=FB.copy();put(im,a,d['m'],150+dx,268+dy+1.6*math.sin(t*2.1),sc);return im
# ---------------------------------------------------------------- the stalk cut across
RC,CX0,CY0=112.,150.,236.
_n1=noise(H,W,1.4,3);_n5=noise(H,W,6,4);VSL=[(-54,-30,36,25,.5),(58,34,33,23,.35)];ASL=[(26,-46,24),(-34,50,21)]
LIGP=hx('3a0e24 6c2440 a04a62 c87884 e6a6a2 f6cebe fff0e2');WALA=hx('4a0610 8a1620 c23a3a e4705c f8aa8c ffe0c8');WALV=hx('1c1848 323a86 5668bc 8ea4e0 cadaf8');BLA=hx('6a0410 a40e1a dc2a2c fa5a48 ff9a7c');BLV=hx('12082e 1e1450 302474 4a3c98 6a62b8')
def xsec(t,pv,push=0.,wr=0.):
    im=CBG.copy();im[:]=(im*.6).astype(np.uint8);R0=RC*(1-.07*wr);dx,dy=X-CX0,Y-CY0;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);R=R0*(1+.025*np.sin(a*3+1)+.012*np.sin(a*7));e=r/R;IN=e<1
    k=(np.hypot(dx-8,dy-12)/R<1)&~IN;im[k]=(im[k]*.4).astype(np.uint8);sw=a+wr*1.5*(1-e)+.25*_n5;v=.52+.10*np.sin(r*.42+2.4*np.sin(sw*4)+_n5)+.05*np.sin(sw*26)+.05*_n1-.16*(dx+dy)/R0*.6;im[IN]=ramp(np.clip(v,0,.99),LIGP,.8)[IN]
    k=IN&(e>.93);im[k]=ramp(np.clip(.72-.22*(dx+dy)/R0+.05*_n1,0,.99),LIGP,.8)[k];k=np.abs(e-.93)<.007;im[k]=(92,26,48);k=np.abs(e-1)<.013;im[k]=(20,5,14)
    rot=wr*.35
    for i,(x,y,rx,ry,th) in enumerate(VSL):
        x,y=x*math.cos(rot)-y*math.sin(rot),x*math.sin(rot)+y*math.cos(rot);th=th+rot;q=1-.93*pv;ryy=max(1.6,ry*q);rxx=rx*(1+.16*pv);xx,yy=dx-x,dy-y;U=xx*math.cos(th)+yy*math.sin(th);V=-xx*math.sin(th)+yy*math.cos(th)+3*np.sin(U/14+t*2)*pv;d=np.sqrt((U/rxx)**2+(V/ryy)**2);wl=np.sqrt((U/(rxx+5))**2+(V/(ryy+5))**2);k=wl<1;im[k]=ramp(np.clip(.62-.012*(xx+yy)+.06*_n1,0,.99),WALV,.8)[k];im[np.abs(wl-1)<.03]=(16,8,30);k=d<1;im[k]=ramp(np.clip(.42+.012*(xx+yy)+.05*_n5,0,.99),BLV,.8)[k];im[(d>1)&(d<1.07)]=(14,8,40)
        for j in range(7):                                        # cells inside, squeezed out as it flattens
            p,b,f,g=RN[(j*3+i*9)%90];
            if j/7.<pv*1.15:continue
            an=p*6.28+t*.7;rr=.25+.5*b;_b(im,CX0+x+math.cos(th)*rxx*rr*math.cos(an)-math.sin(th)*ryy*rr*math.sin(an),CY0+y+math.sin(th)*rxx*rr*math.cos(an)+math.cos(th)*ryy*rr*math.sin(an),4.6,hx('2a1048 48206c 6c3c94 9a68bc d0a8e4'),(14,4,30))
    pl=max(0,math.sin(t*7.5))**2*(1+1.4*push)
    for i,(x,y,r0) in enumerate(ASL):
        x,y=x*math.cos(rot)-y*math.sin(rot),x*math.sin(rot)+y*math.cos(rot);xx,yy=dx-x,dy-y;d=np.hypot(xx,yy);ro=r0+2*pl;ri=ro*.52+1.5*pl;an=np.arctan2(yy,xx);riw=ri*(1+.07*np.sin(an*9));k=d<ro;im[k]=ramp(np.clip(.60-.016*(xx+yy)+.12*np.sin(d*1.9)+.05*_n1,0,.99),WALA,.8)[k];im[np.abs(d-ro)<1.2]=(40,4,14);k=d<riw+1.6;im[k]=(255,226,200);k=d<riw;im[k]=ramp(np.clip(.38+.02*(xx+yy)+.4*pl,0,.99),BLA,.8)[k]
        for j in range(5):
            p,b,f,g=RN[(j*5+i*7+2)%90];u=(t*(1.5+.5*b)+p)%1;q=u*u;ang=b*6.28+i;D=ri*(.15+.55*u);_b(im,CX0+x+math.cos(ang)*D,CY0+y+math.sin(ang)*D,1.6+(3.6*q if push else 1.6),HBp,(50,4,10))
    if pv>.02 and wr>0:
        for i in range(6):
            an=i*math.pi/3+.5;q=R0+22-7*abs(math.sin(t*6));x,y=CX0+q*math.cos(an),CY0+q*math.sin(an);d=-np.array([math.cos(an),math.sin(an)]);n=np.array([-d[1],d[0]]);P=np.array([(x,y)+d*13,(x,y)+n*8,(x,y)-n*8]).round().astype(np.int32);cv2.fillPoly(im,[P],(255,214,90));cv2.polylines(im,[P],True,(30,14,10),2)
    return im
# ---------------------------------------------------------------- instruments and cards
def gauge(v,t,y=24):
    w=supply(t);col=(255,92,84) if w<.3 else (255,186,70) if w<.72 else (70,230,170);x,W_,h=12,246,40;v[y+3:y+h+3,x+3:x+W_+3]=(6,6,10);v[y-1:y+h+1,x-1:x+W_+1]=(8,8,14);v[y:y+h,x:x+W_]=(26,16,36);v[y:y+2,x:x+W_]=col;txt(v,(x+8,y+7),'BLOOD SUPPLY',SK,(206,180,220));n=w*16
    for i in range(16):
        on=i<n-.02 and not(w<.3 and i>=n-1 and int(t*8)%2);c_=col if on else (56,42,66);v[y+18:y+33,x+8+i*14:x+20+i*14]=c_
        if on:v[y+18:y+20,x+8+i*14:x+20+i*14]=tuple(min(255,q+50) for q in c_)
    if w<=.02 and int(t*6)%2:v[y+18:y+33,x+8:x+20]=(200,30,50)
def turns(v,t,n,q):
    x,y,w,h=VW-92,26,80,56;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(26,16,36);v[y:y+2,x:x+w]=(255,214,90);txt(v,(x+w//2,y+10),'TURNS',SK,(206,180,220),'ma');txt(v,(x+w//2,y+36),str(n),VT(48),(255,240,200) if q>.12 else (255,214,90),'mm')
def spinarrow(im,x,y,rx_,ry_,q,n=1):
    if q<=.08:return
    P=np.array([(x+n*rx_*math.cos(math.radians(a)),y-ry_*math.sin(math.radians(a))) for a in np.linspace(200,200-325*q,34)]).round().astype(np.int32);cv2.polylines(im,[P],False,(30,14,10),8);cv2.polylines(im,[P],False,(255,214,90),4);d=(P[-1]-P[-5]).astype(float);d/=np.linalg.norm(d)+1e-6;nn=np.array([-d[1],d[0]]);T=np.array([P[-1]+d*13,P[-1]+nn*10,P[-1]-nn*10]).round().astype(np.int32);cv2.fillPoly(im,[T],(255,214,90));cv2.polylines(im,[T],True,(30,14,10),2)
def redge(v,t):return edge(v,(224,30,50)) if int(t*5)%2==0 else v
# graph paper: how the pain arrives
_g=.80+.03*noise(H,W,1.6,2)+.03*noise(H,W,24,6);PAP=ramp(np.clip(_g,0,.99),hx('b8a47c d8c8a0 ece0c0 f8f0d8 fffaec'),.7);_k=((X%14)<1)|((Y%14)<1);PAP[_k]=(PAP[_k]*np.array([.80,.90,.96])).astype(np.uint8);PAP[:,20:22]=(226,120,110)
def graph(t):
    im=PAP.copy();a=c['but'];b=c['this1'];s=c['slap'];x0,y0,x1,y1=52,350,264,142;q=ss(t,a-.05,a+.2)
    for p,e in(((x0,y0),(x0,y1)),((x0,y0),(x1,y0))):z=(int(lp(p[0],e[0],q)),int(lp(p[1],e[1],q)));cv2.line(im,p,z,(40,34,60),5)
    if q>.9:
        cv2.fillPoly(im,[np.array([(x0-9,y1+4),(x0+9,y1+4),(x0,y1-12)])],(40,34,60));cv2.fillPoly(im,[np.array([(x1-4,y0-9),(x1-4,y0+9),(x1+12,y0)])],(40,34,60));txt(im,(x0+14,y1-6),'PAIN',VT(32),(40,34,60),'lm');txt(im,(x1+8,y0-20),'HOURS',VT(32),(40,34,60),'rm')
    u=ss(t,a+.15,b-.10);n=np.linspace(0,u,60);xs=x0+6+186*n;ys=y0-8-150*(np.clip(n,0,1)**2.1);P=np.stack([xs,ys],1).round().astype(np.int32)
    if u>.02:cv2.polylines(im,[P],False,(16,40,80),9);cv2.polylines(im,[P],False,CB,5);cv2.polylines(im,[P-[0,2]],False,(180,224,255),1);cv2.circle(im,tuple(int(z) for z in P[-1]),6 if t<b else 4,(16,40,80),-1);cv2.circle(im,tuple(int(z) for z in P[-1]),4,(230,246,255),-1)
    if u>.75:txt(im,(226,250),'APPENDIX',VT(32),(20,70,130),'mm') if 0 else None
    w=cl((t-s+.05)/.07)
    if t>b+.1:h=lp(y0-6,y1+22,w);x=96;P=np.array([(x0+4,y0-6),(x-3,y0-6),(x,h),(min(x+3+170*cl((t-s)/.5),x1-8),h+3*math.sin(t*20))]).round().astype(np.int32);P=P if w>.05 else P[:2];cv2.polylines(im,[P],False,(80,6,20),11);cv2.polylines(im,[P],False,(232,40,56),7);cv2.polylines(im,[P-[1,2]],False,(255,150,140),1)
    if w>=1 and t<s+.28:
        for i in range(12):an=i*math.pi/6;r=18+190*(t-s);cv2.line(im,(int(96+r*math.cos(an)),int(164+r*math.sin(an))),(int(96+(r+16)*math.cos(an)),int(164+(r+16)*math.sin(an))),(232,40,56),3)
    return im
# test, scan, phone, keyhole
ST_=SP_['stick'].copy();_w=SP_['win'];ST_[...,:3][(ST_[...,1].astype(int)-ST_[...,0]>40)&(ST_[...,3]>0)]=(ST_[...,:3][(ST_[...,1].astype(int)-ST_[...,0]>40)&(ST_[...,3]>0)]*np.array([1.9,.62,1.05])).clip(0,255).astype(np.uint8)
def test(t):
    a=c['preg'];q=t-a;im=PR['corr'].copy();x,y=150,lp(-60,300,ss(q,0,.26))-9*abs(math.sin(max(0,q-.26)*13))*math.exp(-max(0,q-.26)*7)
    cv2.ellipse(im,(150,330),(132,52),0,0,360,(20,34,32),-1);cv2.ellipse(im,(150,326),(130,50),0,0,360,(150,166,178),-1);cv2.ellipse(im,(150,324),(126,46),0,0,360,(214,226,232),-1);cv2.ellipse(im,(150,326),(112,38),0,0,360,(178,194,204),-1);k=(((X-158)/112)**2+((Y-338)/10)**2<1)&(RIM<.6)&(q>.1);im[k]=(im[k]*.6).astype(np.uint8)
    s=ST_.copy();u=ss(q,.35,1.3);w=int(lp(_w[0]+1,_w[1],u));s[_w[2]+1:_w[3],_w[0]+1:w,:3]=(222,206,224);s[_w[2]+1:_w[3],max(_w[0]+1,w-3):w,:3]=(196,150,200);spr(im,s,x,y,.74,-7);return im
SCB=(PR['corr']*.42).astype(np.uint8);SCB=cv2.GaussianBlur(SCB,(0,0),5)
def scan(t,flowon=True):
    im=PR['scan'][int(t*9)%6].copy();a=-.80+1.6*((t*.62)%1);d=np.arctan2(X-150,Y-64);k=(d>a-.09)&(d<a)&(im.sum(-1)>34);im[k]=np.clip(im[k].astype(int)+np.array([40,46,10]),0,255)
    if flowon:
        n=_n5
        for i in range(9):
            q=(i/9+t*.36)%1;y=lp(108,214,q);x=150+9*math.sin(q*13.2+(i%2)*math.pi);r=1 if math.sin(t*7.5+i*.6)>-.4 else .6;s=(slice(int(y)-10,int(y)+11),slice(int(x)-9,int(x)+10));dd=((X[s]-x)/(5.6*r))**2+((Y[s]-y)/(7.6*r))**2+.3*n[s];R=im[s];R[dd<1]=(240,70,40) if i%2 else (50,110,250);R[dd<.35]=(255,206,110) if i%2 else (160,220,255)
        P=[(110,96),(190,96),(204,226),(96,226)]
        for p,e in zip(P,P[1:]+P[:1]):cv2.line(im,p,e,(236,226,110),1)
        for i in range(16):im[330+i*4:334+i*4,268:276]=(255,40+i*24,30) if i<8 else (30,(i-8)*24,255)
    o=np.zeros_like(im);o[:]=(4,6,10);z=cv2.warpAffine(im,np.float32([[.80,0,30],[0,.80,34]]),(W,H),flags=0,borderValue=(4,6,10));return z
def monitor(v,t,y0=96,y1=346):
    o=cv2.resize(SCB,(VW,VH),interpolation=0);x0,x1=14,VW-14;ol=(12,14,20);cv2.rectangle(o,(x0-8,y0-8),(x1+8,y1+20),ol,-1);cv2.rectangle(o,(x0-6,y0-6),(x1+6,y1+18),(222,216,200),-1);cv2.rectangle(o,(x0-6,y0-6),(x1+6,y0-4),(255,252,240),-1);cv2.rectangle(o,(x0-2,y0-2),(x1+2,y1+2),ol,-1);o[y0:y1,x0:x1]=v[y0:y1,x0:x1];txt(o,(x0+6,y0+6),'ULTRASOUND',SK,(230,220,170));cv2.circle(o,(x1-8,y1+10),3,(60,230,150) if int(t*3)%2 else (20,90,60),-1)
    for i in range(5):cv2.rectangle(o,(x0+6+i*18,y1+7),(x0+18+i*18,y1+13),(150,146,134),-1)
    cv2.rectangle(o,(108,y1+22),(162,VH),ol,-1);cv2.rectangle(o,(111,y1+22),(159,VH),(176,170,156),-1);cv2.rectangle(o,(111,y1+22),(117,VH),(226,220,206),-1);return o
def phone(t):
    q=t-c['call'];im=PR['corr'].copy();k=(((X-160)/110)**2+((Y-430)/16)**2<1)&(RIM<.6);im[k]=(im[k]*.5).astype(np.uint8);b,h=PR['phone'];up=ss(q,.10,.34);j=0 if up>0 else 3*math.sin(t*80)
    x,y=150+34*up,lp(286,196,up)
    P=ax_path([(82,384),(30,470),(8,300),(x-62,y+24)],1.);s=np.arange(len(P));w=5*np.sin(s*.75);tp_=np.stack([P[:,0]+w,P[:,1]+.6*w],1).round().astype(np.int32);cv2.polylines(im,[tp_],False,(60,8,16),5);cv2.polylines(im,[tp_],False,(214,54,54),2)
    spr(im,b,150,356,1.22);spr(im,h,x+j,y,1.10,14*up+j)
    if q>.34:
        for i in range(3):r=16+((t*1.9+i/3)%1)*44;cv2.ellipse(im,(int(x+66),int(y+32)),(int(r),int(r)),0,-20,70,(190,40,48),3)
    return im
def rod(B,A,E,r,open_=.3,wid=1.):
    """a long steel grasper with two jaws at E"""
    A,E=np.array(A,float),np.array(E,float);d=(E-A)/np.linalg.norm(E-A);J=E-d*26;n=int(np.linalg.norm(J-A)*1.6);s=np.linspace(0,1,n)[:,None];tube(B,A+(J-A)*s,np.full(n,r),PN['stl'],lambda v,p,u:(v+.06*(np.abs(u)[None]<.12),p));nn=np.array([-d[1],d[0],0])
    for sg in(1,-1):
        u=np.linspace(0,1,44)[:,None];P=J+d*30*u+nn*sg*(r*.35+9*open_*np.sin(u*2.0));tube(B,P,np.linspace(r*.62,r*.34,44),PN['stl'],lambda v,p,q:(v+.12*(np.sin(u*60)>.3),p))
    tube(B,J+d*np.linspace(-5,3,14)[:,None],np.full(14,r*1.15),PN['brs'])
def keyhole(t):
    """down the camera: two graspers turn it back, the colour comes later"""
    im=CBG.copy();im=np.clip(im*1.5+np.array([26,6,10]),0,255).astype(np.uint8);gl(im,130,190,190,(214,120,120),.5);motes(im,t,14,(255,206,206));q=ss(t,c['key']+.02,c['key']+.65);p=phi(t);E,C_=stage(im,t,152,30,212,1.10,z=(.40,.92));a=p/2.;hold=ss(t,c['turn']-.3,c['turn'])*(1-ss(t,c['leave']+.35,c['leave']+.7))
    x1=lp(-10,C_[0]-46+13*math.sin(a),q);y1=lp(430,C_[1]+10+8*math.cos(a),q);x2=lp(330,C_[0]+48-13*math.sin(a),q);y2=lp(400,C_[1]-24-8*math.cos(a),q);o=ss(t,c['leave']+.25,c['leave']+1.0);x1-=70*o;y1+=80*o;x2+=70*o;y2+=70*o
    B=Buf();rod(B,(x1-110,y1+150,60),(x1,y1,60),6,.9-.75*hold);rod(B,(x2+120,y2+130,60),(x2,y2,60),6,.9-.75*hold);B.draw(im);u=ss(t,c['turn']-.05,c['leave']-.1)
    if c['turn']-.05<t<c['leave']:spinarrow(im,152,164,46,14,max(.15,u),-1)
    return im,C_
def scope(v,t,r):
    """round picture on a black screen"""
    d=np.hypot(np.arange(VW)[None]-135,np.arange(VH)[:,None]-214);b=BM[:VH,:VW];k=(d>r-10)&(d<=r)&(b<(d-r+10)/10);v[k]=(v[k]*.35).astype(np.uint8);v[d>r]=(8,6,10);k=(d>r)&(d<r+2);v[k]=(70,60,74);P=np.array([(135-6,214-r-3),(135+6,214-r-3),(135,214-r+7)]).round().astype(np.int32)
    if r>90:cv2.fillPoly(v,[P],(8,6,10))
    return v
def lampshot(t,x=150,yE=150,k=1.5,p=0.,a=0.,on=1.):
    A=np.float32([[1.9,0,-215],[0,1.9,-150]]);im=LBG.copy();dust(im,t);return im,pend(im,t,x,-14,yE,k,p,a,on,108)
_A=np.float32([[1.75,0,-150],[0,1.75,-140]]);LBG=cv2.warpAffine(KIT,_A,(W,H),flags=1,borderMode=cv2.BORDER_REFLECT);LBG=cv2.GaussianBlur(LBG,(0,0),2.6);LBG=(np.floor((LBG*.80+BB[...,None]*14)/12)*12).clip(0,255).astype(np.uint8)
CUTS=['pain','threw','what','ov','like','vess','cyst','morn','veins','drain','soon','app','but','preg','us','flow','only','call','key','cord','fin']
def frame(t):
    t=float(t)
    if t>=LOOP:return cuts(view(hook(0.),150,318,1.24)[0],t,C,[LOOP])
    if t<c['pain']:
        im=hook(t);v,p=view(im,*add2(kf(t,(0,(150,318,1.24)),(.5,(152,312,1.20)),(c['pain'],(150,300,1.15))),(*shake(t-.22,8),0)));LB(v,t,.06,c['pain']-.03,'SHE WAS','BUTTERING TOAST',None,GOLD,248)
    elif t<c['threw']:
        a=c['pain'];q=t-a;i=3+6*ss(q,.12,.50);im,h=cnt(t,i,a=.10*math.sin(q*4));r=(q*2.0)%1
        if q>.3:gl(im,*h,44+8*math.sin(t*9),(255,60,50),.8);cv2.circle(im,(int(h[0]),int(h[1])),int(14+38*r),(255,90,80),2)
        dx,dy=shake(q-.30,9);v,p=view(im,*add2(kf(t,(a,(150,240,1.12)),(a+.3,(146,262,1.16)),(c['threw'],(140,330,1.42))),(dx,dy,0)));v=redge(v,t) if q>.3 else v;LB(v,t,a+.04,c['threw']-.03,'THEN A PAIN','HIT SO HARD',None,RED,24)
    elif t<c['what']:
        a=c['threw'];im=sink(t);v,p=view(im,*kf(t,(a,(160,290,1.16)),(c['what'],(172,300,1.26))));LB(v,t,a+.03,c['what']-.03,'SHE THREW UP','',None,RED,24)
    elif t<c['ov']:
        a=c['what'];b=c['inn']
        if t<b:im=face(t,.95,1.,(-.10,-.55),dy=6,pale=.5);v,p=view(im,*kf(t,(a,(150,206,1.14)),(b,(150,206,1.34))))
        else:
            im,h=cnt(t,9);q=(t-b)/(c['ov']-b);gl(im,*h,30+90*q,(150,60,120),.9);cv2.circle(im,(int(h[0]),int(h[1])),int(12+46*((t*2)%1)),(255,120,110),2);v,p=view(im,*kf(t,(b,(140,300,1.2)),(c['ov'],(h[0],h[1],3.2))))
        LB(v,t,a+.04,c['ov']-.05,'WHAT JUST','HAPPENED IN THERE?',None,GOLD,24)
    elif t<c['like']:
        a=c['ov'];im,E=pelvis(t,.10*math.sin((t-a)*3.2));v,p=view(im,*kf(t,(a,(150,256,1.12)),(a+.4,(140,250,1.22)),(c['like'],(104,226,1.95))));LB(v,t,a+.05,c['like']-.03,'AN OVARY','HANGS ON A STALK',p(E[0],E[1]-26),GRN)
    elif t<c['vess']:
        a=c['like'];im,_=lampshot(t,a=.09*math.sin((t-a)*3.0+.5));v,p=view(im,*kf(t,(a,(150,226,1.36)),(c['vess'],(150,240,1.14))));LB(v,t,a+.04,c['vess']-.03,'LIKE A LAMP','ON A CORD',None,GOLD)
    elif t<c['cyst']:
        a=c['vess'];im=CBG.copy();motes(im,t);stage(im,t,150,-14,300,1.9,0,(0,0,0,0,0),.02*math.sin(t*2),w0=20);v,p=view(im,*kf(t,(a,(150,110,1.22)),(c['cyst'],(150,196,1.52))));LB(v,t,a+.05,c['cyst']-.04,'ITS BLOOD VESSELS','RUN INSIDE IT',p(150,lp(150,190,ss(t,a,c['cyst']))),RED)
    elif t<c['morn']:
        a=c['cyst'];h=c['heavy'];q=t-h;gr=ss(t,a+.05,a+.75);sag=20*ss(q,-.05,.12)*(1-.35*math.sin(max(0,q)*13)*math.exp(-max(0,q)*4))
        im=CBG.copy();motes(im,t);E,C_=stage(im,t,150,-14,166+sag,1.42,0,(0,0,0,0,0),.05*math.sin(t*2.4),cyst=max(.25,gr)*(1+.04*math.sin(max(0,t-a-.75)*15)*math.exp(-max(0,t-a-.75)*6)));v,p=view(im,*kf(t,(a,(160,236,1.46)),(h,(156,232,1.24)),(c['morn'],(150,236,1.15))));LB(v,t,a+.05,h-.03,'HERS HAS A CYST','',p(C_[0]+4,C_[1]+20),GOLD);LB(v,t,h,c['morn']-.04,"SO IT'S HEAVY",'',None,RED)
    elif t<c['veins']:
        a=c['morn'];o=c['once'];w=c['twice'];im=CBG.copy();motes(im,t);q=t-a
        sw=.12*math.sin(q*3.4)*(t<c['sw']+.3)+(.46*math.sin(cl((t-c['sw']+.10)/.62)*math.pi*1.5)*(c['sw']-.10<t<c['sw']+.52)) if t<o-.1 else .22*math.exp(-(t-o+.1)*1.6)*math.sin((t-o+.1)*6-1.5)*1.0
        E,C_=stage(im,t,150,-20,196,1.42,None,(0,0,0,.12*ss(t,w,w+.4),0),sw)
        for b in(o,w):
            u=ss(t,b-.12,b+.34)
            if 0<u<.999:
                spinarrow(im,E[0],E[1]-26,48,15,max(.12,u))
                for i in range(7):y=int(C_[1]-50+i*17);x=int(C_[0]+(-1)**i*(64+10*math.sin(i*3+t*20)));cv2.line(im,(x-14,y),(x+14,y+(2 if i%2 else -2)),(220,190,240),1)
        v,p=view(im,*kf(t,(a,(150,236,1.12)),(o-.1,(150,240,1.13)),(w,(150,214,1.24)),(c['veins'],(150,150,1.72))));n=(t>o+.2)+(t>w+.2)
        if t>o-.1:turns(v,t,n,t-(w+.2 if n==2 else o+.2 if n else 0))
        LB(v,t,a+.05,o-.05,'THIS MORNING','IT SWUNG ROUND',None,GOLD);LB(v,t,o,w-.04,'ONCE','',None,RED);LB(v,t,w,c['veins']-.03,'TWICE','',None,RED)
    elif t<c['drain']:
        a=c['veins'];b=c['art'];pv=st(t)[0];im=xsec(t,pv,ss(t,b,b+.2),.25+.75*ss(t,a+.1,c['close']+.4));dx,dy=shake(t-c['close']-.3,4);v,p=view(im,*add2(kf(t,(a,(150,236,1.60)),(c['close'],(150,240,1.24)),(b,(150,244,1.14)),(c['drain'],(164,220,1.36))),(dx,dy,0)));gauge(v,t)
        LB(v,t,a+.05,b-.03,'THE SOFT VEINS','CLOSE FIRST',p(CX0+44,CY0+46),CB);LB(v,t,b,c['drain']-.03,'ARTERIES KEEP','PUSHING BLOOD IN',None,RED)
    elif t<c['soon']:
        a=c['drain'];s=c['swell'];d=c['dark'];im=CBG.copy();motes(im,t);th=.035*max(0,math.sin(t*7.5))**2*(t<d);E,C_=stage(im,t,150,-20,186,1.42*(1+th));v,p=view(im,*kf(t,(a,(150,150,1.56)),(s,(150,190,1.30)),(d,(150,244,1.14)),(c['soon'],(150,250,1.14))));gauge(v,t)
        if t<s:
            x,y=p(150,150);q=8*math.sin(t*9)
            for sg in(-1,1):xx=x+sg*52;[cv2.line(v,(xx-9*f,y-28),(xx+9*f,y-10),cc,w) for cc,w in(((20,10,30),8),((120,170,255),4)) for f in(1,-1)]
        LB(v,t,a+.04,s-.03,'NOTHING','DRAINS OUT',None,CB);LB(v,t,s,d-.03,'IT SWELLS','',None,GOLD);LB(v,t,d,c['soon']-.04,'AND TURNS DARK','',None,RED)
        if t>d:v=redge(v,t)
    elif t<c['app']:
        a=c['soon'];im=CBG.copy();motes(im,t);stage(im,t,150,-20,250,1.8,s=(1,*st(t)[1:]));v,p=view(im,*kf(t,(a,(150,170,1.24)),(c['app'],(150,142,1.50))));gauge(v,t);v=redge(v,t);LB(v,t,a+.05,c['app']-.04,'SOON, NOTHING','GETS IN EITHER',None,RED)
    elif t<c['but']:
        a=c['app'];im=BG.copy();motes(im,t);put(im,(CA['im']*.0).astype(np.uint8),CA['m'],152,352,1.05,0,.5);put(im,CA['im'],CA['m'],142,344,1.05);B=Buf();n=np.linspace(0,1,110);P=np.array(bez([(186,232),(210,250),(196,300),(238,318)],110));P=np.stack([P[:,0]+1.5*np.sin(n*6-t*3),P[:,1],0*n],1);tube(B,P,7.5+1.5*n-4*np.clip((n-.94)/.06,0,1)**2+.4*math.sin(t*6),PN['cong'],lambda v,q,u:(v+.05*np.sin(n*50)[:,None]*np.cos(u*3)+.05,q));gl(im,214,288,54,(255,110,70),.55*(.7+.3*math.sin(t*8)));B.draw(im);r=((t-a)*1.5)%1;cv2.circle(im,(214,284),int(40+30*r),(255,214,90),2);v,p=view(im,*kf(t,(a,(150,262,1.12)),(c['but'],(166,268,1.24))));LB(v,t,a+.05,c['could']-.03,'COULD IT BE','HER APPENDIX?',None,GOLD);LB(v,t,c['could'],c['but']-.04,'IT COULD','',None,GOLD)
    elif t<c['preg']:
        a=c['but'];b=c['this1'];s=c['slap'];im=graph(t);dx,dy=shake(t-s,13);v,p=view(im,*add2(kf(t,(a,(156,262,1.11)),(b,(158,260,1.12)),(s,(154,256,1.16)),(c['preg'],(154,258,1.12))),(dx,dy,0)))
        if t<s:LB(v,t,a+.05,b-.03,'THAT PAIN USUALLY','CREEPS UP',None,CB)
        LB(v,t,b,c['preg']-.02,'THIS ONE HIT','LIKE A SLAP',None,RED,17);flash(v,t-s) if t>=s else 0
        if t>b+.12:z=card(v,t-b-.12,'IT MUST BE','HER APPENDIX',354);cross(v,t-s-.06,*z)
    elif t<c['us']:
        a=c['preg'];im=test(t);v,p=view(im,*kf(t,(a,(150,290,1.12)),(c['us'],(152,300,1.26))));LB(v,t,a+.12,c['us']-.03,'FIRST, A','PREGNANCY TEST',None,GRN,40)
    elif t<c['flow']:
        a=c['us'];b=c['still'];f=c['fine'];im=scan(t,t>b-.35);z,p=view(im,*kf(t,(a,(150,222,1.12)),(b,(150,220,1.14)),(f,(150,196,1.34)),(c['flow'],(150,194,1.38))));v=monitor(z,t);LB(v,t,a+.05,b-.10,'THEN AN','ULTRASOUND',None,GRN);LB(v,t,b-.02,f-.03,'BLOOD IS','STILL FLOWING',None,GOLD)
        if t>f:
            q=card(v,t-f,'FLOW IS NORMAL','SO SHE\'S FINE',352);cross(v,t-c['clear'],*q)
    elif t<c['only']:
        a=c['flow'];im=CBG.copy();motes(im,t);E,C_=stage(im,t,150,-20,206,1.42,2*PI2,(.45,.30,.55,.62,0));g=t*1.;v,p=view(im,*kf(t,(a,(150,240,1.14)),(c['only'],(150,170,1.50))));LB(v,t,a+.05,c['only']-.04,'A TWISTED OVARY','CAN STILL FLOW',p(150,96),RED)
    elif t<c['call']:
        a=c['only'];im,_=keyhole(t);v,p=view(im,*kf(t,(a,(150,236,1.5)),(c['call'],(152,238,1.2))));v=scope(v,t,lp(4,128,ss(t,a+.05,a+.65)));LB(v,t,a+.05,c['call']-.04,'YOU ONLY KNOW','BY LOOKING',None,GOLD)
    elif t<c['key']:
        a=c['call'];im=phone(t);v,p=view(im,*add2(kf(t,(a,(150,300,1.30)),(a+.35,(156,280,1.14)),(c['key'],(160,276,1.18))),(*shake(t-a-.1,4),0)));LB(v,t,a+.04,c['key']-.03,'CALL THE SURGEON','NOW',None,RED)
    elif t<c['cord']:
        a=c['key'];b=c['turn'];l=c['leave'];e=c['even'];r=c['rec'];im,_=keyhole(t);v,p=view(im,*kf(t,(a,(152,236,1.12)),(b,(152,226,1.16)),(l,(152,232,1.14)),(e,(154,262,1.26)),(c['cord'],(152,250,1.16))));v=scope(v,t,130);gauge(v,t,22) if t>b-.1 else None
        LB(v,t,a+.05,b-.10,'THROUGH A KEYHOLE','',None,GRN);LB(v,t,b-.05,l-.03,'THEY TURN IT BACK','',None,GRN);LB(v,t,l,e-.03,'AND LEAVE IT IN','',None,GRN);LB(v,t,e,r-.03,'EVEN IF IT','LOOKS BLACK',None,RED);LB(v,t,r,c['cord']-.04,'IT OFTEN','RECOVERS',None,GRN)
    elif t<c['fin']:
        a=c['cord'];q=t-a;im,_=lampshot(t,p=PI2*.35*math.exp(-q*3)*math.cos(q*7),a=.07*math.exp(-q*1.2)*math.sin(q*4+1));v,p=view(im,*kf(t,(a,(150,226,1.14)),(c['fin'],(150,232,1.24))));LB(v,t,a+.05,c['fin']-.04,'THE CORD HANGS','STRAIGHT AGAIN',None,GOLD)
    else:
        a=c['fin'];im=KIT.copy();dust(im,t);pend(im,t,212,6,54,.62,0,.02*math.sin(t*2));woman(im,10,118,296,.84,t);q=t-a;tabletop(im,t,9.)
        s=PR['knife'];spr(im,s,196,430,.72,-16+3*math.sin(t*9));v,p=view(im,*kf(t,(a,(136,262,1.12)),(a+.9,(150,304,1.18)),(LOOP,(150,318,1.24))));LB(v,t,a+.05,LOOP-.03,'SHE CAN FINISH','HER TOAST',None,GRN,248)
    return cuts(v,t,C,CUTS)
if __name__=='__main__':main('lampcord',frame,DUR,sys.argv)
