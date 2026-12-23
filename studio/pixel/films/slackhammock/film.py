"""She leaks when she laughs: the muscle hammock under the bladder. Cafe at dusk, the real pelvis with the hammock slung in it, a live close-up, the friend's other kind."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/slackhammock']
from kit import *
import kit,sec
A_='/home/claude/px/vid/slackhammock/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
C,DUR=cues('slackhammock',dict(leak=('and she leaks',0,-.06),tab=('her friend has',0,-.08),why=('so why',0,-.08),und=('under the bladder',0,-.10),ham=('theres a hammock',0,-.02),mus=('its made',0,-.04),fro=('from the front',0,-.05),back=('back to',0,-.05),pip=('and the pipe',0,-.05),laugh=('when she laughs',0,-.08),push=('her belly',0,-.08),hard=('hard',0,-.10),mom=('at that moment',0,-.06),tight=('tighten',0,-.12),shut=('and help',0,-.05),hers=('hers was',0,-.10),sag=('so it sags',0,-.08),slip=('and a little',0,-.06),stress=('thats stress',0,-.05),fr=('her friend has',1,-.10),sq=('a bladder that',0,-.08),calm=('thats the squeeze',0,.30),but=('but this bladder',0,-.10),isnt=('isnt squeezing',0,.05),train=('so train',0,-.10),teach=('with a trained',0,-.08),mon=('for at least',0,-.08),cough=('and tighten it',0,-.08),just=('just before',0,-.05),cgh=('cough',0,-.02),check=('check a urine',0,-.10),blood=('and blood',0,-.06),all=('or leaking',0,-.08),diff=('that needs',0,-.10),com=('its common',0,-.10),treat=('its treatable',0,-.08),end=('and she doesnt',0,-.08),last=('laughing',0,-.04)),1.15)
c=C;LOOP=DUR-.40;LBL=LB
A3,HER,FRI,TAB,CAFE,TRN,TRB,FC,GH,CUP,TAP=[pk(n) for n in('a3','her','fri','table','cafe','trn','train','faces','gham','cup','tap')]
RT=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];RIM=RT(H,W);RV=RT(VH,VW)
COR=(240,104,84);AQU=(52,190,164);MUS_=(236,176,48);VIO=(160,110,210)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx/w,a/2/w,1-a/2/w)*w;cy=cl(cy/h,b/2/h,1-b/2/h)*h;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def paste(im,a,m,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(RT(H_,W_)[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def spr(im,s,dx=0,dy=0):paste(im,s['im'],s['m'],s['o'][0]+dx,s['o'][1]+dy)
DU=np.random.default_rng(5).uniform(0,1,(40,4))
def dust(im,t,n=24,col=(255,226,170)):
    h,w=im.shape[:2]
    for a,b,q,d in DU[:n]:
        x=int((a*w+t*(6+10*q)+8*math.sin(t*1.3+d*6))%w);y=int((b*h-t*7*(.4+q))%h)
        if math.sin(t*2+d*20)>-.3:im[y:y+1+(q>.7),x]=np.clip(im[y:y+1+(q>.7),x]*.3+np.array(col)*.7,0,255)
# ------------------------------------------------------------------ cafe
LQ=('back','back','mid','fwd','mid','back','mid','fwd')
def lseq(t,o=0):return LQ[int(max(0,t)*9.5+o)%8]
def cafe(t,h,f,jolt=0.):
    im=CAFE['im'].copy();b=round(.8*math.sin(t*2.2));spr(im,FRI[f],-12,b if f in('calm','offer') else 0);spr(im,HER[h],12,round(.8*math.sin(t*2+1)) if h in('stop','calm','smile') else 0);j=-round(5*max(0,math.sin(jolt*math.pi)));spr(im,TAB,0,0)
    if j<0:
        for x,y in TAB['pt'] if 'pt' in TAB else ():
            for i in range(5):a=i*1.3+x;k=jolt;cv2.circle(im,(int(x+(i-2)*6*k+2*math.sin(a)),int(y-4-26*k*(1-k)*(1+.3*math.sin(a*2))*1.6)),1,(120,60,26),-1)
    dust(im,t);return im
def ha(v,q,t,pts):
    """laugh marks: short ticks fanning out from an open mouth"""
    for (x,y,d) in pts:
        X,Y=q(x,y);k=(t*3.2)%1
        for i in range(3):a=math.radians(-34+i*34);r0,r1=20+18*k,30+20*k;p0=(int(X+d*r0*math.cos(a)),int(Y+r0*math.sin(a)));p1=(int(X+d*r1*math.cos(a)),int(Y+r1*math.sin(a)));cv2.line(v,p0,p1,(40,14,30),5);cv2.line(v,p0,p1,(255,232,150),2)
def face(who,n,t,bg,dy=0,amp=0.):
    d=FC[who][n];im=bg.copy();y=int(round(dy+1.2*math.sin(t*2.2)+amp*abs(math.sin(t*15))));m=np.roll(d['m'],y,0);a=np.roll(d['im'],y,0)
    if y>0:m[:y]=False;a[-1:]=d['im'][-1:]
    if y<0:m[y:]=d['m'][-1];a[y:]=d['im'][-1]
    ol=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(18,8,26);im[m]=a[m];return im
def _fb(box,pal):
    im=cv2.resize(CAFE['im'][box[1]:box[3],box[0]:box[2]],(W,H),interpolation=0);im=cv2.GaussianBlur(im,(0,0),8).astype(float)/255;return ramp(np.clip(im.mean(-1)*.9+.03+.04*noise(H,W,14,4),0,.99),hx(pal),.9).astype(np.uint8)
BGH=_fb((0,60,190,390),'12143a 242a62 3e4488 6a5aa0 b07ca0 e8a884 fcd48c');BGF=_fb((230,60,420,390),'101638 203066 345090 5c7cae a09cb0 e0b894 fcdc98')
# ------------------------------------------------------------------ pelvis
def _pb():
    v=.22+.11*N20_+.10*noise(H,W,60,9)+.42*np.exp(-(((X_-120)/110)**2+((Y_-250)/150)**2));im=ramp(np.clip(v,0,.99),hx('080a1e 0e1434 16224e 20346a 2e4c84 42689a'),.9).astype(np.uint8);r=np.random.default_rng(2)
    for _ in range(70):x,y=r.integers(4,W-4),r.integers(4,H-4);im[y,x]=(120,160,200)
    return im
N20_=noise(H,W,22,8);PBG=_pb()
GHO=hx('06102c 0c2450 16427e 2a6cac 54a0d2 98d2ee e0f8ff')
def pelvis(t,s,hi=None,flow=0.,wave=None,ghost=False,dy=0,al=1.,shad=True):
    """one ray-traced state over the deep backdrop; hi = set of part ids that light up"""
    im=PBG.copy();m=s['m'];a=s['im'];sh=np.roll(np.roll(m,9,0),6,1);im[sh]=(im[sh]*.55).astype(np.uint8)
    if ghost:g=(a.astype(float)@np.array([.3,.59,.11]))/255.;a=ramp(np.clip(g*.9,0,.99),GHO,.8).astype(np.uint8)
    if al<1:m=m&(RIM<al)
    im[m]=a[m]
    if hi:
        k=np.isin(s['id'],list(hi))&m;p=.5+.5*math.sin(t*6);im[k]=np.clip(im[k]*(1.12+.12*p)+np.array([26,20,4])*(1+p),0,255).astype(np.uint8);o=cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0;o&=~(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);im[o]=(255,226,120)
    if flow>0:
        P=s['pipe'];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for i in range(7):
            z=((t*.75+i/7)%1);x,y=np.interp(z*L[-1],L,P[:,0]),np.interp(z*L[-1],L,P[:,1]);xi,yi=int(x),int(y)
            if s['id'][min(H-1,yi),min(W-1,xi)]!=1 and z<flow*1.6:cv2.circle(im,(xi,yi),4,(90,40,6),-1);cv2.circle(im,(xi,yi),3,(255,250,200),-1)
    if wave is not None:
        for i in range(4):
            z=wave-i*.15
            if 0<z<1:
                R=70+z*270;d=np.hypot((X_-150)*.85,Y_+60);e=.85*math.sin(math.pi*z);k=(np.abs(d-R)<6-i)&(RIM<e);im[k]=np.clip(im[k]*.3+np.array([255,206,100])*.7,0,255).astype(np.uint8);k=(np.abs(d-R-8)<1.6)&(RIM<e*.8);im[k]=(255,250,214)
    dust(im,t,20,(150,190,240));return im
def tagc(v,s,x,y,col,fg=(20,12,24)):
    w=len(s)*13+14;v[y+2:y+27,x+2:x+w+2]=(8,6,16);v[y:y+25,x:x+w]=col;txt(v,(x+w//2,y+13),s,VT(32),fg,'mm')
def hud(v,t,push,hold,a0=None):
    """PUSH against HOLD"""
    y0=26 if a0 is None else int(lp(-60,26,ss(t,a0,a0+.18)));w,h=212,52;x=29
    if y0<-52:return
    a,b=max(0,y0),y0+h;v[max(0,y0+3):y0+h+3,x+3:x+w+3]=(5,4,12);v[a:b,x:x+w]=(16,14,34);v[a:max(0,y0+2),x:x+w]=(250,240,214)
    for i,(n,val,co) in enumerate((('PUSH',push,(250,150,50)),('HOLD',hold,AQU))):
        y=y0+15+i*23
        if y<10:continue
        txt(v,(x+8,y),n,VT(32),co,'lm');lose=n=='HOLD' and hold<push-.12
        for j in range(12):
            on=val*12>j+.3;xx=x+66+j*12;c_=(co if not lose else (226,60,70)) if on else (44,40,68);v[max(0,y-8):y+8,xx:xx+9]=c_
            if on:v[max(0,y-8):y-6,xx:xx+9]=np.minimum(255,np.array(c_)+60)
def spring(q,f=26,d=8):return 1-math.exp(-q*d)*math.cos(q*f) if q>0 else 0.
def ptr(q,xy):return q(*xy)
# ------------------------------------------------------------------ props
def _cal():
    o=[]
    for n in(1,2,3):
        im=np.zeros((112,96,3),np.uint8);im[:]=(248,240,220);I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((0,0,95,25),fill=(232,96,78));d.text((48,13),'MONTH',font=VT(32),fill=(255,246,226),anchor='mm');d.text((48,64),str(n),font=VT(96) if False else F96,fill=(34,24,60),anchor='mm');d.rectangle((0,0,95,111),outline=(30,20,44),width=2);[d.ellipse((x-3,-4,x+3,6),fill=(60,50,80)) for x in(20,76)];o.append(np.array(I))
    return o
F96=ImageFont.truetype('/home/claude/px/vt.ttf',80);CAL=_cal()
def calendar(v,t,x,y,ts):
    i=sum(t>=a for a in ts)
    if i==0:return
    q=t-ts[i-1];v[y+5:y+117,x+5:x+101]=(v[y+5:y+117,x+5:x+101]*.4).astype(np.uint8);v[y:y+112,x:x+96]=CAL[i-1]
    if q<.2 and i>1:
        h=int(112*(1-q/.2));
        if h>3:v[y:y+h,x:x+96]=cv2.resize(CAL[i-2],(96,h),interpolation=0)
def lab_bg():
    v=.34+.06*noise(H,W,24,3)+.34*np.exp(-(((X_-120)/120)**2+((Y_-190)/150)**2));im=ramp(np.clip(v,0,.99),hx('1a1038 2e1c58 4a307c 6c4c9c 9472b8 bc9cd2'),.9).astype(np.uint8);k=Y_>340;im[k]=ramp(np.clip(.62-.002*(Y_-340)+.05*np.sin(X_/11+2*N20_),0,.99),hx('2a1630 4a284c 70406a 98607e c08a98 e0b4b0'),.9)[k].astype(np.uint8);im[338:341]=(30,14,40);return im
LBG=lab_bg()
PADS=[('BLOOD',(236,190,70),(196,40,52)),('GLUCOSE',(110,200,196),(110,200,196)),('PROTEIN',(228,226,110),(228,226,110)),('CELLS',(238,226,206),(238,226,206)),('NITRITE',(246,238,226),(246,238,226))]
def stick(im,x,y,red=0.,wet=0.):
    """dipstick, top left corner x,y ; five pads"""
    x,y=int(x),int(y);im[y+4:y+262,x+5:x+27]=(im[y+4:y+262,x+5:x+27]*.5).astype(np.uint8);im[y-1:y+261,x-1:x+23]=(28,18,40);im[y:y+260,x:x+22]=(250,248,244);im[y:y+260,x:x+3]=(255,255,255);im[y:y+260,x+19:x+22]=(206,200,214)
    for i,(n,a,b) in enumerate(PADS):
        yy=y+112+i*28;k=red if i==0 else 0;c_=np.array(a)*(1-k)+np.array(b)*k;im[yy-1:yy+19,x+2:x+20]=(70,50,70);p=np.clip(c_[None,None]*(1-.10*wet)+16*N20_[:18,:16,None],0,255);im[yy:yy+18,x+3:x+19]=p.astype(np.uint8);im[yy:yy+2,x+3:x+19]=np.clip(c_+34,0,255)
def cup_scene(t):
    im=LBG.copy();q=t-c['check'];dip=ss(q,.12,.50)-ss(q,.98,1.35);a,m=CUP['cup'];b,mu=CUP['ur'];X0,Y0=30,164;im[356:366,64:206]=(im[356:366,64:206]*.5).astype(np.uint8)
    paste(im,a,m,X0,Y0);paste(im,b,mu&(RT(*mu.shape)<.80),X0,Y0);sx=118+int(56*ss(q,1.0,1.4));sy=lp(-90,14,ss(q,0,.12)) if q<.12 else lp(14,70,dip);bl=ss(t,c['blood']+.02,c['blood']+.40);S_=im.copy();stick(S_,sx,sy,bl,dip)
    if dip>.02:                       # behind the front wall of the cup
        k=np.zeros((H,W),bool);k[Y0:Y0+m.shape[0],X0:X0+m.shape[1]]=mu;k&=Y_>Y0+100;S_[k]=(S_[k]*.45+im[k]*.55).astype(np.uint8)
        k=np.zeros((H,W),bool);k[Y0:Y0+m.shape[0],X0:X0+m.shape[1]]=m;k&=Y_>Y0+206;S_[k]=im[k]
    im=S_;dust(im,t,14);return im,(sx+11,sy+121),bl
def tap_scene(t):
    q=(t-c['all'])/(c['diff']-c['all']);sk=.5+.5*math.cos(q*2*math.pi*.9);v=np.clip(.12+.62*sk*(.55+.45*Y_/H)+.05*N20_,0,.99);im=ramp(v,hx('0a0e30 182054 30408a 5a70b8 9aa4d4 f0c4a4 fce8b4'),.9).astype(np.uint8)
    a=math.pi*(.95-1.0*q*1.1);sx,sy=150-125*math.cos(math.pi*q*1.05),190-120*math.sin(math.pi*min(1,q*1.05))
    cv2.circle(im,(int(sx),int(sy)),24,(255,226,130) if q<.55 else (232,236,250),-1);cv2.circle(im,(int(sx),int(sy)),24,(60,40,70),2)
    if q>=.55:cv2.circle(im,(int(sx+9),int(sy-6)),19,tuple(int(z) for z in im[int(max(0,sy-40)),int(min(W-1,sx+30))]),-1)
    paste(im,TAP['im'],TAP['m'],0,20);x,y=TAP['tip'];y+=20;im[470:,:]=(im[470:,:]*.6).astype(np.uint8)
    z=(t-c['all'])/.30;f=z%1;sec.drip(im,x,y+7+(3*f if f<.45 else 3+230*(f-.45)**1.7),3+3.4*min(1,f*2.4),1)
    e=(z%1)
    if z>1:cv2.ellipse(im,(int(x),462),(int(6+30*e),int(2+7*e)),0,0,360,(240,196,96),1)
    dust(im,t,14);return im
def lens(v,x,y,r,src):
    k=(np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y)<r);v[k]=src[k];cv2.line(v,(int(x+r*.72),int(y+r*.72)),(int(x+r*1.55),int(y+r*1.55)),(30,14,30),15);cv2.line(v,(int(x+r*.74),int(y+r*.74)),(int(x+r*1.53),int(y+r*1.53)),(232,128,60),9);cv2.circle(v,(int(x),int(y)),r+4,(30,14,30),3);cv2.circle(v,(int(x),int(y)),r+1,(250,214,120),5);cv2.ellipse(v,(int(x),int(y)),(r-7,r-7),0,200,250,(255,255,255),2)
def recol(who,n,f):
    d=FC[who][n];a=d['im'].astype(int);hi=np.zeros(a.shape[:2],bool);r,g,b=a[...,0],a[...,1],a[...,2]
    return dict(im=f(a).clip(0,255).astype(np.uint8),m=d['m'])
# four women: scarf colours change, skin stays. Skin is found by the face oval
def tiles():
    o=[]
    for who,n,ch,bgc in(('H','smile',None,(52,44,104)),('F','calm',(2,0,1),(40,84,104)),('F','blink',(1,2,0),(108,60,92)),('H','ask',(1,2,0),(60,92,84))):
        d=FC[who][n];a=d['im'].copy();sc=~(cv2.dilate(d['face'].astype(np.uint8),np.ones((3,3)))>0)
        if ch:a[sc]=a[sc][:,ch]
        im=np.zeros((H,W,3),np.uint8);im[:]=bgc;im[d['m']]=a[d['m']];z=cv2.resize(im[14:490],(135,214),interpolation=cv2.INTER_AREA);o.append(((z//10)*10+4).astype(np.uint8))
    return o
# ------------------------------------------------------------------ the film
def closeup(t):
    """all the live section scenes, returns the frame and its pointer"""
    kw={};hudv=None
    if t<c['hers']:                                         # healthy
        q=t-c['hard'];p=ss(q,0,.22);ti=spring(t-c['tight'],24,9) if t>c['tight'] else .15*ss(t,c['mom'],c['mom']+.3);op=.34*ss(q,.3,.7)*(1-ss(t,c['tight'],c['tight']+.12));kw=dict(push=p*(.94+.06*math.sin(t*9)),ti=cl(ti*1.0),op=op,wave=((q*.95)%1.35),urine=.16*(op>.05),glow=ss(t,c['tight'],c['tight']+.2)-ss(t,c['tight']+.6,c['tight']+1))
        cam=keys(t,[(c['hard'],(150,205,1.14)),(c['mom'],(150,226,1.20)),(c['mom']+.4,(158,286,1.60)),(c['shut'],(156,292,1.68)),(c['shut']+.4,(146,322,2.30)),(c['hers'],(145,326,2.45))]);hudv=(p,lp(.40,1.,cl(ti)))
    elif t<c['fr']:                                         # hers
        q=t-c['slip'];z=(q%1.45);p=ss(z,0,.18)*(1-.75*ss(z,.95,1.35));kw=dict(push=p,g=1,op=.12+.46*p,urine=.25+.9*ss(z,.05,.42) if q<1.45 else .55+.6*ss(z,.05,.3),wave=z*1.15,drop=(z-.30)*2.3 if z>.30 else None)
        cam=keys(t,[(c['slip'],(148,300,1.30)),(c['slip']+.45,(142,352,1.62)),(c['stress'],(144,350,1.56)),(c['stress']+.45,(150,290,1.16)),(c['fr'],(150,290,1.20))]);hudv=(.25+.75*p,.30)
    elif t<c['but']:                                        # the friend's
        q=t-c['sq'];k=ss(t,c['calm'],c['calm']+.75);b=(1-k)*(.35+.65*abs(math.sin(q*4.2+.5)));kw=dict(q=cl(b),op=.9*cl(b*1.2-.15)*(1-k),urine=ss(q,.2,.7)*1.05*(1-k),beads=cl((t-c['calm']+.28)/.95) if t>c['calm']-.28 else None,calm=k,ti=.2);cam=keys(t,[(c['sq'],(150,215,1.30)),(c['sq']+.5,(150,225,1.14)),(c['calm'],(150,215,1.18)),(c['but'],(150,190,1.40))])
    elif t<c['train']:                                      # hers, already calm: beads change nothing
        kw=dict(g=1,op=.22,urine=.12,beads=cl((t-c['but'])/.95+.25));cam=keys(t,[(c['but'],(150,215,1.14)),(c['train'],(150,232,1.22))])
    else:                                                   # tighten, then cough
        ti=spring(t-c['cough']-.12,24,9);z=t-c['cgh'];p=ss(z,0,.12)*(1-ss(z,.34,.55)) ;kw=dict(push=p,ti=cl(ti),op=0,wave=z*1.9 if z>0 else None,fat=1.18,glow=ss(t,c['cough']+.1,c['cough']+.3)*(1-ss(t,c['just'],c['just']+.3)));cam=keys(t,[(c['cough'],(152,290,1.55)),(c['just'],(152,292,1.62)),(c['just']+.35,(150,240,1.20)),(c['check'],(150,240,1.16))]);hudv=(p,lp(.6,1.,cl(ti)))
    im=sec.draw(t,**kw);dust(im,t,16,(170,150,230));s=shake(t-c['cgh'],4) if t>c['cough'] else shake(t-c['hard'],4) if t<c['hers'] else (0,0);v,q=viewL(im,cam[0]+s[0],cam[1]+s[1],cam[2]);return v,q,hudv
def xs(t,t0,t1,n):return int(cl((t-t0)/(t1-t0))*(n-1)+.5)
def frame(t):
    t=float(t)
    if t<c['tab'] or t>=LOOP:
        T=t if t<LOOP else 0.
        if T<c['leak']+.05:h,f=lseq(T),lseq(T,3);im=cafe(T,h,f,cl(T/.42) if T<.42 else 0);sx,sy=shake(T-.02,3)
        else:h='stop';f=lseq(T,3) if T<c['leak']+.40 else 'calm';im=cafe(T,h,f);sx=sy=0
        z=keys(T,[(0,(208,262,.94)),(.20,(208,262,.98)),(c['leak']-.05,(208,262,.98)),(c['leak']+.16,(135,240,2.05)),(c['tab'],(135,236,2.2))])
        if c['leak']+.42<T:                              # cut to her face
            v,q=viewL(face('H','stop',T,BGH),lp(150,158,ss(T,1.6,2.1)),178,lp(1.16,1.24,ss(T,1.6,2.1)))
        else:
            v,q=viewL(im,z[0]+sx,z[1]+sy,z[2])
            if T<c['leak']:ha(v,q,T,((HER[h]['pt'][0][0]+20,HER[h]['pt'][0][1]-4,1),(FRI[f]['pt'][0][0]-20,FRI[f]['pt'][0][1]-4,-1)))
        LBL(v,T,.04,c['leak']-.04,'SHE LAUGHS','AT A JOKE',None,GOLD);LBL(v,T,c['leak'],c['tab']-.04,'AND SHE LEAKS','',None,RED)
    elif t<c['und']:
        if t<c['why']:
            im=cafe(t,'stop','offer' if t>c['tab']+.12 else 'calm');p=FRI['offer']['pt'][1];p=(p[0]-12,p[1]);z=keys(t,[(c['tab'],(230,250,1.5)),(c['tab']+.4,(p[0]+22,p[1]-18,2.5)),(c['why'],(p[0]+14,p[1]-14,2.8))]);v,q=viewL(im,*z);LBL(v,t,c['tab'],c['why']-.04,'HER FRIEND HAS','A TABLET FOR THAT',q(p[0],p[1]+4) if t>c['tab']+.35 else None,MUS_)
        else:
            n='blink' if .55<t-c['why']<.67 else 'ask';v,q=viewL(face('H',n,t,BGH),160,lp(182,176,ss(t,c['why'],c['und'])),lp(1.12,1.34,ss(t,c['why'],c['und'])));LBL(v,t,c['why'],c['und']-.04,"SO WHY WON'T IT",'WORK FOR HER?',None,RED)
    elif t<c['laugh']:
        if t<c['ham']:s=A3['off'];hi={5}
        elif t<c['mus']+.1:s=A3['grow'][xs(t,c['ham']+.05,c['ham']+.62,9)];hi={1}
        else:s=A3['grow'][-1];hi={1} if t<c['fro'] else {4} if t<c['back'] else {3} if t<c['pip'] else {2}
        im=pelvis(t,s,hi,flow=ss(t,c['pip']+.2,c['pip']+1.0));B_=s['pipe'][0];w=1.3*math.sin(t*1.4)
        pu,co,pp=A3['off']['pub'],A3['off']['coc'],s['pipe'][3]
        z=keys(t,[(c['und'],(130,215,2.2)),(c['und']+.45,(140,235,1.45)),(c['ham']+.1,(150,262,1.14)),(c['mus'],(160,300,1.5)),(c['fro'],(170,300,1.6)),(c['fro']+.35,(100,270,1.75)),(c['back'],(100,272,1.8)),(c['back']+.5,(215,262,1.75)),(c['pip'],(218,262,1.8)),(c['pip']+.5,(135,300,1.65)),(c['laugh'],(135,316,1.9))]);v,q=viewL(im,z[0]+w,z[1],z[2]);l=s['line']
        LBL(v,t,c['und'],c['ham']-.04,'UNDER THE BLADDER','',None,GOLD);LBL(v,t,c['ham'],c['mus']-.04,"THERE'S A HAMMOCK",'',None,RED);LBL(v,t,c['mus'],c['fro']-.04,"IT'S MADE",'OF MUSCLE',None,RED);LBL(v,t,c['fro'],c['back']-.04,'FROM THE FRONT','OF THE PELVIS',q(pu[0]+6,pu[1]+4) if t>c['fro']+.35 else None,GOLD);LBL(v,t,c['back'],c['pip']-.04,'BACK TO','THE TAILBONE',q(*co) if t>c['back']+.45 else None,GOLD);LBL(v,t,c['pip'],c['laugh']-.04,'THE PIPE RUNS','DOWN THROUGH IT',None,BLU)
    elif t<c['push']:
        n='laugh' if int((t-c['laugh'])*8)%2==0 else 'laugh2';v,q=viewL(face('H',n,t,BGH,0,5),152,190,1.16);LBL(v,t,c['laugh'],c['push']-.04,'WHEN SHE LAUGHS','',None,GOLD)
    elif t<c['hard']:
        q0=t-c['push'];z=(q0*1.05)%1.3;p=ss(z,.35,.6);s=A3['tight'][0] if p>.5 else A3['grow'][-1];im=pelvis(t,s,None,wave=z);cam=keys(t,[(c['push'],(150,190,1.13)),(c['hard'],(140,245,1.34))]);v,q=viewL(im,cam[0],cam[1]+2*math.sin(t*30)*p*(1-ss(z,.6,.8)),cam[2]);hud(v,t,.12+.55*p,.40,c['push']);LBL(v,t,c['push'],c['hard']-.04,'HER BELLY PUSHES','ON THE BLADDER',None,GOLD)
    elif t<c['hers']:
        v,q,h=closeup(t);hud(v,t,h[0],h[1]);LBL(v,t,c['hard'],c['mom']-.04,'HARD','AND ALL AT ONCE',None,RED);LBL(v,t,c['mom'],c['shut']-.04,'THE HAMMOCK','SHOULD TIGHTEN',q(*sec.px(17,-10)) if t>c['mom']+.4 else None,AQU);LBL(v,t,c['shut'],c['hers']-.04,'IT HELPS HOLD','THE PIPE SHUT',None,AQU)
    elif t<c['sag']:
        n=xs(t,c['hers']+.05,c['sag']-.12,9);g=GH[n]['im'].copy();dust(g,t,26);z=keys(t,[(c['hers'],(210,260,1.12)),(c['sag'],(206,268,1.30))]);b=3*math.sin((t-c['hers'])*26)*math.exp(-((t-c['hers'])%.45)*8);v,q=viewL(g,z[0],z[1]+b,z[2]);LBL(v,t,c['hers'],c['sag']-.04,'STRETCHED','BY CHILDBIRTH',None,RED)
    elif t<c['slip']:
        n=xs(t,c['sag'],c['sag']+.42,4);s=A3['slack'][n];im=pelvis(t,s,{1});v,q=viewL(im,145,lp(280,300,ss(t,c['sag'],c['slip'])),lp(1.2,1.42,ss(t,c['sag'],c['slip'])));hud(v,t,.2,lp(.40,.25,n/3));LBL(v,t,c['sag'],c['slip']-.04,'SO IT SAGS','',None,RED)
    elif t<c['fr']:
        v,q,h=closeup(t);hud(v,t,*h);LBL(v,t,c['slip'],c['stress']-.04,'A LITTLE','SLIPS OUT',None,RED,88);LBL(v,t,c['stress'],c['fr']-.04,'STRESS','INCONTINENCE',None,RED,88)
    elif t<c['sq']:
        k=ss(t,c['fr'],c['sq']);v,q=viewL(face('F','urge',t,BGF,0,1.5),146,180,lp(1.14,1.26,k));LBL(v,t,c['fr'],c['sq']-.04,'HER FRIEND HAS','THE OTHER KIND',None,MUS_)
    elif t<c['train']:
        v,q,h=closeup(t)
        if t<c['but']:tagc(v,'FRIEND',24,28,MUS_);LBL(v,t,c['sq'],c['calm']-.34,'THIS BLADDER','SQUEEZES EARLY',None,MUS_);LBL(v,t,c['calm']-.30,c['but']-.04,'A TABLET CAN','CALM THAT SQUEEZE',None,BLU)
        else:
            tagc(v,'HERS',24,28,COR);LBL(v,t,c['but'],c['train']-.04,"THIS ONE ISN'T",'SQUEEZING',None,RED);k=t-c['isnt']
            if k>-.25:
                b=card(v,k+.25,'BLADDER PILLS','FOR HER LEAK?',118)
                if k>.12:cross(v,k-.12,*b)
    elif t<c['cough']:
        if t<c['teach']:
            s=A3['slack'][3] if t<c['train']+.25 else A3['train'][xs(t,c['train']+.25,c['teach'],3)];v,q=viewL(pelvis(t,s,{1}),146,290,lp(1.3,1.42,ss(t,c['train'],c['teach'])));hud(v,t,.12,.25,c['train']);LBL(v,t,c['train'],c['teach']-.04,'SO TRAIN','THE HAMMOCK',None,AQU)
        elif t<c['mon']:
            im=TRB['im'].copy();n=int((t-c['teach'])*4.2)%2;b=round(math.sin(t*2.4));spr(im,TRN[1 if t>c['teach']+.45 else 0],0,b);spr(im,TRN[2+n],0,-b);dust(im,t);z=lp(1.0,1.10,ss(t,c['teach'],c['mon']));v,q=viewL(im,225,262,z);LBL(v,t,c['teach'],c['mon']-.04,'WITH A TRAINED','TEACHER',None,AQU)
        else:
            u=cl((t-c['mon']-.05)/(c['cough']-c['mon']-.25));s=A3['train'][int(u*5+.5)];v,q=viewL(pelvis(t,s,{1}),146,250,1.14);hud(v,t,.12,lp(.25,1.,u));d=(c['cough']-c['mon'])/3.4;calendar(v,t,152,92,(c['mon'],c['mon']+d,c['mon']+2*d));LBL(v,t,c['mon'],c['cough']-.04,'FOR AT LEAST','3 MONTHS',None,AQU)
    elif t<c['check']:
        v,q,h=closeup(t);hud(v,t,*h);LBL(v,t,c['cough'],c['just']-.04,'TIGHTEN IT','',q(*sec.px(17,-9)),AQU);LBL(v,t,c['just'],c['check']-.04,'JUST BEFORE','YOU COUGH',None,GOLD)
    elif t<c['all']:
        im,p,bl=cup_scene(t);z=keys(t,[(c['check'],(140,236,1.14)),(c['blood'],(150,236,1.18)),(c['blood']+.35,(p[0]-20,p[1]+40,1.75)),(c['all'],(p[0]-20,p[1]+40,1.85))]);v,q=viewL(im,*z);LBL(v,t,c['check'],c['blood']-.04,'CHECK A URINE','SAMPLE FIRST',None,GOLD);LBL(v,t,c['blood'],c['all']-.04,'BLOOD IN IT?','',q(p[0]-12,p[1]) if t>c['blood']+.4 else None,RED)
    elif t<c['diff']:
        im=tap_scene(t);v,q=viewL(im,140,270,lp(1.14,1.24,ss(t,c['all'],c['diff'])));LBL(v,t,c['all'],c['diff']-.04,'OR LEAKING','ALL DAY LONG?',None,RED)
    elif t<c['com']:
        k=(t-c['diff'])/(c['com']-c['diff']);s=A3['grow'][-1];a=pelvis(t,s,ghost=True);b=pelvis(t,s);v,q=viewL(a,150,230,1.14);x=lp(96,176,.5-.5*math.cos(k*math.pi*1.5));y=lp(230,120,k)+14*math.sin(k*7);s2,_=viewL(b,q(0,0)[0]*0+150+(x-135)/1.14*.38,230+(y-240)/1.14*.38,1.14*1.62);lens(v,x,y,56,s2);LBL(v,t,c['diff'],c['com']-.04,'THAT NEEDS A','DIFFERENT SEARCH',None,VIO)
    elif t<c['treat']:
        v=np.zeros((VH,VW,3),np.uint8);v[:]=(20,12,34);k=t-c['com']
        for i,a in enumerate(TILES):
            if k>i*.09:
                x,y=(i%2)*135,14+(i//2)*216;o=int(20*(1-ss(k,i*.09,i*.09+.14)));b=int(round(1.5*math.sin(t*3+i*1.7)));z=np.roll(a,b,0);y2=y+o;v[y2:y2+214,x+2:x+133]=z[:,2:133];cv2.rectangle(v,(x+1,y2),(x+133,y2+213),(250,232,196),2)
        LBL(v,t,c['com'],c['treat']-.04,"IT'S COMMON",'',None,GOLD)
    elif t<c['end']:
        n=min(3,int(max(0,(t-c['treat']-.10)/.07)));s=A3['tight'][n];v,q=viewL(pelvis(t,s,{1}),146,268,lp(1.32,1.2,ss(t,c['treat'],c['end'])));hud(v,t,.2,lp(.5,1.,n/3));LBL(v,t,c['treat'],c['end']-.04,"IT'S TREATABLE",'',None,AQU)
    else:
        T=t-c['end'];h=lseq(T+.45) if t>c['last']-.45 else 'smile';f=lseq(T,3);im=cafe(t,h,f);z=keys(t,[(c['end'],(150,250,1.9)),(c['last']-.35,(208,262,.98)),(LOOP,(208,262,.94))]);v,q=viewL(im,*z)
        if t>c['last']-.40:ha(v,q,t,((HER[h]['pt'][0][0]+20,HER[h]['pt'][0][1]-4,1),(FRI[f]['pt'][0][0]-20,FRI[f]['pt'][0][1]-4,-1)))
        # the hammock works while she laughs
        k=ss(t,c['end']+.10,c['end']+.35)*(1-ss(t,LOOP-.22,LOOP))
        if k>.03:
            n=min(3,int(max(0,(t-c['last']+.62)/.06)));s=A3['tight'][n] if t>c['last']-.62 else A3['grow'][-1];w,_=viewL(pelvis(t,s,wave=((t-c['last']+.45)*1.2)%1.3 if t>c['last']-.45 else None),142,262,1.12);r=int(64*k);sm=cv2.resize(w[66:66+300],(150,167),interpolation=0);x,y=136,92;yy,xx=np.mgrid[y-r:y+r+1,x-r:x+r+1];m=(np.hypot(xx-x,yy-y)<=r)&(xx<VW)&(yy>=0);sy_,sx_=np.clip(yy-y+88,0,166),np.clip(xx-x+72,0,149);v[yy[m],xx[m]]=sm[sy_[m],sx_[m]];cv2.circle(v,(x,y),r+3,(24,10,30),2);cv2.circle(v,(x,y),r,(250,214,120),3)
        LBL(v,t,c['end'],LOOP-.04,"SHE DOESN'T HAVE",'TO STOP LAUGHING',None,AQU)
    return cuts(v,t,C,['tab','why','und','laugh','push','hard','hers','sag','slip','fr','sq','but','train','teach','mon','cough','check','all','diff','com','treat','end'])
TILES=tiles()
if __name__=='__main__':main('slackhammock',frame,DUR,sys.argv)
