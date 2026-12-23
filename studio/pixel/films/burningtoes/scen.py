"""drawing for burningtoes"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/burningtoes']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/burningtoes/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
FE,HR,PR,ST_,WD,FC=pk('feet'),pk('her'),pk('props'),pk('strip'),pk('wide'),pk('face');LU=asset('lungs')
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];HOT=(255,122,26);AMB=(255,206,96);TEAL=(20,150,138)
def _ball(r):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff'),(60,24,4));return dict(im=q,m=(q!=(1,2,3)).any(-1))
for _k,_r in((7,2.4),(9,3.2),(11,4.0),(13,4.8)):PR['bead'][_k]=_ball(_r)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RR=np.random.default_rng(11).random((500,6))
def paste(im,a,m,x,y,al=1.,tint=None,ctr=True):
    h,w=m.shape
    if ctr:x-=w/2;y-=h/2
    x,y=int(round(x)),int(round(y));H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def P_(im,d,x,y,al=1.,tint=None,s=1.):
    a,m=d['im'],d['m']
    if s!=1:sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));a=cv2.resize(a,sz,interpolation=0);m=cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
    paste(im,a,m,x,y,al,tint)
def glow(im,x,y,r,k,col=AMB,mx=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def shade_(im,m,k,c=(6,10,26)):
    q=m&(DZ<k);im[q]=u8(im[q]*.45+np.array(c)*.4)
def dust(im,t,n=26,col=(190,210,240),vy=5):
    for a,b,c_,d,e,_ in RR[:n]:
        x=int((a*W+t*(4+8*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*vy*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def bead(im,x,y,r=11):d=PR['bead'][r];paste(im,d['im'],d['m'],x,y)
# ---------------------------------------------------------------- the floor under her feet
def _floor():
    TS=.150;x=(X-150)/810/TS;z=((Y-311.7)/503.8+.06)/TS;fx,fz=x-np.floor(x),z-np.floor(z);i,j=np.floor(x),np.floor(z);gx=np.minimum(fx,1-fx)*121;gz=np.minimum(fz,1-fz)*75
    r=np.random.default_rng(3).random((40,40))[(i.astype(int)%40),(j.astype(int)%40)]
    v=.47+.10*(r-.5)+.035*noise(H,W,3,2)-.05*(fz-.5)-.04*(fx-.5);v+=.16*((fx*121<5)|(fz*75<4))-.14*((fx*121>116)|(fz*75>71))
    c=ramp(np.clip(v,0,.99),hx('04202a 08303c 0c4450 125a66 1c727a 2c8a8e 46a4a2 6cbcb6 98d2ca c4e6de'),.8)
    a=np.arctan2(fz-.5,fx-.5);l=np.hypot(fx-.5,fz-.5);star=.30/np.maximum(np.maximum(np.abs(np.cos(a)),np.abs(np.sin(a))),1e-3);s2=.30/np.maximum(np.maximum(np.abs(np.cos(a+np.pi/4)),np.abs(np.sin(a+np.pi/4))),1e-3);R=np.maximum(star,s2)
    s=ramp(np.clip(v+.02,0,.99),hx('0e1034 181c50 242c6e 34408c 4658a6 5e74bc 7c94ce a0b6de'),.8);k=l<R;c[k]=s[k];e=np.abs(l-R)<.022;c[e]=(214,232,222);k=l<.10;c[k]=ramp(np.clip(v+.1,0,.99),hx('5a2a04 8c4a08 bc7010 e29a1e f8c038 ffdc64'),.8)[k]
    c[(gx<2.2)|(gz<1.7)]=(6,20,34)
    # moon light in a slanted window patch, dark under the bed
    X2=X+.55*(Y-300);wn=(X2>170)&(X2<262)&(Y>250)&(Y<470)&~((np.abs(X2-216)<4)|(np.abs(Y-356)<3));f=np.full((H,W),.62);f[wn]=1.08;f*=np.clip((Y-60)/170,.22,1);f=np.floor(f*9+DZ*.95)/9
    return u8(c*f[...,None]*np.where(wn,1.,.86)[...,None]*np.array([.86,.94,1.10]))
FLO=_floor()
def _sand():
    n=noise(H,W,20,5);v=.50+.16*np.sin((Y*1.0+14*n+6*np.sin(X*.03))*.30)*np.clip((Y-20)/300,.3,1)+.07*noise(H,W,1.0,8)+.06*n;return ramp(np.clip(v,0,.99),hx('4a1206 7a240a a83c10 d05a16 ee7e24 fca03c ffc262 ffe096 fff4cc'),.9)
SAN=_sand();_sn=noise(H,W,9,17);_sn=(_sn-_sn.min())/np.ptp(_sn)
HOTP=hx('4a0610 7c0e14 b01c16 da3a16 f4621c ff8c2c ffb450 ffd884 fff2c0')
def feet(t,pose=5.,lift=0.,heat=0.,sand=0.,dx=0,rip=None,gold=0.):
    """pose 0 pointed .. 5 flat .. 10 pulled up; lift in metres"""
    f=FE[int(round(cl(pose/10)*10))];im=FLO.copy();dy=int(round(-lift*634));dx=int(round(dx))
    if sand>0:
        d=np.hypot((X-150)/170,(Y-370)/230);k=(_sn*.55+d*.62)<sand*1.45;im[k]=SAN[k]
        e=np.abs(_sn*.55+d*.62-sand*1.45)<.02;im[e]=(255,232,150)
        for a,b,c_,d_,e_,g_ in RR[:70]:
            p=(t*(.5+.7*c_)+d_)%1;x=int(a*W+6*math.sin(t*3+e_*6));y=int(140+b*380-p*46)
            if 0<=y<H and k[min(H-1,y),x%W]:im[y,x%W]=(255,240,170) if p<.5 else (255,170,70)
    if heat>0:
        w=np.exp(-(((np.abs(X-150)-58)/52)**2+((Y-372)/34)**2))*heat*(.80+.2*math.sin(t*13));k=DZ<w*.85;im[k]=u8(im[k]*.42+np.array([255,110,20])*.58)
    m=np.roll(f['m'],dy,0)
    if dy<0:m[dy:]=False
    # shadow on the floor
    sx=1+lift*.6;S_=cv2.warpAffine((f['m']&(Y>250)).astype(np.uint8),np.float32([[sx,0,150-150*sx+7+lift*60],[0,1,8+lift*50]]),(W,H),flags=0)>0;q=S_&(DZ<.78-lift*2.6);im[q]=u8(im[q]*.34+np.array([3,6,18])*.4)
    a=np.roll(f['im'],dy,0);foot=np.roll(f['foot'],dy,0);h=np.roll(f['hot'],dy,0)
    if dx:a,m,foot,h=[np.roll(q,dx,1) for q in(a,m,foot,h)]
    o=u8(a*np.where(foot,1.,.80)[...,None]*np.array([.90,.90,1.02]))
    if heat>0:
        g=(a@np.array([.3,.59,.11]))/255;hh=HOTP[np.clip((g*.95*9+DZ*.9).astype(int),0,8)];lv=np.clip(h*heat*(.86+.14*np.sin(t*15+Y*.05)),0,1);k=foot&(DZ<lv*1.15)&(a.max(-1)>34);o[k]=hh[k]
    if gold>0:k=foot&(DZ<h*gold*.5);o[k]=u8(o[k]*.6+np.array([255,220,120])*.4)
    im[m]=o[m]
    if heat>0:
        for i in range(int(40*heat)):
            a_,b_,c_,d_,e_,g_=RR[100+i];p=(t*(1.0+.9*c_)+d_)%1;s=1 if i%2 else -1;x=150+s*(18+a_*72)+5*math.sin(t*7+e_*9);y=378+dy*.6-p*(50+70*b_)
            if 0<=int(y)<H-1:c=(255,236,150) if p<.3 else (255,150,40) if p<.65 else (200,50,20);im[int(y):int(y)+2,int(x)%W]=c
    if rip is not None and 0<=rip<.5:
        for s in(-1,1):
            for q in(0,.09):
                r=(rip-q)*230
                if r>2:cv2.ellipse(im,(150+s*58,376),(int(r),int(r*.45)),0,0,360,(255,214,120) if rip<.25 else (255,120,40),2 if rip<.25 else 1)
    return im
# ---------------------------------------------------------------- the bedroom
_sk=ramp(np.clip(.25+.35*(1-Y/H)+.06*noise(H,W,14,4),0,.99),hx('0a1030 101a46 18285e 243a7a 345098'),.9)
for a,b,c_,d,e,g in RR[200:270]:_sk[int(b*300),int(a*W)]=(230,238,255)
def _night(o,win,moon):
    b=u8(o['n'].astype(float)+o['m']*.75+o['l']*.85);s=_sk.copy();x,y=moon;cv2.circle(s,(x,y),13,(250,244,214),-1);cv2.circle(s,(x+6,y-4),11,tuple(int(q) for q in _sk[y,x]),-1);b[o['sky']]=s[o['sky']];return b
WB_=[_night(o,HR['win'][0],(66,58)) for o in HR['wide']];MB_=[_night(o,HR['win'][1],(40,40)) for o in HR['med']]
def bedroom(t,k,heat):
    """k 0 feet down .. 4 legs thrown up"""
    i=int(round(cl(k/4)*4));o=HR['wide'][i];im=u8(WB_[i]+o['h']*(heat*(.85+.15*math.sin(t*13))));f=o['foot'];
    if heat>0:g=(im@np.array([.3,.59,.11]))/255;hh=HOTP[np.clip((g*1.25*9+DZ*.9).astype(int),0,8)];q=f&(DZ<heat*.75);im[q]=hh[q]
    dust(im,t,18);return im
def bump_(t,i=0):
    im=MB_[i].copy();dust(im,t,18);return im
# ---------------------------------------------------------------- her face
BGN=bgd('0a1030 121c48 1c2c66 2a4084 3c58a0 5676b8',4,(90,150,110));BGD_=bgd('0c2a26 143c36 1e5048 2c665a 3e7e6e 569684',7,(80,140,120))
def face(t,eye=1.,worry=.7,smile=0.,gaze=(0,0),bg=None):
    if (t*.37)%1<.04:eye=.06
    a=paint(FC['im'],FC['P'],FC['face'],eye,worry,gaze,1.,0.,smile,0.,.12);im=(BGN if bg is None else bg).copy();b=int(round(1.2*math.sin(t*2.1)));m=FC['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)));im[np.roll(o,b,0)>0]=(16,8,24);paste(im,u8(a),m,150,260+b);
    if b<0:im[b:]=im[b-1:b]
    return im
# ---------------------------------------------------------------- table with the tablet
def _tbl():
    v=.42+.05*noise(H,W,2,6)+.07*np.sin((X*.22+Y*1.0+5*noise(H,W,30,2))*.16)+.05*np.exp(-(((X-110)/120)**2+((Y-200)/150)**2));c=ramp(np.clip(v,0,.99),hx('140a1c 24122a 381c36 50283e 6c3848 884c54 a46664 be847a'),.9);e=(np.abs((Y+X*.22)%118)<2);c[e]=(16,8,22);return c
TBL=_tbl()
def tshadow(im,x,y,rx,ry):k=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(DZ<.8);im[k]=u8(im[k]*.35)
def tablet(im,x,y,s=1.,lift=0,al=1.,key='tab',i=0):
    d=PR[key][i] if isinstance(PR[key],list) else PR[key]
    if lift is not None:r=d['m'].shape[0]*.36*s;tshadow(im,x+8+lift*.25,y+10,r,r*.72)
    P_(im,d,x,y-(lift or 0),al,None,s)
# ---------------------------------------------------------------- blister card, three weeks
def blister(t,n,q):
    im=TBL.copy();k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.array([(40,130),(262,112),(272,352),(52,372)],np.int32)],1);k=k>0;im[np.roll(np.roll(k,7,0),6,1)]=u8(im*.35)[np.roll(np.roll(k,7,0),6,1)]
    v=.62+.10*np.sin((X*.8-Y)*.05)+.05*noise(H,W,1.4,3)+.12*((X*.5+Y)%57<14);im[k]=ramp(np.clip(v,0,.99),hx('2a3450 48587c 6c7ea4 94a6c6 bccbe0 dfe8f2 ffffff'),.8)[k];ks=cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0;im[k&~ks]=(14,18,36)
    for i in range(21):
        c_,r=i%7,i//7;x=66+c_*30.2+r*3.6;y=168-c_*2.6+r*74
        if c_==0:
            col=((226,92,96),(238,166,52),(20,150,138))[r];yy=int(y-32);xx=int(x-12);cv2.rectangle(im,(xx-2,yy-9),(xx+74,yy+9),(14,18,36),-1);cv2.rectangle(im,(xx,yy-7),(xx+72,yy+7),col,-1)
            for j in range(r+1):cv2.circle(im,(xx+10+j*13,yy),4,(255,250,230),-1)
        x,y=int(x),int(y)
        if i<n:
            cv2.ellipse(im,(x,y),(11,9),0,0,360,(20,24,44),-1);cv2.ellipse(im,(x,y+2),(8,5),0,0,360,(52,60,92),-1)
            for a in range(0,360,45):p=(int(x+13*math.cos(math.radians(a))),int(y+11*math.sin(math.radians(a))));cv2.line(im,(int(x+9*math.cos(math.radians(a))),int(y+7*math.sin(math.radians(a)))),p,(236,242,250),1)
            if i==n-1 and q<.12:cv2.circle(im,(x,y),int(6+q*120),(255,240,180),2)
        else:
            cv2.ellipse(im,(x,y),(11,9),0,0,360,(20,24,44),-1);cv2.ellipse(im,(x,y-1),(9,7),0,0,360,(222,222,232),-1);cv2.ellipse(im,(x-3,y-3),(3,2),0,0,360,(255,255,255),-1)
    return im
# ---------------------------------------------------------------- lungs
BGL=bgd('0c0a1e 16122e 221c44 30285c 423874 584e90',3,(150,240,120))
_n=noise(H,W,1,1)
LR=[(100,170,0),(112,200,3),(92,214,6),(198,166,2),(210,196,7),(188,208,5),(104,236,8),(206,232,1)]
def lungs(t,germ=1.,s=1.):
    im=BGL.copy();glow(im,150,240,170,.35,(120,90,190),.4);b=1+.018*math.sin(t*2.6);put(im,LU['im'],LU['m'],150,240,b*s*.86)
    for i,(x,y,r) in enumerate(LR):
        g=cl(germ*1.5-RR[i,0]*.5)
        if g>0:P_(im,PR['rod'][r],150+(x-150)*.9+1.5*math.sin(t*3+i),236+(y-240)*.86+1.5*math.cos(t*2.6+i*2),g,None if g>.8 else ((150,140,150),.6),.56)
    dust(im,t,20);return im
# ---------------------------------------------------------------- inside: drug, germ, vitamin
_c,_,_=cells(H,W,34,26,hx('100a20 180f2e 22153e 2e1d50 3c2864'),(8,5,18),5,nuc=(5,4,hx('3a2460 4c3076 6a4a98'),.9));BGI=u8(_c*np.clip(1.25-np.hypot((X-150)/230,(Y-250)/330),.45,1)[...,None])
def inside(t):
    im=BGI.copy()
    for i in range(12):a,b,c_,d,e,_=RR[300+i];x=(a*W+t*(10+8*c_))%(W+40)-20;y=(b*H+10*math.sin(t+d*6))%H;M.spr(im,RB[0][int(i+t*2)%8],x,y)
    return im
def dissolve(t,q):
    im=inside(t);k=ss(q,.15,1.7);d=PR['tab'][0];s=1.5;a=cv2.resize(d['im'],None,fx=s,fy=s,interpolation=0);m=cv2.resize(d['m'].astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0;h,w=m.shape;n=_sn[:h,:w]*.7+.3*(1-np.hypot(np.arange(w)-w/2,(np.arange(h)-h/2)[:,None])/(w*.42));m2=m&(n>k*.62);e=m2&(n<k*.62+.03);a=a.copy();a[e]=(120,240,224);glow(im,150,230,110,.5*k,(60,190,180),.4)
    for i in range(int(46*k)):
        a_,b_,c_,d_,e_,g_=RR[i];an=a_*6.283+t*.3;r=20+(q-.1-b_*.9)*92;
        if r<24:continue
        P_(im,PR['claw'][int(i+t*1.5)%8][0],150+r*math.cos(an),226+r*.95*math.sin(an))
    paste(im,a,m2,150,230);return im
RODS=[(64,120,1),(206,96,6),(132,196,3),(238,214,8),(58,262,5),(168,300,0),(250,330,4),(84,372,2),(190,398,7)]
def hunt(t,q,L):
    """claws go for the germs, the germs go grey and fall apart"""
    im=inside(t)
    for i,(x,y,r) in enumerate(RODS):
        hit=.25+.13*i;k=cl((q-hit)/.75);jx=2*math.sin(t*5+i*2)*(1-k);d=PR['rod'][r]
        if k<=0:P_(im,d,x+jx,y+2*math.cos(t*4+i))
        else:P_(im,d,x,y+6*k,1-.95*k,((150,146,160),min(1,k*2)*.7));
        for j in range(3):
            a=j*2.1+i;u=ss(q,hit-.42,hit);R=lp(120,15,u)+(26*k);P_(im,PR['claw'][int(math.degrees(a)/45+4)%8][1 if u>.8 else 0],x+R*math.cos(a+.3*(1-u)),y+R*.8*math.sin(a+.3*(1-u)),1-k*.3)
        if 0<=q-hit<.16:cv2.circle(im,(x,y),int(10+(q-hit)*170),(150,255,236),2)
    return im
def grab(t,q,g,l):
    """g seconds since the jaws start to close; l seconds since the lock"""
    im=inside(t)
    for i in range(22):
        a,b,c_,d,e,f=RR[340+i];x=(a*340-20+8*math.sin(t*.8+d*6));y=(b*560-20+8*math.cos(t*.7+e*6));
        if math.hypot(x-150,y-236)<92:continue
        tk=.10+f*1.9;k=q-tk
        if k<0:
            bead(im,x,y,13)
            if k>-.5:P_(im,PR['claw'][i%8][0],x+(-k)*150*math.cos(d*6),y+(-k)*150*math.sin(d*6))
        else:P_(im,PR['held'][i%8] if not l>0 else PR['lock'][i%5],x,y)
    k=cl(g/.34);i=1 if g<0 else [1,2,3,4][min(3,int(k*3.99))];ap=ss(q,0,.55);bx,by=150,236;glow(im,bx,by,100,.5,(255,190,70),.30);s=1.5
    if l>=0:i=5
    d=PR['clawB'][i];jo=3*math.exp(-max(0,g-.34)*9)*math.sin(t*60) if g>.3 else 0
    if ap<1 and g<0:P_(im,PR['clawB'][0],bx-(1-ap)*130,by+(1-ap)*150,1,None,s);bead(im,bx,by,75)
    else:P_(im,d,bx+jo,by,1,None,s)
    if 0<=l<.3:cv2.circle(im,(bx+10,by-34),int(12+l*260),(255,250,220),2);cv2.circle(im,(bx+10,by-34),int(6+l*200),(150,255,236),1)
    return im
# ---------------------------------------------------------------- the leg
BK=hx('0a0716 120c22 1c1230 281a40')
def _comp(o,seed=3):
    h,w=o['sm'].shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];im=ramp(np.clip(.45+.12*noise(h,w,40,seed),0,.99),BK,.9).astype(float);im[(np.arange(h)%26==0)]*=.86;im[:,(np.arange(w)%26==0)]*=.86;k=o['sm'];r=np.clip(np.floor(o['rim']*8+b)/8,0,1)[...,None];fill=ramp(np.clip(.35+.5*o['rim'],0,.99),hx('2a1236 3c1a48 56265a 78366a 9c4c78 c46a88 e88e9c ffb8b4'),.9);im[k]=fill[k]*(.62+.5*r[k]);q=o['bone']['m'];im[q]=o['bone']['im'][q]*np.array([.80,.72,.84]);im=u8(im);return im
SG_,WG_=_comp(ST_),_comp(WD,5)
SGN=SG_.copy()
def _lay(im,o,key):
    k=o[key]['m'];e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[e]=(20,8,14);im[k]=o[key]['im'][k]
_lay(SGN,ST_,'n2');_lay(SGN,ST_,'n1')
_g=lambda a:u8((a@np.array([.3,.59,.11]))[...,None]*np.array([.62,.58,.78]))
def sampl(P,st):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=np.arange(st/2,L[-1],st);return np.stack([np.interp(s,L,P[:,i]) for i in(0,1)],1),s/L[-1],L[-1]
L1,U1,_=sampl(ST_['p1'],30);L2,_,_=sampl(ST_['p2'],30)
def ride(t,u,off=2.):
    """camera on the nerve at u; lamps lit where param < off"""
    p=ST_['p1'][int(cl(u)*(len(ST_['p1'])-1))];Hh,Ww=SGN.shape[:2];cx=float(np.clip(p[0],150,Ww-150));cy=float(np.clip(p[1]+20,260,Hh-260));x0,y0=int(cx-150),int(cy-260);im=SGN[y0:y0+520,x0:x0+300].copy();h=im.shape[0]
    if h<520:im=np.pad(im,((0,520-h),(0,0),(0,0)))
    for (x,y),q in list(zip(L1,U1))+[(z,0) for z in L2]:
        x-=x0;y-=y0
        if -20<x<320 and -20<y<540:
            on=q<off and not(off<1.5 and off-q<.05 and int(t*18+q*40)%3==0);
            if on:glow(im,x,y,17,.75)
            P_(im,PR['lamp'][6]['on' if on else 'off'],x,y)
    for j in range(7):
        q=u+.012-j*.006;z=ST_['p1'][int(cl(q)*(len(ST_['p1'])-1))];glow(im,z[0]-x0,z[1]-y0,20-2*j,.9-.1*j,(255,250,210),.8)
    return im,(p[0]-x0,p[1]-y0)
MR=lambda P:np.stack([300-P[:,0],P[:,1]],1)
WL=[]
for P,kind in((WD['p1'],1),(WD['p2'],0)):
    a,b,ln=sampl(P,18.)
    for z,q in zip(a,b):WL+=[(z[0],z[1],q if kind else -1),(300-z[0],z[1],q if kind else -1)]
for P in WD['pt']:
    a,b,_=sampl(P,26.);WL+=[(z[0],z[1],.90+.1*q) for z,q in zip(a,b)]+[(300-z[0],z[1],.90+.1*q) for z,q in zip(a,b)]
WN=WG_.copy();_lay(WN,WD,'n2');_lay(WN,WD,'n1');_n1=WD['n1']['m'];WN_off=WN.copy();WN_off[_n1]=_g(WN)[_n1]
yT=WD['p1'][-1][1]
_uy=np.zeros((H,W));
_t=__import__('scipy.spatial',fromlist=['cKDTree']).cKDTree(np.concatenate([WD['p1'],MR(WD['p1'])]));_i=_t.query(np.stack([X.ravel(),Y.ravel()],1))[1]%len(WD['p1']);UY=(_i/len(WD['p1'])).reshape(H,W)
def legs(t,off,beads=0.,hot=0.,front=None):
    """lamps lit below param off; beads = share of travelling vitamin; hot toes"""
    im=WN.copy();k=_n1&(UY>off);im[k]=WN_off[k];n1=len(WD['p1'])
    if hot>0:
        for s in(-1,1):x=WD['p1'][-1][0];x=x if s>0 else 300-x;glow(im,x+s*13,yT-6,38,.85*hot*(.8+.2*math.sin(t*12)),HOT,.62)
    for x,y,q in WL:
        on=q<off and not(off<1 and off-q<.045 and int(t*20+x)%3==0)
        if on:glow(im,x,y,10,.6)
        xi,yi=int(round(x)),int(round(y));cv2.circle(im,(xi,yi),4,(96,40,6) if on else (10,8,18),-1);cv2.circle(im,(xi,yi),3,(255,190,60) if on else (74,68,96),-1);im[yi-2:yi+1,xi-2:xi+1]=(255,252,220) if on else (128,122,150)
    for i in range(int(44*beads)):
        a,b,c_,d,e,_=RR[i];u=(a+t*.42)%1
        if front is not None and u>front:continue
        if u>off+.02 and front is None:continue
        p=WD['p1'][int(u*(n1-1))];bead(im,(p[0] if i%2 else 300-p[0])+(b-.5)*7,p[1]+(c_-.5)*5,7)
    return im
# ---------------------------------------------------------------- one fibre, close
CB=PR['cable'];BGF=bgd('0c0818 160e28 22163a 302050 422e68',8,(150,250,130))
CBI=BGF.copy();CBI[CB['m']]=CB['im'][CB['m']]
CBD=CBI.copy();_k=(CB['mat']==1)|(CB['mat']==2);CBD[_k]=u8(CBI*.45+_g(CBI)*.40)[_k]
def fibre(t,feed,lit):
    """feed 0..1 how much vitamin arrives; lit = list of 4 lamp states"""
    im=CBI.copy()
    for i,(x,y) in enumerate(CB['lamps']):
        on=lit[i]
        if on<=0:z=np.abs(Y-y+.36*(X-x))<62;q=z&_k;im[q]=CBD[q]
    for i,(x,y) in enumerate(CB['lamps']):
        on=lit[i];on=on if on>=1 or int(t*22+i)%2 else 0
        if on>0:glow(im,x,y,74,.85*min(1,on),(255,206,96),.5);glow(im,x,y,34,.9,(255,244,190),.6)
        P_(im,PR['lamp'][15]['on' if on>0 else 'off'],x,y)
        for j in range(int(9*feed)):
            a,b,c_,d,e,_=RR[400+i*9+j];p=(t*.62*(.8+.4*a)+b)%1;an=(c_-.5)*2.4+(0 if j%2 else math.pi);R=lp(130,17,ss(p,0,1));bead(im,x+R*math.cos(an),y+R*.7*math.sin(an)+3*math.sin(t*5+j),13 if j%3 else 11)
    return im
# ---------------------------------------------------------------- jars of vitamin
def _jar():
    """full jar and its level mask"""
    w,h=92,132;yy,xx=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,3),np.uint8);x=np.abs(xx-46);body=(yy>26)&(yy<128)&(x<40-6*np.clip((36-yy)/10,0,1)**2*1.0-5*np.clip((yy-120)/8,0,1)**2);neck=(yy>16)&(yy<=26)&(x<31);lid=(yy>2)&(yy<=17)&(x<35);v=.35+.25*(1-xx/w);im[body|neck]=ramp(np.clip(v,0,.99),hx('16223e 22345a 34507c 5074a0 7ea2c4'),.8)[body|neck]
    im[lid]=ramp(np.clip(.8-.6*xx/w+.12*(xx%5<2),0,.99),hx('4a1230 7a1e48 a83060 d04a7c ee7ca0 ffb6c8'),.8)[lid];m=body|neck|lid;return im,m,body
JI,JM,JB=_jar();_jr=np.random.default_rng(5);JP=[]
for r_ in range(14):
    for c_ in range(9):JP.append((9+c_*9.4+(4.7 if r_%2 else 0)+_jr.uniform(-1,1),122-r_*7.4+_jr.uniform(-1,1)))
def jar(im,x,y,L,dim=0.,hl=False):
    a=JI.copy();top=126-98*L
    for px,py in JP:
        if py>top and 10<px<83:P_(a,PR['bead'][13],px,py)
    q=~JB&JM;a[q]=JI[q];e=JM&~(cv2.erode(JM.astype(np.uint8),np.ones((3,3)))>0);a[e]=(236,246,252) if hl else (14,10,28);a[34:112,12:15]=u8(a[34:112,12:15]*.4+150);m=JM.copy()
    if not JB[0,0]:pass
    tshadow(im,x+6,y+62,46,9);paste(im,a,m,x,y,1.,None if dim<=0 else ((14,10,34),dim))
BGJ=bgd('10142e 1a2044 262e5c 364076 4a568e 6470a6',2,(150,220,120));_s=(Y>322)&(Y<336);BGJ[_s]=ramp(np.clip(.75-(Y-322)/18+.05*noise(H,W,2,2),0,.99),hx('2e1414 48221c 643426 824a34 9e6446 b8805c'),.8)[_s];_s=(Y>=336)&(Y<342);BGJ[_s]=(16,8,16)
def jars(t,k):
    """k 0 all full; 1 the middle one drained and singled out"""
    im=BGJ.copy();im[:]=im
    for i,x in enumerate((52,248)):jar(im,x,262,.92-.05*i,.62*k)
    jar(im,150,262,lp(.9,.16,k),0,k>.5);dust(im,t,18);return im
# ---------------------------------------------------------------- the seven groups
_md=MB_[0]
def _tile(col):
    w,h=120,80;yy,xx=np.mgrid[0:h,0:w].astype(float);v=.35+.45*np.exp(-(((xx-46)/50)**2+((yy-30)/34)**2));return ramp(np.clip(v,0,.99),hx(col),.9)
TC=['1a1040 2c1c60 442c84 6244a6','062a34 0c4450 146470 208890','2c0a2a 4a1442 6c205c 903478','2a1c0a 48300e 6c4a16 926a24','062a24 0c443a 146454 20886f','101c40 1a2e60 284684 3a64a8','2c0c10 4c161a 702428 963a3a']
def _belly():a=cv2.resize(_md[196:396,6:290],(120,84),interpolation=1);return a[2:82]
def risk(v,t,T0):
    """T0 list of 7 times; tiles pop in"""
    ks=['preg','sugar','hiv','kid','alc','food','old']
    for i,k in enumerate(ks):
        q=t-T0[i];c_,r=i%2,i//2;x,y=12+c_*126,24+r*84
        if i==6:x=75
        cv2.rectangle(v,(x-1,y-1),(x+120,y+80),(26,24,50),-1);cv2.rectangle(v,(x-1,y-1),(x+120,y+80),(70,66,110),1)
        if q<0:continue
        a=_tile(TC[i]);cur=(i==6 or t<T0[i+1])
        if k=='preg':a=BELLY.copy()
        else:P_(a,PR['ic'][k],60+(1.5*math.sin(t*4) if cur else 0),41+(1.5*math.cos(t*5) if cur else 0))
        if q<.10:a=u8(a*.4+150)
        if not cur:a=u8(a*.72)
        s=ss(q,0,.12);hh=max(2,int(80*s));y0=y+(80-hh)//2;v[y0:y0+hh,x:x+120]=a[(80-hh)//2:(80-hh)//2+hh]
        # its own low level of vitamin
        for j in range(4):
            cx,cy=x+110,y+70-j*12
            if s>=1:cv2.circle(v,(cx,cy),5,(12,8,20),-1);cv2.circle(v,(cx,cy),4,(248,192,56) if j<1 else (66,60,92),-1)
        if cur:cv2.rectangle(v,(x-2,y-2),(x+121,y+81),(255,206,96),2)
BELLY=_belly()
# ---------------------------------------------------------------- the score: ten beads of vitamin
def hud(v,t,t0,L,x=10,y=24):
    u=ss(t,t0,t0+.16)
    if u<=0:return
    w,h=152,54;y=int(lp(-60,y,u));a=max(0,y);n=L*10;col=(70,226,160) if L>.65 else (255,190,70) if L>.35 else (255,84,92)
    v[a+3:y+h+3,x+3:x+w+3]=(4,4,10);v[a:y+h,x:x+w]=(12,14,32)
    if y<0:return
    v[y:y+2,x:x+w]=col;txt(v,(x+w//2+1,y+18),'VITAMIN B6',VT(32),(255,226,150),'mm')
    for i in range(10):
        cx,cy=x+13+i*14,y+41;cv2.circle(v,(cx,cy),6,(44,42,74),-1);cv2.circle(v,(cx,cy),5,(24,22,46),-1);f=cl(n-i)
        if f>.5 or (f>0 and int(t*16)%2):paste(v,PR['bead'][13]['im'],PR['bead'][13]['m'],cx+.5,cy+.5)
    if L<=.35 and int(t*6)%2:cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(255,84,92),2)
def leaf(v,x,y,s,sub,q,hot=(214,60,66)):
    u=ss(q,0,.14)
    if u<=0:return
    w,h=54,58;y=max(3,int(y+(1-u)*-20));x=int(x);v[y+3:y+h+3,x+3:x+w+3]=(10,6,18);v[y-2:y+h+2,x-2:x+w+2]=(24,14,30);v[y:y+h,x:x+w]=CREAM[100:100+h,100:100+w];v[y:y+16,x:x+w]=hot;txt(v,(x+w//2,y+8),sub,SK,(255,244,224),'mm');txt(v,(x+w//2+1,y+38),s,VT(48),(30,22,40),'mm')
# ---------------------------------------------------------------- clinic
(_x0,_y0),(_x1,_y1)=HR['pos']
def clinic(t,q):
    i=1 if q>.15 and int(q*5)%3 else 0
    if q<.1 or .55<q<.6:i=2 if q>.5 else 0
    im=HR['clin'][i].copy();w,h=int(_x1-_x0)-6,int(min(_y1,H)-max(_y0,0))-6;a=cv2.resize(LU['im'],(100,111),interpolation=0);m=cv2.resize(LU['m'].astype(np.uint8),(100,111),interpolation=0)>0;paste(im,a,m,(_x0+_x1)/2,_y1-66,1.,((60,90,150),.25));return im
def bubble(v,x,y,q,t):
    u=ss(q,0,.14)
    if u<=0:return
    w,h=int(104*u),int(80*u);P=[(int(x),int(y+h)),(int(x-16*u),int(y+h+22*u)),(int(x+22*u),int(y+h))];cv2.rectangle(v,(int(x-20*u)-2,int(y)-2),(int(x-20*u)+w+2,int(y)+h+2),(18,14,30),-1);cv2.fillPoly(v,[np.array(P,np.int32)+[[-2,2],[-3,4],[3,2]]],(18,14,30));cv2.rectangle(v,(int(x-20*u),int(y)),(int(x-20*u)+w,int(y)+h),(244,236,214),-1);cv2.fillPoly(v,[np.array(P,np.int32)],(244,236,214))
    if u>=1:
        a=BUB[int(t*8)%2];x0=int(x-20)+6;v[int(y)+5:int(y)+75,x0:x0+92]=a
def _bub():
    o=[]
    for h in(.75,1.):im=feet(.3 if h<1 else .5,5,0,h,1.);o.append(cv2.resize(im[250:418,40:260],(92,70),interpolation=1))
    return o
BUB=_bub()
