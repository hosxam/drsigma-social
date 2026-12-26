"""drawing for shyneedle: gauge, day ring, 24 h chart, streets, insides"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,os
ME='/home/claude/px/vid/shyneedle/';V='/home/claude/px/vid/'
G=lambda p:pickle.load(open(p,'rb'))
A=lambda n:G(ME+f'a/{n}.pkl') if os.path.exists(ME+f'a/{n}.pkl') else G(ME+f'a/{n}_t.pkl')
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W];VX,VY=np.meshgrid(np.arange(VW),np.arange(VH));TV=TL[:VH,:VW]
CL,HO,BU,H2,WK,WC,DE,KI,WA,SL,PR,VE,BI=[A(n) for n in('clin','home','bust','home2','walkin','wcl','desk','kit','walk','sleep','props','ves','bin')]
HD=G(V+'smokealarm/a/head.pkl');AD=G(V+'smokealarm/a/adr.pkl');HR=G(V+'sofastairs/a/heart.pkl')
INK=(14,10,22);GRN=(70,225,150);RDC=(255,64,78);AMB=(255,190,70);CYN=(50,150,220)
def C2(im,x,y,r,c,w=-1):cv2.circle(im,(int(round(x)),int(round(y))),int(round(r)),c,w)
def ln(im,a,b,c,w=1):cv2.line(im,(int(round(a[0])),int(round(a[1]))),(int(round(b[0])),int(round(b[1]))),c,w)
# ---------------------------------------------------------------- the gauge (no numbers): needle 0..1
_gc={}
def gface(R):
    if R in _gc:return _gc[R]
    n=2*R+13;c=n//2;yy,xx=np.mgrid[0:n,0:n];x,y=xx-c,yy-c;d=np.hypot(x,y);b=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n];im=np.zeros((n,n,3),np.uint8);li=np.clip(.5-(x+y)/(2.6*R),0,1);w=max(4,R*.15)
    m=d<R+4;im[m]=INK;k=d<R+2;im[k]=ramp(np.clip(.1+.9*li,0,.99),hx('1c2436 38445c 64748e 94a4b8 c4d0dc eef4f8 ffffff'),.9)[k];k=d<R+2-w*.55;im[k]=ramp(np.clip(1-li,0,.99),hx('1c2436 38445c 64748e 94a4b8 c4d0dc'),.9)[k];k=d<R+1-w;im[k]=INK
    r=R-w;k=d<r-.5;im[k]=ramp(np.clip(.98-.35*(1-li)-.25*np.clip((d-r*.8)/(r*.2),0,1),0,.99),hx('8a7c74 bcae9e dccfba f0e6d2 fbf5e6'),.9)[k]
    a=(np.degrees(np.arctan2(x,-y))+130)/260;q=(d<r*.90)&(d>r*.68)&(a>=0)&(a<=1);cols=np.array([(46,176,124),(46,176,124),(120,200,90),(248,196,60),(240,120,50),(216,40,58),(180,20,50)]);im[q]=cols[np.clip((a*7+(b-.5)*.8).astype(int),0,6)][q];e=(d<r*.90)&(d>r*.90-1.5)&(a>=0)&(a<=1);im[e]=INK
    for i in range(21):
        g=math.radians(-130+13*i);l=.50 if i%5==0 else .60;ln(im,(c+math.sin(g)*r*.68,c-math.cos(g)*r*.68),(c+math.sin(g)*r*l,c-math.cos(g)*r*l),INK,2 if i%5==0 and R>30 else 1)
    if R>30:   # small heart printed on the face
        s=r*.11;hy=c+r*.52;q=(((xx-c)/s)**2+((-(yy-hy))/s)**2-1)**3-((xx-c)/s)**2*(-(yy-hy)/s)**3<0;im[q]=(206,44,62)
    _gc[R]=(im,m,c);return _gc[R]
def gauge(im,x,y,R,v,t=0.):
    f,m,c=gface(int(R));x,y=int(round(x)),int(round(y));h,w=im.shape[:2];y0,x0=y-c,x-c;a,b=max(0,y0),max(0,x0);e,g=min(h,y0+f.shape[0]),min(w,x0+f.shape[1])
    if e<=a or g<=b:return
    k=m[a-y0:e-y0,b-x0:g-x0];im[a:e,b:g][k]=f[a-y0:e-y0,b-x0:g-x0][k];r=R*.80;q=math.radians(-130+260*float(np.clip(v,-.02,1.02)));s,co=math.sin(q),math.cos(q);W_=max(1.5,R*.055)
    P=lambda dx,dy:np.array([[x+s*r*.86+dx,y-co*r*.86+dy],[x+co*W_-s*r*.22+dx,y+s*W_+co*r*.22+dy],[x-co*W_-s*r*.22+dx,y-s*W_+co*r*.22+dy]]).round().astype(np.int32)
    cv2.fillPoly(im,[P(R*.05,R*.07)],(150,136,124));cv2.fillPoly(im,[P(0,0)],(210,24,48));cv2.polylines(im,[P(0,0)],True,(60,6,20),1);C2(im,x,y,R*.12,INK);C2(im,x,y,R*.085,(190,200,212));C2(im,x-R*.03,y-R*.03,R*.03,(255,255,255))
    if R>30:   # glass glint
        yy,xx=np.mgrid[a:e,b:g];d=np.hypot(xx-x,yy-y);k=(d<r*.99)&(np.abs((xx-x)+(yy-y)+R*.62)<R*.10)&(np.tile(B8+.5,(H//8+1,W//8+1))[a:e,b:g]<.42);im[a:e,b:g][k]=(255,255,255)
def hose(im,a,b,sag=26):
    P=np.array(bez([a,(a[0]-22,a[1]-10),(b[0]-34,b[1]+sag+20),(b[0],b[1])],26)).round().astype(np.int32)
    for c,w in(((8,8,16),6),((44,48,66),4)):cv2.polylines(im,[P],False,c,w)
    cv2.polylines(im,[P-[1,1]],False,(120,128,152),1)
def rig(im,o,v,t,at=(112,82),R=42):hose(im,(o['cuf'][0]-3,o['cuf'][1]-4),(at[0],at[1]+R+3));gauge(im,at[0],at[1],R,v,t);return im
def hud(v,val,t,x=46,y=62,R=31):gauge(v,x,y,R,val+.008*math.sin(t*37)*(val>.6),t)
def rng_(im,x,y,q,col,r1=60):
    if 0<q<1:C2(im,x,y,4+r1*q,INK,4);C2(im,x,y,4+r1*q,col,2)
def motes(im,t,col=(255,240,200),n=14,seed=3):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,W)+8*math.sin(t*.8+i))%W;y=(r.uniform(30,470)-t*r.uniform(4,11))%480
        if math.sin(t*2+i*1.7)>-.2:im[int(y),int(x)]=col
def idle(L,t,bl=2):   # breathing frames with a blink
    return L[bl] if len(L)>bl and t%2.7>2.58 else L[int(t*1.3)%min(2,len(L))]
# ---------------------------------------------------------------- the day as a ring
_sk=hx('0a0c2a 141a48 26306e 4a4a96 8a5ea6 e07c8a fbb072 fcd890 a8dcf0 70c0ec 58b0ea')
def skyc(h):   # hour -> colour index 0..1
    return np.interp(h,[0,4.5,6,7.2,9,12,16,17.6,18.8,20,24],[0,.12,.50,.72,.90,.99,.90,.70,.48,.15,0])
RBG=bgd('08081e 0e1030 161a46 20265c 2c3474',9,(150,250,130))
def thumb(src,cx,cy,z,w,h):v,_=view(src,cx,cy,z);return v[VH//2-h//2:VH//2-h//2+h,VW//2-w//2:VW//2-w//2+w]
def polar(im,x,y,w,h,src,tick=0.,t=0.):
    P=src;x0,y0=int(x-w//2),int(y-h//2);im[y0-7:y0+h+19,x0-7+3:x0+w+10]=(6,6,14);im[y0-9:y0+h+16,x0-9:x0+w+9]=INK;im[y0-7:y0+h+14,x0-7:x0+w+7]=(246,240,226);im[y0:y0+h,x0:x0+w]=P
    if tick>0:
        q=[(x-14,y+h/2+1),(x-4,y+h/2+11),(x+17,y+h/2-14)];n=cl(tick*2);m_=cl(tick*2-1)
        for c,wd in((INK,9),((30,170,100),5)):
            ln(im,q[0],(lp(q[0][0],q[1][0],n),lp(q[0][1],q[1][1],n)),c,wd)
            if m_>0:ln(im,q[1],(lp(q[1][0],q[2][0],m_),lp(q[1][1],q[2][1],m_)),c,wd)
def ring(t,x,y,R,cur=0.,glow=1.,wd=.24):
    """24 hours round a clock, midnight at the top. two minutes = a hair. cur = how far the day's curve is drawn"""
    im=RBG.copy();dx,dy=X-x,Y-y;d=np.hypot(dx,dy);a=(np.arctan2(dx,-dy)/(2*np.pi))%1;h=a*24;r0=R*(1-wd);k=(d<R+5)&(d>r0-5);im[k]=INK;k=(d<R+3)&(d>r0-3);im[k]=(214,220,232);k=(d<R)&(d>r0);sh=skyc(h);im[k]=ramp(np.clip(sh-.03+.04*np.sin(d*.6),0,.99),_sk,1.)[k]
    for i in range(24):
        g=i*math.pi/12;l=(5 if i%6 else 10)*R/110.;ln(im,(x+math.sin(g)*(r0-5),y-math.cos(g)*(r0-5)),(x+math.sin(g)*(r0-5-l),y-math.cos(g)*(r0-5-l)),(214,220,232),2 if i%6==0 else 1)
    r=np.random.default_rng(2)
    for i in range(46):   # stars in the night part, sun at noon, moon at midnight
        g=r.uniform(-.21,.21)*2*math.pi;q=r.uniform(r0+4,R-4);u,w=int(x+math.sin(g)*q),int(y-math.cos(g)*q)
        if 0<=u<W and 0<=w<H and math.sin(t*3+i)>-.5:im[w,u]=(240,244,255)
    m=(R+r0)/2;s=R*wd*.27;C2(im,x,y+m,s+2,(250,150,50));C2(im,x,y+m,s,(255,226,110))
    k=(np.hypot(X-x,Y-(y-m))<s)&(np.hypot(X-x-s*.5,Y-(y-m)+s*.25)>s*.85);im[k]=(250,246,220)
    # the visit at ten in the morning
    g=2*math.pi*10/24;hw=max(1.1,R*2*math.pi*2/1440/2);u=dx*math.cos(g)+dy*math.sin(g);z=dx*math.sin(g)-dy*math.cos(g);k=(np.abs(u)<hw+1.6)&(z>r0-9)&(z<R+9);im[k]=INK;k=(np.abs(u)<hw+.3)&(z>r0-7)&(z<R+7);im[k]=(255,40,70) if glow>.3 else (200,60,80)
    if cur>0:
        n=200;P=[]
        for i in range(int(n*cur)):
            hh=(10+24*i/n)%24;q=lp(r0*.40,r0*.92,min(1,bpv(hh,0)+.62*math.exp(-((24*i/n-.35)/.28)**2)));gg=hh*math.pi/12;P.append((x+math.sin(gg)*q,y-math.cos(gg)*q))
        if len(P)>2:
            P_=np.array(P).round().astype(np.int32)
            for c,w in((INK,6),((90,235,170),3)):cv2.polylines(im,[P_],False,c,w)
            for i in range(0,len(P),7):C2(im,*P[i],3,INK);C2(im,*P[i],2,(255,255,255))
            C2(im,*P[-1],4,(255,240,140))
    return im
def bpv(h,hi):
    """shape of a day's pressure 0..1 (no units): dips at night; hi = the high version"""
    b=.42+.10*math.sin((h-9)*.8)+.05*math.sin(h*2.9)+.035*math.sin(h*6.1);n=float(np.interp(h,[0,5,7,21,23,24],[1,1,0,0,1,1]));b=lp(b,.16+.03*math.sin(h*3),n);return b*.62+.02+hi*.42
def chart(v,x,y,w,h,q,hi,t,h0=8.,title=True):
    """a day and a night drawn as a curve; line between normal and high; readings every 30 min by day, fewer at night"""
    v[y-4:y+h+5,x-4:x+w+5]=(6,6,14);v[y-2:y+h+2,x-2:x+w+2]=(226,230,238);xx=np.arange(w);hh=h0+xx/w*24;s=ramp(np.repeat(np.clip(skyc(hh%24)*.55,0,.99)[None],h,0),hx('0a0c2a 121640 1c2458 2c3a7a 3c5a9e 4a7cb8'),1.);v[y:y+h,x:x+w]=s;L=int(h*.38);yy=np.arange(h)[:,None];k=(yy<L)&(TV[:h,:w]<.30);v[y:y+h,x:x+w][k]=(190,40,66)
    for i in range(x,x+w,10):v[y+L:y+L+2,i:i+6]=(255,214,120)
    r=np.random.default_rng(1)
    for i in range(30):
        u=int(r.uniform(0,w));g=(h0+u/w*24)%24
        if g>20 or g<5:v[y+int(r.uniform(2,h-3)),x+u]=(230,236,255)
    P=[(x+u,y+h-3-(h-8)*bpv((h0+u/w*24)%24,hi)) for u in range(0,max(1,int(w*q)),2)]
    if len(P)>1:
        for c,wd in((INK,5),(RDC if hi else (90,235,170),3)):cv2.polylines(v,[np.array(P).round().astype(np.int32)],False,c,wd)
        u=0.
        while u<w*q:
            g=(h0+u/w*24)%24;b=y+h-3-(h-8)*bpv(g,hi);C2(v,x+u,b,3 if h>120 else 2,(255,255,255));u+=(w/24.)*(.66 if 7<=g<22 else 1.3)
        C2(v,*P[-1],5,INK);C2(v,*P[-1],3,(255,240,140))
    if title:txt(v,(x+5,y+h-14),'DAY',SK,(255,236,170),'lm');txt(v,(x+w-52,y+h-14),'NIGHT',SK,(200,214,255),'lm');txt(v,(x+w-5,y+9),'HIGH',SK,(255,210,210),'rm')
# ---------------------------------------------------------------- outdoors
def _strip(kind):
    L=900;im=np.zeros((H,L,3),np.uint8);r=np.random.default_rng(4 if kind=='st' else 9);xx,yy=np.meshgrid(np.arange(L),np.arange(H));b=np.tile(B8+.5,(H//8+1,L//8+1))[:H,:L];m=np.zeros((H,L),bool);I=Image.fromarray(im);d=ImageDraw.Draw(I);M=Image.new('L',(L,H));e=ImageDraw.Draw(M);R=lambda q,c,o=INK:(d.rectangle(q,fill=c,outline=o),e.rectangle(q,fill=255))
    if kind=='st':
        x=0
        while x<L-60:
            w=int(r.integers(70,120));w=min(w,L-1-x);h=int(r.integers(190,320));c=[(228,150,120),(236,196,140),(150,176,206),(206,140,160),(140,190,180)][int(r.integers(5))];R((x,400-h,x+w,400),c);R((x,400-h,x+w,400-h+7),tuple(min(255,q+30) for q in c))
            for wy in range(400-h+20,330,34):
                for wx in range(x+10,x+w-18,24):R((wx,wy,wx+13,wy+20),(60,96,140));d.line((wx+2,wy+18,wx+9,wy+3),fill=(150,200,230))
            for i in range(x+6,x+w-10,12):R((i,340,i+11,352),(236,90,80) if (i//12)%2 else (250,240,226))
            R((x+12,356,x+w-12,400),(50,70,100));x+=w+int(r.integers(2,14))
    else:
        for i in range(9):
            x=int(40+i*98+r.integers(-14,14));h=int(r.integers(150,215))
            for k_ in range(h):u=x+int(9*math.sin(k_/h*1.6));w=5-int(3*k_/h);d.line((u-w,400-k_,u+w,400-k_),fill=(150,104,80) if (k_//6)%2 else (112,72,62));e.line((u-w,400-k_,u+w,400-k_),fill=255)
            u=x+9
            for a in np.linspace(-2.9,.0,9):
                P=[(u+math.cos(a)*s*62,400-h+math.sin(a)*s*44+s*s*46) for s in np.linspace(0,1,12)]
                for (p,q) in zip(P,P[1:]):
                    d.line((*p,*q),fill=(20,96,70),width=7);e.line((*p,*q),fill=255,width=7);d.line((p[0],p[1]-1,q[0],q[1]-1),fill=(70,176,104),width=2)
        for i in range(0,L,26):
            w=int(r.integers(16,30));h=int(r.integers(14,34));d.ellipse((i-w,400-h,i+w,400+h),fill=(28,112,78) if (i//26)%2 else (44,140,88),outline=INK);e.ellipse((i-w,400-h,i+w,400+h),fill=255)
    im=np.array(I);m=np.array(M)>0;n=cv2.resize(r.standard_normal((H//4,L//4)).astype(np.float32),(L,H));k=m&(b<.30+.15*n);im[k]=(im[k]*.82).astype(np.uint8);return im,m
STR={k:_strip(k) for k in('st','pk')}
SKY=[ramp(np.clip(.96-Y/760.-.03*noise(H,W,14,3),0,.99),hx(p),.95) for p in('fbe6b0 c4e4ec 94d2ee 6abcea 48a2de','ffe9b8 ffd49a fbb48c e88a96 a86aa8')]
def street(kind,t,spd=95):
    im=SKY[0 if kind=='st' else 1].copy();s,m=STR[kind];L=s.shape[1];o=int(t*spd)%L;ix=(np.arange(W)+o)%L;k=m[:,ix]
    if kind=='pk':q=(Y>300)&(Y<400);im[q]=ramp(np.clip(.5+.3*np.sin(Y*1.1+np.sin(X*.13+t*2)*2)+.1*np.sin(X*.4+t*3),0,.99),hx('2a5c94 3a7cb0 5aa2c8 f0c090'),.8)[q];C2(im,214,262,30,(255,236,150));im[q&(np.abs(X-214)<26)&(np.sin(Y*1.3+t*4)>.2)]=(255,224,150)
    im[k]=s[:,ix][k];q=Y>=400;im[q]=ramp(np.clip(.62-.002*(Y-400)+.05*np.sin((X+o)*.05),0,.99),hx('4a4a66 6e6c84 9896a4 beb8bc dcd2cc') if kind=='st' else hx('5e3c4e 8a5a5c b4806c d8a884 f0d0a4'),.9)[q];im[(Y>=400)&(Y<403)]=INK;k=(Y>403)&(((X+o)%74)<2);im[k]=(im[k]*.7).astype(np.uint8);return im
def walker(t,kind,bg=None,x=146,y=313):
    im=street(kind,t) if bg is None else bg;d=WA['f'][int(t*12)%len(WA['f'])];q=(((X-x)/44.)**2+((Y-477)/6.)**2<1)&(TL<.7);im[q]=(im[q]*.5).astype(np.uint8);put(im,d['im'],d['m'],x,y);return im
# her window: evening traffic
def traffic(im,m,t):
    y0=np.nonzero(m.any(1))[0];y0,y1=y0.min(),y0.max();u=(Y-y0)/(y1-y0+1.);a=ramp(np.clip(.98-1.0*u,0,.99),hx('f8a868 e4788a 9c5a9e 54488e 2c3270'),.95);r=np.random.default_rng(6);x=0
    while x<W:
        w=int(r.integers(18,40));h=int((y1-y0)*r.uniform(.25,.62));q=(X>=x)&(X<x+w-2)&(Y>y1-26-h);a[q]=(38,34,78);q&=((X-x)%6==3)&((Y-y1+h)%8<2)&(np.random.default_rng(x).random(X.shape)<.55);a[q]=(255,214,120);x+=w
    a[Y>y1-26]=(30,28,52)
    for j,(yy,s,c) in enumerate(((y1-19,-70,(255,246,200)),(y1-9,52,(255,60,60)))):
        for i in range(9):
            x=int((i*41+t*s+j*17)%(W+30))-15;q=(np.abs(X-x)<13)&(np.abs(Y-yy)<4);a[q]=[(70,90,140),(140,60,80),(90,96,110)][i%3];q=(np.abs(X-x)<7)&(np.abs(Y-yy+5)<3);a[q]=(120,160,200);q=(np.abs(X-(x+(12 if s>0 else -12)))<3)&(np.abs(Y-yy)<2);a[q]=(255,250,210);q=(np.abs(X-(x-(12 if s>0 else -12)))<2)&(np.abs(Y-yy)<2);a[q]=(255,50,60)
    im[m]=a[m];return im
# ---------------------------------------------------------------- inside him
BK1=bgd('04061a 0a1030 101c4a 1a2c68 284488',5,(170,200,140));BK2=bgd('0c0420 1a0a38 2c1454 42206e 5c3088',7,(130,160,140));BK3=bgd('16040e 2c0a1a 48122a 681c3a 8a2c4c',8,(100,300,150))
_g=ramp(np.clip(HD['v']*1.02,0,.99),hx('081634 0e2450 163872 205296 3072b8 4c98d4 84c4ec'),.9);HG=bgd('080414 120a28 1e1240 2e1c5a 402a74',3,(150,240,140));HG[HD['m']]=_g[HD['m']];HG[HD['e']&HD['m']]=(6,10,28);_b=HD['brain'];_o=cv2.dilate(_b['m'].astype(np.uint8),np.ones((3,3)))>0;HG[_o]=(6,4,20);HG[_b['m']]=np.clip(_b['im'][_b['m']]*np.array([.82,.70,.90]),0,255).astype(np.uint8)
def threat(t,q):
    im=HG.copy();x,y=HD['pt'];b=.5+.5*math.sin(t*11);d=np.hypot(X-x,Y-y);k=_b['m']&(TL<q*(.35+.5*b)*np.clip(1.15-d/75,0,1));im[k]=np.clip(im[k]*.55+np.array([255,120,40])*.5,0,255).astype(np.uint8);a=HD['amy']['m'];k=cv2.dilate(a.astype(np.uint8),np.ones((5,5)))>0;im[k]=(40,6,16);im[a]=(255,226,120) if q>.3 else (220,120,70)
    for i in range(3):rng_(im,x,y,(q*1.4-.2-i*.28),(255,190,90),70)
    if q>.3:   # the signal runs down the cord
        P=[(x-14,y+30),(118,288),(104,360),(96,440),(92,519)]
        for i in range(9):
            u=(t*1.6+i/9)%1*3.999;j=int(u);f=u-j;a_,b_=P[j],P[j+1];C2(im,lp(a_[0],b_[0],f),lp(a_[1],b_[1],f),3,(120,40,10));C2(im,lp(a_[0],b_[0],f),lp(a_[1],b_[1],f),2,(255,226,120))
    return im
_ab=BK2.copy();_ab[cv2.dilate(AD['base']['m'].astype(np.uint8),np.ones((3,3)))>0]=(10,4,18);_ab[AD['base']['m']]=AD['base']['im'][AD['base']['m']]
VN_=np.array(list(AD['vein'])+[AD['vein2'][0]],float)
def adren(t,q):
    im=_ab.copy();m=AD['adm'];g=.5+.5*math.sin(t*12);k=m&(TL<.55*g*q);im[k]=(255,240,170);r=np.random.default_rng(5);gx,gy=AD['vein'][0]
    for i in range(60):   # small gold drops: out of the gland into its vein, and off with the blood
        a=r.uniform(0,1);u=(t*.9+a)%1;s=r.uniform(-1,1)
        if u>q*1.3:continue
        if u<.3:x,y=lp(gx+18+r.uniform(-14,34),gx,u/.3),lp(gy-6+r.uniform(-16,22),gy,u/.3)
        else:
            f=(u-.3)/.7*(len(VN_)-1.001);j=int(f);x,y=VN_[j]*(1-f+j)+VN_[j+1]*(f-j);x+=s*4;y+=s*4
        C2(im,x,y,3,(90,44,4));C2(im,x,y,2,(255,214,70));C2(im,x-1,y-1,0,(255,255,230))
    return im
def hrt(ph,amp,t):
    im=BK1.copy();i=int((ph%1)*16)%16;a,m=HR['beat'][i][:2];s=1.02+.05*amp*math.exp(-((ph%1)*6))
    fd=np.clip((np.arange(m.shape[0])-345)/70.,0,1)[:,None];b=np.tile(B8+.5,(60,40))[:m.shape[0],:m.shape[1]];mm=m&(b>=fd)
    for j in range(2):rng_(im,150,250,((ph%1)*1.1-j*.18),(255,90,90) if amp>.5 else (90,120,190),150)
    put(im,np.full_like(a,8),cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0,150,282,s);put(im,a,mm,150,282,s);return im
def vessel(t,k,ph=0.):
    im=BK3.copy();n=len(VE['f']);d=VE['f'][int(round(cl(k)*(n-1)))]
    im[d['m']]=d['im'][d['m']];l=d['lum'];mx,my=VE['mouth'];r=np.random.default_rng(3);lay=im.copy();ns=int(lp(20,8,k))   # red cells leave the mouth
    for i in range(ns):
        u=(t*lp(1.5,.8,k)+r.uniform())%1;rr=lp(38,14,k)*r.uniform(-1,1);x=mx+34-u*150+rr*.3;y=my-6+u*52+rr*(.7+.5*u);s=lp(4,10,u);a=r.uniform(0,3)+t*2
        cv2.ellipse(lay,(int(x),int(y)),(int(s)+1,int(s*.68)+1),math.degrees(a),0,360,(60,4,14),-1);cv2.ellipse(lay,(int(x),int(y)),(int(s),int(s*.62)),math.degrees(a),0,360,(214,40,48),-1);cv2.ellipse(lay,(int(x),int(y)),(max(1,int(s*.45)),max(1,int(s*.25))),math.degrees(a),0,360,(150,20,34),-1);C2(lay,x-s*.4,y-s*.3,max(0,s*.14),(255,170,150))
    f=l|~d['m'];im[f]=lay[f];q=(X<mx-2)&~l&(lay!=im).any(-1);im[q]=lay[q]
    return im
_s=open(V+'quietstones/scen.py').read();_s=_s[_s.index('def entrance():'):_s.index('def flag(')];n20,n2,n6,n1=noise(H,W,20,1),noise(H,W,2,2),noise(H,W,6,3),noise(H,W,1,4);exec(_s)
