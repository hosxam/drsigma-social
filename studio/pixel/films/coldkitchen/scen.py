"""pictures of the cold kitchen film"""
import sys;sys.path[:0]=['/home/claude/px']
from kit import *
import kit,importlib.util
V_='/home/claude/px/vid/';pk=lambda f:pickle.load(open(V_+f+'.pkl','rb'))
def mod(n,p):s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
fp=mod('fps',V_+'falsefire/facep.py')
KIT=pk('coldkitchen/a/kit');FALL,FLO,STA,DOC,GL,ORG=[pk('coldkitchen/a/'+k) for k in('fall','floor','stand','doc','glass','org')];ADC=pk('fasthair/a/adr');MI=pk('samekey/a/misc');TABS=pk('samekey/a/free');TBL=[a.copy() for a in TABS['tab']];TBS=TABS['tabs'];del TABS
PALM=pk('onefilter/a/hand')['palm'];_pr=pk('onefilter/a/prop');BOX=_pr['box'];TUBE=_pr['tube'];HAND=pk('psacalendar/a/hand')['open'];HD=pk('quietmanager/a/head');SYR=pk('saltbrake/a/syr');BAG=pk('saltbrake/a/bag');BUST=pk('halfbelt/a/face')['bust']
X,Y=X_.astype(float),Y_.astype(float);BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];INK=(24,12,30);GO=(250,196,72);IC=(150,206,240);RE=(240,84,84);GN=(96,212,150);TE=(80,200,196)
WINE=hx('16030a 2a0614 420c20 5c142e 781e3c 942c4c ac4060 c25c76 d67e90 e8a8b0 f8d6d6');DRS=hx('04121e 082236 0e3650 164e6c 22688a 3484a4 50a0bc 7abcd0 a8d6e0 d2ebee f6fcfc')
lum=lambda a:(a.astype(float)@np.array([.3,.59,.11]))/255.
def recol(a,k,pal,g=1.,o=0.):b=np.tile(B8,(a.shape[0]//8+1,a.shape[1]//8+1))[:a.shape[0],:a.shape[1]];q=pal[np.clip(np.floor(np.clip(lum(a)*g+o,0,.999)*len(pal)+b*.7),0,len(pal)-1).astype(int)];a[k]=q[k].astype(np.uint8)
def shad(im,m,dx=7,dy=9,k=.55):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*k).astype(np.uint8)
def spr(im,a,x,y,sc=1.,rot=0.,al=None):return put(im,a[...,:3],a[...,3]>0,x,y,sc,rot,al)
def place(im,a,m,tip,to,ang,sc,mir=False):
    """tip pixel of the sprite lands on a point; ang = degrees the sprite turns clockwise"""
    c,s=math.cos(math.radians(ang))*sc,math.sin(math.radians(ang))*sc;A=np.float32([[c,-s,to[0]-c*tip[0]+s*tip[1]],[s,c,to[1]-s*tip[0]-c*tip[1]]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=aa[mm];return mm
def glow(im,x,y,r,col,k=.6):
    d=np.hypot(X-x,Y-y)/r;m=(d<1)&(BB<k*(1-d)*1.6);im[m]=np.clip(im[m]*.6+np.array(col)*.5,0,255).astype(np.uint8)
def bead(im,x,y,r=4):x,y=int(x),int(y);cv2.circle(im,(x,y),r+1,(70,34,6),-1);cv2.circle(im,(x,y),r,(224,146,30),-1);cv2.circle(im,(x-1,y-1),max(1,r-2),(255,206,90),-1);cv2.circle(im,(x-r//3-1,y-r//3-1),1,(255,250,220),-1)
# ------------------------------------------------ kitchen
FN=np.clip(.5+.22*noise(H,W,16,3)+.13*noise(H,W,5,8)+.06*noise(H,W,2,5),0,1);ICE=hx('16285c 284a92 4678c0 70a4e0 a4d0f4 d2ecfc f2fbff ffffff');GOLD=hx('5a2a04 8c4c08 bc7814 e2a22a f6c650 fee08a fff4c8')
P_={k:np.array(r['names']+[''])[r['p']] for k,r in KIT.items()};KM={k:{n:P_[k]==n for n in('ves','soup','win','jar','bulb','grate','pot')} for k in KIT}
def flames(im,k,h,t):
    if h<=.02:return
    pt=KIT[k]['pt'];pm=KIT[k]['ppm']/470.
    for (a,b),n in((((pt['pl']),(pt['pr'])),11),(((pt['b2'][0]-34*pm,pt['b2'][1]),(pt['b2'][0]+34*pm,pt['b2'][1])),6)):
        for i in range(n):
            u=(i+.5)/n;x=lp(a[0]+20*pm,b[0]-20*pm,u);y=lp(a[1],b[1],u)+10*pm+6*pm*math.sin(u*math.pi);g=(.72+.28*math.sin(t*13+i*2.4)+.14*math.sin(t*23+i*5))*h;hh=36*pm*g;w=max(1.5,8*pm*min(1,.4+h))
            for f,c in((1.,(40,86,220)),(.74,(80,170,250)),(.46,(255,176,60)),(.24,(255,240,190))):
                q=np.array([[x-w*f,y],[x+w*f,y],[x+w*.35*f+2*pm*math.sin(t*9+i),y-hh*f*.6],[x+2.4*pm*math.sin(t*11+i*3),y-hh*f]]).round().astype(np.int32);cv2.fillPoly(im,[q],c)
def kitchen(k,t,lamp=1.,fire=1.,cold=0.,jars=1.,flow=None):
    """one room, three light layers, frost, flame, jars"""
    r=KIT[k];M=KM[k];fk=fire*(.95+.05*math.sin(t*7)+.03*math.sin(t*17));a=r['n'].astype(np.float32)*(1-.10*cold)+r['l']*(lamp*.9)+r['f']*fk
    if cold>0:
        th=FN-.16*np.clip(r['ny'],0,1)+.10*np.clip((Y-150)/400,0,1)*0;f=(th<cold*.62)&~M['ves'];v=np.clip(r['v'].astype(float)*.95+.10+.10*FN,0,.999);ic=ICE[np.clip(np.floor(v*len(ICE)+B8_*.7),0,len(ICE)-1).astype(int)];a[f]=a[f]*.30+ic[f]*(.64+.12*lamp);e=f&(th>cold*.62-.018);a[e]=np.array([214,236,250])
    im=np.clip(a,0,255).astype(np.uint8)
    q=M['bulb'];im[q]=(70,76,110) if lamp<.15 else (255,244,200)
    q=M['soup'];sv=np.clip(r['v'].astype(float)*.9+.35*fire+.05*np.sin(X*.5+t*6),0,.99);im[q]=ramp(sv,GOLD,.8)[q] if fire>.05 else (np.array([44,40,66])).astype(np.uint8)
    q=M['win'];g=np.clip(fk*(.5+.3*np.sin(X*.11+t*5)*np.sin(Y*.14-t*7)),0,1)[...,None];im[q]=np.clip(im*(1-g*.75)+np.array([255,140,40])*g,0,255).astype(np.uint8)[q]
    j=M['jar']
    if j.any():
        for yb,yt in JY[k]:
            top=lp(yb,yt,jars);q=j&(Y>top)&(Y<yb+3);im[q]=ramp(np.clip(r['v'].astype(float)*.95+.08*lamp,0,.99),GOLD,.8)[q] if jars>.02 else im[q]
            if .02<jars:s=j&(np.abs(Y-top)<1);im[s]=(255,244,196)
            e=j&(Y<=top)&(Y>yt-8);im[e]=(im[e]*np.array([.52,.60,.74])).astype(np.uint8)
    ves=M['ves']
    if ves.any():
        b=VESB[k].copy();ys,xs=np.nonzero(ves);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();s=(x1-x0)/90.
        for i in range(12):g=np.random.default_rng(i);yy=y0-20+((g.random()*(y1-y0+40)+t*46*s*g.uniform(.8,1.3))%(y1-y0+40));spr(b,MI['rbc'][int(i+t*4)%8],x0+g.random()*(x1-x0),yy,.62*s*g.uniform(.8,1.1))
        for i in range(int(14*(flow or 0))):g=np.random.default_rng(90+i);bead(b,x0+6+g.random()*(x1-x0-12),y0-10+((g.random()*(y1-y0+20)+t*60*s)%(y1-y0+20)),max(2,int(4*s)))
        im[ves]=b[ves]
    flames(im,k,fire,t);return im
B8_=np.tile(B8,(H//8+1,W//8+1))[:H,:W];JY={}
for k in KIT:
    j=KM[k]['jar'];L=[]
    if j.any():
        ys=np.flatnonzero(j.any(1));g=np.split(ys,np.flatnonzero(np.diff(ys)>4)+1);L=[(int(q[-1]),int(lp(q[0],q[-1],.22))) for q in g if len(q)>8]
    JY[k]=L
VESB={k:ramp(np.clip(.42+.10*noise(H,W,7,3)+.0006*(260-Y),0,.99),hx('2a0612 520c1e 841a2c b02c3a d24c4c'),.8).astype(np.uint8) for k in KIT}
def steam(im,k,t,g=1.):
    x0,y0=KIT[k]['pt']['pot'];s=KIT[k]['ppm']/470.
    for i in range(9):
        u=(t*.42+i/9.)%1;x=x0+(26*math.sin(i*2.1+u*4)+10*math.sin(t*1.7+i))*s;y=y0-10*s-150*u*s;r=(9+26*u)*s;m=(np.hypot(X-x,(Y-y)*1.1)<r)&(BB<.42*g*(1-u)*min(1,u*6));im[m]=np.clip(im[m]*.6+np.array([255,236,196])*.42,0,255).astype(np.uint8)
def beads(im,k,t,t0,n,rate=5.,end=None):
    """cortisol leaves the pot and goes out through the hatch"""
    a=np.array(KIT[k]['pt']['pot']);b=np.array(KIT[k]['pt']['hatch']);s=KIT[k]['ppm']/190.
    for i in range(n):
        s0=t0+i/rate;u=(t-s0)/.95
        if 0<u<1 and (end is None or s0<end):x=lp(a[0],b[0],u);y=lp(a[1]-8*s,b[1],u)-86*s*math.sin(u*math.pi)*(1-.35*u);bead(im,x,y+3*math.sin(i*3),int(4*s))
def slip(im,x,y,sc=1.,rot=0.,al=None):return put(im,SLIP[0],SLIP[1],x,y,sc,rot,al)
def _slip():
    a=np.zeros((74,58,3),np.uint8);a[:]=(250,242,220);a[:14]=(206,52,70);txt(a,(29,7),'ORDER',SK,(255,250,240),'mm')
    for i in range(4):a[24+i*10:26+i*10,8:50-(i%2)*10]=(132,112,120)
    a[62:70,38:50]=(240,176,50);m=np.ones((74,58),bool);m[-3:,::6]=False;m[-3:,1::6]=False;cv2.rectangle(a,(0,0),(57,73),INK,2);return a,m
SLIP=_slip()
# ------------------------------------------------ tablet boxes
def _box(i):
    a=BOX[i]['im'].copy();m=BOX[i]['m'];g=(a[...,1].astype(int)-a[...,0])>40;recol(a,g&m,hx('3a1204 6a2408 a04010 d06420 f08a3a fcb068 fed8a8 fff4e0'),1.1);f=BOX[i]['front'];s=np.float32([[0,0],[172,0],[0,92]]);A=cv2.getAffineTransform(s,np.float32([f[0],f[1],f[2]]));t=np.zeros((92,172,3),np.uint8)+255;txt(t,(86,34),'STEROID',VT(48),(150,52,16),'mm');txt(t,(86,62),'TABLETS',VT(32),(60,40,70),'mm');w=cv2.warpAffine(t,A,(300,220),flags=0,borderValue=(255,255,255));k=(w.min(-1)<200)&m;a[k]=w[k];return a,m
BXS=[_box(0),_box(1)]
def box(im,x,y,sc=.5,rot=0.,i=0,al=None):return put(im,BXS[i][0],BXS[i][1],x,y,sc,rot,al)
STK=[(.36,212,440,0),(.36,262,444,1),(.34,232,398,1),(.34,276,402,0),(.33,206,360,1),(.33,254,358,0),(.32,228,318,0),(.32,272,316,1)]
def boxes(im,t,ts,gone=None):
    """deliveries thump down in front of the hatch; gone = times they disappear"""
    for i,(s,x,y,b) in enumerate(STK):
        q=(t-ts-i*.19)/.17
        if q<=0:continue
        if gone is not None and t>gone+(7-i)*.10:
            u=(t-gone-(7-i)*.10)/.22
            if u<1:box(im,x+110*u*u,y-10*u,s,8*u,b)
            continue
        y_=lp(y-240,y,min(1,q)**2)+(3*math.exp(-(q-1)*2)*math.cos((q-1)*7)-3*math.exp(-(q-1)*2) if q>1 else 0);box(im,x,y_,s,0,b)
# ------------------------------------------------ bin
def _tile(pal,sz=34,s=3):
    u,w=X%sz-sz/2,Y%sz-sz/2;z=.56+.06*noise(H,W,3,s)-.10*(u+w)/sz+.10*np.random.default_rng(s).random((40,40))[(Y//sz).astype(int),(X//sz).astype(int)]-.0006*(Y-200);z=np.where((np.abs(u)>sz/2-1.6)|(np.abs(w)>sz/2-1.6),.12,z);z=np.where((np.abs(u+sz*.25)<4)&(np.abs(w+sz*.28)<1.2),z+.2,z);return ramp(np.clip(z,0,.99),hx(pal),.7).astype(np.uint8)
TIL=_tile('0e2c34 1c4a50 2e6a6c 488a88 6aaaa2 92c6ba bcded0 e2f2e8');_f=Y>404;TIL[_f]=_tile('4a4458 6e6a7e 9490a0 b6b2bc d4d0d4 ece8e6',46,7)[_f];TIL[400:404]=(20,40,50)
BIN=MI['bin'];_bi=(lum(BIN[...,:3])<.12)&(np.mgrid[0:210,0:170][0]<48)&(BIN[...,3]>0);BIF=BIN.copy();BIF[_bi]=0
HM=HAND['im'][::-1].copy();HMm=HAND['m'][::-1];_s=HMm&(HM.max(-1).astype(int)-HM.min(-1)<60)&(np.mgrid[0:460,0:260][0]<190);recol(HM,_s,DRS,1.05);recol(HM,HMm&~_s,hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc'),1.1,.05)
def binscene(t,mode='drop',t0=0.):
    im=TIL.copy();cv2.ellipse(im,(164,470),(112,16),0,0,360,(70,64,86),-1);q=t-t0;spr(im,BIN,150,372,1.18)
    if mode=='drop':
        u=cl((q-.05)/.27);y=lp(206,316,u*u);r=lp(-6,-58,u);hy=lp(84,40,ss(q,.05,.5));b=4*math.exp(-(q-.32)*9)*math.sin((q-.32)*38) if q>.32 else 0;y+=b
        sp_=ss(q,.45,1.0);put(im,HM,HMm,164,hy-70*sp_,.80,lp(6,-4,sp_))if q<1.05 else None;box(im,150,y,.52,r);spr(im,BIF,150+(b*.4),372,1.18)
    elif mode=='in':box(im,150,316,.52,-58);spr(im,BIF,150,372,1.18)
    else:
        b=2.2*math.sin(q*3.1);put(im,HM,HMm,164,84+b,.80,6);box(im,150,206+b,.52,-6+1.2*math.sin(q*2.3))
    return im
# ------------------------------------------------ her face, fifties
_b=BUST['im'].copy();_i=_b.astype(int);_fc=BUST['face'];_gr=BUST['m']&~_fc&(_i[...,1]>_i[...,0])&(_i[...,1]>=_i[...,2]-4);_pu=BUST['m']&~_fc&~_gr&(_i[...,2]>_i[...,0]);recol(_b,_gr,WINE,1.25,.02);recol(_b,_pu,DRS,1.15);HER={};PF=BUST['P'].astype(float)
def her(eye=1.,w=0.,g=(0,0),fl=0.,sm=0.):
    k=(eye,round(w,1),g,round(fl,1),round(sm,1))
    if k not in HER:
        a=np.clip(fp.paint(_b,PF,_fc,eye,w,g,smile=sm,flush=fl,pale=.12),0,255).astype(np.uint8);x_,y_=PF[...,0],PF[...,1];sk=_fc&(PF[...,2]>-.045)
        def ln(q,f):q=q&sk;a[q]=(a[q]*f).astype(np.uint8)
        for j,yy in enumerate((.7950,.8030)):ln((np.abs(y_-yy+.9*(x_+.004)**2)<.0006)&(np.abs(x_+.004)<.026-.004*j),.84)
        for s in(-1,1):q=(x_+.0075)*s;yy=np.clip((.7225-y_)/.030,0,1);ln((np.abs(q-(.0190+.0135*yy**.8))<.0009)&(y_<.7225)&(y_>.6985),.80)
        HER[k]=a
    return HER[k]
BGF=bgd('2a1430 4a2244 743852 a4585c d48a6c',5,(70,120,170));BGT=bgd('04181e 0a2e36 124a52 1e6a70 389494',4,(110,190,150));BGN=bgd('080a1e 101836 1a2852 283c74 3c569a',7,(150,230,150));BGP=bgd('2a1206 562a10 8c4a1c c0762e e8a85a',6,(110,180,150))
def face(t,sick=1.,fl=0.,bg=None):
    im=(BGF if bg is None else bg).copy();e=.08 if (t*.42)%1>.94 else lp(1.,.62,sick);b=int(round(1.5*math.sin(t*2.2)));a=her(round(e,1),.9*sick,(0,-.1),fl);m=np.roll(BUST['m'],b+20,0);shad(im,m,9,10,.6);im[m]=np.roll(a,b+20,0)[m]
    if fl>0:
        for i in range(9):g=np.random.default_rng(i);u=(t*.35+g.random())%1;x,y=(108+84*g.random(),lp(150,205,u))
        for i in range(8):
            u=(t*.5+i/8.)%1;x=60+26*i+8*math.sin(t*3+i);y=130-90*u;m=(np.hypot(X-x,(Y-y)*.6)<7+5*u)&(BB<.40*(1-u));im[m]=np.clip(im[m]*.6+np.array([255,120,70])*.45,0,255).astype(np.uint8)
    return im
def thermo(v,x,y,q,t):
    """glass thermometer, no numbers"""
    x,y=int(x),int(y);cv2.rectangle(v,(x-13,y-96),(x+13,y+74),INK,-1);cv2.circle(v,(x,y-96),13,INK,-1);cv2.circle(v,(x,y+88),23,INK,-1);cv2.rectangle(v,(x-10,y-96),(x+10,y+74),(222,234,240),-1);cv2.circle(v,(x,y-96),10,(222,234,240),-1);cv2.circle(v,(x,y+88),20,(210,40,56),-1);h=int(150*q);cv2.rectangle(v,(x-4,y-86),(x+4,y+74),(150,166,184),-1);cv2.rectangle(v,(x-4,y+70-h),(x+4,y+80),(226,44,58),-1);cv2.rectangle(v,(x-4,y+70-h),(x-3,y+78),(255,140,140),-1)
    for i in range(9):cv2.line(v,(x+5,y-80+i*17),(x+(10 if i%2 else 13),y-80+i*17),(60,60,84),1)
    cv2.circle(v,(x-7,y+81),4,(255,170,170),-1);v[y-94:y+66,x-9:x-7]=(255,255,255)
# ------------------------------------------------ body as glass, kidneys, caps, brain; the order runs down
def _body():
    im=BGN.copy();m=GL['m'];r=GL['rim'][...,None];a=im.astype(float);v=GL['v'][...,None];a[m]=(a*.62+np.array([26,86,120])*(.35+.75*v))[m]
    for k in('org','ad','brain'):q=ORG[k];z=q['m'];a[z]=q['im'][z]
    fd=ORG['org']['m']&(Y<300);k=fd&(BB>np.clip((Y-205)/85,0,1));a[k]=(BGN*.62+np.array([26,86,120])*.6)[k];a=a*(1-.55*r)+np.array([150,226,240])*.55*r;return np.clip(a,0,255).astype(np.uint8)
BOD=_body();AL,AR,PT_=ORG['pt'];ROUTE=[np.array(bez([PT_,(151,190),(150,290),(150,q[1]-34),(q[0]*.7+45,q[1]-24),(q[0],q[1]-6)],60)) for q in(AL,AR)]
def body(t,hot=0.,go=None,dim=0.):
    im=BOD.copy()
    if hot>0:
        for q in(AL,AR):glow(im,q[0],q[1],20+3*math.sin(t*6),(255,196,70),.55*hot);z=ORG['ad']['m'];im[z]=ORG['ad']['im'][z]
    if go is not None:
        for R in ROUTE:
            for i in range(0,60,3):x,y=R[i];cv2.circle(im,(int(x),int(y)),1,(250,214,120),-1)
        for i in range(3):
            u=(t-go-i*.26)/.75
            if 0<u<1:
                for R in ROUTE:x,y=R[int(u*59)];slip(im,x,y,.34,8*math.sin(u*9))
    return im
# ------------------------------------------------ the gland close
def _cap():
    im=BGN.copy();m=np.roll(ADC['base']['m'],60,0);m[:60,:12]=True;q=np.roll(ADC['base']['im'],60,0);q[:60]=ADC['base']['im'][20:80];q[:60][~ADC['base']['m'][:60]]=0;m[:60]=ADC['base']['m'][20:80]&(X[:60]<60);shad(im,m,9,9,.5);im[m]=q[m];return im
CAP=_cap();ADM=ADC['adm'];CT=ADC['ct']
def cap(t):
    im=CAP.copy();c=(CT[0],CT[1]+60);glow(im,c[0],c[1]-4,58+4*math.sin(t*5),(255,190,70),.34);z=np.roll(ADM,60,0);im[z]=np.roll(ADC['base']['im'],60,0)[z];return im,c
# ------------------------------------------------ head in profile, brain cut in the middle, pituitary
def _head():
    im=ramp(np.clip(.30+.10*noise(H,W,24,71)+.2*np.exp(-((X-150)**2+(Y-200)**2)/22000),0,.99),hx('0a0814 140e24 201638 32224e'),.9).astype(np.uint8);g=HD['g'];a=np.roll(g['im'],-17,1).copy();m=np.roll(g['m'],-17,1);m[:,-17:]=False;i=a.astype(int);y=m&(i[...,0]>i[...,2]*1.9)&(i[...,1]>i[...,2]*1.35)&~np.roll(g['face'],-17,1);gr=m&(i[...,1]>i[...,0]+6);recol(a,y,WINE,1.1);recol(a,gr,DRS,1.1);im[m]=(a[m]*.55+np.array([16,20,44])*.5).astype(np.uint8);b=HD['b'];z=np.roll(np.roll(b['m'],-17,1),-12,0);s=cv2.dilate(z.astype(np.uint8),np.ones((9,9)))>0;im[s]=(im[s]*.35).astype(np.uint8);im[z]=np.roll(np.roll(b['im'],-17,1),-12,0)[z];return im,z
HEAD,HBM=_head();PX,PY=HD['pt'][0]-14,HD['pt'][1]-9
def head(t,work=1.,plenty=0.,out=None,quiet=0.):
    im=HEAD.copy()
    if quiet>0:im[HBM]=np.clip(im[HBM]*(1-.42*quiet)+np.array([20,30,70])*.34*quiet,0,255).astype(np.uint8)
    glow(im,PX,PY,32,(255,206,90),.55*work*(.7+.3*math.sin(t*8)));cv2.line(im,(int(PX)-1,int(PY)-10),(int(PX)-1,int(PY)-4),(210,160,104),3);pal=hx('8a2a3a b4464a d0685e f2ae94 ffe6d6') if work>.3 else hx('2a2440 423a5e 5c5480 7c78a4 a8a8cc');M.blob(im,int(PX),int(PY),8,6,pal,(46,8,20))
    for i in range(int(46*plenty)):
        g=np.random.default_rng(i);u=(g.random()+t*.16*g.uniform(.7,1.3))%1;yy=lp(530,150,u)+14*math.sin(i*2+t*2);xx=lp(96,146,u)+g.uniform(-24,24)+(g.uniform(-60,90)*max(0,1-abs(yy-210)/120))*(1 if u>.5 else 0);bead(im,xx,yy,3+i%2)
    if out is not None:
        for i in range(4):
            u=(t-out-i*.30)/1.05
            if 0<u<1:x=PX+4+10*math.sin(u*5+i);slip(im,x-14*u,lp(PY+14,505,u**1.25),lp(.30,.95,min(1,u*1.6)),9*math.sin(u*7+i))
    return im
