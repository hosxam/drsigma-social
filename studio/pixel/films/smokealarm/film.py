import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/smokealarm"]
from facem import *
import kit,functools
noise=functools.lru_cache(64)(noise);_b=kit._b
C,DUR=cues('smokealarm',dict(lips=('his lips',0,-.08),tests=('and every',0,-.10),so=('so whats',0,-.08),house=('picture a',0,-.10),smoke=('no smoke',0,-.08),fire=('no fire',0,-.08),alarm=('and the',0,-.10),goes=('goes off',0,0),loud=('as loud',0,-.10),brain=('thats his',0,-.08),fear=('the fear',0,-.08),fired=('fired by',0,0),
    adr=('adrenaline pours',0,-.12),races=('the heart',0,-.08),sweats=('he sweats',0,-.08),shakes=('shakes and',0,-.10),fast=('and breathes',0,-.10),co2=('fast breathing',0,-.10),washes=('washes out',0,0),ting=('thats the',0,-.08),tight=('thats the',1,-.08),not_=('then he',0,-.10),thinks=('and he',0,-.02),dying=('im dying',0,-.05),again=('and the',1,-.05),
    real=('the feeling',0,-.10),danger=('the danger',0,-.08),isnt=('isnt',0,.02),panic=('its a',0,-.08),first=('first time',0,-.05),check=('check him',0,-.06),attack=('a heart',0,-.08),thy=('fast thyroid',0,-.10),like=('can look',0,-.05),clear=('but once',0,-.10),cl2=('clear and',0,0),nothing=('nothings changed',0,-.05),one=('one more',0,-.10),wont=('wont make',0,0),
    cbt=('cbt can',0,-.10),talk=('its a',1,-.06),teach=('it teaches',0,-.08),hear=('hear the',0,-.05),stay=('and stay',0,-.03),daily=('a daily',0,-.08),end=('his heart',1,-.10),looks=('he looks',0,-.08),nofire=('and theres',0,-.08)),tail=1.10)
c=C
BT=np.tile(B8+.5,(66,38))[:H,:W];BV=np.tile(B8+.5,(66,38))[:VH,:VW]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
AL=(255,58,48);GRc=(90,232,160);AMB=hx('5a2404 a04a08 e07c10 ffb02c ffdc6c fff6c4');CY_=(150,226,255)
_yy,_xx=np.mgrid[0:VH,0:VW].astype(float)
fwd=lambda t,a,b:cl((t-a)/(b-a))
# ------------------------------------------------ one pulse drives the ceiling alarm, the amygdala and the heart
T0=.10
def rate(t):
    r=2.25
    if c['cbt']<t<c['end']:r=lp(2.25,1.05,ss(t,c['teach'],c['stay']+.4))
    if t>c['looks']:r=lp(2.25,1.1,ss(t,c['looks'],c['nofire']+.5))
    return r
_T=np.arange(0,DUR+1,.01);_P=np.cumsum([rate(x)*.01 for x in _T])
def ph(t):return float(np.interp(t,_T,_P))-T0*2.25
def beat(t):p=ph(t)%1;return math.exp(-p*3.0) if t>=T0 else 0.
def strobe(t,lo=.30):return lo+(1-lo)*beat(t)
G_=[(0,0),(T0,0),(T0+.18,10),(c['house']-.03,10),(c['house'],0),(c['goes'],0),(c['goes']+.16,10),(c['cbt'],10),(c['talk']+.7,8),(c['teach'],7),(c['stay'],6),(c['daily']-.1,3),(c['end']-.06,2),(c['end']+.05,10),(c['looks']+.1,10),(c['nofire']+.2,5),(c['nofire']+.75,1),(DUR-.12,0),(DUR,0)]
gval=lambda t:float(np.interp(t,[a for a,_ in G_],[b for _,b in G_]))
def gauge(v,t,x=10,y=24):
    g=gval(t);w,h=126,45;n=int(math.ceil(g-.05));col=(236,54,54) if g>6.5 else (240,170,40) if g>3.2 else (60,200,140);hot=g>6.5
    v[y+3:y+h+3,x+3:x+w+3]=(v[y+3:y+h+3,x+3:x+w+3]*.35).astype(np.uint8);v[y-1:y+h+1,x-1:x+w+1]=(236,226,200) if hot and beat(t)>.5 else (150,164,172);v[y:y+h,x:x+w]=(10,14,26) if not hot else (int(16+34*beat(t)),12,24);v[y:y+2,x:x+w]=col
    cx,cy=x+15,y+15;cv2.circle(v,(cx,cy),10,(20,18,30),-1);cv2.circle(v,(cx,cy),9,(226,228,234),-1);cv2.circle(v,(cx,cy),6,(150,156,170),1);cv2.circle(v,(cx,cy),4,(30,14,18),-1);cv2.circle(v,(cx,cy),3,(255,70,60) if (hot and beat(t)>.25) else (tuple(int(q*.6) for q in col)),-1)
    txt(v,(x+31,y+1),'ALARM',VT(32),(246,240,226))
    for i in range(10):a=x+7+i*11.4;v[y+32:y+40,int(a):int(a)+9]=col if i<n else (38,44,62)
# ------------------------------------------------ light layers
def comp(L,a=0.,b=0.,n=1.):
    o=cv2.addWeighted(L['n'],n*(1-.52*min(1,a)),L['r'],a,0)
    return cv2.addWeighted(o,1.-.25*b,L['l'],b,0) if b>0 else o
def rings(im,x,y,t,on=1.,R=130,n=3,asp=1.,col=AL,r0=14,inn=False,w=3.2,mask=None):
    """the picture language: the same expanding rings for alarm, amygdala and heart"""
    if on<=0:return
    a=max(0,int(y-R*asp-4)),min(H,int(y+R*asp+5)),max(0,int(x-R-4)),min(W,int(x+R+5))
    if a[0]>=a[1] or a[2]>=a[3]:return
    s=(slice(a[0],a[1]),slice(a[2],a[3]));d=np.hypot(X_[s]-x,(Y_[s]-y)/asp);p0=ph(t);im_=im[s]
    for i in range(n):
        p=((p0+i)/n)%1
        if inn:p=1-p
        r=r0+(R-r0)*p;al=on*(1-p)**.8 if not inn else on*min(1,2.2*(1-p)+.1);k=(np.abs(d-r)<w)&(BT[s]<al)
        if mask is not None:k&=mask[s]
        im_[k]=np.clip(im_[k]*.25+np.array(col)*.80,0,255).astype(np.uint8);k=(np.abs(d-r)<w*.35)&(BT[s]<al*1.1)
        if mask is not None:k&=mask[s]
        im_[k]=(255,214,190) if col is AL else (255,250,230)
def lens(im,x,y,r,t,on=1.):
    b=beat(t)*on;R=r*(3.0+2.4*b);s=(slice(max(0,int(y-R)),min(H,int(y+R+1))),slice(max(0,int(x-R)),min(W,int(x+R+1))));d=np.hypot(X_[s]-x,Y_[s]-y);k=(d<R)&(BT[s]<b*1.0*(1-d/R));q=im[s];q[k]=np.clip(q[k]*.35+np.array([255,70,50])*.8,0,255).astype(np.uint8);k=d<r;q[k]=(255,60,50) if b>.2 else (120,20,28);k=np.hypot(X_[s]-x+r*.3,Y_[s]-y+r*.3)<r*.4;q[k]=(255,236,220) if b>.2 else (196,90,90)
def dust(im,t,n=22,col=(150,190,220),s=1):
    r=np.random.default_rng(s)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-8,8))%W,(r.uniform(0,H)-t*r.uniform(3,10))%H;im[int(y),int(x)]=col
def drop3(im,x,y,r,p=AMB):_b(im,x,y,r,p,(50,14,4))
# ------------------------------------------------ bedroom
LIE,JOLT,SITW,LOOK,MID,MIDL,LOW=[ld(n) for n in('lie','jolt','sit','look','mid','midl','low')]
def pant(t,f=1.7,n=4):return int(round((.5-.5*math.cos(2*math.pi*f*t))*(n-1)))
def room(L,t,on=1.,lamp=0.,heart=1.,ring=1.,R=150):
    """a bedroom frame with the alarm sounding"""
    im=comp(L,(strobe(t)*on) if on>0 else 0,lamp);x,y=L['pt']['al'];bg=~L['man']
    if on>0:rings(im,x,y,t,ring*on,R,3,.70,mask=bg);lens(im,*L['pt']['lens'],2.6 if L is not None and L['pt']['al'][1]<100 else 3.4,t,on)
    if heart>0:rings(im,*L['pt']['heart'],t,heart,46 if y>0 else 84,2,1.,r0=5,w=2.2 if y>0 else 3.)
    dust(im,t);return im
def flames(im,L,t,k):
    """the fire he imagines: only in his head, so it is made of loose dither and dies at once"""
    if k<=0:return
    bg=~(L['man']|L['al']);n=np.clip(cv2.resize(noise(H,W,11,31,1.),(W,H*2),interpolation=1),-1,1);o=int(t*150)%H;q=n[o:o+H];o2=int(t*230+77)%H;q2=np.roll(noise(H*2,W,7,32,1.),int(6*math.sin(t*5)),1)[o2:o2+H];h=(Y_-70)/430.;f=h*1.05+.36*q+.20*q2-.62+.45*(k-1);m=bg&(f>0)&(BT<np.clip(f*3.2,0,.86));pal=hx('6a0a10 b01c14 e8481a ff8c24 ffc84a fff2b0');im[m]=pal[np.clip((f*7.5+BT*.9-.3).astype(int),0,5)][m]
# ------------------------------------------------ face
def blurbg():
    o={}
    for k in 'nrl':
        a=cv2.resize(LOW[0][k][150:410,60:210],(W,H),interpolation=1);a=cv2.GaussianBlur(a,(0,0),9).astype(float);a=a*(.55 if k=='r' else 1.);o[k]=np.clip(np.floor(a/13+BT[...,None]*.95)*13,0,255).astype(np.uint8)
    return o
FBG=blurbg()
def face(t,m=FACE,on=1.,lamp=0.,night=1.,bg=None,dx=0,**k):
    a=strobe(t)*on if on>0 else 0;im=(comp(FBG,a,lamp) if bg is None else bg.copy());f=facei(m,round(a*5)/5,lamp,night,**k);M_=m.m;e=dil(M_)&~M_
    if dx:f=np.roll(f,dx,1);M_=np.roll(M_,dx,1);e=np.roll(e,dx,1)
    im[e]=(10,6,14);im[M_]=f[M_];return im
def dart(t,k=1.):i=int(t*3.3);r=np.random.default_rng(i+3);return (k*r.uniform(-4.2,4.2),k*r.uniform(-1.4,1.2))
FEAR=dict(open=(1.35,1.35),pup=(3.,3.),brow=1.,pain=.5)
def tingle(v,pts,t,R=13,col=(255,236,130)):
    """pins and needles: small sharp crackles that never sit still"""
    for i,(x,y) in enumerate(pts):
        r=np.random.default_rng(int(t*15)*31+i)
        if r.random()<.22:continue
        a=r.uniform(0,6.28);q=[(x,y)];d=R*r.uniform(.6,1.25)
        for j in range(3):a2=a+r.uniform(-.9,.9);q.append((q[-1][0]+d/3*math.cos(a2),q[-1][1]+d/3*math.sin(a2)))
        q=np.array(q).astype(np.int32);cv2.polylines(v,[q],False,(40,16,30),4);cv2.polylines(v,[q],False,col,2);cv2.polylines(v,[q],False,(255,255,240),1)
def sweat(v,p,t,t0,seeds=9):
    r=np.random.default_rng(8);P=[(-52,846),(-30,858),(-8,852),(16,860),(38,850),(56,838),(-62,806),(64,800),(0,866)]
    for i,(x,y) in enumerate(P[:seeds]):
        q=(t-t0-.05*i)
        if q<0:continue
        s=min(1,q/.18);run=max(0,q-.25-.12*(i%3))*r.uniform(26,60);X,Y=p(*FACE.px(x+2*math.sin(run*.2),y-run));rr=3.6*s*(1.+.5*(i%2));
        if run>2:X0,Y0=p(*FACE.px(x,y));cv2.line(v,(X0,Y0),(X,Y),(196,226,240),1)
        k=((_xx-X)/rr)**2+((_yy-Y)/(rr*1.35))**2<1.5;v[k]=(24,44,70);k=((_xx-X)/rr)**2+((_yy-Y)/(rr*1.35))**2<1;v[k]=(150,206,236);v[int(Y-rr*.5):int(Y-rr*.5)+2,int(X-rr*.4):int(X-rr*.4)+2]=(255,255,255)
# ------------------------------------------------ house
HS=ld('house')
def house(t,on=0.,k='house',R=230):
    L=HS[k];im=comp(L,(.35+.85*strobe(t))*on*(.72 if k=='land' else 1) if on>0 else 0)
    if on>0:
        x,y=L['pt']['al'];rings(im,x,y,t,on,R,4,1.,r0=8);lens(im,x,y,3 if k=='house' else 5,t,on)
    return im
def twinkle(im,t):
    r=np.random.default_rng(3)
    for i in range(22):
        x,y=int(r.integers(W)),int(r.integers(100));
        if math.sin(t*r.uniform(2,6)+i)>.4:im[y,x]=(255,255,255)
_m=HS['land']['al'];_ys,_xs=np.nonzero(_m);_s=(slice(_ys.min()-1,_ys.max()+2),slice(_xs.min()-1,_xs.max()+2));ALS=np.clip(HS['land']['n'][_s].astype(float)*1.55+14,0,255).astype(np.uint8);ALM=_m[_s]
# ------------------------------------------------ see-through body
GHP='050c20 0a1a38 12305a 1c4a7e 2e6ca4 4c94c8 7cc0e4 c0ecfc'
def ghost(d,bright=.80):
    im=bgd('03060f 060d1e 0a1830 102444 18345c 224878',7,(150,220,150));m=d['m'];g=ramp(np.clip(d['v']*bright,0,.99),hx(GHP),.9);im[m]=(im[m]*.25+g[m]*.62).astype(np.uint8);t_=d['tee'];im[t_]=np.clip(im[t_]*np.array([.92,1.06,1.10])+np.array([4,10,14]),0,255).astype(np.uint8);o=dil(m)&~m;im[o]=(120,206,246);im[d['e']&m]=(80,150,196);return im
HD=ld('head');HBASE=ghost(HD);BR=HD['brain'];BDIM=ramp(np.clip((BR['im']@np.array([.3,.59,.11]))/255*.86,0,.99),hx('0a0a22 161a40 262e62 3c4886 5a68a8 8490c6 b4bee2'),.9)
BLIT=np.clip(BR['im']*np.array([.98,.86,.92]),0,255).astype(np.uint8);STR=np.array([(HD['pt'][0]+16,HD['pt'][1]+38),(130,290),(108,360),(96,440),(92,519)],float);HB_=HBASE.copy()
HB_[dil(HD['cord']['m'])]=(8,8,22);HB_[HD['cord']['m']]=(HD['cord']['im']*np.array([.6,.66,.8])).astype(np.uint8)[HD['cord']['m']]
def headim(t,on=1.,lit=0.):
    im=HB_.copy();k=BR['m'];im[dil(k)]=(6,6,18);im[k]=BDIM[k]
    if lit>0:q=k&(BT<lit);im[q]=BLIT[q]
    x,y=HD['pt'];b=beat(t)*on
    if on>0:
        d=np.hypot(X_-x,Y_-y);z=k&(BT<b*.85*np.clip(1-d/90,0,1));im[z]=np.clip(im[z]*.5+np.array([200,30,30])*.7,0,255).astype(np.uint8);h=HD['hip']['m'];im[h]=(HD['hip']['im'][h]*np.array([.75,.5,.5])).astype(np.uint8)
    a=HD['amy'];q=dil(a['m']);im[q]=(24,4,12);im[a['m']]=np.clip(a['im'][a['m']]*(np.array([.55,.5,.7])*(1-on)+on*np.array([.75+.6*b,.7+.3*b,.7])),0,255).astype(np.uint8)
    if on>0:rings(im,x,y,t,on,150,4,1.,r0=9)
    dust(im,t,18,(110,150,210));return im
CB,CA_,CH_=HD['cb'],HD['ca'],HD['ch'];CBD=ramp(np.clip((CB['im']@np.array([.3,.59,.11]))/255*.80,0,.99),hx('0a0a22 161a40 262e62 3c4886 5a68a8 8490c6 b4bee2'),.9);CBK=ghost(dict(m=np.ones((H,W),bool),v=np.full((H,W),.35),tee=np.zeros((H,W),bool),e=np.zeros((H,W),bool)))
def closeim(t,dev=0.,on=1.):
    """inside the temporal lobe: the almond"""
    im=CBK.copy();k=CB['m'];im[k]=CBD[k];x,y=HD['cpt'];b=beat(t)*on;d=np.hypot(X_-x,(Y_-y));z=k&(BT<(.25+.75*b)*np.clip(1.15-d/150,0,1));w=np.clip(CB['im']*np.array([1.05,.40,.40]),0,255).astype(np.uint8);im[z]=w[z]
    h=CH_['m'];im[dil(h,5)]=(16,6,20);im[h]=(CH_['im'][h]*np.array([.80,.62,.70])).astype(np.uint8);a=CA_['m'];im[dil(a,5)]=(24,4,12);im[a]=np.clip(CA_['im'][a]*np.array([.85+.5*b,.8+.4*b,.8+.3*b]),0,255).astype(np.uint8);rings(im,x,y,t,on,175,4,1.,r0=30,w=4.)
    if dev>0:
        s=2.1;aa=cv2.resize(ALS,None,fx=s,fy=s,interpolation=0);mm=cv2.resize(ALM.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0;hh,ww=mm.shape;x0,y0=int(x-ww/2),int(y-hh/2);q=mm&(BT[y0:y0+hh,x0:x0+ww]<dev);r_=im[y0:y0+hh,x0:x0+ww];r_[q]=np.clip(aa[q]*(np.array([1.,.72,.74]) if b>.3 else np.array([.9,.9,1.])),0,255).astype(np.uint8);lens(im,x,y-4,6,t,dev)
    return im
TS=ld('torso');TB=ghost(TS)
for _k in('lung','cord'):
    _q=TS[_k]['m'];TB[dil(_q)]=(8,10,26);TB[_q]=(TS[_k]['im'][_q]*np.array([.55,.60,.80])).astype(np.uint8)
for _k in('ves','kid','adr'):_q=TS[_k]['m'];TB[dil(_q)]=(12,6,16);TB[_q]=TS[_k]['im'][_q]
_q=TS['brain']['m'];TB[dil(_q)]=(8,10,26);TB[_q]=BDIM[0:1,0:1].repeat(_q.sum(),0).reshape(-1,3) if 0 else ramp(np.clip((TS['brain']['im']@np.array([.3,.59,.11]))/255*.86,0,.99),hx('0a0a22 161a40 262e62 3c4886 5a68a8 8490c6 b4bee2'),.9)[_q]
AMX=[(134,96),(163,96)];CX=[(148,y) for y in(132,180,240,300,352)]
SIGL=bez([(163,96),(150,130),(148,230),(148,330),(160,356),TS['pt']['aL']],50);SIGR=bez([(134,96),(147,130),(147,230),(147,330),(138,360),TS['pt']['aR']],50)
UPL=bez([TS['pt']['aL'],(166,384),(142,392),(140,360),(140,335),(140,318),(150,306)],50);UPR=bez([TS['pt']['aR'],(132,386),(140,384),(140,350),(140,330),(141,316),(150,306)],50)
def torso(t,t0):
    im=TB.copy();q=t-t0;fi=int((ph(t)%1)*8)%8;h=TS['heart'][fi]
    for x,y in AMX:cv2.circle(im,(x,y),5,(24,4,12),-1);cv2.circle(im,(x,y),4,(255,int(60+90*beat(t)),50),-1);rings(im,x,y,t,1.,46,2,1.,r0=4,w=1.8)
    f=fwd(q,.02,.34)
    for S in(SIGL,SIGR):
        n=int(f*49)
        if n>1:P=[S[:n+1].astype(np.int32)];cv2.polylines(im,P,False,(60,20,6),6);cv2.polylines(im,P,False,(255,190,60),3);cv2.polylines(im,P,False,(255,250,200),1)
        for j in range(4):i=int(((q*2.4+j/4)%1)*n);cv2.circle(im,tuple(int(z) for z in S[i]),4,(255,250,210),-1)
    im[dil(h[1])]=(20,4,12);im[h[1]]=h[0][h[1]]
    if q>.30:
        g=TS['adr']['m'];z=dil(g,5)&~g;im[z]=(255,220,110);im[g]=np.clip(TS['adr']['im'][g]*(1.1+.35*beat(t)),0,255).astype(np.uint8);r=np.random.default_rng(4)
        for S,a in((UPL,TS['pt']['aL']),(UPR,TS['pt']['aR'])):
            for j in range(16):
                p=(q-.30-j*.045)*1.25
                if p<=0:continue
                p=p%1;i=int(p*49);x,y=S[i];drop3(im,x+r.uniform(-3,3),y+r.uniform(-2,2),3.0)
            for j in range(9):
                p=((q-.3)*1.6+j/9)%1;an=r.uniform(0,6.28);drop3(im,a[0]+24*p*math.cos(an),a[1]+20*p*math.sin(an),2.6*(1-p)+1)
        if q>.75:rings(im,150,300,t,1.,80,3,1.,r0=20,w=2.4)
    dust(im,t,16,(110,160,220));return im
RIB=(CH.astype(float)*np.array([.55,.95,1.15])).clip(0,255).astype(np.uint8);RIB=np.maximum(RIB,bgd('050a18 081428 0c2040 12305a',3,(150,240,150)))
def bigheart(t,drops=1.,ring=1.,bad=0.):
    im=RIB.copy();b=beat(t);z=BT<.45*b*np.clip(1-np.hypot(X_-150,Y_-250)/230,0,1);im[z]=np.clip(im[z]*.5+np.array([150,16,24])*.8,0,255).astype(np.uint8);rings(im,150,262,t,ring,240,4,1.,r0=96,w=4.) if ring else None
    i=int(((ph(t)+.10)%1)*24)%24;a,m=HB[i];k=1-.02*b;hput(im,a,m,0,0)
    if drops:
        r=np.random.default_rng(5)
        for j in range(26):
            p=(t*r.uniform(.9,1.6)+r.uniform())%1;y=lp(470,190,p) if j%2 else lp(30,190,p);x=(96 if j%2 else 92)+14*math.sin(p*5+j)+r.uniform(-9,9)+(30*p**3);drop3(im,x,y,3.6)
    dust(im,t,16,(120,180,220));return im
# ------------------------------------------------ hands, lungs
HND=ld('hand')
def handbg(red):
    a=np.clip(noise(H,W,30,3)*.12+.50+.13*np.sin(X_*.035+Y_*.05+2*noise(H,W,40,5))+.06*np.sin(X_*.11-Y_*.07+1.5*noise(H,W,24,6))-.0004*(Y_-250)+.03*noise(H,W,1.2,8),0,.99);P=[hx(s) for s in('2c1604 70420e ba7c20 eeb84c fce4a2','041418 0e3c44 206a72 4aa29a 9cd6ca','240806 641c10 a84628 d87e58 f4bea0','3a2c28 7c6454 bea48a e8d8c2 fcf6ee')]
    u=X_+.25*Y_+7*np.sin(Y_*.03);w=Y_-.2*X_+7*np.sin(X_*.04);ix,iy=np.floor(u/74).astype(int),np.floor(w/74).astype(int);k=(ix*2+iy*3+(ix*iy)%3)%4;e=np.minimum(np.abs((u/74)%1-.5),np.abs((w/74)%1-.5));sm=np.minimum(.5-np.abs((u/74)%1-.5),.5-np.abs((w/74)%1-.5))*74;a=a-.22*np.exp(-(sm/4)**2);o=np.zeros((H,W,3),np.uint8)
    for i,p in enumerate(P):q=ramp(np.clip(a,0,.99),p,.9);o[k==i]=q[k==i]
    st=(sm<1.2)&((X_.astype(int)+Y_.astype(int))%5<3);o[st]=(246,236,214);return o
HBG=handbg(0)
def handim(t,shake_=0.,on=1.,curl=0.):
    a=strobe(t)*on;im=np.clip(HBG*(np.array([.42,.50,.72])*(1-.45*a)+a*np.array([.80,.16,.14])),0,255).astype(np.uint8);d=HND[int(round(cl(curl)*8))];m=d['m'];jx,jy=shake_*3.6*math.sin(t*83),shake_*2.6*math.sin(t*71+1);z=dil(m);g=np.array([.66,.72,.92])*(1-.40*a)+a*np.array([.72,.20,.18]);s=np.clip(d['im']*g,0,255).astype(np.uint8)
    put(im,np.zeros_like(s)+np.array([14,8,22],np.uint8),z,159+jx,212+jy,1.3,0,.62)
    if shake_:put(im,s,m,150-jx*1.8,200-jy*1.6,1.3,0,.30);put(im,s,m,150-jx*.6,200+jy*1.2,1.3,-1.5,.35)
    put(im,np.zeros_like(s)+np.array([18,8,24],np.uint8),z,150+jx,200+jy,1.3,1.2*math.sin(t*77)*shake_);put(im,s,m,150+jx,200+jy,1.3,1.2*math.sin(t*77)*shake_);return im,(jx,jy)
TIPS=[(70,216),(124,272),(167,283),(196,267),(213,234)]
LU=asset('lungs')
O_P=hx('3a0810 86161e d03a34 ff7a5c ffd0b4');C_P=hx('14141e 32323e 5a5a68 90909e d0d0da')
def co2(im,x,y,a,s=1.):
    dx,dy=math.cos(a)*7.4*s,math.sin(a)*7.4*s
    for q in(-1,1):_b(im,x+q*dx,y+q*dy,4.6*s,O_P,(24,6,10))
    _b(im,x,y,4.9*s,C_P,(10,8,16))
_lm=dil(LU['m'],3);LUBG=bgd('03080e 06121c 0a2030 103248 184862 226080',9,(150,300,150))
LUA=np.zeros((H,W,3),np.uint8);LUK=np.zeros((H,W),bool)
def lungs(t,t0):
    q=t-t0;br=.5-.5*math.cos(2*math.pi*2.0*t);im=LUBG.copy();s=1.02+.050*br;y0=300;put(im,np.zeros_like(LU['im'])+np.array([10,6,18],np.uint8),dil(LU['m']),150,y0+3*br,s);a=strobe(t,.5);put(im,np.clip(LU['im']*np.array([.98,.86,.90]),0,255).astype(np.uint8),LU['m'],150,y0+3*br,s)
    r=np.random.default_rng(6);n=max(5,int(46*(1-.75*fwd(q,.5,2.2))))       # fewer and fewer are left
    for i in range(46):
        sd=-1 if i%2 else 1;hx_,hy=150+sd*r.uniform(38,92),r.uniform(262,392);f=r.uniform(.9,1.5);u=r.uniform();sp=r.uniform(-60,60)
        if i<n:
            x,y=hx_+4*math.sin(t*7+i),hy+4*math.cos(t*6+i*2);co2(im,x,y,t*3+i,.92)
    for i in range(30):                       # and out they go, in puffs
        p=((q*1.25+i/30))%1;pu=.65+.35*math.sin(2*math.pi*2.0*t-p*6);sd=-1 if i%2 else 1;P=(150+sd*56,300),(150+sd*20,236),(150,190),(150,120)
        k=p*4
        if k<3:j=int(k);x,y=lp(P[j][0],P[j+1][0],k-j),lp(P[j][1],P[j+1][1],k-j)
        else:e=k-3;x,y=150+(r.uniform(-120,120))*e,120-130*e+r.uniform(-20,20)*e
        x+=3*math.sin(t*9+i)+6.5*math.sin(i*2.4)*(1 if k<2.2 else 1.6)
        if q>.12:co2(im,x,y,t*5+i,.95)
    return im
# ------------------------------------------------ tests: heart tracing on paper, a blood tube
def deskbg():
    v=.40+.05*np.sin(Y_*.35+2.2*noise(H,W,34,5))+.09*noise(H,W,60,6)+.03*noise(H,W,2,7)-.0006*(Y_-200)-.14*((Y_%104)<2);return ramp(np.clip(v,0,.99),hx('04161a 08262c 0e3a42 16505a 226a74 38868e 5ca6aa'),.9)
DSK=deskbg()
def ecgn(T,hr=2.0):
    p=(T*hr)%1;g=lambda m,s,a:a*math.exp(-((p-m)/s)**2);return g(.16,.035,.16)+g(.285,.011,-.12)+g(.31,.013,1.)+g(.34,.012,-.26)+g(.56,.05,.30)
@functools.lru_cache(8)
def paperbase(w,h):
    a=np.zeros((h,w,3),np.uint8);a[:]=(255,240,234);a[::5]=(252,214,206);a[:,::5]=(252,214,206);a[::25]=(238,160,152);a[:,::25]=(238,160,152);a[:2]=(200,176,170);a[-2:]=(200,176,170);n=noise(h,w,14,3);a=np.clip(a+(n[...,None]*8),0,255).astype(np.uint8);return a
def strip(im,x,y,w,h,ang,T0_,n=1.,hr=2.0,al=1.,amp=.52):
    """ECG strip; n = how much of the trace is drawn"""
    a=paperbase(w,h).copy();P=np.array([(i,int(h*.66-h*amp*ecgn(T0_+i/92.,hr))) for i in range(4,int(4+(w-8)*n))],np.int32)
    if len(P)>2:cv2.polylines(a,[P],False,(20,18,34),2)
    M_=np.ones((h,w),bool);A=np.pad(a,((60,60),(60,60),(0,0)));K=np.pad(M_,60);put(im,np.zeros_like(A)+np.array([4,14,18],np.uint8),K,x+5,y+7,1.,ang,.6);put(im,A*0+np.array([40,20,30],np.uint8),dil(K),x,y,1.,ang);put(im,A,K,x,y,1.,ang)
def tubespr():
    h,w=300,110;y,x=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);X=x-55;R=24
    body=(np.abs(X)<R)&(y>58)&((y<250)|(X**2+(y-250)**2<R*R));u=X/R;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];sh=.62-.38*u-.25*u*u+.55*np.exp(-((u+.55)/.10)**2)
    gl=ramp(np.clip(sh*.9,0,.99),hx('1c3a48 3c6a7c 74a6b4 b4dae0 eefcfc'),.9);bl=ramp(np.clip(sh*.72,0,.99),hx('2c0410 5c0a18 941624 c83038 ee6a5c ffb8a0'),.9);gel=ramp(np.clip(sh*.85,0,.99),hx('4a3408 8a6414 c89a30 eecb68 fff2bc'),.9)
    im[body]=gl[body];k=body&(y>112);im[k]=gel[k];k=body&(y>172);im[k]=bl[k];m|=body
    cp=(np.abs(X)<R+6)&(y>14)&(y<62);c_=ramp(np.clip(sh*.85+.06*np.sin(X*1.1),0,.99),hx('4a1c04 8a3c08 c8681a ee9a40 ffd08c'),.9);im[cp]=c_[cp];m|=cp;lb=(np.abs(X)<R-1)&(y>176)&(y<236);im[lb]=np.where((X[lb]>8)[:,None],(214,206,190),(248,243,230));
    for i in range(8):yy=184+i*6;im[yy:yy+1,38:(66 if i%3 else 58)]=(60,56,76)
    o=dil(m)&~m;im[o]=(8,10,20);m|=o;return im,m
TUB=tubespr()
def tick(v,q,x,y,r=26):
    if q<=0:return
    r=int(r*min(1,q/.10)*(1+.30*max(0,1-q/.25)));cv2.circle(v,(x+2,y+3),r,(8,8,16),-1);cv2.circle(v,(x,y),r,(30,150,96),-1);cv2.circle(v,(x,y),r,(240,250,236),2);k=cl((q-.06)/.12);n=(np.array([(-.42,.02),(-.1,.34),(.46,-.32)])*r+np.array([x,y])).astype(int)
    if k>0:cv2.line(v,tuple(n[0]),tuple(n[1]),(255,255,246),5)
    if k>.5:cv2.line(v,tuple(n[1]),tuple(n[2]),(255,255,246),5)
def tests(t,t0,second=False):
    q=t-t0;im=DSK.copy();a=1-ss(q,0,.16);r_=.30*strobe(t);strip(im,150-190*a,160,232,84,-4,t*.0+1.02,cl(q/.5) if not second else 1.);strip(im,158+190*a,246,214,62,3,.4,cl((q-.12)/.5) if not second else 1.,amp=.46);put(im,np.zeros_like(TUB[0])+np.array([4,12,16],np.uint8),TUB[1],112+7,328+200*a+9,.62,66,.6);put(im,TUB[0],TUB[1],112,328+200*a,.62,66)
    im=np.clip(im*(np.array([.86,.92,1.])*(1-r_*.5))+np.array([r_*70,0,0]),0,255).astype(np.uint8);return im
# ------------------------------------------------ the loop
ND=dict(al=(150,130),bo=(215,254),th=(85,254));RC,RR=(150,213),83
RBG=bgd('0a0410 180818 2a0c22 40122c 5a1a34 76243c',11,(150,217,130))
def scaled(src,m,x,y,s,im,clip=None,rot=0.):
    M2=np.zeros((H,W),bool);t2=im.copy();mm=put(t2,src,m,x,y,s,rot)
    if clip is not None:mm=mm&clip
    im[mm]=t2[mm]
def loopring(im,cx,cy,R,t,on=1.,open_=0.,w=6,col=AL,arrows=6,spin=None):
    """the vicious circle itself; open_ 0..1 breaks it"""
    a=np.degrees(np.arctan2(Y_-cy,X_-cx));d=np.hypot(X_-cx,Y_-cy);gap=np.abs((a+90+180)%360-180)<open_*62;k=(np.abs(d-R)<w+2)&~gap;im[k]=(20,4,12);k=(np.abs(d-R)<w)&~gap;c_=np.array(col)
    im[k]=(c_*.52).astype(np.uint8);k2=(np.abs(d-R+1)<w*.45)&~gap;im[k2]=(c_*.85).astype(np.uint8);sp=(t*150 if spin is None else spin)%360
    for i in range(arrows):
        th=(sp+i*360/arrows)%360;u=((a-th+180)%360-180)
        if abs((th+90+180)%360-180)<open_*70:continue
        z=k&(u<0)&(u>-26)&(BT<1+u/26.);im[z]=np.clip(c_*.4+np.array([200,170,110]),0,255).astype(np.uint8);x,y=cx+R*math.cos(math.radians(th)),cy+R*math.sin(math.radians(th));t_=math.radians(th+90);s=w*1.9;P=np.array([(x+s*1.2*math.cos(t_),y+s*1.2*math.sin(t_)),(x+s*math.cos(math.radians(th)),y+s*math.sin(math.radians(th))),(x-s*math.cos(math.radians(th)),y-s*math.sin(math.radians(th)))]).astype(np.int32);cv2.fillPoly(im,[P],(255,240,190));cv2.polylines(im,[P],True,(40,8,16),1)
def spin_(t):q=t-c['not_'];return 60*q+ (0 if t<c['again'] else 190*(t-c['again'])**2*1.5+80*(t-c['again']))
def loopim(t):
    im=RBG.copy();dust(im,t,30,(190,90,100));b=beat(t);rings(im,150,213,t,.55,240,4,1.,r0=100,w=3.);loopring(im,*RC,RR,t,spin=spin_(t));r=39
    for n,(x,y) in ND.items():
        d=np.hypot(X_-x,Y_-y);hot={'bo':c['not_'],'th':c['thinks'],'al':c['again']}[n];on=t>hot;R=r+3*b*(1 if on else 0);im[d<R+5]=(18,4,12);im[d<R+3]=(246,232,206) if on else (120,90,100);im[d<R]=(12,26,44) if n=='bo' else (22,60,74) if n=='th' else (52,10,20);cp=d<R
        if n=='bo':a,m=HB[int(((ph(t)+.10)%1)*24)%24];scaled(a,m,x-1,y+1,.235+.012*b,im,cp);rings(im,x,y,t,.8,40,2,1.,r0=20,w=2.,mask=cp)
        elif n=='th':
            f=facei(FACE,.4,0,1.2,**dict(FEAR,mouth=.5 if t>c['thinks'] else .1,gaze=(0,-1.5)));scaled(f,FACE.m,x-1,y+6,.315,im,cp)
        else:
            q=cp&(BT<b*.8);im[q]=(150,16,24);scaled(ALS,ALM,x,y,.86,im,cp);rings(im,x,y,t,1. if on else .4,42,2,1.,r0=20,w=2.,mask=cp);lens(im,x,y-1,4,t,1. if on else .3)
    return im
# ------------------------------------------------ check him: clinic, heart, thyroid
def clinicbg():
    im=ramp(np.clip(.60+.04*noise(H,W,40,3)-.0005*(Y_-100)-.05*((X_%75)<2),0,.99),hx('2a4a50 487078 6e98a0 98bcc0 c0dada e4f2f0'),.9);k=(X_>14)&(X_<92)&(Y_>96)&(Y_<190);im[k]=(236,240,238);im[(X_>14)&(X_<92)&(np.abs(Y_-96)<2)]=(60,90,96)
    for i in range(9):y=112+i*8;im[y:y+2,24:24+int(56-14*((i*7)%3))]=(120,140,150)
    im[106:108,24:84]=(200,60,60);return cv2.GaussianBlur(im,(0,0),1.1)
CLB=clinicbg()
def stetho(im,x,y,t):
    P=bez([(x,y),(x+40,y+34),(x+84,y+6),(x+90,y-70),(x+140,y-100)],26).astype(np.int32);cv2.polylines(im,[P],False,(12,12,22),9);cv2.polylines(im,[P],False,(44,54,84),6);cv2.polylines(im,[P-1],False,(110,126,166),1);_b(im,x+2,y+4,17,hx('0a0a12 14141e'),(8,8,14));_b(im,x,y,16,hx('3a4454 6c7888 a0acb8 d2dae0 ffffff'),(12,14,24));_b(im,x,y,10,hx('5a6474 8c98a8 c0cad2 eef2f4'),(60,70,84))
def ecgmon(v,t,x0=146,y0=24,w=114,h=45,col=(80,240,170)):
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,12);v[y0-1:y0+h+1,x0-1:x0+w+1]=(150,164,172);v[y0:y0+h,x0:x0+w]=(6,18,24);v[y0:y0+h:9,x0:x0+w]=(10,36,42);v[y0:y0+h,x0:x0+w:12]=(10,36,42);p=np.array([(x0+i,int(y0+h*.70-h*.52*ecgn(t-(w-i)/80.,2.25))) for i in range(w)],np.int32);cv2.polylines(v,[p],False,tuple(int(q*.4) for q in col),3);cv2.polylines(v,[p],False,col,1)
def checkim(t):
    im=face(t,BUST,0,.55,.55,bg=CLB,open=(1.1,1.1),pup=(2.4,2.4),brow=.7,pain=.3,mouth=.25,gaze=(2.2,-1.5));stetho(im,180,312+int(2*math.sin(t*5)),t);return im
def attack(t):
    """a blocked heart artery and the muscle it feeds, for comparison"""
    im=RIB.copy();b=beat(t);a,m=HB[int(((ph(t)+.10)%1)*24)%24];a=a.copy();hh,ww=m.shape;yy,xx=np.mgrid[0:hh,0:ww].astype(float);d=((xx-206)/36)**2+((yy-276)/46)**2+.22*noise(hh,ww,12,4);bb=np.tile(B8+.5,(hh//8+1,ww//8+1))[:hh,:ww];mus=(a[...,0]>a[...,1]*1.75)&(a[...,0]>a[...,2]*1.6);k=m&mus&(d<1.05)&(bb<np.clip((1.1-d)*2.4,0,.9));g=(a@np.array([.3,.59,.11]))[...,None]*np.array([.62,.46,.72]);a[k]=np.clip(g,0,255).astype(np.uint8)[k];hput(im,a,m,0,0);x,y=ATK;rings(im,x,y,t,1.,54,2,1.,r0=8,w=2.4,col=(255,214,90));_b(im,x,y,6,hx('1c040a 4a0a14 84141e b8302c e46a50'),(10,2,6));return im
ATK=(206,232)
NK=ld('neck');NKB=ghost(NK)
def thyroid(t):
    im=NKB.copy();o=NK['org'];k=o['m'];im[dil(k)]=(8,8,20);im[k]=(o['im'][k]*np.array([.80,.80,.88])).astype(np.uint8);h=NK['thy'];b=beat(t);z=dil(h,5)&~h;im[z]=(255,200,90) if b>.35 else (190,110,40);im[h]=np.clip(o['im'][h]*(1.05+.35*b),0,255).astype(np.uint8);ys,xs=np.nonzero(h);x,y=xs.mean(),ys.mean();rings(im,x,y,t,.9,120,3,1.,r0=44,w=2.6,col=(255,190,70));r=np.random.default_rng(3)
    for i in range(24):p=(t*r.uniform(.8,1.5)+r.uniform())%1;an=r.uniform(0,6.28);drop3(im,x+(34+74*p)*math.cos(an),y+(20+70*p)*math.sin(an),3*(1-p)+1.2,hx('062a2a 0c5a50 1e9478 58d0a0 c4ffd8'))
    return im
def split(a,b,ya,yb,h=208):
    o=np.zeros_like(a);o[:h]=a[ya:ya+h];o[h:]=b[yb:yb+VH-h];o[h-2:h+1]=(236,226,200);o[h+1:h+4]=(12,10,20);return o
# ------------------------------------------------ strips that never end
def morestrips(t,t0):
    L=LOW[pant(t)];im=room(L,t,1.,0,1.,1.,150);q=t-t0;r=np.random.default_rng(12)
    for i in range(9):
        a=q-.05-i*.20
        if a<0:continue
        e=1-(1-cl(a/.24))**3;x=150+r.uniform(-52,52);y=lp(-60,470-i*15.5+r.uniform(-6,6),e);strip(im,x,y,196,58,r.uniform(-15,15)+60*(1-e),r.uniform(0,3),1.,amp=.5)
    return im
# ------------------------------------------------ talking, tablets
TK=ld('talk');PL=ld('pills');PD='SMTWTFS'
def talkim(t,a,b,wide=False):
    i=int(t*3.4)%4;d=TK['wide' if wide else 'mid'][(0,1,2,3)[i] if t<c['talk']+.2 else (1,2,3,0)[i]];im=d['im'].copy();dust(im,t,24,(255,240,200));return im,d
def pillim(t,t0):
    q=t-t0;im=PL['empty'].copy();n=q/.13
    for i in range(7):
        if n>i:
            k=(PL['p_full']==f't{i}');e=dil(k)&~k;u=cl(n-i)
            if u>=1:im[dil(k)]=PL['full'][dil(k)]
            else:
                oy=int(30*(1-u)**2);ys,xs=np.nonzero(dil(k));y2=ys-oy;z=y2>=0;im[y2[z],xs[z]]=PL['full'][ys[z],xs[z]]
    for i,(x,y) in enumerate(PL['tab']):txt(im,(int(x)-62,int(y)+6),PD[i],VT(32),(255,244,214) if n>i else (196,150,116),'mm',(50,24,14))
    dust(im,t,20,(255,240,200));return im
def lbl(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,c[a]+.04 if isinstance(a,str) else a,(c[b]-.05 if isinstance(b,str) else b),s1,s2,ptr,acc,y)
def frame(t):
    if t<c['house']:
        if t<c['lips']:
            if t<.14:L=LIE[0]
            elif t<.46:L=JOLT[min(4,int((t-.14)/.32*5))]
            else:L=SITW[pant(t)]
            im=room(L,t,1. if t>=T0 else 0,0,1. if t>.40 else 0);dx,dy=shake(t-T0,7);z=keys(t,[(0,(126,234,1.12)),(.5,(126,234,1.14)),(c['lips'],(136,232,1.26))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);lbl(v,t,.22,'lips','HIS HEART','IS POUNDING')
            if T0<=t<T0+.06:v=np.clip(v.astype(int)+[70,10,10],0,255).astype(np.uint8)
        elif t<c['tests']:
            a=c['lips'];mo=.18+.12*math.sin(t*9);im=face(t,mouth=mo,gaze=dart(t),**FEAR);X,Y=FACE.px(0,728);v,p=view(im,150+.6*math.sin(t*47),lp(236,Y-18,ss(t,a,a+.5)),lp(1.3,2.0,ss(t,a,a+.6)));pts=[p(*FACE.px(x,y)) for x,y in((-27,731),(-16,738),(-4,739),(9,739),(20,736),(28,730),(-18,717),(0,713),(18,717))];tingle(v,pts,t,20);lbl(v,t,'lips','tests','HIS LIPS','ARE TINGLING',None,GOLD)
        elif t<c['so']:
            a=c['tests'];im=tests(t,a);v,p=view(im,150,lp(262,256,fwd(t,a,c['so'])),lp(1.12,1.2,fwd(t,a,c['so'])));tick(v,t-a-.42,234,132,20);tick(v,t-a-.62,234,222,20);tick(v,t-a-.80,234,318,20);lbl(v,t,'tests','so','EVERY TEST','IS NORMAL',None,GRN)
        else:
            a=c['so'];im=room(MID[pant(t)],t);v,p=view(im,*keys(t,[(a,(140,262,1.14)),(c['house'],(136,246,1.34))]));lbl(v,t,'so','house',"SO WHAT'S",'GOING ON?')
    elif t<c['brain']:
        if t<c['smoke']:a=c['house'];im=house(t);twinkle(im,t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['smoke'],(156,258,1.26))]));lbl(v,t,'house','smoke','PICTURE A HOUSE','AT NIGHT',None,BLU)
        elif t<c['fire']:a=c['smoke'];im=house(t,0,'kit');dust(im,t,24);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(c['fire'],(146,262,1.5))]));lbl(v,t,'smoke','fire','NO SMOKE','',None,GRN)
        elif t<c['alarm']:a=c['fire'];im=house(t,0,'fire');dust(im,t,24);v,p=view(im,*keys(t,[(a,(140,280,1.14)),(c['alarm'],(142,318,1.55))]));lbl(v,t,'fire','alarm','NO FIRE','',None,GRN)
        elif t<c['loud']:
            a=c['alarm'];g=c['goes'];on=1. if t>=g else 0;im=house(t,on,'land',190);dx,dy=shake(t-g,8);v,p=view(im,*[z+(dx,dy,0)[i] for i,z in enumerate(keys(t,[(a,(150,250,1.14)),(g,(150,236,1.5)),(c['loud'],(150,236,1.36))]))]);lbl(v,t,'alarm',g-.02,'AND THE ALARM','',None,BLU);lbl(v,t,g,'loud','GOES OFF','')
        else:
            a=c['loud'];im=house(t,1.);dx,dy=2.2*math.sin(t*61)*beat(t),2*math.cos(t*53)*beat(t);v,p=view(im,*[z+(dx,dy,0)[i] for i,z in enumerate(keys(t,[(a,(151,240,1.5)),(a+.3,(151,250,1.13)),(c['brain'],(151,248,1.12))]))]);lbl(v,t,'loud','brain','AS LOUD','AS IT CAN')
    elif t<c['adr']:
        a=c['brain'];f=c['fear'];zc=f+.50
        if t<zc:
            im=headim(t,1.,ss(t,a+.5,a+.9)*.0)
            if t<a+.42:k=ss(t,a-.0,a+.42);h=house(t,1.);q=BT>=k;im[q]=h[q]
            z=keys(t,[(a,(151,248,1.12)),(a+.5,(151,244,1.12)),(f,(151,226,1.24)),(zc,(HD['pt'][0],HD['pt'][1],3.6))]);v,p=view(im,*z);lbl(v,t,a+.12,'fear',"THAT'S HIS BRAIN",'RIGHT NOW',None,BLU)
        else:
            fi=c['fired'];im=closeim(t,1-ss(t,fi+.35,fi+.75));v,p=view(im,*keys(t,[(zc,(HD['cpt'][0],HD['cpt'][1],1.14)),(c['adr'],(160,274,1.34))]))
        lbl(v,t,'fear','adr','HIS FEAR ALARM','FIRED BY MISTAKE')
    elif t<c['co2']:
        if t<c['races']:a=c['adr'];im=torso(t,a);v,p=view(im,*keys(t,[(a,(150,150,1.6)),(a+.40,(150,330,1.62)),(a+.62,(150,336,1.62)),(c['races'],(150,300,1.9))]));lbl(v,t,'adr','races','ADRENALINE','POURS OUT',None,GOLD)
        elif t<c['sweats']:a=c['races'];im=bigheart(t);v,p=view(im,150,lp(250,246,fwd(t,a,c['sweats'])),lp(1.12,1.24,fwd(t,a,c['sweats']))+.04*beat(t));lbl(v,t,'races','sweats','THE HEART','RACES')
        elif t<c['shakes']:a=c['sweats'];im=face(t,mouth=.35,gaze=(0,-1.2),**FEAR);v,p=view(im,150,lp(210,200,fwd(t,a,c['shakes'])),1.36);sweat(v,p,t,a-.12);lbl(v,t,'sweats','shakes','HE SWEATS','',None,BLU)
        elif t<c['fast']:a=c['shakes'];im,_=handim(t,1.);v,p=view(im,150,lp(262,270,fwd(t,a,c['fast'])),1.2);lbl(v,t,'shakes','fast','HE SHAKES','',None,GOLD)
        else:
            a=c['fast'];im=room(MID[pant(t,2.3)],t);v,p=view(im,*keys(t,[(a,(140,268,1.16)),(c['co2'],(136,252,1.36))]));x,y=p(*MID[0]['pt']['mouth'])
            for j in range(10):
                q=(t*2.3+.5+j*.03)%1
                if q<.6:r=np.random.default_rng(j+int(t*2.3+.5)*7);an=2.75+r.uniform(-.45,.45);d=78*q/.6;X,Y=int(x-8+d*math.cos(an)),int(y+4+d*math.sin(an)*.8);rr=int(3+7*q);k=(np.hypot(_xx-X,_yy-Y)<rr)&(BV<.75*(1-q/.6));v[k]=(214,236,250)
            lbl(v,t,'fast','co2','HE BREATHES','TOO FAST',None,CY)
    elif t<c['not_']:
        if t<c['ting']:a=c['co2'];im=lungs(t,a);v,p=view(im,*keys(t,[(a,(150,300,1.24)),(c['washes'],(150,270,1.16)),(c['ting'],(150,240,1.14))]));lbl(v,t,'co2','washes','FAST BREATHING','',None,CY);lbl(v,t,'washes','ting','WASHES OUT','CARBON DIOXIDE',None,CY)
        elif t<c['tight']:
            a=c['ting'];im=face(t,mouth=.15,**FEAR);X,Y=FACE.px(0,728);A_,pa=view(im,150,Y,2.05);h_,j=handim(t,.15);B_,pb=view(h_,150,262,1.34);v=split(A_,B_,132,176);tingle(v,[(lambda q:(q[0],q[1]-132))(pa(*FACE.px(x,y))) for x,y in((-27,731),(-14,738),(0,739),(14,738),(27,730),(-16,716),(16,716))],t,20)
            tingle(v,[(lambda q:(q[0],q[1]-176+208))(pb(150+(x-150)*1.3,200+(y-150)*1.3)) for x,y in TIPS for _ in(0,1)],t,20);lbl(v,t,'ting','tight',"THAT'S",'THE TINGLING',None,GOLD,374)
        else:
            a=c['tight'];s=.5-.5*math.cos((t-a)*9);im=face(t,BUST,mouth=.4,gaze=(0,-2.5),**FEAR);rings(im,150,302,t,1.,150,4,.78,r0=22,inn=True,w=3.6,col=AL)
            for i in range(8):
                an=i*math.pi/4+.39;R0=96-20*s;x,y=150+R0*math.cos(an),302+R0*.78*math.sin(an);P=np.array([(x-13*math.cos(an),y-13*math.sin(an)),(x+7*math.cos(an)-8*math.sin(an),y+7*math.sin(an)+8*math.cos(an)),(x+7*math.cos(an)+8*math.sin(an),y+7*math.sin(an)-8*math.cos(an))]).astype(np.int32);cv2.fillPoly(im,[P],(255,226,150));cv2.polylines(im,[P],True,(50,8,16),2)
            v,p=view(im,150,250,lp(1.2,1.26,s));lbl(v,t,'tight','not_',"THAT'S THE",'TIGHT CHEST')
    elif t<c['real']:
        im=loopim(t);a=c['not_'];g=c['again'];z=keys(t,[(a,(212,262,2.0)),(c['thinks']-.10,(208,266,2.0)),(c['thinks']+.36,(92,262,2.0)),(g-.02,(90,260,2.0)),(g+.45,(150,146,1.9)),(g+.95,(150,234,1.13)),(c['real'],(150,234,1.12))]);v,p=view(im,*z)
        lbl(v,t,'not_',c['thinks']+.05,'HE NOTICES','ALL OF IT',None,CY);lbl(v,t,c['thinks']+.18,'again',"\"I'M DYING\"",'');lbl(v,t,'again','real','THE THOUGHT','SETS IT OFF AGAIN' if 0 else 'SETS IT OFF')
    elif t<c['first']:
        if t<c['panic']:
            a=c['real'];d=c['isnt'];k=(1-ss(t,d,d+.30));L=SITW[pant(t)];im=room(L,t,1.,.0 if t<d else .55*ss(t,d,d+.3));flames(im,L,t,k*ss(t,a-.05,a+.2)*1.0);x,y=L['pt']['al'];lens(im,*L['pt']['lens'],2.6,t);rings(im,*L['pt']['heart'],t,1.,60,2,1.,r0=5,w=2.6);v,p=view(im,*keys(t,[(a,(130,240,1.3)),(c['danger'],(128,240,1.24)),(c['panic'],(126,234,1.13))]));lbl(v,t,'real','danger','THE FEELING','IS REAL');lbl(v,t,'danger','panic','THE DANGER',"ISN'T",None,GRN)
        else:a=c['panic'];im=face(t,mouth=.2,gaze=dart(t,.4),open=(1.15,1.15),pup=(2.7,2.7),brow=.8,pain=.4);v,p=view(im,150,lp(232,226,fwd(t,a,c['first'])),lp(1.16,1.28,fwd(t,a,c['first'])));lbl(v,t,'panic','first',"IT'S A",'PANIC ATTACK')
    elif t<c['clear']:
        if t<c['attack']:a=c['first'];im=checkim(t);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['attack'],(152,238,1.2))]));ecgmon(v,t);lbl(v,t,'first','check','FIRST TIME?','',None,BLU);lbl(v,t,'check','attack','CHECK HIM','PROPERLY',None,GRN)
        elif t<c['thy']:a=c['attack'];im=attack(t);v,p=view(im,*keys(t,[(a,(160,250,1.16)),(c['thy'],(180,262,1.45))]));lbl(v,t,'attack','thy','A HEART ATTACK','',None)
        elif t<c['like']:a=c['thy'];im=thyroid(t);v,p=view(im,*keys(t,[(a,(150,262,1.2)),(c['like'],(150,262,1.5))]));lbl(v,t,'thy','like','A FAST THYROID','',None,GOLD)
        else:A_,_=view(attack(t),160,250,1.2);B_,_=view(thyroid(t),150,262,1.25);v=split(A_,B_,130,150,212);lbl(v,t,'like','clear','CAN LOOK','LIKE THIS')
    elif t<c['cbt']:
        if t<c['one']:a=c['clear'];im=tests(t,a-1,True);v,p=view(im,150,lp(258,262,fwd(t,a,c['one'])),lp(1.2,1.12,fwd(t,a,c['one'])));d=c['cl2']-.55;tick(v,t-d,234,132,22);tick(v,t-d-.2,234,222,22);tick(v,t-d-.4,234,318,22);lbl(v,t,'clear','nothing','ONCE THOSE','ARE CLEAR',None,GRN);lbl(v,t,'nothing','one',"AND NOTHING'S",'CHANGED',None,GRN)
        else:
            a=c['one'];im=morestrips(t,a);v,p=view(im,*keys(t,[(a,(140,250,1.14)),(c['cbt'],(140,246,1.2))]));b=card(v,t-a-.12,"IT'S A HEART",'ATTACK AGAIN',206);cross(v,t-c['wont'],*b);lbl(v,t,c['wont']+.34,'cbt',"WON'T MAKE IT",'QUIET')
    elif t<c['end']:
        if t<c['teach']:
            a=c['cbt'];w=t<c['talk'];im,d=talkim(t,a,c['teach'],w);s=ss(t,a,c['teach']);cx,cy=(150,150) if w else (150,132);R=44 if w else 46;loopring(im,cx,cy,R,t,open_=.0+.25*s,w=5,arrows=4,spin=420*(t-a)-75*(t-a)**2,col=tuple(int(lp(p_,q_)) if 0 else int(p_+(q_-p_)*s*.5) for p_,q_ in zip(AL,(255,190,70))));put(im,ALS,ALM,cx,cy,.62);lens(im,cx,cy-1,3,t,1-.4*s)
            v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['talk'],(150,256,1.2)),(c['teach'],(150,246,1.2))]) if w else (150,lp(246,240,fwd(t,c['talk'],c['teach'])),1.12));lbl(v,t,'cbt','talk','C.B.T. CAN','',None,GRN);lbl(v,t,'talk','teach','A TALKING','THERAPY',None,GRN)
        elif t<c['daily']:
            a=c['teach'];s=c['stay'];k=ss(t,s,s+.6);on=1-.72*k;L=LOW[pant(t,lp(1.5,.55,ss(t,a,s)))];im=room(L,t,on,.62*k,.9*(1-k*.7),1-.5*k,170);v,p=view(im,*keys(t,[(a,(146,238,1.32)),(s,(144,244,1.22)),(c['daily'],(142,262,1.14))]));lbl(v,t,'hear' if 0 else 'teach','stay','HEAR THE ALARM','');lbl(v,t,'stay','daily','AND STAY','IN THE ROOM',None,GRN)
        else:a=c['daily'];im=pillim(t,a+.05);v,p=view(im,*keys(t,[(a,(150,236,1.16)),(c['end'],(150,244,1.26))]));lbl(v,t,'daily','end','OR A DAILY','MEDICINE',None,GRN)
    else:
        a=c['end'];l=c['looks'];n=c['nofire'];b=n+.98;w=c['nofire']+.02
        if t<l:im=room(SITW[pant(t)],t);v,p=view(im,*keys(t,[(a,(126,234,1.13)),(l,(132,234,1.24))]));lbl(v,t,'end','looks','HIS HEART','IS POUNDING')
        elif t<n:q=fwd(t,l+.05,n-.05);i=(2,1,0,0,1,2,3,4,4)[int(q*8.99)];on=1-.3*q;im=room(MIDL[i],t,on,.35*q,.9);v,p=view(im,150,258,1.13);lbl(v,t,'looks','nofire','HE LOOKS','AROUND',None,BLU)
        else:
            on=max(0,.62*(1-ss(t,n+.05,n+.8)));lamp=.85*ss(t,n,n+.3)*(1-ss(t,b,b+.35))
            if t<b:L=LOOK[(3,2,2,1,2,2)[min(5,int((t-n)/.17))]]
            else:
                i=4-int(fwd(t,b,b+.42)*6);L=JOLT[i] if i>=0 else LIE[pant(t-DUR,.6,3)]
            im=room(L,t,on if on>.03 else 0,lamp,.8*(on/.62));v,p=view(im,*keys(t,[(n,(126,234,1.13)),(DUR,(126,234,1.12))]));lbl(v,t,'nofire',b+.1,"THERE'S",'NO FIRE',None,GRN)
    gauge(v,t)
    return cuts(v,t,c,['lips','tests','so','house','smoke','fire','alarm','loud','adr','races','sweats','shakes','fast','co2','ting','tight','not_','real','panic','first','attack','thy','like','clear','one','cbt','talk','teach','daily','end','looks','nofire'])
if __name__=='__main__':main('smokealarm',frame,DUR,sys.argv)
