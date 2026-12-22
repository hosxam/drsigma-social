import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/naloxone')
from kit import *
import kit;from kit import _b
from people import Man
HERE='/home/claude/px/vid/naloxone/';A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
C,DUR=cues('naloxone',dict(talk=('hes talking',0,-.05),why=('so why',0,-.07),start=('start at',0,-.08),tells=('this is what',0,-.04),opi=('and the opioid is',0,-.08),sit1=('sitting on',0,.0),forgets=('so he forgets',0,-.08),pin=('pinpoint',0,-.08),five=('five',0,-.08),give=('then you give',0,-.08),nalx=('naloxone',0,-.03),wants=('it wants',0,-.08),strong=('and its stronger',0,-.04),kick=('it kicks',0,-.03),off=('off',0,-.02),
    gasp=('he gasps',0,-.08),sits=('he sits',0,-.03),angry=('hes angry',0,-.08),relax=('everyone',0,-.08),home=('he wants to go',0,-.04),look=('but look',0,-.07),stay=('naloxone doesnt',0,-.04),opio=('and the opioid',1,-.06),never=('it never',0,-.03),still=('its still',0,-.04),lets=('so the naloxone',0,-.05),go=('lets go',0,.0),back=('and the opioid sits',0,-.04),down=('back down',0,.05),
    eyes=('his eyes',0,-.02),slows=('his breathing',0,-.08),nobody=('and this time',0,-.08),nob=('nobody',0,-.04),wakes=('so when he',0,-.08),job=('the job',0,-.05),keep=('keep him',0,-.05),count=('count his',0,-.08),slow=('if they slow',0,-.05),again=('give it again',0,-.08),end=('he woke up',1,-.08),thats=('thats the',0,-.05),wait=('wait until',0,-.08)),tail=1.15)
c=C;TILE=np.tile(B8+.5,(66,38))[:H,:W];VTL=TILE[:VH,:VW]
CR,CT,CA,CL,WL,WS,WSL,NS,NW=[A(n) for n in('c_rise','c_talk','c_ang','c_lie','w_lie','w_sit','w_slump','n_sit','n_walk')]
BUST,EYES=Man('bust'),Man('eyes');GH,MO,RC=A('ghost'),A('mole'),A('recep')
def mend(L):
    for d in L:         # a few trouser pixels peep through the shirt: close them
        nm=list(d['names']);k=(d['pid']==nm.index('h_trou')).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(k)
        for i in range(1,n):
            if s[i,4]<160:
                m=cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))>0
                for kk in('day','dim'):
                    if kk in d:d[kk][m]=np.roll(d[kk],16,1)[m]
for L_ in(CR,CT,CA,CL,WL,WS,WSL):mend(L_)
def mend2(L):
    for d in L:         # armpit gaps in the scrubs
        nm=list(d['names']);sk=(d['pid']==nm.index('h_skinc'))&d['m'];sc=((d['pid']==nm.index('h_scrub'))&d['m']).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(sk.astype(np.uint8))
        for i in range(1,n):
            c_=(l==i).astype(np.uint8);ring=(cv2.dilate(c_,np.ones((3,3),np.uint8))>0)&(c_==0)
            if s[i,4]<260 and sc[ring].mean()>.62:
                m=cv2.dilate(c_,np.ones((3,3),np.uint8))>0;ys,xs=np.nonzero(sc);yy,xx=np.nonzero(m);r=np.random.default_rng(i)
                j=[int(r.choice(np.argsort((ys-a)**2+(xs-b)**2+9999*m[ys,xs])[:25])) for a,b in zip(yy,xx)]
                for kk in('day','dim'):d[kk][yy,xx]=(d[kk][ys[j],xs[j]]*.72).astype(np.uint8)
mend2(NW);mend2(NS)
PUR=(150,76,196);NAL=(30,170,80)
# ---------- breathing: one rate drives the number, the trace, the lungs and the chest
RK=[(0,5),(.25,5),(.95,14),(c['why'],14),(c['why']+1.25,0),(c['start']-.02,0),(c['start'],14),(c['sit1']+.15,14),(c['forgets']+.2,5),(c['off'],5),(c['gasp']+.45,18),(c['relax'],14),(c['down']+.2,14),(c['slows'],8),(c['nobody'],4),(c['nob']+.55,0),(c['wakes']-.02,0),(c['wakes'],14),(c['slow'],14),(c['again']-.05,6),(c['again']+.35,6),(c['end']-.05,14),(DUR+1,14)]
rate=lambda t:float(np.interp(t,[a for a,_ in RK],[b for _,b in RK]))
_T=np.arange(-300,int((DUR+1)*100))/100.;_R=np.array([rate(max(0,x)) for x in _T]);_PH=np.cumsum(_R)/100/60*5.2
ph=lambda t:float(np.interp(t,_T,_PH))
def br(t):return (.5-.5*math.cos(2*math.pi*ph(t)))*(.62+.38*cl(rate(t)/12))
def hud(v,t,y=26,big=False):
    x0,x1,h=14,256,42;r=rate(t);n=int(round(r));col=(70,240,170) if n>=11 else (255,186,70) if n>=7 else (255,74,88)
    v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(18,16,24);v[y-1:y+h+1,x0-1:x1+1]=(150,164,172);v[y:y+h,x0:x1]=(8,20,28);v[y:y+h:8,x0+54:x1]=(12,34,42);v[y:y+h,x0+54:x1:8]=(12,34,42);v[y:y+h,x0+52:x0+54]=(60,74,84)
    txt(v,(x0+59,y+2),'BREATHS A MINUTE',SK,(170,216,216));fl=n<7 and int(t*6)%2;txt(v,(x0+27,y+h//2+1),str(n),VT(48),(255,214,214) if fl else col,'mm')
    a,b=x0+58,x1-5;p=[(i,int(y+h-6-(h-20)*br(t-(b-i)/(b-a)*2.6))) for i in range(a,b)];cv2.polylines(v,[np.array(p,np.int32)],False,tuple(int(q*.4) for q in col),4);cv2.polylines(v,[np.array(p,np.int32)],False,col,2);q=p[-1];cv2.circle(v,q,3,(255,255,255),-1)
# ---------- the bay
def zcomp(im,z,s,k='day'):
    m=s['m']&(s['z']>z);im[m]=s[k][m];return m
_r=WS[0];_pid=_r['pid'];_nm=list(_r['names'])
def scr(im,d,t):
    """live monitor on the wall and light through the door"""
    k=d['pid']==list(d['names']).index('r_screen')
    if not k.any():return
    ys,xs=np.nonzero(k);x0,x1=xs.min(),xs.max();
    im[k]=(8,26,34);col=(70,240,170) if rate(t)>=11 else (255,186,70) if rate(t)>=7 else (255,74,88);
    for x in range(x0+1,x1):
        yy=np.flatnonzero(k[:,x]);
        if len(yy)<8:continue
        a,b=yy.min(),yy.max();u=(x-x0)/max(1,x1-x0);y=int(b-5-(b-a)*.42*br(t-(1-u)*2.4));im[max(a,y-1):y+1,x]=col;y=int(a+(b-a)*.30-(b-a)*.2*ecg(t-(1-u)*1.6,'n'));im[max(a,y-1):y+1,x]=(110,220,255)
def door(im,d,t,op,dim=0.):
    k=d['pid']==list(d['names']).index('r_light')
    if not k.any():return
    ys,xs=np.nonzero(k);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;sx=lp(x1,x0,1-op)
    v=.80-.34*(Y_-y0)/(y1-y0)-.10*np.abs(np.sin((X_-x0)*.09))+.25*np.exp(-((Y_-y0-22)/9)**2)-.22*dim;g=k&(X_<sx+0*Y_);im[k]=ramp(np.clip(v,0,.99),hx('4a2a2c 7a4430 a86838 d29248 f0bc62 fcdc90 fff2c4 fffdf0'),.9)[k]
    # corridor: far wall with a hand rail, floor
    f=k&(Y_>y1-70);im[f]=ramp(np.clip(.62-.004*(Y_-y1+70)-.2*dim,0,.99),hx('3a2630 5c3c40 86584a b0805a d4a870 eccc94'),.9)[f];r=k&(np.abs(Y_-(y1-104)+.10*(X_-x0))<2);im[r]=(150,96,60)
    if op<1:
        xs_=lp(x0,x1,op);l=k&(X_>=xs_);u=X_-xs_;q=ramp(np.clip(.56-.10*(Y_-y0)/(y1-y0)+.03*NZ-.3*dim,0,.99),hx('10202e 1a3246 26485e 345f78 487a92 6698ac 8cb8c6'),.9);im[l]=q[l];im[l&(u<3)]=(200,214,222);w=l&(np.abs(u-30)<13)&(Y_>y0+34)&(Y_<y0+92);im[w]=(236,196,120);im[l&(np.abs(u-12)<2)&(Y_>y0+130)&(Y_<y0+160)]=(226,234,240)
NZ=noise(H,W,2,7)
def bay(t,d,nurse=None,op=1.,dim=0.,fade=1.):
    im=d['day'].copy()
    if dim>0:im=cv2.addWeighted(d['day'],1-dim,d['dim'],dim,0)
    door(im,d,t,op,dim);scr(im,d,t)
    if nurse is not None:
        k=d['pid']==list(d['names']).index('r_light');o=nurse['m']&((nurse['z']>d['z'])|k)&(TILE<fade);im[o]=nurse['day'][o]
    return im
motes=np.random.default_rng(4).random((40,4))
def air(im,t,col=(255,244,206),n=26):
    for a,b,e,f in motes[:n]:
        x=(a*W+9*math.sin(t*.7+e*9)+t*6*e)%W;y=(b*H-t*(5+9*f))%H;im[int(y),int(x)]=col
_k=np.isin(_pid,[_nm.index('c_seat')])&(X_<296);_yy,_xx=np.nonzero(_k);CH_=(int(_xx.mean()),int(_yy.mean()))
def closeup(im_,t):
    im=im_.copy();air(im,t);return im
# ---------- see-through man: brain, stem, windpipe, lungs
def pal_(im,p,g=1.):l=(im@np.array([.3,.59,.11]))/255.;return ramp(np.clip(l*g,0,.99),hx(p),.9)
GSK=pal_(GH['skin']['im'],'070c1c 0c1630 142448 1e3664 2c4c82 40689e 5c88b8 84aed0',.86);GO_=cv2.dilate(GH['skin']['m'].astype(np.uint8),np.ones((3,3)))>0;GO_&=~GH['skin']['m'];GBG=bgd('060812 0b1020 131b32 1d2946 2a3c5e',4,(150,150,150))
ST_=GH['stem'];_y,_x=np.nonzero(ST_['m']);STEM=(int(apix(ST_,(0,.782,-.008))[0]),int(apix(ST_,(0,.782,-.008))[1]))
LUNGC=(int(apix(ST_,(0,.52,0))[0]),int(apix(ST_,(0,.52,0))[1]))
NERV=np.array(bez([STEM,(STEM[0]+2,STEM[1]+44),(STEM[0]-2,STEM[1]+100),(LUNGC[0]-14,LUNGC[1]-10)],30))
def ghost(t,sup=0.,col=(255,214,80)):
    """sup 0..1: how far the opioid holds the switch down"""
    im=GBG.copy();m=GH['skin']['m'];im[m]=GSK[m];im[GO_]=(110,190,236)
    L=GH['lung'][int(round(cl(br(t))*7))];o=cv2.dilate(L['m'].astype(np.uint8),np.ones((3,3)))>0;q=GH['tr'];im[q['m']]=q['im'][q['m']];im[o]=(14,6,14);l=L['im']
    if sup>0:l=np.clip(l*(1-.45*sup)+grey(l,1.)*np.array([.62,.66,.95])*.45*sup,0,255).astype(np.uint8)
    im[L['m']]=l[L['m']]
    b=GH['brain'];o=cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,14);k=b['m'];im[k]=(b['im'][k]*.66).astype(np.uint8);im[k&~ST_['m']]=np.clip(im[k&~ST_['m']]*np.array([.9,.86,1.06]),0,255).astype(np.uint8)
    P=np.round(NERV).astype(np.int32);cv2.polylines(im,[P],False,(20,10,20),6);cv2.polylines(im,[P],False,(214,160,60) if sup<.5 else (96,72,120),3);cv2.polylines(im,[P-[1,0]],False,(255,226,140) if sup<.5 else (140,110,170),1)
    f=ph(t)%1;gl=max(0,1-f*3.2)*(1 if rate(t)>.6 else 0);s=ST_['im'].astype(float);cc=np.array([1.25,1.05,.55]) if sup<.5 else np.array([.70,.42,.95]);s=np.clip(s*cc*(.80+.55*gl),0,255).astype(np.uint8);o=cv2.dilate(ST_['m'].astype(np.uint8),np.ones((3,3)))>0;im[o]=(30,10,20);im[ST_['m']]=s[ST_['m']]
    d=np.hypot(X_-STEM[0],Y_-STEM[1]);k=(d<34+16*gl)&(TILE<(.20+.55*gl)*(1-d/(40+16*gl)));im[k]=np.clip(im[k]*.4+np.array(col if sup<.5 else (170,90,230))*.65,0,255).astype(np.uint8)
    if gl>0:cv2.circle(im,STEM,int(20+50*f),(255,236,150) if sup<.5 else (190,120,240),1)
    if rate(t)>.6 and f<.42:
        i=f/.42*(len(NERV)-1)
        for j in range(4):
            x,y=NERV[int(max(0,i-j*1.4))];cv2.circle(im,(int(x),int(y)),6-j,(60,20,8),-1);cv2.circle(im,(int(x),int(y)),5-j,(255,250,200) if j<2 else (255,190,60),-1)
    air(im,t,(120,170,230));return im
# ---------- the seat
OY=74;SEAT=(150,OY+104)
OUTB=bgd('070a1e 0e1434 18204c 242e66 364482 5066a4',6,(150,120,120));INB=bgd('1a0820 2c1034 421a48 5c2858 7a3c68 9c5a7c',9,(150,430,120))
def seatbase():
    im=OUTB.copy();k=Y_>OY+150;im[k]=INB[k];r=np.random.default_rng(8)
    for i in range(26):      # vesicles and protein grains inside the cell
        x,y,s=r.uniform(0,W),r.uniform(OY+300,H),r.uniform(5,15);M.blob(im,x,y,s,s*.86,hx('34123c 4c1e50 6a3064 8c4a78 b06c8c d298a8'),(24,8,28),i)
    for i in range(240):x,y=int(r.uniform(1,W-3)),int(r.uniform(OY+240,H-3));im[y:y+2,x:x+2]=[(150,92,140),(92,48,104),(206,150,170)][i%3]
    return im
SB=seatbase()
def mol_(im,kind,x,y,i,sc=1.,dim=0.,al=None):a,m=MO[kind][int(i)%len(MO[kind])];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;put(im,a*0+np.array([16,4,24],np.uint8),o,x,y,sc,0,al);return put(im,a,m,x,y,sc,0,al,((18,20,58),dim) if dim else None)
CROWD=[(r_[0]*W,r_[1],r_[2],r_[3],r_[4]) for r_ in np.random.default_rng(21).random((26,5))]
def crowd(im,t,n,layer,k=1.):
    for i,(x,a,b,d,e) in enumerate(CROWD[:n]):
        far=i%3!=0
        if far!=(layer==0):continue
        y=20+a*(OY+44)*.98;X=(x+(8+10*b)*t*(1 if d>.5 else -1)*.8)%(W+60)-30;Y=y+7*math.sin(t*(1+b)+e*6)
        if not far and abs(X-150)<56 and Y>70:Y=70-(56-abs(X-150))*.5
        mol_(im,'op',X,Y,t*(2+3*b)+e*12,(.62 if far else .98)*k,.55 if far else 0)
def seat(t,op=None,nx=None,sig=1.,n=0,greens=0,shk=0):
    """op / nx = (x,y,seated 0/1, spin) or None; sig = how much of the breathe signal passes"""
    im=SB.copy();crowd(im,t,n,0);bob=int(round(1.5*math.sin(t*2.2)));a,m,z=RC['all'];h=a.shape[0]
    f=ph(t)%1;S0=OY+bob
    # signal line in the cell
    for sg in(-1,1):
        p=[]
        for i in range(0,118):
            u=i/118;w=(t*1.5-u*1.3)%1;y=S0+262+16*math.sin(u*2.2)-(26*sig*math.exp(-((w-.5)/.06)**2)-9*sig*math.exp(-((w-.62)/.05)**2));p.append((150+sg*(38+i),int(y)))
        q=[np.array(p,np.int32)];cv2.polylines(im,q,False,(24,8,20),6);cv2.polylines(im,q,False,(255,196,60) if sig>.5 else (112,74,130),3);cv2.polylines(im,[q[0]-[0,1]],False,(255,246,190) if sig>.5 else (150,110,170),1)
    y0=S0;k=np.zeros((H,W),bool);k[y0:y0+h]=m;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,6,18);J=im[y0:y0+h];J[m]=a[m]
    if op and op[2] or nx and nx[2]:   # glow in the pocket
        cc=np.array([190,90,250]) if (op and op[2]) else np.array([80,255,140]);d=np.hypot(X_-150,(Y_-SEAT[1]-bob));g=(d<66+5*math.sin(t*6))&(TILE<.5*(1-d/72));im[g]=np.clip(im[g]*.5+cc*.55,0,255).astype(np.uint8)
    else:
        q=.5+.5*math.sin(t*6);d=np.hypot(X_-150,(Y_-SEAT[1]-bob));g=(d<44)&(TILE<(.22+.22*q)*(1-d/48));im[g]=np.clip(im[g]*.6+np.array([255,230,150])*.5,0,255).astype(np.uint8)
    for kd,e in(('op',op),('nx',nx)):
        if e is None:continue
        if e[2]:mol_(im,kd+'s',e[0],e[1]+bob,t*5,1.12 if kd=='nx' else 1.08)
        else:mol_(im,kd+'s' if e[3]==0 else kd,e[0],e[1],t*5 if e[3]==0 else t*e[3],1.08 if e[3]==0 else 1.5)
    if (op and op[2]) or (nx and nx[2]):      # the two front helices close over the edge of it
        for i in(0,1,5,6):pass
    crowd(im,t,n,1)
    r=np.random.default_rng(5)
    for i in range(greens):
        x=(r.uniform(0,W)+t*14*r.uniform(-1,1))%W;y=(r.uniform(20,OY+60)-t*22*r.uniform(.6,1.2))%(OY+70);mol_(im,'nx',x,y,t*4+i*3,.9)
    air(im,t,(150,170,240));return im
def burst(im,x,y,q,col=(255,250,200),n=14,R=70):
    if 0<=q<.34:
        for i in range(n):a=i*2*math.pi/n+.2;r=18+R*q/.34;l=16*(1-q/.34);cv2.line(im,(int(x+math.cos(a)*r),int(y+math.sin(a)*r)),(int(x+math.cos(a)*(r+l)),int(y+math.sin(a)*(r+l))),col,3 if i%2 else 2)
# ---------- syringe on the drip line
def soft(a):
    a=cv2.resize(a[60:460,20:251],(W,H),interpolation=cv2.INTER_AREA);l=cv2.GaussianBlur(a,(0,0),4)[::3,::3].astype(float)*np.array([.62,.66,.78]);l=np.floor((l+BMX[:l.shape[0],:l.shape[1],None]*30)/22)*22;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
BMX=TILE-.5
def mkroom(d):im=d['day'].copy();door(im,d,0,1.);return soft(im)
PB=[mkroom(WL[0]),mkroom(WS[0])]
def push(t,q,seed=0):
    """q 0..1 plunger"""
    im=PB[seed].copy();air(im,t);I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(14,16,28)
    P=[(84,-10),(86,90),(84,214)];P2=[(84,268),(86,340),(70,430),(40,540)]
    for a,wd,cc in((bez(P,20),15,ol),(bez(P,20),11,(150,176,196)),(bez(P,20),5,(214,232,240)),(bez(P2,24),15,ol),(bez(P2,24),11,(150,176,196)),(bez(P2,24),5,(214,232,240))):d.line([tuple(x) for x in a],fill=cc,width=wd)
    # port
    d.rounded_rectangle((66,206,102,276),5,fill=(196,208,220),outline=ol,width=2);d.rectangle((70,210,76,272),fill=(244,250,252));d.rectangle((100,226,128,254),fill=(56,140,220),outline=ol,width=2);d.rectangle((102,229,126,234),fill=(150,210,250))
    # syringe
    x,y,Ln=140,240,104;e=int(lp(x+78,x+8,q));d.rectangle((126,232,142,248),fill=(226,234,240),outline=ol,width=2);d.rectangle((x,y-30,x+Ln,y+30),fill=(176,206,220),outline=ol,width=2);d.rectangle((x+3,y-26,e,y+26),fill=(38,178,84));d.rectangle((x+3,y-26,e,y-17),fill=(150,250,150));d.rectangle((x+3,y+16,e,y+26),fill=(16,116,60));d.rectangle((e,y-27,e+14,y+27),fill=(40,42,58),outline=ol);d.rectangle((e+14,y-8,e+86,y+8),fill=(232,238,244),outline=ol);d.rectangle((e+14,y+3,e+86,y+7),fill=(170,184,200))
    for i in range(1,9):d.line((x+i*11,y-30,x+i*11,y-(12 if i%4==0 else 20)),fill=ol,width=2)
    d.rectangle((x+Ln-4,y-40,x+Ln+4,y+40),fill=(196,214,226),outline=ol,width=2);d.rectangle((e+82,y-24,e+92,y+24),fill=(232,238,244),outline=ol,width=2)
    d.rectangle((x+3,y-28,x+Ln-6,y-27),fill=(246,252,255));im[:]=np.array(I);finger(im,e+91,y+2,True)
    if q>0:
        for j in range(12):
            u=(t*1.5+j/12)%1;Q=bez(P2,24);i=u*23;a=Q[int(i)];xx,yy=a[0],a[1]
            if u<q*1.6:_b(im,xx,yy,6,hx('06401c 148c3c 48d468 acf8ae f0fff0'),(4,30,16))
        for j in range(5):u=(t*2+j/5)%1;_b(im,lp(130,84,u),240+(0 if u<.8 else 20*(u-.8)*5),4,hx('06401c 148c3c 48d468 acf8ae f0fff0'),(4,30,16))
    return im
def finger(im,x,y,side=False):
    """gloved fingertip from above, pad resting on the upper lid"""
    XX,YY=(X_,Y_) if not side else (Y_,-X_)
    if side:x,y=y,-x
    U=(XX-x-(y-YY)*.10);w=27-10*np.clip((YY-(y-26))/26,0,1)**2.2+4*np.clip((y-90-YY)/90,0,1);cap=(U/26.)**2+((YY-(y-24))/24.)**2<1;m=((np.abs(U)<w)&(YY<y-24))|(cap&(YY>=y-24));o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)),iterations=2)>0;im[o]=(8,16,36);t=np.clip(U/27.,-1,1)
    v=.62-.42*t-.30*t*t+.05*np.sin((YY-y)*.22+2*t)*(np.abs(YY-y+74)<18)+.03*NZ-.12*np.clip((YY-y+14)/14,0,1);im[m]=ramp(np.clip(v,0,.99),hx('0a2450 123c7c 1f5aa8 3a80cc 66a8e8 a0d0f8 e0f2ff'),.9)[m]
    for d_ in(-82,-70):k=m&(np.abs(YY-y-d_-3*t*t*2)<1.1)&(np.abs(t)<.85);im[k]=(18,58,112)
# ---------- faces
def mk_fbg():
    im=cv2.resize(CT[0]['day'][0:200,0:115],(W,H),interpolation=cv2.INTER_AREA);im=cv2.resize(cv2.GaussianBlur(im,(0,0),7)[::3,::3],(W,H),interpolation=0);l=(im@np.array([.3,.59,.11]))/255.;return ramp(np.clip(l*1.1+.05*Y_/H,0,.99),hx('0a1a24 10303a 184a50 246664 38867c 5ca898 90ccb8 c8ecd8'),.9)
FBG=mk_fbg()
def face(t,dy=0,sc=1.,dim=0.,**k):
    im=FBG.copy();x=np.exp(-((X_-262)/22)**2);g=TILE<x*.7;im[g]=np.clip(im[g]*.5+np.array([255,214,130])*.6,0,255).astype(np.uint8);f=BUST.face(**k);o=cv2.dilate(BUST.m.astype(np.uint8),np.ones((3,3)))>0
    y=300+dy+2*br(t);put(im,f*0+np.array([14,8,14],np.uint8),o,150,y,sc);put(im,f,BUST.m,150,y,sc)
    if dim>0:im=(im*(1-dim*np.array([.58,.54,.34]))).astype(np.uint8)
    air(im,t);return im
def blink(t):return 0. if (t*.41)%1>.95 else 1.
def talkm(t):return .15+.75*abs(math.sin(t*11)*math.sin(t*4.3+1))
def lines(v,x,y,t,col=(255,250,226),n=5,sg=1,r0=16):
    k=int(t*9)%2
    for i in range(n):a=(-.9+1.8*i/(n-1));r=r0+4*k;cv2.line(v,(int(x+sg*math.cos(a)*r),int(y+math.sin(a)*r)),(int(x+sg*math.cos(a)*(r+9)),int(y+math.sin(a)*(r+9))),(18,16,24),4);cv2.line(v,(int(x+sg*math.cos(a)*r),int(y+math.sin(a)*r)),(int(x+sg*math.cos(a)*(r+9)),int(y+math.sin(a)*(r+9))),col,2)
def clock(v,x,y,r,ang,col=(224,60,70)):
    cv2.circle(v,(x+2,y+3),r+3,(6,6,10),-1);cv2.circle(v,(x,y),r+3,(18,16,24),-1);cv2.circle(v,(x,y),r+1,(170,184,196),-1);cv2.circle(v,(x,y),r-3,(246,241,226),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+math.sin(a)*(r-6)),int(y-math.cos(a)*(r-6))),(int(x+math.sin(a)*(r-10)),int(y-math.cos(a)*(r-10))),(60,52,66),2 if i%3==0 else 1)
    cv2.line(v,(x,y),(int(x+math.sin(ang/60)*r*.5),int(y-math.cos(ang/60)*r*.5)),(22,18,30),3);cv2.line(v,(x,y),(int(x+math.sin(ang)*r*.74),int(y-math.cos(ang)*r*.74)),col,2);cv2.circle(v,(x,y),3,col,-1)
def riseim(q):return CR[int(cl(q,0,.999)*len(CR))]['day']
FALLQ=[(0,.0)]
def hookim(t):
    im=closeup(riseim((t-.03)/.62) if t<.70 else CT[int(t*9)%6]['day'],t);return im
def frame(t):
    lb=True
    if t<c['why']:                           # he wakes with a gasp and sits up
        im=hookim(t);v,p=view(im,*keys(t,[(0,(122,300,1.30)),(.06,(122,300,1.30)),(.30,(150,206,1.11)),(.68,(150,212,1.11)),(c['talk'],(150,212,1.13)),(c['why'],(156,196,1.30))]));LB(v,t,.0,c['talk']-.05,'HE WOKE UP','',None,GRN);LB(v,t,c['talk'],c['why']-.05,"HE'S TALKING",'',None,GRN)
        if .30<t<.75:lines(v,*p(214,132),t,n=5)
        elif t>c['talk']+.1:lines(v,*p(224,150),t,n=4)
    elif t<c['start']:                       # his eyes close
        a=c['why'];k=ss(t,a+.15,a+1.05);im=face(t,int(26*k),open=(1.05-1.05*k,1.05-1.05*k),pup=(1.75-1.0*k,)*2,pale=.36*k,mouth=.35*(1-k)+.10,dim=.32*k,brow=.4*(1-k));v,p=view(im,*keys(t,[(a,(150,230,1.12)),(c['start']-.3,(150,218,1.42)),(c['start'],(150,120,2.1))]));LB(v,t,a+.02,c['start']-.1,'SO WHY DID HE','STOP BREATHING?')
        if t>a+1 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['opi']:                         # the switch
        a=c['start'];b=c['tells'];im=ghost(t);v,p=view(im,*keys(t,[(a,(STEM[0]+6,104,2.1)),(a+.7,(STEM[0]+4,130,2.0)),(b-.05,(STEM[0]+4,136,1.9)),(b+.7,(150,232,1.12)),(c['opi']-.18,(150,230,1.14)),(c['opi'],(STEM[0],STEM[1],2.6))]));LB(v,t,a+.08,b-.05,"THE BRAIN'S",'BREATHING SWITCH',p(*STEM),GOLD);LB(v,t,b,c['opi']-.12,'IT TELLS HIM','TO BREATHE',None,GOLD)
    elif t<c['forgets']:                     # opioid takes the seat
        a=c['opi'];s=c['sit1']+.05;q=ss(t,a-.1,s);x,y=lp(250,150,q)+18*math.sin(q*6)*(1-q),lp(-10,SEAT[1],q**1.3);on=t>=s;im=seat(t,(x,y,on,0 if on else 7),None,1-ss(t,s,s+.25),7);burst(im,*SEAT,t-s,(236,190,255));dx,dy=shake(t-s,5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,200,1.18)),(s-.05,(150,204,1.42)),(c['forgets'],(150,214,1.52))]),(dx,dy,0))]);LB(v,t,a+.08,c['forgets']-.05,'THE OPIOID','IS ON THE SWITCH' if False else 'SITS ON IT',p(150,SEAT[1]) if on else None,PUR)
    elif t<c['pin']:
        a=c['forgets'];im=ghost(t,1.);v,p=view(im,*keys(t,[(a,(150,200,1.42)),(c['pin'],(150,216,1.22))]));LB(v,t,a+.05,c['pin']-.05,'SO HE FORGETS','TO BREATHE',None,PUR)
    elif t<c['five']:                        # one lid lifted: pinpoint
        a=c['pin'];im=EYES.face(open=(1.12*ss(t,a-.1,a+.25),0),pup=(lp(2.9,1.0,ss(t,a+.15,a+.5)),1),pale=.45,light=(0,0)).copy();x,y=EYES.px(-36.5,820);dy=int(-10*ss(t,a-.1,a+.25))
        finger(im,x-4,y-4+dy)
        g=np.hypot(X_-x-10,Y_-y-28);k=(g<74)&(TILE<.30*(1-g/80));im[k]=np.clip(im[k].astype(int)+48,0,255).astype(np.uint8);ex,ey=EYES.px(-36.5,810)
        v,p=view(im,*keys(t,[(a,(150,270,1.12)),(a+.3,(150,ey-10,1.45)),(c['five'],(ex+6,ey-6,1.9))]));LB(v,t,a+.04,c['five']-.05,'PINPOINT PUPILS','',p(ex,ey+17))
    elif t<c['give']:
        a=c['five'];im=closeup(CL[int(round(br(t)*4))]['day'],t);im=(im*np.array([.80,.84,.96])).astype(np.uint8);v,p=view(im,*keys(t,[(a,(118,290,1.13)),(c['give'],(104,296,1.32))]));LB(v,t,a+.04,c['give']-.05,'FIVE BREATHS','A MINUTE',None,RED,360)
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['wants']:
        a=c['give'];im=push(t,ss(t,a+.28,c['wants']-.05));v,p=view(im,*keys(t,[(a,(176,240,1.11)),(c['wants'],(150,262,1.28))]));LB(v,t,a+.10,c['wants']-.05,'NALOXONE','THE ANTIDOTE',None,NAL)
    elif t<c['gasp']:                        # the fight for the seat
        a,b,k,o=c['wants'],c['strong'],c['kick'],c['kick']+.42;hx_,hy_=228,96
        if t<k:
            q=ss(t,a-.1,a+.6);w=ss(t,b,b+.3);j=7*w*math.sin(t*34);nxp=(lp(330,lp(hx_,206,w),q)+abs(j),lp(20,lp(hy_,122,w),q)+j*.4,0,0);opp=(150+(-j*.7 if w>0 else 1.5*math.sin(t*5)),SEAT[1],1,0);im=seat(t,opp,nxp,0,9)
        elif t<o:q=((t-k)/(o-k))**2;im=seat(t,(150,SEAT[1],1,0),(lp(212,176,q)+14*math.sin(q*3),lp(122,148,q),0,0),0,9)
        else:
            q=t-o;opp=(150-330*q,SEAT[1]-260*q+80*q*q,0,16) if q<.8 else None;im=seat(t,opp,(150,lp(SEAT[1]-26,SEAT[1],ss(q,0,.10)),1,0),ss(q,.1,.4),9);burst(im,*SEAT,q,(190,255,200),18,96)
        dx,dy=shake(t-o,9);v,p=view(im,*[i+j_ for i,j_ in zip(keys(t,[(a,(164,190,1.20)),(b,(170,190,1.36)),(k,(164,192,1.44)),(o,(156,196,1.5)),(o+.4,(150,200,1.26)),(c['gasp'],(150,204,1.24))]),(dx,dy,0))])
        if 0<=t-o<.05:v[:]=255-(255-v)//4
        LB(v,t,a+.05,b-.05,'IT WANTS','THE SAME SEAT',p(150,SEAT[1]),NAL);LB(v,t,b,k-.05,"AND IT'S",'STRONGER',None,NAL);LB(v,t,k,c['gasp']-.05,'IT KICKS','THE OPIOID OFF',None,NAL)
    elif t<c['angry']:
        a=c['gasp'];s=c['sits'];q=.36*ss(t,a+.05,a+.30)+.0 if t<s-.05 else lp(.36,1,cl((t-s+.05)/.42));im=closeup(riseim(q) if q<.999 else CT[3]['day'],t);v,p=view(im,*keys(t,[(a,(110,300,1.45)),(a+.26,(140,214,1.15)),(s-.05,(140,210,1.15)),(s+.45,(150,212,1.12)),(c['angry'],(152,206,1.18))]));LB(v,t,a+.02,s-.05,'HE GASPS','',None,GRN);LB(v,t,s,c['angry']-.05,'HE SITS UP','',None,GRN)
    elif t<c['relax']:
        a=c['angry'];m_=.25+.75*abs(math.sin((t-a)*13));im=face(t,int(4*math.sin(t*17)),open=(.82,.82),pup=(1.8,1.8),mouth=m_,pain=1.,brow=-1.1);k=(im[...,0]>im[...,2].astype(int)+25)&(TILE<.9);im[k]=np.clip(im[k]*np.array([1.05,.86,.84]),0,255).astype(np.uint8);dx,dy=1.8*math.sin(t*47),1.5*math.sin(t*39);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,226,1.14)),(c['relax'],(150,212,1.42))]),(dx,dy,0))])
        for sg in(-1,1):lines(v,135+sg*78,262,t,(255,110,84),4,sg,22)
        LB(v,t,a+.03,c['relax']-.05,"HE'S ANGRY",'WITH YOU')
    elif t<c['look']:                        # everyone relaxes
        a=c['relax'];h=c['home'];q=cl((t-a-.05)/1.5);im=bay(t,WS[int(t*6)%6],NW[int(q*9.99)] if q<1 else None,1.,0.,1-ss(q,.72,.98));v,p=view(im,*keys(t,[(a,(166,222,1.12)),(a+.7,(166,222,1.12)),(h+.3,(168,250,1.12)),(c['look'],(168,252,1.17))]));LB(v,t,a+.05,h-.05,'EVERYONE','RELAXES',None,GRN)
        if t>h:z=card(v,t-h,'HE LOOKS FINE?','SEND HIM HOME',352);cross(v,t-h-.62,*z)
    elif t<c['eyes']:                        # look at the seat
        a,s,o,n_,w,l,g,b,d=[c[i] for i in('look','stay','opio','never','still','lets','go','back','down')];on=t<g+.05;lo=ss(t,s,s+.9);j=lo*2.6*math.sin(t*19)*(t<g+.05);nn=int(lp(5,26,ss(t,o-.2,n_+.3)));gr=int(3*ss(t,s-.05,s))if t<o else 0
        nxp=(150+j,SEAT[1]-2*lo*abs(math.sin(t*9)),1,0) if on else None;opp=None
        if not on:q=t-g-.05;nxp=(150+70*q+12*math.sin(q*5),SEAT[1]-150*q-60*q*q,0,8) if q<1.4 else None
        if t>l:                              # one opioid waits above, then sits
            q=ss(t,b+.1,d);opp=(lp(96,150,q)+5*math.sin(t*3)*(1-q),lp(104,SEAT[1],q**1.2),q>=1,0 if q>0.05 else 0)
        sg=1-ss(t,d,d+.2);im=seat(t,opp,nxp,sg,nn,gr);burst(im,*SEAT,t-d,(236,190,255));dx,dy=shake(t-d,5)
        v,p=view(im,*[i+j_ for i,j_ in zip(keys(t,[(a,(150,194,1.9)),(s,(150,200,1.62)),(o-.1,(150,198,1.55)),(n_+.1,(150,232,1.11)),(l-.1,(150,230,1.11)),(g,(150,196,1.36)),(d,(150,204,1.46)),(c['eyes'],(150,206,1.5))]),(dx,dy,0))])
        LB(v,t,a+.05,s-.05,'LOOK AT','THE SEAT',p(150,SEAT[1]),NAL);LB(v,t,s,o-.05,'NALOXONE',"DOESN'T STAY LONG",None,NAL);LB(v,t,o,w-.05,'THE OPIOID?','IT NEVER LEFT',None,PUR);LB(v,t,w,l-.05,'STILL FLOATING','WAITING',None,PUR);LB(v,t,l,b-.05,'NALOXONE','LETS GO',None,NAL);LB(v,t,b,c['eyes']-.05,'THE OPIOID','SITS BACK DOWN',None,PUR)
    elif t<c['slows']:
        a=c['eyes'];k=ss(t,a+.05,a+.95);im=face(t,int(30*k),open=(.95-.95*k,)*2,pup=(1.7-1.0*k,)*2,pale=.32*k,mouth=.08,dim=.36*k);v,p=view(im,*keys(t,[(a,(150,226,1.3)),(c['slows'],(150,206,1.72))]));LB(v,t,a+.03,c['slows']-.05,'HIS EYES CLOSE','')
    elif t<c['nobody']:
        a=c['slows'];im=ghost(t,1.);v,p=view(im,*keys(t,[(a,(150,250,1.5)),(c['nobody'],(150,232,1.14))]));LB(v,t,a+.03,c['nobody']-.05,'HIS BREATHING','SLOWS')
    elif t<c['wakes']:                       # empty chair
        a=c['nobody'];n=c['nob'];q=cl((t-a)/.75);d=WSL[int(q*9.99)] if q<1 else WL[int(br(t)*4)];im=bay(t,d,None,1.,.55+.35*ss(t,a,n));v,p=view(im,*keys(t,[(a,(166,250,1.12)),(n-.1,(170,256,1.12)),(n+.5,(174,262,1.18)),(c['wakes'],(176,264,1.25))]));LB(v,t,n,c['wakes']-.05,'NOBODY','IS WATCHING',p(CH_[0],CH_[1]),RED)
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['count']:                       # same room, somebody in the chair, door shut
        a=c['wakes'];k=c['keep'];op=1-ss(t,k-.02,k+.30);im=bay(t,WS[int(t*5)%6],NS[(int(t*1.3)%2)*2+int(t*2.2)%2],op);dx,dy=shake(t-k-.30,3);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(196,262,1.5)),(c['job'],(176,256,1.14)),(k-.05,(172,256,1.13)),(k+.3,(190,230,1.34)),(c['count'],(192,230,1.36))]),(dx,dy,0))]);LB(v,t,a+.05,c['job']-.05,'WHEN HE','WAKES UP',None,GRN);LB(v,t,c['job'],k-.05,'THE JOB',"ISN'T OVER");LB(v,t,k,c['count']-.05,'KEEP HIM','',None,GRN)
    elif t<c['again']:                       # count
        a=c['count'];s=c['slow'];im=ghost(t,ss(t,s+.1,s+.5));v,p=view(im,*keys(t,[(a,(150,262,1.4)),(s,(150,256,1.26)),(c['again'],(150,240,1.2))]));clock(v,216,118,32,2*math.pi*(t-a)*.55);LB(v,t,a+.03,s-.05,'COUNT','HIS BREATHS',None,GRN);LB(v,t,s,c['again']-.05,'IF THEY','SLOW DOWN')
        for i in range(int(ph(t)-ph(a)+.6)):x=26+i*13;v[96:128,x:x+8]=(18,16,24);v[98:126,x+2:x+6]=(70,240,170)
    elif t<c['end']:
        a=c['again'];im=push(t,ss(t,a+.05,c['end']-.1),1);v,p=view(im,*keys(t,[(a,(168,250,1.16)),(c['end'],(150,262,1.28))]));LB(v,t,a+.02,c['end']-.05,'GIVE IT','AGAIN',None,NAL)
    elif t<c['wait']:
        a,b=c['end'],c['thats'];o=ss(t,a-.05,a+.3)*blink(t);im=face(t,open=(1.05*o,)*2,pup=(1.6,1.6),mouth=talkm(t) if t>b else .1,smile=.3);v,p=view(im,*keys(t,[(a,(150,214,1.36)),(b,(150,226,1.16)),(c['wait']-.15,(150,226,1.14)),(c['wait'],(150,150,1.9))]))
        R=int(54*ss(t,b,b+.22)+260*ss(t,c['wait']-.18,c['wait']))
        if R>4:
            s_,_=view(seat(t,None,(150,SEAT[1],1,0),1.,4),150,196,1.12);x,y=int(lp(216,135,ss(t,c['wait']-.18,c['wait']))),int(lp(306,240,ss(t,c['wait']-.18,c['wait'])));s2=cv2.resize(s_,None,fx=.62+.38*ss(t,c['wait']-.18,c['wait']),fy=.62+.38*ss(t,c['wait']-.18,c['wait']),interpolation=0);yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);g=d<R;f=s2.shape[1]/VW;sx=np.clip((xx-x+s2.shape[1]//2),0,s2.shape[1]-1);sy=np.clip(yy-y+int(s2.shape[0]*.40),0,s2.shape[0]-1);v[(d<R+5)&~g]=(18,16,24);v[(d<R+4)&~g]=(196,210,220);v[(d<R+1)&~g]=(18,16,24);v[g]=s2[sy,sx][g]
        LB(v,t,a+.03,b-.05,'HE WOKE UP','',None,GRN);LB(v,t,b,c['wait']-.05,"THAT'S THE",'NALOXONE TALKING',None,NAL)
    else:                                    # the seat again: empty, and one bead above it
        a=c['wait'];q=t-a-.15;nxp=(150,SEAT[1],1,0) if q<0 else (150+64*q+12*math.sin(q*5),SEAT[1]-140*q-80*q*q,0,8) if q<1.2 else None;y=lp(40,122,ss(t,a+.1,a+1.0))+4*math.sin(t*4);im=seat(t,(150-40*(1-ss(t,a+.1,a+1.)),y,0,0),nxp,1.,12);v,p=view(im,*keys(t,[(a,(150,204,1.12)),(DUR-.2,(150,190,1.42)),(DUR,(150,190,1.5))]));LB(v,t,a+.05,DUR-.30,'WAIT UNTIL',"IT'S HIM",None,NAL)
        if t>DUR-.26:w=(t-DUR+.26)/.26;v2=view(hookim(0),122,300,1.30)[0];v=mosaic(v if w<.45 else v2,1-abs(2*w-1))
    hud(v,t if t<DUR-.13 else 0.)
    return cuts(v,t,C,['why','start','opi','forgets','pin','five','give','wants','gasp','angry','relax','look','eyes','slows','nobody','wakes','count','again','end'])
if __name__=='__main__':main('naloxone',frame,DUR,sys.argv)
