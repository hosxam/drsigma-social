"""Hot flush: a jumpy nerve cell tells the brain's thermostat there is a fire. There is none."""
import sys;sys.path.insert(0,'/home/claude/px/vid/falsefire')
from ffset import *
import kit
from facep import paint
C,DUR=cues('falsefire',dict(every=('everyones in',0,-.06),why=('so why',0,-.06),deep=('deep in',0,-.08),thermo=('theres a thermostat',0,-.05),next=('next to',0,-.08),shout=('can shout',0,-.04),too=('too hot',0,-.05),years=('for years',0,-.08),one=('one hormone',0,-.05),oes=('estrogen',0,-.06),fifty=('shes 51',0,-.08),drop=('the hormone is',0,-.08),jumpy=('and those',0,-.05),fire=('one shouts',0,-.08),bel=('the thermostat believes',0,-.06),ves=('the vessels',0,-.08),open=('fly open',0,-.06),sweat=('sweat pours',0,-.05),body=('her body',0,-.08),never=('that was never',0,-.06),fever=('is it a',0,-.08),no=('no in',0,-.03),fv=('in a fever',0,-.08),hold=('holds onto',0,-.05),hers=('shes throwing',0,-.08),flush=('thats a hot',0,-.08),ruin=('if its ruining',0,-.08),back=('giving the',0,-.08),works=('works best',0,-.05),ask=('but ask',0,-.08),breast=('breast cancer',0,-.05),clot=('or a clot',0,-.05),suit=('hormones may',0,-.05),other=('other treatments',0,-.08),womb=('and does she',0,-.08),alone=('estrogen alone',0,-.08),grow=('makes the',0,-.05),so=('so with',0,-.08),second=('a second',0,-.05),prot=('to protect',0,-.05),without=('without one',0,-.08),usual=('usually',0,-.05),office=('the office is still',0,-.08),now=('now shed',0,-.05),jack=('jacket back',0,-.05)),tail=1.25)
c=C;LOOP=round(DUR-.40,3)
# ================================================================= the woman
PLU=hx('14060f 260c1e 3c142e 54203f 6c3050 854462 9d5e78 b57e92 cca2b0 e2c8d0')
def fixup(d,ycut):
    """bare forearm behind the sleeve becomes sleeve"""
    k=(d['id']=='hand')&(Y>ycut);g=(d['im']@np.array([.3,.59,.11]))/255.;d['im'][k]=ramp(np.clip(g*.72,0,.99),PLU,.7)[k];d['im'][k&(np.roll(d['id'],1,1)!='hand')&(np.roll(d['id'],1,1)!='sleeve')&(np.roll(d['id'],1,1)!='tunic')]=(24,8,18);return d
def patch(d,x0,x1,y0,y1,dx,dy=0):
    a=d['im'];q=np.roll(np.roll(a,-dx,1),-dy,0);k=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);e=np.minimum(np.minimum(X-x0,x1-1-X),np.minimum(Y-y0,y1-1-Y));k&=TL[:H,:W]<(e+1)/4.;a[k]=q[k]
WI=[fixup(d,322) for d in pk('wide')];FN=[fixup(d,398) for d in pk('fan')];JK=pk('jkt');BIG=pk('big')
for d in WI[1:]:patch(d,40,60,338,402,20)
patch(WI[0],32,60,312,402,27);patch(WI[0],98,175,486,500,0,-16)
for x in(62,214):patch(WI[0],x-8,x+9,244,262,0,14)
CO=pk('coll')
FC={}
def face(d,key,o=1.,worry=0.,gaze=(0,0),smile=0.,flush=0.,sweat=0.):
    k=(key,round(o,1),round(worry,1),round(gaze[0]*8),round(gaze[1]*8),round(smile,1),round(flush*8))
    if k not in FC:
        if len(FC)>110:FC.clear()
        a=paint(d['im'],d['P'],d['face'],o=o,worry=worry,gaze=gaze,smile=smile).astype(float);f=d['face'];P=d['P']
        if flush>0:
            x,y=P[...,0]+.0065,P[...,1];w=np.clip(.62+.55*np.exp(-(((np.abs(x)-.040)/.024)**2+((y-.727)/.024)**2))+.25*np.exp(-((y-.80)/.02)**2)-.35*np.exp(-(((np.abs(x)-.037)/.016)**2+((y-.764)/.008)**2)),0,1)*round(flush*8)/8;g=f&(dz(H,W)<w*1.15);a[g]=a[g]*np.array([.94,.66,.60])+np.array([30,8,10])
        FC[k]=TW(a)
    return FC[k]
SWP=('2a6a9a 4a9cd0 8cd0f0 d0f2ff ffffff ffffff',(20,50,84))
def sweatface(im,t,cx,cy,s,k):
    """beads that grow on the forehead and cheeks and run"""
    if k<=0:return
    r=np.random.default_rng(31)
    for i in range(int(17*k)):
        fh=i%2==0;a=r.uniform(-.62,.62) if fh else r.choice([-1,1])*r.uniform(.60,.92);top=r.uniform(-.88,-.74) if fh else r.uniform(.30,.62);u=(t*.42*r.uniform(.7,1.3)+r.uniform())%1;x=cx+a*42*s*(1 if top<-.4 else .95);y=cy+top*52*s
        run=max(0,u-.55)*2.2*(9 if fh else 24)*s;R=(1.1+1.5*min(1,u*2.2))*s
        if run>2:cv2.line(im,(int(x),int(y)),(int(x),int(y+run)),(250,214,196),1)
        bead(im,x,y+run,R,SWP)
def fk(t):return .5-.5*math.cos(2*math.pi*2.5*t)
def colleague(im,t,x,y,w):
    d=CO[w];i=int(1.5+1.5*math.sin(t*1.9+(0 if w=='m' else 2)));i=min(2,max(0,i));j=round(.9*math.sin(t*47+(0 if w=='m' else 1)));a=d[i];dm=TW(a['im']*np.array([.70,.80,.98]));spr(im,dm,a['m'],x+j,y,.86,0,(100,60),shade=.35)
    u=(t*.55+(.0 if w=='m' else .5))%1               # cold breath
    if u<.6:
        for q in range(5):r=int(3+15*u);X0,Y0=int(x+(17 if w=='m' else -17)+(1 if w=='m' else -1)*(26*u)+q*3-6),int(y+27-10*u+3*math.sin(q*2));k=((X-X0)**2+(Y-Y0)**2<r*r)&(TL[:H,:W]<.34*min(1,u*8)*(1-u/.6));tint(im,k,(236,248,255),.7)
def cold(im,t,n=34):
    """air pouring out of the unit"""
    r=np.random.default_rng(7)
    for i in range(n):
        u=(t*r.uniform(.7,1.2)+r.uniform())%1;x=r.uniform(124,218)+(r.uniform(-70,70))*u;y=84+190*u;L=int(5+7*u);k=(214,240,255) if i%2 else (150,196,226)
        if TL[i%8,(i*3)%8]<1-u*.8:cv2.line(im,(int(x),int(y)),(int(x+2*math.sin(u*6+i)),int(y+L)),k,1)
OX,OY=8,44
def office(t,st,fl=0.,sw=0.,o=1.,worry=.2,gaze=(0,0),smile=0.,k=None,fold=False,jq=-1,shiver=0.,bl=False,up=0.):
    """wide: she sits at her desk, two frozen colleagues behind. st: 'jkt' | 'plain' | 'fan'. jq: jacket fling 0..1 (off)"""
    im=OFF.copy();cold(im,t);colleague(im,t,44,94,'m');colleague(im,t,247,92,'f')
    d=WI[0] if st=='jkt' else WI[1] if st=='plain' else WI[2+int(round(cl(k)*7))];b=int(round(1.0*math.sin(t*2.1)))+(int(round(.9*math.sin(t*50)*shiver)));a=face(d,st+(str(int(round(cl(k)*7))) if st=='fan' else ''),.08 if bl else o,worry,gaze,smile,fl)
    s=np.roll(np.roll(d['m'],OY+8,0),OX+10,1)&(Y>OY);z=s&(TL[:H,:W]<.6);im[z]=TW(im[z]*.55)
    if up>0 and st=='fan':              # the arm swings up with the folder
        ar=np.isin(d['id'],['hand','sleeve','fold','fold2','page']);p=WI[1];a0=face(p,'plain',o,worry,gaze,smile,fl);paste(im,a0,p['m'],OX,OY+b);A=cv2.getRotationMatrix2D((262,404),-78*up,1);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(ar.astype(np.uint8),A,(W,H),flags=0)>0;paste(im,aa,mm,OX,OY+b+40*up)
    else:paste(im,a,d['m'],OX,OY+b)
    sweatface(im,t,OX+137,OY+170+b,.72,sw)
    if jq>=0:                           # the jacket leaves (or comes back)
        j=WI[0];jm=(j['id']=='jacket');u=jq;spr(im,j['im'],jm,OX+130+250*u+20*math.sin(u*6),OY+330-150*u+170*u*u,1-.12*u,-75*u,(130,330),shade=.3)
    desk(im,432,True,fold);return im
def wind(im,t,x,y,s=1.):
    for i in range(4):
        u=(t*2.5+i*.25)%1;X0=x-62*s*u;Y0=y-34*s+i*24*s;cv2.ellipse(im,(int(X0),int(Y0)),(int(16*s),int(9*s)),0,200,320,(24,44,70),3);cv2.ellipse(im,(int(X0),int(Y0)),(int(16*s),int(9*s)),0,200,320,(236,250,255),1)
def close(t,fl=1.,sw=1.,o=1.,worry=.8,gaze=(.0,0),bl=False):
    im=OFC.copy();k=fk(t);i=int(round(k*7));d=FN[i];b=int(round(1.3*math.sin(t*2.1)));a=face(d,'c%d'%i,.08 if bl else o,worry,gaze,0,fl);s=np.roll(np.roll(d['m'],8,0),12,1);z=s&(TL[:H,:W]<.6);im[z]=TW(im[z]*.5);paste(im,a,d['m'],0,b);sweatface(im,t,119,172+b,1.,sw);return im
def big(t,fl=0.,sw=0.,o=1.,worry=.2,gaze=(0,0),smile=0.,bl=False,bgim=None):
    im=(OFC if bgim is None else bgim).copy();d=BIG[0];b=int(round(1.3*math.sin(t*2.1)));a=face(d,'big',.08 if bl else o,worry,gaze,smile,fl);s=np.roll(np.roll(d['m'],8,0),12,1);z=s&(TL[:H,:W]<.6);im[z]=TW(im[z]*.5);paste(im,a,d['m'],0,b);sweatface(im,t,154,190+b,1.42,sw);return im
def blink(t):return 2.4<t%3.7<2.52
# ================================================================= night
def _pillow():
    im=ramp(np.clip(.34+.06*noise(H,W,20,4)+.05*np.sin((X*.5+Y)/17.+2*noise(H,W,40,8)),0,.99),hx('1a1838 2a2a56 3e4278 565e9a 7480ba 98a4d4 c0caec'),.9).astype(np.uint8)
    e=((np.abs(X-150)/138.)**3.2+(np.abs(Y-190)/176.)**3.2);k=e<1;f=.10*np.sin(np.arctan2(Y-190,X-150)*9+2*noise(H,W,30,2))*np.clip(np.hypot(X-150,Y-190)/150-.55,0,1);v=.86-.30*e-.0006*(X-60)-.22*np.exp(-((X-160)**2+(Y-190)**2)/11000)+f+.02*noise(H,W,3,3);im[np.roll(k,9,0)&~k]=(16,14,40);im[k]=ramp(np.clip(v,0,.99),hx('2a2c5a 444a82 646eaa 8a96cc b4bee6 dce2f8 fafcff'),.9)[k];im[k&(np.abs(e-.90)<.012)]=(90,100,156);return im
PIL=cache('pillow',_pillow)
def _duvet():
    top=424+7*np.sin(X/26.)+4*np.sin(X/11.+1);m=Y>top;v=.55+.10*np.sin((X+.35*Y)/19.+2*noise(H,W,34,6))+.05*noise(H,W,9,4)-.0009*(X-100);im=ramp(np.clip(v,0,.99),hx('0c2030 143448 1e4e66 2e6c84 4a90a4 7ab8c4 b8e0e2'),.9).astype(np.uint8);k=m&(Y<top+16);im[k]=ramp(np.clip(v+.22,0,.99),hx('2a2c5a 444a82 646eaa 8a96cc b4bee6 dce2f8 fafcff'),.9)[k];im[np.abs(Y-top)<1.3]=(12,12,34);im[np.abs(Y-top-16)<.8]=(12,20,40);return im,m
DUV=cache('duvet',_duvet)
def night(t):
    bl=(t*1.1)%1.6>1.45;g=.35*math.sin(t*2.6);im=big(t,.75,1.,.72,.7,(g,.05),0,bl,PIL);dy=int(2*math.sin(t*2.2));a,m=DUV;paste(im,a,m,0,dy)
    im=im.astype(float)*np.array([.62,.66,1.0]);x=(X*.8+Y*.55-t*0);beam=((x%150)>40)&((x%150)<104)&(np.abs(((x%150)-72))>3);im[beam]*=np.array([1.36,1.34,1.16]);return TW(im)
# ================================================================= the score: what the brain says against the real temperature
def gauges(v,t,t0,val,t1=1e9,y=24):
    u=ss(t,t0,t0+.18)*(1-ss(t,t1-.15,t1))
    if u<=0:return
    y=int(lp(-62,y,u));hot=val>.7;w,h=119,50
    for x,nm,tx,col in((12,'BRAIN SAYS','TOO HOT' if hot else 'FINE',(255,92,70) if hot else (92,226,170)),(139,'REAL TEMPERATURE','NORMAL',(92,226,170))):
        a=max(0,y-2);v[a+4:max(0,y+h+4),x+2:x+w+4]=(8,6,10);v[a:max(0,y+h+2),x-2:x+w+2]=(214,150,84);v[a:max(0,y+h+1),x-1:x+w+1]=(48,20,14);v[max(0,y):max(0,y+h),x:x+w]=(26,12,16)
        if y<0:continue
        txt(v,(x+6,y+4),nm,SK,(244,206,160));fl=hot and x<100 and int(t*7)%2;txt(v,(x+6,y+24),tx,VT(32),(255,232,206) if fl else col,'lm')
        f=val if x<100 else .42;c_=[(36,130,196),(56,176,170),(92,200,120),(160,200,80),(240,190,60),(244,130,40),(230,70,36),(196,30,30)]
        for i in range(8):v[y+40:y+45,x+6+i*13:x+17+i*13]=c_[i]
        m=int(x+6+cl(f+(.012*math.sin(t*31) if hot and x<100 else .004*math.sin(t*3)))*102);v[y+36:y+48,m-1:m+3]=(20,8,12);v[y+37:y+47,m:m+2]=(255,250,236)
def tag(v,x,y,s,col):w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;v[y+2:y+33,x+2:x+w+3]=(8,6,10);v[y-1:y+31,x-1:x+w+1]=(18,16,24);v[y:y+30,x:x+w]=col;txt(v,(x+6,y),s,VT(32),(255,250,240));return w
# ================================================================= pipes and gates
def _pipes():
    im=WALLS[480].copy()
    for x in(150,350):
        u=(np.arange(480)[None]-x)/31.;yy=np.arange(H)[:,None];k=(np.abs(u)<1)&(yy<246);v=.30+.0*yy-.16*u+.42*np.exp(-((u+.55)/.12)**2)+.16*np.exp(-((u-.7)/.12)**2);im[k]=ramp(np.clip(np.broadcast_to(v,(H,480)),0,.99),hx('120a14 221420 3a2434 5a4256 8a7488 c4b4c4 f4ecf4'),.7)[k];e=(np.abs(np.abs(u)-1)<.06)&(yy<246);im[np.broadcast_to(e,(H,480))]=(250,226,190)
        for y in(24,140,246):
            q=(np.abs(u)<1.28)&(np.abs(yy-y)<8);im[q]=ramp(np.clip(np.broadcast_to(.66-.42*u-.02*np.abs(yy-y),(H,480)),0,.99),hx('241004 48240a 703c12 985a1c bc7c2c d89e44 ecbe68 f8da98'),.7)[q];q2=(np.abs(u)<1.30)&((np.abs(yy-y)==8));im[q2]=(20,8,10)
    return im
PIP=cache('pipes',_pipes)
def capsule(im,x,y,a,p):
    dx,dy=math.cos(a)*4,math.sin(a)*4;bead(im,x-dx,y-dy,4.6,p);bead(im,x+dx,y+dy,4.6,('4a5a5a 8aa09c c0d2ce e4f0ec ffffff ffffff',(4,34,30)))
def pipes(t,g1,g2,hot1,hot2,t0):
    """g = gate closed 0..1 ; gold stream on the left, other medicines on the right"""
    im=PIP.copy()
    for x,g,kind in((150,g1,0),(350,g2,1)):
        if kind==1 and g>=1:n=9
        else:n=17
        r=np.random.default_rng(5+kind);sh=c['ask'] if kind==0 else 1e9
        for i in range(26):                                    # stacked on the gate when shut
            if g>=.6 and kind==0:
                row,cl_=divmod(i,5);land=sh+.25+i*.045;yT=193-row*11;xT=x-22+cl_*11+(row%2)*3-1;u=ss(t,land-.35,land);
                if u>0:bead(im,xT,lp(-20,yT,u*u)+.5*math.sin(t*9+i),5.8)
            elif g>=.6 and i<12:row,cl_=divmod(i,4);capsule(im,x-20+cl_*13,192-row*13,.6*i,MIP)
        if g<.6:
            for i in range(n):
                u=(t*.95+i/n)%1;y=-10+286*u;X0=x+r.uniform(-20,20)
                bead(im,X0,y,5.8) if kind==0 else capsule(im,X0,y,t*3+i,MIP)
        elif kind==0:pass
        off=int(lp(104,0,g));gx=x+off;spr(im,GT['im'],GT['m'],gx+0,206,.98 ,0,(100-.45*36,30),shade=.5)
        lamp=(255,70,60) if g>.6 else (80,236,160);cv2.circle(im,(x-46,206),8,(16,8,14),-1);cv2.circle(im,(x-46,206),6,lamp,-1);im[202:205,x-49:x-46]=(255,250,240)
        hot=hot1 if kind==0 else hot2;d=NV[1];a=d['a'];k=dz(*d['m'].shape)<hot;a=a.copy();a[k]=d['b'][k];j=1.4*hot*math.sin(t*57);y=318;sm=np.zeros_like(d['m']);sm[:]=d['m'];sm[:int(d['c'][1]-40)]=False;spr(im,a,sm,x+j,y,1.16,0,d['c'],shade=.5)
        if g<.6:
            for s in range(5):q=NV[1]['seat'][s];z=(q[0]-d['c'][0])*1.16+x,(q[1]-d['c'][1])*1.16+y;(bead(im,z[0],z[1],6.) if kind==0 else capsule(im,z[0],z[1],s,MIP))
    return im
def askpanel(v,t):
    a=c['ask']+.55;u=ss(t,a,a+.16)
    if u<=0:return
    x,y,w,h=17,26,236,98;hh=max(3,int(h*u));y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(10,6,10);v[y0-2:y0+hh+2,x-2:x+w+2]=(18,16,24);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if u<.95:return
    txt(v,(x+w//2,y+18),'ASK FIRST',VT(32),(196,40,40),'mm');v[y+32:y+34,x+10:x+w-10]=(196,40,40)
    for i,(q,s) in enumerate(((c['breast'],'BREAST CANCER?'),(c['clot'],'A CLOT BEFORE?'))):
        yy=y+38+i*29;cv2.rectangle(v,(x+12,yy+5),(x+30,yy+23),(22,18,30),2)
        if t>q:txt(v,(x+40,yy),s[:int((t-q)*40)],VT(32),(22,18,30));txt(v,(x+22,yy+14),'?',VT(32),(196,40,40),'mm') if t>q+.3 else None
# ================================================================= womb
WBG=ramp(np.clip(.30+.07*noise(H,W,24,41)+.05*noise(H,W,6,42)+.26*np.exp(-((X-150)**2+(Y-210)**2)/15000),0,.99),hx('04161a 08242a 0e363c 164c50 246868 3e8a84 66b0a4'),.9).astype(np.uint8)
for q in range(0,W,20):WBG[::3,q]=(40,100,100)
for q in range(0,H,20):WBG[q,::3]=(40,100,100)
WC=WO['c']
def womb(t,g,gold=0.,vio=0.,cy=212,sc=1.02,im=None,cx=150,ghost=False,n=15,br=True):
    im=WBG.copy() if im is None else im;f=WO['f'][int(round(cl(g)*9))]
    if ghost:
        e=WO['line']&(np.abs(X[:270,:290]-145)<66)&((X[:270,:290]*1.0+Y[:270,:290]+t*14)%14<8);z=np.zeros_like(f);z[:]=(196,236,226);k=cv2.dilate(e.astype(np.uint8),np.ones((2,2)))>0;s=(WO['m'])&(np.abs(X[:270,:290]-145)<66)&(dz(270,290)<.10);spr(im,z,s,cx,cy,sc,0,WC);spr(im,z,k,cx,cy,sc,0,WC)
    else:spr(im,f,WO['m'],cx,cy,sc*(1+(.008*math.sin(t*2.2) if br else 0)),0,WC,shade=.5)
    r=np.random.default_rng(3)
    for kind,am in((0,gold),(1,vio)):
        for i in range(int(n*am)):
            s=-1 if (i+kind)%2 else 1;u=(t*.5*r.uniform(.8,1.2)+r.uniform())%1;y0=r.uniform(-90,40);P=(cx+s*175*sc,cy+y0*sc),(cx+s*85*sc,cy+(-85+y0*.3)*sc),(cx+s*r.uniform(8,34)*sc,cy+r.uniform(-52,-14)*sc);w=ss(u,0,.8);x=(1-w)**2*P[0][0]+2*w*(1-w)*P[1][0]+w*w*P[2][0];y=(1-w)**2*P[0][1]+2*w*(1-w)*P[1][1]+w*w*P[2][1]
            if u<.95:bead(im,x,y,5.8*(.6+.4*sc),VIP if kind else GOP)
    return im
def panes(t,a):
    """with a womb two hormones, without one usually one"""
    L=womb(t,.10,.8,.8,200,.50,cx=66,n=6,br=False);R=WBG.copy()*0+TW(WBG*np.array([.8,.8,1.25]));R=womb(t,0,0,0,200,.50,im=R,cx=66,ghost=True)
    v=np.zeros((VH,VW,3),np.uint8);k=ss(t,a,a+.22);o=20;v[:,:135]=L[o:o+VH,:135];R0=R[o:o+VH,:135];xs=int(lp(VW,135,k));v[:,xs:]=R0[:,:VW-xs]
    if k<1:q=womb(t,.10,.6,.6);f,_=view(q,150,240,1.12);v[:,:xs]=np.where(np.arange(xs)[None,:,None]<int(135*k),v[:,:xs],f[:,:xs])
    for x,two in((67,True),(202,False)):
        if two and k<1 or not two and t<c['usual']-.1:continue
        u=1 if two else ss(t,c['usual']-.1,c['usual']+.12);y=int(lp(420,312,u))+int(2*math.sin(t*3))
        for j,(dx,p) in enumerate(((-24,GOP),(24,VIP)) if two else ((0,GOP),)):bead(v,x+dx,y,17,p)
        if two:cv2.line(v,(x-4,y),(x+4,y),(255,250,236),3);cv2.line(v,(x,y-4),(x,y+4),(255,250,236),3)
    if k>=1:v[:,133:137]=(14,12,20);v[:,134:136]=(246,241,226);tag(v,24,78,'WOMB',(168,52,70));tag(v,146,78,'NO WOMB',(52,74,140))
    return v
# ================================================================= the film
PT_=(138,198)
def headscene(t):
    im=HDB.copy();x,y=PT_;p=.5+.5*math.sin(t*9);dd=np.hypot(X-x,Y-y);k=(dd<26)&(TL[:H,:W]<.8*(1-dd/26)*(.6+.4*p));tint(im,k,(255,170,70),.7);k=np.abs(dd-(9+3*p))<1;im[k]=(255,226,150);return im
def _hd():
    d=pk('head');im=ramp(np.clip(.24+.08*noise(H,W,24,71)+.26*np.exp(-((X-140)**2+(Y-190)**2)/20000),0,.99),WP,.9).astype(np.uint8);a=np.roll(d['g']['im'],-17,1);m=np.roll(d['g']['m'],-17,1);m[:,-17:]=False;g=glass(a,m,.60);im[m]=g[m];b=d['b'];k=np.roll(np.roll(b['m'],-12,0),-17,1);im[k]=np.roll(np.roll(b['im'],-12,0),-17,1)[k];return im
HDB=cache('hd',_hd);PT_=(138-17+3,198-12)
def nv(t):return .42+.012*math.sin(t*2.2)
def frame(t):
    t=float(t)
    if t<c['every'] or t<c['why']:
        off=ss(t,.10,.42);fl=ss(t,.12,.6);sw=ss(t,.5,1.2)
        if t<.10:im=office(t,'jkt',0,0,1.,.1,(0,0),.35,fold=True)
        elif t<.26:im=office(t,'plain',fl,0,1.15,.7,(0,0),jq=(t-.10)/.42,fold=True)
        else:im=office(t,'fan',fl,sw,1.1,.8,(.18,.02),k=fk(t),jq=(t-.10)/.42 if t<.52 else -1,up=1-ss(t,.24,.44),bl=blink(t))
        e=c['every'];dx,dy=shake(t-.30,4);cx,cy,z=keys(t,[(0,(150,262,1.12)),(e-.1,(150,268,1.14)),(e+.35,(128,232,1.24)),(c['why'],(134,222,1.30))]);v,p=view(im,cx+dx,cy+dy,z)
        LB(v,t,.04,e-.05,'THE OFFICE','IS FREEZING',None,BLU);LB(v,t,e,c['why']-.04,"EVERYONE'S","IN A JACKET",None,BLU)
    elif t<c['deep']:
        a=c['why'];im=close(t,1,1,1.12,.85,(.22 if t<a+.9 else -.05,.05),blink(t+.4));v,p=view(im,*keys(t,[(a,(140,236,1.12)),(c['deep'],(132,206,1.34))]));LB(v,t,a+.03,c['deep']-.05,'SO WHY IS SHE','FANNING HERSELF?',None,RED)
    elif t<c['thermo']:
        a=c['deep'];im=headscene(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.25,(148,240,1.2)),(c['thermo'],(PT_[0],PT_[1],3.6))]));LB(v,t,a+.02,c['thermo']-.02,'DEEP IN','THE BRAIN',None,GOLD)
    elif t<c['years']:
        a,n_,s,h=c['thermo'],c['next'],c['shout'],c['too'];sh=ss(t,s-.1,s+.12)*(1-ss(t,c['years']-.25,c['years']-.05));im,P=world(t,nv(t)+.5*ss(t,h+.1,h+.35)*(1-ss(t,c['years']-.3,c['years'])),(0,sh,0),(0,2.2*sh,0),-9,(t-h)/.35 if t>h-.05 else -1,1,rings=ss(t,h,h+.1)*(t<c['years']-.1))
        v,p=view(im,*keys(t,[(a,(150,140,1.35)),(n_-.05,(150,146,1.62)),(n_+.5,(150,268,1.28)),(s,(150,262,1.3)),(h-.05,(150,262,1.3)),(h+.3,(150,224,1.14))]))
        LB(v,t,a+.05,n_-.03,"THERE'S A",'THERMOSTAT',None,GOLD);LB(v,t,n_+.12,h-.04,'NERVE CELLS','THAT CAN SHOUT',None,(48,170,160));LB(v,t,h,c['years']-.03,'"TOO HOT!"','',None,RED)
    elif t<c['fifty']:
        a=c['years'];im,P=world(t,nv(t),n=15,arrive=c['one']-.45);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(c['one'],(150,280,1.35)),(c['oes'],(150,292,1.46)),(c['fifty'],(150,286,1.40))]));LB(v,t,a+.05,c['one']-.03,'FOR YEARS','',None,GOLD,40);LB(v,t,c['one'],c['oes']-.03,'ONE HORMONE','KEPT THEM CALM',None,GOLD);LB(v,t,c['oes'],c['fifty']-.04,'OESTROGEN','',None,GOLD)
    elif t<c['drop']:
        a=c['fifty'];im=big(t,0,0,1.,.15,(0,0),.35,blink(t+1.));v,p=view(im,*keys(t,[(a,(152,240,1.12)),(c['drop'],(154,226,1.22))]));LB(v,t,a+.03,c['drop']-.03,"SHE'S 51 NOW",'',None,GOLD)
    elif t<c['ves']:
        a,j,f,b=c['drop'],c['jumpy'],c['fire'],c['bel'];n=lp(16,-9,ss(t,a+.15,j+.5));w=ss(t,j,j+.4);h=ss(t,f,f+.12);im,P=world(t,lp(nv(t),.95,ss(t,b-.25,b+.02))+(.02*math.sin(t*40) if t>b else 0),(.35*w*(.5+.5*math.sin(t*9)),lp(.45*w*(.5+.5*math.sin(t*12)),1,h),.35*w*(.5+.5*math.sin(t*7+2))),(1.7*w,1.7*w+2*h,1.7*w),n,(t-f-.06)/.42 if t>f else -1,1,glow=ss(t,b,b+.2)*(.75+.25*math.sin(t*11)),rings=h)
        dx,dy=shake(t-b,5);cx,cy,z=keys(t,[(a,(150,282,1.36)),(j,(150,290,1.42)),(f,(150,282,1.5)),(f+.35,(150,214,1.13)),(c['ves'],(150,206,1.18))]);v,p=view(im,cx+dx,cy+dy,z)
        LB(v,t,a+.04,j-.03,'THE HORMONE','IS DROPPING',None,GOLD);LB(v,t,j,f-.03,'THE CELLS','GET JUMPY',None,RED);LB(v,t,f,b-.03,'ONE SHOUTS','',None,RED);LB(v,t,b,c['ves']-.03,'THE THERMOSTAT','BELIEVES IT',None,RED)
        if t>b:edge(v,(216,60,30)) if int(t*6)%2 else 0
    elif t<c['body']:
        a,o,s=c['ves'],c['open'],c['sweat'];d=.03+.97*ss(t,o,o+.28);im=skin(t,d,ss(t,s,s+.7),ss(t,o+.1,o+.5)*.7);v,p=view(im,*[i+k for i,k in zip(keys(t,[(a,(150,262,1.12)),(o,(150,256,1.30)),(s-.1,(150,240,1.22)),(s+.4,(140,196,1.42)),(c['body'],(146,200,1.36))]),(*shake(t-o,6),0))])
        gauges(v,t,a+.1,.95,c['body']+9);LB(v,t,a+.05,o-.02,'VESSELS IN','HER SKIN',None,RED);LB(v,t,o,s-.03,'FLY OPEN','',None,RED);LB(v,t,s,c['body']-.03,'SWEAT POURS OUT','',None,CY)
    elif t<c['fever']:
        a,n_=c['body'],c['never'];op=ss(t,n_-.10,n_+.35);im=boiler(t,op,1-.8*ss(t,n_+.1,n_+.5));dx,dy=shake(t-n_-.30,4);cx,cy,z=keys(t,[(a,(150,236,1.12)),(n_-.1,(150,250,1.2)),(n_+.45,(150,282,1.7))]);v,p=view(im,cx+dx,cy+dy,z);gauges(v,t,-9,.95,n_);LB(v,t,a+.04,n_-.03,'HER BODY','FIGHTS A FIRE',None,RED);LB(v,t,n_,c['fever']-.03,'THERE NEVER','WAS A FIRE',None,CY)
    elif t<c['fv']:
        a=c['fever'];im=big(t,1,1,1.05,.8,(.05,.0),0,blink(t));v,p=view(im,*keys(t,[(a,(152,250,1.12)),(c['fv'],(152,246,1.2))]));x=card(v,t-a-.05,"IT'S A",'FEVER',300)
        if t>c['no']:cross(v,t-c['no'],*x)
    elif t<c['flush']:
        a,h,r=c['fv'],c['hold'],c['hers'];k=ss(t,r,r+.25);L=skin(t,0,0,1.,True);lv,_=view(L,82,268,1.16);v=lv
        if t>=r:
            R=skin(t,1,1,1.,False);rv,_=view(R,178,268,1.16);xs=int(lp(VW,135,k));L2=lv[:,67:202];v=np.zeros_like(lv);v[:,:135]=L2;v=np.where(np.arange(VW)[None,:,None]<xs,np.concatenate([L2,lv[:,135:]],1) if k<1 else v,0).astype(np.uint8);v[:,xs:]=rv[:,67:67+VW-xs]
            v[:,max(0,xs-2):xs+2]=(14,12,20);v[:,max(0,xs-1):xs+1]=(246,241,226);tag(v,16,30,'FEVER',(196,70,30));k>.95 and tag(v,152,30,'FLUSH',(40,120,180))
        else:tag(v,16,30,'FEVER',(196,70,30))
        LB(v,t,a+.05,r-.03,'A FEVER HOLDS','ON TO HEAT',None,RED);LB(v,t,r+.02,c['flush']-.03,"SHE'S THROWING",'HERS AWAY',None,CY)
    elif t<c['ruin']:
        im=close(t,1,1,1.05,.6,(.1,0),False);v,p=view(im,132,212,1.26);LB(v,t,c['flush']+.02,c['ruin']-.03,'A HOT FLUSH','',None,RED)
    elif t<c['back']:
        a=c['ruin'];im=night(t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['back'],(153,236,1.2))]));LB(v,t,a+.05,c['back']-.03,'IS IT RUINING','HER SLEEP?',None,BLU)
    elif t<c['ask']:
        a,w=c['back'],c['works'];k=ss(t,a+.45,w+.15);h=1-k;im,P=world(t,lp(.95,nv(t),k),(h*.8,h,h*.8),(2*h,2.4*h,2*h),15,-1,1,glow=.9*h,arrive=a-.05);v,p=view(im,*keys(t,[(a,(150,214,1.14)),(w,(150,226,1.16)),(c['ask'],(150,250,1.24))]));LB(v,t,a+.03,w-.03,'GIVE THE','HORMONE BACK',None,GOLD);LB(v,t,w,c['ask']-.03,'WORKS BEST','',None,GRN)
    elif t<c['womb']:
        a,s,o=c['ask'],c['suit'],c['other'];g1=ss(t,a+.05,a+.22);g2=1-ss(t,o+.25,o+.45);im=pipes(t,g1,g2,ss(t,a+.3,a+.9),1-ss(t,o+.4,o+.8),a);dx,dy=shake(t-a-.2,5);cx,cy,z=keys(t,[(a,(160,218,1.12)),(o,(160,214,1.14)),(o+.32,(346,218,1.12)),(c['womb'],(346,222,1.18))]);v,p=viewT(im,cx+dx,cy+dy,z)
        if t<o:askpanel(v,t)
        LB(v,t,a+.02,a+.62,'BUT ASK FIRST','',None,RED);LB(v,t,s,o-.03,'HORMONES MAY','NOT SUIT HER',None,RED);LB(v,t,o+.05,c['womb']-.03,'OTHER TREATMENTS','EXIST',None,GRN)
    elif t<c['alone']:
        a=c['womb'];im=womb(t,0.08);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['alone'],(150,240,1.26))]));LB(v,t,a+.04,c['alone']-.03,'DOES SHE STILL','HAVE HER WOMB?',None,(208,72,96))
    elif t<c['so']:
        a,g=c['alone'],c['grow'];im=womb(t,.08+.92*ss(t,g,c['so']-.25),1,0);v,p=view(im,*keys(t,[(a,(150,246,1.14)),(c['so'],(150,206,1.62))]));LB(v,t,a+.02,g-.02,'OESTROGEN ALONE','',None,GOLD);LB(v,t,g,c['so']-.03,'MAKES THE','LINING GROW',None,RED)
    elif t<c['without']:
        a,s,q=c['so'],c['second'],c['prot'];im=womb(t,1-.90*ss(t,s+.2,q+.45),1,ss(t,s-.1,s+.25));v,p=view(im,*keys(t,[(a,(150,214,1.5)),(q,(150,216,1.4)),(c['without'],(150,240,1.12))]))
        LB(v,t,a+.02,s-.02,'WITH A WOMB','',None,(208,72,96));LB(v,t,s,q-.02,'ADD A SECOND','HORMONE',None,(130,70,210));LB(v,t,q,c['without']-.02,'IT PROTECTS','THE LINING',None,GRN)
    elif t<c['office']:
        a,u=c['without'],c['usual'];v=panes(t,a);LB(v,t,a+.05,u-.02,'WITHOUT ONE','',None,(80,110,200));LB(v,t,u,c['office']-.03,'USUALLY','OESTROGEN ALONE',None,GOLD)
    elif t<LOOP:
        a,n_,j=c['office'],c['now'],c['jack'];q=(t-j-.02)/.40;gz=(0,-.05) if t<n_ else (.30,.0)
        if t<j+.42:im=office(t,'plain',.35*(1-ss(t,a,a+.9)),0,1.,.15,gz,.2,fold=True,shiver=ss(t,n_-.2,n_),bl=blink(t+.9),jq=1-ss(q,0,1) if q>0 else -1)
        else:im=office(t,'jkt',0,0,1.,.1,(0,0),.35,fold=True)
        dx,dy=shake(t-j-.40,3);cx,cy,z=keys(t,[(a,(150,290,1.12)),(n_,(150,286,1.14)),(j+.3,(150,268,1.16)),(LOOP,(150,262,1.12))]);v,p=view(im,cx+dx,cy+dy,z);LB(v,t,a+.05,n_-.03,'THE OFFICE IS','STILL FREEZING',None,BLU,300);LB(v,t,n_,LOOP-.06,"NOW SHE'D LIKE",'HER JACKET BACK',None,GOLD,300)
    else:im=office(t-DUR,'jkt',0,0,1.,.1,(0,0),.35,fold=True);v,p=view(im,150,262,1.12)
    return cuts(v,t,C,['why','deep','thermo','fifty','drop','ves','body','fever','fv','flush','ruin','back','ask','womb','office'])
if __name__=='__main__':main('falsefire',frame,DUR,sys.argv)
