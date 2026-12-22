"""The thyroid is a small factory. Its manager sits under the brain and shouts, or goes quiet. The voice is the score."""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietmanager')
from qset import *
import kit
from facep import paint
C,DUR=cues('quietmanager',dict(why=('so why',0,-.06),blood=('blood',0,-.10),think=('think of',0,-.08),fac=('small factory',0,-.05),makes=('it makes',0,-.08),speed=('that sets',0,-.08),base=('and at the base',0,-.08),mgr=('theres a manager',0,-.06),low=('if hormone',0,-.08),shout=('the manager shouts',0,-.08),work=('work harder',0,-.05),tsh=('that shout',0,-.08),much=('if theres too',0,-.08),quiet=('the manager goes',0,-.08),lump=('now one',0,-.08),lumpw=('has a lump',0,0),sit=('is it just',0,-.06),orr=('or is it',0,-.06),nob=('listening to',0,-.05),needle=('a needle',0,-.08),knows=('but the manager',0,-.08),iflow=('if the tsh',0,-.08),scan=('do a tracer',0,-.06),see=('to see if',0,-.06),harm=('those are',0,-.05),norm=('if its normal',0,-.08),high=('or high',0,-.02),skip=('skip that',0,-.05),us=('next an',0,-.08),usl=('of the lump and',0,-.08),node=('the nodes',0,-.05),last=('and the needle',0,-.08),pic=('when the picture',0,-.05),size=('the size',0,-.05),call=('call for',0,-.05),few=('fewer than',0,-.08),canc=('is cancer',0,-.10),so=('so before',0,-.08),ask=('ask the manager',0,-.10)),tail=1.35)
c=C;LOOP=round(DUR-.62,3)
WO=pk('woman');BU=pk('bust');NK=pk('neck');F=NK['f'];PT=NK['pt'];HD=pk('head');BS=pk('base');PI=pk('pit');HO=pk('horn');SY=pk('syr');PR=pk('probe');CM=pk('cam');TEN=pk('ten');TB=pickle.load(open('/home/claude/px/vid/fasthair/a/tube.pkl','rb'))
_b=kit._b;CYN=(50,150,220);GR=(20,150,138);WHT_=(246,241,226)
def ball(r,pal,line):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);_b(q,n//2,n//2,r,hx(pal),line);return np.dstack([q,(q!=(1,2,3)).any(-1)*255]).astype(np.uint8)
GOB={r:ball(r,'7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff',(60,24,4)) for r in(2.6,3.4,4.4,5.6)}
def bead(im,x,y,r=3.4):
    d=GOB[r];n=d.shape[0];paste(im,d[...,:3],d[...,3]>0,int(x)-n//2,int(y)-n//2)
SYL=dict(im=SY['im'][:,::-1].copy(),m=SY['m'][:,::-1].copy(),tip=(420-SY['tip'][0],SY['tip'][1]))
TW=lambda x:np.clip(x,0,255).astype(np.uint8)
def tint(im,k,col,a):im[k]=TW(im[k]*(1-a)+np.array(col)*a)
# ================================================================= the score: how loud the manager is
def level(t):
    K=[(0,.5),(c['mgr'],.5),(c['low']+.35,.5),(c['shout']+.35,1.),(c['much']+.25,1.),(c['quiet']+.55,.08),(c['lump'],.08),(c['lump']+.05,.5),(c['orr']+.15,.5),(c['nob']+.5,.08),(c['norm']-.02,.08),(c['norm']+.30,.5),(c['high']-.02,.5),(c['high']+.25,1.),(c['skip']+.4,1.),(c['us'],.5),(DUR+1,.5)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def meter(v,t,t0=0.,y=26):
    u=ss(t,t0,t0+.18);y=int(lp(-60,y,u))
    if y<-50:return
    L=level(t);col=(255,84,92) if L>.75 else (70,240,170) if L>.3 else (110,170,255);x0,w,h=14,242,44;a=max(0,y-2);v[a+5:y+h+3,x0+3:x0+w+3]=(6,6,10);v[a:y+h+2,x0-2:x0+w+2]=(18,16,24);v[max(0,y):y+h,x0:x0+w]=(8,20,28)
    if y<0:return
    v[y:y+2,x0:x0+w]=col;txt(v,(x0+36,y+5),'TSH VOICE',SK,(190,226,226))
    # small horn sign with sound arcs
    q=[np.array([(x0+7,y+18),(x0+13,y+18),(x0+22,y+9),(x0+22,y+36),(x0+13,y+27),(x0+7,y+27)],np.int32)];cv2.fillPoly(v,q,col);cv2.polylines(v,q,True,(6,10,14),1)
    for i in range(int(round(L*2.4))):cv2.ellipse(v,(x0+22,y+22),(4+4*i,6+5*i),0,-50,50,col,1)
    n=L*16
    for i in range(16):
        x=x0+38+i*8;v[y+18:y+37,x:x+6]=(24,44,54);b=cl(n-i+(.55*math.sin(t*23+i*1.9) if L>.7 and i>11 else 0))
        if b>.05:hh=int(4+15*(.45+.55*(i+1)/16)*b);v[y+37-hh:y+37,x:x+6]=col;v[y+37-hh:y+39-hh,x:x+6]=tuple(min(255,p+70) for p in col)
    s='HIGH' if L>.75 else 'NORMAL' if L>.3 else 'LOW';txt(v,(x0+w-5,y+28),s,VT(32),col if not(L>.75 and int(t*7)%2) else (255,220,214),'rm')
# ================================================================= the world: manager above, factory below, one bloodstream
TH_=1060;NY=530                # neck picture starts here
BRX,BRY=0,0;PSX,PSY=26,232     # pituitary picture corner; its stalk meets the brain's base
def _world():
    im=np.zeros((TH_,W,3),np.uint8);im[:1040]=WORK;im[1040:]=WORK[-20:]
    # brain base, fades into the dark below
    a,m=BS['b']['im'],BS['b']['m'];f=np.clip((430-Y)/150,0,1);k=m&(dz(H,W)<f);sh=(.46+.30*np.exp(-((X-150)**2+(Y-190)**2)/16000))[...,None];im[:520][k]=TW(a*sh+np.array([26,10,44])*(1-sh))[k]
    e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0)&(dz(H,W)<f);im[:520][e]=(20,3,16);return im
WLD=cache('world',_world)
def stack_world():
    im=WLD.copy();return im
NKF=[]
for d in F:      # neck picture without the stubby cut ends: vessels run on to the top
    a,m=d['im'].copy(),d['m'].copy();NKF.append(dict(im=a,m=m,pid=d['pid'],names=np.array(d['names']+[''])))
_n0=NKF[0]['names'][NKF[0]['pid']];THM=_n0=='thy';VSM=np.isin(_n0,['car','jug'])
def _ext():
    im=WLD.copy();a,m=F[0]['im'],F[0]['m'];row=8;src=a[2:30];ms=(VSM[2:30])
    for y in range(380,NY+4):
        j=(y-380)%28;k=ms[j]&(TL[y%8,:W]<cl((y-380)/60.));im[y][k]=src[j][k]
    return im
WLV=_ext()
def lumpmask(i):
    d=NKF[i];return (d['names'][d['pid']]=='nod') if i else np.zeros((H,W),bool)
LMK=[lumpmask(i) for i in range(8)]
STK=((79,256,brick_stack(142,19,27,1)),(223,256,brick_stack(122,17,24,2)))
SIL=cv2.morphologyEx(np.isin(_n0,['thy','tve','tar']).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
VES=np.isin(_n0,['tve','tar']);THT=np.where(X_<150,196,196)
def windows(im,t,k,y0=NY):
    """lit panes that follow the lobes"""
    if k<=0:return
    r=np.random.default_rng(2);n=0
    for s in(-1,1):
        for j in range(6):
            for i in range(3):
                x=150+s*(33+i*12+(3-j)*(1.6))+(2 if s>0 else -2);y=238+j*13;xi,yi=int(x),int(y);n+=1
                if not(SIL[yi-6:yi+7,xi-5:xi+6].all()):continue
                if n%7>k*7+.01:continue
                on=(math.sin(t*1.3+n*2.1)>-.72);v=im[y0+yi-4:y0+yi+5,xi-3:xi+4];v[:]=(34,8,16);v[1:-1,1:-1]=(255,206,96) if on else (90,40,40);v[1:3,1:-1]=(255,240,180) if on else (120,60,52);v[:,3]=(34,8,16);v[4]=(34,8,16)
    q=im[y0:y0+H];q[VES&(Y_>THT)]=F[0]['im'][VES&(Y_>THT)]
def neck(im,t,g=0,hot=0.,cold=0.,stacks=1.,win=1.,y0=NY,glow=0.):
    i=int(round(cl(g)*7));d=NKF[i];S_=np.s_[y0:y0+H];q=im[S_]
    q[d['m']]=d['im'][d['m']]
    if stacks>0:
        for x,yb,ch in STK:
            h,w=ch['m'].shape;yy=yb-h+int((1-stacks)*h*1.1)+(int(1.2*math.sin(t*31)) if level(t)>.8 and stacks>=1 else 0);mm=ch['m'].copy();mm[max(0,min(h,yb-yy)):]=False;paste(q,ch['im'],mm,x-w//2,yy)
        k=np.isin(d['names'][d['pid']],['thy','nod','tve','tar'])&(Y_>THT);q[k]=d['im'][k]
    windows(im,t,win,y0);lm=LMK[i]
    if i and win>0:q[lm]=d['im'][lm]
    if lm.any():
        if hot>0:
            p=.5+.5*math.sin(t*9);tint(q,lm&(dz(H,W)<hot*(.55+.3*p)),(255,214,84),.55);dd=cv2.distanceTransform((~lm).astype(np.uint8),cv2.DIST_L2,5);k=(dd>0)&(dd<16+5*p)&(dz(H,W)<hot*.75*(1-dd/22));tint(q,k,(255,190,60),.6)
        if cold>0:k=lm;g_=(q@np.array([.3,.59,.11]))[...,None];q[k]=TW(q*(1-cold)+(g_*np.array([.62,.66,.86])+6)*cold)[k]
    if glow>0:tint(q,THM&(dz(H,W)<glow),(255,196,80),.4)
# bead lanes, in neck-picture coordinates
LN=[bez([(79,112),(74,84),(58,60),(52,-20),(52,-130)],70),bez([(223,132),(230,96),(240,40),(246,-10),(246,-130)],70),bez([(100,300),(62,290),(58,200),(54,60),(52,-130)],70),bez([(200,270),(238,262),(241,180),(245,60),(246,-130)],70)]
LN=[np.array(p,float) for p in LN];LNH=[np.array(bez(p,70),float) for p in([(212,300),(244,292),(243,190),(246,60),(247,-130)],[(206,296),(160,262),(122,236),(66,200),(54,60),(52,-130)],[(214,310),(240,330),(236,380),(228,470),(222,540)],[(196,304),(150,330),(92,340),(70,380),(78,470),(80,540)])]
_r=np.random.default_rng(5);BR=_r.random((160,5))
def beads(im,t,n,lanes=LN,y0=NY,sp=.34,stack=True,r_=(2.6,3.4,3.4,4.4)):
    """n golden beads on their way; the first bit is a puff out of the chimney"""
    for i in range(int(n)):
        a,b,e,f_,g_=BR[i%160];L=lanes[i%len(lanes)];u=(a+t*sp*(.75+.5*b))%1;j=u*(len(L)-1);k=int(j);p=L[k]*(1-(j-k))+L[min(k+1,len(L)-1)]*(j-k);am=(4 if u>.25 else 11*(1-abs(u-.12)/.13) if 0 else 5);x=p[0]+(e-.5)*2*am+1.6*math.sin(t*5+i);y=p[1]+y0+(f_-.5)*7
        if -6<y<im.shape[0]+6:bead(im,x,y,r_[i%4])
def puff(im,t,k,y0=NY):
    """smoke of gold from both stacks"""
    if k<=0:return
    for s,(x,y) in enumerate(((79,112),(223,132))):
        for i in range(9):
            u=(t*1.25+i/9+s*.05)%1;r=int(3+10*u);X0,Y0=int(x+7*math.sin(i*2.4+u*3)+(-16 if s==0 else 16)*u),int(y+y0-46*u)
            if u<k*1.2:
                S_=np.s_[max(0,Y0-r):Y0+r+1,max(0,X0-r):X0+r+1];q=im[S_];hh,ww=q.shape[:2];yy,xx=np.mgrid[0:hh,0:ww];z=((xx-ww/2)**2+(yy-hh/2)**2<r*r)&(dz(hh,ww)<.72*(1-u));q[z]=TW(q[z]*.35+np.array([255,214,130])*.65)
# ---- the manager
GLP=(148,346)          # middle of the front lobe in world coordinates
def manager(im,t,L,shoutk=0.,sleep=0.,aim=None):
    j=int(2.2*shoutk*math.sin(t*47));jy=int(1.8*shoutk*math.cos(t*41));br=int(round(.9*math.sin(t*2.2)))
    a,m=PI['im'],PI['m'];nm=np.array(PI['names']+[''])[PI['pid']];bo=nm=='sel';s=np.roll(np.roll(m,9,0),8,1)&~m&(dz(300,300)<.7);q=im[PSY:PSY+300,PSX:PSX+274];s=s[:,:274];q[s]=(q[s]*.45).astype(np.uint8);k=(m&bo)[:,:274];q[k]=a[:,:274][k]
    g=m&~bo
    if shoutk>.3:                           # the gland swells a little when it shouts
        z=1+.035*shoutk*(.5+.5*math.sin(t*22));A=cv2.getRotationMatrix2D((146,136),0,z);a2=cv2.warpAffine(a,A,(300,300),flags=0);g2=cv2.warpAffine(g.astype(np.uint8),A,(300,300),flags=0)>0
    else:a2,g2=a,g
    a2=a2.copy()
    if sleep>0:gg=(a2@np.array([.3,.59,.11]))[...,None];a2=TW(a2*(1-.45*sleep)+(gg*np.array([.72,.74,1.0]))*.45*sleep)
    paste(im,a2,g2&~(bo&(X_[:300,:300]>178)),PSX+j,PSY+jy+br)
    k=(m&bo&(X_[:300,:300]>178))[:,:274];q[k]=a[:,:274][k]
    rot=lp(-66,-90,sleep) if aim is None else aim;sc=(.60+.05*shoutk*(.5+.5*math.sin(t*25)))*(1-.10*sleep);x,y=PSX+178+j,PSY+118+int(16*sleep)+jy
    if sleep>.6:HOd=dict(im=(HO['im']*.72).astype(np.uint8),m=HO['m'])
    else:HOd=HO
    spr(im,HOd,x,y,sc,rot,HO['back']);an=math.radians(rot);dx,dy=(HO['mouth'][0]-HO['back'][0])*sc,(HO['mouth'][1]-HO['back'][1])*sc;return (x+dx*math.cos(an)+dy*math.sin(an),y-dx*math.sin(an)+dy*math.cos(an)),an
def rings(im,t,mo,an,k,n=5,reach=330,col=(255,96,92)):
    """the shout, going down to the works"""
    an=math.radians(-100)
    if k<=0:return
    for i in range(n):
        u=(t*1.15+i/n)%1;r=16+u*reach;w=max(1,int(6*(1-u)*k+2));a0=math.degrees(-an);sp_=50-14*u
        for ww,cc in((w+3,(40,6,16)),(w,col if i%2 else (255,214,150))):cv2.ellipse(im,(int(mo[0]-10*math.cos(an)),int(mo[1]+10*math.sin(an))),(int(r),int(r)),0,a0-sp_,a0+sp_,cc,ww)
def floaty(im,t,n=26):
    r=np.random.default_rng(9)
    for i in range(n):
        x,y=int((r.uniform(0,W)+6*math.sin(t*.7+i))%W),int((r.uniform(0,TH_)-t*9*r.uniform(.4,1.2))%TH_);im[y:y+1+i%2,x:x+1+i%2]=(140,110,176)
def world(t,g=0,hot=0,cold=0,nb=16,stacks=1.,win=1.,sk=0.,sleep=0.,lanes=LN,ring=0.,pf=0.,sp=.34,glow=0.,hotn=0,man=True):
    im=WLV.copy();floaty(im,t);neck(im,t,g,hot,cold,stacks,win,glow=glow);puff(im,t,pf);beads(im,t,nb,lanes,sp=sp)
    if hotn:beads(im,t+3.3,hotn,LNH,sp=.55,r_=(3.4,4.4,3.4,5.6))
    mo=(200,400);an=-1
    if man:mo,an=manager(im,t,0,sk,sleep)
    rings(im,t,mo,an,ring);return im,mo
# ================================================================= the woman
ROOM=ramp(np.clip(.36+.05*noise(H,W,20,51)+.05*noise(H,W,2,52)+.34*np.exp(-((X-70)**2+(Y-120)**2)/20000)-.10*Y/H,0,.99),hx('101c2c 182c40 244058 345872 4a738e 6c94aa 98b8c4'),.9).astype(np.uint8)
for x in range(0,W,38):ROOM[:,x:x+2]=(18,32,48);ROOM[:,x+2]=(92,134,156)
I=Image.fromarray(ROOM);d_=ImageDraw.Draw(I)
d_.rectangle((214,30,292,150),fill=(226,232,226),outline=(14,18,30),width=2);d_.rectangle((214,30,292,44),fill=(28,120,112))     # wall poster: a butterfly
for s in(-1,1):d_.polygon([(253+s*3,96),(253+s*22,66),(253+s*28,88),(253+s*20,112),(253+s*6,106)],fill=(206,92,72),outline=(70,20,24))
for y in(122,130,138):d_.line((224,y,282 if y<138 else 262,y),fill=(130,146,156))
ROOM=np.array(I)
SHAD=None
GAL=(150,338);GSC=.47          # where the glass neck sits on her, and its scale
def organs(g,hot=1.,t=0.,cold=0.):
    im=np.zeros((H,W,3),np.uint8);m=NKF[int(round(g*7))];im[:]=(6,16,40);k=((Y_.astype(int)%14==0)|(X_.astype(int)%14==0))&(TL[:H,:W]<.3);im[k]=(30,80,120);im[m['m']]=m['im'][m['m']];return im
def see(im,cx,cy,r,t,hot,keep=None,g=1.):
    """a round look through scarf and skin"""
    if r<2:return
    i=int(round(g*7));d=NKF[i];A=np.float32([[GSC,0,GAL[0]-150*GSC],[0,GSC,GAL[1]-260*GSC]]);a=cv2.warpAffine(d['im'],A,(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;l=cv2.warpAffine(LMK[i].astype(np.uint8),A,(W,H),flags=0)>0
    R=np.hypot(X_-cx,Y_-cy);k=R<r
    if keep is not None:k&=~keep
    im[k]=TW(im[k]*.16+np.array([6,24,58]));z=k&((Y_.astype(int)%12==0)|(X_.astype(int)%12==0))&(TL[:H,:W]<.4);im[z]=(34,92,134);im[k&m]=a[k&m]
    p=.5+.5*math.sin(t*10)
    if hot>0:tint(im,k&l&(TL[:H,:W]<hot*(.55+.35*p)),(255,214,84),.6);dd=np.hypot(X_-LMP[0],Y_-LMP[1]);z=k&~l&(dd<34)&(TL[:H,:W]<hot*.8*(1-dd/34));tint(im,z,(255,170,60),.6)
    z=(np.abs(R-r)<1.6);z=z&~keep if keep is not None else z;im[z]=(200,244,255);z=(np.abs(R-r-3)<1.2);z=z&~keep if keep is not None else z;im[z]=(20,60,92)
LMP=(GAL[0]+(PT['nod'][0]-150)*GSC,GAL[1]+(PT['nod'][1]-260)*GSC)
FC={}
def woman(t,k,blink=False,gaze=(0,0),worry=.8,seer=0.,hot=1.,press=0.):
    i=int(round(cl(k)*11));key=(i,blink,round(gaze[0]*6),round(gaze[1]*6),round(worry*3))
    if key not in FC:
        if len(FC)>60:FC.clear()
        d=WO[i];FC[key]=paint(d['im'],d['P'],d['face'],o=.10 if blink else 1.08,worry=worry,gaze=gaze)
    d=WO[i];im=ROOM.copy();bob=int(round(1.2*math.sin(t*2.1)));m=d['m'];s=np.roll(np.roll(m,8,0),12,1)&~m;im[s]=(im[s]*.5).astype(np.uint8)
    a=FC[key];body=m&~d['hand'];im[body]=a[body]
    see(im,GAL[0]+12,GAL[1]+6,seer,t,hot,d['hand']);h=d['hand'];y=int(round(press));q=np.roll(np.roll(h,y,0),-y,1);im[q]=np.roll(np.roll(a,y,0),-y,1)[q]
    if seer<2 and hot>0 and k>.9:dd=np.hypot(X_-LMP[0],Y_-LMP[1]);z=~q&(TL[:H,:W]<hot*.7*np.exp(-dd/22));tint(im,z,(255,120,70),.5)
    return im
def tubev(v,x,y,f,sc=1.,rot=0.,t=0.):
    """blood tube filled to f"""
    a=TB['im'].copy();m=TB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];top=float(TB['top'][1])+26;bot=float(TB['bot'][1]);lv=lp(bot,top,f)+2.5*np.sin(xx/9.+t*7);k=m&(TB['pid']==0)&(yy>lv);BLD=hx('2a0208 54060e 82101a b01e26 d2403c ee7c68 ffc4b0');a[k]=ramp(np.clip(1.0-1.05*np.abs((xx-w/2+7)/38.)**1.6*.75-.12,0,.99),BLD,.7)[k];a[k&(yy<lv+3)]=(255,140,120);z=k&(xx>w*.27)&(xx<w*.32);a[z]=(255,214,204)
    z=m&(TB['pid']==0)&(yy>h*.50)&(yy<h*.76)&(xx>9)&(xx<w-10);a[z]=ramp(np.clip(.95-.9*np.abs((xx-w*.42)/w)**1.2,0,.99),hx('8c8478 b8b0a0 dcd4c0 f2ecd8 fffaf0'),.5)[z]
    I=Image.fromarray(a);d=ImageDraw.Draw(I);d.fontmode='1';f_=VT(32);d.text((w//2-d.textlength('TSH',font=f_)//2,int(h*.55)),'TSH',font=f_,fill=(22,18,30));d.line((w*.24,h*.70,w*.74,h*.70),fill=(196,40,48),width=2);a=np.array(I);return spr(v,dict(im=a,m=m),x,y,sc,rot)
def dialv(v,t,x,y,p,n=84):
    if not hasattr(dialv,'d'):
        S0=open('/home/claude/px/vid/fasthair/sets_.py').read();g=dict(np=np,hx=hx,B8=B8);exec(S0[S0.index('def _dial(n):'):S0.index('DL={n')],g);dialv.d=g['_dial'](n)
    a,m=dialv.d;x0,y0=x-n//2,y-n//2;s=np.roll(np.roll(m,3,0),3,1);q=v[y0:y0+n,x0:x0+n];q[s]=(q[s]*.45).astype(np.uint8);q[m]=a[m];an=math.radians(-125+250*cl(p,0,1.02)+1.6*math.sin(t*23));e=(int(x+math.sin(an)*26),int(y-math.cos(an)*26));cv2.line(v,(x,y),e,(6,6,12),5);cv2.line(v,(x,y),e,(255,240,214),2);cv2.circle(v,(x,y),5,(6,6,12),-1);cv2.circle(v,(x,y),3,(236,190,90),-1);yy=y+n//2+5;v[yy-7:yy+8,x-25:x+26]=(10,10,18);v[yy-6:yy+7,x-24:x+25]=(26,32,46);txt(v,(x+1,yy),'SPEED',SK,(250,226,170),'mm')
# ================================================================= tracer picture, and the row of ten
def _gam():
    r=np.random.default_rng(6);th=THM.astype(float);l=LMK[7].astype(float);y,x=np.mgrid[0:H,0:W];w=gaussian_filter(th,5)*.05+gaussian_filter(l,5)*1.0+.0016;p=(w/w.sum()).ravel();i=r.choice(H*W,26000,p=p);return (i%W).astype(np.int16),(i//W).astype(np.int16)
GX,GY=cache('gam',_gam);GPAL=hx('05040c 1a0c34 44145a 86206a c83c50 f07830 fcb63c fff08c ffffff')
GOL=(lambda m:globals().__setitem__('GIN',m) or m^(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0))(gaussian_filter(cv2.morphologyEx((SIL&(Y_<322)&~((np.abs(X_-150)<44)&(Y_>306))|LMK[7]).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))).astype(float),3)>.5)
def tracer(t,n):
    q=5;h=np.zeros((H//q,W//q));k=(GY[:n]<H-H%q)&(GX[:n]<W-W%q);np.add.at(h,(GY[:n][k]//q,GX[:n][k]//q),1);h=gaussian_filter(h,.55)*(1+.12*np.sin(np.arange(h.size).reshape(h.shape)*2.7+t*11));v=np.zeros((H,W));z=np.repeat(np.repeat(h,q,0),q,1)/GPK;v[:z.shape[0],:z.shape[1]]=z
    im=ramp(np.clip(v**.8*.93,0,.99),GPAL,.5).astype(np.uint8);k=((Y_.astype(int)%q==0)|(X_.astype(int)%q==0));im[k]=(im[k]*.80).astype(np.uint8);im[GIN&(v<.12)&(TL[:H,:W]<.16)]=(52,24,84);im[GOL]=(126,106,176);return im
_h=np.zeros((H//5+1,W//5+1));np.add.at(_h,(GY//5,GX//5),1);GPK=np.percentile(gaussian_filter(_h,.55)[_h>40],85) if (_h>40).any() else _h.max()*.8
def card_(v,q,a,b,y):return card(v,q,a,b,y)
def board(v,t,t0,rows,y=70,hi=None):
    """the order: numbered rows that drop in"""
    u=ss(t,t0,t0+.16);w,h=238,20+46*3;x=16;hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(8,8,12);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=(10,30,42);v[y0:y0+2,x:x+w]=(90,200,210)
    if u<.95:return
    for i,(tt,s) in enumerate(rows):
        yy=y+12+i*46
        if t<tt:cv2.rectangle(v,(x+10,yy+4),(x+34,yy+30),(40,74,88),1);continue
        k=ss(t,tt,tt+.12);on=hi is not None and hi==i;col=(255,206,96) if on else (70,240,170);xx=int(lp(-40,x+10,k));v[yy+4:yy+31,max(0,xx):max(0,xx+25)]=col
        if k>.9:txt(v,(xx+13,yy+18),str(i+1),VT(32),(10,20,30),'mm');[txt(v,(x+44,yy+(3 if len(s)==1 else -5)+j*18),z,VT(32),(240,246,246)) for j,z in enumerate(s)]
def caliper(v,p,q,t,k,s=None):
    """measuring crosses with a dotted line"""
    if k<=0:return
    q=(lp(p[0],q[0],k),lp(p[1],q[1],k))
    for (x,y) in(p,q):x,y=int(x),int(y);cv2.line(v,(x-5,y),(x+5,y),(20,20,20),3);cv2.line(v,(x,y-5),(x,y+5),(20,20,20),3);cv2.line(v,(x-5,y),(x+5,y),(255,226,80),1);cv2.line(v,(x,y-5),(x,y+5),(255,226,80),1)
    n=int(math.hypot(q[0]-p[0],q[1]-p[1])/5)
    for i in range(1,n):x,y=int(lp(p[0],q[0],i/n)),int(lp(p[1],q[1],i/n));v[y:y+2,x:x+2]=(255,226,80)
def ringat(v,x,y,r,t,t0,col=(255,214,110)):
    q=t-t0
    if 0<=q<.45:cv2.ellipse(v,(int(x),int(y)),(int(r+40*(1-ss(q,0,.3))),)*2,0,0,360,(20,10,20),5);cv2.ellipse(v,(int(x),int(y)),(int(r+40*(1-ss(q,0,.3))),)*2,0,0,360,col,2)
    elif q>=.45:cv2.ellipse(v,(int(x),int(y)),(int(r+1.5*math.sin(t*6)),)*2,0,0,360,(20,10,20),4);cv2.ellipse(v,(int(x),int(y)),(int(r+1.5*math.sin(t*6)),)*2,0,0,360,col,2)
# ================================================================= the film
STB=(176,300)
def hook(t,q=None):
    """she finds the lump; needle swings in; the blood tube stops it"""
    k=ss(t,-.12,.30);pr=2*max(0,math.sin((t-.3)*7))*(t>.3)*(t<1.6);bl=2.9<t%4.2<3.02;w=c['why'];gz=(.10,-.16) if t<w else (-.10,-.10)
    im=woman(t,k,bl,gz,.8,46*ss(t,.24,.44) if t<w+9 else 0,1.,pr);x=lp(-40,LMP[0]-48,ss(t,.62,.92)) if t<w+.12 else LMP[0]-48-lp(0,34,ss(t,w+.12,w+.4));y=lp(400,LMP[1]+14,ss(t,.62,.92))+(0 if t<w+.12 else 8*ss(t,w+.12,w+.4))
    dx,dy=shake(t-.92,5);v,p=view(im,*keys(t,[(0,(150,240,1.12)),(.5,(152,242,1.12)),(w,(156,238,1.17)),(w+.4,(150,240,1.12)),(c['think'],(152,242,1.15))]))
    sx,sy=p(x,y);spr(v,SYL,sx+dx,sy+dy,.50,lp(40,30,ss(t,w+.12,w+.4)),SYL['tip'])
    if t>w-.02:
        u=ss(t,w,w+.20);h=t-w-.2;j=6*math.exp(-h*9)*math.sin(h*50) if h>0 else 0;tubev(v,int(lp(-60,104,u)+j),312,lp(.05,.86,ss(t,w+.25,c['blood']+.35)),.60,lp(-24,-5,u)+2*math.sin(t*2.2),t)
    return v,p
def headscene(t):
    a=c['base'];im=ramp(np.clip(.30+.10*noise(H,W,24,71)+.2*np.exp(-((X_-150)**2+(Y_-200)**2)/22000),0,.99),hx('0a0814 140e24 201638 32224e'),.9).astype(np.uint8);g=HDG;im[g['m']]=g['im'][g['m']];b=HD['b'];oy=-12;m=np.roll(b['m'],oy,0);im[m]=np.roll(b['im'],oy,0)[m];x,y=HD['pt'][0]+3,HD['pt'][1]+oy+3
    p=.5+.5*math.sin(t*9);dd=np.hypot(X_-x,Y_-y);k=(dd<30)&(TL[:H,:W]<.75*(1-dd/30)*(.6+.4*p));tint(im,k,(255,206,90),.65);M.blob(im,int(x),int(y),6,5,hx('8a2a3a b4464a d0685e f2ae94 ffe6d6'),(46,8,20));cv2.line(im,(int(x)-1,int(y)-9),(int(x)-1,int(y)-4),(210,160,104),2);return im,(x,y)
for _k in('im','m'):HD['g'][_k]=np.roll(HD['g'][_k],-17,1);HD['b'][_k]=np.roll(HD['b'][_k],-17,1)
HD['g']['m'][:,-17:]=False;HD['pt']=(HD['pt'][0]-17,HD['pt'][1])
HDG=glass(HD['g'],.66)
def heartscene(t):
    a=c['speed'];q=t-a;im=CH.copy();ph=1.0*q+1.15*q*q+.1;aa,mm=HB[int(((ph%1-.15)%1)*24)];hput(im,aa,mm,0,0);r=np.random.default_rng(3)
    for i in range(46):
        u=(r.random()+q*(.45+.5*q)*r.uniform(.7,1.2))%1;s=i%2;P=(bez([(150,-10),(150,60),(160,120),(178,190)],12) if s else bez([(-6,60),(60,70),(104,120),(120,200)],12));j=u*(len(P)-1);k=int(j);z=P[k];bead(im,z[0]+r.uniform(-9,9),z[1]+r.uniform(-6,6),(2.6,3.4,4.4)[i%3])
    return im,ph
def frame(t):
    t=float(t)
    if t>=LOOP:                     # back to the first second: hand comes to her neck again
        q=t-LOOP;im=woman(t,.0+0*q,False,(.0,-.16),.8,0,0);v,p=view(im,150,240,1.12)
    elif t<c['think']:
        v,p=hook(t);w=c['why'];LB(v,t,.04,w-.05,'SHE FOUND A LUMP','IN HER NECK',None,GOLD,24);LB(v,t,w,c['think']-.05,'SO WHY ASK','FOR HER BLOOD?',None,RED,24)
    elif t<c['makes']:              # the gland, then the works grow on it
        a,f=c['think'],c['fac'];k=ss(t,f-.10,f+.35);im,_=world(t,0,nb=int(24*ss(t,f+.3,f+.9)),stacks=ss(t,f-.05,f+.32),win=ss(t,f+.05,f+.45),pf=ss(t,f+.25,f+.6),man=False);dx,dy=shake(t-f-.30,4)
        v,p=viewT(im,*[i+j for i,j in zip(keys(t,[(a,(150,NY+250,1.12)),(f-.2,(150,NY+262,1.42)),(f+.35,(150,NY+226,1.22)),(c['makes'],(150,NY+232,1.36))]),(dx,dy,0))]);
        LB(v,t,a+.05,f-.06,'THE THYROID','',p(150,NY+290),CYN);LB(v,t,f,c['makes']-.04,'IS A SMALL','FACTORY',None,GOLD)
    elif t<c['speed']:              # inside
        a=c['makes'];im=FOL['im'].copy()
        for i,P in enumerate(FOL['P']):
            j=(t*30*(.8+.4*BR[i,0])+BR[i,1]*150)%len(P);bead(im,*P[int(j)],(2.6,3.4,3.4,4.4)[i%4])
        v,p=view(im,*keys(t,[(a,(140,250,2.3)),(a+.5,(140,262,1.45)),(c['speed'],(156,240,1.25))]));LB(v,t,a+.04,c['speed']-.04,'IT MAKES','HORMONE',None,GOLD)
    elif t<c['base']:
        a=c['speed'];im,ph=heartscene(t);v,p=view(im,*keys(t,[(a,(150,258,1.12)),(c['base'],(150,264,1.26))]));dialv(v,t,218,72,lp(.22,.92,ss(t,a+.05,c['base']-.3)));LB(v,t,a+.04,c['base']-.04,'IT SETS YOUR',"BODY'S SPEED",None,RED)
    elif t<c['mgr']:
        a=c['base'];im,(x,y)=headscene(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.45,(146,230,1.3)),(c['mgr'],(x,y,4.6))]));LB(v,t,a+.04,c['mgr']-.04,'AT THE BASE','OF THE BRAIN',p(x,y),GOLD)
    elif t<c['lump']:               # the manager and the works
        m,l,s,w,h,u,q=[c[k] for k in('mgr','low','shout','work','tsh','much','quiet')]
        sk=ss(t,s-.02,s+.15)*(1-ss(t,u,u+.3));rg=sk;sl=ss(t,q+.05,q+.45);n=lp(lp(26,4,ss(t,l,l+.5)),lp(4,40,ss(t,w+.1,w+.7)),ss(t,w,w+.2)) if t<u else lp(40,130,ss(t,u,u+.7))*(1-.55*ss(t,q+.4,q+1.1))
        im,mo=world(t,0,nb=n,sk=sk,sleep=sl,ring=rg,pf=ss(t,w+.1,w+.4),glow=.25*ss(t,w+.1,w+.3)*(1-sl),win=1 if t>w else lp(1,.3,ss(t,l,l+.4)),sp=.34 if t<w else .5);dx,dy=shake(t-s-.02,7) if t>s else (0,0)
        cam=keys(t,[(m,(150,300,1.62)),(m+.35,(150,352,1.14)),(l-.05,(154,360,1.2)),(l+.32,(150,NY+212,1.12)),(s-.12,(150,NY+206,1.16)),(s+.16,(160,392,1.14)),(w-.12,(164,410,1.22)),(w+.18,(150,NY+206,1.12)),(h-.1,(150,NY+200,1.2)),(h+.22,(160,396,1.14)),(u-.1,(162,404,1.22)),(u+.25,(150,NY+190,1.12)),(q-.14,(150,NY+170,1.12)),(q+.2,(156,366,1.22)),(c['lump'],(156,372,1.34))]);v,p=viewT(im,cam[0]+dx,cam[1]+dy,cam[2]);meter(v,t,l+.05)
        LB(v,t,m+.03,l-.05,'THE MANAGER','',p(*GLP),GOLD);LB(v,t,l+.12,s-.05,'HORMONE','RUNS LOW',None,CYN);LB(v,t,s+.05,w-.04,'THE MANAGER','SHOUTS',None,RED,80);LB(v,t,w,h-.04,'WORK HARDER!','');LB(v,t,h,u-.04,'THAT SHOUT','IS TSH',p(*mo) if 0 else None,RED,80);LB(v,t,u+.05,q-.04,'TOO MUCH','HORMONE?',None,GOLD);LB(v,t,q+.03,c['lump']-.05,'THE MANAGER','GOES QUIET',None,CYN,80)
    elif t<c['needle']:             # a lump in one corner
        a,s,o,n=c['lump'],c['sit'],c['orr'],c['nob'];g=ss(t,c['lumpw']-.45,c['lumpw']+.25);ho=ss(t,o+.05,o+.3);sl=ss(t,n,n+.3)
        im,mo=world(t,g,ho,.75*ss(t,s-.15,s+.05)*(1-ho),nb=lp(22,8,ho),hotn=int(90*ss(t,o+.1,o+.7)),sleep=sl,man=t>n-.2);X0,Y0=PT['nod'][0],PT['nod'][1]+NY;v,p=viewT(im,*keys(t,[(a,(150,NY+220,1.14)),(c['lumpw']-.3,(176,NY+270,1.7)),(s,(196,NY+296,2.1)),(o-.05,(196,NY+298,2.3)),(o+.4,(184,NY+286,1.6)),(n-.1,(180,NY+280,1.6)),(n+.35,(156,372,1.2)),(c['needle'],(156,378,1.3))]));meter(v,t)
        LB(v,t,a+.05,s-.05,'ONE CORNER','HAS A LUMP',p(X0,Y0) if g>.3 else None);LB(v,t,s,o-.04,'JUST','SITTING THERE?',None,CYN);LB(v,t,o,n-.04,'OR MAKING','HORMONE ALONE?',None,GOLD);LB(v,t,n,c['needle']-.05,'IT LISTENS','TO NOBODY',None,RED)
    elif t<c['iflow']:
        a,k=c['needle'],c['knows']
        if t<k:
            im,_=world(t,1.,0,.3,nb=14,man=False);X0,Y0=PT['nod'][0],PT['nod'][1]+NY;h=t-a-.30;poke=ss(t,a+.05,a+.30);v,p=viewT(im,*keys(t,[(a,(226,NY+286,1.9)),(k,(230,NY+290,2.05))]));x,y=p(X0+4,Y0-4);wob=2*math.sin(h*40)*math.exp(-h*6) if h>0 else 0;q=v.copy();spr(v,SY,lp(x+90,x+2,poke)+wob,lp(y-60,y,poke)+wob,.56,34,SY['tip']);meter(v,t)
            if h>0:
                r=min(1,h/.12);yy=int(y-92-6*math.sin(h*8));cv2.circle(v,(x+10,yy),int(22*r),(18,16,24),-1);cv2.circle(v,(x+10,yy),int(20*r),(244,238,222),-1)
                if r>=1:txt(v,(x+11,yy+1),'?',VT(48),(206,44,58),'mm')
            LB(v,t,a+.03,k-.04,'A NEEDLE',"WON'T SAY")
        else:im,mo=world(t,1.,nb=14);v,p=viewT(im,*keys(t,[(k,(156,360,1.18)),(c['iflow'],(158,366,1.42))]));meter(v,t);LB(v,t,k+.03,c['iflow']-.05,'THE MANAGER','KNOWS',p(*GLP),GOLD)
    elif t<c['norm']:               # low voice: tracer scan
        a,s,e,h=c['iflow'],c['scan'],c['see'],c['harm']
        if t<e:
            im,_=world(t,1.,1.,0,nb=8,hotn=80,man=False);cy=lp(-120,NY+96,ss(t,s-.05,s+.35)) if t>s-.05 else -200;v,p=viewT(im,*keys(t,[(a,(176,NY+262,1.3)),(s,(150,NY+230,1.12)),(e,(150,NY+236,1.16))]))
            if t>s-.05:
                x,y=p(150,NY+92);y=int(lp(-120,y,ss(t,s-.05,s+.35)));n=(y+50)
                if t>s+.35:
                    for i in range(15):xx=36+i*14;k=((t*3+i*.37)%1);yy=int(lp(330,y+44,k));cv2.line(v,(xx,yy),(xx,yy+9),(255,206,90),2)
                spr(v,CM,x,y,.98)
            meter(v,t);LB(v,t,a+.05,s-.04,'TSH IS LOW','',None,CYN);LB(v,t,s,e-.04,'DO A','TRACER SCAN',None,GOLD)
        else:
            n=int(26000*ss(t,e-.05,e+1.3)**1.4)+200;im=tracer(t,n);v,p=view(im,*keys(t,[(e,(150,262,1.12)),(h,(160,268,1.25)),(c['norm'],(166,272,1.34))]));v[72:74]=(90,70,130);x,y=p(*PT['nod']);
            if t>e+.7:ringat(v,x,y,48,t,e+.7,(120,255,200) if t>h else (255,240,170))
            meter(v,t);LB(v,t,e+.03,h-.04,'IS THE LUMP','OVERWORKING?',None,GOLD);LB(v,t,h,c['norm']-.05,'MOSTLY HARMLESS','',None,GR)
    elif t<c['us']:                 # normal or high: skip it
        a,h,s=c['norm'],c['high'],c['skip'];sk=ss(t,h-.02,h+.2);im,mo=world(t,1.,0,.85,nb=16,sk=sk,ring=sk,pf=.0);v,p=viewT(im,*keys(t,[(a,(156,NY+250,1.12)),(h-.1,(160,NY+246,1.2)),(h+.18,(158,376,1.18)),(s-.08,(158,380,1.24)),(s+.14,(150,NY+214,1.12)),(c['us'],(150,NY+214,1.18))]))
        if t>s-.02:
            y=int(lp(-120,206,ss(t,s-.02,s+.14)));y-=int(260*ss(t,s+.42,s+.66));spr(v,CM,135,y,.86);
            if t<s+.44:cross(v,t-s-.16,40,y-46,190,96)
        meter(v,t);LB(v,t,a+.05,s-.04,'NORMAL OR HIGH?','',None,GR);LB(v,t,s,c['us']-.05,'SKIP THAT SCAN','')
    elif t<c['last']:               # ultrasound
        a,l,n=c['us'],c['usl'],c['node']
        if t<l:
            im=ramp(np.clip(.30+.10*noise(H,W,24,71)+.2*np.exp(-((X_-150)**2+(Y_-300)**2)/22000),0,.99),hx('050c1c 0a1a34 12305a 1c4a7c'),.9).astype(np.uint8);im[GBU['m']]=GBU['im'][GBU['m']];d=NKF[7];A=np.float32([[GSC*1.0,0,GAL[0]-150*GSC],[0,GSC,GAL[1]-260*GSC]]);aa=cv2.warpAffine(d['im'],A,(W,H),flags=0);f=np.clip((Y_-232)/24,0,1)*np.clip((452-Y_)/24,0,1);mm=(cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0)&(TL[:H,:W]<f);im[mm]=aa[mm]
            x,y=lp(290,LMP[0]+5,ss(t,a+.03,a+.36)),lp(250,LMP[1]-2,ss(t,a+.03,a+.36));x+=5*math.sin((t-a)*5)*ss(t,a+.36,a+.6);v,p=view(im,*keys(t,[(a,(150,280,1.2)),(a+.4,(164,320,1.75)),(l,(170,330,2.0))]));px,py=p(x,y);spr(v,PR,px,py,.95,-24,PR['tip'])
            if t>a+.4:
                for i in range(5):r=int(((t*2.2+i/5)%1)*70);cv2.ellipse(v,(px,py),(r,r),0,52,122,(150,230,255),1)
            meter(v,t);LB(v,t,a+.05,l-.04,'NEXT','AN ULTRASOUND',None,CYN)
        else:
            im=echo(t);v,p=view(im,*keys(t,[(l,(150,240,1.12)),(l+.35,(196,250,1.7)),(n-.05,(204,250,1.75)),(n+.3,(204,246,1.32)),(c['last'],(206,248,1.36))]));meter(v,t);x,y=p(218,246);z=(p(219,0)[0]-p(218,0)[0]) or 1
            if t<n:ringat(v,x,y,int(34*1.72),t,l+.1)
            else:
                cv2.circle(v,(x,y),44,(150,130,70),1)
                for i,(a_,b_,c_,d_2,e_) in enumerate(USN):X1,Y1=p(a_,b_);ringat(v,X1,Y1,int(c_*1.35),t,n+.05+i*.13,(120,255,200))
            LB(v,t,l+.03,n-.04,'OF THE LUMP','',None,GOLD);LB(v,t,n,c['last']-.05,'AND THE NODES','AROUND IT',None,GR)
    elif t<c['few']:                # the order, the needle last
        a,pq,s,k=c['last'],c['pic'],c['size'],c['call']
        if t<pq:im,_=world(t,1.,0,.4,nb=14,man=False);v,p=viewT(im,*keys(t,[(a,(160,NY+262,1.25)),(pq,(166,NY+268,1.4))]));v[:]=(v*.55).astype(np.uint8);board(v,t,a-.02,((a+.02,('BLOOD',)),(a+.16,('ULTRASOUND',)),(a+.34,('NEEDLE',))),92,2 if t>a+.36 else None);LB(v,t,a+.30,pq-.04,'THE NEEDLE','COMES LAST',None,GOLD)
        else:
            im=echo(t);v,p=view(im,*keys(t,[(pq,(200,246,1.6)),(s,(214,246,2.1)),(c['few'],(214,240,2.2))]));x,y=p(218,246);ringat(v,x,y,66,t,pq+.02) if t<s else None;caliper(v,p(191,250),p(245,242),t,ss(t,s-.02,s+.22));caliper(v,p(215,223),p(221,269),t,ss(t,s+.08,s+.3))
            if t>k:
                u=ss(t,k,k+.30);spr(v,SY,lp(x+120,x+8,u),lp(y-108,y-6,u),.86,42,SY['tip'],shade=False)
            meter(v,t);LB(v,t,pq,s-.04,'IF THE PICTURE','',None,GOLD);LB(v,t,s,c['few']-.05,'AND THE SIZE','CALL FOR IT',None,GOLD)
    elif t<c['so']:                 # ten lumps
        a,k=c['few'],c['canc'];v=np.zeros((VH,VW,3),np.uint8);v[:]=WORK[300:300+VH,15:15+VW]
        for i in range(10):
            col_,row=i%3,i//3;x,y=(34+col_*86,78+row*82) if i<9 else (34+86,78+246);x,y=47+col_*88,132+row*80
            if i==9:x,y=135,132+3*80
            q=t-a-.02-i*.05
            if q<0:continue
            d=TEN[i];u=min(1,q/.14);bx,by=x-41,y-37;hot_=t>k+.02
            w,h=82,74;hh=max(2,int(h*u));y0=y-hh//2;v[y0+3:y0+hh+3,bx+3:bx+w+3]=(6,6,12);v[y0:y0+hh,bx:bx+w]=(24,20,44)
            sus=i==9;c_=((255,84,92) if hot_ and sus else (70,220,160) if hot_ else (120,110,160))
            if u>=1:
                o=2*math.sin(t*3+i);A=np.float32([[.74,0,x-52*.74],[0,.74,y-58*.74+o]]);aa=cv2.warpAffine(d['im'],A,(VW,VH),flags=0);mm=cv2.warpAffine(d['m'].astype(np.uint8),A,(VW,VH),flags=0)>0;nd=cv2.warpAffine((np.array(d['names']+[''])[d['pid']]=='nod').astype(np.uint8),A,(VW,VH),flags=0)>0;b=np.zeros((VH,VW),bool);b[y-hh//2+2:y+hh//2-2,bx+2:bx+w-2]=True;mm&=b;v[mm]=aa[mm];nd&=b
                if hot_:
                    z=nd&(TL[:VH,:VW]<(.70 if sus else .55));zz=z&(X_[:VH,:VW]<x-13) if sus else z&False;z&=~zz;v[z]=TW(v[z]*.35+np.array((80,220,160))*.65);v[zz]=TW(v[zz]*.25+np.array((236,40,56))*.75)
            cv2.rectangle(v,(bx,y0),(bx+w-1,y0+hh-1),(12,10,20),3);cv2.rectangle(v,(bx+1,y0+1),(bx+w-2,y0+hh-2),c_,1 if not(sus and hot_) else 2)
            if sus and hot_ and u>=1:e=np.zeros((VH,VW),np.uint8);cv2.rectangle(e,(bx+1,y0+1),(bx+w-2,y0+hh-2),1,2);v[(e>0)&(X_[:VH,:VW]>x+8)]=(70,220,160)
        LB(v,t,a+.05,c['so']-.05,'FEWER THAN 1 IN','10 IS CANCER',None,GR,382 if 0 else 24)
    else:                           # do not stab first; ask the manager
        a,k=c['so'],c['ask']
        if t<k:
            im=woman(t,1.,False,(.14,-.14),.8,44,1.);v,p=view(im,*keys(t,[(a,(150,224,1.12)),(k,(152,228,1.15))]));x,y=p(LMP[0]-46,LMP[1]+16);bk=ss(t,a+.80,a+1.05);spr(v,SYL,lp(x-110,x,ss(t,a,a+.22))-110*bk,lp(y+40,y,ss(t,a,a+.22))+40*bk,.50,40,SYL['tip'])
            z=card(v,t-a-.12,'NEEDLE IT','FIRST',22);cross(v,t-a-.58,*z)
        else:
            sk=.55*(1 if (t-k)%.8<.5 else 0);im,mo=world(t,1.,nb=20,sk=sk,ring=.8);v,p=viewT(im,*keys(t,[(k,(160,350,1.45)),(k+.35,(158,372,1.16)),(LOOP,(158,378,1.26))]));meter(v,t);LB(v,t,k+.02,LOOP-.04,'ASK','THE MANAGER',None,GOLD)
    return cuts(v,t,C,['think','makes','speed','base','mgr','needle','knows','iflow','see','norm','us','usl','last','pic','few','so','ask',LOOP])
GBU=glass(BU,.52)
if __name__=='__main__':main('quietmanager',frame,DUR,sys.argv)
