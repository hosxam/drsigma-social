"""stage pieces for thinpouch"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thinpouch');sys.path.insert(0,'/home/claude/px')
from facet import Face,canvas
from kit import *
import sect as SE
HERE='/home/claude/px/vid/thinpouch/';pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'));X,Y=X_,Y_;R0=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RV=R0[:VH,:VW];OL=(18,4,14)
ROOM,CALM,WALK,BOWL,TOR,CTA,GROW,SEC=[pk(n) for n in('room','calm','walk','bowl','torso','cta','grow','sect')];TUN=pk('tun_src')['calm'][:24];FC=Face('bust')
CORAL=(246,120,92);TEAL=(60,190,180);RD=hx('3a0408 78080e b0101a dc2a2c f85a4a ffa088')
grow_=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n)))>0
def paste(im,d,dx=0,al=1.,tint=None):
    a,m=d['im'],d['m'];k=m&(R0<al);o=grow_(m)&~m&(R0<al);im[o]=OL;q=a if tint is None else ramp(np.clip((a@np.array([.3,.59,.11]))/255*tint[1]+tint[2],0,.99),tint[0],.8);im[k]=q[k];return im
# ---------------------------------------------------------------- the bathroom
RB_=np.clip(ROOM['im'].astype(float)*1.05+4,0,255).astype(np.uint8)
def room(t):
    im=RB_.copy();fx,fy=ROOM['floor'];s=(((X-fx-14)/62)**2+((Y-fy-2)/13)**2<1)&(R0<.72);im[s]=(im[s]*.55).astype(np.uint8);d=CALM[(0,1,2,3,4,5)[int(t*4)%6]];o=grow_(d['m'])&~d['m'];im[o]=OL;im[d['m']]=d['im'][d['m']]
    for i in range(14):x,y=236-((t*7+i*31)%90)+6*math.sin(t+i),120+((t*9+i*47)%150);k=(int(y),int(x));im[k]=np.minimum(255,im[k].astype(int)+50)
    return im
_bw=np.clip(BOWL['im'].astype(float)*1.20+6,0,255).astype(np.uint8);WM=BOWL['wm'];BX_,BZ_=BOWL['X'],BOWL['Z'];_n=noise(H,W,9,4);WP=hx('0e3c58 1c6484 3490ac 64b8c8 a6dce0 e0f6f4')
RW=hx('6a0814 941020 b81c2a cc3438 e2605a f4a094')
def bowl(t,k=0.):
    """k 0 clear water, 1 all of it red: one flat colour"""
    im=_bw.copy();r=np.hypot(BX_,BZ_)*1000;v=.40+.13*np.sin(BX_*80+t*2.2+_n)+.05*_n+.10*np.sin(r*.22-t*9)*np.exp(-r/90);im[WM]=ramp(np.clip(v,0,.99),WP,.8)[WM]
    if k>0:q=WM&(r+9*_n<190*k)&(R0<1.2*k+.2);im[q]=ramp(np.clip(v*.8+.02,0,.99),RW,.8)[q]
    h=WM&(np.hypot(BX_+.045,BZ_+.05)<.020)&(R0<.6);im[h]=(244,250,246);return im
# ---------------------------------------------------------------- gauges: always on screen
def gauges(v,t,lv,t0=-1,warn=False,big=False):
    y=22 if t0<0 else int(lp(-40,22,ss(t,t0,t0+.14)));h=36
    def box(x,w,c):
        v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=OL;v[max(0,y):y+h,x:x+w]=(16,24,38);v[max(0,y):max(0,y+2),x:x+w]=c
    if y<2:return
    low=lv<.42;c=(236,64,70);box(10,150,c);txt(v,(17,y+h//2+1),'BLOOD',VT(32),(255,226,214),'lm');n=8
    for i in range(n):
        x=88+i*8;f=cl(lv*n-i);v[y+9:y+28,x:x+6]=(58,20,30)
        if f>.05:hh=int(19*f);v[y+28-hh:y+28,x:x+6]=c if not(low and int(t*3)%2) else (255,150,110);v[y+28-hh:y+30-hh,x:x+6]=(255,170,150)
    box(170,92,TEAL);txt(v,(177,y+15),'PAIN',VT(32),(206,244,236),'lm');txt(v,(253,y+15),'0',VT(32),(120,240,214),'rm');v[y+30:y+32,177:254]=(40,96,96);x=177+int((t*46)%77);v[y+30:y+32,max(177,x-14):x]=(150,255,230)
def dial(im,t,cy=262,shk=0.):
    """a huge pain dial whose needle will not leave zero"""
    cx,R=150,104;r=np.hypot(X-cx,Y-cy);sh=np.hypot(X-cx-8,Y-cy-10)<R;im[sh]=(im[sh]*.5).astype(np.uint8);k=r<R;v=.66-.30*((X-cx)*.6+(Y-cy)*.8)/R;im[k]=ramp(np.clip(v,0,.99),hx('12243a 1e3c58 34607e 5c8ea6 98c0cc d8ecee'),.8)[k];f=r<R-11;v=.93-.10*(r/R)**3+.02*SE.n1;im[f]=ramp(np.clip(v,0,.99),hx('8c8474 b8ae98 d8ceb4 ece4cc f8f2e0 fffaee'),.8)[f];im[np.abs(r-R)<1.4]=OL;im[np.abs(r-R+11)<1.2]=OL
    a=np.degrees(np.arctan2(Y-cy,X-cx));u=((a-150)%360)/240.;z=(u<=1)&(r>R-30)&(r<R-16);C=hx('34b49c 8cc060 f0c040 f08a38 e2464a c01c38');im[z]=C[np.clip((u*6),0,5).astype(int)][z];im[(u<=1)&((np.abs(r-R+30)<.9)|(np.abs(r-R+16)<.9))]=OL
    for i in range(7):b=math.radians(150+40*i);cv2.line(im,(int(cx+(R-16)*math.cos(b)),int(cy+(R-16)*math.sin(b))),(int(cx+(R-34)*math.cos(b)),int(cy+(R-34)*math.sin(b))),OL,2)
    b=math.radians(150+shk);e=(int(cx+(R-26)*math.cos(b)),int(cy+(R-26)*math.sin(b)));q=(int(cx-16*math.cos(b)),int(cy-16*math.sin(b)));cv2.line(im,(q[0]+3,q[1]+4),(e[0]+3,e[1]+4),(150,140,120),5);cv2.line(im,q,e,OL,8);cv2.line(im,q,e,(222,50,60),4);cv2.circle(im,(cx,cy),11,OL,-1);cv2.circle(im,(cx,cy),9,(60,84,110),-1);cv2.circle(im,(cx-3,cy-3),3,(190,216,226),-1)
    txt(im,(cx,cy+42),'PAIN',VT(48),(30,34,52),'mm');txt(im,(cx,cy-38),'ZERO',VT(48),(20,140,126),'mm')
# ---------------------------------------------------------------- his belly, then what is inside
WBG=bgd('5a8c90 6ea4a6 86bab8 a6d0ca c8e4dc',5,(210,120,130));XBG=bgd('06101c 0a1a2c 10283e 183a54',7,(150,300,150));GH=hx('08182a 0e2a42 18425e 285e7c 40809c 68a6bc')
def belly(t):im=WBG.copy();d=TOR['hand'];dy=int(round(1.2*math.sin(t*2.4)));return paste(im,dict(im=np.roll(d['im'],dy,0),m=np.roll(d['m'],dy,0)))
def _ins():
    im=XBG.copy();paste(im,TOR['hand'],tint=(GH,.72,.02));paste(im,TOR['sp'],tint=(hx('123048 1e4a66 34708c 5c9cb2 90c4ce'),.75,.02));paste(im,TOR['pel'],tint=(hx('123048 1e4a66 34708c 5c9cb2 90c4ce'),.75,.02));return im
INS=_ins();COLP=[(143,466),(142,440),(136,410),(118,392),(120,376),(148,378),(160,394),(190,400),(208,380),(220,330),(230,270),(238,214)]
def inside(t,k):
    """k 0..1 : shirt gives way to the picture inside"""
    im=belly(t);q=R0<k;im[q]=INS[q];d=TOR['colon'];c=d['m']&(R0<k*1.2-.1);g=grow_(d['m'],7)&~d['m']&(R0<.6*k);im[g]=(255,150,110);im[c]=d['im'][c];return im
# ---------------------------------------------------------------- the pouches from outside
GBG=bgd('14081c 24102c 381a40 522a56',9,(110,220,130))
def outside(k,t=0.):
    f=GROW['fr'][int(round(cl(k)*9))];im=GBG.copy();sh=np.roll(np.roll(f['m'],12,0),9,1);im[sh]=(im[sh]*.55).astype(np.uint8);return paste(im,f)
# ---------------------------------------------------------------- the section
def seq(n,k):f=SEC[n];return f[int(round(cl(k)*(len(f)-1)))].copy()
cy1,r1,nw1=SE.geo(1.);TXY=(SE.XH+r1*1.0*math.cos(SE.TEAR),cy1+r1*math.sin(SE.TEAR))
_P=bez([(TXY[0]-1,TXY[1]+3),(TXY[0]-10,cy1-10),(150,cy1+20),(151,cy1+r1+20),(149,330),(150,400)],60);_P2=bez([(150,400),(151,446),(172,452),(320,452)],50);SPT=np.concatenate([_P,_P2[1:]]);_d=np.r_[0,np.cumsum(np.hypot(*np.diff(SPT,axis=0).T))];SU=np.arange(0,_d[-1],2.);SPT=np.stack([np.interp(SU,_d,SPT[:,i]) for i in(0,1)],1)
def stream(im,t,t0,s=1.,stop=99.):
    """a clean red stream: from the open artery, through the neck, down into the hollow, away to the right"""
    if t<t0:return
    front=(t-t0)*430;back=max(0,(t-stop)*430);i=np.nonzero((SU<front)&(SU>=back))[0]
    if len(i)==0:return
    wob=np.stack([1.3*np.sin(SU*.075-t*15),0*SU],1);w=(2.6+3.2*np.clip(SU/120,0,1)+1.1*np.sin(SU*.11-t*19))*s;P=SPT+wob
    for e,c in((1.6,OL),(0,tuple(int(a) for a in RD[2])),(-1.6,tuple(int(a) for a in RD[3]))):
        for j in i:
            r=w[j]+e
            if r>.6:cv2.circle(im,(int(round(P[j,0]-(e<0)*.8)),int(round(P[j,1]))),int(round(r)),c,-1)
    for j in i:
        if (SU[j]-t*300)%46<14:im[int(P[j,1]),int(np.clip(P[j,0]-w[j]*.45,0,W-1))]=(255,176,150)
    if front>_d[-1]*.5:                                    # a shallow run along the floor of the bowel
        q=ss(t,t0+.5,t0+1.4)*(1-ss(t,stop+.3,stop+1.1));yy=463-9*q*s+1.2*np.sin(X*.09-t*9);k=(Y>yy)&(im.astype(int).sum(-1)<330)&(Y<470)&(X>118-60*q)&(R0<.95);im[k]=ramp(np.clip(.55-.03*(Y-yy)+.05*SE.n1,0,.99),RD,.8)[k]
def cellsrun(im,t,k=1.,n=9):
    """red cells inside the artery, up to the dome"""
    Q=SE.path(k)
    for i in range(n):u=(t*.28+i/n)%1;x,y=Q[int(u*239)];cv2.circle(im,(int(x),int(y)),2,(90,8,16),-1);cv2.circle(im,(int(x),int(y)),1,(255,170,140),-1)
def drip(im,t,t0,rate=1.4):
    for j in range(3):
        q=((t-t0)*rate+j*.36)%1;y=lp(TXY[1]+8,452,q*q);x=np.interp(y,SPT[:,1][:150],SPT[:,0][:150])
        cv2.circle(im,(int(x),int(y)),4,OL,-1);cv2.circle(im,(int(x),int(y)),3,tuple(int(a) for a in RD[2]),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(255,170,150),-1)
def clot(im,k):
    r=7*k
    if r<1:return
    for ox,oy,q in((-4,4,.8),(4,6,.8),(0,3,1.)):M.blob(im,TXY[0]+ox*k,TXY[1]+oy*k+1,r*q,r*q*.9,hx('2a0408 560a12 861822 b03034 cc5450'),OL)
# ---------------------------------------------------------------- inside the bowel, by camera
MOUTH=[(85,142),(70,108),(50,66)]
def tun(i):return TUN[int(cl(i,0,23))].copy()
def mouth(i):return np.interp(i,[0,8,15],[86,70,53]),np.interp(i,[0,8,15],[143,110,72])
def scope(v):
    """the cut-corner picture of a real scope"""
    y,x=np.mgrid[0:VH,0:VW];a,b=np.abs(x-135),np.abs(y-222);d=np.maximum(np.maximum(a-124,b-152),(a+b-236)*.72);v=v.copy();v[d>0]=(6,8,16);v[(d>-3)&(d<=0)]=(44,70,92);return v
def tpour(im,i,t,t0,s=1.):
    """a red ribbon runs from the mouth of one pouch down the wall"""
    if t<t0:return
    x0,y0=mouth(i);P=bez([(x0,y0),(x0-14,y0+70),(x0-22,y0+150),(x0+20,y0+240),(x0+70,H-10),(x0+100,H+10)],120);n=int(cl((t-t0)/.55)*119)
    for e,c in((2,(52,4,14)),(0,tuple(int(a) for a in RD[2])),(-2,tuple(int(a) for a in RD[3]))):
        for j in range(n):
            r=(3+j*.085+1.2*math.sin(j*.3-t*16))*s+e
            if r>.6:cv2.circle(im,(int(P[j,0]+2*math.sin(j*.12-t*5)-(e<0)*1.5),int(P[j,1])),int(r),c,-1)
    for j in range(0,n,3):
        if (j-t*60)%22<7:im[int(min(H-1,P[j,1])),int(cl(P[j,0]-3-j*.03,0,W-1))]=(255,186,160)
# ---------------------------------------------------------------- hospital front
def _hosp():
    n=noise(H,W,14,3);n2=noise(H,W,1.1,5);v=.40+.10*n+.35*(1-Y/200.);im=ramp(np.clip(v,0,.99),hx('1a1438 2c1e52 4a2c6a 78407c b05c84 e28a84 f8c090'),.95).copy();r=np.random.default_rng(4)
    k=Y>92;v=.58+.03*n2-.16*np.abs(X-150)/150+.05*n;b=((Y%34)<2)|(((X+17*((Y//34)%2))%50)<2);v=v-.12*b;im[k]=ramp(np.clip(v,0,.99),hx('20283c 344058 505f7a 74869e 9eb0c0 c8d4da ecf2f2'),.8)[k];im[(Y>90)&(Y<94)]=OL
    for x in(20,250):
        for y in(120,200):q=(X>x)&(X<x+34)&(Y>y)&(Y<y+52);im[q]=ramp(np.clip(.5+.4*(y+52-Y)/52,0,.99),hx('6a4a2a b07c3c e8b85c fce49c fff6cc'),.8)[q];im[grow_(q)&~q]=OL;im[q&(np.abs(X-x-17)<1.2)]=OL
    q=(X>74)&(X<226)&(Y>140)&(Y<182);im[grow_(q,5)]=OL;im[q]=(204,34,50);im[q&(Y<143)]=(246,110,104)
    k=(Y>404);p=(Y-404)/116.;v=.42-.10*p+.04*n2+.30*np.exp(-((X-150)/(30+90*p))**2);im[k]=ramp(np.clip(v,0,.99),hx('141826 22283a 343c52 4e5870 74809a a8b4c2 dce8e8'),.85)[k]
    im[(Y>402)&(Y<406)]=OL;im=im.astype(np.uint8);txt(im,(150,161),'HOSPITAL',VT(32),(255,250,240),'mm');q=(X>86)&(X<214)&(Y>194)&(Y<404);im[grow_(q,9)]=OL;im[grow_(q,7)&~q]=(150,170,186);g=.62+.30*np.exp(-(((X-150)/60)**2+((Y-250)/90)**2));im[q]=ramp(np.clip(g+.03*n2,0,.99),hx('3a8a94 62b4b4 98d8d0 ccf0e4 f0fff6'),.8)[q]
    # the corridor behind the doors
    for d in(0,1,2):s=1-.26*d;x0,x1,y1=150-64*s,150+64*s,404-46*d;im[(np.abs(X-x0)<1.)&(Y<y1)&(Y>200+22*d)]=(70,140,146);im[(np.abs(X-x1)<1.)&(Y<y1)&(Y>200+22*d)]=(70,140,146);im[(np.abs(Y-y1)<1)&(X>x0)&(X<x1)]=(70,140,146);kk=(np.abs(X-150)<22*s)&(np.abs(Y-206-24*d)<3-d*.6);im[kk]=(255,255,240)
    for dx,dy in((0,1),(1,0)):im[(np.abs(X-150)<(16 if dx else 5))&(np.abs(Y-292)<(5 if dx else 16))]=(214,40,56)
    return im
HOS=_hosp();DQ=(X>86)&(X<214)&(Y>194)&(Y<404)
def hospital(t,op,k):
    im=HOS.copy();w=64*(1-op)
    for s in(-1,1):
        x0,x1=(86,86+w) if s<0 else (214-w,214);q=DQ&(X>=x0)&(X<=x1)
        if w>1:im[q]=np.clip(im[q]*np.array([.45,.58,.66])+np.array([20,44,60]),0,255).astype(np.uint8);e=q&((np.abs(X-x0)<2.5)|(np.abs(X-x1)<2.5));im[e]=(190,206,216);im[q&(np.abs((X-Y*.5)%70-20)<4)]=(150,196,206)
    d=WALK[int(t*13)%8];sc=lp(1.02,.60,k);y=lp(330,302,k);sh=(((X-150)/(52*sc))**2+((Y-(y+232*sc))/(9*sc))**2<1);im[sh]=(im[sh]*.5).astype(np.uint8);put(im,d['im']*0+np.array(OL,np.uint8),grow_(d['m']),150,y,sc);put(im,d['im'],d['m'],150,y,sc);return im
# ---------------------------------------------------------------- the bags
def _cur():
    n=noise(H,W,1.1,5);v=.50+.20*np.sin(X*.16+.6*np.sin(Y*.012))+.07*np.sin(X*.41+1)-.12*Y/H+.03*n;im=ramp(np.clip(v,0,.99),hx('3a1c3c 582e54 7c446c a45e82 c88296 e4aaac f6d2c6'),.85).copy();k=Y<30;im[k]=ramp(np.clip(.8-.03*np.abs(Y-14),0,.99),hx('2c343e 56636e 86949e b6c2ca e0e8ec ffffff'),.7)[k];im[(Y>29)&(Y<32)]=OL;return im.astype(np.uint8)
CUR=_cur()
def bag(im,x,y,pal,lev,t,name,col,sw=0.):
    w,h=88,150;x=x+sw;q=np.maximum(np.abs(X-x)/(w/2),np.abs(Y-y-h/2)/(h/2));e=((np.abs(X-x)/(w/2))**6+(np.abs(Y-y-h/2)/(h/2))**6);m=e<1;s=np.roll(np.roll(m,10,0),8,1);im[s]=(im[s]*.6).astype(np.uint8)
    cv2.line(im,(int(x),int(y-30)),(int(x),int(y+4)),OL,7);cv2.line(im,(int(x),int(y-30)),(int(x),int(y+4)),(196,208,218),3);v=.86-.18*(X-x)/w-.10*(Y-y)/h;im[m]=ramp(np.clip(v,0,.99),hx('8aa0ae b6c8d0 d8e6e8 f2fafa ffffff'),.8)[m]
    top=y+18+(h-26)*(1-lev)+1.5*np.sin(X*.12+t*4);f=m&(e<.80)&(Y>top);v=.60-.34*(X-x)/w+.10*np.exp(-((X-x+24)/6)**2)+.03*SE.n1;im[f]=ramp(np.clip(v,0,.99),pal,.8)[f];im[f&(Y<top+2)]=pal[-1];im[(np.abs(e-1)<.10)]=OL
    k=(np.abs(X-x)<31)&(np.abs(Y-y-74)<17);im[k]=(248,244,232);im[grow_(k)&~k]=OL;im[k&(Y<y+61)]=col;txt(im,(int(x),int(y+77)),name,SK,(26,24,40),'mm')
    cv2.line(im,(int(x),int(y+h)),(int(x),int(y+h+12)),OL,11);cv2.line(im,(int(x),int(y+h)),(int(x),int(y+h+12)),(206,220,228),7);y2=int(y+h+12);cv2.rectangle(im,(int(x)-11,y2),(int(x)+11,y2+46),OL,-1);cv2.rectangle(im,(int(x)-9,y2+2),(int(x)+9,y2+44),(214,234,238),-1);cv2.rectangle(im,(int(x)-9,y2+28),(int(x)+9,y2+44),tuple(int(a) for a in pal[-3]),-1);d=(t*2.6)%1;cv2.circle(im,(int(x),int(y2+5+22*d*d)),3,tuple(int(a) for a in pal[-3]),-1)
    P=np.round(bez([(x,y2+46),(x,y2+100),(150,y2+110),(150,540)],30)).astype(np.int32);cv2.polylines(im,[P],False,OL,7);cv2.polylines(im,[P],False,tuple(int(a) for a in pal[-3]),4);cv2.polylines(im,[P-[1,0]],False,tuple(int(a) for a in pal[-2]),1)
FLU=hx('2c78a8 4a9cc8 74bee0 a8dcf0 dcf6fc');BLD=hx('4a0610 7a0c18 a41822 c83034 ee7c70')
def bags(t,t0,t1):
    im=CUR.copy();y=lp(-240,96,ss(t,t0-.05,t0+.28));bag(im,96,y,FLU,lp(.92,.55,ss(t,t0,t0+2)),t,'FLUID',(60,150,200),2*math.sin(t*3)*math.exp(-max(0,t-t0)*2))
    if t>t1-.1:y=lp(-240,96,ss(t,t1-.08,t1+.22));bag(im,206,y,BLD,lp(.90,.72,ss(t,t1,t1+1.5)),t,'BLOOD',(200,40,56),2*math.sin(t*3.2)*math.exp(-max(0,t-t1)*2))
    return im
# ---------------------------------------------------------------- the fork
def fork(v,t,t0,mode):
    """a pressure trace and the two roads"""
    v[:]=ramp(np.clip(.34+.10*SE.n3[:VH,:VW]+.22*np.exp(-(((X[:VH,:VW]-135)/110)**2+((Y[:VH,:VW]-160)/90)**2)),0,.99),hx('0a1222 101e34 1a304c 28466a'),.9);x0,x1,y0,y1=18,252,84,210;v[y0-4:y1+4,x0-4:x1+4]=OL;v[y0-2:y1+2,x0-2:x1+2]=(120,140,156);v[y0:y1,x0:x1]=(6,20,26);v[y0:y1:14,x0:x1]=(12,44,50);v[y0:y1,x0:x1:14]=(12,44,50);txt(v,(x0+8,y0+17),'PRESSURE',VT(32),(170,220,216),'lm');c=(90,240,180) if mode==0 else (255,96,90);P=[]
    for x in range(x0+3,x1-3):
        q=(x-x0)/(x1-x0);s=t-(1-q)*1.7;ph=(s*1.6)%1;b=math.exp(-((ph-.2)/.09)**2)+.38*math.exp(-((ph-.50)/.10)**2);fall=0 if mode==0 else 40*ss(q,.05,.95);P.append((x,int(y1-46-(34*b)*(1-.6*fall/40)+fall*.72)))
    P=np.array(P,np.int32);cv2.polylines(v,[P],False,tuple(int(a*.4) for a in c),5);cv2.polylines(v,[P],False,c,2);cv2.circle(v,tuple(int(a) for a in P[-1]),4,(255,255,255),-1)
    for i,(s,yy,cc) in enumerate((('STEADY',250,(30,150,120)),('STILL POURING',312,(204,44,58)))):
        on=i==mode;q=ss(t,t0+.04,t0+.16) if on else 0;dx=int(8*q);xa,xb=26-dx,244+dx;v[yy+4:yy+48,xa+4:xb+4]=(4,6,12);v[yy-2:yy+46,xa-2:xb+2]=OL;v[yy:yy+44,xa:xb]=cc if on else (44,56,76);v[yy:yy+3,xa:xb]=tuple(min(255,a+70) for a in (cc if on else (44,56,76)));txt(v,(135,yy+23),s,VT(32),(255,252,244) if on else (120,136,156),'mm')
    return v
# ---------------------------------------------------------------- CT of the vessels
CP=hx('02050a 0a1018 141e2a 243242 3a4c5e 58707e 82989e aebcbc d8e0da fffff6')
def _ct():
    g=np.full((H,W),.05);b=np.hypot((X-150)/170,(Y-270)/330)<1;g+=np.where(b,.10+.02*noise(H,W,9,3),0);L=lambda n:(CTA[n]['im']@np.array([.3,.59,.11]))/255.;k=CTA['colon']['m'];g[k]=.17+.20*L('colon')[k];k=CTA['bone']['m'];g[k]=np.maximum(g[k],.22+.36*L('bone')[k]);return g,L('art')
CTG,CTL=_ct();LEAK=(181,303);_cn=[noise(H,W,.8,i) for i in range(5)]
def ct(t,t0,tl):
    q=ss(t,t0+.05,t0+.75);g=CTG+.018*_cn[int(t*15)%5];m=CTA['art']['m']&(Y<-20+560*q);g=np.where(m,.80+.24*CTL,g);fr=np.abs(Y-(-20+560*q))<10;g=np.where(m&fr,1.,g);im=ramp(np.clip(g,0,.99),CP,.8).astype(np.uint8)
    P=np.round(bez([(170,268),(176,284),LEAK],12)).astype(np.int32)
    if t>tl-.2:
        cv2.polylines(im,[P],False,(255,250,230),2);k=ss(t,tl-.05,tl+.9);r=np.hypot((X-LEAK[0])/1.3,Y-LEAK[1])+2.2*SE.n4;b=r<3+9*k;im[b]=(255,248,220);e=(r<6+13*k)&~b&(R0<.55);im[e]=(255,190,96)
    return im
# ---------------------------------------------------------------- small signs
def chips(v,t,rows,y,x=20,h=38):
    """rows: (time, text, 'x' or 'ok')"""
    for i,(a,s,kind) in enumerate(rows):
        if t<a:continue
        w=int((58+len(s)*13.4)*ss(t,a,a+.11));yy=y+i*(h+8);v[yy+3:yy+h+3,x+3:x+w+3]=(6,6,10);v[yy-2:yy+h+2,x-2:x+w+2]=OL;v[yy:yy+h,x:x+w]=(240,234,214)
        if t<a+.11:continue
        txt(v,(x+44,yy+h//2+1),s,VT(32),(24,20,34),'lm');k=ss(t,a+.10,a+.26);cx,cy=x+22,yy+h//2
        if kind=='x':
            for q,(p,r) in enumerate((((-9,-9),(9,9)),((9,-9),(-9,9)))):
                u=cl(k*2-q)
                if u>0:cv2.line(v,(cx+p[0],cy+p[1]),(int(cx+lp(p[0],r[0],u)),int(cy+lp(p[1],r[1],u))),(214,36,54),6)
        else:
            u=cl(k*2);cv2.line(v,(cx-11,cy),(int(cx-11+7*u),int(cy+8*u)),(214,60,50),6)
            if k>.5:u=k*2-1;cv2.line(v,(cx-4,cy+8),(int(cx-4+15*u),int(cy+8-18*u)),(214,60,50),6)
def bigtag(v,t,a,s,y,col=(204,44,58)):
    w=int((24+len(s)*20)*ss(t,a,a+.13));x=(VW-w)//2;v[y+4:y+50,x+4:x+w+4]=(6,6,10);v[y-2:y+48,x-2:x+w+2]=OL;v[y:y+46,x:x+w]=col;v[y:y+3,x:x+w]=tuple(min(255,c+70) for c in col)
    if t>a+.13:txt(v,(VW//2,y+24),s,VT(48),(255,250,240),'mm')
def ring(v,x,y,r,t,c=(255,226,150)):z=(t*1.3)%1;cv2.circle(v,(int(x),int(y)),int(r),OL,4);cv2.circle(v,(int(x),int(y)),int(r),c,2);cv2.circle(v,(int(x),int(y)),int(r+22*z),c,1)
def bell(im,t,x,y,k):
    """an alarm bell on a plate, its wire cut: the clapper hangs still"""
    s=ss(k,0,.12)
    if s<.05:return
    R=int(46*s);cv2.circle(im,(x+6,y+8),R+8,(10,6,16),-1);cv2.circle(im,(x,y),R+8,OL,-1);cv2.circle(im,(x,y),R+6,(70,84,104),-1);r=np.hypot(X-x,Y-y);k_=r<R;v=.62-.34*((X-x)*.6+(Y-y)*.8)/max(R,1)-.10*(np.abs(r-R*.62)<1.5);im[k_]=ramp(np.clip(v,0,.99),hx('3a0610 6d0f1c a81e2a d63f3f f07a66 ffc4ae'),.8)[k_];im[np.abs(r-R)<1.3]=OL;cv2.circle(im,(x,y),int(9*s),OL,-1);cv2.circle(im,(x,y),int(7*s),(214,222,230),-1)
    for a in((x-R+10,y+R+4,x-R+4,y+R+34),(x-R-2,y+R+62,x-R+8,y+R+110)):
        P=np.round(bez([(a[0],a[1]),(a[0]-6,(a[1]+a[3])/2),(a[2],a[3])],10)).astype(np.int32);cv2.polylines(im,[P],False,OL,8);cv2.polylines(im,[P],False,(236,176,50),4)
    for q in(-3,0,3):cv2.line(im,(x-R+4+q,y+R+33),(x-R+4+q*2,y+R+42),(214,130,70),1);cv2.line(im,(x-R-2+q,y+R+62),(x-R-2+q*2,y+R+53),(214,130,70),1)
