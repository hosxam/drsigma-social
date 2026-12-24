"""Ten weeks, bleeding, and she cannot look at the screen. So we look for her: blood on one side, a heartbeat on the other, and a closed door."""
import sys;sys.path[:0]=['/home/claude/px/vid/stillflicker','/home/claude/px']
from kit import *
import kit
A_='/home/claude/px/vid/stillflicker/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];VR=RIM[:VH,:VW];OL=(20,12,26);TEAL=(60,206,184);GO=(255,190,84);HOT=(255,96,104);ICE=(132,196,240);INK=(12,10,20)
C,DUR=cues('stillflicker',dict(sure=('shes sure',0,-.08),isit=('is it',0,-.06),cant=('she cant',0,-.08),so=('so look',0,-.06),this=('this is',0,-.06),here=('here between',0,-.08),dark=('dark pocket',0,-.10),blood=('thats blood',0,-.06),leak=('some leaked',0,-.08),now=('now look',0,-.08),see=('see that',0,-.10),flick=('flicker',0,-.05),beat=('thats a',0,-.08),side=('the blood',0,-.08),other=('the baby',0,-.06),neck=('now check',0,-.08),door=('think of',0,-.08),ifo=('if its',0,-.08),kept=('the pregnancy',0,-.08),hers=('hers is',0,-.08),closed=('closed a',0,-.02),hb=('a heartbeat',1,-.08),andc=('and a closed',0,-.05),name=('the name',0,-.08),thr=('threatened miscarriage',0,-.06),thr2=('threatened not',0,-.08),lost=('not lost',0,-.05),dont=('so dont',0,-.08),proc=('procedure',0,0),noth=('theres nothing',0,-.08),bed=('and dont',0,-.08),rest=('bed rest',0,0),hasnt=('it hasnt',0,-.08),ifs=('if shes',0,-.08),offer=('offer a',0,-.06),honest=('be honest',0,-.08),wrong=('it could',0,-.08),many=('but many',0,-.08),heavy=('heavy or',0,-.08),pain=('or bad',0,-.06),come=('come straight',0,-.06),ask=('then ask',0,-.08)),1.25)
c=C;LOOP=DUR-.50
WD=pk('wide');HN=pk('hand');TK=pk('talk');BE=pk('bed');FC=pk('face');WB=pk('womb');DR=pk('door');PR=pk('prop')
for n in('full','pocket','sac','wall','neck'):
    WB[n]['M']={k:np.unpackbits(b,count=W*H).reshape(H,W)>0 for k,b in WB[n]['M'].items()}
    if 'fet' in WB[n]:WB[n]['fet']=[((f[...,:3].copy(),f[...,3]>0),h) for f,h in WB[n]['fet']]
for _o in TK:   # the doctor's face: no hard warm patches on the cheeks
    _s=_o['s'][212:274,206:252].astype(float);_f=_o['f'][212:274,206:252].astype(float);_l=_s@np.array([.3,.59,.11]);_e=np.hypot((np.arange(46)-26)/17.,(np.arange(62)[:,None]-31)/27.)<1.;_k=_e&(_l>12)&(_f[...,2]<_f[...,0]*1.35)&(_f.sum(-1)<330);_s[_k]*=((12+(_l[_k]-12)*.12)/_l[_k])[:,None];_o['s'][212:274,206:252]=_s.astype(np.uint8)
u8=lambda a:np.clip(a,0,255).astype(np.uint8);lerp3=lambda K,t:keys(t,K)
def LB(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=334):label(v,t,a,b,s1,s2,26,y,ptr,acc)
# ---------------------------------------------------------------- the heartbeat: slow and gentle everywhere (never a flash)
BPS=1.25
def hb(t):p=(t*BPS)%1;return (.5-.5*math.cos(2*math.pi*min(1,p/.62)))**1.5 if p<.62 else 0.
def wavef(T):
    p=(T*BPS)%1;return np.exp(-((p-.30)/.085)**2)+.34*np.exp(-((p-.54)/.07)**2)-.10*np.exp(-((p-.16)/.05)**2)
def strip(v,t,q=1.,word='HEARTBEAT'):
    """the score: her baby's pulse, along the bottom"""
    if q<=0:return
    x0,x1,h=14,VW-14,36;y=int(round(lp(VH+4,400,q)));yb=min(VH,y+h)
    if yb<=y:return
    f=np.zeros((h+6,x1-x0+6,3),np.uint8);f[:]=INK;p=f[2:h+2,2:x1-x0+2];p[:]=(16,30,28);p[8::9]=(24,46,42);o=int(t*36)%12
    p[:,(12-o)%12::12]=(24,46,42);f[0:2,:x1-x0+4]=(222,164,64);w=x1-x0;i=np.arange(w-14);T=t-(w-14-i)/62.;ok=T>c['flick']-.12;i,T=i[ok],T[ok];yy=h-9-21*wavef(T);P=[np.stack([i+2,yy+2],1).round().astype(np.int32)]
    if len(i)<2:v[y:yb,x0-2:x1+4]=f[:yb-y,:x1-x0+6];return
    cv2.polylines(f,P,False,(104,60,14),5);cv2.polylines(f,P,False,(250,190,86),2);e=P[0][-1];g=hb(t);cv2.circle(f,(int(e[0]),int(e[1])),int(3+2*g),(255,240,200),-1)
    v[y:yb,x0-2:x1+4]=f[:yb-y,:x1-x0+6]
SQ=lambda t:ss(t,c['flick'],c['flick']+.25)*(1-ss(t,LOOP-.35,LOOP-.05))
def cp(im,a,m,dx=0,dy=0):
    dx,dy=int(round(dx)),int(round(dy))
    if dx or dy:A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)
    cv2.copyTo(a,m.astype(np.uint8),im)
_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(2,7),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(60)]
def motes(im,t,m,col=((150,190,220),(196,224,240),(104,150,190)),dn=-1):
    for x,y,s,p,k in MOT:
        yy=int((y+dn*t*s)%H);xx=int(x+5*math.sin(t*.6+p))%W
        if m[yy,xx]:im[yy:yy+1+k//2,xx:xx+1+k//2]=col[k]
def glowat(im,x,y,g,R=22,col=(236,54,62),mk=None):
    """a small soft light: its edge breathes, its middle never blinks off"""
    d=np.hypot(X-x,Y-y);k=RIM<np.clip((1-d/(R*(.70+.30*g)))*(.62+.38*g),0,1)
    if mk is not None:k&=mk
    im[k]=u8(im[k]*.40+np.array(col)*.60);q=RIM<np.clip((1.25-d/(R*(.26+.20*g)))*1.6,0,1);im[q]=(255,206,110);q=d<R*.13*(.7+.6*g);im[q]=(255,246,220)
def ring(v,p,r,q,col=GO,ry=None):
    """drawn round once, then it stays"""
    if q<=0:return
    ax=(int(ry or r),int(r));a=int(360*cl(q));o=(int(p[0]),int(p[1]));cv2.ellipse(v,o,ax,-90,0,a,OL,5);cv2.ellipse(v,o,ax,-90,0,a,col,2)
def tick(v,x,y,q,s=1.5,col=TEAL):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((10,OL),(5,col)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def arrow(v,x,y,dx,dy,s=1.,col=GO):
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=[np.array([p,p-u*9*s+w*8*s,p-u*9*s+w*3.2*s,p-u*24*s+w*3.2*s,p-u*24*s-w*3.2*s,p-u*9*s-w*3.2*s,p-u*9*s-w*8*s]).round().astype(np.int32)];cv2.polylines(v,q,True,OL,4);cv2.fillPoly(v,q,col)
def to2(n,p):Z,cc,at=WB[n]['view'];return at[0]+(p[0]-cc[0])*Z,at[1]+(p[1]-cc[1])*Z
def womb(n,t,heart=True,g=None,wob=True):
    D=WB[n];im=D['im'].copy();motes(im,t,D['M']['water']);i=(0,1,2,3,4,5)[int(t*2.2)%6] if wob else 0;(a,m),h=D['fet'][i];Z=D['view'][0];dy=1.1*Z*math.sin(t*1.3);cp(im,a,m,0,dy)
    if heart:glowat(im,h[0],h[1]+dy,hb(t) if g is None else g,14*Z,mk=m if n!='full' else None)
    bl=D['M']['blood'];k=bl&(RIM<.10+.09*np.sin(X/23+Y/31+t*1.1));im[k]=u8(im[k]*.8+np.array([110,34,60])*.2);D['h']=(h[0],h[1]+dy);return im
def tr(im,n,v0,wid=1.0):
    """the thin dark line: some of the blood finds its way down to the neck of the womb"""
    D=WB[n];u,vv=D['u'],D['v'];q=np.abs(u+.9*np.sin(vv/9.));k=(q<wid)&(vv>56)&(vv<v0);im[k]=(104,18,44);k=(q<wid*.45)&(vv>56)&(vv<v0);im[k]=(168,44,70)
SC_=WB['scan'];scan=lambda t:SC_[int(t*8*BPS)%8]
# ---------------------------------------------------------------- the room
QD=WD[0]['q'].astype(np.float32);SRC=np.float32([(18,60),(282,60),(282,330),(18,330)]);AQ=cv2.getPerspectiveTransform(SRC,QD);LCD=WD[0]['lcd']
def wide(t,i,s,scr=None):
    o=WD[i];im=u8(o['f'].astype(float)*1.25+o['s'].astype(float)*s);a=cv2.warpPerspective(scan(t) if scr is None else scr,AQ,(W,H),flags=cv2.INTER_AREA);im[LCD]=u8(np.array([10,12,14])+a[LCD]*(1.12*s));return im
hd=lambda t,a,b:int(round(3*ss(t,a,b)))
def blink(t):return (t%2.9)>2.76
ROOM=u8(cv2.resize(cv2.resize(TK[0]['f'][40:300,120:270],(25,44),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST)*.95)
def portrait(t,key,j,lit,dx=0,dy=0):
    a,m=FC[key][j];im=ROOM.copy();g=np.clip(1-(X/W)*.9,0,1) if lit<.99 else np.ones((H,W));q=np.clip(lit*(.55+.45*g)+.35*(1-lit)*np.clip((X-190)/110,0,1),0,1)[...,None]
    b=a*(np.array([.46,.54,.70])*(1-q)+np.array([1.06,.92,.74])*q);im=u8(im*(1+.35*lit));dy=dy+1.2*math.sin(t*1.6);cp(im,u8(b),m,dx,dy);return im
# ---------------------------------------------------------------- scenes
def hook(t):
    s=ss(t,.06,.62) if t<LOOP else 1-ss(t,LOOP,DUR-.04)
    if t>=LOOP:v,_=view(wide(t,0,s),160,226,1.11);return v
    i=hd(t,.42,1.05);i=4 if i==3 and blink(t+.6) else i;v,_=view(wide(t,i,s),*keys(t,[(0,(160,226,1.11)),(1.0,(160,228,1.14)),(c['sure'],(150,236,1.26))]));LB(v,t,.10,1.36,'10 WEEKS','PREGNANT',None,GRN);LB(v,t,1.40,c['sure']-.03,"AND SHE'S",'BLEEDING',None,RED);return v
def hands_(t):
    a=c['sure'];o=HN[(0,1,2,1)[int(t*2.2)%4]];im=u8(o['f']*1.12+o['s']*.95);v,_=view(im,*keys(t,[(a,(150,196,1.36)),(c['isit'],(152,186,1.62))]));LB(v,t,a+.05,c['isit']-.02,"SHE'S SURE","IT'S OVER",None,RED);return v
def away(t):
    a=c['isit'];q=t-a;j=1 if .9<q<1.05 or q>1.72 and q<1.86 else 0;im=portrait(t,'away',j,.0,dx=lp(10,0,ss(q,-.1,.5)));v,_=view(im,*keys(t,[(a,(150,250,1.12)),(c['so'],(146,232,1.26))]));LB(v,t,a+.04,c['cant']+.02,'IS IT OVER?','',None,RED);LB(v,t,c['cant']+.06,c['so']-.02,"SHE CAN'T LOOK",'AT THE SCREEN',None,GO);return v
def into(t):
    a=c['so'];e=c['this'];q=ss(t,a+.10,e-.02);im=wide(t,3,1.);cx,cy=QD.mean(0);z=1.26*(3.3/1.26)**q;v,_=view(im,lp(160,cx,min(1,q*1.5)),lp(232,cy,min(1,q*1.5)),z)
    k=VR<ss(t,e-.30,e-.04)
    if k.any():w,_=view(scan(t),150,232,1.14);v[k]=w[k]
    LB(v,t,a+.05,e-.02,'SO LOOK FOR HER','',None,TEAL);return v
def sac(t):
    a=c['this'];q=t-a;im=womb('full',t,False);yy=lp(-10,H+20,ss(q,.0,.75))
    if yy<H:s=scan(t);k=Y>yy+3*np.sin(X/9);im[k]=s[k];k=np.abs(Y-yy-3*np.sin(X/9))<2;im[k]=(255,226,150)
    v,p=view(im,*keys(t,[(a,(150,232,1.14)),(c['here'],(150,200,1.42))]));x,y=p(150+9,250-72);z=np.hypot(*(np.array(p(1,0))-np.array(p(0,0))));ring(v,(x,y),76*z,(q-.45)/.35,GO,92*z);LB(v,t,a+.05,c['here']-.02,'THIS IS THE SAC','',None,GO);return v
def pocket(t):
    a=c['here'];d=c['dark'];q=t-a;im=womb('pocket',t,False);bl=WB['pocket']['M']['blood'];k=ss(t,d-.05,d+.35)
    if k>0:o=~bl&(RIM<.42*k);im[o]=u8(im[o]*.45);w=_EDG&(_ANG<360*k);im[w]=GO
    v,p=view(im,*keys(t,[(a,(168,214,1.12)),(d,(140,250,1.22)),(c['leak'],(132,262,1.36))]))
    if t<d:
        w=3*math.sin(t*5);arrow(v,*p(172-w,262),1,-.25,1.2,ICE) if t>a+.35 else 0
        if t>c['here']+1.25:arrow(v,*p(72+w,262),-1,.1,1.2,(250,170,160))
    LB(v,t,a+.05,d-.03,'BETWEEN THE SAC','AND THE WALL',None,GO);LB(v,t,d,c['blood']-.03,'A DARK POCKET','',None,GO);LB(v,t,c['blood'],c['leak']-.03,"THAT'S BLOOD",'',None,RED);return v
_m=WB['pocket']['M']['blood'].astype(np.uint8);_EDG=(cv2.dilate(_m,np.ones((3,3)))-cv2.erode(_m,np.ones((3,3))))>0;_EDG&=X<262;_ANG=(np.degrees(np.arctan2(Y-250,X-110))+90)%360
def neckv(t,op=0.,v0=None):
    im=WB['neck']['im'].copy()
    if v0 is not None:tr(im,'neck',v0)
    motes(im,t,WB['neck']['M']['blood'],((104,34,60),(130,50,76),(80,24,46)),1);return im
def leak(t):
    a=c['leak'];q=t-a;im=neckv(t,0,lp(56,194,ss(q,.0,.72)));v,p=view(im,*keys(t,[(a,(150,150,1.5)),(c['now'],(150,250,1.24))]));LB(v,t,a+.04,c['now']-.02,'SOME LEAKED OUT','',None,RED,40);return v
def inside(t):
    a=c['now'];im=womb('sac',t,t>c['see']-.05);hx_,hy=WB['sac'].get('h',(156,240));v,p=view(im,*keys(t,[(a,(140,250,1.12)),(c['see'],(150,226,1.24)),(c['beat'],(158,236,1.62)),(c['side'],(158,238,1.70))]));strip(v,t,SQ(t))
    if c['flick']<t:ring(v,p(hx_,hy),40,(t-c['flick'])/.4,GO)
    LB(v,t,a+.05,c['see']-.02,'NOW LOOK','INSIDE THE SAC',None,ICE);LB(v,t,c['see'],c['beat']-.02,'SEE THAT','FLICKER?',None,GO);LB(v,t,c['beat'],c['side']-.02,"THAT'S",'A HEARTBEAT',None,GRN);return v
def sides(t):
    a=c['side'];b=c['other'];im=womb('wall',t);M=WB['wall']['M'];k=ss(t,a+.05,a+.4);j=ss(t,b-.08,b+.28);z=M['sac'];o=(z&(RIM<.60*k*(1-j)))|(~z&(RIM<.60*j));im[o]=u8(im[o]*.36);v,p=view(im,*keys(t,[(a,(130,250,1.16)),(b,(118,256,1.24)),(c['neck'],(168,226,1.30))]));strip(v,t,SQ(t))
    LB(v,t,a+.05,b-.02,'BLOOD','ON ONE SIDE',None,RED,40);LB(v,t,b,c['neck']-.02,'THE BABY','ON THE OTHER',None,GRN,40);return v
UTB=bgd('120c18 1c1422 281c2e 36263a 463248 584058',3,(120,170,120))
def neck(t):
    a=c['neck'];q=t-a;im=UTB.copy();x,y=0,1.5*math.sin(t*1.4);cp(im,*PR['ut'],x,y);k=ss(q,.72,1.02)
    if k>0:w=neckv(t,0,190);z=RIM<k;im[z]=w[z]
    v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.55,(150,300,1.36)),(a+1.0,(150,250,1.24)),(c['door'],(150,256,1.16))]));strip(v,t,SQ(t))
    if q<.85:ring(v,p(152,338+y),50,(q-.18)/.3,GO)
    LB(v,t,a+.05,c['door']-.02,'NOW THE NECK','OF THE WOMB',None,GO,40);return v
GH=hx('0a1a34 16325c 2a5488 4a80b4 7cb0d8 b4daf0 e8f8ff')
def ghost(im,b,al,base):
    """something that is not happening: blue, see-through, drawn over the true picture"""
    g=(b@np.array([.3,.59,.11]))/255.;w=ramp(np.clip(g*1.15,0,.99),GH,.8);k=RIM<al;im[k]=w[k]
def doorsc(t):
    a=c['door'];D=DR['door'];im=D[0].copy();o=ss(t,c['ifo'],c['kept']-.1)
    if o>0:
        x=o*6;i=min(5,int(x));b=D[int(round(x))];g=(b@np.array([.3,.59,.11]))/255.;w=ramp(np.clip(g*1.1,0,.99),GH,.8);k=RIM<.93;box=(X>32)&(X<268)&(Y>62)&(Y<462);im[k&box]=w[k&box]
    v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['ifo'],(150,248,1.18)),(c['kept'],(150,250,1.24))]));strip(v,t,SQ(t));LB(v,t,a+.05,c['ifo']-.03,'THINK OF IT','AS A DOOR',None,GO);LB(v,t,c['ifo'],c['kept']-.02,"IF IT'S OPENING",'',None,ICE);return v
def kept(t):
    """the open neck is only a ghost; hers is shut"""
    a=c['kept'];b=c['hers'];o=ss(t,a-.1,a+.45)*(1-ss(t,b,b+.25));im=neckv(t,0,190 if o<.05 else None);base=WB['neck']['im']
    if o>0:i=min(2,int(o*2.99));ghost(im,WB['open'][i],.95*min(1,o*3),base)
    q=t-c['closed'];v,p=view(im,*keys(t,[(a,(150,240,1.14)),(b,(150,250,1.22)),(c['hb'],(150,262,1.40))]));strip(v,t,SQ(t));LB(v,t,a+.05,b-.03,"THE PREGNANCY","CAN'T BE KEPT",None,ICE,40);LB(v,t,b,c['hb']-.02,'HERS IS CLOSED','',None,GRN,40)
    if t>b:tick(v,206,268,(q)/.16,2.0)
    return v
def both(t):
    a=c['hb'];b=c['andc'];v=np.zeros((VH,VW,3),np.uint8);v[:]=(18,14,28);im=womb('sac',t);h=WB['sac']['h'];up,_=view(im,h[0]-14,h[1]-6,1.30);y1=lp(480,206,ss(t,b-.12,b+.14));Y1=int(y1);v[:Y1]=up[240-103:240-103+Y1] if Y1<=343 else up[:Y1]
    if Y1<VH-2:
        lo,_=view(DR['door'][0],150,222,1.14);n=VH-Y1;v[Y1:]=lo[130:130+n] if n<=350 else lo[-n:];v[Y1-3:Y1+3]=INK;v[Y1-1:Y1+1]=(222,164,64)
    strip(v,t,1.);tick(v,222,22,(t-a-.45)/.16,1.8);tick(v,222,Y1+18,(t-b-.5)/.16,1.8);LB(v,t,a+.05,b-.04,'A HEARTBEAT','',None,GRN,24);LB(v,t,b+.05,c['name']-.02,'AND A CLOSED DOOR','',None,GRN);return v
def plate(v,q,w1,w2,col,y=30,dim=0.):
    if q<=0:return
    w,h=250,82;x=(VW-w)//2;hh=max(3,int(h*ss(q,0,.14)));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,8,14);v[y0-2:y0+hh+2,x-2:x+w+2]=INK;v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if q>.13:v[y0:y0+6,x:x+w]=col;txt(v,(VW//2,y+28),w1,VT(48),(22,18,30),'mm');g=int(lp(30,176,dim));txt(v,(VW//2,y+61),w2,VT(32),(g,int(g*.96),int(g*.92)),'mm')
def name(t):
    a=c['name'];im=womb('full',t);v,p=view(im,*keys(t,[(a,(150,200,1.12)),(c['thr2'],(152,184,1.20)),(c['dont'],(158,180,1.42))]));strip(v,t,SQ(t));plate(v,t-c['thr']-.02,'THREATENED','MISCARRIAGE',GO,24,.0 if t<c['thr2'] else 0.);LB(v,t,a+.05,c['thr']-.02,'THE NAME FOR THIS','',None,GO);LB(v,t,c['lost'],c['dont']-.02,'NOT LOST','',None,GRN);return v
def booking(t):
    a=c['dont'];q=t-a;im=PR['desk'].copy();p_=PR['pen'];x,y=lp(270,120,ss(q,-.1,.45))+(3*math.sin(t*9) if q<.6 else 60*ss(q,.7,1.2)),lp(330,206,ss(q,-.1,.45))+(2*math.cos(t*11) if q<.6 else 60*ss(q,.7,1.2));put(im,p_[...,:3],p_[...,3]>0,x+57,y-10,1.,0)
    v,_=view(im,*keys(t,[(a,(150,240,1.12)),(c['noth'],(150,250,1.24))]));B=card(v,q-.12,'BOOK A','PROCEDURE?',206);cross(v,t-c['proc']-.12,*B);strip(v,t,SQ(t));return v
def nothing(t):
    a=c['noth'];im=womb('sac',t);h=WB['sac']['h'];v,_=view(im,*keys(t,[(a,(150,236,1.13)),(c['bed'],(156,230,1.36))]));strip(v,t,SQ(t));LB(v,t,a+.05,c['bed']-.02,"THERE'S NOTHING",'TO EMPTY',None,GRN);return v
def bedrest(t):
    a=c['bed'];q=t-a;im=BE['im'].copy();s=BE['sky'];w=ramp(np.clip(.30+.0011*(200-Y)+.05*noise_,0,.99),hx('0a1230 141e48 203064 344a84 5470a8'),.9);im[s]=u8(w)[s]
    for i in range(16):
        x,y=110+(i*47)%150,8+(i*31)%100
        if s[y,x]:im[y,x]=(200,214,240) if i%3 else (236,240,250)
    m=np.hypot(X-196,Y-44)<13;im[m&s]=(236,230,206);v,_=view(im,*keys(t,[(a,(150,240,1.12)),(c['ifs'],(150,256,1.24))]));B=card(v,q-.10,'ORDER','BED REST?',66);cross(v,t-c['rest']-.30,*B);strip(v,t,SQ(t));LB(v,t,c['hasnt'],c['ifs']-.02,"IT HASN'T BEEN",'SHOWN TO HELP',None,RED);return v
noise_=noise(H,W,20,8)
PB=bgd('0c1a26 12283a 1a3a50 265068 366a80 4c8898',6,(150,170,120))
def _g10():
    o=[]
    for (a,m),h in WB['full']['fet']:x0,y0=159-60,183-58;o.append((np.dstack([a[y0:y0+116,x0:x0+120],(m[y0:y0+116,x0:x0+120]*255).astype(np.uint8)]),(h[0]-159,h[1]-183)))
    return o
G10=_g10()
def port(im,x,y,r,t,spr=None,sc=1.,rot=0.,off=0.,heart=None,bright=1.):
    """a round window onto quiet water"""
    d=np.hypot(X-x,Y-y);im[d<r+8]=INK;k=d<r+6;im[k]=ramp(np.clip(.62-.30*((X-x)+(Y-y))/(2*r)+.03*noise_,0,.99),hx('5a3a14 8c6020 bc8a34 e2b45a f8dc94 fff4d0'),.8)[k];im[(d<r+1.5)]=INK;k=d<r;g=np.exp(-(((X-x+r*.4)/r)**2+((Y-y+r*.5)/r)**2)*1.4)
    im[k]=ramp(np.clip((.16+.52*g+.04*np.sin(Y/6+X/11+t*.8))*bright,0,.99),hx('0c1a34 122a4c 1c3e68 2a5684 40749e 6296b8 90b8d0 c0dae6'),.95)[k];motes(im,t,k)
    if spr is not None:
        l=im.copy();mm=put(l,spr[...,:3],spr[...,3]>0,x,y+off,sc,rot);mm&=k;im[mm]=l[mm]
        if heart:glowat(im,x+heart[0],y+off+heart[1],hb(t),heart[2],mk=mm)
def progest(t):
    a=c['ifs'];b=c['offer'];q=t-a;im=PB.copy();k=ss(t,b-.15,b+.25);yy=lp(222,170,k);port(im,92,yy,50,t+3,None,bright=.62);g=G10[int(t*2.2)%6];port(im,208,yy,50,t,g[0],1.,0,2*math.sin(t*1.3),(g[1][0],g[1][1],13))
    if k>0:
        P=PR['pack'];put(im,P[...,:3],P[...,3]>0,150,lp(560,312,k),1.)
    v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['honest'],(150,246,1.16))]));strip(v,t,SQ(t))
    if t<b:arrow(v,*p(92,yy-62+2*math.sin(t*5)),0,1,1.2,ICE)
    LB(v,t,a+.05,b-.03,'A MISCARRIAGE','BEFORE?',None,ICE);LB(v,t,b,c['honest']-.02,'OFFER','PROGESTERONE',None,GRN,24);return v
def talk(t):
    a=c['honest'];i=(0,1,2,1)[int(t*1.7)%4];i=3 if blink(t+.4) else i;o=TK[i];im=u8(o['f']*1.18+o['s']*.92);v,_=view(im,*keys(t,[(a,(144,250,1.10)),(c['wrong'],(140,250,1.11)),(c['many'],(139,246,1.13))]));strip(v,t,SQ(t));LB(v,t,a+.05,c['wrong']-.03,'BE HONEST','WITH HER',None,GO,40);LB(v,t,c['wrong'],c['many']-.02,'IT COULD STILL','GO WRONG',None,RED,40);return v
def many(t):
    a=c['many'];q=t-a;im=PB.copy();G=PR['grow'];pts=[(208,108,50),(104,190,64),(170,312,88)];P=bez([(208,108),(150,130),(104,190),(80,280),(170,312)],40)
    for i in range(0,40,2):
        if i/40<q*1.2:cv2.circle(im,tuple(int(k) for k in P[i]),3,OL,-1);cv2.circle(im,tuple(int(k) for k in P[i]),2,(250,200,110),-1)
    for j,(x,y,r) in enumerate(pts):
        z=ss(q,-.15+j*.42,.10+j*.42)
        if z>0:g,h=G10[int(t*2.2)%6] if j==0 else (G[j][int(t*2+j)%len(G[j])],((0,0),(2,2),(4,2))[j]);port(im,x,y,max(4,r*z),t+j,g if z>.5 else None,1.,0,1.5*math.sin(t*1.3+j),(h[0],h[1],(12,13,17)[j]) if z>.9 else None)
    v,p=view(im,*keys(t,[(a,(176,176,1.30)),(a+.9,(150,226,1.12)),(c['heavy'],(150,240,1.11))]));strip(v,t,SQ(t));LB(v,t,a+.05,c['heavy']-.02,'BUT MANY','CARRY ON',None,GRN,24);return v
ENT=DR['ent'].copy();_s=DR['sign'];txt(ENT,(int((_s[0][0]+_s[1][0])/2),int((_s[0][1]+_s[1][1])/2)+1),'HOSPITAL',VT(48),(8,50,46),'mm')
def comeback(t):
    a=c['heavy'];q=t-a;im=ENT.copy();u=ss(q,.0,3.0)*.55+.45*cl(q/3.);f,m=DR['walk'][int(q*8)%6 if q>=0 else 0];s=lp(1.22,.74,u);put(im,f,m,150,lp(400,330,u)-0*s,s)
    v,p=view(im,*keys(t,[(a,(150,270,1.12)),(c['come'],(150,250,1.16)),(c['ask'],(150,236,1.34))]));strip(v,t,SQ(t));LB(v,t,a+.05,c['pain']-.03,'HEAVIER BLEEDING','',None,RED);LB(v,t,c['pain'],c['come']-.02,'OR BAD PAIN?','',None,RED);LB(v,t,c['come'],c['ask']-.02,'COME','STRAIGHT BACK',None,GRN);return v
def ask(t):
    a=c['ask'];q=t-a;k=ss(q,.45,1.15);i=int(round(4*k));key,j=('to',0) if q>1.32 else ('t%d'%i,0)
    if 1.62<q<1.74:key,j='to',1
    im=portrait(t,key,j,ss(q,.35,1.25));v,_=view(im,*keys(t,[(a,(148,236,1.24)),(LOOP,(150,244,1.13))]));strip(v,t,SQ(t));LB(v,t,a+.05,LOOP-.04,"ASK IF SHE'D",'LIKE TO LOOK NOW',None,GRN);return v
SEQ=[('sure',hook),('isit',hands_),('so',away),('this',into),('here',sac),('leak',pocket),('now',leak),('side',inside),('neck',sides),('door',neck),('kept',doorsc),('hb',kept),('name',both),('dont',name),('noth',booking),('bed',nothing),('ifs',bedrest),('honest',progest),('many',talk),('heavy',many),('ask',comeback)]
def frame(t):
    t=float(t)
    if t>=LOOP:v=hook(t)
    else:
        for k,f in SEQ:
            if t<c[k]:v=f(t);break
        else:v=ask(t)
    return cuts(v,t,C,[k for k,_ in SEQ if k not in('this',)]+[LOOP])
if __name__=='__main__':main('stillflicker',frame,DUR,sys.argv)
