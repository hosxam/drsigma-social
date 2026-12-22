import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/pluggedpipes')
from parts import *
import parts
C,DUR=cues('pluggedpipes',dict(inh=('the inhaler',0,-.06),helps=('helps the',0,0),why=('why wont',0,-.10),go=('go down',0,-.10),older=('the older',1,-.10),ring=('a ring',0,-.04),sq=('squeezing',0,-.02),tells=('the inhaler',1,-.08),let=('let go',0,-.02),opens=('the pipe',0,-.04),now=('now the',0,-.10),four=('hes four',0,-.04),began=('it began',0,-.08),crept=('and the virus',0,-.08),killed=('it killed',0,-.10),walls=('the walls',0,-.10),dead=('dead cells',0,-.08),piled=('piled up',0,0),so=('so the',0,-.10),same=('same sound',0,-.12),diff=('different',0,-.04),relax=('you can',0,-.02),stays=('the plug',0,-.06),ster=('steroids',0,-.12),anti=('antibiotics',0,-.10),needs=('what he',0,-.10),clear=('while the',0,-.08),feeds=('small feeds',0,-.12),oxy=('and oxygen',0,-.08),under=('if his',0,-.06),pause=('pauses',0,-.02),tired=('too tired',0,-.08),hosp=('he goes',0,-.10),this=('this is',0,-.10),put=('put the',0,-.10),bag=('bag',0,-.10),baby=('the baby',2,-.10),milk=('milk',0,-.05),airc=('air',1,-.06),time=('time',0,-.08)),tail=1.05)
c=C;LOOP=DUR-.42;BAG=parts._l('bag')
def k1(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
def pick(L,u):return L[int(round(cl(u)*(len(L)-1)))]
# ------------------------------------------------ hook
HK=[(-9,1.),(c['inh'],1.),(c['helps']+.35,.62),(c['helps']+.95,.0),(99,0)]
P1=.30;P2=c['inh']+.16;P3=c['why']+.42
def hook(t,cam):
    im=ROOM.copy();motes(im,t);w1=k1(t,HK);w2=1.;j=1.0
    boy(im,t,-24,-10,1,None,1+2.2*w1)
    k=ss(t,c['why']-.02,c['why']+.28);lx,ly=lp(114,136,k),lp(230,312,k)
    if t<c['why']:
        for a in(P1,P2):
            if 0<=t-a<.5:ly-=2*math.exp(-(t-a)*9)*math.sin((t-a)*50)
        mist=max(cl((t-P1)/.12)*(1-ss(t,P1+.3,P1+1.0)),cl((t-P2)/.12)*(1-ss(t,P2+.35,P2+1.0)));spacer(im,lx,ly,20,t,mist)
    baby(im,t,196,396,-8,.86,None,1.)
    if t>=c['why']:
        q=t-P3;mist=cl(q/.1)*(1-ss(q,.2,.9)) if q>0 else 0;spacer(im,lp(114,134,k),lp(230,318,k),lp(20,8,k),t,mist);puff(im,138,317,q,-.1,110,L=54,seed=4)
    if t<c['why']:
        for a,s in((P1,1),(P2,5)):puff(im,112,232,t-a,1.2,48,L=32,seed=s)
    sx,sy=(1.6*w1*math.sin(t*73),1.6*w1*math.cos(t*61)) if t<c['why'] else (1.0*math.sin(t*73),1.0*math.cos(t*61));dx,dy=shake(t-P1,4)
    v,p=view(im,cam[0]+sx+dx,cam[1]+sy+dy,cam[2])
    X1,Y1=p(182,74);wave(v,t,min(148,X1),max(26,Y1),108,46,w1,'BROTHER',jx=0 if w1<.3 else 2*math.sin(t*80))
    X2,Y2=p(24,330);wave(v,t+.0,max(12,X2-6),min(306,Y2+8) if t<c['why'] else 306,104,46,w2,'BABY',jx=2*math.sin(t*80+1))
    return v
HC=lambda t:keys(t,[(-1,(150,250,1.12)),(0,(150,250,1.13)),(P1,(148,248,1.18)),(c['inh']-.1,(150,252,1.12)),(c['inh']+.2,(140,232,1.24)),(c['why']-.05,(142,234,1.27)),(c['why']+.35,(166,290,1.24)),(c['go'],(168,294,1.36))])
# ------------------------------------------------ asthma pipe
SQ=[(0,.12),(c['ring'],.12),(c['sq']-.05,.25),(c['sq']+.75,1.),(c['let']-.02,1.),(c['opens']+.35,0),(99,0)]
def asthma(t):
    s=k1(t,SQ);j=.018*math.sin(t*26) if .5<s and t<c['let'] else 0;d=pick(PI['asth'],cl(s+j));im=TB.copy();paste(im,d);fl=lp(1.,.22,s**.8);air(im,d,t,s,0,fl)
    if t>c['tells']:drug(im,t,c['tells']+.12,s)
    if c['sq']-.05<t<c['let']:
        for sd in(-1,1):
            for yb in(66,22,-22):
                x,y,_=bandpt(yb,s,sd);o=6*abs(math.sin(t*9));p=np.array([(x+sd*(16+o),y-6),(x+sd*(16+o),y+6),(x+sd*(7+o),y)],np.int32);cv2.fillPoly(im,[p],(255,220,90));cv2.polylines(im,[p],True,(70,30,6),1)
    if s>.6 and t<c['let']:rings(im,150,CY0+30,t,3,1.7,56)
    return im,fl,s
# ------------------------------------------------ the baby's pipe
def bpipe(t,sw=1.,pl=1.,cl_=None,flow=.2,cells=True):
    im=TP.copy()
    if cl_ is not None:d=pick(PI['clear'],cl_);p=max(0,1-cl_*1.1);w=1-.85*cl_
    elif pl>0:d=pick(PI['plug'],pl);p=[.03,.08,.15,.25,.36,.50,.65,.82,1.][int(round(cl(pl)*8))];w=1
    else:d=pick(PI['swell'],sw);p=0;w=max(0,(sw*12-4)/8)
    y=1.0*math.sin(t*3);paste(im,d);air(im,d,t,0,w,flow,plug=p)
    if cells and p>.02:plugcells(im,t,p)
    return im,d,p
def mbaby(t,x=128,y=398,rot=-24,lid=None,br=1.,o=.45,sm=.3,wo=0.,hand=True,rate=6.4,still=False):
    im=ROOM.copy();motes(im,t);mom(im,t,196,172,2,o,wo,sm);baby(im,t,x,y,rot,.86,lid,br,rate,still)
    if hand:a,m=MH;put(im,a,m,244,446+1.4*math.sin(t*2.1),.92,14)
    return im

from parts import _l as _ld
_bo=_ld('/home/claude/px/vid/saltykiss/assets_local/org.pkl')['bot'];_bm=_bo['m']
def _bottle(lev):
    l,v=_bo['l'],_bo['v'];g=np.zeros((H,W,3),np.uint8);k=_bm&(l<18);g[k]=rp(v*.9+.12,'7a4a20 b47c3c e0b06c f8dca4 fff6dc',.7)[k];k=_bm&(l>=18)&(l<40);g[k]=rp(v+.06*np.sin(_bo['nx']*26),'5a1424 943044 cc5460 f08c84 fcd0c0',.7)[k];b=_bm&(l>=40);g[b]=rp(v*.8+.10,'2c4a6c 5880a4 8cb4d0 c0dcec eaf6fc ffffff',.7)[b]
    top=lp(330,436,1-lev);ml=b&(Y>top+.05*(X-200))&(l<146);g[ml]=rp(v*.62+.42,'b8a48c dccab0 f4ead8 fffaf0 ffffff',.7)[ml]
    for q in range(56,140,12):e=b&(np.abs(l-q)<.8)&(_bo['nx']>-.1)&(_bo['nx']<.45);g[e]=(40,120,150)
    o=(cv2.dilate(_bm.astype(np.uint8),np.ones((3,3)))>0)&~_bm;g[_bm&_bo['e']]=(16,20,44);g[o]=(16,18,40);return g,_bm|o
BOT=[_bottle(1-.09*i) for i in range(6)]
def bottle(im,x,y,i,rot=0.,sc=1.):
    """teat tip on x,y"""
    a,m=BOT[i];A=cv2.getRotationMatrix2D((151,293),rot,sc);A[0,2]+=x-151;A[1,2]+=y-293;a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=1);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=1)>0;sh(im,m,7,6,.6);im[m]=a[m]
def faceb(t,lid=None,br=1.,kind='face',dy=0,rate=6.4,x=150):
    im=ROOM2.copy();motes(im,t);l=lid if lid is not None else (3 if bl(t)==2 else 2 if bl(t) else 0) if kind=='face' else (1 if bl(t) else 0);baby(im,t,x,260+dy,0,1.,l,br,rate,False,kind);return im
ROOM2=rp(.42+.05*noise(H,W,2,8)*.6+.07*np.sin((X*.8+Y*.5)/30+2*noise(H,W,60,4))+.20*np.exp(-(((X-40)/140)**2+((Y-80)/160)**2)),'142448 203868 305490 4c7ab4 78a4d0 b0cce4 e2f0f8',.9)
for _x in range(-10,320,46):
    for _y in range(6,520,46):
        _k=np.hypot(X-_x-(23 if (_y//46)%2 else 0),Y-_y);ROOM2[_k<4.5]=(232,240,248)
def runny(im,t,t0):
    """a clear drip from the nostril, sniffed back"""
    q=((t-t0)*.75)%1.25;L=9*ss(q,.05,.75)*(1-ss(q,.95,1.12))
    for x,s in((143,1.),(157,.7)):
        l=L*s
        if l>1:
            cv2.line(im,(x,263),(x,int(263+l)),(120,160,190),4);cv2.line(im,(x,263),(x,int(263+l)),(206,232,244),2);cv2.circle(im,(x,int(263+l)),3,(110,150,184),-1);cv2.circle(im,(x,int(263+l)),2,(222,242,250),-1);im[int(263+l)-1,x-1]=(255,255,255)
    for x in(143,157):cv2.ellipse(im,(x,262),(4,2),0,0,360,(190,216,226),1)
def prongs(im,t,k,flow):
    """soft tube under the nose"""
    dy=int(lp(60,0,k));y=1.0*math.sin(t*6.4)*.8;q=[np.round(bez([(52,226+dy+y),(96,256+dy+y),(136,272+dy+y),(150,273+dy+y),(164,272+dy+y),(204,256+dy+y),(248,226+dy+y)],30)).astype(np.int32)]
    for th,cc in((8,(16,50,60)),(6,(120,200,196)),(2,(230,255,250))):cv2.polylines(im,q,False,cc,th)
    for x in(143,157):
        for th,cc in((6,(16,50,60)),(4,(150,220,214)),(1,(236,255,250))):cv2.line(im,(x,int(271+dy+y)),(x,int(264+dy+y)),cc,th)
    for x,s in((92,1),(208,-1)):
        b=cv2.boxPoints(((x,250+dy+y),(26,15),30*s)).astype(np.int32);cv2.fillPoly(im,[b],(244,226,196));cv2.polylines(im,[b],True,(120,84,64),1)
    if flow:
        P=q[0]
        for i in range(10):
            u=(t*.9+i/10)%1;j=int(u*(len(P)//2-1))
            for a in(P[j],P[-1-j]):cv2.circle(im,tuple(int(z) for z in a),1,(40,140,210),-1)
        for i in range(12):
            u=(t*1.6+i/12)%1;x=143+14*(i%2)+3*math.sin(i*3+t*5)*u;yy=262-15*u;im[int(yy),int(x)]=(210,246,255);im[int(yy),int(x)+1]=(160,216,246)
def _hospital():
    st=np.random.default_rng(3);im=rp(.30+.30*(Y/520)+.04*noise(H,W,30,2),'080c24 10183c 1a2658 2a3a78 465a9c',.9)
    for i in range(60):x,y=st.integers(0,W),st.integers(0,150);im[y,x]=(220,230,255)
    k=(Y>96)&(Y<452);im[k]=rp(.52+.04*noise(H,W,2,5)-.0004*(Y-96)+.03*(((Y//14)%2)-.5)-.0006*X,'1c2c40 34506a 527690 7ca0b4 acc8d2 dceaec',.9)[k];im[(Y>92)&(Y<=98)]=(230,240,244)
    for x in range(14,300,48):
        for y in(116,):
            q=(X>=x)&(X<x+32)&(Y>=y)&(Y<y+38);on=(x//48)%3!=1;im[q]=rp(.75-.012*(Y-y)+.05*noise(H,W,2,9),'b8803c e8b45c fcdc94 fff6d0' if on else '14243c 243c5c 3c5c80',.7)[q];e=(X>=x-2)&(X<x+34)&(Y>=y-2)&(Y<y+40)&~q;im[e]=(20,30,46);im[q&((X==x+16)|(Y==y+18))]=(20,30,46)
    k=(Y>166)&(Y<214)&(X>34)&(X<266);im[k]=(12,60,70);k2=(Y>168)&(Y<212)&(X>36)&(X<264);im[k2]=(20,120,124);im[k2&(Y<172)]=(80,200,190);k=(Y>=452);im[k]=rp(.40+.05*noise(H,W,2,7)-.001*(Y-452),'14182c 242a44 3a425e 586280 808aa4',.9)[k]
    im[(Y>216)&(Y<224)&(X>50)&(X<250)]=(236,244,246);im[(Y>=224)&(Y<228)&(X>50)&(X<250)]=(40,60,76);I=im.copy();txt(I,(150,190),'HOSPITAL',VT(48),(255,255,255),'mm');return I
HOS=_hospital();_in=rp(.80-.25*np.abs(X-150)/70-.0012*np.abs(Y-330)+.03*noise(H,W,2,4),'8a7a50 c8b070 f0dc9c fcf2cc fffdf0',.7)
def hospital(t,t0):
    im=HOS.copy();o=ss(t,t0+.12,t0+.75);k=(X>82)&(X<218)&(Y>228)&(Y<452);im[k]=_in[k]
    # corridor inside
    for j,w in enumerate((56,42,30)):y0=int(330-w*1.35);cv2.rectangle(im,(150-w,max(230,y0)),(150+w,452-j*18),[(214,190,130),(230,210,156),(246,232,190)][j],2)
    b=lp(0,62,o)
    for s in(-1,1):
        x0=150+s*b;kk=k&((X-x0)*s>0)&((X-x0)*s<70);g=rp(.55+.25*np.sin((X-s*b+Y*.7)/16)*.5+.02*noise(H,W,2,3),'2a5a74 4a8aa0 7cb8c4 b8e0e2 e8fafa',.8);kd=kk&(BT<.72);im[kd]=g[kd];im[k&(np.abs(X-x0-s*2)<2.2)]=(30,46,60);im[k&(np.abs(X-x0-s*12)<1.5)&(np.abs(Y-340)<26)]=(240,248,250)
    e=((np.abs(X-81)<2)|(np.abs(X-219)<2))&(Y>228)&(Y<452);im[e]=(24,36,50);q=(Y>=452)&(np.abs(X-150)<56+(Y-452)*.7*1.)&(BT<.45*o+.15);im[q]=np.clip(im[q]*.6+np.array([150,130,80]),0,255).astype(np.uint8);return im
def bagscene(t,t0,t1):
    """inhaler falls in at t1"""
    im=ROOM.copy();motes(im,t);a,m,f=BAG['im'],BAG['m'],BAG['front'];q=t-t1;dy=3*math.exp(-max(0,q)*10)*math.sin(q*50) if q>0 else 0;A=np.float32([[1,0,0],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=1);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=1)>0;f=cv2.warpAffine(f.astype(np.uint8),A,(W,H),flags=0,borderMode=1)>0
    sh(im,m,12,12,.5);im[m]=a[m];u=cl((t-t0)/(t1-t0));d=PR['inh'];hold=ss(u,0,.25);y=lp(-60,120,hold)+3*math.sin(t*6) if u<.45 else lp(120,232,((u-.45)/.55)**2)
    if 1:put(im,d['im'],d['m'],152,min(y,232)+20+dy+7*math.exp(-max(0,q)*9)*abs(math.sin(q*22))*(q>0)*-1,.95,lp(-14,26,ss(u,.4,1))+4*math.sin(t*5)*(u<.45));k=f&m;im[k]=a[k]
    return im,q
def icon(v,x,y,kind,q,t):
    """round chip with a drawn sign"""
    k=ss(q,0,.14)
    if k<=0:return
    r=max(3,int(27*k));x,y=int(x),int(y);cv2.circle(v,(x+3,y+4),r,(8,8,14),-1);cv2.circle(v,(x,y),r,(18,16,24),-1);cv2.circle(v,(x,y),r-2,(248,240,222),-1)
    if k<.9:return
    if kind==0:
        cv2.rectangle(v,(x-8,y-6),(x+8,y+17),(40,60,90),-1);cv2.rectangle(v,(x-6,y-4),(x+6,y+15),(214,232,242),-1);cv2.rectangle(v,(x-6,y+3),(x+6,y+15),(255,252,240),-1);cv2.line(v,(x-6,y+3),(x+6,y+3),(170,140,100),1);cv2.rectangle(v,(x-8,y-11),(x+8,y-6),(204,84,96),-1);cv2.rectangle(v,(x-3,y-18),(x+3,y-11),(224,170,104),-1)
    elif kind==1:
        for j in range(3):
            n=np.arange(-15,16);o=t*7+j;p=np.stack([x+n,y-9+j*9+3*np.sin(n*.28+o)],1).round().astype(np.int32);cv2.polylines(v,[p],False,(30,90,150),4);cv2.polylines(v,[p],False,(90,180,240),2)
    else:
        cv2.circle(v,(x,y),17,(40,40,60),2);a=t*2.4;cv2.line(v,(x,y),(int(x+13*math.sin(a)),int(y-13*math.cos(a))),(200,50,60),2);cv2.line(v,(x,y),(int(x+8*math.sin(a/6)),int(y-8*math.cos(a/6))),(30,30,46),3);cv2.circle(v,(x,y),2,(30,30,46),-1)
def redge(v,t,f=5):
    if int(t*f)%2==0:edge(v,(224,30,50))
def oxy(t):return k1(t,[(c['oxy'],88),(c['oxy']+.9,88),(c['under']+.75,88),(c['under']+1.5,94),(99,94)])
def chart(v,t,t0,on):
    """breathing trace; flat gap while he pauses"""
    y=int(lp(-60,26,ss(t,t0,t0+.15)));x,w,h=14,150,44
    if y<4:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,136,150);v[y:y+h,x:x+w]=(10,20,32);txt(v,(x+6,y+4),'BREATHING',SK,(170,210,214));u=np.arange(w-8);T=t-(w-8-u)/70.;a=np.array([on(z) for z in T]);p=np.stack([x+4+u,y+30-10*a*np.sin(T*6.4)],1).round().astype(np.int32);col=(70,240,190) if on(t)>.5 else (255,82,84);v[y:y+2,x:x+w]=col;cv2.polylines(v,[p],False,tuple(int(z*.45) for z in col),3);cv2.polylines(v,[p],False,col,1);cv2.circle(v,tuple(int(z) for z in p[-1]),2,(255,255,255),-1)
ON=lambda t:k1(t,[(c['pause']+.2,1),(c['pause']+.34,0),(c['tired']-.25,0),(c['tired']-.1,1)])
def fr0(t):
    t=float(t)
    if t<c['go']:
        v=hook(t,HC(t));LB(v,t,.04,c['inh']-.05,'2 BROTHERS','SAME WHEEZE',None,AMB);LB(v,t,c['inh'],c['why']-.05,'THE INHALER','HELPS HIM',None,TEAL);LB(v,t,c['why'],c['go']-.05,"WHY WON'T IT",'HELP THE BABY?');return v
    if t<c['older']:
        a=c['go'];im=lungs(t,1.);tx,ty=90,262;v,p=view(im,*keys(t,[(a,(150,150,1.12)),(a+.5,(150,176,1.16)),(a+1.25,(110,240,2.4)),(c['older'],(tx,ty,8.5))]));LB(v,t,a+.05,c['older']-.12,'DOWN TO THE','SMALLEST PIPES',None,BLUE);return v
    if t<c['now']:
        a=c['older'];im,fl,s=asthma(t);jx=1.5*math.sin(t*70)*(s>.7 and t<c['let']);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,200,1.9)),(a+.55,(150,256,1.14)),(c['ring'],(150,262,1.18)),(c['sq']+.7,(150,290,1.46)),(c['tells'],(150,286,1.40)),(c['tells']+.4,(150,262,1.16)),(c['let'],(150,284,1.36)),(c['opens']+.4,(150,262,1.14)),(c['now'],(150,256,1.18))]),(jx,0,0))]);flowbar(v,t,fl,t0=a+.2)
        LB(v,t,a+.05,c['ring']-.05,'THE BROTHER','ASTHMA',None,TEAL);x,y,_=bandpt(-22,s,1);LB(v,t,c['ring'],c['tells']-.05,'A MUSCLE RING','SQUEEZES IT SHUT' if t>c['sq']-.3 else '',p(x+4,y));LB(v,t,c['tells'],c['let']-.05,'THE INHALER','REACHES IT',None,BLUE);LB(v,t,c['let'],c['opens']-.04,'MUSCLE LETS GO','',None,TEAL);LB(v,t,c['opens'],c['now']-.05,'THE PIPE OPENS','',None,TEAL)
        if c['sq']+.6<t<c['let']:redge(v,t)
        return v
    if t<c['crept']:
        a=c['now'];im=faceb(t);b=c['began'];
        if t>b-.2:runny(im,t,b-.15)
        if t>b+.35:
            for i in range(9):u=cl((t-b-.35-i*.07)/.75);an=i*2.4;r=lp(120,5+i%3*3,u**.7);spr(im,VIR['sm'][int(t*9+i)%12],150+r*math.cos(an),258+r*.6*math.sin(an)) if u>0 else None
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,248,1.24)),(b+.4,(150,256,1.55)),(c['crept'],(150,260,1.95))]));LB(v,t,a+.05,b-.05,'NOW THE BABY' if t<c['four'] else '4 MONTHS OLD','',None,PLUM);LB(v,t,b,c['crept']-.05,'IT BEGAN AS','A RUNNY NOSE',None,PLUM);return v
    if t<c['killed']:
        a=c['crept'];im=lungs(t,1.,(t-a+.1)/(c['killed']-a+.35));v,p=view(im,*keys(t,[(a,(150,140,1.7)),(a+.7,(150,190,1.35)),(c['killed'],(212,236,2.3))]));LB(v,t,a+.05,c['killed']-.05,'THE VIRUS','CREPT DOWN',None,PLUM);return v
    if t<c['walls']:
        a=c['killed'];im=lining(t,a+.30,c['walls']-.25);v,p=view(im,*keys(t,[(a,(150,262,1.5)),(c['walls'],(150,268,1.16))]));LB(v,t,a+.05,c['walls']-.05,'IT KILLED','THE LINING');return v
    if t<c['so']:
        a=c['walls'];d_=c['dead'];sw=lp(.34,1,ss(t,a+.12,a+1.05))
        if t<d_:im,d,p_=bpipe(t,sw,0,flow=lp(.9,.62,sw));fl=lp(.92,.62,ss(sw,.3,1))
        else:pl=cl((t-d_-.10)/(c['so']-d_-.25));im,d,p_=bpipe(t,1,max(.01,pl),flow=lp(.62,.15,pl));falling(im,d,t,d_-.35,c['so']-.75,26);fl=lp(.62,.16,pl)
        if t<d_:
            for sd in(-1,1):
                for y in(210,290,370):o=5*abs(math.sin(t*8));x=150+sd*(66-o);p=np.array([(x,y-6),(x,y+6),(x-sd*9,y)],np.int32);cv2.fillPoly(im,[p],(255,220,90));cv2.polylines(im,[p],True,(70,30,6),1)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(d_,(150,276,1.36)),(c['piled'],(150,268,1.30)),(c['so'],(150,280,1.42))]));flowbar(v,t,fl,t0=a+.1);LB(v,t,a+.05,d_-.05,'THE WALLS','SWELL');LB(v,t,d_,c['so']-.05,'DEAD CELLS','AND MUCUS',p(156,284) if p_>.3 else None,(130,150,70));return v
    if t<c['same']:
        a=c['so'];im,d,_=bpipe(t);X0,Y0,_z=sc_(-30,-100,20);rings(im,X0+10,Y0-6,t,4,2.2,64);jt=1.4*math.sin(t*75);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(140,262,1.9)),(a+.8,(138,352,1.6)),(c['same'],(138,356,1.5))]),(jt,0,0))]);flowbar(v,t,.16);LB(v,t,a+.05,c['same']-.05,'AIR WHISTLES','PAST A PLUG',None,AMB,72);return v
    if t<c['relax']:
        a=c['same'];b=c['diff'];im=TP.copy();im[:,:150]=np.roll(TB,-75,1)[:,:150];im[:,150:]=np.roll(TP,75,1)[:,150:];s=cl(1+.03*math.sin(t*20)-.05);dA=pick(PI['dA'],s);paste(im,dA,0);dB=PI['dB'][0];paste(im,dB,150);air(im,dA,t,1,0,.25,75,.66);air(im,dB,t,0,1,.2,225,.66,150,1.);plugcells(im,t,1.,.66,225);im[:,148:152]=(10,10,18)
        if t>b:
            k=ss(t,b,b+.2);g=int(t*6)%2
            for sd in(-1,1):
                x,y,_=bandpt(5,1,sd,.66,75);cv2.circle(im,(int(x),int(y)),int(40-24*k),(60,20,6),5);cv2.circle(im,(int(x),int(y)),int(40-24*k),(255,226,90) if g else (255,180,60),2)
            cv2.ellipse(im,(226,300),(int(60-30*k),int(110-34*k)),0,0,360,(60,20,6),5);cv2.ellipse(im,(226,300),(int(60-30*k),int(110-34*k)),0,0,360,(255,226,90) if g else (255,180,60),2)
        v,p=view(im,*keys(t,[(a,(150,270,1.115)),(c['relax'],(150,276,1.13))]));jx=2*math.sin(t*80);wave(v,t,14,28,114,46,1,'BROTHER',jx=jx);wave(v,t,142,28,114,46,1,'BABY',jx=jx)
        LB(v,t,a+.02,b-.04,'SAME SOUND','',None,AMB,372)
        if t>b:
            for x0,s1 in((12,'MUSCLE'),(142,'MUCUS')):q=ss(t,b,b+.12);h=int(34*q);y0=374+(34-h)//2;v[y0+3:y0+h+3,x0+3:x0+119]=(10,8,14);v[y0-1:y0+h+1,x0-1:x0+117]=(18,16,24);v[y0:y0+h,x0:x0+116]=CREAM[y0:y0+h,x0:x0+116];q>.95 and txt(v,(x0+58,391),s1,VT(32),(22,18,30),'mm')
        return v
    if t<c['ster']:
        a=c['relax'];b=c['stays'];im,d,_=bpipe(t);drug(im,t,a-.05,0,1.,n=18);drug(im,t,a+.8,0,1.,n=18);
        if a+.3<t<b:
            for yb in(110,66,22,-22,-66):
                for sd in(-1,1):
                    x,y,_=bandpt(yb,0,sd);q=.5+.5*math.sin(t*7+yb);cv2.ellipse(im,(int(x),int(y)),(int(10+3*q),int(14+3*q)),0,0,360,(130,196,255),1)
        dx,dy=shake(t-b-.1,3);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,262,1.16)),(b,(150,270,1.28)),(b+.2,(150,284,1.52)),(c['ster'],(150,284,1.58))]),(dx,dy,0))]);flowbar(v,t,.16);LB(v,t,a+.05,b-.05,'RELAX THE MUSCLE','ALL DAY LONG',None,BLUE);LB(v,t,b,c['ster']-.04,'THE PLUG','STAYS');
        if t>b+.2:redge(v,t,4)
        return v
    if t<c['needs']:
        a=c['ster'];b=c['anti'];im,d,_=bpipe(t)
        if t>b:
            for i in range(9):an=i*.7+t*.5;x=150+60*math.cos(an*1.3+i);y=300+76*math.sin(an+i*1.9);spr(im,VIR['mid'][int(t*8+i)%12],x,y)
            for i in range(12):   # capsules bounce off
                u=((t-b)*1.1+i/12)%1;s=-1 if i%2 else 1;x=150+s*lp(150,74 ,math.sin(math.pi*u));y=200+i*20+30*u
                a_=.5*s+u*4;dx,dy=math.cos(a_)*6,math.sin(a_)*6;cv2.line(im,(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy)),(40,10,16),10);cv2.line(im,(int(x-dx),int(y-dy)),(int(x),int(y)),(236,80,72),7);cv2.line(im,(int(x),int(y)),(int(x+dx),int(y+dy)),(252,236,190),7);cv2.line(im,(int(x-dx),int(y-dy-2)),(int(x+dx),int(y+dy-2)),(255,220,206),1)
        v,p=view(im,*keys(t,[(a,(150,262,1.22)),(c['needs'],(150,272,1.32))]));
        for k,s1,s2,y in(('ster','STEROIDS','CLEAR IT?',68),('anti','ANTIBIOTICS','KILL A VIRUS?',160)):
            if y and t>c[k]:q=t-c[k]-.02;z=card(v,q,s1,s2,y);cross(v,q-.50,*z)
        LB(v,t,a+.05,b-.05,"STEROIDS DON'T",'CLEAR IT');LB(v,t,b,c['needs']-.05,"ANTIBIOTICS DON'T",'TOUCH A VIRUS');return v
    if t<c['clear']:
        a=c['needs'];im=mbaby(t);v,p=view(im,*keys(t,[(a,(156,236,1.14)),(c['clear'],(150,250,1.24))]));LB(v,t,a+.05,c['clear']-.04,'WHAT HE NEEDS','IS HELP',None,TEAL);return v
    if t<c['feeds']:
        a=c['clear'];u=ss(t,a+.05,c['feeds']+.05);im,d,_=bpipe(t,cl_=u,flow=lp(.2,1.,u));v,p=view(im,*keys(t,[(a,(150,276,1.34)),(c['feeds'],(150,258,1.14))]));flowbar(v,t,lp(.16,.90,u),w=154);days(v,t,a-.2,cl((t-a)/(c['feeds']-a)));LB(v,t,a+.05,c['feeds']-.05,'THE PIPES CLEAR','THEMSELVES',None,TEAL);return v
    if t<c['oxy']:
        a=c['feeds'];s=max(0,math.sin((t-a)*11));im=faceb(t,None,.8,'face',1.2*s);i=int(cl((t-a)/.30,0,3));bottle(im,150+1.2*s,285+1.6*s,i);v,p=view(im,*keys(t,[(a,(158,270,1.34)),(c['oxy'],(158,280,1.16))]))
        for j in range(3):
            q=t-a-.12-j*.30
            if q>0:icon(v,46+j*62,60,0,q,t)
        LB(v,t,a+.05,c['oxy']-.05,'SMALL FEEDS','MORE OFTEN',None,TEAL);return v
    if t<c['pause']:
        a=c['oxy'];im=faceb(t,None,1.);k=ss(t,a+.15,a+.5);prongs(im,t,k,t>a+.5) if t>a+.1 else None;v,p=view(im,*keys(t,[(a,(150,250,1.16)),(c['under'],(150,256,1.34)),(c['pause'],(150,252,1.22))]));o=oxy(t);chip2(v,t,a+.05,f'{int(o)}%','OXYGEN',(255,96,84) if o<90 else (70,240,190),14,28);LB(v,t,a+.05,c['under']-.05,'OXYGEN','',None,TEAL);LB(v,t,c['under'],c['pause']-.04,'IF IT STAYS','UNDER 90%');return v
    if t<c['hosp']:
        a=c['pause'];b=c['tired']
        if t<b:im=ROOM.copy();motes(im,t);baby(im,t,150,322,0,1.12,1 if t<a+.3 else None,.95*ON(t),still=True);v,p=view(im,*keys(t,[(a,(150,232,1.14)),(b,(150,240,1.26))]))
        else:
            im=faceb(t,2 if (t-b)%1.3<.85 else 3,.8);q=ss(t,b+.1,b+.35);bottle(im,lp(174,186,q),lp(300,312,q),0,4*q);v,p=view(im,*keys(t,[(b,(160,264,1.14)),(c['hosp'],(156,268,1.24))]))
        chart(v,t,a-.02,ON);LB(v,t,a+.05,b-.05,'PAUSES IN','HIS BREATHING?');LB(v,t,b,c['hosp']-.05,'TOO TIRED','TO FEED?');redge(v,t);return v
    if t<c['this']:
        a=c['hosp'];im=hospital(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['this'],(150,300,1.50))]));LB(v,t,a+.05,c['this']-.05,'HE GOES TO','HOSPITAL');return v
    if t<c['put']:
        a=c['this'];im=lungs(t,1.,None,ss(t,a+.05,a+.35),16);v,p=view(im,*keys(t,[(a,(150,196,1.12)),(c['put'],(150,204,1.22))]));LB(v,t,a+.05,c['put']-.05,'BRONCHIOLITIS','TINY PLUGGED PIPES' if 0 else 'PLUGGED PIPES',None,AMB,330);return v
    if t<c['baby']:
        a=c['put'];im,q=bagscene(t,a,c['bag']+.02);dx,dy=shake(q,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,214,1.14)),(c['bag'],(150,262,1.16)),(c['baby'],(150,262,1.24))]),(dx,dy,0))]);LB(v,t,a+.05,c['baby']-.05,"BROTHER'S INHALER","BROTHER'S BAG" if t>a+.8 else '',None,BLUE);return v
    a=c['baby'];im=mbaby(t,lid=None,br=.55,o=.42,sm=.5,rate=4.2);v,p=view(im,*keys(t,[(a,(150,236,1.22)),(LOOP,(152,246,1.13))]))
    for j,k in enumerate(('milk','airc','time')):icon(v,44,58+j*62,j,t-c[k],t)
    LB(v,t,a+.05,LOOP-.03,'THE BABY NEEDS',' '.join(['MILK','AIR','TIME'][:1+(t>c['airc'])+(t>c['time'])]),None,TEAL);return v
CK=['go','older','now','crept','killed','walls','so','same','relax','ster','needs','clear','feeds','oxy','pause','tired','hosp','this','put','baby']
def frame(t):
    t=float(t)
    if t>=LOOP:w=(t-LOOP)/(DUR-LOOP);T=lp(-.30,0,w);return mosaic(hook(T,HC(T)),max(0,1-(t-LOOP)/.13))
    v=fr0(t);return cuts(v,t,C,CK) if t<LOOP-.1 else mosaic(v,max(0,1-(LOOP-t)/.1))
if __name__=='__main__':main('pluggedpipes',frame,DUR,sys.argv)
