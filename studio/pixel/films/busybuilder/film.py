"""Oestrogen is a builder. Without its foreman (a progestogen) the womb lining is a building site nobody stops."""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
import kit,importlib.util;_b=kit._b
_s=importlib.util.spec_from_file_location('fpb','/home/claude/px/vid/falsefire/facep.py');fp=importlib.util.module_from_spec(_s);_s.loader.exec_module(fp)
pk=lambda f:pickle.load(open('/home/claude/px/vid/'+f,'rb'));W_=pk('busybuilder/a/w.pkl');WB=pk('onedrop/a/womb.pkl');LN=pk('onedrop/a/lin.pkl');DRP=pk('onedrop/a/props.pkl')['dropM']
C,DUR=cues('busybuilder',dict(works=('the patch works',0,-.05),how=('so how',0,-.07),she=('shes 53',0,-.10),ran=('her own',0,-.05),wear=('so now she',0,-.06),go=('but go down',0,-.10),lin=('to its lining',0,-.05),here=('in here',0,-.10),builds=('so it builds',0,-.05),l1=('a layer',0,-.04),l2=('another layer',0,-.04),
 years=('in the years',0,-.10),second=('a second',0,-.05),stop=('stop progesterone',0,-.05),prog=('progesterone',0,-.05),then=('then the',0,-.06),but=('but this',0,-.10),nob=('nobody',0,-.06),month=('month after',0,-.08),thick=('the lining gets',0,-.04),crowd=('the cells',0,-.10),str=('and some',0,-.05),over=('and over',0,.05),bec=('that can become',0,0.),
 vil=('so the',0,-.12),isnt=('isnt the',0,-.03),send=('sending',0,-.06),if_=('if she still',0,-.09),part=('she needs a partner',0,-.06),pgn=('a progestogen',0,-.08),two=('about two',0,-.05),every=('or every',0,-.04),after=('after a total',0,-.10),alone=('oestrogen alone',0,-.05),nol=('no lining',0,-.06),noth=('nothing to',0,-.05),bleed=('bleeding',0,-.10),chk=('she gets',0,-.05),same=('same patch',0,-.08),now=('but now',0,-.07),boss=('has a boss',0,-.03)),tail=1.0)
c=C;LOOP=DUR-.42
Xg,Yg=np.meshgrid(np.arange(W),np.arange(H));BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
GO=(250,196,54);BL=(84,168,248);PK=(232,110,130);GP=hx('5a2e04 a8660c e8a820 ffdc60 fffbd8');BP=hx('0c1c5c 2450b0 4a90ec 94ccff f2fbff')
gold=lambda im,x,y,r=5:_b(im,x,y,r,GP,(50,22,4));blue=lambda im,x,y,r=5:_b(im,x,y,r,BP,(6,10,40))
def L_(v,t,a,b,s1,s2='',col=GO,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.04,s1,s2,None,col,y)
def spr(im,a,m,x,y,flip=False,al=1.):
    """paste with top left at x,y"""
    if flip:a,m=a[:,::-1],m[:,::-1]
    h,w=m.shape;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(BB[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def tag(v,x,y,s,col,ink=(255,252,240)):
    w=int(12.4*len(s))+10;x=int(max(w//2+6,min(VW-w//2-6,x)));y=int(y);v[y-13:y+13,x-w//2-2:x+w//2+2]=(18,12,24);v[y-11:y+11,x-w//2:x+w//2]=col;txt(v,(x,y),s,VT(32),ink,'mm')
# ------------------------------------------------ cells = bricks
RH=17;GY=352;NU=hx('2a0a3a 4c1a60 7a3a90 b478c4')
KP=dict(n=hx('8a2444 b03c58 d25e6e ea888c f8b0a6 ffd8c8'),c=hx('6e1c48 962e5c b84870 d46c86 e896a0 f8c4c0'),s=hx('241048 3e2070 5c3a96 805cb8 a884d4 d4b8f0'))
def cell(w,h,k,seed):
    r=np.random.default_rng(seed);y,x=np.mgrid[0:h,0:w].astype(float);u=(x-(w-1)/2)/(w/2);z=(y-(h-1)/2)/(h/2);wb=1+(.0 if k!='s' else .10*np.sin(np.arctan2(z,u)*3+seed));f=(np.abs(u)**3.2+np.abs(z)**3.2)/wb;m=f<1.02
    v=.56-.20*u-.26*z-.16*f**2+.05*r.standard_normal((h,w));P=KP[k];a=P[np.clip((v*len(P)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.9),0,len(P)-1).astype(int)].copy();a[f>.80]=(P[0]*.55)
    nx,ny,rx,ry=r.uniform(-.12,.12),r.uniform(-.05,.2),(5.2/w,6.4/h) [0],6.4/h
    if k=='c':rx,ry=5.6/w,7.6/h
    if k=='s':rx,ry=r.uniform(8,12)/w,r.uniform(9,12)/h
    g=((u-nx)/rx/1.0)**2/1.6+((z-ny)/ry)**2/1.0
    if k=='s':g=g/(1+.25*np.sin(np.arctan2(z-ny,u-nx)*3+seed))
    q=g<1;a[q]=NU[1] if k!='s' else (22,6,40);a[q&(u-nx<0)&(z-ny<0)&(g<.55)]=NU[2] if k!='s' else (86,40,130);a[(g>=1)&(g<1.35)&m]=P[1]
    return a.astype(np.uint8),m
ROW=[];CK={}
for r in range(13):
    g=np.random.default_rng(40+r);x=-8-g.integers(0,18);R=[]
    while x<W:
        k='n' if r<5 else 'c';w=int(g.integers(23,30)) if r<5 else int(g.integers(15,20)) if r<8 else int(g.integers(12,16))
        if r>=8 and g.random()<(.16+.12*(r-8)):k='s';w=int(g.integers(16,26))
        R.append((x,w,k,cell(w,RH+2+(2 if r>=8 else 0),k,int(g.integers(1e6)))));x+=w-1
    ROW.append(R)
def _ground():
    im=bgd('0e0618 1a0c28 2c1440 441e54 622c68',7,(150,120,95));a=LN['n'][0:119][::-1];im[GY:GY+119]=a;im[GY+119:]=a[::-1][:H-GY-119]
    for x,w in((206,3),(286,3)):im[40:GY,x:x+w]=(70,38,84);im[40:GY,x]=(110,66,120)
    for y in(80,150,220,290):im[y:y+4,196:300]=(64,34,78);im[y,196:300]=(118,72,126)
    for y in(80,150,220):cv2.line(im,(207,y+68),(286,y+4),(56,30,70),2)
    for i in range(34):x=int(8+i*9);cv2.ellipse(im,(x,GY+2),(5,3),0,180,360,(120,26,52),-1)
    return im
GR=_ground();STK={}
def stack(n):
    """ground with n finished rows"""
    if n not in STK:
        im=GR.copy()
        for r in range(n):
            y=GY-(r+1)*RH
            for x,w,k,(a,m) in ROW[r]:spr(im,a,m,x,y)
        STK[n]=im
    return STK[n]
top=lambda n:GY-n*RH
def site(t,n,beads=0,ltr=True):
    """n rows laid (float). The new row's cells drop into place one by one"""
    k=int(n);p=n-k;im=stack(k).copy()
    if p>0:
        R=ROW[k];N=len(R)
        for i in range(N):
            o=(i if ltr else N-1-i)/N;q=cl((p-o*.75)/.25)
            if q>0:x,w,kk,(a,m)=R[i];spr(im,a,m,x,top(k+1)-46*(1-q)**2)
    for i in range(beads):
        g=np.random.default_rng(i);u=(t*g.uniform(.16,.30)+g.random())%1;gold(im,g.uniform(10,290)+9*math.sin(t*2+i),-10+u*(top(n)+4),4)
    return im
def man(im,key,i,x,yf,brick=None,flip=False,al=1.):
    """stand the figure with its feet at x,yf"""
    d=W_[key][int(i)];h,w=d['m'].shape;fx,fy=d['foot'];hx_,hy=d['hand']
    if flip:fx=w-1-fx;hx_=w-1-hx_
    X0,Y0=x-fx,yf-fy
    if al<1 and al>=0:pass
    spr(im,d['im'],d['m'],X0,Y0,flip,al)
    if brick:a,m=cell(26,19,brick,5) if brick not in CK else CK[brick];CK[brick]=(a,m);spr(im,a,m,X0+hx_-13,Y0+hy-15)
    return X0+hx_,Y0+hy
def lay(im,t,x,yf,per=.62,ph=0.,flip=False,brick='n'):
    """carry, bend, put down, come up"""
    u=(t/per+ph)%1;i=int(round(4*(ss(u,.1,.45)-ss(u,.6,.95))));man(im,'gput',i,x,yf,brick if u<.5 or u>.92 else None,flip)
def outline(m,t,col,im,x,y,n=8):
    e=m&~(cv2.erode(m.astype(np.uint8),np.ones((5,5)))>0);yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];k=((xx+yy+int(t*22))%14)<n;a=np.zeros(m.shape+(3,),np.uint8);a[:]=col;spr(im,a,e&k,x,y)
# ------------------------------------------------ the score
def score(v,n,t,t0=-9,out=False):
    u=ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-40,26,u));v[y-2:y+30,10:260]=(16,10,22);v[y:y+28,12:258]=(236,226,206) ;txt(v,(20,y+14),'LINING',VT(32),(30,18,34),'lm')
    for i in range(12):
        x=102+i*13;v[y+5:y+23,x:x+11]=(60,40,62);v[y+6:y+22,x+1:x+10]=(196,182,170);q=cl(n-i)
        if q>0:cc=np.array((92,190,142) if i<5 else (240,170,54) if i<8 else (222,52,62));h=max(1,int(16*q));v[y+22-h:y+22,x+1:x+10]=cc;v[y+22-h:y+24-h,x+1:x+10]=np.clip(cc+50,0,255)
    if out:cv2.line(v,(86,y+14),(256,y+14),(30,18,34),2)
def page(v,x,y,head,fill,col,n=28,s=1.,hc=(196,54,84)):
    """a month page, 7 x 4, top left x,y"""
    x,y=int(x),int(y);w,h=126,112;v[max(0,y+5):y+h+5,x+5:x+w+5]=(14,8,20);v[max(0,y-2):y+h+2,x-2:x+w+2]=(24,14,28);v[max(0,y):y+h,x:x+w]=(244,236,218);v[max(0,y):y+26,x:x+w]=hc
    if y+13>0:txt(v,(x+w//2,y+13),head,VT(32),(255,250,238),'mm')
    for i in range(n):
        a,b=x+8+(i%7)*16,y+33+(i//7)*19;f=fill(i);v[b:b+15,a:a+13]=(206,194,176);v[b+1:b+14,a+1:a+12]=(250,244,230) if not f else col
        if f:v[b+1:b+3,a+1:a+12]=np.clip(np.array(col)+60,0,255)
# ------------------------------------------------ her
HOT=bgd('30060c 5c1014 961e1c ca3c28 ee6c3c',3,(150,260,130));COOL=bgd('061826 0c2c40 164a62 246c84 3e94a4',3,(150,200,130));PAT=W_['pat'];FC={}
for q in(HOT,COOL):
    for y in range(0,H,26):
        for x in range((y//26%2)*17,W,34):cv2.circle(q,(x,y),2,tuple(int(z) for z in np.clip(q[y,x]*1.35+8,0,255)),-1)
def her(t,k=6,pat=True,cool=1.,heat=0.,sm=.6,worry=0.,gaze=(0,0),bl=False,rad=None):
    """cool = how far the cool wave has spread from the patch"""
    im=HOT.copy()
    if cool>=1:im=COOL.copy()
    elif cool>0:m=np.hypot(Xg-PAT[0],Yg-PAT[1])+14*(BB-.5)<cool*430;im[m]=COOL[m]
    d=W_['lp'][k] if pat else W_['ln'][min(3,k//2)];key=(k,pat,round(heat*5),bl,round(sm,1),round(worry,1),gaze)
    if key not in FC:
        a=fp.paint(d['im'],d['P'],d['face'],.08 if bl else 1.,worry,gaze,smile=sm,flush=0).astype(float);f=d['face']
        if heat>0:h=round(heat*5)/5;x,y=d['P'][...,0]+.0065,d['P'][...,1];w=np.clip(.45+.6*np.exp(-(((np.abs(x)-.040)/.024)**2+((y-.727)/.024)**2))+.25*np.exp(-((y-.80)/.02)**2),0,1)*h;g=f&(BB<w);a[g]=a[g]*np.array([.98,.66,.60])+np.array([26,6,8])
        FC[key]=np.clip(a,0,255).astype(np.uint8)
    b=int(round(1.2*math.sin(t*2.2)));sh=np.roll(np.roll(d['m'],8,0),10,1);im[sh]=(im[sh]*.55).astype(np.uint8);spr(im,FC[key],d['m'],0,b)
    if heat>.1:
        for i in range(7):
            g=np.random.default_rng(i);x=lp(92,150,g.random());u=(t*.7+g.random())%1;y=136+g.uniform(0,14)+u*50;cv2.circle(im,(int(x),int(y)),2,(20,60,96),-1);im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(214,244,255)
    return im
# ------------------------------------------------ the womb, clean cut away
WBK=bgd('0a0a24 141438 222254 343674 4c5094',5,(150,190,140));BODY=np.logical_or(*[WB['im'][0][...,3]>0]*2);WC=WB['body']|WB['can']|WB['cav']
def womb(t,th,go=0.,bl=0.,bg=None):
    im=(WBK if bg is None else bg).copy();a=WB['im'][int(round(cl(th)*13))];m=a[...,3]>0;s=np.roll(np.roll(m,9,0),7,1);im[s]=(im[s]*.45).astype(np.uint8);im[m]=a[...,:3][m]
    r=np.random.default_rng(3);F=WB['fund']
    for kd,am in((0,go),(1,bl)):
        for i in range(int(16*am)):
            s=-1 if (i+kd)%2 else 1;u=(t*.45*r.uniform(.8,1.2)+r.uniform())%1;e=r.uniform(0,70);p0,p1,p2=(150+s*165,F[1]+120+e),(150+s*120,F[1]-30+e*.3),(150+s*r.uniform(4,34),F[1]+14+e*.6);w=ss(u,0,.85)
            x,y=[(1-w)**2*p0[j]+2*w*(1-w)*p1[j]+w*w*p2[j] for j in(0,1)];(blue if kd else gold)(im,x,y,5)
    return im
_w=WB['im'][2];_ys,_xs=np.where(_w[...,3]>0);_c=_w[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1];SW=cv2.resize(_c,None,fx=.34,fy=.34,interpolation=0);_g=WB['fund']
def window(im,t,x=236,y=112,r=50):
    """the little round window: a cell brick drops inside her womb"""
    k=ss(t,-.2,.05);cv2.circle(im,(x+3,y+4),r+4,(14,8,18),-1);cv2.circle(im,(x,y),r+4,(20,10,24),-1);cv2.circle(im,(x,y),r+2,(240,228,204),-1);m=(Xg-x)**2+(Yg-y)**2<(r-1)**2;im[m]=WBK[m];h,w=SW.shape[:2];q=im.copy();spr(q,SW[...,:3],SW[...,3]>0,x-w/2,y-h/2+2);
    ty=y-h/2+2+(_g[1]-_ys.min())*.34+13
    for i in range(3):
        u=cl((t-.12-i*.75)/.28);yy=lp(y-r-10,ty+4-i*6,u*u)
        if t>.12+i*.75 or i==0:a,mm=cell(13,9,'n',i+3);spr(q,a,mm,x-6+(i%2)*3-1,yy)
    im[m]=q[m]
# ------------------------------------------------ under the microscope
LX,LY=np.meshgrid(np.arange(W),np.arange(H));PD=np.hypot((LX-172)/1.0,(LY-262)*.9)+26*LN['n2'];
for i in np.unique(LN['I']):k=(LN['I']==i)&(LN['F']<1.1);PD[k]=PD[k].mean() if k.any() else 0
def micro(t,g):
    im=LN['n'].copy();m=(PD<g)&(LY>126);im[m]=LN['c'][m];e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
    e&=~m
    if g>10:im[e]=(255,214,120)
    return im
def lens(v,r=128,y0=214):
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-135,yy-y0);k=d>r;v[k]=(v[k]*.10+np.array([16,10,24])*.9).astype(np.uint8);v[(d>r-2)&(d<r+7)]=(30,24,40);v[(d>r+1)&(d<r+5)]=(176,186,204);v[(d>r+1)&(d<r+5)&(xx+yy<340)]=(236,242,250)
def big(im,key,i,x,y,al=1.,flip=False):d=W_[key][i];spr(im,d['im'],d['m'],x,y,flip,al)
DK=bgd('180a10 321420 542434 7c3a44 a85a54',9,(150,180,120));NIGHT=bgd('06141e 0c2432 143a4c 205668 347888',4,(150,230,120))
def build(t,a,b,n0,n1):return lp(n0,n1,cl((t-a)/(b-a)))
def frame(t):
    if t<c['she']:                                               # the patch goes on: red heat turns cool; the same moment a brick drops in the womb
        k=int(round(6*ss(t,.0,.26))) if t<.9 else int(round(6*(1-ss(t,.95,1.45))));im=her(t,k,t>=.27,ss(t,.30,1.05),1-ss(t,.35,1.3),lp(-.2,.7,ss(t,.5,1.1)) if t<c['how'] else .2,.0 if t<c['how'] else .5,bl=2.3<t<2.4)
        if .28<t<.8:
            q=(t-.28)/.5
            for j in(0,.18):cv2.circle(im,(int(PAT[0]),int(PAT[1])),int(24+150*max(0,q-j)),(214,250,255),2 if q<.6 else 1)
        window(im,t);dx,dy=shake(t-.28,6);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(156,262,1.14)),(c['how'],(156,256,1.20)),(c['she'],(196,190,1.62))]),(dx,dy,0))]);L_(v,t,.42,'works','HOT FLUSHES','GONE',BL);L_(v,t,'works','how','THE PATCH WORKS','',GO);L_(v,t,'how','she','HOW COULD IT','GIVE HER CANCER?',RED)
    elif t<c['wear']:
        a=c['she'];im=her(t,0,False,1.,0.,.3,.1,(0,0),4.9<t<5.0);v,p=view(im,*keys(t,[(a,(150,230,1.25)),(c['wear'],(146,206,1.5))]));u=ss(t,a+.2,a+.45);x=int(lp(290,218,u));q=1-.86*ss(t,c['ran']+.35,c['wear']-.25)
        v[66:262,x-4:x+36]=(20,14,28);v[70:258,x:x+32]=(38,52,72);v[70:258,x+3:x+6]=(110,140,166);v[58:70,x-8:x+40]=(20,14,28);v[60:68,x-6:x+38]=(214,220,228)
        for i in range(46):
            g=np.random.default_rng(i);yy=252-(i//3)*12
            if (i/46)<q:gold(v,x+7+(i%3)*9+math.sin(t*3+i),yy+math.sin(t*4+i*2),5)
        L_(v,t,'she','ran',"SHE'S 53",'',PK);L_(v,t,'ran','wear','HER OWN','OESTROGEN RAN LOW',GO)
    elif t<c['go']:
        a=c['wear'];im=her(t,0,True,1.,0.,.5)
        for i in range(12):
            u=((t-a)*.8+i/12)%1
            if (t-a)*.8+i/12<1:continue
            P=[(PAT[0],PAT[1]),(214,326),(205,280),(176,258),(140,300),(128,380)];s=u*(len(P)-1);j=min(len(P)-2,int(s));f=s-j;gold(im,lp(P[j][0],P[j+1][0],f)+3*math.sin(i*2+t*4),lp(P[j][1],P[j+1][1],f),5)
        v,p=view(im,*keys(t,[(a,(196,330,1.9)),(c['go'],(176,322,1.62))]));L_(v,t,'wear','go','NOW SHE WEARS IT','ON HER SKIN',GO)
    elif t<c['here']:
        a=c['go'];im=womb(t,.10,1);F=WB['fund'];v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['lin'],(150,236,1.3)),(c['here'],(140,F[1]+40,3.3))]));L_(v,t,'go','lin','INSIDE THE WOMB','',PK);L_(v,t,'lin','here','LOOK AT','ITS LINING',PK)
    elif t<c['years']:
        a=c['here'];n=1+ss(t,c['builds'],c['l1']-.1)*.0+cl((t-c['builds']-.05)/.75)+cl((t-c['l2']+.45)/.75);im=site(t,n,5);lay(im,t,84,top(n if n%1<.4 else int(n)+1)+4,.55) if t>c['builds']-.2 else man(im,'gwalk',int((t-a)*9)%8,lp(-20,84,cl((t-a)/1.6)),top(1)+3,'n')
        v,p=view(im,*keys(t,[(a,(120,250,1.35)),(c['builds'],(116,246,1.42)),(c['years'],(140,248,1.14))]));x,y=p(84 if t>c['builds']-.2 else lp(-20,84,cl((t-a)/1.6)),top(n)-168)
        score(v,n,t,a+.15);tag(v,x,max(74,y),'OESTROGEN',(188,120,10)) if t>a+.75 else None;L_(v,t,'here','builds','OESTROGEN','IS A BUILDER',GO);L_(v,t,'builds','l1','SO IT BUILDS','',GO);L_(v,t,'l1','l2','A LAYER','',GO);L_(v,t,'l2','years','AND ANOTHER','',GO)
    elif t<c['but']:                                             # her years of periods: the foreman comes each month
        a=c['years'];s=c['second'];st=c['stop'];th=c['then'];n=build(t,a,st-.1,3,5) if t<th else 5
        if t<th:
            im=site(t,n,4 if t<st else 0);yy=top(math.ceil(n))+4
            if t<st-.05:lay(im,t,52,yy,.5)
            else:man(im,'gidl',0,52,yy)
        else:                                                    # the old layers let go, cell by cell
            n=1;im=stack(1).copy();q=t-th-.12
            for r in range(4,0,-1):
                for i,(x,w,k,(A,m)) in enumerate(ROW[r]):
                    d=q-(i/16.)*.65-(4-r)*.13;y=top(r+1)
                    if d<=0:spr(im,A,m,x,y)
                    elif d<.9:spr(im,A,m,x+d*150,y-46*d+210*d*d,al=1-ss(d,.45,.9))
            yy=top(5-4*ss(t,th+.1,th+1.05))+4;man(im,'gidl',0,52,yy)
        if t>s:
            u=cl((t-s)/1.2);x=lp(330,244,u)
            if u<1:man(im,'bwalk',int((t-s)*10)%8,x,yy)
            else:man(im,'bstop',int(round(5*ss(t,st-.14,st+.05)*(1-ss(t,th+.9,th+1.3)))),244,yy)
        dx,dy=shake(t-st-.03,4);v,p=view(im,*[q_+w for q_,w in zip(keys(t,[(a,(150,250,1.14)),(st,(150,236,1.15)),(th,(150,236,1.13)),(c['but'],(150,256,1.14))]),(dx,dy,0))]);score(v,n if t<th else lp(5,1,ss(t,th+.1,th+1.2)),t)
        mo=int((t-a)/.55)%6
        if t<st-.1:u=ss(t,a+.05,a+.25);f=((t-a)/.55)%1;page(v,76,lp(-130,64,u),('MAY','JUNE','JULY','AUG','SEPT','OCT')[mo],lambda i:i<f*28,(222,160,60))
        if t>st:tag(v,p(232,0)[0],78,'PROGESTERONE',(40,96,196)) if t>c['prog'] else tag(v,p(182,0)[0],78,'STOP',(206,40,54))
        L_(v,t,'years','second','IN HER YEARS','OF PERIODS',PK);L_(v,t,'second',st,'EVERY MONTH A','SECOND HORMONE',BL);L_(v,t,st,'prog','SAID: STOP','',BL);L_(v,t,'prog','then','PROGESTERONE','',BL);L_(v,t,'then','but','THE OLD LAYER','IS CLEARED AWAY',PK)
    elif t<c['crowd']:                                           # now: builders only
        a=c['but'];b=c['nob'];m=c['month'];n=1+cl((t-a-.3)/1.)+.9*cl((t-b)/1.1)if t<m else lp(2.9,10.,cl((t-m)/(c['crowd']-m)));im=site(t,n,12 if t>a+.2 else 0);g=math.ceil(n);yy=top(n)+3
        if b-.1<t<m:outline(W_['bstop'][5]['m'],t,(150,206,255),im,226-77,yy-172)
        for j,(x,fl,ph) in enumerate(((46,False,0),(140,False,.35),(258,True,.7))):
            if j==0 or (j==1 and b-.2<t<m) or (j==2 and t>m-.05):lay(im,t,x,yy,.5 if t<m else .4,ph,fl,'n' if n<5 else 'c')
        v,p=view(im,*keys(t,[(a,(150,240,1.12)),(b,(146,236,1.2)),(m,(150,240,1.13)),(c['crowd'],(150,214,1.13))]));score(v,n,t)
        if t<b:
            u=ss(t,a,a+.2);cx=135;cy=int(lp(-40,112,u));cv2.rectangle(v,(cx-37,cy-33),(cx+41,cy+39),(14,8,20),-1);cv2.rectangle(v,(cx-38,cy-36),(cx+38,cy+36),(24,16,34),-1);cv2.rectangle(v,(cx-36,cy-34),(cx+36,cy+34),(206,230,240),-1);cv2.rectangle(v,(cx-24,cy-22),(cx+24,cy+22),(248,214,110),-1);cv2.line(v,(cx-32,cy-20),(cx-16,cy-32),(255,255,255),3);cv2.line(v,(cx-18,cy+4),(cx+6,cy-18),(255,240,186),3)
            for i in range(9):q=(t*1.6+i/9)%1;gold(v,cx-22+(i*17)%46,cy+34+q*90,4)
            tag(v,cx,cy+52,'THE PATCH',(120,70,20)) if 0 else None
        if t>m:
            f=(t-m)/.27;page(v,72,62,'MONTH %d'%(1+int(f)),lambda i:i<(f%1)*28,(222,160,60))
        L_(v,t,'but','nob','THE PATCH BRINGS','ONLY THE BUILDER',GO);L_(v,t,'nob','month','NOBODY','SAYS STOP',RED);L_(v,t,'month','thick','MONTH AFTER','MONTH',GO);L_(v,t,'thick','crowd','THE LINING','GETS THICKER',RED)
    elif t<c['vil']:
        a=c['crowd'];s=c['str'];o=c['over'];g=lp(0,58,ss(t,s-.05,o)) +lp(0,190,ss(t,o,c['vil']-.15));v,p=view(micro(t,g),*keys(t,[(a,(70,170,1.5)),(a+.9,(160,232,1.62)),(o,(172,254,1.95)),(c['vil'],(160,256,1.2))]));lens(v)
        n=lp(10,12,ss(t,a,o));score(v,n,t);L_(v,t,'crowd','str','THE CELLS','CROWD TOGETHER',PK);L_(v,t,'str','over','SOME TURN','STRANGE',(170,120,230));L_(v,t,'over','bec','AND OVER YEARS','',RED);L_(v,t,'bec','vil','THAT CAN BECOME','CANCER',RED)
    elif t<c['if_']:
        a=c['vil'];b=c['send'];im=DK.copy()
        if t>b:outline(W_['bbig'][4]['m'],t,(150,206,255),im,104,70)
        x=lp(0,-64,ss(t,b-.05,b+.35));big(im,'gbig',0,x,90+int(round(1.4*math.sin(t*2.4))));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,240,1.2)),(c['if_'],(150,240,1.13))]))
        if t<b:
            bx=card(v,t-a-.05,'OESTROGEN IS','THE VILLAIN',330)
            if t>c['isnt']:cross(v,t-c['isnt'],*bx)
        L_(v,t,'send','if_','THE PROBLEM IS','SENDING IT ALONE',RED)
    elif t<c['pgn']:
        a=c['if_'];b=c['part'];q=ss(t,b,c['pgn']);im=womb(t,lp(.85,.22,q),1,ss(t,b-.1,b+.2));v,p=view(im,*keys(t,[(a,(150,246,1.12)),(b,(150,226,1.4)),(c['pgn'],(150,226,1.5))]));score(v,lp(10,3,q),t);L_(v,t,'if_','part','STILL HAS','HER WOMB?',PK);L_(v,t,'part','pgn','IT NEEDS','A PARTNER',BL)
    elif t<c['after']:
        a=c['pgn'];b=c['two'];e=c['every'];n=3;im=site(t,n,3);yy=top(3)+4;man(im,'gidl',0,54,yy);man(im,'bstop',int(round(5*ss(t,a+.1,a+.4))),246,yy);v,p=view(im,*keys(t,[(a,(150,240,1.3)),(b,(150,238,1.13)),(c['after'],(150,240,1.16))]));score(v,lp(3,3,0),t)
        if t<b:tag(v,p(212,0)[0],76,'PROGESTOGEN',(40,96,196))
        else:
            q=(t-b-.1)/.65;f=ss(t,e+.02,e+.35);page(v,72,lp(-130,62,ss(t,b-.02,b+.14)),'MONTHLY' if t<e else 'EVERY DAY',lambda i:(i>=14 and (i-14)<q*14) or i<f*14,(64,136,236),hc=(40,96,196))
        L_(v,t,'pgn','two','A PROGESTOGEN','SAYS STOP',BL);L_(v,t,'two','every','ABOUT TWO WEEKS','EACH MONTH',BL);L_(v,t,'every','after','OR EVERY DAY','',BL)
    elif t<c['bleed']:                                           # womb removed: gold alone, nothing to build
        a=c['after'];b=c['alone'];nl=c['nol'];im=NIGHT.copy();k=ss(t,a+.35,a+.95)
        if k<1:q=womb(t,.2,.0,0,NIGHT);m=(BB>k);im[m]=q[m]
        if k>0:outline(WB['im'][0][...,3]>0,t,(176,232,236),im,0,0)
        if t>b-.1:
            for i in range(10):g=np.random.default_rng(i);u=(t*.22+g.random())%1;gold(im,g.uniform(14,286),540-u*560,5)
            y=lp(540,214,ss(t,b-.1,b+.3));d=W_['gshr'][int(round(4*ss(t,nl,nl+.3)))];spr(im,d['im'],d['m'],35,y)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,250,1.14)),(nl,(150,290,1.3)),(c['bleed'],(150,286,1.4))]));score(v,lp(3,0,k),t)
        if t>a+.9 and t<nl:tag(v,135,78,'WOMB REMOVED',(40,96,110))
        L_(v,t,'after','alone','AFTER A TOTAL','HYSTERECTOMY',PK);L_(v,t,'alone','nol','OESTROGEN ALONE','USUALLY ENOUGH',GO);L_(v,t,'nol','noth','NO LINING','',(120,220,220));L_(v,t,'noth','bleed','NOTHING','TO BUILD',(120,220,220))
    elif t<c['same']:                                            # an unexpected drop on the calendar
        a=c['bleed'];b=c['chk'];v=view(DK,150,250,1.15+.03*(t-a))[0];z=np.zeros((130,140,3),np.uint8);z[:]=(1,2,3);page(z,6,6,'APRIL',lambda i:False,(0,0,0));m=~(z==(1,2,3)).all(-1);Z=cv2.resize(z,None,fx=1.75,fy=1.75,interpolation=0);M=cv2.resize(m.astype(np.uint8),None,fx=1.75,fy=1.75,interpolation=0)>0;y0=lp(-240,86,ss(t,a-.05,a+.2));spr(v,Z,M,14,y0)
        u=cl((t-a-.25)/.3);dd=DRP;w=dd.shape[1]
        cxd,cyd=14+1.75*(6+8+4*16+6),86+1.75*(6+33+19+7)
        if u>0:
            if u<1:spr(v,dd[...,:3],dd[...,3]>0,cxd-w/2,lp(-90,cyd-70,u*u))
            else:q=ss(t,a+.55,a+.7);cv2.circle(v,(int(cxd),int(cyd)),int(3+9*q),(120,10,26),-1);cv2.circle(v,(int(cxd),int(cyd)),int(1+8*q),(206,30,48),-1);cv2.circle(v,(int(cxd)-3,int(cyd)-3),2,(255,170,170),-1)
        if t>b:
            q=ss(t,b,b+.25);r=int(lp(90,30,q));cv2.circle(v,(int(cxd),int(cyd)),r,(20,12,26),7);cv2.circle(v,(int(cxd),int(cyd)),r,(250,206,84),4);k=ss(t,b+.05,b+.2)
            if k>=1:cv2.line(v,(int(cxd)+22,int(cyd)+22),(int(cxd)+52,int(cyd)+54),(20,12,26),13);cv2.line(v,(int(cxd)+23,int(cyd)+23),(int(cxd)+51,int(cyd)+53),(190,120,50),8)
        L_(v,t,'bleed','chk','UNEXPECTED','BLEEDING?',RED);L_(v,t,'chk','same','GET IT','CHECKED',(110,210,160))
    elif t<c['now']:
        a=c['same'];k=int(round(6*(ss(t,a-.05,a+.25))));v,p=view(her(t,k,True,1.,0.,.7),*keys(t,[(a,(196,330,1.7)),(c['now'],(180,300,1.5))]));L_(v,t,'same','now','SAME PATCH','',GO)
    elif t<LOOP:
        a=c['now'];im=site(t,3,4);yy=top(3)+4;x=lp(330,214,cl((t-a)/.7));man(im,'gidl',0,76,yy)
        if t<a+.7:man(im,'bwalk',int((t-a)*11)%8,x,yy)
        else:man(im,'bstop',int(round(5*ss(t,c['boss']-.05,c['boss']+.2))),214,yy)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(LOOP,(150,232,1.34))]));score(v,3,t);L_(v,t,'now',LOOP,'NOW THE BUILDER','HAS A BOSS',BL)
    else:
        im=her(t,0,False,0,1.,-.2);window(im,-1);v,p=view(im,156,262,1.14)
    return cuts(v,t,C|dict(loop=LOOP),['she','wear','go','here','years','but','crowd','vil','if_','pgn','after','bleed','same','now','loop'])
if __name__=='__main__':main('busybuilder',frame,DUR,sys.argv)
