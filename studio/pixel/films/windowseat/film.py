"""windowseat: eleven hours in a window seat, the calf pump is off, blood sets in the pocket behind a valve."""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/windowseat"]
from kit import *
import kit,art,col as K
V_='/home/claude/px/vid/windowseat/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
C,DUR=cues('windowseat',dict(want=('didnt want',0,-.12),never=('she never',0,-.06),what=('what was',0,-.10),falls=('blood falls',0,-.12),coming=('coming back',0,-.10),pump=('theres no',0,-.08),only=('only your',0,-.12),step=('every step',0,-.10),sq=('squeezes the',0,-.02),valves=('and little',0,-.06),stop=('stop the',0,-.05),but=('but she',0,-.12),slows=('so the',0,-.10),pocket=('and behind',0,-.10),hardly=('where it',0,-.04),oxy=('the oxygen',0,-.08),sets=('and the',0,-.06),jelly=('like jelly',0,-.04),
 two=('two days',0,-.12),one=('one calf',0,-.06),aches=('and it',0,-.05),muscle=('a pulled',0,-.12),didnt=('she didnt',1,-.06),rub=('so dont',0,-.10),score=('score it',0,-.06),wells=('its called',0,-.04),twop=('two points',0,-.06),scan=('scan the',0,-.10),fewer=('fewer',0,-.10),blood=('start with',0,-.10),dd=('called a',0,-.05),neg=('if thats',0,-.08),unl=('a clot',0,-.05),there=('if its',0,-.10),thin=('a blood',1,-.10),grow=('stop it',0,-.05),br=('breathless',0,-.12),chest=('or chest',0,-.04),nxt=('next time',0,-.14),walk=('go for',0,-.10)),tail=1.35)
c=C;c['wake']=c['nxt']+.52;LOOP=round(DUR-.42,3);c['emer']=c['chest']+.72;TL=np.tile(B8+.5,(90,80));TQ=TL[:H,:W]
TEAL=(20,150,138);AM=(214,140,30);BL=(60,120,214);COR=(214,66,80)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def kf(t,K_):return float(np.interp(t,[a for a,_ in K_],[b for _,b in K_]))
def glow(im,x,y,r,cc,a):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X_[y0:y1,x0:x1]-x,Y_[y0:y1,x0:x1]-y)/r;k=np.clip(1-d,0,1)*a>TQ[y0:y1,x0:x1]*.9;s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.55+np.array(cc)*.45,0,255).astype(np.uint8)
def arrow(v,x,y,dx,dy,s=1.,cc=(255,206,60)):
    n=math.hypot(dx,dy)+1e-6;u=np.array([dx/n,dy/n]);w=np.array([-u[1],u[0]]);q=np.array([x,y],float);P=np.array([q+u*16*s,q+w*12*s,q+w*5*s,q-u*14*s+w*5*s,q-u*14*s-w*5*s,q-w*5*s,q-w*12*s]).astype(np.int32);cv2.fillPoly(v,[P],cc);cv2.polylines(v,[P],True,(24,12,30),2)
# ---------------------------------------------------------------- score: flow against clot
FK=[(0,0),(c['step'],3),(c['sq'],3),(c['sq']+.25,9.5),(c['valves'],6),(c['but'],5),(c['but']+.4,2.5),(c['slows'],2.2),(c['pocket'],.8),(c['oxy'],.25),(c['sets'],0),(c['there'],0),(c['nxt'],0),(c['walk'],1),(c['walk']+.5,9),(DUR,9)]
CK=[(0,0),(c['sets'],0),(c['jelly'],3),(c['two'],6),(c['there'],8),(c['thin']+.4,8.6),(c['br'],8.6),(c['nxt'],0),(DUR,0)]
def hud(v,t,t0=0.,clot=True,fx=14):
    y=int(lp(-60,22,ss(t,t0,t0+.18)))
    fl=kf(t,FK);ck=kf(t,CK)
    for x,w,nm,val,cc in([(fx,116,'FLOW',fl,(70,200,226) if fl>1.2 else (240,170,50))]+([(140,116,'CLOT',ck,(236,64,70))] if clot else [])):
        a,b=max(0,y),max(0,y+44)
        if b<=a:continue
        v[a+3:b+3,x+3:x+w+3]=(v[a+3:b+3,x+3:x+w+3]*.35).astype(np.uint8);v[a:b,x:x+w]=(240,230,210);v[a+1:b-1,x+1:x+w-1]=(16,20,48)
        if y>=0:
            txt(v,(x+8,y+2),nm,VT(32),(246,240,226));n=10;s=(w-14)/n
            for i in range(n):
                xx=int(x+7+i*s);k=cl(val-i);v[y+31:y+39,xx:xx+int(s)-2]=(46,52,86)
                if k>.05:v[y+39-max(2,int(8*k)):y+39,xx:xx+int(s)-2]=cc
# ---------------------------------------------------------------- the cabin
WD,MD_,LW,TP,WKK=pk('wide'),pk('med'),pk('low'),pk('tap'),pk('walk')
NI=hx('050a22 0a1436 12224e 1c3468 2c4c86');DN=hx('1c2250 46386e 8a4c74 d07258 f4b060')
def sky(im,m,h,t,bright=1.):
    """h hours into the flight: stars slide, the moon crosses, dawn at the end"""
    if not m.any():return
    dn=ss(h,8.6,11);g=np.clip((Y_/H*1.5)*4+TQ*.9,0,4).astype(int);q=NI[g]*(1-dn)+DN[g]*dn;q=q.astype(np.uint8);rr=np.random.default_rng(6)
    if dn<.8:
        xs=((rr.uniform(0,W,420)+h*46+t*3)%W).astype(int);ys=rr.integers(0,H,420);q[ys,xs]=(226,234,255)
    mx=lp(-30,W+60,(h/9.)%1.2);d=np.hypot(X_-mx,Y_-(205+26*math.cos(h*.5)));q[d<13]=(250,244,214);q[(d<13)&(np.hypot(X_-mx-4,Y_-200-26*math.cos(h*.5))<3)]=(214,206,178);im[m]=q[m]
def clock(v,x,y,h,R=30):
    cv2.circle(v,(x+3,y+4),R+3,(8,8,22),-1);cv2.circle(v,(x,y),R+3,(16,16,40),-1);cv2.circle(v,(x,y),R+1,(214,66,80),-1);cv2.circle(v,(x,y),R-2,(16,16,40),-1);cv2.circle(v,(x,y),R-3,(250,244,226),-1)
    for i in range(12):a=i*math.pi/6;r0=R-(10 if i%3==0 else 7);cv2.line(v,(int(x+r0*math.sin(a)),int(y-r0*math.cos(a))),(int(x+(R-5)*math.sin(a)),int(y-(R-5)*math.cos(a))),(60,56,80),2 if i%3==0 else 1)
    k=h/11
    if k>.01:
        P=[(x,y)]+[(x+(R-9)*math.sin(a),y-(R-9)*math.cos(a)) for a in np.linspace(0,h/12*2*math.pi,40)];z=np.zeros(v.shape[:2],np.uint8);cv2.fillPoly(z,[np.array(P).astype(np.int32)],1);z=z>0;v[z]=(v[z]*.45+np.array((240,150,80))*.55).astype(np.uint8)
    for a,L,w in((h/12*2*math.pi,R*.46,4),(h*2*math.pi,R*.68,2)):cv2.line(v,(x,y),(int(round(x+L*math.sin(a))),int(round(y-L*math.cos(a)))),(26,22,44),w)
    cv2.circle(v,(x,y),3,(206,40,60),-1)
def zz(v,x,y,t,al=1.):
    for i in range(3):
        q=(t*.55+i/3)%1;s=5+int(6*q);xx,yy=int(x+10+22*q+3*math.sin(t*3+i)),int(y-52*q)
        if q<.94:
            for cc,o,th in(((14,14,40),1,3),((236,240,255),0,1 if s<8 else 2)):cv2.polylines(v,[np.array([(xx,yy),(xx+s,yy),(xx,yy+s),(xx+s,yy+s)])+o],False,cc,th)
def fr_(o,h,t):im=o['im'].copy();sky(im,o['sky'],h,t);return im
HR=lambda t:11*(.35*cl((t-.16)/(c['want']-.26))+.65*ss(t,.16,c['want']-.10))
def brr(t):return .5+.5*math.sin(t*2.6)
# ---------------------------------------------------------------- her as glass in the seat
from scipy.ndimage import gaussian_filter1d as gf1
BO=pk('body');PA=gf1(BO['path'],7,axis=0,mode='nearest');HTB=HB[4]
INK=bgd('050818 0a1028 121c42 1c2c60 2e468a',4,(150,250,150))
def rimlay(im,r,al=1.,tint=(130,170,240),lite=(206,226,255)):
    m=r['m'];k=m&(TQ<.7*al);im[k]=np.clip(im[k]*.72+np.array([14,24,58]),0,255).astype(np.uint8);f=np.clip(1-r['nz'].astype(float),0,1)**1.2;lv=np.round((f*1.2+(TQ-.5)*.22)*5)/5*al;k=m&(lv>.18);im[k]=np.clip(im[k]*(1-.55*lv[k][:,None])+np.array(tint)*lv[k][:,None]*.9,0,255).astype(np.uint8);e=dil(m)&~m;im[e&(TQ<al)]=lite
def body(t,mode):
    im=INK.copy();s=BO['seat'];k=s['m'];im[k]=(s['im'][k]*.55).astype(np.uint8);rimlay(im,BO['rim']);b=BO['bone'];k=b['m'];im[k]=(im[k]*.25+b['im'][k]*np.array([.62,.66,.86])*.75).astype(np.uint8)
    q=np.round(PA).astype(np.int32)
    for w,cc in((11,(228,236,255)),(8,(10,12,52)),(6,(56,82,190)),(2,(140,170,246))):cv2.polylines(im,[q],False,cc,w)
    n=len(PA)-1;a=c['falls'];b_=c['coming']
    fill=ss(t,a+.1,b_-.1);F=int(n*.27*fill)
    if F>2:
        for w,cc in((6,(150,28,84)),(3,(226,84,120))):cv2.polylines(im,[q[:F]],False,cc,w)
    for i in range(26):
        if t<b_:u=1-((i/26+max(0,t-a)*.80*(.8+.4*((i*7)%5)/5))%1);
        else:      # climbs a little and slips back
            z=(t-b_)*.9+i*.37;u=.02+.30*((i*11)%26)/26+.09*abs(math.sin(z*2.2))**.7*(1+.8*((i*3)%4)/4)
        if u<.03 and t<b_:continue
        x,y=PA[int(cl(u)*n)];cv2.circle(im,(int(x),int(y)),3,(40,4,26),-1);cv2.circle(im,(int(x),int(y)),2,(240,90,120),-1);im[int(y)-1,int(x)-1]=(255,214,220)
    hx_,hy=BO['heart'];p=(t*1.15)%1;k=1+.10*math.exp(-p*7);put(im,HTB[0],HTB[1],hx_-6,hy+8,.17*k)
    if fill>.3:glow(im,PA[int(n*.12)][0],PA[int(n*.12)][1],26+3*math.sin(t*6),(236,80,120),.75*fill)
    return im
# ---------------------------------------------------------------- the calf, from behind
CA=pk('calf');CP=np.array(CA['ptv'],np.float32)
def calf(t,k,run):
    """k contraction, run = blood travelled"""
    im=INK.copy();rimlay(im,CA['rim']);L=CA['L'][int(round(cl(k)*4))];m=L['m'];im[m]=L['im'][m]
    if k>.05:g=L['mus']&(TQ<.9);im[g]=np.clip(im[g]*(1+.20*k)+6*k,0,255).astype(np.uint8)
    P=np.concatenate([CP[::-1],np.array(CA['fem'])[::-1]]);P=P[np.argsort(-P[:,1])]
    for i in range(20):
        u=((i/20+run)%1);x,y=P[int(u*(len(P)-1))];
        if 0<x<W and 0<y<H:cv2.circle(im,(int(x),int(y)),3,(30,4,40),-1);cv2.circle(im,(int(x),int(y)),2,(244,100,130),-1)
    return im
# ---------------------------------------------------------------- the vein, cut open
VE,MA=pk('vein'),pk('macro')
YL,YU,HV=-1.95,1.55,1.35;C8,S8=math.cos(math.radians(8)),math.sin(math.radians(8))
CXV=lambda y:.10*np.sin(np.asarray(y)*.55+.4)
SEQ=[(0,.42,.42),(.35,.12,.72),(.70,0,1.),(1,0,1.),(.62,0,.45),(.25,.35,0),(0,.95,0),(0,.62,.0)]
def RR(y,s=0.):
    y=np.asarray(y,float);r=1.+0*y
    for y0 in(YL,YU,YU+3.5,YL-3.5):r=r+.34*np.exp(-((y-y0-.60)/.50)**2)
    return r*(1-.36*s*np.exp(-((y-.3)/2.6)**4))+.03*np.sin(y*1.7)
def leafx(d,op):
    """share of the radius where the flap stands at share d of its height"""
    v=d;return lp(1,lp(.02,.70,op),1-(1-v)**lp(2.3,1.3,op))
RCB=[]
for s in RB[0]:q=s.copy();g=q[...,:3].astype(float);q[...,:3]=np.clip(g*[.86,.50,.72]+[14,0,18],0,255);RCB.append(q)
def big(s,k):h,w=s.shape[:2];return cv2.resize(s,(int(w*k),int(h*k)),interpolation=cv2.INTER_NEAREST)
def dark(s,k):q=s.copy();q[...,:3]=np.clip(q[...,:3]*np.array([1-.42*k,1-.30*k,1+.10*k]),0,255);return q
RC2=[[dark(big(s,1.75),k) for s in RCB] for k in(0,.5,1.)]
_r=np.random.default_rng(5);VC=[(_r.uniform(-.95,.95),_r.uniform(0,1),_r.integers(8),_r.uniform(0,6.3)) for _ in range(104)]
def vcells(im,t,st,run,ppm,cx,cy,spr,n,pad,jit=1.4,skip=None):
    s,oL,oU=SEQ[st] if isinstance(st,int) else st;SPN=10.4
    for i,(u,y0,kk,ph) in enumerate(VC[:n]):
        wy=(y0*SPN+run*(1-.35*u*u))%SPN-5.2;R=float(RR(wy,s));pr=pad/ppm;x=u*(R-pr);ok=True
        for y1,op in((YL,oL),(YU,oU),(YU+3.5,oU),(YL-3.5,oL)):
            d=(wy-y1)/HV
            if -.08<=d<=1.04:
                lx=float(leafx(np.clip(d,0,1),op))*R
                if abs(u)<.58:
                    if lx-pr<.02:ok=False
                    x=u/.58*max(0,lx-pr)
                else:
                    a,b=lx+pr,R-pr*.7
                    if b<a:ok=False
                    x=math.copysign(lp(a,max(a,b),(abs(u)-.58)/.42),u)
        if not ok:continue
        X=150+ppm*(x+float(CXV(wy))-cx)+jit*math.sin(t*1.7+ph);Y=260-ppm*(wy-cy)*C8+jit*math.sin(t*2.3+ph)
        if skip is not None and 0<=int(X)<W and 0<=int(Y)<H and skip[int(Y),int(X)]:continue
        if -20<X<W+20 and -20<Y<H+20:M.spr(im,spr[int(kk+t*(.4+abs(jit)*.4)+ph)%8],X,Y)
def veinim(t,st,run,n=104):
    d=VE[st];im=d['im'].copy();vcells(im,t,st,run,60,0,0,RCB,n,8);im[d['fr']]=d['im'][d['fr']];return im
# clot: grows out of the left pocket of the upper valve, upwards with the stream
CLT=hx('1c0412 3a0a1c 5e1224 841c2c a8303a c84c4c e67e72')
_cn=noise(H,W,5,21)+.4*noise(H,W,11,22)
_ctm,_,_=art.cells(H,W,17,16,CLT,(34,4,18),8,jit=.45);_cts,_,_=art.cells(H,W,9,8,CLT,(34,4,18),8,jit=.45)
def field(d,ppm,cx,cy,op):
    """growth order of the clot (0 at the bottom of the pocket) and where it may be"""
    wy=(260-Y_)/ppm/C8+cy;wx=(X_-150)/ppm+cx-CXV(wy);R=RR(wy);dd=(wy-YU)/HV;lx=leafx(np.clip(dd,0,1),op)*R;ok=np.where(dd<=1,(wx<-lx-.03),True)&(wx>-R+.0)&(wx<R)&(dd>0)&d['lum'];f=np.hypot((wx+.72)/.62,np.where(wy>YU+.55,(wy-YU-.55)/1.05,(wy-YU-.55)/.75))+.10*_cn;return f,ok
FMA,OMA=field(MA[0],138,-.38,YU+1.02,.34);FVE,OVE=field(VE[0],60,0,0,.42)
def clot(im,f,ok,k,tex,rim=None,src=None,sc=1.):
    m=ok&(f<k)
    if m.sum()<20:return m
    T=np.where((TQ<.72)[...,None],tex,CLT[3]).astype(int);T[np.abs(_cn)<.10]=(236,180,130);D=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(D,12*sc).astype(np.float32),(0,0),2.2));l=np.clip((gx+gy)*62,-55,62);T=T+(l*(D<12*sc))[...,None].astype(int)*[1,.62,.55]
    g=(np.sin(X_*.16+Y_*.23+_cn*2)>.965)&(D>5);T[g]=(255,214,196);im[m]=np.clip(T,0,255).astype(np.uint8)[m];e=dil(m)&~m&ok;im[e]=(20,2,14)
    if rim is not None:im[rim]=src[rim]
    return m
STR=[]
_r2=np.random.default_rng(9)
for _ in range(90):
    a=_r2.uniform(0,6.28);r=_r2.uniform(0,1)**.5;q=np.array([88+46*r*math.cos(a),285+64*r*math.sin(a)]);b=_r2.uniform(0,6.28);L=_r2.uniform(26,62);STR.append((bez([tuple(q),tuple(q+L*.5*np.array([math.cos(b),math.sin(b)])+_r2.normal(0,8,2)),tuple(q+L*np.array([math.cos(b),math.sin(b)]))],14),_r2.uniform(0,1)))
def macro(t,run,cellk=0.,oxy=1.,strands=0.,ck=0.,beads=None,n=104):
    d=MA[0 if math.sin(t*1.5)>0 or ck>0 else 1];im=d['im'].copy();skip=(OMA&(FMA<ck)) if ck>.05 else None;vcells(im,t,(0,.34,.34),run,138,-.38,YU+1.02,RC2[min(2,int(cellk*2.99))],n,14,2.,skip)
    r=np.random.default_rng(12)
    for i in range(26):          # oxygen
        x,y=r.uniform(40,290),r.uniform(20,430);ph=r.uniform(0,6);pocket=(x<125 and y>205);y=(y-run*70*(0 if pocket else 1))%440;x+=5*math.sin(t*1.1+ph);y+=4*math.cos(t*.9+ph)
        life=oxy if pocket or i%3 else max(.35,oxy);iy,ix=int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))
        if d['lum'][iy,ix] and (r.uniform()<life or life>=1) and not(skip is not None and skip[iy,ix]):mol(im,x,y,OX,max(2.,4.6*min(1,.5+life*.5)),ph+t)
    if ck>.05:clot(im,FMA,OMA,ck,_ctm,None,None,1.5)
    if strands>0:
        for P,z in STR:
            k=cl((strands-z*.6)/.4)
            if k>.05:
                q=np.round(P[:max(2,int(len(P)*k))]).astype(np.int32);ok=OMA[np.clip(q[:,1],0,H-1),np.clip(q[:,0],0,W-1)];q=q[ok]
                if len(q)>1:cv2.polylines(im,[q],False,(60,16,20),3);cv2.polylines(im,[q],False,(250,204,120),1)
    if beads is not None and skip is not None:
        e=dil(skip,5)&~skip&d['lum'];ys,xs=np.nonzero(e);o=np.argsort(ys*1.+xs*.01);ys,xs=ys[o],xs[o];nb=26
        for i in range(nb):
            j=int((i+.5)/nb*len(ys));tx,ty=xs[j]+2,ys[j];q=ss(beads,.02+.028*i*.8,.35+.028*i*.8);sx=200+60*math.sin(i*2.1);sy=470;x,y=lp(sx,tx,q),lp(sy,ty,q)+(1-q)*20*math.sin(t*4+i)
            if q>.02:M.blob(im,x,y,7,7,hx('04382e 0c6a54 20a07c 5cd4a8 b8f6dc f4fffa'),(4,30,30))
    im[d['fr']]=d['im'][d['fr']];return im
# ---------------------------------------------------------------- home
LG,LC,SF=pk('legs'),pk('legc'),pk('sofa')
def calves(t,k,ache):
    L=LG[int(round(cl(k)*4))];im=L['im'].copy()
    if ache>0:
        m=L['legL'];w=np.exp(-((Y_-CALY)/62.)**2)*(.55+.45*math.sin(t*5.2))*ache;q=m&(w>TQ*.95);im[q]=np.clip(im[q]*.72+np.array([236,66,60])*.28,0,255).astype(np.uint8)
    return im
_m=LG[-1]['legL'];_ys,_xs=np.nonzero(_m);CALY=float(np.percentile(_ys,34));CALX=float(np.median(_xs))
# ---------------------------------------------------------------- score card, scan, tube
def panel(v,t,t0,row):
    """clip board: WELLS SCORE and its two ways"""
    k=ss(t,t0,t0+.2);y=int(lp(480,60,k));x=22;w,h=226,268;a=np.zeros((h,w,3),np.uint8);a[:]=ramp(np.clip(.80+.03*noise(h,w,3,3)-.0004*np.mgrid[0:h,0:w][0],0,.99),hx('b89a74 d2b890 e6d2b0 f2e6cc faf4e6 ffffff'),.7) if (h,w) not in _PN else _PN[(h,w)];_PN[(h,w)]=a.copy()
    cv2.rectangle(a,(0,0),(w-1,h-1),(22,18,40),2);a[14:46,14:w-14]=(28,44,112);txt(a,(w//2,31),'WELLS SCORE',VT(32),(250,246,232),'mm')
    n=[0,1,2,3,2,1][int(max(0,t-t0)*7)%6] if row==0 else ('2+' if row==1 else '0-1');cv2.rectangle(a,(w//2-38,56),(w//2+38,104),(22,18,40),-1);cv2.rectangle(a,(w//2-35,59),(w//2+35,101),(250,246,232),-1);txt(a,(w//2,81),str(n),VT(48),(28,44,112) if row!=1 else (190,40,52),'mm')
    for j,(p,q,cc) in enumerate((('2 OR MORE','SCAN THE LEG',(206,56,70)),('1 OR LESS','D-DIMER FIRST',(24,140,130)))):
        yy=118+j*72;on=row==j+1;cv2.rectangle(a,(12,yy),(w-13,yy+62),cc if on else (222,206,178),-1);cv2.rectangle(a,(12,yy),(w-13,yy+62),(22,18,40),2);f=(255,250,238) if on else (92,80,96);txt(a,(24,yy+4),p,VT(32),f);txt(a,(24,yy+31),q,VT(32),f)
    y1=min(VH,y+h);a=a[:y1-y]
    if y<VH:
        v[y+5:min(VH,y1+5),x+5:x+w+5]=(v[y+5:min(VH,y1+5),x+5:x+w+5]*.4).astype(np.uint8);v[y:y1,x:x+w]=a
        cv2.rectangle(v,(105,y-12),(165,y+8),(22,18,40),-1);cv2.rectangle(v,(107,y-10),(163,y+6),(176,188,204),-1);cv2.rectangle(v,(107,y-10),(163,y-7),(230,238,246),-1)
_PN={}
DESK=ramp(np.clip(.42+.10*noise(H,W,18,7)+.05*noise(H,W,2,5,14)+.05*np.sin(Y_*.17+2*noise(H,W,22,9)),0,.99),hx('0a2428 113a3c 1a5250 286c66 408a80 68aea0'),.9)
PRB=pk('probe');PTU=pk('props')['tube']
_us=np.random.default_rng(4);_n1=noise(170,210,1.1,31);_n2=noise(170,210,5,32);_n3=np.asarray(noise(170,210,1.2,33,9))
def usim(t):
    y,x=np.mgrid[0:170,0:210].astype(float);dy=1.5*math.sin(t*2.2);v=.34+.10*_n1+.06*_n2-.0008*y;v=np.where(y<8,.85+.1*_n1,v);v=np.where((y>30)&(y<60),v+.16*np.sin(y*.9+.04*x+_n2)+.05*_n3,v);v=np.where((y>=60),v+.09*np.sin(y*.55-.05*x+_n2*1.5),v)
    a=np.hypot((x-78)/34,(y-92-dy)/27);v=np.where(a<1,.50+.15*_n1+.09*_n2,v);v=np.where((a>=1)&(a<1.12),.82,v)
    pu=1+.10*max(0,math.sin(t*7.2))**2;b=np.hypot((x-152)/(18*pu),(y-102-dy)/(18*pu));v=np.where(b<1,.03+.02*_n1,v);v=np.where((b>=1)&(b<1.18),.9,v);v=np.where((np.abs(x-152)<14)&(y>124),v+.12,v);return ramp(np.clip(v,0,.99),hx('020408 0c1218 1c262e 32404a 50606c 76878f a2b1b6 d0dadc ffffff'),.8)
def scanim(t,q):
    im=LC[0]['im'].copy();x=lp(330,166,ss(q,0,.22))+3*math.sin(t*3);y=322+9*math.sin(t*2.6);d=PRB;glow(im,x,y,30,(220,244,250),1.1);put(im,np.zeros_like(d['im'])+60,d['m'],x+100,y-20,.9,-62,.35);put(im,d['im'],d['m'],x+99,y-33,.9,-62);return im
def slip(v,q,y=52):
    k=ss(q,0,.16);yy=int(lp(-90,y,k));x,w,h=26,218,80
    if yy>-80:
        a,b=max(0,yy),yy+h;v[a+4:b+4,x+4:x+w+4]=(12,20,30);v[a:b,x:x+w]=(250,246,234);cv2.rectangle(v,(x,yy),(x+w-1,b-1),(22,18,40),2);v[max(0,yy+2):max(0,yy+8),x+2:x+w-2]=(24,140,130)
        if yy>=0:txt(v,(x+w//2,yy+27),'D-DIMER',VT(32),(60,56,84),'mm');txt(v,(x+w//2,yy+57),'NEGATIVE',VT(32),(20,132,110),'mm')
def tubeim(t,fill):
    im=DESK.copy();a=PTU['im'].copy();m=PTU['m'];hh=m.shape[0];yy=np.arange(hh)[:,None]+0*np.arange(m.shape[1])[None];ly=lp(205,82,fill)+2*math.sin(t*3);r=(a[...,0].astype(int)-a[...,1]>50)&(yy>50);k=m&r&(yy<ly);g=(a[k]@np.array([.5,.3,.2]))[:,None];a[k]=np.clip(g*np.array([.80,.95,1.02])*.7+np.array([92,112,126]),0,255).astype(np.uint8)
    s=np.zeros((H,W),bool);put(im,np.zeros_like(a)+14,m,164,276,1.35,-6,.45);put(im,a,m,150,262,1.35,-4+1.5*math.sin(t*2.));return im
def flagred(v,t,t0):
    k=ss(t,t0,t0+.25)
    if k>0:
        e=(TL[:VH,:VW]<.40*k)&((np.abs(np.arange(VW)-VW/2)>VW/2-12)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-12)[:,None]);v[e]=(222,40,52)
def alarmcard(v,t,t0):
    k=ss(t,t0,t0+.14)
    if k<=0:return
    y=int(lp(-60,34,k));x,w,h=36,198,48;a=max(0,y);v[a+4:y+h+4,x+4:x+w+4]=(20,8,16);v[a:y+h,x:x+w]=(206,36,50);cv2.rectangle(v,(x,y),(x+w-1,y+h-1),(24,10,20),2)
    if y>0:cv2.rectangle(v,(x+4,y+4),(x+w-5,y+h-5),(255,214,206),1);txt(v,(x+w//2,y+h//2+1),'EMERGENCY',VT(48),(255,250,240),'mm')
def pump(t):
    """which picture of the vein and how far the blood has run"""
    a=c['sq'];q=t-a;K_=[(-9,0),(.02,0),(.10,1),(.18,2),(.26,3),(.52,3),(.64,4),(.74,5),(1.05,5),(9,5)];st=0
    for x,y in K_:
        if q>=x:st=y
    return st,.22*(t-c['step'])+3.6*ss(q,.04,.50)-.34*ss(q,.56,.84)
def look(im,t,K_,sh=(0,0)):
    x,y,z=keys(t,K_);return view(im,x+sh[0],y+sh[1],z)
# ================================================================ film
def frame(t):
    t=float(t)
    if t>=LOOP or t<c['want']:
        t_=t-LOOP-.42 if t>=LOOP else t;h=0 if t>=LOOP else HR(t)
        k=ss(t_,.06,.20)*(1-ss(t_,.40,.60));dz=h>6.5;n=('s0','s1','s2')[int(round(k*2))] if k>.2 else (('d0' if brr(t)<.5 else 'd1') if dz else ('s0' if brr(t)<.5 else 'b1'));im=fr_(WD[n],h,t)
        v,p=look(im,max(t_,0),[(0,(148,262,1.12)),(.6,(146,262,1.14)),(c['want'],(140,250,1.26))],shake(t_-.10,6) if t_>.10 else (0,0));clock(v,226,386,h,32);x,y=p(*WD['head']);zz(v,x,y-14,t)
        if t<LOOP:LB(v,t,.0,c['want']-.04,'ELEVEN HOURS','IN A WINDOW SEAT',None,COR,34)
    elif t<c['what']:
        a,b=c['want'],c['never']
        if t<b:
            q=t-a;i=0 if q<.22 else 1 if q<.62 else 2 if q<.80 else 3 if q<1.18 else 2 if q<1.34 else 4;im=fr_(MD_['L'][i],11,t);v,p=look(im,t,[(a,(142,214,1.14)),(a+.7,(160,206,1.30)),(b,(156,206,1.22))]);x,y=p(*MD_['head']);zz(v,x-6,y-8,t);LB(v,t,a+.02,b-.04,"SHE DIDN'T WANT",'TO WAKE HIM',None,COR)
        else:
            im=fr_(LW['L'][0],11,t);v,p=look(im,t,[(b,(146,282,1.13)),(c['what'],(134,262,1.28))]);clock(v,226,62,11,32);LB(v,t,b+.02,c['what']-.04,'SHE NEVER','GOT UP',None,COR,34)
    elif t<c['falls']:
        a=c['what'];im=fr_(LW['L'][0],11,t);P=LW['calf'];x,y=P[2];g=ss(t,a,a+.5);glow(im,x,y,30+4*math.sin(t*6),(255,96,96),1.0*g);v,p=look(im,t,[(a,(134,262,1.28)),(c['falls'],(x+4,y+10,2.5))])
        X0,Y0=p(x,y);r=int(lp(90,42,ss(t,a+.1,a+.6)));cv2.circle(v,(X0,Y0),r+2,(20,10,30),2);cv2.circle(v,(X0,Y0),r,(255,226,196),2);LB(v,t,a+.02,c['falls']-.04,'WHAT WAS GROWING','IN HER CALF?',None,COR,34)
    elif t<c['only']:
        a,b,d=c['falls'],c['coming'],c['pump'];im=body(t,0);cf=PA[int(len(PA)*.12)];v,p=look(im,t,[(a,(150,250,1.12)),(b-.1,(130,300,1.40)),(b+.5,(140,270,1.24)),(d,(140,262,1.20)),(d+.35,(cf[0]+16,cf[1]-34,1.9)),(c['only'],(cf[0]+16,cf[1]-34,2.0))])
        if t<b:[arrow(v,*p(cf[0]+30,cf[1]-70+((t*150+j*44)%88)),0,1,.9,(250,120,150)) for j in range(2)]
        elif t<d:[arrow(v,*p(cf[0]+32,cf[1]-20-((t*42+j*46)%92)),0,-1,.9) for j in range(2)]
        else:
            X0,Y0=p(cf[0],cf[1]);r=int(lp(120,50,ss(t,d,d+.35)));cv2.circle(v,(X0,Y0),r,(20,10,30),5);cv2.circle(v,(X0,Y0),r,(255,226,150),2)
        LB(v,t,a+.02,b-.04,'BLOOD FALLS','EASILY',None,COR);LB(v,t,b,d-.04,'BACK UP','IS THE HARD PART',None,BL);LB(v,t,d,c['only']-.04,'NO PUMP','DOWN THERE',None,AM,34)
    elif t<c['step']:
        a=c['only'];q=(t-a-.22)*2.0;k=max(0,math.sin(math.pi*q))**.8 if q>0 else 0;im=calf(t,k,.12*(t-a)+.16*ss(t,a+.25,a+.6));v,p=look(im,t,[(a,(150,250,1.13)),(c['step'],(150,206,1.42))]);LB(v,t,a+.02,c['step']-.04,'ONLY YOUR','CALF',None,COR)
    elif t<c['but']:
        a,s_,vl,st_=c['step'],c['sq'],c['valves'],c['stop'];st,run=pump(t);im=veinim(t,st,run);v,p=look(im,t,[(a,(150,262,1.7)),(s_-.05,(150,256,1.13)),(vl,(150,250,1.16)),(vl+.4,(150,146,1.85)),(c['but'],(150,150,1.75))])
        if 1<=st<=4:
            for y in(140,262):
                for sd in(-1,1):X0,Y0=p(150+sd*(104-6*st),y);arrow(v,X0,Y0,-sd,0,1.1)
            arrow(v,*p(150,300-((t*200)%90)),0,-1,1.2,(120,226,240))
        if t>vl+.3:
            u=(t-vl-.35)
            if 0<u<.4:X0,Y0=p(150,96);cv2.circle(v,(X0,Y0),int(10+120*u),(255,240,214),2)
            if t>st_+.2:[arrow(v,*p(150+sd*34,70+5*math.sin(t*8+sd)),0,1,.85,(250,130,160)) for sd in(-1,1)]
        hud(v,t,a+.1,False);LB(v,t,a+.02,vl-.04,'EVERY STEP','SQUEEZES THE VEIN',None,COR);LB(v,t,vl,st_-.04,'LITTLE VALVES','',None,AM);LB(v,t,st_,c['but']-.04,"SO IT CAN'T",'FALL BACK',None,TEAL)
    elif t<c['pocket']:
        a,b=c['but'],c['slows']
        if t<b:im=fr_(LW['L'][0],11,t);P=LW['calf'][2];v,p=look(im,t,[(a,(140,300,1.35)),(b,(142,310,1.45))]);hud(v,t,-1,False);LB(v,t,a+.02,b-.04,"BUT SHE ISN'T",'STEPPING',None,COR)
        else:
            q=t-b;run=9+1.0*(1-math.exp(-q*2.2));im=veinim(t,0,run);v,p=look(im,t,[(b,(150,262,1.14)),(c['pocket'],(132,170,1.55))]);hud(v,t,-1,False);LB(v,t,b+.02,c['pocket']-.04,'THE BLOOD','SLOWS',None,BL)
    elif t<c['two']:
        a,hd,ox,se,j=c['pocket'],c['hardly'],c['oxy'],c['sets'],c['jelly'];run=.20*(1-math.exp(-(t-a)*.5));o2=1-ss(t,ox+.05,se);ck=1.75*ss(t,se+.35,c['two']+.3)**.8 if t>se+.3 else 0;st=ss(t,se-.05,j);im=macro(t,run,ss(t,ox,se),1 if t<ox else max(.0,o2),st if t>se-.05 else 0,ck)
        v,p=look(im,t,[(a,(150,250,1.12)),(a+.6,(120,276,1.40)),(ox,(118,276,1.50)),(se,(118,270,1.48)),(c['two'],(140,232,1.14))]);hud(v,t,-1,t>se)
        if a+.35<t<ox:X0,Y0=p(92,292);r=int(lp(110,58,ss(t,a+.35,a+.7))+2*math.sin(t*4));cv2.circle(v,(X0,Y0),r+2,(20,10,30),2);cv2.circle(v,(X0,Y0),r,(255,226,150),2)
        LB(v,t,a+.02,hd-.04,'BEHIND EACH VALVE','A SMALL POCKET',None,AM);LB(v,t,hd,ox-.04,'WHERE IT HARDLY','MOVES',None,BL);LB(v,t,ox,se-.04,'OXYGEN','RUNS LOW',None,BL);LB(v,t,se,c['two']-.05,'THE BLOOD SETS','LIKE JELLY',None,COR)
    elif t<c['muscle']:
        a,b,d=c['two'],c['one'],c['aches'];k=lp(0,1,ss(t,b-.1,b+.75));im=calves(t,k,ss(t,d-.1,d+.2));v,p=look(im,t,[(a,(150,262,1.12)),(b,(140,250,1.2)),(b+.8,(128,250,1.26)),(c['muscle'],(124,244,1.42))])
        if b<t<d+.05:
            for sd in(-1,1):X0,Y0=p(CALX+sd*(52+5*math.sin(t*7)),CALY);arrow(v,X0,Y0,sd,0,1.,(255,206,60))
        LB(v,t,a+.02,b-.04,'TWO DAYS','LATER',None,AM);LB(v,t,b,d-.04,'ONE CALF','IS SWOLLEN',None,COR);LB(v,t,d,c['muscle']-.04,'AND IT ACHES','',None,COR)
    elif t<c['score']:
        a,b,d=c['muscle'],c['didnt'],c['rub'];i=(0,1,2,1)[int(t*5.5)%4] if t>a+.2 else 0;im=SF['rub'][i]['im'].copy();v,p=look(im,t,[(a,(150,240,1.13)),(d-.05,(150,240,1.18)),(d+.4,(158,262,1.45)),(c['score'],(158,262,1.52))])
        if t<d:bx=card(v,t-a-.06,"IT'S A MUSCLE",'STRAIN',44);cross(v,t-b-.12,*bx)
        elif t<c['score']:cross(v,t-d-.22,96,258,84,84)
        LB(v,t,b,d-.04,"SHE DIDN'T PULL",'ANYTHING',None,COR);LB(v,t,d,c['score']-.04,"DON'T RUB IT",'AND HOPE',None,COR)
    elif t<c['scan']:
        im=DESK.copy();v,p=look(im,t,[(c['score'],(150,260,1.12)),(c['scan'],(150,250,1.22))]);panel(v,t,c['score']-.05,0 if t<c['twop'] else 1);LB(v,t,c['score']+.05,c['wells']-.03,'SCORE IT','',None,TEAL);LB(v,t,c['wells'],c['twop']-.04,'THE WELLS','SCORE',None,TEAL);LB(v,t,c['twop'],c['scan']-.04,'2 POINTS','OR MORE',None,COR)
    elif t<c['fewer']:
        a=c['scan'];q=t-a;im=scanim(t,q);v,p=look(im,t,[(a,(150,250,1.13)),(c['fewer'],(150,244,1.18))]);u=usim(t);k=ss(q,.10,.24);h=int(170*k)
        if h>8:y0=24+(170-h)//2;v[y0-4:y0+h+4,26:244]=(14,16,34);v[y0-3:y0+h+3,27:243]=(150,164,184);v[y0-1:y0+h+1,29:241]=(14,16,34);v[y0:y0+h,30:240]=u[(170-h)//2:(170-h)//2+h]
        if k>=1 and q>.3:cv2.ellipse(v,(30+78,24+92+int(1.5*math.sin(t*2.2))),(43,36),0,0,360,(255,206,60),2)
        LB(v,t,a+.02,c['fewer']-.04,'SCAN THE LEG','',None,COR)
    elif t<c['blood']:
        im=DESK.copy();v,p=look(im,t,[(c['fewer'],(150,250,1.22)),(c['blood'],(150,250,1.16))]);panel(v,t,c['fewer']-.3,2);LB(v,t,c['fewer']+.03,c['blood']-.03,'FEWER?','',None,TEAL)
    elif t<c['there']:
        a,d,n,u=c['blood'],c['dd'],c['neg'],c['unl'];im=tubeim(t,ss(t,a+.05,d+.2));v,p=look(im,t,[(a,(150,258,1.12)),(d,(150,262,1.24)),(n,(150,240,1.16)),(c['there'],(150,238,1.22))]);slip(v,t-n-.05) if t>n else None
        LB(v,t,a+.02,d-.04,'START WITH A','BLOOD TEST',None,TEAL);LB(v,t,d,n-.04,'A D-DIMER','',None,TEAL);LB(v,t,n+.02,u-.03,'IF IT\'S','NEGATIVE',None,TEAL);LB(v,t,u,c['there']-.04,'A CLOT','IS UNLIKELY',None,TEAL)
    elif t<c['br']:
        a,b,g=c['there'],c['thin'],c['grow']
        if t<b:
            im=veinim(t,0,11+.05*t);clot(im,FVE,OVE,2.0,_cts,VE[0]['fr'],VE[0]['im']);v,p=look(im,t,[(a,(150,240,1.13)),(b,(136,150,1.5))]);hud(v,t,a);LB(v,t,a+.02,b-.03,"IF IT'S THERE",'',None,COR)
        else:
            q=t-b;ck=1.42+.10*ss(q,0,.5);im=macro(t,.10*q,.6,.6,0,ck,q/1.2);v,p=look(im,t,[(b,(140,250,1.13)),(c['br'],(150,214,1.30))]);hud(v,t,-1)
            LB(v,t,b+.02,g-.04,'A BLOOD','THINNER',None,TEAL);LB(v,t,g,c['br']-.04,'HELPS STOP IT','GROWING',None,TEAL)
    elif t<c['nxt']:
        a=c['br'];L=SF['chest'];i=int((.5-.5*math.cos((t-a)*6.5))*2.99);im=L[i]['im'].copy();v,p=look(im,t,[(a,(150,230,1.13)),(c['nxt'],(150,206,1.34))]);flagred(v,t,c['chest']);alarmcard(v,t,c['emer']);LB(v,t,a+.02,c['nxt']-.04,'BREATHLESS OR','CHEST PAIN?',None,COR)
    elif t<c['walk']:
        a=c['nxt'];q=t-a;i=0 if q<.08 else 1 if q<.24 else (2 if int(q*9)%2 else 1) if q<.62 else 3 if q<.80 else 4;im=fr_(TP['L'][i],0,t);v,p=look(im,t,[(a,(146,250,1.14)),(a+.4,(162,214,1.42)),(c['walk'],(162,214,1.38))])
        if .24<q<.62:
            X0,Y0=p(*TP['sh'])
            for j in(-1,0,1):an=-math.pi/2+j*.6;cv2.line(v,(int(X0+14*math.cos(an)),int(Y0+14*math.sin(an))),(int(X0+24*math.cos(an)),int(Y0+24*math.sin(an))),(255,236,150),2)
        if q<.5:x,y=p(*WD['head']);zz(v,x,y-14,t)
        LB(v,t,a+.02,c['walk']-.04,'NEXT TIME','WAKE THE MAN',None,TEAL)
    else:
        a=c['walk'];w=(t-a)/1.0;i=int(w*8)%8;d=WKK[i];im=fr_(d,0,t)
        for sd in(0,1):
            f=(w+(.0 if sd==0 else .5))%1;P=np.array(d['calf'][sd]);g=max(0,math.sin(2*math.pi*(f-.02)))
            if g>.05:glow(im,P[1][0],P[1][1],25,(255,130,110),.9*g);q=np.round(P).astype(np.int32);cv2.polylines(im,[q],False,(24,14,50),6);cv2.polylines(im,[q],False,(110,190,250),3)
        v,p=look(im,t,[(a,(126,252,1.12)),(LOOP,(130,258,1.17))]);hud(v,t,a,False,146)
        x,y=p(*WKK[0]['calf'][0][1]);[arrow(v,x+s_*1,y-10-((t*130+j*40)%80),0,-1,.9,(120,226,240)) for s_,j in((-40,0),(-40,1))]
        LB(v,t,a+.02,LOOP-.04,'GO FOR','A WALK',None,TEAL)
    return cuts(v,t,C,['want','never','falls','only','step','but','slows','pocket','two','muscle','score','scan','fewer','blood','there','thin','br','nxt','walk',LOOP])
if __name__=='__main__':main('windowseat',frame,DUR,sys.argv)
