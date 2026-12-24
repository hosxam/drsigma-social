import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/meltingline')
from kit import *
import kit,man2 as MN2
ML='/home/claude/px/vid/meltingline/'
C,DUR=cues('meltingline',dict(joke=('hes telling',0,-.06),so=('so why',0,-.06),calc=('calcium',0,-.06),miss=('he missed',0,-.10),dia0=('dialysis',0,-.02),kid=('healthy kidneys',0,-.10),throw=('throw out',0,-.05),cant=('his cant',0,-.08),piles=('so it piles',0,-.08),now=('now look',0,-.08),one=('one heart',0,-.02),bat=('its a tiny',0,-.08),pack=('potassium packed',0,-.03),lit=('very little',0,-.05),fill=('fill up',0,-.05),hold=('cant hold',0,-.04),sig=('the signal',0,-.08),feel=('he cant',0,-.09),tra=('the tracing',0,-.10),first=('first the',0,-.05),sharp=('sharp',0,-.12),wide=('then the beats',0,-.06),grow=('grow wide',0,-.05),whole=('then the whole',0,-.05),melt=('melts',0,-.08),slow=('one slow',0,-.05),after=('and after',0,-.05),stop=('stop',0,-.02),nosy=('no symptoms',0,.10),wait=('so it can',0,-.04),high=('high potassium',0,-.05),until=('until the',0,-.06),goes=('rhythm goes',0,.05),cal=('so calcium',0,-.10),nt=('it doesnt',0,-.08),stead=('it steadies',0,-.08),half=('half an',0,-.04),ins=('insulin with',0,-.08),push=('pushes',0,-.08),into=('into the cells',0,-.04),bind=('then a binder',0,-.08),dia=('or dialysis',0,-.05),takes=('takes it',0,-.04),chk=('and check',0,-.08),creep=('it creeps',0,-.05),fin=('hes finishing',0,-.08),good=('good',0,-.10),thats=('thats the',0,-.05)),tail=1.0)
c=C
pk=lambda n:pickle.load(open(ML+'a/'+n+'.pkl','rb'))
RO,RU,PR,KD=[pk(n) for n in('room','run','prop','kid')]
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,114))[:H,:900];BT=TL[:H,:W];INK=(14,10,26)
CHER,GOLDC,TURQ,VIO=(222,44,54),(240,176,30),(20,160,150),(150,70,200)
KP=hx('1e0634 3a1060 5c2090 8038bc a058dc bc80f0 d8aefc f2dcff');GP=hx('4a2a04 7a4a08 b0740e dc9c1c f8c43c ffe27a fff6c8')
MIN=hx('0c3038 124650 1a5e64 267a7a 36968e 50b0a0 74c6b2 9adac4 bcead6 dcf6e8')
def stamp(im,s,x,y,sc=1.,al=1.,rot=0.,out=False,piv=None):
    a,m=s['im'],s['m'];h,w=m.shape;px,py=(w/2,h/2) if piv is None else piv;A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py;S=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,S,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,S,flags=0)
    if out:im[cv2.dilate(mm,np.ones((3,3),np.uint8))>0]=INK
    mm=mm>0
    if al<1:mm&=TL[:im.shape[0],:im.shape[1]]<al
    im[mm]=aa[mm];return mm
def warp(im,tex,quad):
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));S=(im.shape[1],im.shape[0]);a=cv2.warpPerspective(tex,A,S,flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,S,flags=0)>0;im[m]=a[m]
def lb(v,t,a,b,s1,s2='',ptr=None,acc=CHER,y=366):LB(v,t,a,b,s1,s2,None if ptr is None else (int(ptr[0]),int(ptr[1])),acc,y)
def glow(im,x,y,r,col,k):g=np.clip(1-np.hypot(X-x,Y-y)/r,0,1);q=BT<g*k;im[q]=np.clip(im[q].astype(int)+col,0,255)
# ------------------------------------------------------------------ beads of potassium
def _ball(r,pal,k=True):
    n=int(2*r+5);y,x=np.mgrid[0:n,0:n]-n/2+.5;d=np.hypot(x,y);m=d<r;v=np.clip(.62-.36*(x+y)/r/1.6-.22*(d/r)**2+.9*np.exp(-(((x+r*.35)**2+(y+r*.38)**2)/(r*.26)**2)),0,.99);b=B8[:n,:n] if n<=8 else np.tile(B8,(n//8+1,n//8+1))[:n,:n];a=pal[np.clip(np.floor(v*len(pal)+b*.7),0,len(pal)-1).astype(int)].astype(np.uint8);o=(d<r+1.2);a[o&~m]=INK
    return a,o
BEAD={r:_ball(r,KP) for r in(3.4,4.6,5.6,7.,9.)};GB={r:_ball(r,GP) for r in(3.4,4.6,5.6)}
def dot(im,x,y,s):
    a,m=s;n=len(m);x0,y0=int(round(x-n/2)),int(round(y-n/2));u0,v0=max(0,-x0),max(0,-y0);u1,v1=min(n,im.shape[1]-x0),min(n,im.shape[0]-y0)
    if u1<=u0 or v1<=v0:return
    q=m[v0:v1,u0:u1];im[y0+v0:y0+v1,x0+u0:x0+u1][q]=a[v0:v1,u0:u1][q]
# ------------------------------------------------------------------ the tracing: tent, wide, sine 0..1
PER=.80
def beat(T,S):
    e,w,s=S;x=T%PER;g=lambda c_,sg,a:a*np.exp(-((x-c_)**2)/(2*sg*sg));k=1+3.4*w
    v=g(.10-.02*e,.024,.14*(1-.4*e)*(1-w))+g(.25,.0115*k,1.*(1-.28*w))+g(.25-.030*k**.6,.010*k**.6,-.12*(1-w))+g(.25+.031*k,.011*k,-.28-.12*w)
    tc=.50+.055*w;v=v+(1-e)*g(tc,.046,.26)+e*1.18*np.clip(1-np.abs(x-tc)/.074,0,1)**1.12
    return v*(1-s)+s*(.30+.62*np.sin(2*np.pi*(T-.06)/PER))
def st3(t):
    k=lambda a,b:ss(t,a,b)
    if t<c['miss']:return (.35+.65*k(.0,.26),0.,0.)
    if t<c['first']:return (.30*k(c['fill']+.3,c['tra']),0.,0.)
    if t<c['nosy']:return (.30+.70*k(c['first']+.10,c['sharp']+.1),k(c['wide']+.20,c['grow']+.55),k(c['melt'],c['slow']+.45))
    if t<c['cal']:return (1.,.0+.9*k(c['until']+.05,c['goes']),k(c['goes']-.1,c['goes']+.35))
    if t<c['chk']:q=k(c['stead']+.10,c['stead']+.95);return (1-q,.45*(1-q),0.)
    if t<c['fin']:return (.75*k(c['creep']-.05,c['creep']+.55),0.,0.)
    return (.75*(1-k(c['fin'],c['fin']+.4))+.35*k(DUR-.22,DUR),0.,0.)
def _paper(h,w,s=5):
    a=np.zeros((h,w,3),np.uint8);a[:]=(255,232,226);a[BMx(h,w)<.12]=(250,220,214);a[::s]=(246,204,198);a[:,::s]=(246,204,198);a[::s*5]=(232,152,150);a[:,::s*5]=(232,152,150);return a
def BMx(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
PAP=_paper(54,900);BIGP=_paper(H,900,9)
def trace_y(t,w,span,lag=.30,spd=1.):
    u=np.arange(w);L=(w-u)/w*span;o=np.zeros(w)
    # the change sweeps in from the right, faster than the paper runs
    n=27 if w<300 else 30
    for i in range(0,w,n):q=min(w,i+n);S=st3(max(0. if t>=0 else t,t-L[(i+q)//2 if q<w else w-1]*lag));o[i:q]=beat(t*spd-L[i:q],S)
    return o
def strip(v,t,y0=24,shk=0.,flat=False):
    """the score: a running paper strip across the top"""
    h=50;y0=int(y0+shk);o=int(t*75)%25;v[y0-2:y0+h+3]=INK;v[y0:y0+h]=PAP[:h,o:o+VW]
    e=np.arange(VW);z=((e+o)//4)%2==0;v[y0+h-1:y0+h+1][:,z]=INK
    y=trace_y(t,VW,2.75);p=np.stack([e,np.clip(y0+37-23*y,y0+2,y0+h-3)],1).round().astype(np.int32)[None];S=st3(t);col=(24,20,48) if S[0]<.5 and S[1]<.3 else (190,16,36);cv2.polylines(v,p,False,(248,190,186),4);cv2.polylines(v,p,False,col,2)
    v[y0:y0+h,VW-9:VW-6]=(120,60,70);cv2.circle(v,(VW-8,int(p[0][-8][1])),4,INK,-1);cv2.circle(v,(VW-8,int(p[0][-8][1])),2,col,-1);txt(v,(5,y0+1),'ECG',SK,(150,70,80))
# ------------------------------------------------------------------ the room
def screen(t):
    a=np.zeros((92,166,3),np.uint8);a[:]=(10,26,44);a[::11]=(20,48,66);a[:,::11]=(20,48,66);bad=st3(t)[0]>.5;y=trace_y(t,166,2.0,.12);p=np.stack([np.arange(166),68-45*y],1).round().astype(np.int32)[None];col=(255,86,92) if bad else (92,240,190);cv2.polylines(a,p,False,tuple(q//3 for q in col),6);cv2.polylines(a,p,False,col,2)
    if bad:a[:3]=a[-3:]=col;a[:,:3]=a[:,-3:]=col
    return a
def shadow(im,x,y,rx,ry):e=((X-x)/rx)**2+((Y-y)/ry)**2<1;im[e]=(im[e]*.62).astype(np.uint8)
def roomf(t,mi,ni=None,nx=0,ny=0):
    im=RO['man'][mi]['im'].copy();warp(im,screen(t),RO['scr'])
    if st3(t)[0]>.5:glow(im,136,112,120,(60,0,0),.55+.15*math.sin(t*8))
    if ni is not None:
        shadow(im,234+nx,424,46,6);stamp(im,RO['nur'][ni],150+nx,260+ny)
    for i in range(12):x,y=int((i*47+t*5+8*math.sin(t+i))%300),int((i*83-t*8)%520);im[y,x]=(250,255,250)
    return im
LAU=[3,5]
def hook(t):
    mi=3 if t<.10 else LAU[int(t*5.2)%2]
    if t<.16:return roomf(t,mi,0)
    if t<.27:return roomf(t,mi,1)
    if t<.36:return roomf(t,mi,2,4)
    q=t-.36;return roomf(t,mi,3+int(q*13+1)%8,int(6+95*q+130*q*q))
BGF=None
def facebg(t):
    global BGF
    if BGF is None:a=cv2.resize(RO['man'][0]['im'][0:180,130:234],(75,130),interpolation=cv2.INTER_AREA);a=cv2.GaussianBlur(a,(0,0),1.6);a=cv2.resize(a,(W,H),interpolation=0);BGF=(a*.80).astype(np.uint8);d=BT>.6;BGF[d]=(BGF[d]*.93).astype(np.uint8)
    return BGF.copy()
def facef(t,mode='laugh',dy=26):
    """laugh: ha-ha-ha; talk: telling it; smile"""
    im=facebg(t);ph=(t*5.2)%1
    if mode=='laugh':o=(.62,.4,.2,.4)[int(ph*4)];q=1.;y=dy-5*abs(math.sin(t*16));r=-4+2.5*math.sin(t*7)
    elif mode=='talk':o=(.2,.4,.04,.2,.62,.2)[int(t*8.5)%6];q=.45;y=dy+2*math.sin(t*6);r=3*math.sin(t*3.1)
    else:o=0.;q=.62;y=dy+1.6*math.sin(t*3);r=1.5*math.sin(t*1.8)
    return MN2.put_face(im,t,o,q,2*math.sin(t*3),y,r,1.0)
_n5=noise(H,900,5,3)
def runf(t):
    a=c['so'];q=t-a;x0=int(lp(20,585,ss(q,-.25,1.12)));im=RU['bg']['im'][:,x0:x0+W].copy();i=int(q*13)%8;s=RU['run'][i];nx=lp(96,132,ss(q,0,.8));shadow(im,nx+4,432,60,7)
    z=np.zeros((H,340,3),np.uint8);stamp(im,s,nx+0,260)
    for j in range(9):yy=120+j*33;L=30+20*(j*7%5);x=int((j*97-t*900)%(W+80))-60;cv2.line(im,(x,yy),(x+L,yy),(236,250,244),1)
    return im
def _drawer():
    v=.52+.05*noise(H,W,18,4)+.10*np.sin((X+Y*.25)/19.*np.pi)*.35;im=ramp(np.clip(v,0,.99),hx('5c3404 8c560a c08014 e6a826 fac83e ffde6e fff0a8'),.9);im[(Y>70)&(Y<78)]=(120,70,10);im[(Y>468)]=(im[(Y>468)]*.6).astype(np.uint8)
    for x in(34,266):im[:,x-2:x+3]=(140,86,14);im[:,x+3]=(255,236,150)
    return im
DRW=_drawer()
def lbl(s,key,t1,col=(30,24,60),f=32,t2=''):
    """print a word on a prop's label"""
    im=s['im'].copy();x0,y0,x1,y1=s[key];txt(im,((x0+x1)//2,(y0+y1)//2-(12 if t2 else 0)),t1,VT(f),col,'mm')
    if t2:txt(im,((x0+x1)//2,(y0+y1)//2+14),t2,VT(f),col,'mm')
    return dict(im=im,m=s['m'])
def vlabel(s,key,word,col=(30,24,60)):
    z=np.full((36,130,3),255,np.uint8);txt(z,(65,17),word,VT(48),col,'mm');z=cv2.rotate(z,cv2.ROTATE_90_COUNTERCLOCKWISE);im=s['im'].copy();x0,y0,x1,y1=s[key];h,w=z.shape[:2];xx,yy=(x0+x1)//2-w//2,(y0+y1)//2-h//2;k=z.sum(-1)<500;im[yy:yy+h,xx:xx+w][k]=z[k];return dict(im=im,m=s['m'])
AMP=vlabel(PR['amp'],'lb','CALCIUM',(150,20,34));VIA=lbl(PR['vial'],'lb','INSULIN');BAG=lbl(PR['bag'],'lb','GLUCOSE');SAC=lbl(PR['sach'],'lb','BINDER',(12,90,86))
def drawer(t):
    a=c['calc'];q=t-a;im=DRW.copy()
    for i,(x,y,r) in enumerate(((72,190,-8),(232,210,10),(78,400,6),(236,410,-12))):
        A=PR['amp'];z=dict(im=(A['im']*.62).astype(np.uint8),m=A['m']);stamp(im,z,x,y,.55,rot=r)
    k=ss(q,.02,.28);y=lp(560,222,k)-4*math.sin(t*5);sh=cv2.warpAffine(AMP['m'].astype(np.uint8),np.float32([[.80,0,42],[0,.80,y-260*.8+12]]),(W,H),flags=0)>0;im[sh]=(im[sh]*.6).astype(np.uint8);stamp(im,AMP,150,y,.80,rot=lp(-24,-7,k),out=True);glow(im,136,170,60,(40,40,20),.5);return im
# ------------------------------------------------------------------ calendar
def _tiles():
    v=.62+.06*noise(H,W,14,8);im=ramp(np.clip(v,0,.99),MIN,.9);g=((X%38)<1.5)|((Y%38)<1.5);im[g]=(56,130,126);g=((X%38)>1.5)&((X%38)<3)|((Y%38)>1.5)&((Y%38)<3);im[g]=np.clip(im[g].astype(int)+30,0,255);return im
TILE=_tiles()
def tick(im,x,y,s,col=(20,140,120),k=1.):
    p=np.array([(-.5,.0),(-.12,.42),(.6,-.5)])*s+(x,y);n=max(2,int(20*k));P=np.concatenate([np.linspace(p[0],p[1],8),np.linspace(p[1],p[2],12)])[:n].round().astype(np.int32)[None];cv2.polylines(im,P,False,INK,6);cv2.polylines(im,P,False,col,4)
def calendar(t):
    a=c['miss'];q=t-a;im=TILE.copy();x0,y0,x1,y1=52,108,248,366;sw=int(2*math.sin(t*3))
    k=(X>x0+12+sw)&(X<x1+12)&(Y>y0+12)&(Y<y1+12);im[k]=(im[k]*.6).astype(np.uint8);im[y0-3:y1+4,x0-3:x1+4]=INK;v=.80+.02*noise(H,W,9,2)-.10*(Y-y0)/260;pg=ramp(np.clip(v,0,.99),hx('8a7a6a b0a08c d2c4ae ece0ca faf2e0 fffaf0'),.8);im[y0:y1,x0:x1]=pg[y0:y1,x0:x1];im[y0:y0+46,x0:x1]=ramp(np.clip(.62-.006*(Y-y0),0,.99),hx('5a0c18 8c1626 bc2834 de4042 f4685e'),.8)[y0:y0+46,x0:x1];txt(im,(150,y0+24),'DIALYSIS',VT(48),(255,244,226),'mm')
    for i in range(6):xx=x0+20+i*31;cv2.circle(im,(xx,y0),5,INK,-1);cv2.ellipse(im,(xx,y0-6),(4,8),0,0,360,(200,210,220),2)
    for i in range(12):
        cx,cy=x0+33+(i%3)*65,y0+74+(i//3)*49;cv2.rectangle(im,(cx-28,cy-20),(cx+28,cy+20),(196,178,156),1)
        if i<10:tick(im,cx,cy,17)
        elif i==10:
            k=ss(q,.10,.42);n=int(40*k)
            if n>1:
                th=np.linspace(-1.9,-1.9+6.9,40)[:n];P=np.stack([cx+30*np.cos(th)*(1+.03*np.sin(th*2)),cy+23*np.sin(th)],1).round().astype(np.int32)[None];cv2.polylines(im,P,False,(120,8,24),6);cv2.polylines(im,P,False,(232,36,52),4)
            if q>.40:txt(im,(cx,cy-1),'?',VT(48),(232,36,52),'mm')
    # page corner lifts
    u=8+5*math.sin(t*4);p=np.array([(x1,y1-26-u),(x1-26-u,y1),(x1-22,y1-22)],np.int32);cv2.fillPoly(im,[np.array([(x1+1,y1-26-u),(x1-26-u,y1+1),(x1+1,y1+1)],np.int32)],(60,130,124));cv2.fillPoly(im,[p],(255,255,250));cv2.polylines(im,[p],True,INK,1);return im,(x0+33+65,y0+74+147)
# ------------------------------------------------------------------ kidneys
KBG=bgd('140c2a 20143e 2e1e56 40306e 584688 7862a4',5,(170,230,110))
KBG[(((X+Y)%46)<1.2)|(((X-Y)%46)<1.2)]=(58,42,98)
def along(P,u):
    P=np.asarray(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=np.clip(u,0,1)*d[-1];return np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])
def kidney(t,k,q):
    s=KD[k];im=KBG.copy()
    if k=='well':
        g=cv2.dilate(s['m'].astype(np.uint8),np.ones((9,9)))>0;im[g&~s['m']&(BT<.5)]=(110,70,120)
    b=1+.012*math.sin(t*9);stamp(im,s,150,260,b);ur=s['ur'];hil=np.array([156,224.]);r=np.random.default_rng(6)
    IN=np.array([(-12,226),(40,228),(96,236),(140,222),(168,226)])
    for i in range(20 if k=='well' else 26):
        p=(t*.62+i/20.)%1 if k=='well' else ((t*.8+i/26.)%1);oy=r.uniform(-7,7);ox=r.uniform(-5,5)
        if k=='well':
            if p<.42:x,y=along(IN,p/.42);y+=oy
            elif p<.56:u=(p-.42)/.14;x,y=168+26*math.sin(u*3.1)*(1 if i%2 else .5),226+(-30 if i%3 else 34)*math.sin(u*3.1)
            else:x,y=along(ur,(p-.56)/.44);x+=ox*.6
            dot(im,x,y,BEAD[5.6])
        else:
            if p<.55:x,y=along(IN,p/.55*.74);y+=oy
            else:u=(p-.55)/.45;x,y=118-70*u+ox*2,232-60*math.sin(u*2.6)*(1 if i%2 else -1)+oy
            dot(im,x,y,BEAD[5.6])
    if k=='sick':
        sl=ss(q,0,.14);x,y=ur[6];y0=int(lp(60,y+4,sl));gx=int(x)+4   # the gate drops on the way out
        cv2.rectangle(im,(gx-32,y0-24),(gx+32,y0+20),INK,-1);cv2.rectangle(im,(gx-30,y0-22),(gx+30,y0+18),(150,20,34),-1);cv2.rectangle(im,(gx-30,y0-22),(gx+30,y0-15),(240,92,84),-1)
        for j in range(5):cv2.rectangle(im,(gx-26+j*12,y0-12),(gx-20+j*12,y0+16),(210,222,232),-1);cv2.line(im,(gx-26+j*12,y0-12),(gx-26+j*12,y0+16),(255,255,255),1);cv2.line(im,(gx-20+j*12,y0-12),(gx-20+j*12,y0+16),(70,84,104),1)
    return im
# ------------------------------------------------------------------ in the blood
def _ves():
    im=ramp(np.clip(.22+.07*_n5[:,:W]+.16*np.exp(-((Y-265)/90)**2),0,.99),hx('1a0410 2c0818 440e22 60142c 7e1e34 9c2c3e'),.9)
    for sg,y0 in((1,112),(-1,418)):
        d=(y0+5*np.sin(X/31.+sg)-Y)*sg;k=d>0;v=.62-.30*np.clip(d/70,0,1)+.10*np.sin(d*.55+1.2*np.sin(X/17.))+.05*_n5[:,300:600];im[k]=ramp(np.clip(v,0,.99),hx('3a0a14 641420 92262e bc4640 dc7258 f0a07c fccaa4'),.9)[k];e=(d>0)&(d<3);im[e]=(255,214,180);e=(d>-2.)&(d<=0);im[e]=(20,4,12)
        for i in range(12):cx=i*27+(6 if sg>0 else 18);cy=y0-sg*11+5*math.sin(cx/31.+sg);z=((X-cx)/8)**2+((Y-cy)/3.6)**2;im[z<1.35]=(96,20,46);im[z<1]=(150,60,110)
    return im
VES=_ves();rgv=np.random.default_rng(12)
RBS=[(rgv.uniform(0,340),rgv.uniform(136,396),rgv.integers(8),rgv.uniform(.8,1.3),rgv.uniform(0,6)) for _ in range(26)];RBL=[np.ascontiguousarray(cv2.resize(q,None,fx=f,fy=f,interpolation=0)) for f in(1.5,2.1) for q in RB[0]];KBS=[(rgv.uniform(0,340),rgv.uniform(128,402),rgv.uniform(.7,1.2),rgv.uniform(0,6),(5.6,7.,7.,9.)[i%4]) for i in range(90)]
def blood(t,n):
    im=VES.copy();sp=62*(1+.35*max(0,math.sin(t*7.8)))
    for x,y,k,v,p in RBS:M.spr(im,RBL[int(k+t*1.6*v)%8+(8 if v>1.05 else 0)],(x+t*sp*v)%340-20,y+3*math.sin(t*2+p))
    for i,(x,y,v,p,r) in enumerate(KBS[:int(n)]):
        al=cl(n-i);dot(im,(x+t*46*v)%340-20,y+4*math.sin(t*2.3+p),BEAD[r])
    return im
# ------------------------------------------------------------------ the heart, then one cell
HBG=bgd('16081e 260e30 3a1644 54225a 723470 924a84',9,(150,250,120))
def heartf(t,rate=1.25,gold=0.,sick=0.):
    im=HBG.copy();j=int((((t*rate)%1-.15)%1)*24);a,m=HB[j]
    if sick>0:a=grey(a,.5*sick)
    if gold>0:
        full=np.zeros((H,W),bool);h=min(H-38,420);full[38:38+h,15:285]=m[:h];full[400:]=False
        for w,cc in((15,(120,74,10)),(11,(214,146,20)),(5,(255,228,120))):
            g=cv2.dilate(full.astype(np.uint8),cv2.getStructuringElement(2,(2*w+1,2*w+1)))>0;im[g&(BT<gold*1.1)&(Y<430)]=cc
    hput(im,a,m);return im
CM=hx('2a0612 520e1e 86202a b43a36 d65e4a ec8a6c f8b898 fedcc4');CY0,CX0,CX1,CH_=250,40,260,84
def _edge(x):return CH_*(np.clip(1-np.abs((x-150)/112)**7,0,1))**.45+1.6*np.sin(x/9.)
def _cell():
    im=ramp(np.clip(.25+.06*_n5[:,:W]+.12*np.exp(-((Y-250)/170)**2),0,.99),hx('060a26 0c1540 14245c 20387c 32529c 4c72b8'),.9)
    e=_edge(X);d=e-np.abs(Y-CY0);m=(d>0)&(X>CX0-2)&(X<CX1+2)
    st=np.cos(2*np.pi*(X+2.2*np.sin(Y/21.))/18.);fib=np.sin(Y*.72+1.2*np.sin(X/23.)+_n5[:,:W]*.5);v=.50+.15*st+.08*fib+.04*_n5[:,300:600]-.20*(Y-CY0)/CH_*.8-.16*np.clip(1-d/16,0,1);z=np.abs((X+2.2*np.sin(Y/21.)+9)%18-9)<1.1;im[m]=ramp(np.clip(v,0,.99),CM,.9)[m];im[m&z]=(im[m&z]*.62).astype(np.uint8)
    # mitochondria and nucleus
    r=np.random.default_rng(8)
    for i in range(17):
        cx,cy=r.uniform(66,236),CY0+r.choice([-52,-26,26,50])+r.uniform(-5,5)
        if abs(cx-150)<36 and abs(cy-CY0)<32:continue
        q=((X-cx)/13)**2+((Y-cy)/5.5)**2;im[q<1.3]=(60,14,20);k=q<1;im[k]=ramp(np.clip(.7-.03*(Y-cy)-.012*(X-cx)-.35*(np.sin((X-cx)*1.3)>.3),0,.99),hx('5a2a10 8e4a18 c07626 e4a444 f8d084'),.8)[k]
    q=((X-150)/29)**2+((Y-CY0)/17)**2;im[q<1.18]=(14,20,50);k=q<1;im[k]=ramp(np.clip(.60-.013*(X-150)-.022*(Y-CY0)+.10*_n5[:,600:900],0,.99),hx('0e2a4a 164a6e 247496 44a0b8 7accd2 c0f0ea'),.9)[k];q=((X-158)/8)**2+((Y-CY0-1)/6)**2;im[q<1]=(18,58,92)
    # double membrane
    for a,b,cc in((-5.5,-4.,INK),(-4.,-1.5,(255,214,150)),(-1.5,.5,(120,50,40)),(.5,3.,(250,176,110)),(3.,4.2,(70,14,24))):k=(d>a)&(d<=b)&(np.abs(X-150)<112.5);im[k]=cc
    return im,(d>6)&m,(d<-9)&(Y>84)&(Y<430)
CELL,CIN,COUT=_cell()
def pois(m,n,gap,seed,box):
    r=np.random.default_rng(seed);P=[]
    for _ in range(9000):
        x,y=r.uniform(*box[:2]),r.uniform(*box[2:])
        if m[int(y),int(x)] and all((x-a)**2+(y-b)**2>gap*gap for a,b in P):P.append((x,y))
        if len(P)>=n:break
    return P
PIN=pois(CIN&~(((X-150)/34)**2+((Y-CY0)/22)**2<1),54,16.5,2,(48,252,165,335));POUT=pois(COUT,70,15.5,4,(32,268,92,415))
_o=sorted(POUT,key=lambda p:-min(abs(p[1]-165),abs(p[1]-335))*0+hash((round(p[0]),round(p[1])))%97);POUT=[(108,122),(166,124),(150,396)]+[p for p in _o if min((p[0]-a)**2+(p[1]-b)**2 for a,b in((108,122),(166,124),(150,396)))>230]
GATES=[(92,-1),(150,-1),(208,-1),(92,1),(150,1),(208,1)]
def gy(x,s):return CY0+s*float(_edge(np.array(float(x))))
def cellf(t,out=3.,charge=1.,shield=0.,gates=0.,moved=0.,sig=False):
    im=CELL.copy();w=lambda i,a=1.6:(a*math.sin(t*2.1+i*1.7),a*math.cos(t*1.8+i*2.3))
    if shield>0:
        e=_edge(X);d=np.abs(Y-CY0)-e;dx=np.maximum(np.abs(X-150)-112,0);d=np.maximum(d,dx);k=(d>8)&(d<21)&(np.abs(X-150)<128);u=np.abs(X-150)<132*shield
        k&=u;hx_=((X+t*0)%16-8);a=np.clip(.60+.30*np.cos((d-14)/6.5*1.5)+.16*np.sin(X*.35-t*6)-.10*np.sign(Y-CY0),0,.99);im[k]=ramp(a,GP,.9)[k];e1=u&(((d>6.6)&(d<=8))|((d>=21)&(d<22.4)))&(np.abs(X-150)<128);im[e1]=(70,38,4)
    # the charge: + outside, - inside
    n=int(round(11*charge))
    for i in range(11):
        j=(i*7)%11;on=j<n
        for s in(-1,1):
            x=60+i*18;y=gy(x,s)
            if on and not (shield>0 and abs(x-150)<132*shield):
                cv2.line(im,(x-3,int(y+s*12)),(x+3,int(y+s*12)),(255,232,96),2);cv2.line(im,(x,int(y+s*12)-3),(x,int(y+s*12)+3),(255,232,96),2)
            if on:cv2.line(im,(x-3,int(y-s*10)),(x+3,int(y-s*10)),(130,240,255),2)
    if gates>0:
        for x,s in GATES:
            y=gy(x,s);o=int(7*gates)
            for g in(-1,1):cv2.rectangle(im,(x+g*(6+o)-5,int(y)-11),(x+g*(6+o)+5,int(y)+11),INK,-1);cv2.rectangle(im,(x+g*(6+o)-4,int(y)-10),(x+g*(6+o)+4,int(y)+10),(24,168,158),-1);cv2.rectangle(im,(x+g*(6+o)-4,int(y)-10),(x+g*(6+o)-2,int(y)+10),(150,244,226),-1)
    for i,(x,y) in enumerate(PIN):a,b=w(i);dot(im,x+a,y+b,BEAD[7.])
    N_=len(POUT);nm=int(moved*30)
    for i,(x,y) in enumerate(POUT):
        k=cl(out-i)
        if k<=0:continue
        a,b=w(i+50,2.2);s=1 if y>CY0 else -1
        if shield>0 and abs(abs(y-CY0)-float(_edge(np.array(x))))<26:y+=s*16*shield
        u=cl(moved*34/1.-i*.62) if i>=3 else 0     # through the nearest gate, into the cell
        if u>0:
            gx=min(GATES,key=lambda g:abs(g[0]-x)+(0 if g[1]==s else 999))[0];Q_=[(x,y),(gx,gy(gx,s)+s*20),(gx,gy(gx,s)-s*16),(gx+((i*13)%31-15),CY0+s*(24+(i*7)%34))];x,y=along(Q_,u)
        else:y+=0 if k>=1 else s*(1-k)*60
        dot(im,x+a,y+b,BEAD[7.])
    return im
def caps(im,k,t):
    """chrome battery ends snap on"""
    if k<=0:return
    for s in(-1,1):
        x=150+s*lp(170,94,k);a,b=sorted((x,x+s*15));Q_=[(a,b,CY0-60,CY0+60)]
        if s>0:Q_.append((b,b+9,CY0-20,CY0+20))
        for x0,x1,y0,y1 in Q_:
            m=(X>=x0-2)&(X<=x1+2)&(Y>=y0-2)&(Y<=y1+2);im[m]=INK;m=(X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1);u=(Y-y0)/(y1-y0);im[m]=ramp(np.clip(.30+.62*np.exp(-((u-.28)/.13)**2)+.22*np.exp(-((u-.8)/.1)**2),0,.99),hx('2a3448 4a566e 74829a a0aec0 ccd6e0 f0f5f8 ffffff'),.8)[m]
def battery(v,ch,x=172,y=82,name='CHARGE'):
    w,h=86,40;v[y-1:y+h+2,x-1:x+w+2]=INK;v[y:y+h,x:x+w]=(16,28,56);col=(70,230,150) if ch>.6 else (255,190,60) if ch>.35 else (255,80,84);v[y:y+2,x:x+w]=col;txt(v,(x+7,y+4),name,SK,(170,200,230));bx,by=x+7,y+16;cv2.rectangle(v,(bx,by),(bx+64,by+17),(220,230,240),1);cv2.rectangle(v,(bx+65,by+5),(bx+69,by+12),(220,230,240),-1)
    for i in range(6):
        if ch*6>i+.3:v[by+3:by+15,bx+3+i*10:bx+11+i*10]=col
def kbar(v,n,x=12,y=82,name='POTASSIUM OUTSIDE'):
    w,h=112,40;v[y-1:y+h+2,x-1:x+w+2]=INK;v[y:y+h,x:x+w]=(30,16,56);v[y:y+2,x:x+w]=(190,120,250);txt(v,(x+6,y+4),name,SK,(214,190,240))
    for i in range(6):
        cx=x+13+i*17
        if n>i+.4:dot(v,cx+.5,y+26,BEAD[7.])
        else:cv2.circle(v,(cx,y+25),6,(84,62,120),1)
# ------------------------------------------------------------------ the sheet of cells: the spark crawls
def _tissue():
    im=np.zeros((H,W,3),np.uint8);im[:]=(24,8,28);ID_=np.zeros((H,W))-1;r=np.random.default_rng(3);hh=52
    for j in range(-1,11):
        for i in range(-1,4):
            x0=i*112+(j%2)*56-20;cx,cy=x0+56,j*hh+26;x=X-cx;y=Y-cy-2.5*np.sin(X/19.+j);k=(np.abs(x)<53+2*np.sign(np.sin(Y*.55)))&(np.abs(y)<23*np.clip(1-np.abs(x/56)**9,0,1)**.4)
            v=.44+.13*np.cos(2*np.pi*x/11.)+.06*np.sin(Y*.8+np.sin(X/15.))-.009*y+.04*_n5[:,:W]-.2*(np.abs(y)>19);im[k]=ramp(np.clip(v,0,.99),CM,.9)[k];ID_[k]=cx+0*x[k];q=((x)/11)**2+(y/6.5)**2;im[k&(q<1.3)]=(20,24,54);im[k&(q<1)]=ramp(np.clip(.6-.03*x-.05*y,0,.99),hx('0e2a4a 247496 44a0b8 7accd2'),.8)[k&(q<1)]
    return im,ID_
TIS,TID=_tissue()
def tissue(t,q):
    im=TIS.copy();f=lp(8,196,q)+5*math.sin(t*9)*(q<1);fr=f+9*np.sin(Y/38.+1)+5*np.sin(Y/13.-t*2);d=X-fr;k=(TID>-1)&(d<0)&(BT<np.clip(1+d/150.,.12,.8));im[k]=np.clip(im[k]*.7+np.array([120,96,20]),0,255).astype(np.uint8);e=np.abs(d)<5+2*np.sin(Y*.7+t*20);im[e&(BT<.85)]=(255,240,150);e=np.abs(d)<1.8;im[e]=(255,255,236)
    r=np.random.default_rng(int(t*15))
    for i in range(12):
        y=r.uniform(70,440);x=fr[int(y),0]+0;p=[(int(x+j*6),int(y+r.normal(0,6))) for j in range(4)];cv2.polylines(im,[np.array(p,np.int32)],False,(255,246,180),1)
    for i in range(34):x,y=(i*53.3+5*math.sin(t*2+i))%300,(i*52+25+26*(i%2)*0)%520;yb=round(y/52)*52+2*math.sin(t*3+i);dot(im,x,yb,BEAD[4.6])
    return im
# ------------------------------------------------------------------ the tracing, big
def Tc(t):
    a=c['tra'];e=c['stop'];s=.46
    if t<c['after']:return a+(t-a)*s
    b=a+(c['after']-a)*s;q=min(t,e)-c['after'];L=e-c['after'];return b+s*(q-.42*q*q/L)
SPAN=1.72;BY,BA=310,142
def big(t):
    a=c['tra'];TT=Tc(t);S=st3(t);px=W/SPAN;off=int(TT*px)%45;im=BIGP[:,off:off+W].copy();im[BT<np.clip((np.hypot(X-110,Y-200)-200)/420,0,.4)]=(244,206,204)
    u=np.arange(W);T=TT-(W-u)/px+10*PER;y=beat(T,S);mel=ss(t,c['melt']-.05,c['slow']+.3);yy=BY-BA*y+mel*(1-S[2])*10*np.sin(u/13.+3);yy=np.clip(yy,92,470)
    n=W if t>a+.45 else int(W*ss(t,a,a+.45)**1)+2
    # tents
    ten=ss(t,c['sharp']-.06,c['sharp']+.22)*(1-ss(t,c['wide']+.05,c['wide']+.40));tc=.50+.055*S[1]
    if ten>0:
        for k in range(int((TT-SPAN+10*PER)/PER)-1,int((TT-SPAN+10*PER)/PER)+5):
            x=(k*PER+tc-(TT-SPAN+10*PER))*px
            if -40<x<W+40:
                hw=27.;top=BY-BA*1.18*S[0];P=np.array([(x,top-2),(x-hw-6,BY),(x+hw+6,BY)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],1);m=(m>0)&(BT<ten*1.05);r=(X-x)/np.maximum((Y-top)/(BY-top)*(hw+6),1);sb=np.floor((r+1)*3.5).astype(int)%2;lt=np.clip(.62-.28*r+.04*_n5[:,:W],0,.99);A=ramp(lt,hx('6a0c18 a01c28 d03038 ee5a50 fc9680'),.9);B_=ramp(np.clip(lt+.12,0,.99),hx('b09880 d8c4a8 f2e4cc fef6e6'),.9);z=np.where((sb==0)[...,None],A,B_);im[m]=z[m];dr=m&(np.abs(X-x)<np.clip((Y-(BY-58))/58*9,0,9));im[dr]=(40,14,30)
                if ten>.6:xx=int(x);f=int(3*math.sin(t*9+k));cv2.line(im,(xx,int(top)),(xx,int(top)-20),INK,2);cv2.fillPoly(im,[np.array([(xx+1,int(top)-20),(xx+17,int(top)-15+f),(xx+1,int(top)-9)],np.int32)],(20,150,144));cv2.line(im,(int(x-hw-6),BY),(int(x-hw-15),BY+8),INK,1);cv2.line(im,(int(x+hw+6),BY),(int(x+hw+15),BY+8),INK,1)
    p=np.stack([u,yy],1).round().astype(np.int32)[:n][None];red=S[0]>.75;ink=(38,28,84)
    if mel>0:    # the ink itself runs
        r=np.random.default_rng(21)
        for i in range(17):
            x=int(6+i*18+r.uniform(-5,5));d0=r.uniform(0,.8);q=max(0,t-c['melt']-d0*.7);q=min(q,c['stop']-c['melt']);L=r.uniform(50,120)*(1-math.exp(-q*1.5));w_=2 if i%3 else 3
            if L<2:continue
            y0=int(yy[x]);y1=int(min(470,y0+L));cv2.line(im,(x+4,y0),(x+4,y1+4),(238,176,176),w_);cv2.line(im,(x,y0),(x,y1),ink,w_);cv2.circle(im,(x,y1),w_+2,ink,-1);cv2.circle(im,(x-1,y1-1),1,(190,184,240),-1)
            fy=(q*1.1+d0)%1
            if q>.35 and t<c['stop']:cv2.circle(im,(x,int(y1+10+fy*fy*150)),2+(i%2),ink,-1)
    cv2.polylines(im,p+[4,5],False,(238,172,172),6);cv2.polylines(im,p,False,INK,7 if mel<.1 else 9);cv2.polylines(im,p,False,ink,5 if mel<.1 else 7);cv2.polylines(im,p-[1,1],False,(120,110,190),1)
    if t<a+.5:hxp,hyp=p[0][-1];cv2.line(im,(int(hxp),int(hyp)),(int(hxp)+60,int(hyp)-90),INK,9);cv2.line(im,(int(hxp)+4,int(hyp)-6),(int(hxp)+60,int(hyp)-90),(236,170,40),5)
    g=ss(t,c['grow']-.1,c['grow']+.35)*(1-ss(t,c['whole'],c['whole']+.2))
    if g>0:
        for k in range(int((TT-SPAN+10*PER)/PER)-1,int((TT-SPAN+10*PER)/PER)+5):
            x=(k*PER+.27-(TT-SPAN+10*PER))*px;L=lp(6,27,g);yb=BY-134
            if -20<x<W+20:
                for s in(-1,1):e=(int(x+s*L),yb);cv2.line(im,(int(x),yb),e,INK,7);cv2.line(im,(int(x),yb),e,TURQ,4);P=np.array([(x+s*(L+10),yb),(x+s*(L-2),yb-9),(x+s*(L-2),yb+9)],np.int32);cv2.fillPoly(im,[P],TURQ);cv2.polylines(im,[P],True,INK,1)
    z=ss(t,c['stop']-.02,c['stop']+.22)
    if z>0:im=grey(im,z*.75);k=BT<z*.42;im[k]=(im[k]*np.array([.42,.40,.56])).astype(np.uint8)
    return im
# ------------------------------------------------------------------ treatment
SYB=bgd('062a30 0c3e44 14565a 207272 34908a 58ae9e',11,(150,220,130))
GP2=[(-10,430),(40,430),(74,420),(84,380),(84,330)]
def syr(t):
    a=c['cal'];q=t-a;im=SYB.copy();p=ss(q,.25,1.2);Pt=bez([(104,250),(70,250),(40,262),(44,330),(66,380),(150,392),(236,384),(310,410)],80)
    P=np.round(Pt).astype(np.int32)[None];cv2.polylines(im,P,False,INK,17);cv2.polylines(im,P,False,(150,206,210),13);cv2.polylines(im,P,False,(206,240,240),9);k=int(80*ss(q,.28,1.0))
    if k>1:cv2.polylines(im,P[:,:k],False,(240,170,30),8);cv2.polylines(im,P[:,:k]-[0,2],False,(255,232,130),2)
    z=np.zeros((H,W,3),np.uint8);sx=int(lp(120,112,ss(q,0,.25)));syringe(im,sx,250,p)
    for i in range(10):
        u=(t*1.1+i/10)%1
        if u*80<k:x,y=along(Pt,u);dot(im,x,y,GB[3.4])
    stamp(im,AMP,212,166,.46,rot=16,out=True);return im
def dial30(v,x,y,r,k,t):
    """a clock that only fills half an hour"""
    cv2.circle(v,(x+3,y+4),r+3,INK,-1);cv2.circle(v,(x,y),r+3,INK,-1);cv2.circle(v,(x,y),r+1,(200,212,224),-1);cv2.circle(v,(x,y),r-3,(252,246,232),-1);yy,xx=np.mgrid[y-r:y+r+1,x-r:x+r+1];d=np.hypot(xx-x,yy-y);th=(np.arctan2(xx-x,-(yy-y))%(2*np.pi));m=(d<r-5)&(th<math.pi*k);s=v[y-r:y+r+1,x-r:x+r+1];s[m]=(248,190,50);s[m&(B8.repeat(1,0).shape[0]>0)&(((xx+yy)%4)==0)]=(255,220,110)
    for i in range(12):an=i*math.pi/6;q=r-7;cv2.line(v,(int(x+q*math.sin(an)),int(y-q*math.cos(an))),(int(x+(r-4)*math.sin(an)),int(y-(r-4)*math.cos(an))),INK,2 if i%3==0 else 1)
    an=math.pi*k;cv2.line(v,(x,y),(int(x+(r-8)*math.sin(an)),int(y-(r-8)*math.cos(an))),INK,3);cv2.circle(v,(x,y),3,CHER,-1)
def badge(v,t,a,b,n,y=82,x=14):
    if not a<=t<b:return
    k=ss(t,a,a+.14);r=int(19*k)
    if r<3:return
    cv2.circle(v,(x+22,y+22),r+3,INK,-1);cv2.circle(v,(x+20,y+20),r+2,INK,-1);cv2.circle(v,(x+20,y+20),r,(236,60,56),-1);cv2.circle(v,(x+20,y+20),max(1,r-3),(250,240,220),-1)
    if k>.9:txt(v,(x+20,y+19),str(n),VT(48),(170,22,36),'mm')
INB=bgd('2a0e30 401a48 5a2a62 784080 98609c b886b8',21,(150,230,130))
def insul(t):
    a=c['ins'];q=t-a;im=INB.copy();k=ss(q,0,.22);g=ss(q,.20,.44);glow(im,150,240,150,(26,14,30),.6);stamp(im,BAG,lp(400,212,g),222+3*math.sin(t*4),.80,rot=4+2*math.sin(t*3),out=True);stamp(im,VIA,lp(-90,92,k),246-3*math.sin(t*4),.90,rot=-5,out=True);return im
def _half():
    a=ramp(np.clip(.62+.05*noise(H,W,20,31),0,.99),hx('6a3a10 9a5e20 c88a3a e8b25c f8d088 fee6b4'),.9);b=bgd('08103c 0e1c5a 182c7c 263f9e 3a5abc 5a7cd2',32,(225,230,90));a[:,150:]=b[:,150:];a[:,147:153]=INK;a[:,149:151]=(250,240,220);return a
HAF=_half()
def outf(t):
    a=c['bind'];d=c['dia'];q=t-a;im=HAF.copy()
    if t<d:im[:,153:]=(im[:,153:]*.45).astype(np.uint8)
    k=ss(q,0,.2);stamp(im,SAC,lp(-60,82,k),182,.66,rot=9+2*math.sin(t*5),out=True)
    # granules with pockets that hold beads
    r=np.random.default_rng(5)
    for i in range(11):
        x=38+r.uniform(0,92);u=cl((q-.12-i*.045)/.5);y1=300+(i%4)*26+r.uniform(-8,8);y=lp(236,y1,u*u)
        if u<=0:continue
        sz=11;P=np.array([(x+sz*math.cos(j*math.pi/3+i),y+sz*math.sin(j*math.pi/3+i)) for j in range(6)],np.int32);cv2.fillPoly(im,[P],(236,250,240));cv2.polylines(im,[P],True,INK,2);cv2.circle(im,(int(x),int(y)),5,(70,120,116),-1);z=ss(q,.45+i*.03,.8+i*.03)
        if z>0:an=i*2.4;dot(im,x+(1-z)*70*math.cos(an),y+(1-z)*70*math.sin(an),BEAD[5.6])
    s=PR['dial'];stamp(im,s,217,238,.80,out=True)
    if t>d-.05:
        for i in range(14):
            u=((t-d)*.9+i/14)%1;x0=203+ (i*5)%26;y=lp(150,300,cl(u*1.7));
            if u<.55:dot(im,x0,y,BEAD[4.6])
            else:w=(u-.55)/.45;x,yy=along([(x0,290),(252,318),(268,322),(276,372),(280,430)],w);dot(im,x,yy,BEAD[4.6])
    return im
CKB=bgd('301408 4c2410 6e3a1c 94582e ba7c48 d8a270',41,(110,230,130))
def check(t):
    a=c['chk'];q=t-a;im=CKB.copy();T=PR['tub'];k=ss(q,0,.2);x=lp(-60,96,k);stamp(im,T,x,268,.92,rot=3*math.sin(t*2.2),out=True);n=3+15*ss(t,c['creep']-.1,c['creep']+.65)
    for i in range(int(n)):dot(im,x-20+(i*17)%42+2*math.sin(t*2+i),366-(i*23)%88+2*math.cos(t*2.3+i)-(1-cl(n-i))*0,BEAD[5.6])
    r=52;cx,cy=212,232;cv2.circle(im,(cx+6,cy+8),r+4,(50,24,14),-1);cv2.circle(im,(cx,cy),r+4,INK,-1);cv2.circle(im,(cx,cy),r+2,(232,70,66),-1);cv2.circle(im,(cx,cy),r-4,(252,246,232),-1)
    for i in range(12):an=i*math.pi/6;cv2.line(im,(int(cx+(r-14)*math.sin(an)),int(cy-(r-14)*math.cos(an))),(int(cx+(r-8)*math.sin(an)),int(cy-(r-8)*math.cos(an))),INK,2)
    for L,w,an in((22,5,t*1.4),(36,3,t*9)):cv2.line(im,(cx,cy),(int(cx+L*math.sin(an)),int(cy-L*math.cos(an))),INK,w)
    cv2.circle(im,(cx,cy),4,CHER,-1);return im
CUT=['joke','so','calc','miss','kid','cant','piles','now','bat','sig','feel','tra','nosy','until','cal','nt','stead','ins','push','bind','chk','fin','good']
def frame(t):
    st=True;sh=0
    if t<c['joke']:
        im=hook(t);v,p=view(im,*keys(t,[(0,(150,224,1.12)),(.6,(150,224,1.12)),(c['joke'],(136,216,1.18))]));lb(v,t,.02,c['joke']-.04,'HE FEELS','FINE',None,TURQ);sh=3*math.exp(-t*6)*math.sin(t*60)
    elif t<c['so']:
        a=c['joke'];im=facef(t,'talk' if t<a+.75 else 'laugh',40);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['so'],(150,268,1.22))]));lb(v,t,a+.03,c['so']-.03,"HE'S TELLING",'A JOKE',None,TURQ)
    elif t<c['calc']:
        a=c['so'];im=runf(t);v,p=view(im,*keys(t,[(a,(140,250,1.14)),(c['calc'],(152,250,1.20))]));lb(v,t,a+.02,c['calc']-.02,'SO WHY IS SHE','RUNNING?',None,CHER)
    elif t<c['miss']:
        a=c['calc'];im=drawer(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['miss'],(150,240,1.2))]));lb(v,t,a+.12,c['miss']-.02,'FOR THE CALCIUM?','',None,GOLDC,376)
    elif t<c['kid']:
        a=c['miss'];im,pt=calendar(t);v,p=view(im,*keys(t,[(a,(150,238,1.12)),(a+.5,(150,240,1.14)),(c['kid'],(150,246,1.19))]));lb(v,t,a+.10,c['kid']-.03,'HE MISSED','HIS DIALYSIS',None,CHER,376)
    elif t<c['piles']:
        w=t<c['cant'];a=c['kid'] if w else c['cant'];im=kidney(t,'well' if w else 'sick',t-a);v,p=view(im,*keys(t,[(c['kid'],(150,262,1.12)),(c['cant'],(146,268,1.24)),(c['cant']+.01,(140,250,1.30)),(c['piles'],(136,250,1.36))]))
        lb(v,t,c['kid']+.05,c['throw']-.03,'HEALTHY','KIDNEYS',None,TURQ);lb(v,t,c['throw'],c['cant']-.03,'THROW OUT','POTASSIUM',None,VIO);lb(v,t,c['cant']+.03,c['piles']-.02,"HIS CAN'T",'',None,CHER)
    elif t<c['now']:
        a=c['piles'];im=blood(t,lp(8,86,ss(t,a+.05,c['now']-.1)));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['now'],(150,264,1.2))]));lb(v,t,a+.03,c['now']-.03,'IT PILES UP','IN HIS BLOOD',None,VIO)
    elif t<c['bat']:
        a=c['now'];im=heartf(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['one'],(160,270,1.2)),(c['bat'],(186,300,3.6))]));x,y=p(186,300);r=int(lp(60,18,ss(t,a,c['one']+.1)));cv2.circle(v,(int(x),int(y)),r,INK,5);cv2.circle(v,(int(x),int(y)),r,(255,226,90),2);lb(v,t,a+.05,c['bat']-.03,'ONE','HEART CELL',None,GOLDC)
    elif t<c['sig']:
        a=c['bat'];f=c['fill'];o=3+(len(POUT)-3)*ss(t,f+.05,c['hold']+.2)**1.;ch=1-.72*ss(t,c['hold']-.35,c['sig']-.25);im=cellf(t,o,ch);caps(im,ss(t,a+.12,a+.40)*(1-ss(t,c['pack'],c['pack']+.3)),t);v,p=view(im,*keys(t,[(a,(150,250,1.6)),(a+.35,(150,258,1.14)),(c['pack']-.15,(150,258,1.12)),(c['pack']+.35,(128,276,1.95)),(c['lit']-.10,(168,270,1.95)),(c['lit']+.30,(152,186,1.62)),(f-.05,(152,186,1.66)),(f+.40,(150,256,1.13)),(c['sig'],(150,256,1.18))]))
        battery(v,ch);lb(v,t,a+.05,c['pack']-.03,"IT'S A TINY",'BATTERY',None,TURQ);lb(v,t,c['pack'],c['lit']-.03,'POTASSIUM','PACKED INSIDE',None,VIO);lb(v,t,c['lit'],f-.03,'VERY LITTLE','OUTSIDE',None,VIO);lb(v,t,f+.02,c['hold']-.03,'FILL UP','THE OUTSIDE',None,CHER);lb(v,t,c['hold'],c['sig']-.03,"IT CAN'T HOLD",'ITS CHARGE',None,CHER)
    elif t<c['feel']:
        a=c['sig'];im=tissue(t,((t-a)/(c['feel']-a))**.8);v,p=view(im,*keys(t,[(a,(140,262,1.14)),(c['feel'],(160,262,1.24))]));battery(v,.28);lb(v,t,a+.03,c['feel']-.03,'THE SIGNAL','DRAGS',None,GOLDC)
    elif t<c['tra']:
        a=c['feel'];im=facef(t,'laugh',40);v,p=view(im,*keys(t,[(a,(150,264,1.16)),(c['tra'],(150,264,1.24))]));lb(v,t,a+.02,c['tra']-.02,"HE CAN'T",'FEEL THAT',None,TURQ)
    elif t<c['nosy']:
        a=c['tra'];st=False;im=big(t);v,p=view(im,*keys(t,[(a,(150,268,1.12)),(c['first'],(150,266,1.12)),(c['sharp']+.2,(158,240,1.22)),(c['wide'],(160,240,1.22)),(c['grow'],(150,262,1.12)),(c['melt'],(150,262,1.12)),(c['after'],(150,280,1.18)),(c['stop'],(150,284,1.26)),(c['nosy'],(150,284,1.26))]))
        lb(v,t,a+.05,c['first']-.03,'BUT THE','TRACING CAN',None,TURQ,392 if 0 else 376);lb(v,t,c['first'],c['wide']-.03,'T WAVES RISE','INTO SHARP TENTS',None,CHER,376);lb(v,t,c['wide'],c['whole']-.03,'THEN THE BEATS','GROW WIDE',None,TURQ,376);lb(v,t,c['whole'],c['after']-.03,'THEN IT MELTS','INTO ONE WAVE',None,CHER,376);lb(v,t,c['after'],c['nosy']-.02,'AFTER THAT','IT CAN STOP',None,CHER,40)
        if t>c['after']:edge(v,(190,20,44))
    elif t<c['until']:
        a=c['nosy'];h=c['high'];im=facef(t,'smile',30);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['until'],(150,256,1.22))]));z=card(v,t-a-.02,'NO SYMPTOMS,','SO IT CAN WAIT?',318);cross(v,t-h-.02,*z);lb(v,t,h+.30,c['until']-.03,'IT IS USUALLY','SILENT',None,CHER,400 if 0 else 82)
    elif t<c['cal']:
        a=c['until'];k=ss(t,c['goes']-.1,c['goes']+.4);im=heartf(t*(1-.0*k),1.25-.0*k,0,.3+.7*k);v,p=view(im,*keys(t,[(a,(150,256,1.14)),(c['cal'],(156,268,1.30))]));edge(v,(200,24,48));lb(v,t,a+.02,c['cal']-.03,'UNTIL','THE RHYTHM GOES',None,CHER);sh=2*k*math.sin(t*40)*(t<c['goes']+.5)
    elif t<c['nt']:
        a=c['cal'];im=syr(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['nt'],(140,268,1.2))]));badge(v,t,a+.03,99,1);lb(v,t,a+.05,c['nt']-.03,'CALCIUM FIRST','',None,GOLDC,376)
    elif t<c['stead']:
        a=c['nt'];im=cellf(t,len(POUT),.28+.5*ss(t,a+.2,a+1.1)*0,ss(t,a+.05,a+.60));v,p=view(im,*keys(t,[(a,(150,256,1.13)),(c['stead'],(150,254,1.2))]));badge(v,t,a-9,99,1);kbar(v,6,144,82,'STILL OUTSIDE');lb(v,t,a+.05,c['stead']-.03,"DOESN'T REMOVE",'ANY POTASSIUM',None,VIO)
    elif t<c['ins']:
        a=c['stead'];h=c['half'];im=heartf(t,1.25,ss(t,a,a+.45));v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['ins'],(150,256,1.13))]));badge(v,t,a-9,99,1);k=ss(t,h-.05,h+.15)
        if k>.3:dial30(v,226,int(lp(60,122,k)),30,ss(t,h+.1,c['ins']-.25),t)
        lb(v,t,a+.03,h-.03,'IT STEADIES','THE HEART',None,GOLDC);lb(v,t,h,c['ins']-.03,'HALF AN HOUR','AT MOST',None,CHER)
    elif t<c['push']:
        a=c['ins'];im=insul(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['push'],(150,250,1.18))]));badge(v,t,a+.03,99,2);lb(v,t,a+.04,c['push']-.03,'INSULIN','WITH GLUCOSE',None,TURQ)
    elif t<c['bind']:
        a=c['push'];m=((t-a-.18)/(c['bind']-a-.25));m=cl(m);im=cellf(t,46,.28+.6*m,1.,ss(t,a,a+.2),m*.92);v,p=view(im,*keys(t,[(a,(150,256,1.13)),(c['bind'],(150,252,1.22))]));badge(v,t,a-9,99,2);kbar(v,6-5*m,144,82);lb(v,t,a+.04,c['bind']-.03,'PUSHES POTASSIUM','INTO THE CELLS',None,VIO)
    elif t<c['chk']:
        a=c['bind'];im=outf(t);v,p=view(im,*keys(t,[(a,(150,256,1.12)),(c['chk'],(150,258,1.15))]));badge(v,t,a+.03,99,3);lb(v,t,a+.04,c['dia']-.03,'THEN A BINDER','',None,TURQ,376);lb(v,t,c['dia'],c['takes']-.03,'OR DIALYSIS','',None,TURQ,376);lb(v,t,c['takes'],c['chk']-.03,'TAKES IT OUT','',None,VIO,376)
    elif t<c['fin']:
        a=c['chk'];im=check(t);v,p=view(im,*keys(t,[(a,(150,258,1.12)),(c['fin'],(134,270,1.24))]));badge(v,t,a+.03,99,4);lb(v,t,a+.05,c['creep']-.03,'CHECK AGAIN','',None,TURQ,392 if 0 else 376);lb(v,t,c['creep'],c['fin']-.03,'IT CREEPS BACK','',None,CHER,376)
    elif t<c['good']:
        a=c['fin'];im=facef(t,'talk',40);v,p=view(im,*keys(t,[(a,(150,268,1.22)),(c['good'],(150,262,1.14))]));lb(v,t,a+.02,c['good']-.03,"HE'S FINISHING",'HIS JOKE',None,TURQ)
    else:
        a=c['good'];q=t-a;mi=(1 if int(t*4)%2 else 2) if q<.75 else 3 if t>DUR-.14 else LAU[int(t*5.2)%2];im=roomf(t,mi,0);v,p=view(im,*keys(t,[(a,(150,226,1.12)),(DUR-1.2,(150,220,1.16)),(DUR,(150,224,1.12))]));lb(v,t,c['thats'],DUR-.12,"THAT'S THE",'CALCIUM TALKING',None,GOLDC)
    if st:strip(v,t,24,sh)
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('meltingline',frame,DUR,sys.argv)
