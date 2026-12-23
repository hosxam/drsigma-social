import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/missinglink')
from mlv import *
C,DUR=cues('missinglink',dict(fall=('he didnt',0,-.04),why=('so why',0,-.04),knee=('knee filling',0,-.02),fil=('filling up',0,.02),small=('small vessels',0,-.10),leak=('leak with',0,-.02),use=('with everyday',0,-.02),norm=('normally you',0,-.10),fix=('you fix',0,0),first=('first platelets',0,-.08),rush=('platelets rush',0,0),plug=('plug the',0,-.02),works=('that part',0,-.05),but=('but a',0,-.05),loose=('is loose',0,0),needs=('it needs',0,-.05),net=('net to',0,-.02),so=('so the',0,-.10),pas=('pass a',0,-.02),hand=('hand to',0,-.05),like=('like a',0,-.05),end=('and at',0,-.05),tied=('net is',0,-.05),him=('in him',1,-.10),one=('one person',0,-.05),miss=('is missing',0,0),fac=('factor 8',0,-.05),sig=('the signal',0,-.05),stops=('stops',0,-.02),nonet=('no net',0,-.06),wash=('and the',0,-.04),washes=('washes away',0,-.02),haem=('thats hemophilia',0,-.10),fills=('the joint',0,-.05),now=('now someone',0,.16),ibu=('ibuprofen',0,-.04),weak=('but that',0,0),wkn=('weakens',0,-.06),left=('the one',0,-.05),inj=('and an',0,-.10),new=('thats just',0,-.05),hole=('new hole',0,0),what=('what he',0,-.10),link=('missing link',0,-.02),vein=('factor into',0,-.12),nw=('now before',0,-.08),bef=('before the',0,-.03),rest=('then rest',0,-.10),ice=('ice and',0,-.05),pres=('pressure',0,-.05),bec=('because every',0,-.10),scar=('scars that',0,-.02),nob=('nobody hit',1,-.10),som=('somebody was',0,-.05),gone=('missing',2,-.02)),tail=1.0)
c=C;TL=(20,150,138);HOT=(236,84,58);PUR=(130,90,220)
DIVE=c['small']+1.0
CK=['why','fil','small','norm','him','haem','now','wkn','inj','what','vein','nw','rest','bec','nob']
WD=LD('wide');KNE=LD('knee');GLS=LD('glass');ARM=LD('arm')
# ---------------------------------------------------------- the steps
def ballx(t):
    return 84+175*max(0,t-.0)**1.15 if t<5 else 84+260*(1-ss(t,DUR-1.7,DUR-.08))*1
def s_steps(t,sw,lid=0,up=0,ball=True,ghosts=0.):
    im=WD['bg'].copy()
    if ghosts>0:
        for i,x in enumerate((22,62,102,None,206,244,282)):
            if x is None:continue
            d=CR[i][6];y=268+ .108*(x-0)-6;b=int(round(sin(t*3+i)*.8));k=DM<.80*cl(ghosts*7-i);h,w=d['m'].shape;g_=dict(im=d['im'],m=d['m']);X=int(x-d['foot'][0]);Y=int(y-d['foot'][1]+b);a,e=max(0,X),min(W,X+w);yy=slice(Y,Y+h);m=g_['m'][:,a-X:e-X]&k[yy,a:e];s=d['im'][:,a-X:e-X][m];im[yy,a:e][m]=np.clip(s*.62+np.array([255,206,96])*.38,0,255).astype(np.uint8)
            glow(im,x,y-52,34,(255,220,120),.35*cl(ghosts*7-i))
    if up:d=WD['up'][0 if up==1 else 1] if not lid else WD['bl'][1] if up==1 else WD['upb'][0]
    else:
        i=int(round(7*cl(sw)));d=WD['bl'][0] if (lid and i==0) else WD['bl'][1] if (lid and i==7) else WD['sw'][i]
    sh=np.roll(np.roll(d['m'],9,1),5,0)&~d['m']&(Y_>250);im[sh&(DM<.8)]=(im[sh&(DM<.8)]*.58).astype(np.uint8)
    im[d['m']]=d['im'][d['m']];b=.5+.5*sin(t*2.6)
    if b>.5:                                    # breathing: head and shoulders one pixel up
        m=d['m'].copy();m[210:]=False;im2=np.roll(d['im'],-1,0);m2=np.roll(m,-1,0);im[m2]=im2[m2]
    if ball:
        x=ballx(t)
        if x<W+40:gy=424.5+(x+196)*.1085-8;k=WD['ball'][int(x/7.5)%16];shadow(im,x+6,gy-1,30,8,.5);pc(im,k,x,gy-29)
    r=np.random.default_rng(4)
    for j in range(16):
        x=(r.uniform(0,W)-t*r.uniform(10,26))%W;y=(r.uniform(0,H)+t*r.uniform(7,18))%H;im[int(y):int(y)+2,int(x):int(x)+2]=[(255,206,120),(150,214,120),(255,240,220)][j%3]
    return im
KP=WD['sw'][0]['kn']
def pulse(im,x,y,t,s=1.):
    glow(im,x,y,(30+5*sin(t*11))*s,(255,70,54),.55)
    for j in range(2):
        z=(t*1.2+j/2)%1;d=np.hypot(X_-x,Y_-y);k=(np.abs(d-(14+44*z)*s)<2-1.*z)&(DM<(1-z)*1.1);im[k]=(255,96,70)
def s_knee(t,sw):
    im=KNE['bg'].copy();u=cl(sw)*7;i=int(round(u+.28*sin(t*9)*(sw>.2)));d=KNE['sw'][max(0,min(7,i))];sh=np.roll(np.roll(d['m'],16,1),10,0)&~d['m'];im[sh&(DM<.85)]=(im[sh&(DM<.85)]*.56).astype(np.uint8);im[d['m']]=d['im'][d['m']];return im
KQ=KNE['sw'][0]['kn']
# ---------------------------------------------------------- see-through leg
LG=bgd('05060f 0b1024 121c3a 1b2c54 27406e',4,(130,220,150))
for g_ in range(0,W,30):LG[:,g_][DM[:,g_]<.35]=(34,56,98)
for g_ in range(0,H,30):LG[g_][DM[g_]<.35]=(34,56,98)
def s_glass(t,d,fill=0.,bg=None):
    im=(LG if bg is None else bg).copy();m=d['skm'];k=m&(DM<.62);im[k]=np.clip(im[k]*.72+np.array([10,34,62]),0,255).astype(np.uint8);sf=d['sf'].astype(float)
    im[d['bm']]=d['bim'][d['bm']]
    if fill>0:
        k=m&(sf>.98-.72*fill)&(DM<.74);e=np.clip(.46+.35*sf+.12*np.sin(X_*.14+Y_*.1+t*2)+.06*N1,0,.99);im[k]=ramp(e,hx('5c0a16 8c1220 bc2028 e23c3a fa7660'),.8)[k]
    lv=np.round((np.clip(d['fr'].astype(float),0,1)*1.1+(DM-.5)*.25)*5)/5;k=m&(lv>.15);im[k]=np.clip(im[k]*(1-.55*lv[k][:,None])+np.array((70,160,220))*lv[k][:,None]*.95,0,255).astype(np.uint8);im[ringout(m)]=(120,214,246);return im
def inset(v,src,cx,cy,r,q,sx,sy,z):
    """round window with a second view"""
    r=int(r*ss(q,0,.18))
    if r<4:return
    a,_=view(src,sx,sy,z);yy,xx=np.mgrid[0:VH,0:VW];m=np.hypot(xx-cx,yy-cy)<r;dx,dy=int(VW/2-cx),int(VH/2-cy);b=np.roll(np.roll(a,-dy,0),-dx,1);cv2.circle(v,(cx+2,cy+3),r+4,(8,6,14),-1);v[m]=b[m];cv2.circle(v,(cx,cy),r+2,(20,16,30),5);cv2.circle(v,(cx,cy),r+2,(246,240,224),2)
# ---------------------------------------------------------- the vein in his hand
def _armbg():
    im=bgd('1c1648 2c2468 443a8e 6458b0 8c82cc b4aee4',7,(120,190,120));v=.5+.16*np.sin(X_*.05+Y_*.03+2*N3)+.05*N1;im=ramp(np.clip(v,0,.99),hx('241c58 3a3080 5650a4 7a74c4 a29ede cac8f0'),.9);k=(np.floor(X_/22+Y_/60)%4)<.6;im[k]=np.clip(im[k]*.86,0,255).astype(np.uint8)
    d=ARM['arm'];sh=np.roll(np.roll(d['m'],10,1),12,0)&~d['m'];im[sh]=(im[sh]*.55).astype(np.uint8);im[d['m']]=d['im'][d['m']];return im
AB=_armbg();AM=ARM['arm']['m'];ys=lambda x:float(np.flatnonzero(AM[:,int(x)]).mean())
VP=bez([(92,ys(92)-3),(120,ys(120)+3),(160,ys(160)-5),(205,ys(205)+3),(238,ys(238)-1)],60);SKIN=np.isin(ARM['arm']['part'],(10,))
def s_arm(t,push,go):
    im=AB.copy();d,u=polyf(VP[::3]);L=len(VP[::3])-1;w=SKIN|(ARM['arm']['part']==11)
    k=SKIN&(d<6);im[k]=ramp(np.clip(.70-.075*d+.06*N1,0,.99),hx('121440 26307a 4058b0 6c8cd4 a8c4f0'),.8)[k];im[SKIN&(np.abs(d-6.4)<.7)]=(70,30,60)
    for x0 in(135,178,214):                      # side branches
        y0=np.interp(x0,VP[:,0],VP[:,1]);b=bez([(x0,y0),(x0-10,y0+14*(1 if x0!=178 else -1)),(x0-26,y0+22*(1 if x0!=178 else -1))],10);dd,_=polyf(b);k=SKIN&(dd<2.4)&(d>6);im[k]=(82,104,186);
    if go>0:
        r=np.random.default_rng(3)
        for i in range(26):
            z=(t*1.0+i/26)%1;z2=z*1.0
            if z2>go:continue
            x,y=VP[int(z2*59)];x+=0;y+=2.4*sin(i*2.7+t*4)
            glow(im,x,y,11,(255,214,80),.7,SKIN);cv2.circle(im,(int(x),int(y)),3,(120,60,4),-1);cv2.circle(im,(int(x),int(y)),2,(255,220,90),-1);im[int(y)-1,int(x)-1]=(255,255,230)
    # cannula under a clear dressing, then the line to the syringe
    x,y=VP[0];q=cv2.boxPoints(((x-2,y),(46,40),-6)).astype(np.int32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[q],1);k=k>0;im[k]=np.clip(im[k]*.70+np.array([70,78,86]),0,255).astype(np.uint8);cv2.polylines(im,[q],True,(238,246,250),1)
    cv2.line(im,(int(x)-20,int(y)+2),(int(x)+6,int(y)),(30,26,40),7);cv2.line(im,(int(x)-20,int(y)+2),(int(x)+5,int(y)),(236,150,60),5);cv2.line(im,(int(x)-18,int(y)),(int(x)+3,int(y)-1),(255,214,150),1)
    P=bez([(x-20,y+2),(x-58,y+6),(x-66,y+70),(60,y+116),(98,y+116)],40);Q=[np.round(P).astype(np.int32)];cv2.polylines(im,Q,False,(30,26,40),6);cv2.polylines(im,Q,False,(214,228,236),4)
    if push>0:n=max(2,int(40*(1-min(1,push*3))));cv2.polylines(im,[np.round(P[n-1:]).astype(np.int32)],False,(255,206,84),2)
    syringe(im,142,int(y+116),push*.85);return im
def tubes(v,t,t0):
    """blood tubes for the lab, waiting their turn"""
    x0=int(lp(290,186,ss(t,t0,t0+.18)));y=250
    if x0>=VW-6:return
    b=lambda a,c_:slice(max(0,a),max(0,min(VW,c_)))
    v[y-10:y+88,b(x0-8,x0+74)]=(14,12,24);v[y-8:y+86,b(x0-6,x0+72)]=(206,212,224);v[y-8:y-6,b(x0-6,x0+72)]=(255,255,255)
    for i,cc in enumerate(((92,120,214),(150,96,200))):
        x=x0+6+i*32;v[y-2:y+78,b(x-1,x+27)]=(24,20,34);v[y+14:y+76,b(x+1,x+25)]=(228,238,242);v[y+34:y+74,b(x+3,x+23)]=(126,16,28);v[y+34:y+36,b(x+3,x+23)]=(214,70,66);v[y+14:y+74,b(x+4,x+7)]=(255,255,255);v[y:y+16,b(x,x+26)]=cc;v[y:y+3,b(x,x+26)]=tuple(min(255,k+50) for k in cc)
# ---------------------------------------------------------- resting leg
def _bed():
    im=ARM['leg']['base'].copy();k=(im.sum(-1)==0)&(Y_<190-.17*X_+10);w=ramp(np.clip(.45+.12*N3+.04*N1+.25*np.exp(-((X_-210)**2+(Y_-60)**2)/9000),0,.99),hx('3a1e4a 643466 965276 c87c80 eeb08e fcdcae'),.9);im[k]=w[k];return im
BED_=_bed()
def s_rest(t,qi,qb):
    im=BED_.copy();
    if qb>0:
        b=ARM['leg']['band'];tt=b['t'].astype(float);lo,hi=np.nanmin(tt[b['m']]),np.nanmax(tt[b['m']]);k=b['m']&(tt<lp(lo,hi+.01,qb));im[k]=b['im'][k]
        if qb<1:
            e=k&(tt>lp(lo,hi,qb)-.09);im[e]=(255,250,232);ys_,xs_=np.nonzero(e)
            if len(xs_):x,y=int(xs_.mean()),int(ys_.max());cv2.ellipse(im,(x+6,y+8),(16,12),0,0,360,(40,20,24),-1);cv2.ellipse(im,(x+6,y+8),(14,10),0,0,360,(238,218,176),-1);cv2.ellipse(im,(x+6,y+8),(7,5),0,0,360,(148,118,78),1)
    if qi>0:
        a=ARM['leg']['ice'];dy=int(-230*(1-min(1,qi/.16))**1.5+ (5*math.exp(-(qi-.16)*14)*sin((qi-.16)*45) if qi>.16 else 0));up=0
        if qb>0:dy-=int(260*ss(qb,0,.18))
        if dy>-300:
            m=np.roll(a['m'],dy,0);m[H+dy if dy<0 else H:]=False;i2=np.roll(a['im'],dy,0);im[m]=i2[m]
            if dy>-6:
                r=np.random.default_rng(6)
                for i in range(14):z=(t*.6+r.uniform())%1;x=r.uniform(100,230);y=250-70*z;k=(np.hypot(X_-x-6*sin(t*2+i),Y_-y)<9*sin(pi*z))&(DM<.30);im[k]=(226,246,252)
    return im
def chainU(t,a,b,gap=2.4,sp=2.6,n=5):
    """bucket positions: a stream entering at a, one new bucket every gap places"""
    return [(t-a)*sp-i*gap for i in range(n) if 0<=(t-a)*sp-i*gap<7]
# ---------------------------------------------------------- the film
def frame(t):
    U=lambda a,b:ss(t,a,b);bl=(t%2.7)<.12
    if t<c['why']:
        sw=.55*U(.05,1.5);im=s_steps(t,sw,0);x,y=KP;
        if t>.25:pulse(im,x,y+6,t,.55*U(.25,.6))
        v,p=view(im,*keys(t,[(0,(150,258,1.12)),(.7,(150,258,1.12)),(c['why'],(144,274,1.46))]));LB(v,t,.08,c['fall']-.02,'NOBODY HIT HIM','',None,RED,24);LB(v,t,c['fall'],c['why'],"HE DIDN'T FALL",'',None,RED,366)
    elif t<c['fil']:
        sw=.55+.45*U(c['why'],c['fil']);im=s_knee(t,sw);x,y=KQ;pulse(im,x,y-14,t,1.);v,p=view(im,*keys(t,[(c['why'],(160,284,1.46)),(c['fil'],(160,276,1.58))]));LB(v,t,c['why']+.02,c['small'],'WHY IS HIS KNEE','FULL OF BLOOD?',None,RED,366)
    elif t<c['small']:
        q=U(c['fil'],c['small']-.15);d=GLS['fill'][int(round(7*(.4+.6*q)))];im=s_glass(t,d,.25+.75*q);v,p=view(im,*keys(t,[(c['fil'],(150,235,1.12)),(c['small'],(136,224,1.5))]));LB(v,t,c['why'],c['small'],'WHY IS HIS KNEE','FULL OF BLOOD?',None,RED,366)
    elif t<DIVE:
        im=section(t,0,0,0,0);v,p=view(im,*keys(t,[(c['small'],(136,250,1.14)),(c['small']+.35,(134,248,1.2)),(DIVE,(84,166,4.2))]));LB(v,t,c['small']+.04,c['leak']-.02,'SMALL VESSELS','IN A JOINT',p(84,170) if t<c['small']+.7 else None,TL,366)
    elif t<c['norm']:
        q=t-c['leak'];im=lining(t,q);sx,sy=shake(q,5) if q>0 else (0,0);v,p=view(im,*[a+b for a,b in zip(keys(t,[(DIVE,(150,262,1.9)),(c['leak'],(156,268,1.6)),(c['norm'],(158,282,1.26))]),(sx,sy,0))]);LB(v,t,c['small'],c['leak']-.02,'SMALL VESSELS','IN A JOINT',None,TL,366);LB(v,t,c['leak'],c['norm'],'CAN LEAK','WITH EVERYDAY USE',None,RED,366)
        if t>c['use']-.05:
            z=.5-.5*math.cos((t-c['use'])*5.2);d=GLS['swing'][int(round(5*z))];s=s_glass(t,d);x,y=d['kn'];glow(s,x+8,y-4,14,(255,60,50),.9);inset(v,s,192,98,66,t-c['use']+.05,136,222,1.12)
    elif t<c['so']:
        im=floorv(t);arr=cl((t-c['first'])/(c['plug']+.55-c['first']));plugd=ss(t,c['plug']-.1,c['plug']+.6);wob=.25+1.1*(t>c['but'])*U(c['but'],c['loose']);wob=0 if t<c['but'] else wob
        if t>c['first']-.1:plug(im,t,arr,0,0,wob)
        dr=1-plugd if t<c['but'] else .22*U(c['but'],c['loose']+.2);drain(im,t,dr)
        if t>c['net']-.05:                       # the outline of what is still needed
            n=BT['net'];on=ss(t,c['net']-.05,c['net']+.2);k=n['m']&(((X_+Y_+t*30)%9)<4.5)&(DM<on);im[k]=(255,238,170)
        v,p=view(im,*keys(t,[(c['norm'],(150,250,1.16)),(c['first'],(146,262,1.2)),(c['plug']+.3,(146,300,1.7)),(c['works']+.8,(146,304,1.5)),(c['but'],(146,306,1.6)),(c['loose']+.3,(146,310,2.0)),(c['needs'],(146,310,1.9)),(c['so'],(146,300,1.46))]))
        tag(v,t,c['norm']+.1,'NORMALLY',(60,210,170)) if t<c['works'] else tag(v,t,c['works'],'IN HIM TOO',(60,210,170)) if t<c['but'] else None
        LB(v,t,c['norm']+.04,c['first']-.02,'NORMALLY','YOU FIX THEM',None,TL,366);LB(v,t,c['first'],c['works']-.02,'FIRST: PLATELETS','PLUG THE HOLE',None,PUR,366);LB(v,t,c['works'],c['but']-.02,'THIS PART WORKS','IN HIM',None,TL,366);LB(v,t,c['but'],c['needs']-.02,'BUT A PLUG','IS LOOSE',None,RED,366);LB(v,t,c['needs'],c['so'],'IT NEEDS A NET','TO HOLD IT',None,GOLD,366)
    elif t<c['him']:
        im=floorv(t);nq=ss(t,c['tied']-.25,c['tied']+.55);plug(im,t,1,0,0,.8*(1-nq),nq>.5);nett(im,nq*1.02,t);sp=2.45;us=chainU(t,c['so']+.15,0,2.6,sp,6);us=[u for u in us if u<6.95];crew(im,t,us)
        if nq>0:
            x,y=HP;glow(im,x,y-6,95,(255,220,110),.45*nq*(1-U(c['tied']+.7,c['him'])))
        if c['tied']+.55<t<c['tied']+.72:v0=1
        v,p=view(im,*keys(t,[(c['so'],(76,232,1.9)),(c['pas']+.2,(100,215,1.7)),(c['hand']+.2,(176,205,1.6)),(c['like'],(210,216,1.55)),(c['like']+.5,(150,250,1.0)),(c['end'],(150,250,1.0)),(c['tied']+.2,(146,290,1.5)),(c['him'],(146,286,1.42))]));tag(v,t,-9,'NORMALLY',(60,210,170))
        LB(v,t,c['so']+.05,c['hand']-.02,'CLOTTING PROTEINS','PASS A SIGNAL',None,GOLD,366);LB(v,t,c['hand'],c['like']-.02,'HAND TO HAND','',None,GOLD,366);LB(v,t,c['like'],c['end']-.02,'LIKE A CHAIN OF','PEOPLE + BUCKETS',None,GOLD,366);LB(v,t,c['end'],c['him'],'AND THE NET','IS TIED',None,TL,366)
    elif t<c['haem']:
        a=c['him'];im=floorv(t,1);W0=c['wash'];ws=cl((t-W0)/1.15);plug(im,t,1,ws,0,.7+.9*U(c['nonet'],W0));drain(im,t,.12+.9*U(W0+.1,W0+.9));ts=c['stops'];u=(t-c['fac']+.55)*1.55;u=min(u,2.97)
        on=U(c['one']-.1,c['one']+.2);mark(im,t,3,on);dr=(t-ts)*1.0 if t>ts else None;crew(im,t,[u] if t<ts and u>=0 else [],skip=3,hold=(2,5) if t>ts else None,drop=dr,dim=.45*U(ts,ts+.5))
        v,p=view(im,*keys(t,[(a,(150,250,1.0)),(c['one'],(150,250,1.0)),(c['miss']+.1,(146,186,1.95)),(c['fac']+.4,(138,186,1.8)),(ts,(128,196,1.8)),(ts+.45,(140,214,1.75)),(c['nonet']-.05,(144,230,1.6)),(c['nonet']+.3,(146,306,1.7)),(c['haem'],(146,300,1.5))]));tag(v,t,a+.05,'IN HIM',(230,60,60))
        if t>c['fac']:
            x,y=p(SP_[3][0],SP_[3][1]-66);q=t-c['fac'];r=int(24+10*math.exp(-q*9));al=t<c['nonet']+.1
            if al and 40<y<440:cv2.circle(v,(x,y),r+2,(30,12,20),-1);cv2.circle(v,(x,y),r,(214,44,56),-1);cv2.circle(v,(x,y),r-3,(255,236,214),2);txt(v,(x+1,y+1),'8',VT(48),(255,248,230),'mm')
        LB(v,t,c['one'],c['fac']-.02,'ONE PERSON','IS MISSING',None,RED,366);LB(v,t,c['fac'],c['sig']-.02,'FACTOR 8','',None,RED,366);LB(v,t,c['sig'],c['nonet']-.02,'THE SIGNAL','STOPS',None,RED,366);LB(v,t,c['nonet'],c['wash']-.02,'NO NET','',None,RED,366);LB(v,t,c['wash'],c['haem'],'THE PLUG','WASHES AWAY',None,RED,366)
    elif t<c['now']:
        f=.12+.66*U(c['haem'],c['now']+.1);im=section(t,f,None,0,1.);v,p=view(im,*keys(t,[(c['haem'],(120,222,1.5)),(c['now'],(130,236,1.24))]));meter(v,t,c['haem'],f);LB(v,t,c['haem']+.03,c['fills']-.02,'HAEMOPHILIA','',None,RED,366);LB(v,t,c['fills'],c['now'],'THE JOINT','SLOWLY FILLS',p(80-8*f,200),RED,366)
    elif t<c['wkn']:
        im=s_steps(t,1,bl,1,False);x,y=KP;pulse(im,x,y+2,t,.8);k=ss(t,c['now']+.05,c['now']+.55);a=ARM['pill'];bx=lp(310,96,k);by=146+3*sin(t*4);sh=dict(im=a['im']*0,m=a['m']);paste(im,sh,bx+8,by+10,.45);paste(im,a,bx,by);v,p=view(im,*keys(t,[(c['now'],(150,250,1.13)),(c['wkn'],(156,262,1.24))]));LB(v,t,c['now']+.04,c['ibu']-.02,'SOMEONE OFFERS','',None,GOLD,366)
        if t>=c['ibu']:
            b=card(v,t-c['ibu'],'IBUPROFEN','FOR THE PAIN?',352)
            if t>c['weak']+.02:cross(v,t-c['weak']-.02,*b)
    elif t<c['inj']:
        im=floorv(t,1);dl=U(c['wkn']+.05,c['left']+.7);plug(im,t,1,0,dl,.5+dl);drain(im,t,.05+.8*U(c['wkn']+.6,c['left']+.6))
        r=np.random.default_rng(8)
        for i in range(12):                      # the drug drifting down on them
            z=cl((t-c['wkn']-i*.05)/.5);x=lp(r.uniform(40,270),HP[0]+r.uniform(-34,34),z);y=lp(120,HP[1]+r.uniform(-34,12),z)
            if 0<z<1:cv2.circle(im,(int(x),int(y)),5,(60,8,20),-1);cv2.circle(im,(int(x),int(y)),4,(240,120,110),-1);im[int(y)-2:int(y),int(x)-2:int(x)]=(255,230,220)
        v,p=view(im,*keys(t,[(c['wkn'],(146,292,1.4)),(c['left'],(146,306,1.85)),(c['inj'],(146,306,1.7))]));LB(v,t,c['wkn'],c['left']-.02,'IT WEAKENS','THE PLATELETS',None,RED,366);LB(v,t,c['left'],c['inj'],'THE ONE PART','HE HAD LEFT',None,RED,366)
    elif t<c['what']:
        dep=ss(t,c['inj']+.35,c['inj']+.85);bld=cl((t-c['new']-.0)/(c['what']-c['new']))**.7;im=muscle(t,dep,bld);v,p=view(im,*keys(t,[(c['inj'],(150,240,1.12)),(c['new'],(150,268,1.2)),(c['what'],(150,300,1.55))]))
        if t<c['hole']-.05:
            b=card(v,t-c['inj']-.05,'INJECTION INTO','THE MUSCLE?',352)
            if t>c['new']:cross(v,t-c['new'],*b)
        else:LB(v,t,c['hole']-.05,c['what'],"THAT'S JUST",'A NEW HOLE',None,RED,366)
    elif t<c['vein']:
        im=floorv(t,1);plug(im,t,1,0,0,.8);drain(im,t,.25);mark(im,t,3,1);crew(im,t,[],skip=3,dim=.3);x,y=SP_[3];glow(im,x,y-48,50+6*sin(t*8),(255,220,110),.55);v,p=view(im,*keys(t,[(c['what'],(150,240,1.2)),(c['link'],(148,190,1.75)),(c['vein'],(148,188,1.85))]));tag(v,t,c['what'],'IN HIM',(230,60,60));LB(v,t,c['what']+.03,c['vein'],'HE NEEDS','THE MISSING LINK',None,GOLD,366)
    elif t<c['nw']:
        a=c['vein'];im=s_arm(t,U(a+.15,c['nw']),cl((t-a-.25)/.6));v,p=view(im,*keys(t,[(a,(135,300,1.13)),(c['nw'],(128,290,1.28))]));LB(v,t,a+.03,c['nw'],'FACTOR 8','INTO THE VEIN',None,GOLD,34)
    elif t<c['rest']:
        a=c['nw'];im=floorv(t);q8=cl((t-a+.02)/.26);nq=ss(t,a+.80,a+1.12);plug(im,t,1,0,0,.7*(1-nq),nq>.5);drain(im,t,.25*(1-nq));nett(im,nq*1.02,t);us=[u for u in((t-a-.02)*8.0,(t-a-.30)*8.) if 0<=u<6.95];crew(im,t,us,only8=q8);x,y=SP_[3];
        if .22<t-a<.6:glow(im,x,y-48,64,(255,226,120),.8*(1-(t-a-.22)/.38))
        if nq>0:glow(im,HP[0],HP[1]-6,95,(255,220,110),.45*(1-U(a+1.1,a+1.4)))
        sx,sy=shake(t-a-.24,4) if t>a+.24 else (0,0);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,214,1.35)),(a+.5,(150,250,1.0)),(c['rest'],(150,250,1.0))]),(sx,sy,0))]);X8,Y8=p(x,y-66-150*(1-q8)**2);
        if t<a+.8 and Y8>30:cv2.circle(v,(X8,Y8+4),15,(60,34,6),-1);cv2.circle(v,(X8,Y8+4),13,(255,236,170),-1);txt(v,(X8+1,Y8+5),'8',VT(32),(60,30,6),'mm')
        meter(v,t,c['nw']-1,.78,stop=nq>.4);LB(v,t,a+.02,c['bef']-.02,'NOW','',None,TL,366);LB(v,t,c['bef'],c['rest'],'BEFORE THE TESTS','',None,TL,366)
        if t>c['bef']-.05:tubes(v,t,c['bef']-.05)
    elif t<c['bec']:
        im=s_rest(t,max(0,t-c['ice']),U(c['pres']-.04,c['bec']-.12));v,p=view(im,*keys(t,[(c['rest'],(150,276,1.13)),(c['bec'],(160,258,1.3))]));LB(v,t,c['rest']+.03,c['ice']-.02,'REST','',None,TL,34);LB(v,t,c['ice'],c['pres']-.02,'ICE','',None,(60,170,220),34);LB(v,t,c['pres'],c['bec'],'PRESSURE','',None,GOLD,34)
    elif t<c['nob']:
        q=(t-c['bec'])/(c['nob']-c['bec']);n=min(2,int(q*3));z=q*3-n;f=.10+.62*sin(pi*min(1,z*1.0))**1.;s=[.0,.5,1.][n]*1.;s=[.25,.6,1.][n] if z>.45 else [0,.25,.6][n];im=section(t,f,None,s,1. if z<.5 else 0);v,p=view(im,*keys(t,[(c['bec'],(130,246,1.3)),(c['nob'],(132,246,1.62))]))
        x,y=16,30;v[y-2:y+36,x-2:x+132]=(14,10,22)
        txt(v,(x+6,y+18),'BLEED',VT(32),(244,226,226),'lm')
        for i in range(3):
            a=x+84+i*16;cv2.circle(v,(a,y+20),6,(226,44,52) if i<=n else (62,36,48),-1);cv2.fillPoly(v,[np.array([(a-5,y+17),(a+5,y+17),(a,y+7)])],(226,44,52) if i<=n else (62,36,48))
            if i<=n:v[y+18:y+20,a-3:a-1]=(255,190,176)
        LB(v,t,c['bec']+.03,c['nob'],'EVERY BLEED','SCARS THE JOINT',None,RED,366)
    else:
        g_=U(c['som']-.05,c['som']+.6)*(1-U(DUR-.42,DUR-.12));im=s_steps(t,0,bl and t<DUR-.4,2 if c['nob']+.2<t<DUR-.55 and 0 else 0,True,g_);v,p=view(im,*keys(t,[(c['nob'],(150,254,1.16)),(c['som']-.1,(150,248,1.12)),(c['som']+.3,(150,236,1.10)),(DUR-.75,(150,236,1.10)),(DUR-.15,(150,258,1.12))]))
        if g_>.3:
            x,y=p(152,62);y=max(y,28)
        LB(v,t,c['nob']+.05,c['som']-.02,'NOBODY HIT HIM','',None,TL,24);LB(v,t,c['som'],DUR-.30,'SOMEBODY','WAS MISSING',None,RED,24)
    return cuts(v,t,C,CK+[DIVE])
if __name__=='__main__':main('missinglink',frame,DUR,sys.argv)
