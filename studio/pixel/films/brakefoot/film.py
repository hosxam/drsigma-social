"""brakefoot: a calming pill leans on the brain's own brake. Tonight it helps; every night, her own foot lets go."""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/brakefoot"]
from kit import *
import kit
from facepe import paint as fpaint
V_='/home/claude/px/vid/brakefoot/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
C,DUR=cues('brakefoot',dict(lets=('lets go',0,-.05),chest=('of her chest',0,0),so=('so why',0,-.08),give=('give her',0,-.05),every=('every night',0,0),brain=('in her brain',0,-.10),alarm=('theres an',0,-.08),brake=('and theres',0,-.03),pill=('the pill',0,-.08),benzo=('benzodiazepine',0,-.05),leans=('leans on',0,-.02),goes=('goes quiet',0,0),fast=('its fast',0,-.10),relief=('the relief',0,-.05),
 adapt=('but the brain',0,-.10),night=('night after',0,-.05),some=('something else',0,-.05),stops=('so it',0,-.05),then=('then one',0,-.10),runs=('she runs',0,-.05),nofoot=('no foot',0,-.08),heart=('her heart',0,-.08),sleep=('she cant',0,-.10),thinks=('and she',0,-.08),see=('you see',0,-.05),but=('but that',0,-.02),wd=('withdrawal',0,-.05),keep=('so keep',0,-.10),short=('and keep',0,-.04),panic=('in panic',0,.10),start=('dont start',0,-.03),
 long=('for the long',0,-.08),cbt=('called',0,-.05),re=('it retrains',0,-.05),ssri=('or an',0,-.10),slow=('thats slower',0,-.04),weeks=('give it a',0,-.06),already=('already',0,-.02),dont=('dont stop',0,-.10),down=('come down',0,-.08),doc=('with a',0,-.06),tonight=('tonight',0,-.12),plan=('but the plan',0,-.05),back=('give it back',0,-.05)),tail=1.25)
c=C;LOOP=round(DUR-.42,3);TL=np.tile(B8+.5,(90,80));VT_=(150,116,214);GR=(24,150,104);AM=(214,140,30);BLU2=(60,140,220)
def kf(t,K):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def add(L):
    """weighted sum of light layers"""
    o=np.zeros(L[0][0].shape,np.float32)
    for a,w in L:
        o+=a.astype(np.float32)*np.array(w,np.float32)
    return np.clip(o,0,255).astype(np.uint8)
# ---------------------------------------------------------------- score
AK=[(0,6),(c['leans']+.12,6),(c['goes']+.1,1),(c['nofoot'],1),(c['nofoot']+.25,8),(c['long'],8),(c['re'],7),(c['ssri'],5),(c['weeks'],4.6),(c['already']-.05,2.6),(c['already'],2),(c['tonight'],1.4),(DUR,1)]
BK_=[(0,5),(c['night'],5),(c['some'],3.9),(c['stops'],2.8),(c['then'],1),(c['long'],1),(c['re'],1.6),(c['ssri'],3),(c['already']-.05,5),(c['already'],1),(c['down'],1.4),(c['tonight']-.1,4.2),(c['plan'],4.6),(c['back']+.5,8),(DUR,8)]
alarm=lambda t:kf(t,AK);own=lambda t:kf(t,BK_)
def bar(v,x,y,w,val,col,t0q=1.):
    n=8;s=(w-12)/n
    for i in range(n):
        a=int(x+6+i*s);k=cl(val-i);v[y:y+8,a:a+int(s)-2]=(34,40,56)
        if k>.05:v[y+8-max(2,int(8*k)):y+8,a:a+int(s)-2]=col
def hud(v,t,t0=0.):
    y=int(lp(-60,22,ss(t,t0,t0+.18)));A=alarm(t);B=own(t)
    for x,w,nm,val,col in((8,112,'ALARM',A,(236,60,54) if A>4.5 else (240,170,50) if A>2.2 else (70,206,150)),(126,136,'HER BRAKE',B,(178,142,240) if B>2.6 else (240,170,50))):
        a,b=max(0,y),max(0,y+46)
        if b<=a:continue
        v[a+3:b+3,x+3:x+w+3]=(v[a+3:b+3,x+3:x+w+3]*.35).astype(np.uint8);v[a:b,x:x+w]=(150,164,172);v[a+1:b-1 if b>1 else b,x+1:x+w-1]=(14,14,28)
        if y>=0:v[y+1:y+3,x+1:x+w-1]=col;txt(v,(x+8,y+3),nm,VT(32),(246,240,226));bar(v,x+2,y+34,w-4,val,col)
# ---------------------------------------------------------------- night sky and the moon
NIGHT=hx('060a20 0a1230 101c46 182a60 24407e 345a9c')
def moon(im,x,y,r,ph,sky=None):
    """ph 0..1: new, waxing, full, waning"""
    d=np.hypot(X_[:im.shape[0],:im.shape[1]]-x,Y_[:im.shape[0],:im.shape[1]]-y) if im.shape[0]<=H else None;k=d<r;u=(X_[:im.shape[0],:im.shape[1]]-x)/r;w=np.sqrt(np.clip(1-((Y_[:im.shape[0],:im.shape[1]]-y)/r)**2,0,1));f=math.cos(2*math.pi*ph);lit=(u>f*w) if ph<.5 else (u<-f*w);im[k]=(40,48,84);z=k&lit;im[z]=(248,242,214);q=z&((np.hypot(u+.3,(Y_[:im.shape[0],:im.shape[1]]-y)/r+.2)<.22)|(np.hypot(u-.25,(Y_[:im.shape[0],:im.shape[1]]-y)/r-.35)<.16));im[q]=(216,206,176)
def skyin(im,m,t,x,y,r,ph,dr=0):
    k=m;g=np.clip(((Y_-y+70)/150.)*5+TL[:H,:W]*.9,0,5).astype(int);q=np.zeros_like(im);q[k]=NIGHT[g][k];rr=np.random.default_rng(6)
    ys,xs=np.nonzero(k)
    for i in range(18):
        j=rr.integers(len(ys))
        if math.sin(t*rr.uniform(1,3)+i)>-.3:q[ys[j],xs[j]]=(226,234,255)
    moon(q,x,y,r,ph);im[k]=q[k]
# ---------------------------------------------------------------- the brake room
MA=pk('mach');PT=MA['pt']
PEDL=[{k:p[k].astype(np.float32) for k in('n','r','w')} for p in MA['ped']];MOON=[p['moon'] for p in MA['ped']];GONG=MA['ped'][0]['gong'];GX,GY=PT['gong'];PIN=PT['pad'][0]
def pasteL(im,s,wt,dx,dy,ang=0.,piv=(0,0),al=1.,shade=0.,sc=1.):
    """light-layered sprite, turned about a world point, then moved"""
    ox,oy=s['o'];A=cv2.getRotationMatrix2D((piv[0]-ox,piv[1]-oy),ang,sc);A[0,2]+=ox+dx;A[1,2]+=oy+dy;S=(W,H);m=cv2.warpAffine(s['m'].astype(np.uint8),A,S,flags=0)>0;a=cv2.warpAffine(s['lit'](wt),A,S,flags=0)
    if al<1:m&=TL[:H,:W]<al
    if shade:z=np.roll(np.roll(m,9,0),-9,1)&~m;im[z]=(im[z]*(1-shade)).astype(np.uint8)
    im[m]=a[m];return m
def mk(s):
    s=dict(s);L={k:s[k] for k in('n','r','w')}
    def lit(w,cache={}):
        key=(id(s),)+tuple(round(x*20) for x in w)
        if key not in cache:cache[key]=add([(L[k],x) for k,x in zip('nrw',w)])
        return cache[key]
    s['lit']=lit;return s
LEG=mk(MA['leg'][0]);BOOT=mk(MA['boot']);HAM=mk(MA['ham'])
def rings(im,x,y,t,on,R=190,n=4,col=(255,90,70),mask=None,r0=58,w=2.2):
    if on<=0:return
    d=np.hypot(X_-x,Y_-y)
    for i in range(n):
        p=((t*1.05+i/n))%1;r=r0+(R-r0)*p;k=(np.abs(d-r)<w)&(TL[:H,:W]<on*(1-p)**.7)
        if mask is not None:k&=mask
        im[k]=np.clip(im[k]*.35+np.array(col)*.75,0,255).astype(np.uint8)
def dust(im,t,n=20,col=(200,170,190),s=1):
    r=np.random.default_rng(s)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-8,8))%W,(r.uniform(0,H)-t*r.uniform(3,10))%H;im[int(y),int(x)]=col
def room(t,press,ring,lift=0.,boot=None,bal=1.,ph=.5,leg=1.,bdx=(0,0)):
    """press 0..1, ring 0..1, lift = px her foot hangs off the pedal, boot = px the pill's foot is away (None = no boot)"""
    k=cl(press)*10;i=int(round(k));p=PEDL[i];pul=.5+.5*math.sin(t*2*math.pi*1.05);q=(1-ring);wt=(round((.86+.16*q)*20)/20,round((ring*(.62+.22*pul)+.06)*20)/20,round((.50+.22*q)*20)/20)
    im=np.clip(p['n']*wt[0]+p['r']*wt[1]+p['w']*wt[2],0,255).astype(np.uint8)
    if q>.5:im=np.clip(im*np.array([.90,.98,1.10]),0,255).astype(np.uint8)
    skyin(im,MOON[i],t,PT['port'][0]+1,PT['port'][1],15,ph)
    if ring>.3:       # the gong trembles
        dx=int(round(1.2*math.sin(t*71)*ring));dy=int(round(1.0*math.cos(t*59)*ring));y0,y1,x0,x1=74,206,46,176;g=GONG[y0:y1,x0:x1]&~MA['ped'][i]['front'][y0:y1,x0:x1];s=im[y0:y1,x0:x1].copy();g2=np.roll(np.roll(g,dy,0),dx,1)&~MA['ped'][i]['front'][y0:y1,x0:x1];s2=np.roll(np.roll(s,dy,0),dx,1);im[y0:y1,x0:x1][g2]=s2[g2]
    a=-24+(26*abs(math.sin(t*2*math.pi*4.6)))*ring if ring>.05 else -30;pasteL(im,HAM,wt,-2,-4,a,PT['ham'],shade=.35)
    fr=~MA['ped'][i]['front'];rings(im,GX,GY,t,ring*.95,mask=None)
    dx,dy=PT['pad'][i][0]-PIN[0],PT['pad'][i][1]-PIN[1];an=11.*press;u=(.77,-.64)
    if boot is not None:pasteL(im,BOOT,wt,dx+u[0]*boot*.45+bdx[0],dy-boot+bdx[1],an*.6*(boot<6),PIN,bal,.30)
    if leg>0:pasteL(im,LEG,wt,dx*(1 if lift<4 else .3)+u[0]*lift+lp(150,0,leg),dy+u[1]*lift*.75+1.2*math.sin(t*2.1),an*(1 if lift<4 else 0)-lift*.22,PIN,1.,.30)
    dust(im,t);return im
# ---------------------------------------------------------------- her bedroom
BD=pk('bed');RD,BL=np.array((1.0,.25,.19)),np.array((.66,.70,.84))
def bed(L,t,calm=0.,amp=1.,ph=.5,near=False):
    pul=.5+.5*math.sin(t*2*math.pi*1.0);tint=(RD*(.72+.20*pul*amp))*(1-calm)+BL*.95*calm;im=np.clip(L['n']*np.float32(1.)+L['a']*tint.astype(np.float32)+L['m']*np.float32(.8),0,255).astype(np.uint8);b=L['bulb'];x,y=L['pt']['bulb'];g=np.clip(1-np.hypot(X_-x,Y_-y)/(60 if near else 30),0,1);col=np.array((255,190,170))*(1-calm)+np.array((206,232,255))*calm;im[b]=np.clip(im[b]*(1-g[b][:,None]*.7)+col*g[b][:,None]*.8,0,255).astype(np.uint8)
    a=L['sky']
    if a.any():(x0,_),(x1,_)=L['pt']['win'];skyin(im,a,t,(x0+x1)/2-(16 if not near else 8),84 if not near else -40,12,ph)
    return im
def strap(im,x,y,t,k):
    """the tight band of fear round her chest: rings that close in, then open and go"""
    d=np.hypot(X_-x,(Y_-y)*1.15)
    for i in range(3):
        r=(24+13*i+2.5*math.sin(t*7+i))*(1+1.9*k);z=(np.abs(d-r)<2.0)&(TL[:H,:W]<(1-k)*1.05-.12*i);im[z]=np.clip(im[z]*.3+np.array((255,110,84))*.8,0,255).astype(np.uint8)
# ---------------------------------------------------------------- palm
HN=pk('hand');HX,HY=0,-20
def tabspr(r):
    n=int(r*2+5);y,x=np.mgrid[0:n,0:n]-n/2+.5;d=np.hypot(x,y)/r;m=d<1;v=.62-.26*(x+y)/r/1.4-.35*np.clip(d-.82,0,1)*3;g=np.abs(x*math.cos(.5)+y*math.sin(.5));v=v-.38*(g<1.6)+.16*((g>=1.6)&(g<3));b=np.tile(B8,(n//8+1,n//8+1))[:n,:n];P=hx('3a4058 6a7290 9aa2bc c0c8da dce2ec f0f3f8 ffffff');im=P[np.clip(np.floor(np.clip(v,0,.99)*7+b*.8),0,6).astype(int)].astype(np.uint8);im[(d>=.90)&m]=(40,40,62);return im,m
TBS=tabspr(23)
def bback():
    L=BD['near'][0];o={}
    for n,cc in(('r',RD*.8),('b',BL*.9)):
        a=np.clip(L['n']*.8+L['a']*cc+L['m']*.5,0,255);a=cv2.GaussianBlur(a.astype(np.float32),(0,0),7)*.62;o[n]=np.clip(np.floor(a/12+TL[:H,:W,None]*.95)*12,0,255).astype(np.uint8)
    return o
PB=bback()
def palm(t,sh,calm):
    im=cv2.addWeighted(PB['r'],1-calm,PB['b'],calm,0);d=HN[int(round(cl(sh)*5))];g=np.array((1.0,.60,.54))*(1-calm)+np.array((.80,.92,1.12))*calm;a=np.clip(d['im']*g,0,255).astype(np.uint8);m=d['m'];jy=1.6*math.sin(t*5);X0,Y0=-15,int(8+jy);h,w=m.shape
    s=np.zeros((H,W),bool);A=np.zeros((H,W,3),np.uint8);y1=min(H,Y0+h);s[Y0:y1]=m[:y1-Y0,-X0:-X0+W];A[Y0:y1]=a[:y1-Y0,-X0:-X0+W];z=np.roll(np.roll(s,12,0),-12,1)&~s;im[z]=(im[z]*.5).astype(np.uint8);im[s]=A[s]
    # the tablet lies in the hollow of the palm; closing fingers cover it
    f=np.zeros((H,W),np.uint8)
    if sh>.05:
        for q in range(1,6):cv2.polylines(f,[np.round(np.array(d['jp'][q])+[X0,Y0]).astype(np.int32)[1:]],False,1,24)
    ti,tm=TBS;px,py=int(152+X0),int(251+Y0);n=len(tm);r=np.s_[py-n//2:py-n//2+n,px-n//2:px-n//2+n];o=np.roll(np.roll(tm,4,0),-3,1);k=o&(f[r]==0);im[r][k]=(im[r][k]*.45).astype(np.uint8);k=tm&(f[r]==0)&(sh<.93);im[r][k]=np.clip(ti*(g*.7+.32),0,255).astype(np.uint8)[k];return im
# ---------------------------------------------------------------- head, face, heart
HD=pk('head');GHP=hx('0a0820 14103a 221c58 342c7c 4c42a0 6c62c0 9890de ccc6f4')
def headim(t,k):
    """k: the scarf and face turn to glass, the brain lights up"""
    im=HBG.copy();m=HD['m'];a=HD['im'];im[dil(m)&~m]=(10,6,20);im[m]=a[m];z=m&(TL[:H,:W]<k);g=ramp(np.clip(HD['v']*.85,0,.99),GHP,.9);im[z]=g[z];b=HD['bm'];q=dil(b)&(TL[:H,:W]<k);im[q]=(16,6,24);q=b&(TL[:H,:W]<k);im[q]=HD['bi'][q]
    if k>.6:rings(im,HD['c'][0]+4,HD['c'][1]+14,t,.8,90,3,r0=6)
    dust(im,t,18,(170,160,230));return im
HBG=bgd('0a0818 140e2a 20163e 302054 44306e 5c4488',5,(150,220,120))
FC=pk('face');FBK=bgd('140812 240e1c 3a1428 541c34 742a40 943c4c',8,(150,230,150));FBB=bgd('060c1c 0a1630 122448 1c3664 2a4e84 3e6ca6',8,(150,230,150))
@functools.lru_cache(40) if 0 else (lambda f:f)
def face(o,w,gx,gy,sm=0.,calm=0.):
    key=(round(o,2),round(w,2),round(gx,2),round(gy,2),round(sm,2),round(calm,1))
    if key not in _F:
        a=fpaint(FC['im'],FC['P'],FC['face'],o,w,(gx,gy),1,0,sm,0,.15);g=np.array((1.04,.72,.70))*(1-calm)+np.array((.86,.94,1.06))*calm;_F[key]=np.clip(a*g,0,255).astype(np.uint8)
    im=(FBK if calm<.5 else FBB).copy();m=FC['m'];im[dil(m)&~m]=(10,6,16);im[m]=_F[key][m];return im
_F={}
CHB=np.clip(CH[...,:].astype(float)*np.array([.95,.55,.70]),0,255).astype(np.uint8) if CH.shape[:2]==(H,W) else None
def bigheart(t,t0):
    im=(CHB.copy() if CHB is not None else bgd('100610 200a1a 341024 4a1830 64243e 80344e',3,(150,250,130)));p=((t-t0)*2.3+.86)%1;b=math.exp(-p*4);a,m=HB[int((((t-t0)*2.3+.96)%1)*24)%24];hput(im,a,m,0,0);rings(im,150,250,(t-t0)*1.1,.9,230,4,r0=104,w=2.6);return im
# ---------------------------------------------------------------- props
BX_=pk('box');ST=pk('strip');DY=pk('daily');TK=pk('talk');SR=pk('stair')
def boxim(t,q,shut):
    """q 0..1 glass door closes; shut 0..1 a grey shutter rolls down"""
    im=BX_['im'].copy();P=np.array(BX_['door']);sx,sy=BX_['sign'];h=P[1]-P[0];u=lambda k:np.array([P[0],P[0]+h*k,P[3]+h*k,P[3]])
    if q<1:k=lp(-.62,1,ss(q,0,1));G=u(k);G[1:3,1]+=(14*(1-q),-10*(1-q))
    else:G=u(1.)
    if q>0:
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(G).astype(np.int32)],1);m=m>0;im[m]=np.clip(im[m]*.80+np.array((30,46,58)),0,255).astype(np.uint8);d=((X_+Y_*.7+t*0)%140);z=m&((d<16)|((d>24)&(d<30)));im[z]=np.clip(im[z].astype(int)+34,0,255).astype(np.uint8);cv2.polylines(im,[np.round(G).astype(np.int32)],True,(20,20,34),5);cv2.polylines(im,[np.round(G).astype(np.int32)],True,(206,214,226),2)
    if shut>0:
        a=np.array([P[0],P[1],lp(P[1],P[2],shut),lp(P[0],P[3],shut)]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(a).astype(np.int32)],1);m=m>0;yy=Y_-P[0][1]-(X_-P[0][0])*(h[1]/h[0]);L=yy-(P[3][1]-P[0][1])*shut;v=.52+.30*np.sin(L*2*math.pi/15)+.05*np.sin(X_*.2)-.0006*(X_-150);im[m]=ramp(np.clip(v,0,.99),hx('1a2030 2c3448 46506a 66728e 8c98b0 b4bece d8dee8'),.9)[m];cv2.polylines(im,[np.round(a).astype(np.int32)],True,(14,14,26),3);e=np.round(a[2:]).astype(int);cv2.line(im,tuple(e[0]),tuple(e[1]),(20,20,32),9);cv2.line(im,tuple(e[0]),tuple(e[1]),(150,160,180),4)
    return im
GCROP=None
def gongs(ring,t):
    w=(1.,ring*.75+.05,.6);i=0 if ring>.5 else 10;p=PEDL[i];im=np.clip(p['n']*w[0]+p['r']*w[1]+p['w']*w[2],0,255).astype(np.uint8);pasteL(im,HAM,w,-2,-4,-24+26*abs(math.sin(t*2*math.pi*4.6))*ring if ring>.05 else -30,PT['ham']);rings(im,GX,GY,t,ring,110,3);return im
TKP=tuple(TK[0]['pic'])
def talk(t,r,ring):
    """therapy room; the picture on the wall is her alarm"""
    L=TK[r];im=np.clip(L['im']*np.array([.80,.80,.86]),0,255).astype(np.uint8)
    if ring is not None:
        k,rr=ring;g=gongs(rr,t)[62:222,28:238];x0,y0,x1,y1=PIC;g=cv2.resize(g,(x1-x0,y1-y0),interpolation=0);im[y0:y1,x0:x1]=np.where((TL[:y1-y0,:x1-x0]<k)[...,None],g,im[y0:y1,x0:x1])
    return im
PIC=TKP
QD=np.array(DY['quad'],float)
def daily(t,n):
    im=np.clip(DY['im']*np.array([.90,.88,.92]),0,255).astype(np.uint8);f=lambda u,v:tuple(int(round(z)) for z in (QD[0]*(1-u)+QD[1]*u)*(1-v)+(QD[3]*(1-u)+QD[2]*u)*v);R=5
    for j in range(R):
        for i in range(7):
            a,b,cc,d=f(.03+i*.136,.04+j*.19),f(.03+i*.136+.112,.04+j*.19),f(.03+i*.136+.112,.04+j*.19+.155),f(.03+i*.136,.04+j*.19+.155);on=j*7+i<n;cv2.fillPoly(im,[np.array([a,b,cc,d])],(58,168,140) if on else (236,230,216));cv2.polylines(im,[np.array([a,b,cc,d])],True,(60,62,84),1)
            if on:x,y=(a[0]+cc[0])//2,(a[1]+cc[1])//2;cv2.line(im,(x-4,y),(x-1,y+4),(255,255,246),2);cv2.line(im,(x-1,y+4),(x+5,y-5),(255,255,246),2)
    return im
SBG=np.zeros((820,SR['bg'].shape[1],3),np.uint8);SBG[:640]=SR['bg'];SBG[640:]=SR['bg'][639:640]
SB=np.clip(SBG*np.array([.92,.90,.96]),0,255).astype(np.uint8)
def stairs(t,s,zoom,cxy=(0,0),doc=1.):
    """s = steps already taken"""
    im=SB.copy();S=SR['s'];p=lambda q:np.array(S[0])+(np.array(S[1])-np.array(S[0]))*q
    def who(q,L,dx,dy):
        i=math.floor(q);f=q-i;k=ss(f,.25,.85);b=p(i+k);b=b+np.array([dx,dy-7*math.sin(math.pi*k)*(0<k<1)]);d=L[int(q*1)%2];h,w=d['m'].shape;x0,y0=int(b[0]-w/2),int(b[1]-h/2-116);yy=slice(max(0,y0),min(im.shape[0],y0+h));xx=slice(max(0,x0),min(im.shape[1],x0+w));a=d['im'][yy.start-y0:yy.stop-y0,xx.start-x0:xx.stop-x0];m=d['m'][yy.start-y0:yy.stop-y0,xx.start-x0:xx.stop-x0]
        t_=im[yy,xx];z=np.zeros_like(m);z[5:,:-8]=m[:-5,8:];z&=~m;t_[z]=(t_[z]*.62).astype(np.uint8);t_[m]=a[m];return b
    if doc>0:who(s+.55,SR['doc'],52+(1-doc)*140,-16)
    b=who(s,SR['her'],0,0);X0=int(np.clip(b[0]+cxy[0]-150,0,im.shape[1]-W));Y0=int(np.clip(b[1]-128+cxy[1]-260,0,im.shape[0]-H));return im[Y0:Y0+H,X0:X0+W].copy()
def moonrow(v,t,t0,n,y=44,lit=1,q=False,x0=20,dx=34):
    for i in range(n):
        k=ss(t,t0+i*.09,t0+i*.09+.12)
        if k<=0:continue
        x=x0+14+i*dx;r=int(14*k);cv2.circle(v,(x+2,y+3),r,(8,8,18),-1);cv2.circle(v,(x,y),r,(26,32,66),-1);cv2.circle(v,(x,y),r,(150,164,190),1)
        if k>.9:
            if i<lit or not q:cv2.circle(v,(x,y),8,(250,240,200),-1);cv2.circle(v,(x+4,y-2),7,(26,32,66),-1)
            else:txt(v,(x+1,y),'?',VT(32),(255,214,96),'mm')
# ================================================================ film
def frame(t):
    t=float(t)
    if t>=LOOP or t<.98:                       # palm
        if t>=LOOP:sh,calm=0.,0.;t_=t-LOOP-.42+.0
        else:sh=ss(t,.10,.46);calm=ss(t,.30,.62);t_=t
        im=palm(t_ if t>=LOOP else t,sh,calm);v,p=view(im,*((150,254,1.16) if t>=LOOP else keys(t,[(0,(150,254,1.16)),(.46,(150,252,1.20)),(.98,(150,248,1.32))])));LB(v,t,.0 if t<1 else 99,c['lets']+.10,'ONE PILL','',None,BLU2) if t<1 else None
    elif t<c['so']:                            # fear lets go of her chest
        a=.98;g=ss(t,c['lets'],c['chest']+.25);i=BD['near'][int((.5-.5*math.cos(t*9))*2.99)] if g<.12 else BD['ncalm'][min(2,int(g*3))];im=bed(i,t,.45+.55*g,near=True);strap(im,*i['pt']['chest'],t,g);v,p=view(im,*keys(t,[(a,(128,300,1.42)),(c['so'],(134,280,1.18))]));LB(v,t,a+.04,c['so']-.05,'THE FEAR','LETS GO',None,BLU2)
    elif t<c['brain']:                         # so why not every night
        a=c['so'];L=BD['blink'] if 3.5<t<3.62 else BD['calm'][-1];im=bed(L,t,1.,ph=.30);v,p=view(im,*keys(t,[(a,(146,236,1.12)),(c['brain'],(140,230,1.24))]));moonrow(v,t,c['give']-.05,7,lit=1,q=True);LB(v,t,a+.03,c['give']-.05,"SO WHY WON'T",'HER DOCTOR',None,VT_);LB(v,t,c['give'],c['brain']-.05,'GIVE HER ONE','EVERY NIGHT?',None,RED)
    elif t<c['alarm']:
        a=c['brain'];im=headim(t,ss(t,a+.06,a+.34));x,y=HD['c'];v,p=view(im,*keys(t,[(a,(146,250,1.14)),(a+.28,(150,236,1.4)),(c['alarm'],(x,y+4,3.4))]));LB(v,t,a+.02,c['alarm']-.03,'IN HER BRAIN','',None,VT_)
    elif t<c['fast']:                          # alarm, brake, the pill's foot
        a,b,pl,bz,ln,q=[c[k] for k in('alarm','brake','pill','benzo','leans','goes')];h=t-ln-.10;pr=.30+.03*math.sin(t*5) if h<0 else lp(.30,1.,ss(h,0,.26));rg=1-ss(t,ln+.18,q+.15);bt=lp(330,95,ss(t,pl+.05,bz+.15)) if t<ln-.12 else lp(95,0,ss(t,ln-.12,ln+.10)**1.6);sh=shake(h,6) if h>0 else(0,0)
        im=room(t,pr,rg,0,bt if t>pl else None,ph=.42);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(118,150,2.0)),(a+.42,(120,156,1.72)),(b-.02,(122,170,1.72)),(b+.30,(150,318,1.62)),(pl-.05,(150,316,1.70)),(pl+.4,(156,256,1.13)),(ln,(154,262,1.17)),(ln+.4,(150,270,1.32)),(q,(140,240,1.24)),(c['fast'],(136,196,1.42))]),(sh[0],sh[1],0))]);hud(v,t,pl+.1)
        LB(v,t,a+.03,b-.04,'AN ALARM','',None,RED);LB(v,t,b,pl-.05,'AND A BRAKE','',None,VT_);LB(v,t,pl,ln-.05,'THE PILL IS A','BENZODIAZEPINE',None,BLU2);LB(v,t,ln,c['goes']-.42,'IT LEANS ON','THAT BRAKE',None,BLU2);LB(v,t,c['goes']-.40,c['fast']-.05,'THE ALARM','GOES QUIET',None,GR)
    elif t<c['adapt']:
        a=c['fast'];im=bed(BD['ncalm'][-1],t,1.,near=True);v,p=view(im,*keys(t,[(a,(136,276,1.40)),(c['adapt'],(132,268,1.18))]));hud(v,t);LB(v,t,a+.04,c['relief']-.04,"IT'S FAST",'',None,BLU2);LB(v,t,c['relief'],c['adapt']-.05,'THE RELIEF','IS REAL',None,GR)
    elif t<c['then']:                          # night after night
        a,n,s,z=[c[k] for k in('adapt','night','some','stops')];lf=2+ 9*ss(t,n,s)*0+44*ss(t,z+.10,c['then']-.25);ease=ss(t,n,z);ph=(.08+max(0,t-n)*.62)%1;im=room(t,1.,0,lf if t>z+.1 else 1.5*abs(math.sin((t-n)*4))*ease*2,0,ph=ph)
        if t>s and t<z+.2:                      # the brain notices the second foot
            r=int(56+4*math.sin(t*8));cv2.circle(im,(int(PT['tab'][0]-43),int(PT['tab'][1]-14)),r,(255,236,170),1)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(n-.05,(150,256,1.18)),(n+.25,(206,150,1.9)),(s-.12,(204,152,1.96)),(s+.15,(160,262,1.42)),(z,(160,270,1.44)),(z+.3,(156,318,1.62)),(c['then'],(158,308,1.72))]));hud(v,t)
        LB(v,t,a+.04,n-.05,'BUT THE BRAIN','ADAPTS',None,VT_);LB(v,t,n,s-.05,'NIGHT','AFTER NIGHT',None,VT_);LB(v,t,s,z-.05,'SOMETHING ELSE','IS PRESSING',None,BLU2);LB(v,t,z,c['then']-.05,'SO IT STOPS','PRESSING SO HARD',None,AM)
    elif t<c['nofoot']:
        a,r=c['then'],c['runs'];im=ST['im'].copy();k=.5+.5*math.sin(t*2*math.pi*.9);im=np.clip(im*np.array([.86+.05*k,.82,.92]),0,255).astype(np.uint8);dust(im,t);v,p=view(im,*keys(t,[(a,(160,230,1.14)),(r,(152,250,1.22)),(c['nofoot'],(146,256,1.50))]));hud(v,t);LB(v,t,a+.04,r-.05,'THEN ONE','EVENING',None,VT_);LB(v,t,r,c['nofoot']-.05,'SHE RUNS OUT','',None,RED)
    elif t<c['heart']:                         # the second foot is gone
        a=c['nofoot'];h=t-a-.16;pr=1-ss(h,0,.10)+(.10*math.exp(-h*9)*abs(math.sin(h*34)) if h>.1 else 0);rg=ss(h,.04,.30);sh=shake(h-.06,5) if h>.06 else(0,0);im=room(t,pr,rg,46+3*math.sin(t*9),0,bal=1-ss(t,a+.02,a+.22),ph=.98) if t<a+.22 else room(t,pr,rg,46+3*math.sin(t*9),None,ph=.98);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(152,270,1.34)),(a+.25,(148,262,1.22)),(c['heart'],(140,236,1.15))]),(*sh,0))]);hud(v,t);LB(v,t,a+.02,c['heart']-.05,'NO FOOT','ON THE BRAKE',None,RED)
    elif t<c['sleep']:
        a=c['heart'];im=bigheart(t,a);v,p=view(im,150,lp(262,256,ss(t,a,a+1)),lp(1.15,1.30,ss(t,a,c['sleep'])));hud(v,t);LB(v,t,a+.02,c['sleep']-.05,'HER HEART','POUNDS',None,RED)
    elif t<c['thinks']:
        a=c['sleep'];L=BD['lie'][1 if t<a+.36 else 0 if t<a+.62 else 2];im=bed(L,t,0.,ph=.98);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['thinks'],(172,252,1.62))]));hud(v,t);LB(v,t,a+.02,c['thinks']-.05,"SHE CAN'T",'SLEEP',None,RED)
    elif t<c['keep']:                          # the wrong thought
        a,s,b,w=[c[k] for k in('thinks','see','but','wd')];g=.0 if t<s else -.02;bl=.06 if s-.12<t<s else 1.;im=face(bl,.9 if t<b else .75,(0 if t<s else .10) if t<b else -.08,.04 if t<s else 0);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(b,(150,214,1.24)),(c['keep'],(150,212,1.30))]));hud(v,t)
        LB(v,t,a+.02,s-.04,'AND SHE THINKS','',None,VT_);LB(v,t,s,b-.05,'"YOU SEE?','I NEED IT"',None,VT_);bx=card(v,t-s-.35,'IT WORKS,','KEEP GOING',272) if t>s+.35 else None
        if bx:cross(v,t-b,*bx)
        LB(v,t,b+.02,c['keep']-.04,'THAT CAN BE','WITHDRAWAL',None,RED)
    elif t<c['long']:                          # crisis only
        a,s,pn,d=[c[k] for k in('keep','short','panic','start')];im=boxim(t,ss(t,s,s+.34),ss(t,pn+.05,pn+.42));sx,sy=BX_['sign'];v,p=view(im,*keys(t,[(a,(150,250,1.14)),(s,(150,256,1.26)),(pn,(150,254,1.24)),(c['long'],(150,250,1.15))]));X0,Y0=p(sx,sy);txt(v,(X0,Y0),'CRISIS',VT(32),(16,14,30),'mm');txt(v,(X0-1,Y0-2),'CRISIS',VT(32),(255,240,214),'mm')
        if t>pn+.4:x0,y0=p(*BX_['door'][0]);x1,y1=p(*BX_['door'][2]);cross(v,t-d,x0+18,y0+40,x1-x0-36,y1-y0-80)
        LB(v,t,a+.03,s-.04,'KEEP IT FOR','A CRISIS',None,AM);LB(v,t,s,pn-.02,'AND KEEP IT','SHORT',None,AM);LB(v,t,pn,d-.04,'PANIC DISORDER?','',None,RED);LB(v,t,d,c['long']-.05,"DON'T START IT",'',None,RED)
    elif t<c['ssri']:                          # talking therapy
        a,b,r=[c[k] for k in('long','cbt','re')];i=int((.5-.5*math.cos(t*2.6))*3.99);im=talk(t,min(3,i),(ss(t,r-.1,r+.2),1-ss(t,r+.42,r+.95)) if t>r-.1 else None);v,p=view(im,*keys(t,[(a,(150,246,1.12)),(b,(150,240,1.20)),(r-.02,(150,236,1.22)),(r+.35,(150,190,1.26)),(c['ssri'],(150,196,1.22))]));hud(v,t) if t<r-.1 else None
        LB(v,t,a+.03,a+.76,'FOR THE LONG RUN','',None,GR);LB(v,t,a+.80,b-.04,'TALKING','THERAPY',None,GR);LB(v,t,b,r-.05,'C.B.T.','TALKING THERAPY',None,GR);LB(v,t,r,c['ssri']-.05,'IT RETRAINS','THE ALARM',None,GR)
    elif t<c['already']:                       # daily tablet, weeks
        a,s,w=[c[k] for k in('ssri','slow','weeks')];n=int(kf(t,[(a,0),(s,2),(w,6),(c['already']-.06,33)]));im=daily(t,n);x,y=DY['tab'];v,p=view(im,*keys(t,[(a,(x+22,y-14,2.1)),(a+.55,(x+22,y-20,2.0)),(s,(150,214,1.13)),(c['already'],(152,212,1.15))]));hud(v,t) if t>s-.1 else None;LB(v,t,a+.03,s-.05,'OR AN S.S.R.I.','',None,BLU2);LB(v,t,s,w-.05,"THAT'S SLOWER",'',None,AM);LB(v,t,w,c['already']-.04,'GIVE IT','A FEW WEEKS',None,GR)
    elif t<c['dont']:
        a=c['already'];im=bed(BD['calm'][-1],t,1.,ph=.55);v,p=view(im,*keys(t,[(a,(148,240,1.13)),(c['dont'],(130,232,1.34))]));moonrow(v,t,a+.12,7,y=44,lit=7);LB(v,t,a+.03,c['dont']-.05,'ALREADY TAKING','ONE EVERY NIGHT?',None,VT_)
    elif t<c['tonight']:                       # down the stairs, slowly
        a,b,d=[c[k] for k in('dont','down','doc')];s=3.+ (0 if t<b else (t-b)*1.35);im=stairs(t,s,1.,(46*ss(t,b,d),0),ss(t,d-.45,d+.1));v,p=view(im,*keys(t,[(a,(150,250,1.36)),(b-.1,(150,250,1.28)),(b+.3,(150,258,1.12)),(c['tonight'],(150,258,1.14))]));hud(v,t) if t>b else None
        if t<b:bx=card(v,t-a-.05,'JUST STOP','TONIGHT',60);cross(v,t-c['dont']-.36,*bx)
        LB(v,t,a+.03,b-.05,"DON'T STOP",'SUDDENLY',None,RED);LB(v,t,b,d-.04,'COME DOWN','SLOWLY',None,GR);LB(v,t,d,c['tonight']-.05,'WITH A DOCTOR','',None,GR)
    else:                                      # give the brake back
        a,b,g=[c[k] for k in('tonight','plan','back')];lf=30*(1-ss(t,b,b+.45));bt=0 if t<g+.05 else 330*ss(t,g+.05,g+.75)**1.3;im=room(t,1.-.10*math.sin(math.pi*ss(t,g+.05,g+.45)),0.,lf,bt if bt<325 else None,ph=.5);v,p=view(im,*keys(t,[(a,(150,252,1.13)),(b,(152,262,1.20)),(g,(150,290,1.40)),(g+.55,(146,280,1.30)),(LOOP,(138,250,1.13))]));hud(v,t)
        LB(v,t,a+.03,b-.05,'TONIGHT THE PILL','CAN HOLD IT',None,BLU2);LB(v,t,b,g-.05,'BUT THE PLAN IS','',None,VT_);LB(v,t,g,LOOP-.06,'TO GIVE IT BACK','TO HER',None,VT_)
    return cuts(v,t,C,[.98,'so','brain','alarm','fast','adapt','then','nofoot','heart','sleep','thinks','keep','long','ssri','already','dont','tonight',LOOP])
if __name__=='__main__':main('brakefoot',frame,DUR,sys.argv)
