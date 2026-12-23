"""He feels fine. The remote on his belly jumps. An abdominal aortic aneurysm."""
import sys;sys.path.insert(0,'/home/claude/px/vid/jumpremote');sys.path.insert(0,'/home/claude/px')
from sec import *
import kit
C,DUR=cues('jumpremote',dict(fine=('and he feels',0,-.02),why=('so why',0,-.04),he71=('hes 71',0,-.10),smoked=('hes smoked',0,-.06),deep=('deep behind',0,-.10),runs=('runs the',0,-.04),aorta=('the aorta',0,-.04),every=('every heartbeat',0,-.10),back=('and the wall',0,-.04),but=('but his',0,-.08),gone=('has gone',0,0),so1=('so with',0,-.10),gives=('it gives',0,-.0),wider=('the pipe gets',0,-.10),wider2=('and the wider',0,-.08),harder=('the harder',0,-.05),so2=('so it stretches',0,-.08),usually=('and usually',0,-.08),nott=('not until',0,-.10),tears=('it tears',0,.12),pulse=('its only',0,-.10),maybe=('maybe',0,-.02),hand=('a hand',0,-.10),cant=('cant tell',0,.05),us=('an ultrasound',0,-.12),needle=('no needle',0,-.05),rad=('no radiation',0,-.05),three=('three centimeters',0,-.14),aneur=('and its an',0,-.04),small=('if its small',0,-.12),scan=('you scan',0,-.04),stops=('and he stops',0,-.10),five=('at five',0,-.12),man=('a man',0,-.06),plan=('you plan',0,-.04),woman=('in a woman',0,-.10),wfive=('at five',1,-.05),sudden=('but sudden',0,-.10),belly=('in the belly',0,-.04),backp=('or the back',0,.05),emer=('thats an',0,-.06),still=('the remote is',0,-.10),measure=('measure the',0,-.08)),tail=1.1)
c=C;LOOP=DUR-.42
L_=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
CLO,TOP,BARE,FACE,SIT,AOR,GRA,TOR,PRO=[L_(n) for n in('close','top','bare','face','sit','aor','graft','torso','props')];LEV=np.arange(.018,.0671,.003);WOM=L_('wom')
from facepe import paint
_nm=np.array(WOM['names']+['']);_fm=_nm[WOM['pid']]=='VH_F_skin' if 'VH_F_skin' in WOM['names'] else np.char.find(np.char.lower(_nm[WOM['pid']]),'skin')>=0
LADY=[paint(WOM['im'],WOM['P'].astype(float),_fm&WOM['m'],e,.1,(0,0),1.,0.,.25,0.,.10) for e in(1.,.06)];LADY=[np.clip(a,0,255).astype(np.uint8) for a in LADY]
_wm=WOM['m']&((np.char.find(np.char.lower(_nm[WOM['pid']]),'hijab')>=0)|((WOM['P'][...,1]>.665)&(np.abs(WOM['P'][...,0])<.075)))
def _r(a):
    n=34;b=a[-n:].astype(np.uint8);q=cv2.resize(b,(b.shape[1],180),interpolation=0);return np.concatenate([a[:-n],q.astype(a.dtype)],0)
LADM=_r(_wm);LADY=[_r(a) for a in LADY]
GRN_=(70,226,150);AMB=(255,186,70);REDD=(255,74,88);BCOL=(126,226,196);PCOL=(255,226,110)
KB=[0,.55,1.,.92,.62,.36,.20,.10,.04,0];RATE=1.33
def ph(t):return ((t-.04)*RATE)%1
def bi(t):return min(9,int(ph(t)/RATE/.050))
def bk(t):return float(np.interp(ph(t)/RATE,np.arange(10)*.050,KB))
def tv(t):r=np.random.default_rng(int(t/.42)+5);return .42+.42*r.uniform()+.05*math.sin(t*23)
def mixl(a,b,f):return np.minimum(255,a.astype(np.uint16)+(b*f).astype(np.uint16)).astype(np.uint8)
def close(t):return mixl(*CLO[bi(t)],tv(t))
def topv(t):return mixl(*TOP[bi(t)],tv(t))
BACK=bgd('080a1a 0e1228 161c3c 20294e',3,(150,240,120))
def aortic(D,b=0.):
    """D in metres"""
    x=np.clip((D+.0032*b-LEV[0])/.003,0,len(LEV)-1);d=AOR[int(round(x))];im=BACK.copy();im[d['m']]=d['im'][d['m']];return im
AV=AOR[0]['view'];P_A=lambda q:np.array(apix(dict(view=AV),q),float)
def ghost(im,m,al,col=(60,120,190)):
    """body as a glass shape"""
    e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));k=m&(BB<al*.45);im[k]=(im[k]*.5+np.array(col)*.45).astype(np.uint8);im[e&(BB<al)]=(130,210,255)
def torso(t,a,b):
    q=(t-a)/(b-a);im=BACK.copy();s=TOR['skin'];g=TOR['gut'];i=TOR['in'][min(2,int(bk(t)*2.99))];im[i['m']]=i['im'][i['m']];kg=1-ss(q,.42,.70);k=g['m']&(BB<kg*1.02);im[k]=g['im'][k];ghost(im,s['m'],1-ss(q,.38,.66));ks=1-ss(q,.02,.22);k=s['m']&(BB<ks*1.02);w=s['im'][k];im[k]=np.clip((w@np.array([.3,.6,.1]))[:,None]*np.array([1.06,1.,.94])+18,0,255).astype(np.uint8);return im
def smoke(im,p,t,g=1.):
    for j in range(2):
        for i in range(46):
            u=i/46;y=p[1]-4-u*190;x=p[0]+(3+26*u)*math.sin(u*7.5-t*2.6+j*1.9)*(.25+u)+j*5*u;r=int(1+5*u);a=g*(1-u)*.62
            y0,y1,x0,x1=int(y)-r,int(y)+r+1,int(x)-r,int(x)+r+1
            if y0<0 or x0<0 or x1>W:continue
            k=BB[y0:y1,x0:x1]<a;q=im[y0:y1,x0:x1];q[k]=(q[k]*.45+np.array([196,190,206])*.55).astype(np.uint8)
def tray(t,st,g=1.):
    a,b,p=PRO[st];im=mixl(a,b,tv(t));
    if st=='burn':
        k=.5+.5*math.sin(t*5);cv2.circle(im,(int(p[0]),int(p[1])),3,(255,int(120+90*k),40),-1);smoke(im,p,t,g)
    elif g>0:smoke(im,(150,236),t,g)
    return im
# ------------------------------------------------ the score: width ruler and pain bar
def hud(v,t,t0,w,marks=(),pain=0.,pb=True):
    if t<t0:return
    y=int(lp(-80,26,ss(t,t0,t0+.16)));x0,ww,h=12,246,45
    if y<4:return
    col=GRN_ if w<3 else AMB if w<5 else REDD;v[y+3:y+h+3,x0+3:x0+ww+3]=(6,6,10);v[y-1:y+h+1,x0-1:x0+ww+1]=(18,16,24);v[y:y+h,x0:x0+ww]=(12,22,34);v[y:y+2,x0:x0+ww]=col;txt(v,(x0+7,y+5),'WIDTH OF THE PIPE',SK,(170,206,220));txt(v,(x0+ww-7,y+5),'CM',SK,(170,206,220),'ra');X=lambda c_:int(x0+10+c_*32.2)
    v[y+17:y+27,X(0):X(7)+1]=(34,48,62);v[y+17:y+27,X(0):X(w)]=col;v[y+17:y+19,X(0):X(w)]=np.minimum(255,np.array(col)+60)
    for i in range(0,71,5):v[y+17:y+(31 if i%10==0 else 27),X(i/10)]=(150,176,190) if i%10==0 else (84,104,120)
    for i in range(8):txt(v,(X(i)+1,y+33),str(i),SK,(200,220,228),'ma')
    m=X(w);v[y+13:y+30,m-1:m+2]=(255,250,236);v[y+12:y+30,m-2]=(18,16,24);v[y+12:y+30,m+2]=(18,16,24)
    for tm,at_,s,cc in marks:
        if t>=tm:
            q=ss(t,tm,tm+.14);xx=X(at_);on=int(t*6)%2 or t>tm+.7;v[y+14:y+45,xx-1:xx+1]=cc if on else (255,255,255);f=VT(32);wd=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+10;bx=int(cl(xx-wd//2,14,256-wd));yy=y+h+int(6*q);v[yy-1:yy+27,bx-1:bx+wd+1]=(18,16,24);v[yy:yy+26,bx:bx+wd]=cc;txt(v,(bx+wd//2+1,yy+13),s,f,(20,14,20),'mm')
    if pb:
        yy=y+h+5;hh=17;v[yy-1:yy+hh+1,x0-1:x0+121]=(18,16,24);v[yy:yy+hh,x0:x0+120]=(12,22,34);txt(v,(x0+7,yy+5),'PAIN',SK,(170,206,220));v[yy+5:yy+12,x0+38:x0+98]=(34,48,62)
        if pain>0:v[yy+5:yy+12,x0+38:x0+38+int(60*pain)]=REDD
        txt(v,(x0+113,yy+5),'0' if pain<=0 else '!!',SK,(255,250,236) if pain<=0 else REDD,'ra')
def big(v,t,t0,s,x,y,col):
    """number that pops"""
    if t<t0:return
    q=ss(t,t0,t0+.13);w,h=94,48;hh=max(4,int(h*q));y+=(h-hh)//2;v[y+3:y+hh+3,x+3:x+w+3]=(6,6,10);v[y-1:y+hh+1,x-1:x+w+1]=(18,16,24);v[y:y+hh,x:x+w]=(12,22,34);v[y:y+2,x:x+w]=col
    if q>.9:txt(v,(x+w//2+1,y+24),s,VT(48),col,'mm')
def cal(v,t,ts,x=172,y0=86):
    """calendar pages that turn; a small round scan picture on each page"""
    w,h=80,92;I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,16,24);y=y0;d.rectangle((x+4,y+5,x+w+4,y+h+5),fill=(4,4,10));d.rectangle((x-1,y-1,x+w+1,y+h+1),fill=ol);d.rectangle((x,y,x+w,y+h),fill=(246,241,226));d.rectangle((x,y,x+w,y+20),fill=(24,140,140));d.rectangle((x,y,x+w,y+2),fill=(120,220,210))
    for i in(0,1):xx=x+20+i*40;d.rectangle((xx-3,y-6,xx+3,y+5),fill=ol);d.rectangle((xx-1,y-5,xx+1,y+4),fill=(206,216,222))
    d.ellipse((x+17,y+30,x+63,y+76),fill=(14,20,32),outline=ol);d.ellipse((x+29,y+42,x+51,y+64),fill=(2,3,8),outline=(214,226,236));d.line((x+40,y+38,x+40,y+68),fill=(255,226,80))
    for i in range(5):d.rectangle((x+8+i*14,y+82,x+17+i*14,y+86),fill=(196,186,164))
    for tt in ts:
        q=(t-tt)/.34
        if 0<=q<1:
            hh=int((h-21)*math.cos(q*math.pi*.5));sk=int(14*math.sin(q*math.pi));d.polygon([(x,y+21),(x+w,y+21),(x+w+sk,y+21+hh),(x+sk,y+21+hh)],fill=(232,224,204),outline=ol)
    v[:]=np.array(I)
def glow(im,x,y,r,k,col=(255,50,50)):
    d=np.hypot(X0-x,Y0-y);e=np.exp(-(d/r)**2)*k;m=(e>BB*.98)&(e>.10);im[m]=(im[m]*.35+np.array(col)*.65).astype(np.uint8)
    for j in(0,1):
        q=(k*1.3+j*.5)%1
def rings(im,t,x,y,r=60,col=(255,96,96)):
    for j in range(2):q=(t*1.33+j*.5)%1;cv2.circle(im,(int(x),int(y)),int(6+r*q),col,2 if q<.6 else 1)
def handon(im,t,a):
    """a hand feels the pulse through the shirt"""
    q=ss(t,a-.05,a+.35);d=bk(t);sc=.92;A=np.float32([[sc,0,lp(210,64,q)],[0,sc,lp(330,138,q)-5*d]]);aa=cv2.warpAffine(HA,A,(W,H),flags=0);m=cv2.warpAffine(HMk.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(m,int(9-4*d),0),6,1);im[s&(BB<.75)]=(im[s&(BB<.75)]*.45).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(34,14,16);im[m]=(aa[m]*np.array([.92,.88,.96])).astype(np.uint8)
AX=PRO['ax'];AXO=(0,104)
def axial(t,q,fan):
    """slice of the belly with the probe on top"""
    im=BACK.copy();ox,oy=AXO;sl=im[oy:oy+300];sl[AX['m']]=AX['im'][AX['m']];b=bk(t);r=24+1.4*b;cx,cy=162,oy+AX['spf']-r-1
    d=np.hypot((X0-(cx-r-12))/8.5,(Y0-(cy+15))/10.5);k=d<1;im[k]=ramp(np.clip(.62-.4*d+.0*X0,.05,.95),AX['VE'],.9)[k];im[(d>=1)&(d<1.22)]=(150,180,226);im[(d>=1.22)&(d<1.4)]=(12,10,30)
    D=np.hypot(X0-cx,Y0-cy);k=D<r+1;im[k]=ramp(np.clip(.78-.022*(X0-cx)-.022*(Y0-cy)*1.1-.0*D,.05,.97),hx('4a0c1a 7a1a26 a83434 d05a4c ee8e74 ffc6a8'),.9)[k];k=D<r-3.5;im[k]=ramp(np.clip(.65-.45*D/r+.07*N2,.02,.97),LUMP,.9)[k];im[np.abs(D-r-1.4)<1]=(24,4,10)
    for i,(a,s,v_,j,l) in enumerate(RC[:7]):cv2.circle(im,(int(cx+(r-8)*abs(a)**.6*math.cos(s*6.28+t*v_)),int(cy+(r-8)*abs(a)**.6*math.sin(s*6.28+t*v_))),2,(226,60,56),-1)
    pa,pm=PRO['probe'];top=oy+AX['front'];tip=lp(-150,top+3,q)
    if fan>0:
        dx,dy=X0-150,Y0-(top-34);R=np.hypot(dx,dy);A=np.degrees(np.arctan2(dx,dy));f=(np.abs(A)<30)&(R>36)&(R<36+210*fan);k=f&(BB<.30);im[k]=np.clip(im[k]*.55+np.array([90,190,230])*.55,0,255).astype(np.uint8);ww=np.abs((R-t*150)%34)<1.4;im[f&ww&(BB<.8)]=(190,244,255);e=np.abs(np.abs(A)-30)<.5;im[e&(R>36)&(R<36+210*fan)]=(120,214,240);im[np.abs(D-r-3.5)<1.2]=(255,240,170) if fan>=1 and int(t*6)%2 else (120,214,240)
    put(im,pa,pm,150,tip-344*.5*1+11,1.);return im,(cx,cy,r)
def usview(t,r,q=1.):
    im,rr=us(t,r,bk(t));caliper(im,152,214,rr,q)
    y=446;im[404:408,0:0]=0;return im
def frame(t):
    t=float(t);b=bk(t)
    if t>=LOOP:
        im=close(t-DUR);v,p=view(im,*keys(t,[(LOOP,(150,214,1.16)),(DUR,(152,206,1.28))]));return cuts(v,t,C,[LOOP])
    if t<c['he71']:
        im=close(t);v,p=view(im,*keys(t,[(0,(152,206,1.28)),(1.2,(152,204,1.34)),(c['why']-.02,(150,214,1.18)),(c['why']+.45,(156,184,1.66)),(c['he71'],(156,186,1.78))]));LB(v,t,.12,c['fine']-.04,"HE'S ON THE SOFA",'',None,GOLD);LB(v,t,c['fine'],c['why']-.05,'HE FEELS FINE','',None,GRN);LB(v,t,c['why'],c['he71']-.04,'WHY IS THE REMOTE','JUMPING?',None,RED)
    elif t<c['smoked']:
        im=topv(t);v,p=view(im,*keys(t,[(c['he71'],(150,250,1.12)),(c['smoked'],(152,196,1.40))]));LB(v,t,c['he71']+.02,c['smoked']-.04,"HE'S 71",'',None,BLU)
    elif t<c['deep']:
        im=tray(t,'burn');v,p=view(im,*keys(t,[(c['smoked'],(140,240,1.12)),(c['deep'],(150,216,1.32))]));LB(v,t,c['smoked'],c['deep']-.05,'HE SMOKED FOR','40 YEARS',None,RED);
    elif t<c['aorta']:
        a=c['deep'];e=c['aorta'];k=a+.42;im=topv(t) if t<k else torso(t,k-.1,e);v,p=view(im,*(keys(t,[(a,(152,196,1.40)),(k,(152,186,2.7))]) if t<k else keys(t,[(k,(150,250,1.12)),(k+.5,(150,262,1.25)),(e,(154,272,2.25))])));LB(v,t,a+.02,c['runs']-.04,'DEEP BEHIND','HIS BELLY',None,GOLD);LB(v,t,c['runs'],e-.05,'THE BIGGEST PIPE','IN THE BODY',None,RED)
    elif t<c['every']:
        im=aortic(.021,b);v,p=view(im,*keys(t,[(c['aorta'],(160,250,1.34)),(c['every'],(156,262,1.16))]));LB(v,t,c['aorta'],c['every']-.05,'THE AORTA','',p(*P_A((.013,.235,.03))),RED)
    elif t<c['but']:
        im=longsec(t,0,b,0);wa=halfw(255,0,b,0)[0];q=ss(t,c['back'],c['back']+.2)
        for i in range(4):
            y=130+i*78
            for s in(-1,1):arrow(im,150+s*(wa-31),y,0 if s>0 else math.pi,14+17*b,PCOL,6)
            if q>0:
                for s in(-1,1):arrow(im,150+s*(wa+66),y+38,math.pi if s>0 else 0,(15+17*b)*q,BCOL,6)
        v,p=view(im,*keys(t,[(c['every'],(150,250,1.14)),(c['back'],(150,250,1.24)),(c['but'],(156,250,1.32))]));LB(v,t,c['every']+.02,c['back']-.04,'EVERY HEARTBEAT','PUSHES ON IT',None,GOLD);LB(v,t,c['back'],c['but']-.05,'THE WALL','PUSHES BACK',None,GRN);hud(v,t,c['every']+.1,2.0)
    elif t<c['so1']:
        im=longsec(t,0,b,ss(t,c['but']+.1,c['gone']+.45));v,p=view(im,*keys(t,[(c['but'],(176,250,1.6)),(c['so1'],(204,250,2.5))]));LB(v,t,c['but']+.02,c['so1']-.05,'BUT HIS WALL','HAS GONE WEAK',p(212,300),RED);hud(v,t,-9,2.0)
    elif t<c['wider']:
        a=c['so1'];q=cl((t-a)/(c['wider']-a));n=math.floor((t-a)*RATE);g=.05+.13*min(3,n+ss(ph(t),0,.4)*(1));im=longsec(t,g,b,1.);w1=halfw(255,g,b,1.)[0]
        for i in(-1,0,1):
            for s in(-1,1):arrow(im,150+s*(halfw(255+i*70,g,b,1)[0]-34),255+i*70,0 if s>0 else math.pi,14+20*b,PCOL,6)
        v,p=view(im,*keys(t,[(a,(150,250,1.34)),(c['wider'],(150,250,1.18))]));LB(v,t,a+.02,c['wider']-.05,'WITH EVERY BEAT','IT GIVES A LITTLE',None,RED);hud(v,t,-9,2.0+g*1.7)
    elif t<c['wider2']:
        a=c['wider'];q=ss(t,a+.05,c['wider2']-.05);D=lp(.026,.042,q);im=aortic(D,b*1.3);v,p=view(im,*keys(t,[(a,(156,252,1.16)),(c['wider2'],(158,262,1.62))]));LB(v,t,a+.02,c['wider2']-.05,'THE PIPE','GETS WIDER',None,RED);hud(v,t,-9,D*100+.15*b)
    elif t<c['so2']:
        a=c['wider2'];q=ss(t,a+.25,c['so2']-.4);im,r,T=ring(t,lp(50,92,q),b)
        for i in range(6):
            an=i/6*6.283+.35;L=lp(13,58,q)*(1+.18*b);R=r+T*.5;x,y=150+R*math.cos(an),236+R*math.sin(an)
            for s in(-1,1):arrow(im,x+s*4*-math.sin(an),y+s*4*math.cos(an),an+s*1.5708+s*.16*L/58,L*.62+4,BCOL if q<.45 else (255,140,110),7)
        for i in range(4):an=i/4*6.283+.78;arrow(im,150+(r-29)*math.cos(an),236+(r-29)*math.sin(an),an,22,PCOL,6)
        v,p=view(im,*keys(t,[(a,(150,238,1.42)),(c['so2'],(150,240,1.12))]));LB(v,t,a+.02,c['harder']-.04,'THE WIDER IT GETS','',None,GOLD);LB(v,t,c['harder'],c['so2']-.05,'SAME PRESSURE','PULLS HARDER',None,RED);hud(v,t,-9,lp(2.9,4.4,q)+.12*b)
    elif t<c['usually']:
        a=c['so2'];q=ss(t,a,c['usually']-.1);im=longsec(t,lp(.50,.92,q),b,1.)
        for i in(-1,0,1):
            for s in(-1,1):arrow(im,150+s*(halfw(255+i*62,lp(.5,.92,q),b,1)[0]-40),255+i*62,0 if s>0 else math.pi,18+22*b,PCOL,7)
        v,p=view(im,*keys(t,[(a,(150,250,1.22)),(c['usually'],(150,250,1.12))]));LB(v,t,a+.02,c['usually']-.04,'SO IT STRETCHES','MORE',None,RED);hud(v,t,-9,lp(4.4,5.2,q)+.12*b)
    elif t<c['nott']:
        a=c['usually'];im=mixl(*FACE[1 if .55<t-a<.67 else 0],tv(t));v,p=view(im,*keys(t,[(a,(152,262,1.14)),(c['nott'],(152,256,1.30))]));LB(v,t,a+.04,c['nott']-.05,"IT DOESN'T HURT",'',None,GRN);hud(v,t,-9,5.2+.1*b)
    elif t<c['pulse']:
        a=c['tears'];q=ss(t,a,a+.28);im=longsec(t,1.,b,1.,q);sx,sy=shake(t-a,7);v,p=view(im,*[u+d for u,d in zip(keys(t,[(c['nott'],(176,250,1.30)),(a,(206,250,1.60)),(c['pulse'],(218,250,1.80))]),(sx,sy,0))]);LB(v,t,c['nott']+.02,c['pulse']-.05,'NOT UNTIL','IT TEARS',None,RED);hud(v,t,-9,5.4+.1*b,pain=q)
        if t>a:v=edge(v,(226,40,56))
        v=flash(v,t-a)
    elif t<c['hand']:
        a=c['pulse'];sp=a+.12<t<c['maybe']-.45;im=mixl(*FACE[(2 if sp and int(t*8)%2 else 3)],tv(t));v,p=view(im,*keys(t,[(a,(152,250,1.36)),(c['hand'],(152,262,1.16))]));card(v,t-a-.1,"IT'S ONLY",'MY PULSE',330);LB(v,t,c['maybe'],c['hand']-.04,'MAYBE','',None,GOLD,40)
    elif t<c['us']:
        a=c['hand'];i=[0,1,2,2,3,3,4,5,5,0][bi(t)];im=mixl(*BARE[i],tv(t));handon(im,t,a);v,p=view(im,*keys(t,[(a,(150,230,1.14)),(c['us'],(150,214,1.36))]));bx=card(v,9,"IT'S ONLY",'MY PULSE',330);LB(v,t,a+.02,c['us']-.05,"A HAND CAN'T TELL",'',None,RED,40);cross(v,t-c['cant'],*bx)
    elif t<c['three']:
        a=c['us'];q=ss(t,a-.02,a+.38);im,(cx,cy,r)=axial(t,q,ss(t,a+.40,a+.85));v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['needle'],(152,232,1.24)),(c['three'],(158,248,1.72))]));LB(v,t,a+.02,c['needle']-.05,'AN ULTRASOUND CAN','',None,GRN);LB(v,t,c['needle'],c['rad']-.04,'NO NEEDLE','',None,GRN);LB(v,t,c['rad'],c['three']-.05,'NO NEEDLE','NO RADIATION',None,GRN)
    elif t<c['small']:
        a=c['three'];q=ss(t,a+.15,a+.75);im=usview(t,30,q);v,p=view(im,*keys(t,[(a,(150,210,1.14)),(c['small'],(152,226,1.44))]));hud(v,t,a+.05,3.0,((a+.35,3,'3',AMB),),pb=False);LB(v,t,a+.02,c['aneur']-.04,'3 CM OR MORE?','',None,GOLD);LB(v,t,c['aneur'],c['small']-.05,"IT'S AN ANEURYSM",'',None,RED)
    elif t<c['stops']:
        a=c['small'];im=usview(t,33,1.);v,p=view(im,*keys(t,[(a,(172,214,1.14)),(c['stops'],(176,220,1.22))]));hud(v,t,-9,3.3,((-9,3,'3',AMB),),pb=False);cal(v,t,(c['scan'],c['scan']+.36,c['scan']+.72),170,150);LB(v,t,a+.02,c['scan']-.04,"IF IT'S SMALL",'',None,GRN);LB(v,t,c['scan'],c['stops']-.05,'SCAN IT AGAIN','',None,GRN)
    elif t<c['five']:
        a=c['stops'];k=a+.38;im=tray(t,'burn') if t<k else tray(t,'out',1-ss(t,k,k+.7));sx,sy=shake(t-k,6);v,p=view(im,*[u+d for u,d in zip(keys(t,[(a,(150,226,1.30)),(c['five'],(150,238,1.62))]),(sx,sy,0))]);LB(v,t,a+.02,c['five']-.05,'AND HE STOPS','SMOKING',None,GRN)
    elif t<c['woman']:
        a=c['five'];e=c['plan'];q=ss(t,e+.05,c['woman']-.12)
        if t<e:im=aortic(lp(.045,.055,ss(t,a,a+.45)),b)
        else:
            im=BACK.copy();g=GRA['back'];im[g['m']]=g['im'][g['m']];ar=GRA['art'];k=ar['m'];s_=ss(t,e,e+.25);n=k&(BB>=.62*s_);im[n]=ar['im'][n];n=k&(BB<.62*s_);im[n]=(im[n]*.62+np.array([70,14,30])*.38).astype(np.uint8);ed=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1));im[ed]=(255,150,120);gr=GRA['graft'];y1=lp(170,400,q);n=gr['m']&(Y0<y1);im[n]=gr['im'][n];n=gr['m']&(np.abs(Y0-y1)<2);im[n]=(255,255,240)
        v,p=view(im,*keys(t,[(a,(156,256,1.30)),(e,(158,262,1.62)),(c['woman'],(154,270,1.42))]));hud(v,t,a+.02,lp(4.5,5.5,ss(t,a,a+.45))+.08*b,((c['man']-.35,5.5,'MEN 5.5',AMB),),pb=False);LB(v,t,a+.02,e-.04,'5.5 CM','IN A MAN',None,GOLD);LB(v,t,e,c['woman']-.05,'YOU PLAN','THE REPAIR',None,GRN)
    elif t<c['sudden']:
        a=c['woman'];im=bgd_w();put(im,LADY[1 if .50<t-a<.62 else 0],LADM,150,286+int(1.5*math.sin(t*2.4)),.90);v,p=view(im,*keys(t,[(a,(150,244,1.14)),(c['sudden'],(150,246,1.30))]));q=ss(t,a+.05,c['wfive']+.2);hud(v,t,-9,lp(5.5,5.0,q),((-9 if t<c['wfive'] else 99,5.5,'MEN 5.5',AMB),(c['wfive'],5.0,'WOMEN 5',(255,150,190))),pb=False);LB(v,t,a+.02,c['sudden']-.05,'IN A WOMAN','AT 5 CM',None,(230,90,150))
    elif t<c['still']:
        a=c['sudden'];i=[0,1,2,1][int(t*5)%4];s=SIT[i];im=mixl(s[0],s[1],tv(t));w=(math.sin(t*9)>0) if t>c['emer'] else 0
        k=.62+.30*math.sin(t*11)
        if t>c['belly']-.7:glow(im,178,274,26,k);rings(im,t,178,274,46)
        if t>c['backp']:glow(im,82,262,26,k);rings(im,t+.2,82,262,46)
        if t>c['emer']:im=np.clip(im*(np.array([1.20,.74,.78]) if w else np.array([.76,.80,1.30])),0,255).astype(np.uint8)
        sx,sy=shake(t-a,5);v,p=view(im,*[u+d for u,d in zip(keys(t,[(a,(150,216,1.14)),(c['belly'],(150,204,1.26)),(c['emer'],(146,200,1.30)),(c['still'],(150,216,1.14))]),(sx,sy,0))]);hud(v,t,-9,5.5+.1*b,pain=ss(t,a,a+.25));LB(v,t,a+.02,c['belly']-.03,'SUDDEN PAIN','',None,RED);LB(v,t,c['belly'],c['emer']-.04,'BELLY OR BACK?','',None,RED);LB(v,t,c['emer'],c['still']-.05,"THAT'S AN",'EMERGENCY',None,RED);v=edge(v,(226,40,56)) if int(t*5)%2 else v
    else:
        a=c['still'];im=close(t);m=c['measure'];q=ss(t,m,m+.5)
        if t>=m:
            R=lp(4,64,ss(t,m,m+.2));cx,cy=150,300;U=usview(t,34,ss(t,m+.2,m+.55));D=np.hypot(X0-cx,Y0-cy);k=D<R;S_=np.roll(U,(cy-214,cx-152),(0,1));im[(D<R+7)&(BB<.6)]=(20,14,28);im[k]=S_[k];e=np.abs(D-R)<2.2;im[e]=(110,226,245);im[np.abs(D-R-3)<1]=(12,10,20)
        v,p=view(im,*keys(t,[(a,(152,196,1.50)),(m,(150,214,1.36)),(m+.3,(150,246,1.18)),(LOOP,(150,240,1.16))]));LB(v,t,a+.02,m-.04,'STILL JUMPING','',None,RED);LB(v,t,m,LOOP-.04,'MEASURE THE PIPE','',None,GOLD,46)
    return cuts(v,t,C,[c['deep']+.42,'he71','smoked','deep','aorta','every','but','so1','wider','wider2','so2','usually','nott','pulse','hand','us','three','small','stops','five','woman','sudden','still',LOOP])
_bw=None
def bgd_w():
    global _bw
    if _bw is None:_bw=bgd('1a0a22 2e1236 48204e 663468',8,(110,170,90))
    return _bw.copy()
if __name__=='__main__':main('jumpremote',frame,DUR,sys.argv)
