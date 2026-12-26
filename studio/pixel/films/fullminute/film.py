from kit import *
import film3
from kit import _b
ME='/home/claude/px/vid/fullminute/'
C,DUR=cues('fullminute',dict(doc=('the doctor',0,-.10),yet=('her yet',0,-.05),tum=('just watching',0,-.05),what=('counting what',0,-.05),go=('go down',0,-.08),tiny=('tiny balloons',0,-.10),air=('air comes',0,-.05),oxy=('and oxygen',0,-.10),blood=('into the blood',0,-.05),but=('but in',0,-.08),germs=('germs have',0,-.05),fill=('and the balloons',0,-.05),so=('so every',0,-.08),less=('a little less',0,-.05),make=('to make',0,-.05),she=('she takes',0,-.05),thats=('thats what',0,-.08),one=('one whole',0,-.05),calm=('while shes',0,-.05),age=('at her age',0,-.08),fast=('over 40',0,-.12),means=('fast means',0,-.02),clip=('finger for',0,.07),xr=('the x',0,-.08),notf=('not for every',0,-.05),cant=('its a virus',0,-.12),sick=('its for the',0,-.05),pn=('but shes drinking',0,-.74),drink=('but shes drinking',0,.10),anti=('usually thats',0,-.08),home=('at home',0,-.05),cd=('cant drink',0,-.10),sl=('very sleepy',0,-.05),bl=('blue lips',0,-.05),lo=('or low',0,-.02),hosp=('hospital now',0,-.08),now=('hospital now',0,.68),end=('says the doctor',0,-1.02),little=('that little',0,-.08),told=('told her',0,-.05)),tail=1.0)
c=C;pk=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
HC,WC,TC,PO,BU,SA,PR,CL=[pk(n) for n in('hc','wc','tc','por','bust','sac','prop','hand')]
LU=pickle.load(open('/home/claude/px/vid/quietnut/a/lung.pkl','rb'));XRV=pickle.load(open('/home/claude/px/vid/loudfilm/a/xrayv.pkl','rb'))
WHT=(246,241,226);INK=(22,18,30);LILA=(174,146,226);GO2=(255,206,80)
B_=np.tile(B8+.5,(66,38))[:H,:W];B2=np.tile(B8+.5,(61,34))[:VH,:VW]
# one clock for the whole film: N(t) breaths, 46 = the minute is over
_T=[0,c['so'],c['she'],c['clip'],c['end']];_N=[.12,.12+.767*c['so'],0,0,45.5];_N[2]=_N[1]+.50*(_T[2]-_T[1]);_N[3]=_N[2]+1.0*(_T[3]-_T[2])
RST=DUR-.42
def Nt(t):return float(np.interp(t,_T,_N)) if t<=c['end'] else 45.5+.767*(t-c['end'])
SHIFT=(.12-(45.5+.767*(DUR-c['end'])))%1      # tiny slowdown so the last breath meets the first
def Np(t):
    n=Nt(t)
    return n+SHIFT*ss(t,c['end']+.3,DUR) if t>c['end'] else n
bk_=lambda n:.5-.5*math.cos(2*math.pi*n)
def hud(v,t):
    n=min(46,int(Nt(t)+.5)) if t<RST else 0;s=min(1.,(Nt(t))/45.5) if t<RST else 1-ss(t,RST,DUR-.05);x0,y0,x1,y1=12,24,258,66;v[y0+3:y1+3,x0+3:x1+3]=(8,6,14);v[y0:y1,x0:x1]=(24,16,48);v[y0:y0+2,x0:x1]=LILA;v[y1-1:y1,x0:x1]=(70,52,120)
    txt(v,(x0+9,(y0+y1)//2),'BREATHS',VT(32),(222,212,246),'lm');q=(Nt(t)+.5)%1;hot=n>=40;col=(255,120,104) if hot else (255,226,120)
    txt(v,(178,(y0+y1)//2-(2 if q<.18 and t<c['end'] else 0)),str(n),VT(48),col,'mm');X0,Y0=232,45;cv2.circle(v,(X0,Y0),16,(60,46,100),5);a=int(360*s)
    if a>0:cv2.ellipse(v,(X0,Y0),(16,16),-90,0,a,(120,220,170) if s<1 else GO2,5)
    cv2.circle(v,(X0,Y0),19,(10,6,24),1);an=2*math.pi*s-math.pi/2;cv2.line(v,(X0,Y0),(int(X0+10*math.cos(an)),int(Y0+10*math.sin(an))),(246,241,226),1);v[Y0-1:Y0+2,X0-1:X0+2]=(246,241,226)
def fr_(d,t):F=d['b'];return F[int(round(bk_(Np(t))*(len(F)-1)))]['im']
def pops(v,t,p,big=48):
    """the count rising from her tummy, soft"""
    n=Nt(t)
    for k in(0,1):
        i=int(n+.5)-k;q=(n-(i-.5))/.767*1.0
        if i<1 or i>46 or not 0<=q<1.25:continue
        s=str(i);y=p[1]-26-34*ss(q,0,1.1);x=p[0]+(13 if i%2 else -13)*ss(q,0,.5);al=1-ss(q,.85,1.25);m=np.zeros((VH,VW,3),np.uint8);f=VT(48) if q>.06 else VT(32);txt(m,(int(x),int(y)),s,f,(255,255,255),'mm');k_=m[...,0]>120;o=cv2.dilate(k_.astype(np.uint8),np.ones((5,5)))>0;v[o&(B2<al)]=(50,24,86);v[k_&(B2<al)]=(255,240,170)
def puff(im,x,y,q,sd=0):
    """a small cough: a soft puff of air, no spray"""
    if not 0<=q<.55:return
    r=np.random.default_rng(sd)
    for i in range(9):
        a=r.uniform(.35,2.3);d=(8+40*ss(q,0,.5))*r.uniform(.5,1.1);R=(4+9*q/.55)*r.uniform(.6,1.1);k=(np.hypot(X_-x-d*math.cos(a),Y_-y-d*math.sin(a)*.6)<R)&(B_<.85*(1-q/.55));im[k]=(im[k]*.35+np.array([240,240,250])*.65).astype(np.uint8)
# ---------------------------------------------------------------- hook / room
CO=[.20,1.05]
def sc_room(t,mode):
    if mode=='hc':
        im=fr_(HC,t).copy();T_=t if t<c['end'] else t-DUR
        for i,a in enumerate(CO):
            q=T_-a
            if -.04<=q<.36:im=HC['c'][1 if .04<q<.24 else 0]['im'].copy()
            puff(im,150,232,q-.02,i)
        if 1.72<T_<1.84 or c['little']+.9<t<c['little']+1.02:im=HC['blink']['im'].copy()
        sh=0
        for a in CO:
            if 0<=T_-a<.3:sh=2.2*math.sin((T_-a)*60)*math.exp(-(T_-a)*9)
        z=1.27+.05*ss(T_,0,2.3) if t<5 or t>c['end'] else 1.30;return view(im,150+sh,236,z)+(HC['t'],)
    if mode=='wc':
        u=ss(t,c['doc'],c['tum']) if t<9 else ss(t,c['end'],c['little']+.3);return view(fr_(WC,t).copy(),lp(152,158,u),lp(262,268,u),lp(1.12,1.18,u))+(WC['t'],)
    im=fr_(TC,t).copy();B=(c['tum']+1.35,c['one']+.75)
    if any(b<t<b+.12 for b in B):im=TC['blink']['im'].copy()
    u=ss(t,c['tum'],c['go']) if t<9 else ss(t,c['thats'],c['age']);return view(im,150,lp(214,222,u),lp(1.12,1.20,u))+(TC['t'],)
# ---------------------------------------------------------------- glass chest
S_=BU['s']/(520/.49);_gb=bgd('0a0620 120a34 1c124a 281c62',4,(150,250,120))
def gl():
    im=_gb.copy();k=BU['m'];cl_=BU['cl'];g=BU['v'];rim=np.clip(1-BU['nz'],0,1);P=hx('140c3a 1e1450 2c2070 40309a 5c4cc0 8070dc aca0f0 d8d0fc');v=.10+.20*g+.75*rim**1.6;q=ramp(np.clip(v,0,.99),P,.9);im[k]=q[k];im[BU['e']]=(150,136,236);return im
GL=gl()
def lungs(im,k,patch,t):
    n=len(LU['R']);j=int(round(k*(n-1)));M_=np.zeros((H,W),bool)
    for sd in 'RL':M_|=put(im,LU[sd][j]['im'],LU[sd][j]['m'],150,260,S_*1.12)
    if patch>0:
        x,y=106,318;d=np.hypot((X_-x)/30,(Y_-y)/26)+.22*noise(H,W,9,5);kk=M_&(d<1.05*patch)&(B_<np.clip(1.5-d/patch,0,.92));im[kk]=(im[kk]*.25+np.array([214,186,84])*.75).astype(np.uint8)
    m=put(im,(LU['tree']['im']*.95).astype(np.uint8),LU['tree']['m'],150,260,S_*1.12);return M_
def inair(im,t,k,n=16):
    """breath running down the windpipe"""
    for i in range(n):
        q=(t*.9+i/n)%1;y=lp(122,214,q);x=150+3*math.sin(i*2.4);_b(im,x+(i%3-1)*2,y,1.6,OX,(8,20,40))
def sc_down(t):
    q=t-c['go'];im=GL.copy();k=bk_(Np(t));a=ss(q,.0,.45);T0=sc_room(t,'tc')
    if a<1:
        r=fr_(TC,t);s=r.copy();m=np.broadcast_to((B_<a)[...,None],im.shape)
    lungs(im,k,0,t);inair(im,t,k);u=ss(q,.45,c['tiny']-c['go']);ax,ay=(196,322);return view(im,lp(150,ax,u*.98),lp(232,ay,u*.98),lp(1.12,3.3,u**1.8))
def sc_more(t):
    im=GL.copy();n=Np(t);lungs(im,bk_(n),1.+.05*math.sin(t*5),t);inair(im,t,0);u=ss(t,c['so'],c['thats']);f=view(im,150,lp(262,272,u),lp(1.36,1.50,u));return f
# ---------------------------------------------------------------- the bunch of sacs
_cb=bgd('10061e 1c0a2e 2a1040 3c1a56',9,(150,280,120))
def cells(im,t):
    r=np.random.default_rng(3)
    for i in range(22):x=(r.uniform(0,300)+t*r.uniform(-6,6))%300;y=(r.uniform(0,520)+t*r.uniform(4,12))%520;im[int(y)%520,int(x)%300]=(120,90,170)
def sc_clus(t):
    im=_cb.copy();cells(im,t);k=bk_((t-c['tiny'])*.8);d=SA['cl'][int(round(k*(len(SA['cl'])-1)))];a=d['im'].copy();cp=d['cp'];w=d['w'];g=(np.sin(X_*.33+Y_*.21-t*13)>.80)&cp&(w<.10);a[g&d['red']]=(255,206,190);a[g&~d['red']]=(200,212,255);im[d['m']]=a[d['m']]
    q=t-c['air']
    if q>-.1:
        for i in range(14):
            p=((t*.75+i/14)%1);y=lp(-20,172,p);x=lp(152,137,ss(p,.4,1.))+5*math.sin(i*2.1+t*3);
            if y<lp(-20,180,ss(q,-.1,.7)):_b(im,x,y,3,OX,(8,20,40))
    u=ss(t,c['tiny'],c['air']+.4);z=lp(1.15,1.42,u);e=ss(t,c['oxy']-.35,c['oxy']);return view(im,lp(150,lp(146,92,e),1),lp(250,lp(270,300,e),u),z+.8*e**2)
# ---------------------------------------------------------------- cuts through the sacs
DK=hx('14062a 2a0c44 48165c 6c2470 924080 bc6a98');BR=hx('4a0410 86101e c02430 ec4a44 fc8a74 ffd0bc')
def rbc(im,x,y,r,p,a):
    M.blob(im,x,y,r,r*.74,p,(24,2,16),0,None,a);k=((X_-x)**2+(Y_-y)**2)<(r*.36)**2;im[k]=(im[k]*.62).astype(np.uint8)
def pal_(o):return [DK,hx('300a2c 58123c 841e44 b03a50 d8686a f4a49a'),BR][min(2,int(o*3))]
SQ=[(150,235,92)]
def sc_big(t):
    """one balloon: oxygen crosses the thin wall and rides away; the blood turns from dark to bright"""
    q=t-c['oxy'];k=bk_(q*.45+.1);im=SA['big'][int(round(k*(len(SA['big'])-1)))].copy();cx,cy,R0=150,245,96;Rw=R0*(.84+.05*k);R=Rw+17
    # stream of cells round the sac: in dark at upper left, out bright at upper right
    A0,A1=math.radians(232),math.radians(-52)
    for i in range(17):
        s=(i/17+q*.085)%1;a=lp(A0,A1,s);x,y=cx+R*math.cos(a),cy+R*math.sin(a);rbc(im,x,y,9.5,pal_(ss(s,.12,.72)),math.degrees(a)+90)
    for i in range(12):   # neighbours
        s=(i/12+q*.07)%1;rbc(im,lp(-10,310,s),392+12*math.sin(s*7),8,BR if s>.5 else pal_(.4),20*math.sin(i))
    r=np.random.default_rng(2)
    for i in range(22):
        s=(q*.42+i/22+r.uniform(0,.02))%1;a=math.radians(r.uniform(12,168)+ (0));y0=-10;x0=cx+r.uniform(-14,14)
        if s<.42:u=s/.42;x,y=x0+3*math.sin(u*9+i),lp(y0,cy-60,u)
        elif s<.72:u=ss(s,.42,.72);x,y=lp(x0,cx+(Rw-6)*math.cos(a),u),lp(cy-60,cy+(Rw-6)*math.sin(a),u)
        elif s<.88:u=ss(s,.72,.88);z=lp(Rw-6,R,u);x,y=cx+z*math.cos(a),cy+z*math.sin(a)
        else:u=(s-.88)/.12;b=a-.35*u;x,y=cx+R*math.cos(b),cy+R*math.sin(b)
        mol(im,x,y,OX,4 if s<.88 else 3.4,i+q*2)
        if .72<s<.80:cv2.circle(im,(int(cx+Rw*math.cos(a)),int(cy+Rw*math.sin(a))),int(4+90*(s-.72)),(190,240,255),1)
    u=ss(t,c['oxy'],c['but']);return view(im,lp(150,172,u),lp(228,262,u),lp(1.12,1.55,u))
SC=[(150,176,48),(62,214,45),(238,212,46),(104,300,50),(202,308,51),(34,318,40),(150,402,47),(246,402,44),(58,408,42)]
SICK={4:1.,7:.96,6:.62}
def pair(im,x,y,a,r=3.):
    dx,dy=math.cos(a)*r*.95,math.sin(a)*r*.95
    for s in(-1,1):M.blob(im,x+s*dx,y+s*dy,r,r*.86,hx('0e3a1c 1c6a30 38a048 78d068 d0f8a8'),(4,24,12),0,None,0)
FLU=hx('5a3a10 84601c ac8a2c ccac48 e4cc74 f4e8ac')
def sc_corner(t):
    q=t-c['but'];k=bk_(q*.5+.1);j=int(round(k*(len(SA['sec'])-1)));im=SA['sec'][j].copy();d=SA['d'][j];r=np.random.default_rng(6);f=ss(t,c['fill'],c['so']-.25)
    for i,(cx,cy,R0) in enumerate(SC):
        Rw=R0*(.84+.05*k);R=Rw+8;m=9
        for a_ in range(m):
            s=(a_/m+q*.10+i*.13)%1;a=2*math.pi*s+i;x,y=cx+R*math.cos(a),cy+R*math.sin(a)
            if 0<=int(y)<520 and 0<=int(x)<300 and d[int(y),int(x)]>6.2:
                sick=i in SICK and f>.4;rbc(im,x,y,5.2,DK if sick else pal_(.2+.8*abs(math.sin(a/2))),math.degrees(a)+90)
    lv={}
    for i,fr in SICK.items():
        cx,cy,R0=SC[i];Rw=R0*(.84+.05*k);h=f*fr;y=cy+Rw-2*Rw*h*.92+1.2*np.sin(X_*.22+t*4);lv[i]=cy+Rw-2*Rw*h*.92
        if h>.01:kk=(np.hypot(X_-cx,Y_-cy)<Rw-.5)&(Y_>y);v_=.42+.22*noise(H,W,7,3+i)+.24*np.clip((Y_-y)/60,0,1)*-1+.25;im[kk]=ramp(np.clip(v_,0,.99),FLU,.9)[kk];e=kk&(Y_<y+1.6);im[e]=(255,246,200)
    g=ss(t,c['germs']-.1,c['germs']+.9)
    for n_ in range(26):
        i=(4,7,6)[n_%3];cx,cy,R0=SC[i];a=r.uniform(0,6.28);z=R0*.72*math.sqrt(r.uniform(.02,1));x,y=cx+z*math.cos(a)+2*math.sin(t*1.7+n_),cy+z*math.sin(a)+2*math.cos(t*1.3+n_*2)
        if i==6 and y<lv[6]+4 and f>.2:continue
        s=ss(g,n_/40,n_/40+.35)
        if s>0:x=lp(202+r.uniform(-8,8),x,s);y=lp(250,y,s);pair(im,x,y,a+t*.6,2.9)
    PT=[(1,.5,2.6),(2,.0,.9),(3,1.9,3.0),(0,2.6,.2),(5,1.6,3.0),(8,.6,2.4),(4,.4,2.6),(7,.4,2.6)]
    for n_ in range(34):
        i,a0,a1=PT[n_%8];s=(q*.42+n_*.137)%1;cx,cy,R0=SC[i];Rw=R0*(.84+.05*k);a=a0+(a1-a0)*r.random();bad=i in SICK and f>.1;u=ss(s,0,.62);x,y=lp(150,cx,u)+math.cos(a)*Rw*.86*u,lp(150,cy,u)+math.sin(a)*Rw*.86*u
        if s<.62 and (n_%3==0) and u<.5:continue
        if bad:
            y=min(y,lv.get(i,999)-4)
            if s>.62:y-=6*abs(math.sin((s-.62)*14));
            if y<cy-Rw+4:continue
        elif s>.62:z=Rw*.86+(16*ss(s,.62,.8));x,y=cx+z*math.cos(a),cy+z*math.sin(a)
        mol(im,x,y,OX,2.7,n_)
    u=ss(t,c['but'],c['germs']+.3);return view(im,lp(150,176,u),lp(270,306,u),lp(1.12,1.52,u))
# ---------------------------------------------------------------- the table
def table(v,t):
    a=t-c['fast'];
    if a<0:return
    x0,y0,w=14,92,242;h=int(266*ss(a,0,.16));v[y0+4:y0+h+4,x0+4:x0+w+4]=(10,8,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=INK
    v[y0:y0+h,x0:x0+w]=CREAM[y0:y0+h,x0:x0+w] if CREAM.shape[1]>=x0+w else WHT
    if h<260:return
    v[y0:y0+44,x0:x0+w]=(58,40,112);txt(v,(x0+12,y0+22),'DHA',VT(48),(255,226,120),'lm');txt(v,(x0+w-10,y0+22),'FAST IS',VT(32),(240,234,252),'rm')
    txt(v,(x0+12,y0+58),'MONTHS',VT(32),(96,84,110),'lm');txt(v,(x0+w-12,y0+58),'A MINUTE',VT(32),(96,84,110),'rm')
    for i,(g,n) in enumerate((('0 TO 5','60'),('6 TO 12','50'),('AFTER 12','40'))):
        y=y0+73+i*48
        if i==2:v[y:y+46,x0+4:x0+w-4]=(255,214,96)
        txt(v,(x0+9,y+23),g,VT(48),INK,'lm');txt(v,(x0+w-7,y+23),'>'+n,VT(48),(176,28,48),'rm')
        if i<2:v[y+47:y+48,x0+10:x0+w-10]=(170,160,150)
    b=t-c['means'];y=y0+222;v[y:y+44,x0:x0+w]=(196,40,58) if b>0 else (120,110,130)
    if b>0:txt(v,(x0+w//2,y+22),'FAST: DOCTOR TODAY',VT(32),(255,250,240),'mm')
    else:txt(v,(x0+w//2,y+22),'FAST BREATHING',VT(32),(255,250,240),'mm')
# ---------------------------------------------------------------- clip, x-ray
def sc_clip(t):
    q=t-c['clip'];on=q>.16;im=(CL['im'] if on else CL['im0']).copy()
    if on:
        s=CL['scr'];A=cv2.getPerspectiveTransform(np.float32([[0,0],[90,0],[90,44],[0,44]]),CL['q'].astype(np.float32));g=np.zeros((44,90,3),np.uint8);g[:]=(6,30,24);p=np.array([(x,32-int(22*max(0,math.sin((x*.10-t*7)))**3+4*max(0,math.sin(x*.10-t*7-1.3)))) for x in range(4,87)],np.int32);cv2.polylines(g,[p],False,(110,255,180),2);z=cv2.warpPerspective(g,A,(W,H),flags=0);im[s]=z[s]
    u=ss(q,0,1.2);return view(im,lp(150,154,u),262,lp(1.12,1.19,u))
XP=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc')
def xray():
    im=bgd('1c0c10 301418 48201e 603028',6,(150,240,150));a=XRV['clear'][74:374,3:297].astype(float).copy();h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];d=np.hypot((xx-92)/36,(yy-196)/30)+.13*noise(h,w,12,8);a=np.clip(a+.62*np.clip(1.25-d,0,1)*(a<.75),0,1);x0,y0=26,100;s=248/w;a=cv2.resize(a,(248,int(h*s)),interpolation=cv2.INTER_AREA);h=a.shape[0]
    im[y0-16:y0+h+16,x0-14:x0+262]=(40,44,56);im[y0-13:y0+h+13,x0-11:x0+259]=(208,220,232);im[y0-6:y0+h+6,x0-4:x0+252]=(236,246,255);im[y0:y0+h,x0:x0+248]=ramp(np.clip(a*.96,0,.99),XP,.8)[:h,:248] if a.shape==(H,W) else XP[np.clip((a*.96*12+np.tile(B8,(66,38))[:h,:248]*.9).astype(int),0,11)]
    for x in(80,212):im[y0-20:y0-2,x:x+16]=(60,62,76);im[y0-18:y0-4,x+2:x+14]=(150,156,172)
    return im.astype(np.uint8)
XR=xray()
def germ(v,x,y,kind,t):
    im=np.zeros((H,W,3),np.uint8)
    if kind=='v':
        for i in range(11):a=i*.571+t*.4;cv2.line(im,(60,60),(int(60+30*math.cos(a)),int(60+30*math.sin(a))),(226,96,120),2);cv2.circle(im,(int(60+31*math.cos(a)),int(60+31*math.sin(a))),3,(255,170,150),-1)
        M.blob(im,60,60,23,23,hx('4a0c30 84204c c0406a ea7088 ffb8b0'),(30,4,20),1,None,0)
    else:
        for s in(-1,1):M.blob(im,60+s*15,60,17,15,hx('0e3a1c 1c6a30 38a048 78d068 d0f8a8'),(4,24,12),1,None,0)
    k=im.any(2)[18:102,18:102];y=int(y);v[y-42:y+42,x-42:x+42][k]=im[18:102,18:102][k]
def sc_xr(t):
    q=t-c['xr'];im=XR.copy();y=int(-26*(1-ss(q,-.1,.2)));v,p=view(im,150,lp(232,226,ss(q,0,4)),lp(1.12,1.24,ss(q,0,4)));f=.92+.02*math.sin(t*3);v=(v*f).astype(np.uint8);return v,p
def tile(v,x,y,w,h,pic,t0,t,name,ok=False):
    a=ss(t,t0,t0+.16)
    if a<=0:v[y:y+h,x:x+w]=(34,26,52);v[y+2:y+h-2,x+2:x+w-2]=(48,38,72);return
    hh=int(h*a);y0=y+(h-hh)//2;v[y0-2:y0+hh+2,x-2:x+w+2]=(236,52,66) if not ok else (60,190,140);v[y0:y0+hh,x:x+w]=pic[:hh,:w]
    if a>=1:
        v[y+h-50:y+h,x:x+w]=(150,18,36)
        for j,l in enumerate(name.split('|')):txt(v,(x+w//2,y+h-37+24*j),l,VT(32),(255,246,236),'mm')
def crop_(im,cx,cy,z,w,h):
    A=np.float32([[z,0,w/2-cx*z],[0,z,h/2-cy*z]]);return cv2.warpAffine(im,A,(w,h),flags=0)
TW,TH=119,174
def cupno(t):
    im=bgd('0c2c30 144446 1e5e5c 2c7a74',3,(150,250,90))[100:100+TH,60:60+TW].copy();x,y=60,62;p=np.array([(x-24,y-32),(x+24,y-32),(x+18,y+34),(x-18,y+34)],np.int32);cv2.fillPoly(im,[p],(90,166,216));cv2.fillPoly(im,[np.array([(x-24,y-32),(x-12,y-32),(x-9,y+34),(x-18,y+34)],np.int32)],(166,212,240));cv2.polylines(im,[p],True,(10,28,52),2);cv2.ellipse(im,(x,y-32),(24,7),0,0,360,(232,246,255),-1);cv2.ellipse(im,(x,y-31),(20,5),0,0,360,(120,190,232),-1);cv2.ellipse(im,(x,y-32),(24,7),0,0,360,(10,28,52),1)
    for a,b in(((x-36,y-42),(x+36,y+44)),((x+36,y-42),(x-36,y+44))):cv2.line(im,a,b,(70,6,16),9);cv2.line(im,a,b,(230,40,56),5)
    return im
def low(t):
    im=np.zeros((TH,TW,3),np.uint8);im[:]=(8,26,26);im[::8]=(12,38,38);p=np.array([(x,34-int(12*max(0,math.sin(x*.16-t*8))**3)) for x in range(6,TW-6)],np.int32);cv2.polylines(im,[p],False,(255,120,96),2)
    for i in range(5):im[100-i*9:107-i*9,24+i*15:36+i*15]=(255,96,84) if i<1 or (i==1 and math.sin(t*5)>0) else (34,60,60)
    _b(im_:=np.zeros((H,W,3),np.uint8),20,20,7,OX,(8,20,40));k=im_[:40,:40].any(2);im[50:90,2:42][k]=im_[:40,:40][k];return im
SL_=PO['sleepy'];BLU_=PO['blue']['im']
def sc_warn(t):
    v=bgd('1c0612 300a1c 480f28 641634',8,(150,250,160))[20:20+VH,15:15+VW].copy();sy=int(Nt(t)*0);n=.767*(t-c['cd']);w,h=TW,TH
    tile(v,12,76,w,h,cupno(t),c['cd'],t,"CAN'T|DRINK");tile(v,139,76,w,h,crop_(SL_[1 if bk_(n)>.5 else 0]['im'],150,292,.66,w,h),c['sl'],t,'VERY|SLEEPY');tile(v,12,256,w,h,crop_(BLU_,150,284,.66+.02*bk_(n),w,h),c['bl'],t,'BLUE|LIPS');tile(v,139,256,w,h,low(t),c['lo'],t,'LOW|OXYGEN');return v
def sc_hosp(t):
    q=t-c['hosp'];k=ss(q,.10,.62);d=PR['h'][int(round(k*(len(PR['h'])-1)))];im=d['im'].copy();x,y=150,int(d['sg'].mean(0)[1]);im[y-24:y+24,26:274]=(196,30,48);im[y-24:y-21,26:274]=(255,150,140);txt(im,(x,y),'HOSPITAL',VT(48),(255,250,244),'mm')
    kk=((X_-150)/(20+130*k))**2+((Y_-505)/26)**2<1;kk&=(B_<.5)&(Y_>488);im[kk]=np.clip(im[kk]*1.0+np.array([40,46,30]),0,255).astype(np.uint8);u=ss(q,.1,.95);return view(im,150,lp(214,222,u),lp(1.12,1.24,u))
# ---------------------------------------------------------------- home
def sc_home(t):
    n=.767*(t-c['pn'])
    if t<c['anti']:
        D_=PO['drink'];im=D_[2 if .95<t-c['pn']<1.07 else (1 if bk_(n)>.5 else 0)]['im'];u=ss(t,c['pn'],c['anti']);return view(im.copy(),150,lp(230,205,u),lp(1.14,1.42,u)+.01*bk_(n*2))
    im=PO['smile']['im'].copy();q=t-c['anti'];b=PR['bot'];Yt=int(lp(560,356,ss(q,-.05,.22)));
    if Yt<520:v_=.55+.12*np.sin(Y_*.9+2*noise(H,W,30,2))+.14*noise(H,W,14,7);k=Y_>Yt-34;im[k]=ramp(np.clip(v_,0,.99),hx('4a2e20 6e4a30 926a44 b48a5c ccaa78 e0c698'),.9)[k];k=(Y_>Yt-34)&(Y_<Yt-31);im[k]=(250,226,180)
    a=b['im'].copy();ys,xs=np.nonzero(b['lab']);put(im,a,b['m'],247,Yt-80,.80)
    f,p=view(im,150,lp(238,244,ss(q,0,1.6)),lp(1.14,1.18,ss(q,0,1.6)));f=f
    lx=247+(xs.mean()-150)*.80;ly=Yt-80+(ys.mean()-260)*.80;x,y=p((lx,ly)) if 0 else p(lx,ly)
    if q>.2:txt(f,(int(x),int(y)-9),'ANTI-',VT(32),(150,24,50),'mm');txt(f,(int(x),int(y)+12),'BIOTIC',VT(32),(150,24,50),'mm')
    return f,p
def big46(v,t):
    q=t-c['end']
    if q<0 or t>c['little']+.1:return
    m=np.zeros((VH,VW,3),np.uint8);txt(m,(45,24),'46',VT(48),(255,255,255),'mm');s=np.repeat(np.repeat(m[:48,:90,0]>120,2,0),2,1);y0,x0=78,int(18);k=np.zeros((VH,VW),bool);k[y0:y0+96,x0:x0+180]=s;o=cv2.dilate(k.astype(np.uint8),np.ones((7,7)))>0;a=ss(q,0,.12)*(1-ss(t,c['little'],c['little']+.1));v[o&(B2<a)]=(60,20,60);v[k&(B2<a)]=(255,120,104)
def bars(v,t):
    """what one breath brings home, and how often she breathes"""
    x,y=12,72;v[y:y+54,x:258]=(20,14,42);a=1-.45*ss(t,c['so']+.3,c['less']+.4);b=.40+.5*ss(t,c['she'],c['she']+.7)
    for i,(nm,f,col) in enumerate((('OXYGEN IN',a,(90,190,245)),('BREATHING',b,(255,196,80)))):
        Y=y+7+i*25;txt(v,(x+7,Y+7),nm,VT(32),(222,212,246),'lm')
        for j in range(8):v[Y:Y+13,x+142+j*12:x+152+j*12]=col if j<round(8*f) else (50,40,84)
def frame(t):
    P=None
    if t<c['doc']:
        v,p,tt=sc_room(t,'hc');pops(v,t,p(*tt[0]));LB(v,t,-.3,c['doc']-.12,"SHE'S TWO, HOT","AND COUGHING",None,RED)
    elif t<c['tum']:
        v,p,tt=sc_room(t,'wc');pops(v,t,p(*tt[0]));LB(v,t,c['doc']+.1,c['tum']-.1,"THE DOCTOR HASN'T",'TOUCHED HER YET',None,BLU)
    elif t<c['go']:
        v,p,tt=sc_room(t,'tc');pops(v,t,p(*tt[0]));LB(v,t,c['tum']+.05,c['what']-.05,'JUST WATCHING','HER TUMMY',None,GOLD);LB(v,t,c['what'],c['go']-.08,'COUNTING','WHAT?',None,RED)
    elif t<c['tiny']:v,p=sc_down(t);LB(v,t,c['go']+.05,c['tiny']-.12,'GO DOWN: THE VERY','END OF THE LUNG',None,BLU)
    elif t<c['oxy']:v,p=sc_clus(t);LB(v,t,c['tiny']+.05,c['air']-.05,'TINY BALLOONS','',None,RED);LB(v,t,c['air'],c['oxy']-.1,'AIR COMES IN','',None,BLU)
    elif t<c['but']:v,p=sc_big(t);LB(v,t,c['oxy']+.05,c['but']-.1,'OXYGEN SLIPS INTO','THE BLOOD',None,BLU)
    elif t<c['so']:v,p=sc_corner(t);LB(v,t,c['but']+.1,c['fill']-.05,'ONE CORNER:','GERMS MOVED IN',None,GRN);LB(v,t,c['fill'],c['so']-.1,'THE BALLOONS','FILL WITH FLUID',None,GOLD)
    elif t<c['thats']:v,p=sc_more(t);bars(v,t);LB(v,t,c['so']+.05,c['make']-.05,'EVERY BREATH','BRINGS HOME LESS',None,BLU);LB(v,t,c['make'],c['thats']-.1,'SO SHE TAKES','MORE BREATHS',None,GOLD)
    elif t<c['clip']:
        v,p,tt=sc_room(t,'tc') if t<c['age'] else sc_room(t,'hc')
        if t<c['fast']:pops(v,t,p(*tt[0]))
        LB(v,t,c['thats']+.05,c['calm']-.05,'COUNT FOR ONE','WHOLE MINUTE',None,GRN);LB(v,t,c['calm'],c['age']-.05,'ONE WHOLE MINUTE','WHILE SHE IS CALM',None,GRN)
        if t>=c['fast']:v=(v*.45).astype(np.uint8)
        table(v,t);LB(v,t,c['age']+.03,c['means']-.03,'AT HER AGE, OVER','40 IS FAST',None,RED)
    elif t<c['xr']:v,p=sc_clip(t);LB(v,t,c['clip']-.02,c['xr']-.02,'THEN A CLIP','FOR THE OXYGEN',None,BLU)
    elif t<c['pn']:
        v,p=sc_xr(t);q=t-c['notf']
        if 0<=q and t<c['cant']-.02:b=card(v,q,'X-RAY EVERY','COUGH',150);cross(v,q-.35,*b)
        if c['cant']<=t<c['sick']:
            a=ss(t,c['cant'],c['cant']+.2)
            germ(v,78,lp(300,190,a),'v',t);germ(v,192,lp(300,190,a),'b',t);cv2.circle(v,(135,190),17,(24,16,48),-1);txt(v,(135,190),'?',VT(48),(255,240,170),'mm')
        LB(v,t,c['xr']+.05,c['notf']-.05,'THE X-RAY?','',None,BLU);LB(v,t,c['cant']+.1,c['sick']-.08,"IT CAN'T TELL","VIRUS OR BACTERIA",None,GOLD);LB(v,t,c['sick']+.05,c['pn']-.1,'ONLY FOR THE','VERY SICK ONES',None,RED)
    elif t<c['cd']:v,p=sc_home(t);LB(v,t,c['pn']+.05,c['drink']-.03,'PNEUMONIA?','',None,GOLD);LB(v,t,c['drink'],c['anti']-.1,'BUT DRINKING','AND ALERT',None,GRN);LB(v,t,c['anti']+.1,c['cd']-.1,'USUALLY TREATED','BY MOUTH, AT HOME',None,GRN)
    elif t<c['hosp']:v=sc_warn(t)
    elif t<c['end']:v,p=sc_hosp(t);LB(v,t,c['hosp']+.08,c['end']-.08,'HOSPITAL. NOW.','',None,RED)
    elif t<c['little']:v,p,tt=sc_room(t,'wc');big46(v,t);LB(v,t,c['end']+.15,c['little']-.08,'FORTY SIX,','SAYS THE DOCTOR',None,RED)
    else:v,p,tt=sc_room(t,'hc');LB(v,t,c['little']+.05,DUR-.12,'HER TUMMY HAD','ALREADY TOLD HER',None,GOLD)
    hud(v,t);return cuts(v,t,C,['doc','tum','go','tiny','oxy','but','so','thats','age','clip','xr','pn','anti','cd','hosp','end','little'])
if __name__=='__main__':main('fullminute',frame,DUR,sys.argv)
