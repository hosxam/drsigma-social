"""A clot sets in her calf on Monday, rides through the right heart and jams a lung artery on Thursday."""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from kit import *
import kit
from ride import *
import bake_tun as BT_
from facepe import paint,LP
VO='pe'
C,DUR=cues(VO,dict(why=('so why',0,-.06),thu=('on thursday',0,-.05),op=('she had',0,-.07),bed=('she stayed',0,-.06),deep=('and in',0,-.08),slow=('the blood',0,-.08),setc=('and it',0,-.05),mon=('on monday',1,-.08),stood=('then she',0,-.08),snapc=('and a',0,-.08),snap=('broke',0,-.02),come=('come with',0,-.08),leg=('up through',0,-.03),belly=('through the',1,-.05),heart=('into the',0,-.05),outc=('out the',0,-.05),pipes=('and the',0,-.08),sm2=('and smaller',0,-.02),stops=('and it',1,.10),now=('now look',0,-.08),air=('the air',0,-.08),perf=('its perfect',0,-.05),nob=('but no',0,-.08),so1=('so she',0,-.08),noth=('and nothing',0,-.08),clear=('thats why',0,-.06),xr=('and why',0,-.08),isnt=('that isnt',0,-.06),clue=('thats the',0,-.06),dont=('so dont',0,-.08),chest=('chest infection',0,-.05),think=('think clot',0,-.08),risk=('work out',0,-.08),scan=('then scan',0,-.08),susp=('and if',0,-.05),bleed=('and she',0,-.06),start=('start the',0,-.08),wait=('while you',0,-.06),last=('her leg',1,-.08),never=('it was',1,-.08)),1.5)
LOOP=DUR-.62;CTEND=C['susp']+.62
FACE=pk('face');CALF=pk('calf');XRAY=pk('xray');CTI=pk('ctim')
_FN=[None]*6
# ---------------------------------------------------------------- instruments
def oxy(v,t,val,x=12,y=26):
    w,h=112,44;c=(70,220,240) if val>=94 else (255,186,70) if val>=91 else (255,74,88);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=c;txt(v,(x+7,y+6),'OXYGEN',SK,(150,200,200));xs=np.arange(x+7,x+58);ph=((t*1.9-(x+58-xs)*.034)%1);yy=(y+38-13*np.exp(-((ph-.25)/.12)**2)-6*np.exp(-((ph-.55)/.12)**2)).astype(int);cv2.polylines(v,[np.stack([xs,yy],1).astype(np.int32)],False,c,1);txt(v,(x+w-6,y+28),f'{int(round(val))}%',VT(32),(255,225,225) if val<91 and int(t*8)%2 else c,'rm')
DAYS=['FRI','SAT','SUN','MON','TUE','WED','THU']
def cal(v,i,x=196,y=24,flip=1.,al=1.):
    """tear-off calendar; flip 0..1 is the page dropping in"""
    w,h=62,62;yy=int(lp(-80,y,al));
    if yy<-70:return
    I=Image.fromarray(v);d=ImageDraw.Draw(I);d.rectangle((x+3,yy+3,x+w+3,yy+h+3),fill=(6,6,12));d.rectangle((x-1,yy-1,x+w+1,yy+h+1),fill=(16,14,24));d.rectangle((x,yy,x+w,yy+h),fill=(244,238,222));d.rectangle((x,yy,x+w,yy+15),fill=(206,44,58));d.rectangle((x,yy,x+w,yy+3),fill=(240,100,100))
    for k in(14,46):d.rectangle((x+k-2,yy-6,x+k+2,yy+6),fill=(180,190,206),outline=(20,20,32))
    f=VT(48) if 0 else VT(32);d.fontmode='1';day=DAYS[int(i)];ox=int(d.textlength(day,font=f)/2)
    if flip<1:
        hh=int(44*(1-flip));d.text((x+w//2-ox,yy+20),day,font=f,fill=(24,20,34));d.rectangle((x,yy+16+int(44*flip),x+w,yy+16+int(44*flip)+max(2,hh//3)),fill=(210,202,184),outline=(60,54,66))
    else:d.text((x+w//2-ox,yy+20),day,font=f,fill=(24,20,34));d.line((x+10,yy+52,x+w-10,yy+52),fill=(206,44,58),width=2)
    v[:]=np.array(I)
MW,MH=48,104
def _mini():
    m=FS['m'];s=MH/1500.;A=np.float32([[s,0,MW/2-380*s],[0,s,2-40*s]]);k=cv2.warpAffine(m.astype(np.uint8)*255,A,(MW,MH),flags=cv2.INTER_AREA)>110;return k,A
MIN_,_MA=_mini()
_hb=lambda px,py:lpix(np.array([(px-150)/2000.+.006,.492-(py-260)/2000.,0]))
ROUTE=np.concatenate([ROAD,np.array([_hb(*hway(u)) for u in np.linspace(.25,1,30)]),np.stack([np.linspace(*[ _hb(168,166)[i] for i in(0,)]+[lpix(np.array([-.046,.497,0]))[0]],12),np.linspace(_hb(168,166)[1],lpix(np.array([-.046,.497,0]))[1],12)],1)])
RL2=np.r_[0,np.cumsum(np.hypot(*np.diff(ROUTE,axis=0).T))];RL2/=RL2[-1]
def rmap(v,t,q,x=212,y=24):
    """where the clot is, on a small body"""
    v[y+3:y+MH+3,x+3:x+MW+3]=(6,6,10);v[y-1:y+MH+1,x-1:x+MW+1]=(8,8,14);p=v[y:y+MH,x:x+MW];p[:]=(12,26,32);p[MIN_]=(40,82,112);e=MIN_&~(cv2.erode(MIN_.astype(np.uint8),np.ones((3,3)))>0);p[e]=(110,190,216);R=ROUTE@_MA[:,:2].T+_MA[:,2];n=max(2,int(np.searchsorted(RL2,q)));cv2.polylines(p,[R[::6].round().astype(np.int32)],False,(70,110,150),1);cv2.polylines(p,[R[:n].round().astype(np.int32)],False,(255,120,90),1);c=(int(np.interp(q,RL2,R[:,0])),int(np.interp(q,RL2,R[:,1])));cv2.circle(p,c,4 if int(t*6)%2 else 3,(255,244,220),-1);cv2.circle(p,c,2,(224,40,50),-1);v[y:y+2,x:x+MW]=(255,120,90)
def steth(v,x,y,t):
    P=bez([(x,y),(x+34,y+46),(x+90,y+30),(VW+20,y+120)],16).round().astype(np.int32);cv2.polylines(v,[P],False,(10,12,20),9);cv2.polylines(v,[P],False,(44,52,72),6);cv2.polylines(v,[P-np.array([1,2])],False,(104,120,152),1)
    for r,c in((19,(12,14,24)),(17,(150,162,178)),(14,(214,224,234)),(11,(120,134,154)),(9,(236,242,248))):cv2.circle(v,(x,y),r,c,-1)
    cv2.circle(v,(x-3,y-4),3,(255,255,255),-1)
def sound(v,t,x,y,name,w=130,h=56):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(6,18,22);v[y:y+h:9,x:x+w]=(10,38,42);v[y:y+h,x:x+w:9]=(10,38,42);txt(v,(x+5,y+3),name,SK,(150,200,200));r=np.random.default_rng(1);n_=r.uniform(-1,1,400);p=[]
    for i in range(w-6):T=t-(w-6-i)*.014;e=max(0,math.sin(2*math.pi*T/.9))**1.2+.45*max(0,-math.sin(2*math.pi*T/.9))**1.5;p.append((x+3+i,y+34-int(18*e*n_[int(T*71)%400])))
    cv2.polylines(v,[np.array(p,np.int32)],False,(70,240,170),1)
def tick(v,x,y,q,c=(40,200,140)):
    if q<=0:return
    P=[(x,y+6),(x+6,y+13),(x+18,y-3)]
    for w,cc in((6,(8,20,22)),(3,c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def glassv(v,t,x,y,s='WAITING FOR SCAN'):
    """hourglass chip"""
    w,h=134,30;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=(255,186,70);cx,cy=x+15,y+16;p=np.array([(cx-6,cy-9),(cx+6,cy-9),(cx,cy),(cx+6,cy+9),(cx-6,cy+9),(cx,cy)],np.int32);cv2.fillPoly(v,[p],(40,60,72));u=(t*.8)%1;k=int(7*u);cv2.fillPoly(v,[np.array([(cx-5,cy+9),(cx+5,cy+9),(cx,cy+9-k)],np.int32)],(255,206,110));cv2.line(v,(cx,cy),(cx,cy+8),(255,206,110),1);cv2.polylines(v,[p],True,(230,236,240),1);txt(v,(x+30,y+11),s,SK,(255,214,140))
# ---------------------------------------------------------------- her face
def face(t,o=0.,eye=1.,worry=.6,gaze=(0,0),pale=.35,bg=None,dy=0):
    """o: mouth open 0..1"""
    i=int(round(cl(o)*5));d=FACE[i];P=d['P'];im=(bg if bg is not None else FBG).copy();a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,0.,0.,0.,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    if i>0:
        q=i/5.;bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);w=ramp(np.clip(g*.9+.10,0,.99),LP,.7);a[k]=w[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*q)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if i>2 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218);a[z&(y>my-tq)&(np.abs(u)<.72)&(((x*2600).astype(int)%14)==0)]=(180,164,160);e=sk&(np.abs(u)<1)&(np.abs(y-bot)<.0007);a[e]=(58,10,20)
    m=d['m'];s=np.roll(m,dy,0) if dy else m;a=np.roll(a,dy,0) if dy else a;ol=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(12,6,18);im[s]=a[s];return im
def _fbg():
    im=ramp(np.clip(.30+.10*noise(H,W,26,3)+.25*np.exp(-((X-60)**2+(Y-120)**2)/16000),0,.99),hx('0c1026 141b38 1e2a4c 2c3d62 40557a'),.9).astype(np.uint8);r=np.random.default_rng(3)
    for i in range(26):cv2.circle(im,(int(r.integers(215,300)),int(r.integers(0,190))),int(r.integers(2,6)),tuple(int(q) for q in np.array([(200,150,80),(90,120,190),(70,90,150)][i%3])*r.uniform(.35,.7)),-1)
    return im
FBG=_fbg()
def gsp(t,T=.62):return max(0,math.sin(2*math.pi*t/T))**.7
def blink(t,o):return .06 if (t%1.9)>1.80 else o
# ---------------------------------------------------------------- calf
def _calfg():
    bg=ramp(np.clip(.30+.10*noise(H,W,24,5)+.22*np.exp(-((X-170)**2+(Y-230)**2)/30000),0,.99),hx('060910 0a0f1a 101826 182a42'),.9).astype(np.uint8);im=glass(CALF['skin']['z'].astype(float),CALF['skin']['m'],bg=bg,sc=1040.);lay(im,CALF['bone'],.62);lay(im,CALF['vein'],1.);return im
CALG=_calfg()
def _sheet():
    f=np.sin((X*.8+Y*.35)/17+2.2*noise(H,W,34,6))+.5*np.sin((X*.3-Y)/23+1.6*noise(H,W,20,7));v=.50+.17*f+.04*noise(H,W,2,9);im=ramp(np.clip(v,0,.99),hx('1c1838 2e2a56 48467c 6a6aa2 9296c4 bcc0e0 e2e6f6'),.8).astype(np.uint8);m=CALF['skin']['m'];s=np.roll(np.roll(m,9,1),10,0);im[s]=(im[s]*.5).astype(np.uint8);return im
SHEET=_sheet();_cs=CALF['skin'];_cy=Y-150;_AX=np.interp(Y[:,0],np.arange(H),[(lambda q:(q.min()+q.max())/2 if len(q) else 180)(np.flatnonzero(_cs['m'][y])) for y in range(H)])[:,None]
def calfs(t,ache,swell=1.):
    w=1+.055*swell*np.exp(-((Y-170)/80.)**2);gx=(_AX+(X-_AX)/w).astype(np.float32);gy=Y.astype(np.float32);a=cv2.remap(_cs['im'],gx,gy,0);m=cv2.remap(_cs['m'].astype(np.uint8),gx,gy,0)>0;im=SHEET.copy();o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(30,8,16);im[m]=a[m]
    if ache>0:
        d=np.hypot((X-188)/46.,(Y-168)/74.);p=.5+.5*math.sin(t*6.5);k=m&(RIM<ache*np.clip(1.15-d,0,1)*(.75+.35*p));im[k]=np.clip(im[k]*[1.,.55,.52]+[36,6,8],0,255).astype(np.uint8)
        for j in range(2):
            q=(t*1.05+j*.5)%1;r=.35+.85*q;e=m&(np.abs(d-r)<.022)&(RIM<(1-q)*1.1*ache);im[e]=(255,226,190)
    return im
# ---------------------------------------------------------------- tunnel sprites
def _tc():
    o=[]
    for s in(10,14,20,30,44,64):
        o.append([cv2.resize(q,(s,s),interpolation=0) for q in RCB])
    return o
TCS=_tc()
def tunride(t,k,stopped):
    """k 0..1 along the ride"""
    im=tunnel(k).copy();z0=float(np.interp(cl(k)*(len(TUN['z'])-1),range(len(TUN['z'])),TUN['z']));c,r,u,f=BT_.cam(z0);pr=lambda p:(lambda q:(150+215*(q@r)/max(.05,q@f),250+215*(q@u)/max(.05,q@f),q@f))(np.asarray(p)-c);far=[];near=[]
    for i,(an,rr,w,kk) in enumerate(TC):
        zz=((w*5.4+1.5*min(t,C['stops']))%5.4)+.25
        if stopped is not None:zz=zz+(min(zz,1.30-.25*(i%4)/4)-zz)*ss(stopped,0,.12) if i%2 else zz+.4*min(stopped,.3);rr=max(rr,.80) if zz<1.5 else rr
        if stopped is not None and zz>1.5:continue
        zc=z0+zz;R=float(BT_.RZ(np.array(zc)))*rr*.88;q=BT_.PC(np.array(zc));an2=an+.3*math.sin(t+i);p=(q[0]+math.cos(an2)*R,q[1]+math.sin(an2)*R,zc);x,y,d=pr(p)
        if d<.2:continue
        s=215*.075*2/d;j=int(np.argmin([abs(s-a.shape[0]) for a in [q_[0] for q_ in TCS]]));(far if zz>1.5 else near).append((d,x,y,TCS[j][int(kk+t*3)%8]))
    for d,x,y,s in sorted(far,key=lambda q:-q[0]):M.spr(im,s,x,y)
    zc=z0+1.55;x,y,d=pr((*BT_.PC(np.array(zc)),zc));wob=1 if stopped is None else math.exp(-stopped*3);x+=9*math.sin(t*3.1)*wob*(1-.7*k);y+=8*math.cos(t*2.6)*wob*(1-.7*k)
    pc=(x,y)
    s=lp(118,150,k) if stopped is None else 150+34*ss(stopped,0,.09)+3*max(0,math.sin(stopped*10.5))**3;clot(im,x,y,s,(t*70)%360 if stopped is None else CROT+3*math.sin(stopped*10),t*9 if stopped is None else 9*C['stops'],0)
    for d,x,y,s in sorted(near,key=lambda q:-q[0]):M.spr(im,s,x,y)
    return im,pc
CROT=(C['stops']*70)%360
# ---------------------------------------------------------------- the ride on the glass body
HZ=1.2;LZ=HZ*2000./LV['s'];HC0=(150,326);LC0=_hb(*HC0);U_H0=float(np.interp(-340,-HWAY[:,1],np.linspace(0,1,300)))
def ride_u(t):return keys(t,[(C['come'],(.0,)),(C['leg'],(.05,)),(C['belly'],(.60,)),(C['heart'],(1.,))])[0]
def longride(t):
    c=C;im=LONG.copy();heartbeat(im,t);u=ride_u(t);x,y=road(u);z=keys(t,[(c['come'],(3.3,)),(c['leg']+.05,(2.3,)),(c['belly'],(1.55,)),(c['heart']-.25,(1.75,)),(c['heart'],(LZ,))])[0];w=ss(t,c['heart']-.45,c['heart']);cx,cy=lp(x+8,LC0[0],w),lp(y-46/z*1.0,LC0[1],w)
    tr=[road(u-.012*i) for i in range(1,9)]
    v,p=viewL(im,cx,cy,z)
    for i,(a,b) in enumerate(tr[::-1]):
        if i>0:q=p(a,b);cv2.circle(v,q,max(1,int(z*(.6+.35*i))),(120+16*i,50+8*i,60),1)
    q=p(x,y);clot(v,*q,max(34,26*z*.9),dirroad(u)-90,t*10,.85);return v,q
def full(t,q):
    """the whole body, the road lighting up from calf to lung"""
    im=LONG.copy();heartbeat(im,t);n=max(2,int(np.searchsorted(RL2,q)));R=ROUTE[:n].round().astype(np.int32)
    for w,c in((26,(70,16,30)),(17,(206,52,52)),(8,(255,170,120))):cv2.polylines(im,[R],False,c,w)
    for j in range(7):
        a=(t*.55+j/7)%1
        if a<q:x,y=np.interp(a,RL2,ROUTE[:,0]),np.interp(a,RL2,ROUTE[:,1]);cv2.circle(im,(int(x),int(y)),9,(255,244,220),-1)
    return im
# ---------------------------------------------------------------- scans
def xrayscene(t,q):
    im=np.full((H,W,3),(8,12,18),np.uint8);x=XRAY.copy();yy=int(lp(-10,H+10,q));im[:max(0,yy)]=x[:max(0,yy)]
    if yy<H:im[max(0,yy-4):max(0,yy)]=(220,244,255)
    if q>=1:
        y=int((t*210)%620)-50;k=(np.abs(Y-y)<26)&(RIM<.55*(1-np.abs(Y-y)/26));im[k]=np.minimum(255,im[k].astype(int)+[16,30,36]).astype(np.uint8)
    im[:,:9]=im[:,-9:]=(24,30,40);return im
def ctscene(t,q,mark):
    im=np.full((H,W,3),(4,6,10),np.uint8);cy=250;th=(np.arctan2(Y-cy,X-150)+math.pi)/(2*math.pi);R=np.hypot(X-150,Y-cy);c=CTI['im'];S=np.zeros_like(im);S[cy-150:cy+150]=c;k=(((th-.25)%1)<q)&(np.abs(Y-cy)<150)&(R<149);im[k]=S[k];k=(R>=149)&(R<176);v=.45+.25*np.cos((th-.62)*2*np.pi)+.05*noise(H,W,2,3);g=ramp(np.clip(v,0,.99),hx('2c3446 4a566e 74829c a4b0c6 d4dce8 f8fafc'),.8);im[k]=g[k];im[np.abs(R-149)<1.2]=(10,12,22);im[np.abs(R-176)<1.2]=(10,12,22)
    for i in range(24):
        a=i/24*2*math.pi+t*7;x,y=int(150+162*math.cos(a)),int(cy+162*math.sin(a));cv2.circle(im,(x,y),2,(90,240,255) if i%8<3 else (60,74,98),-1)
    if q<1:a=(q+.25)*2*math.pi-math.pi;cv2.line(im,(150,cy),(int(150+146*math.cos(a)),int(cy+146*math.sin(a))),(120,230,255),2)
    if mark>0 and int(t*7)%3<2:
        m=np.zeros((H,W),np.uint8);m[cy-150:cy+150]=CTI['plug'];e=(cv2.dilate(m,np.ones((3,3)))>0)&(m==0);im[e]=(255,90,80)
    return im
RISK=['OPERATION','STAYED IN BED','SORE LEG','LOW OXYGEN']
def riskpanel(v,t,t0,y=184):
    x,w=20,230;h=170;u=ss(t,t0-.02,t0+.14);hh=max(4,int(h*u));v[y+4:y+hh+4,x+4:x+w+4]=(6,6,10);v[y-2:y+hh+2,x-2:x+w+2]=(120,190,214);v[y:y+hh,x:x+w]=(10,22,32)
    if u<.98:return
    for i,s in enumerate(RISK):
        q=t-t0-.12-i*.10;yy=y+10+i*39;v[yy+34:yy+35,x+10:x+w-10]=(30,54,68)
        if q>0:txt(v,(x+48,yy),s,VT(32),(236,240,236));tick(v,x+14,yy+12,q/.10,(255,120,90))
# ---------------------------------------------------------------- the film
def lie(t):
    """first and last picture: Monday night, asleep"""
    return bedscene(t,0,1.2+1.2*math.sin(t*2.6))
CAM0=(100,286,1.36)
def frame(t):
    c=C;t=float(t)
    if t<c['why'] or t>=LOOP:                              # she sits bolt upright
        T=t if t<LOOP else 0.;s=ss(T,.06,.30);s=s+.10*math.sin((T-.30)*16)*math.exp(-(T-.30)*7) if T>.30 else s
        im=bedscene(t if t>=LOOP else T,min(1,s),2*gsp(T-.3,.5) if T>.3 else 0);dx,dy=shake(T-.26,5);v,q=view(im,*[a+b for a,b in zip(keys(T,[(0,CAM0),(.30,(112,270,1.46)),(c['why'],(128,250,1.72))]),(dx,dy,0))])
        if t<LOOP:
            if .24<T<1.3:
                for g0 in(.26,.80):
                    g=T-g0
                    if 0<g<.36:
                        mx,my=q(167,206)
                        for i in range(8):a=-1.0+i*.29;r0=10+110*g;cv2.line(v,(int(mx+r0*math.cos(a)),int(my+r0*math.sin(a))),(int(mx+(r0+13)*math.cos(a)),int(my+(r0+13)*math.sin(a))),(226,244,255) if i%2 else (130,200,240),2)
            LB(v,t,.05,c['why']-.04,'HER LEG HURT','ON MONDAY')
            if T>.32 and int(T*7)%2==0:edge(v,(224,30,50))
        oxy(v,T,96-8*ss(T,.34,1.15))
    elif t<c['op']:                                        # her face, fighting for air
        a=c['why'];o=gsp(t-a+.1,.62);d=t-c['thu']+.55;i=min(6,3+max(0,int(d/.19))) if d>0 else 3;im=face(t,.25+.75*o,blink(t,1.18),1.,(.05*math.sin(t*2),0),.45,None,-int(round(4*o)));v,q=view(im,*keys(t,[(a,(150,238,1.14)),(a+.3,(150,234,1.20)),(c['op'],(150,226,1.42))]));oxy(v,t,88+.6*math.sin(t*3));cal(v,i,flip=cl((d%.19)/.12) if 0<d<.57 else 1);LB(v,t,a+.02,c['op']-.05,"WHY CAN'T SHE",'BREATHE THURSDAY?')
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['deep']:                                      # operation, then bed
        a=c['op'];b=c['bed'];op=ss(t,a-.2,a+.15)*(1-ss(t,b-.05,b+.35));v,q=view(bedscene(t,0,1.2+1.2*math.sin(t*2.6),op),*keys(t,[(a,(150,240,1.12)),(b,(140,250,1.18)),(c['deep']-.25,(176,292,1.34)),(c['deep'],(246,300,2.2))]))
        if t>b:d=t-b-.12;i=min(2,max(0,int(d/.30)));cal(v,i,flip=cl((d%.30)/.14) if 0<d<.9 else 1,al=ss(t,b,b+.12))
        LB(v,t,a+.05,b-.05,'SHE HAD','AN OPERATION',None,GRN);LB(v,t,b,c['deep']-.05,'SHE STAYED','IN BED',None,GOLD)
    elif t<c['slow']:                                      # through the skin of the calf
        a=c['deep'];w=ss(t,a+.18,a+.62);S_=calfs(t,0,0);d=np.hypot((X-186)/150.,(Y-190)/230.);g=(d+(RIM-.5)*.2)<w*1.5;S_[g]=CALG[g];v,q=view(S_,*keys(t,[(a,(170,200,1.15)),(a+.6,(176,190,1.22)),(c['slow']-.3,(192,206,1.8)),(c['slow'],(196,220,4.6))]));LB(v,t,a+.08,c['slow']-.05,'THE DEEP VEIN','OF HER CALF',q(197,208) if t>a+.6 else None,BLU)
    elif t<c['mon']:                                       # slow, slower, set
        a=c['slow'];u=t-a;tr=300+95*(1.15*(1-math.exp(-u/1.15)))+5*u;g=lp(0,92,ss(t,c['setc']-.35,c['mon']-.10));v,q=view(veinscene(t,tr,g,None,.8-.35*ss(t,a,a+1),ss(t,a+.2,a+1.1)),*keys(t,[(a,(150,250,2.2)),(a+.5,(150,250,1.14)),(c['setc'],(146,262,1.2)),(c['mon'],(134,266,1.5))]));LB(v,t,a+.05,c['setc']-.05,'BLOOD SLOWS DOWN','',None,BLU);LB(v,t,c['setc'],c['mon']-.05,'AND IT SETS','',q(118,262) if g>30 else None)
    elif t<c['stood']:                                     # Monday
        a=c['mon'];v,q=view(calfs(t,ss(t,a+.1,a+.5)),*keys(t,[(a,(168,206,1.14)),(c['stood'],(180,186,1.36))]));cal(v,3,al=ss(t,a-.02,a+.12));LB(v,t,a+.05,c['stood']-.05,'JUST A','SORE LEG',q(190,176),GOLD)
    elif t<c['snapc']:                                     # Thursday, she stands up
        a=c['stood'];s=ss(t,a+.05,a+.55);v,q=view(standscene(t,s),*keys(t,[(a,(150,270,1.24)),(c['snapc'],(150,226,1.14))]));d=t-a;i=min(6,3+max(0,int(d/.13)));cal(v,i,flip=cl((d%.13)/.10) if d<.39 else 1);LB(v,t,a+.05,c['snapc']-.04,'SHE STANDS UP','',None,GOLD)
    elif t<c['come']:                                      # it tears
        a=c['snapc'];n=c['snap'];q0=t-n;dx,dy=shake(q0,7);v,q=view(veinscene(t,500+60*(t-a)+300*max(0,q0)**1.5,92,q0 if q0>0 else None,.6,0),*[x+d for x,d in zip(keys(t,[(a,(140,262,1.34)),(n,(136,232,1.46)),(c['come'],(150,190,1.16))]),(dx,dy,0))]);rmap(v,t,0);LB(v,t,a+.02,c['come']-.05,'A PIECE','BREAKS OFF')
        if 0<q0<.10:v[:]=np.clip(v.astype(int)+70,0,255)
    elif t<c['heart']:                                     # up the leg, through the belly
        a=c['come'];v,q=longride(t);rmap(v,t,float(np.interp(ride_u(t),[0,1],[0,.80])));LB(v,t,a+.05,c['leg']-.02,'COME WITH IT','',None,RED);LB(v,t,c['leg']+.02,c['belly']-.04,'UP THROUGH','THE LEG',None,BLU);LB(v,t,c['belly'],c['heart']-.04,'THROUGH','THE BELLY',None,BLU)
    elif t<c['pipes']:                                     # the right side of the heart
        a=c['heart'];o=c['outc'];im=heartopen(t);k=ss(t,a,a+.22)
        if k<1:
            c0=LONG.copy();heartbeat(c0,t);z=LV['s']/2000.;A=np.float32([[1/z,0,HC0[0]-LC0[0]/z],[0,1/z,HC0[1]-LC0[1]/z]]);J=cv2.warpAffine(c0,A,(W,H),flags=0);g=RIM>=k;im[g]=J[g]
        for i,(u0,s_,kk) in enumerate(HC):
            u=(u0+t*.42)%1;x,y=hway(u);n=lp(5,17,ss(u,.28,.45)*(1-ss(u,.58,.72)));x+=s_*n;y+=.6*n*math.sin(i*2.1+t*2)
            if k>.6:M.spr(im,RCB[int(kk+t*2)%8],x,y)
        u=keys(t,[(a,(U_H0,)),(a+.55,(.42,)),(o-.1,(.60,)),(o+.25,(.74,)),(c['pipes'],(1.,))])[0];x,y=hway(u);b=hway(u+.02);v,q=view(im,*keys(t,[(a,(*HC0,HZ)),(a+.4,(142,312,1.42)),(o,(150,296,1.5)),(o+.45,(160,240,1.5)),(c['pipes']-.18,(168,196,1.8)),(c['pipes'],(168,170,3.6))]));clot(v,*q(x,y),66*(1 if t<c['pipes']-.2 else lp(1,1.7,ss(t,c['pipes']-.2,c['pipes']))),lp(0,-70,ss(u,.36,.48))*(1-ss(u,.60,.72)),t*9,.8);rmap(v,t,float(np.interp(u,[U_H0,1],[.80,.93])))
        LB(v,t,a+.05,o-.05,'INTO THE RIGHT','SIDE OF THE HEART',None,BLU);LB(v,t,o,c['pipes']-.05,'OUT TO','THE LUNG',None,(150,100,210))
    elif t<c['now']:                                       # pipes get smaller, and it stops
        a=c['pipes'];z=c['stops'];st=t-z if t>=z else None;k=cl((t-a)/(z-a));im,p0=tunride(t,k,st);dx,dy=shake(t-z,14);cx,cy=lp(150,p0[0],.95*ss(t,a+.6,z)),lp(240,p0[1]+12,.4+.5*ss(t,a+.6,z));zz=keys(t,[(a,(1.9,)),(a+.22,(1.14,)),(z,(1.22,)),(z+.08,(1.42,)),(c['now'],(1.32,))])[0];v,q=view(im,cx+dx,cy+dy,zz);rmap(v,t,lp(.93,1.,k));LB(v,t,a+.05,c['sm2']-.03,'THE PIPES GET','SMALLER');LB(v,t,c['sm2'],z-.04,'AND SMALLER','');LB(v,t,z,c['now']-.05,'IT STOPS','')
        if st is not None:
            if st<.08:v[:]=np.clip(v.astype(int)+90,0,255)
            if int(st*9)%2==0:edge(v,(224,30,50))
    elif t<c['air']:                                       # the lung it blocked
        a=c['now'];v,q=view(lungscene(t,.5+.5*math.sin(t*4),ss(t,a+.05,a+.75)),*keys(t,[(a,(LCL[0],LCL[1],2.5)),(a+.55,(134,262,1.2)),(c['air']-.15,(128,268,1.24)),(c['air'],(100,300,3.4))]));clot(v,*q(*LCL),lp(80,44,ss(t,a,a+.55)),62,3,.9);oxy(v,t,88);rmap(v,t,1.);LB(v,t,a+.05,c['air']-.05,'NOW LOOK','AT THIS LUNG',None,GOLD)
    elif t<c['so1'] or c['noth']<=t<c['clear']:            # air sacs
        if t<c['so1']:
            a=c['air'];n=c['nob'];b=.5-.5*math.cos(2*math.pi*(t-a+.1)/1.45);v,q=view(alvscene(t,b),*keys(t,[(a,(150,150,1.9)),(a+.4,(150,208,1.16)),(n-.1,(150,214,1.2)),(n+.5,(150,318,1.22)),(c['so1'],(150,326,1.34))]));LB(v,t,a+.05,c['perf']-.04,'THE AIR GOES IN','',None,CY);LB(v,t,c['perf'],n-.05,"IT'S PERFECT",'',None,GRN)
            LB(v,t,n,c['so1']-.05,'BUT NO BLOOD','COMES TO MEET IT',None,RED,28)
            if t>n+.4:
                x,y=q(AFX(400),400);r=int(38+3*math.sin(t*9));cv2.circle(v,(x,y),r,(20,4,10),4);cv2.circle(v,(x,y),r,(255,96,84),2)
        else:
            a=c['noth'];v,q=view(alvscene(t,1,1,1),*keys(t,[(a,(150,226,1.16)),(c['clear'],(150,240,1.4))]));LB(v,t,a+.02,c['clear']-.05,'NOTHING','GETS THROUGH')
        if not c['nob']-.05<t<c['so1']:oxy(v,t,88)
    elif t<c['noth']:                                      # she breathes and breathes
        a=c['so1'];o=gsp(t-a+.05,.52);v,q=view(face(t,.2+.8*o,blink(t,1.12),1.,(0,0),.55,None,-int(round(5*o))),*keys(t,[(a,(150,240,1.14)),(c['noth'],(150,226,1.36))]));oxy(v,t,88+.5*math.sin(t*4));LB(v,t,a+.05,c['noth']-.05,'SHE BREATHES','AND BREATHES')
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['xr']:                                        # stethoscope
        a=c['clear'];o=gsp(t-a,.9);v,q=view(face(t,.15+.4*o,blink(t,1.),.8,(.12,-.10),.45,None,-int(round(3*o))),*keys(t,[(a,(150,350,1.44)),(c['xr'],(150,360,1.56))]));u=ss(t,a+.05,a+.4);x=lp(118,176,ss(t,a+1.0,a+1.3));steth(v,*q(lp(320,x,u),404-2*o),t);sound(v,t,70,178,'BREATH SOUNDS');LB(v,t,a+.08,c['xr']-.05,'HER CHEST','SOUNDS CLEAR',None,GRN)
    elif t<c['dont']:                                      # clear film, low oxygen
        a=c['xr'];n=c['isnt'];k=c['clue'];im=xrayscene(t,ss(t,a+.02,a+.42));v,q=view(im,*keys(t,[(a,(150,250,1.12)),(n,(150,236,1.2)),(n+.35,(150,214,1.36)),(c['dont'],(150,214,1.42))]));LB(v,t,a+.05,n-.05,'X-RAY CAN','LOOK NORMAL',None,GRN);LB(v,t,n,k-.04,"THAT ISN'T",'GOOD NEWS')
        if t>=n:oxy(v,t,88)
        if t>=k:
            u=ss(t,k,k+.12);x=146;y=26;w=112;v[y:y+44,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=(70,240,170);txt(v,(x+7,y+6),'X-RAY',SK,(150,200,200));txt(v,(x+w-6,y+28),'CLEAR',VT(32),(70,240,170),'rm');LB(v,t,k,c['dont']-.05,"THAT'S THE CLUE",'',None,GOLD)
            if int(t*7)%2:cv2.rectangle(v,(9,23),(261,73),(255,214,110),2)
        if t>n and t<k and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['think']:                                     # not a chest infection
        a=c['dont'];g=gsp(t-a,.7);v,q=view(bedscene(t,1,2*g),*keys(t,[(a,(130,252,1.5)),(c['think'],(134,246,1.66))]));oxy(v,t,88);z=card(v,t-a-.18,'CHEST','INFECTION',282);cross(v,t-c['chest']-.42,*z)
        if t>c['chest']+.4 and int(t*6)%2:edge(v,(224,30,50))
    elif t<c['risk']:                                      # think clot
        a=c['think'];dx,dy=shake(t-a-.05,7);v,q=view(jamscene(t),*[x+d for x,d in zip(keys(t,[(a,(172,214,2.3)),(a+.18,(160,224,1.42)),(c['risk'],(162,224,1.52))]),(dx,dy,0))]);LB(v,t,a+.03,c['risk']-.04,'THINK CLOT','')
    elif t<c['scan']:                                      # work out her risk
        a=c['risk'];v,q=view(face(t,.3+.4*gsp(t,.6),blink(t,1.05),.9,(0,.05),.5),*keys(t,[(a,(150,252,1.3)),(c['scan'],(150,252,1.4))]));v=(v*.55).astype(np.uint8);riskpanel(v,t,a+.06);LB(v,t,a+.05,c['scan']-.05,'WORK OUT','HER RISK',None,GOLD)
    elif t<CTEND:                                          # the scan
        a=c['scan'];q0=ss(t,a+.02,a+.34);v,q=view(ctscene(t,q0,t>a+.36),*keys(t,[(a,(150,250,1.12)),(a+.36,(150,250,1.14)),(a+.85,(140,238,2.15)),(CTEND,(139,238,2.3))]));LB(v,t,a+.03,a+.62,'THEN SCAN','',None,CY);LB(v,t,a+.66,CTEND-.03,'DARK PLUG:','THE CLOT',q(140,236))
    elif t<c['start']:                                     # while the scan is not done
        a=CTEND;b=c['bleed'];o=gsp(t-a,.6);v,q=view(face(t,.2+.6*o,blink(t,1.05),.9,(.1*math.sin(t*1.7),0),.5,None,-int(round(4*o))),*keys(t,[(a,(150,240,1.14)),(c['start'],(150,232,1.28))]));glassv(v,t,124,30);oxy(v,t,88,8,26) if 0 else None;LB(v,t,a+.03,b-.04,'STRONG SUSPICION','',None,GOLD);LB(v,t,b,c['start']-.05,"SHE ISN'T",'BLEEDING',None,GRN)
        for i,(t0,yy) in enumerate(((a+.25,34),(b+.35,34))):
            if t>t0 and (i or t<b):tick(v,20,yy+4,(t-t0)/.12,(70,240,170))
    elif t<c['last']:                                      # blood thinner
        a=c['start'];v,q=view(jamscene(t,t-a-.15),*keys(t,[(a,(130,222,1.24)),(a+.7,(136,220,1.5)),(c['last'],(140,220,1.62))]));glassv(v,t,124,30);LB(v,t,a+.05,c['wait']-.04,'START THE','BLOOD THINNER',None,GRN);LB(v,t,c['wait'],c['last']-.05,'WHILE YOU WAIT','',None,GOLD)
    elif t<c['never']:                                     # Monday again
        a=c['last'];v,q=view(calfs(t,1),*keys(t,[(a,(172,196,1.42)),(c['never']-.2,(168,206,1.16)),(c['never'],(180,180,3.2))]));cal(v,3,al=ss(t,a-.02,a+.12));LB(v,t,a+.05,c['never']-.05,'HER LEG HURT','ON MONDAY',None,GOLD)
    else:                                                  # the whole road
        a=c['never'];q0=ss(t,a+.05,a+1.05);im=full(t,q0);v,q=viewL(im,*keys(t,[(a,(430,1330,1.6)),(a+.45,(380,900,.60)),(a+.9,(380,790,.38)),(LOOP,(380,790,.345))]));x,y=q(*ROUTE[-1])
        if q0>.97:
            r=int(16+3*math.sin(t*9));cv2.circle(v,(x,y),r,(20,4,10),4);cv2.circle(v,(x,y),r,(255,96,84),2);clot(v,x,y,24,62,3,.9)
        LB(v,t,a+.05,LOOP-.12,'IT WAS NEVER','ABOUT THE LEG',None,RED)
    return cuts(v,t,C,['why','op','deep','slow','mon','stood','snapc','come','pipes','now','air','so1','noth','clear','xr','dont','think','risk','scan',CTEND,'start','last','never',LOOP])
if __name__=='__main__':main('pe',frame,DUR,sys.argv)
