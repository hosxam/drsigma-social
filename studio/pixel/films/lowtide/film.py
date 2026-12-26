"""The epidural worked, so why did the baby's heart slow? Her blood goes out like a tide."""
import sys;sys.path[:0]=['/home/claude/px/vid/lowtide','/home/claude/px']
from scen import *
import scen
C,DUR=cues('lowtide',dict(smile=('she smiles',0,-.05),ten=('and ten',0,-.05),heart=('her babys',0,-.06),what=('what happened',0,-.06),epi=('an epidural',0,-.05),nerv=('the nerves',0,-.02),other=('but other',0,-.04),those=('those keep',0,-.05),quiet=('theyve gone',0,-.05),so=('so the',0,-.05),relax=('relax',0,-.42),blood=('and blood',0,-.03),tide=('like a',0,-.05),less=('less comes',0,-.05),press=('her pressure falls',0,-.05),flat=('and if',0,-.05),heavy=('the heavy',0,-.04),leans=('leans on',0,-.03),plac=('the placenta',0,-.05),nop=('has no',0,-.02),lives=('it lives',0,-.05),drops=('when that',0,-.02),feels=('the baby feels',0,-.05),cord=('is the',0,-.02),could=('it could',0,-.03),but=('but shes',0,-.03),pale=('pale',0,-.06),sick=('she feels',0,-.04),dose=('and shes just',0,-.05),check=('check her',0,-.05),low=('its low',0,-.03),turn=('turn her',0,-.05),left=('left side',0,-.03),run=('run in',0,-.05),call=('and call',0,-.05),who=('who can',0,-.05),tight=('that tightens',0,-.03),norec=('no recovery',0,-.05),obs=('get the',0,-.05),now=('now',0,-.03),comes=('the tide',0,-.05),little=('the little',0,-.05),still=('and she still',0,-.05)),tail=1.0)
c=C;LOOP=DUR-.34
def kf(K):
    T_=np.array([a for a,_ in K]);V_=np.array([b for _,b in K])
    def f(t):
        i=int(np.clip(np.searchsorted(T_,t)-1,0,len(K)-2));u=cl((t-T_[i])/max(T_[i+1]-T_[i],1e-3));u=u*u*(3-2*u);return float(lp(V_[i],V_[i+1],u))
    return f
E_=c['epi'];P=kf([(-9,1.),(c['ten']+.1,1.),(c['heart']-.1,.28),(E_-.03,.24),(E_,1.),(c['quiet']+.2,1.),(c['so'],.90),(c['relax']+.8,.74),(c['tide'],.62),(c['less'],.54),(c['press'],.50),(c['press']+.9,.34),(c['heavy'],.33),(c['leans']+.8,.24),(c['drops'],.24),(c['drops']+.7,.13),(c['turn'],.13),(c['left']+.5,.34),(c['run']+.8,.46),(c['who'],.52),(c['tight']+.75,.78),(c['norec']-.03,.78),(c['norec'],.34),(c['comes'],.30),(c['little'],.80),(c['still'],1.),(99,1.)])
F=kf([(-9,1.),(.34,1.),(.56,.40),(.80,.46),(1.45,.95),(c['ten']+.5,.95),(c['heart']+.35,.80),(c['heart']+1.05,.22),(E_-.03,.18),(E_,1.),(c['tide'],.96),(c['press']+.4,.84),(c['flat'],.72),(c['leans']+.8,.55),(c['drops']+.3,.48),(c['feels']+.45,.16),(c['turn']+.4,.14),(c['run'],.30),(c['who'],.48),(c['norec']-.03,.66),(c['norec'],.30),(c['obs'],.26),(c['comes']+.3,.30),(c['little']+.1,.45),(c['little']+.9,.98),(99,1.)])
_T=np.arange(-6,DUR+1,1/30);_ph=np.cumsum([lp(.85,2.35,F(x)) for x in _T])/30;PH=lambda t:float(np.interp(t,_T,_ph));scen.PHB=PH
_fl=np.cumsum([lp(.25,1.0,P(x)) for x in _T])/30;FL=lambda t:float(np.interp(t,_T,_fl))
H_=lambda v,t,a=1.:hud(v,t,P,F,a)
# ------------------------------------------------ her
def breath(im,t,t0,x,y):
    for i in range(16):
        q=t-t0-i*.028
        if 0<q<.9:u=q/.9;px=x+(26+4*(i%5))*u*1.8;py=y-10*u-6*math.sin(i*2.2)*u;r=int(1+4*u);z=(np.hypot(X-px,Y-py)<r)&(BB<.75*(1-u));im[z]=(255,255,255)
def hook(t):
    i=0 if t<.26 else 1 if t<.85 else (2 if (t*1.1)%1<.5 else 3);im=roomside(t,i,P(t),F);x,y=SIDE[0]['pt'][0];breath(im,t,.24,x+8,y+8);z=ss(t,0,1.6);v,p=view(im,lp(76,92,z),lp(232,238,z),lp(1.95,1.62,z));H_(v,t)
    LB(v,t,-.14,c['smile']-.03,'HER PAIN','IS GONE',None,GRN);return v
def bust(q,i,x,y,s=1.,bg=None,rot=0.,tint=None):
    im=(WALLB if bg is None else bg).copy();put(im,q['L'][i],q['m'],x,y,s,rot,None,tint);return im
def smile(t):
    q=t-c['smile'];i=1 if q<.16 else 2 if q<.42 else 3;b=1.5*math.sin(t*2.4);im=bust(FACE['her'],i,146,300+b,1.0,rot=lp(2,-3,ss(q,0,.8)));v,p=view(im,150,lp(262,256,ss(q,0,.9)),1.12+.05*ss(q,0,.9));H_(v,t);LB(v,t,c['smile']+.02,c['ten']-.02,'SHE SMILES','',None,GRN);return v
def tenm(t):
    q=t-c['ten'];im=roomside(t,(2,3)[int(t*2)%2] if q<.75 else 5,P(t),F);z=ss(q,0,1.2);v,p=view(im,lp(150,140,z),lp(262,256,z),1.13+.03*z);H_(v,t);k=ss(q,.05,.9);s=ss(q,-.02,.12);clock(v,206,158,int(lp(8,44,s)),k,t);LB(v,t,c['ten']+.03,c['heart']-.02,'10 MINUTES LATER','',None,GO);return v
# ------------------------------------------------ the baby
WATB=ramp(np.clip(.40+.10*nz(26,5)+.22*scen._ry*np.exp(-Y/420.)+.24*np.exp(-(((X-90)/140)**2+((Y-150)/170)**2)),0,.99),hx('0a3a4c 125a6a 1c7c88 34a0a4 64c2ba a0dece d6f4e4'),.95).astype(np.uint8)
def _rim(im):
    d=np.sqrt(((X-150)/168.)**2+((Y-262)/262.)**2);n=nz(9,5);k=d>.90;v=.46+.16*np.sin(d*120+n*2)+.08*nz(1.6,3);a=ramp(np.clip(v,0,.99),hx('5a1424 8c2c38 bc4c4c e07864 f8a488 fed4b4'),.85);im[k]=a[k];k=np.abs(d-.905)<.012;im[k]=(252,214,186);im[np.abs(d-.920)<.004]=(80,20,40);return im
WATB=_rim(WATB);CHX,CHY=124,284;NAV=ORG['fet'][0]['navel']
CORDP=spline([(NAV[0]+4,NAV[1]),(228,236),(258,176),(226,118),(168,96),(110,72),(58,22)],40)
nz26=nz(9,13)
def baby(t,cord=0.,glow=1.):
    im=WATB.copy();f=F(t);motes(im,t,22,(220,250,240));b=3*math.sin(t*1.1);fi=ORG['fet'][(0,1,0,2)[int(t*.9)%4] if f>.6 else (0,1)[int(t*.7)%2]]
    if f<.5:w=lp(0,.4,1-f*2)
    else:w=0
    a,m=fi['im'],fi['m'];CP=CORDP+np.stack([3*np.sin(np.arange(len(CORDP))/24.+t*1.4),2*np.cos(np.arange(len(CORDP))/30.+t)],1)*np.clip(np.arange(len(CORDP))/40.,0,1)[:,None]+[0,b]
    rope(im,CP,9.5+1.5*cord,t*26*lp(.4,1.2,f),dusk=1. if f<.3 and not cord else 0.)
    z=np.zeros((H,W),bool);A=np.float32([[1,0,0],[0,1,b]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=u8(aa[mm]*np.array([1-.22*w,1-.12*w,1+.02*w]))
    u=PH(t)%1;x,y=CHX,CHY+b;e=math.exp(-u*4.5);col=(255,110,96) if f<.5 else (255,190,110);g=np.hypot(X-x,Y-y);R=34+18*e;k=mm&(g<R)&(BB<.70*glow*(1-g/R)+.15*e);im[k]=u8(im[k]*.35+np.array(col)*.65);z=g<33;im[z]=ramp(np.clip(.30+.25*nz26-.006*g+.25*e,0,.99),hx('2a0a1c 4a1230 742044 a03a58 c86070'),.9)[z];z0=im.copy();h,hm=HB[int(u*24)%24];put(z0,h,hm,x+1,y+1,.155*(1+.14*e),188);z=g<31;im[z]=z0[z];z=np.abs(g-33)<2.2;im[z]=(255,236,206);im[np.abs(g-35.8)<.9]=(60,14,30)
    if u<.75:cv2.circle(im,(int(x),int(y)),int(37+50*u),(255,240,214) if f>.5 else (255,150,130),1 if u>.4 else 2)
    return im
def bheart(t):
    q=t-c['heart'];im=baby(t);z=ss(q,0,1.4);v,p=view(im,lp(150,136,z),lp(262,282,z),lp(1.14,1.5,z));H_(v,t);LB(v,t,c['heart']+.03,c['what']-.02,"BABY'S HEART",'SLOWS DOWN',None,RED);return v
def what(t):
    q=t-c['what'];im=roomside(t,5,P(t),F,dim=.35,pale=.7);v,p=view(im,lp(124,108,ss(q,0,.8)),266,lp(1.16,1.30,ss(q,0,.8)));H_(v,t);LB(v,t,c['what']+.02,c['epi']-.02,'WHAT HAPPENED?','',None,RED);return v
# ------------------------------------------------ the tube beside the sac
def _tube():
    q=SPI['tall'];m=q['post'];k=(m[:,1]>398)&(m[:,1]<492);up=m[k];up=up[np.argsort(-up[:,1])];return spline([(330,566),(268,541),(205,522),(150,511),(112,507)]+[tuple(p) for p in up[4::6]],14)
TUB=_tube()
def spine(t):
    q=t-c['epi'];im=DEEP.copy();motes(im,t);s=SPI['tall'];yo=lp(60,262,ss(q,0,.75));y0=int(yo);a=s['im'][y0:y0+H,:W];m=s['m'][y0:y0+H,:W];im[:m.shape[0]][m]=a[m];n=max(2,int(len(TUB)*ss(q,.22,.85)));Q=TUB[:n]-[0,y0]
    P_=[np.round(Q).astype(np.int32)]
    for w,cc in((9,(20,12,30)),(6,(130,180,206)),(4,(206,234,244)),(1,(255,255,255))):cv2.polylines(im,P_,False,cc,w)
    if q>.8:
        for i in range(12):u=(t*1.3+i/12)%1;x=Q[-1][0]+5*math.sin(i*2.3);y=Q[-1][1]-46*u+(i%3)*12;cv2.circle(im,(int(x),int(y)),2,(190,244,255),-1)
    z=ss(q,.45,1.05);v,p=view(im,lp(136,118,z),lp(262,Q[-1][1]+22 if n>40 else 262,z),lp(1.13,1.7,z));H_(v,t);LB(v,t,c['epi']+.02,c['nerv']-.02,'AN EPIDURAL','',None,BLU);return v
def nerv(t):
    g=ss(t,c['nerv']+.35,c['nerv']+1.0);bl=.0;w=ss(t,c['nerv']-.1,c['nerv']+1.);im=nerves(t,(g,bl),lp(.15,.62,w),t);o=ss(t,c['other']-.05,c['other']+.45);v,p=view(im,lp(150,156,o),lp(296,322,o),lp(1.16,1.42,o));H_(v,t)
    LB(v,t,c['nerv']+.02,c['other']-.02,'NUMBS THE NERVES','THAT CARRY PAIN',None,GO);LB(v,t,c['other']+.02,c['those']-.02,'OTHER NERVES','RUN BESIDE THEM',None,BLU);return v
def tightv(t):
    q=t-c['those'];im=vessel(t,0.,1.,FL(t),0.);v,p=view(im,150,lp(240,268,ss(q,0,1.8)),lp(1.14,1.30,ss(q,0,1.8)));H_(v,t)
    for s in(-1,1):b=4*math.sin(t*9);a=p(150+s*(56+b*.5),262);arr(v,a[0],a[1],-s,0,1.25,AQ)
    LB(v,t,c['those']+.03,c['quiet']-.02,'THEY KEEP HER','VESSELS TIGHT',None,BLU);return v
def quiet(t):
    q=t-c['quiet'];im=nerves(t,(1.,ss(q,.05,.6)),lp(.62,1.,ss(q,0,.7)),t);v,p=view(im,152,lp(316,294,ss(q,0,1.2)),lp(1.40,1.16,ss(q,0,1.2)));H_(v,t);LB(v,t,c['quiet']+.02,c['so']-.02,"THEY'VE GONE",'QUIET TOO',None,(120,120,140));return v
# ------------------------------------------------ the map of her blood
def bmap(t,rel,legs):
    im=DEEP.copy();motes(im,t);m=MAP['m'];im[m]=MAP['im'][m]
    r=lp(3,9,rel);i=0
    for k in('L','R','L2','R2'):
        P_=spline(MAP['leg'][k],16);q=[np.round(P_).astype(np.int32)];w=r*(1. if len(k)==1 else .7)
        for d,cc in((4,(14,8,40)),(2,(236,150,140)),(0,(170,28,48))):cv2.polylines(im,q,False,cc,int(round(w+d)))
        for j in range(int(lp(7,16,rel))):u=(FL(t)*.55+j*.0917+i*.13)%1;x,y=along(P_,u*lp(1,.72,rel));cv2.circle(im,(int(x+math.sin(j*3)*w*.25),int(y)),max(1,int(w*.28)),(255,140,120),-1)
        i+=1
    P_=spline(MAP['ivc'],16);q=[np.round(P_).astype(np.int32)]
    for d,cc in((13,(14,8,40)),(11,(120,150,240)),(8,(40,60,170))):cv2.polylines(im,q,False,cc,d)
    for j in range(8):x,y=along(P_,(FL(t)*.9+j/8)%1);cv2.circle(im,(int(x),int(y)),2,(230,120,130),-1)
    h,hm=HB[int((t*1.5)%1*24)];e=P_[-1];put(im,h,hm,int(e[0])+10,int(e[1])-10,.17,188);return im
def legs(t):
    q=t-c['so'];z=ss(q,.0,.75);im=bmap(t,ss(q,.55,1.2),1);v,p=view(im,150,lp(250,352,z),lp(1.13,1.62,z));H_(v,t);LB(v,t,c['so']+.03,c['relax']-.02,'THE VESSELS','IN HER LEGS',None,BLU);return v
def relax(t):
    k=ss(t,c['relax']+.10,c['relax']+.85);pl=ss(t,c['blood']-.1,c['tide']-.1);im=vessel(t,k,0.,FL(t),pl);v,p=view(im,150,lp(262,284,pl),1.14);H_(v,t)
    if t<c['blood']:
        for s in(-1,1):a=p(150+s*(lp(60,96,k)+3*math.sin(t*9)),262);arr(v,a[0],a[1],s,0,1.2,GO)
    LB(v,t,c['relax']+.03,c['blood']-.02,'RELAX','',None,GO);LB(v,t,c['blood']+.02,c['tide']-.02,'BLOOD','SETTLES THERE',None,RED,92);return v
def tide(t):
    q=t-c['tide'];im=bay(t,1-ss(q,.05,1.15));v,p=view(im,150,lp(270,276,ss(q,0,1.3)),1.13+.03*ss(q,0,1.4));H_(v,t);LB(v,t,c['tide']+.03,c['less']-.02,'LIKE A TIDE','GOING OUT',None,BLU,384);return v
def less(t):
    q=t-c['less'];im=DEEP.copy();motes(im,t);k=ss(q,.1,.9);wv=lp(23,17,k)
    P_=spline([(114,540),(118,470),(123,410),(126,350)],20);q_=[np.round(P_).astype(np.int32)]
    for d,cc in((12,(12,10,44)),(9,(160,184,246)),(5,(92,120,214)),(0,(46,34,110))):cv2.polylines(im,q_,False,cc,int(2*wv+d-6))
    n=int(lp(26,5,k))
    for j in range(n):
        u=(t*.85+j*.6180)%1;x,y=along(P_,u);x+=math.sin(j*2.7)*(wv-10);
        spr(im,RBCS[(j+int(t*7))%10],x,y)
    s=lp(.92,.82,k);h,hm=HB[int((t*1.55)%1*24)];put(im,h,hm,160,206,s);v,p=view(im,150,lp(276,262,ss(q,0,1.2)),1.13+.06*ss(q,0,1.3));H_(v,t);a=p(152,404);
    arr(v,a[0]+6+4*0,a[1]-14-5*math.sin(t*9),0,-1,1.2,AQ);LB(v,t,c['less']+.03,c['press']-.02,'LESS COMES BACK','TO HER HEART',None,BLU,388);return v
BLN=u8(cv2.resize(cv2.resize(SIDE[0]['c'][190:430,20:160],(24,42),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR)*np.array([.66,.70,.86]));BLN=(np.floor(BLN/14.+BB[...,None]*.9)*14).clip(0,255).astype(np.uint8)
def press(t):
    q=t-c['press'];im=BLN.copy();d_=P(t);dial(im,150,248,92,lp(.92,.16,cl((.50-d_)/.16)),t);v,p=view(im,150,262,1.13+.10*ss(q,0,1.));H_(v,t);LB(v,t,c['press']+.03,c['flat']-.02,'HER PRESSURE','FALLS',None,RED,378);return v
# ------------------------------------------------ flat on her back
def flat(t):
    q=t-c['flat'];im=TOP[0]['c'].copy();z=ss(q,0,1.3);v,p=view(im,150,lp(210,186,z),lp(1.14,1.36,z));H_(v,t);LB(v,t,c['flat']+.03,c['heavy']-.02,'FLAT ON','HER BACK',None,GO);return v
def axim(t,i,mat=True):
    im=DEEP.copy();motes(im,t);z=ORG['ax'][i];
    if mat:
        ys=np.nonzero(z['m'].any(1))[0].max();k=Y>ys-8;im[k]=ramp(np.clip(.72+.10*nz(16,3,3)-.004*(Y-ys),0,.99),hx('7c8aa0 a8b4c4 d0d8e2 f0f4f8'),.9)[k];k=(Y>ys+44);im[k]=ramp(np.clip(.6+.12*nz(12,3,.3),0,.99),hx('44241a 845036 bc865e e4bc98'),.9)[k];im[np.abs(Y-ys+8)<1]=INK;im[np.abs(Y-ys-44)<1]=INK
    m=z['m'];sh=np.roll(m,6,0)&~m;im[sh]=u8(im[sh]*.5);im[m]=z['im'][m];return im,z
def heavy(t):
    q=t-c['heavy'];k=ss(t,c['leans']-.05,c['leans']+.55);i=int(round(7*k));im,z=axim(t,i);s=ss(t,c['leans']+.1,c['leans']+.8);vx,vy=z['vein'];v,p=view(im,lp(150,vx+8,s),lp(234,vy-26,s),lp(1.13,1.9,s));H_(v,t)
    if t<c['leans']+.1:
        for dx in(-44,0,44):a=p(150+dx,214+5*math.sin(t*9));arr(v,a[0],a[1],0,1,1.3,GO)
    else:ring(v,p(vx,vy),lp(20,30,s),t,HOT,18)
    LB(v,t,c['heavy']+.03,c['leans']-.02,'THE HEAVY WOMB','',None,GO);LB(v,t,c['leans']+.02,c['plac']-.02,'LEANS ON','THE BIG VEIN',None,BLU);return v
# ------------------------------------------------ placenta
def plac(t):
    q=t-c['plac'];im=DEEP.copy();motes(im,t);b=3*math.sin(t*1.6);k=ss(t,c['nop']+.0,c['nop']+.22);put(im,*ORG['pla'],150,250+b,1.02,2*math.sin(t*.9));v,p=view(im,150,lp(262,256,ss(q,0,1.6)),1.13+.10*ss(q,0,1.9));H_(v,t)
    if k>0:                                                   # no pump: a small heart, struck out
        x,y=214,322;h,hm=HB[int((t*1.4)%1*24)];cv2.circle(v,(x,y),int(38*k),INK,-1);cv2.circle(v,(x,y),int(35*k),(238,244,240),-1)
        if k>.5:
            g=HB[0];hh=cv2.resize(h[188-150:188+190,:],(56,64),interpolation=0) if 0 else None;z=np.zeros((H,W,3),np.uint8);z[:]=(238,244,240);put(z,h,hm,150,262,.17,188 if 0 else 0.);w=z[262-30:262+30,150-30:150+30];yy,xx=np.mgrid[-30:30,-30:30];kk=np.hypot(xx,yy)<30;v[y-30:y+30,x-30:x+30][kk]=w[kk]
            cv2.circle(v,(x,y),36,(226,44,58),6);cv2.line(v,(x-25,y-25),(x+25,y+25),INK,10);cv2.line(v,(x-25,y-25),(x+25,y+25),(226,44,58),6)
    LB(v,t,c['plac']+.03,c['nop']-.0,'THE PLACENTA','',None,RED,378);LB(v,t,c['nop']+.03,c['lives']-.02,'HAS NO PUMP','OF ITS OWN',None,RED,378);return v
def lives(t):
    pp=lp(.95,.12,ss(t,c['drops']+.02,c['feels']-.15)) if t>c['drops'] else .95;im=lagoon(t,pp,_LP(t));q=t-c['lives'];v,p=view(im,150,lp(268,276,ss(q,0,2)),1.13+.04*ss(q,0,2));H_(v,t);LB(v,t,c['lives']+.03,c['drops']-.02,'IT LIVES ON','HER PRESSURE',None,RED,384);LB(v,t,c['drops']+.02,c['feels']-.02,'WHEN THAT DROPS','',None,RED,384);return v
_LPc=np.cumsum([lp(1.,.35,ss(x,c['drops'],c['feels'])) if x<c['feels']+1 else 1. for x in _T])/30;_LP=lambda t:float(np.interp(t,_T,_LPc))
def feels(t):
    q=t-c['feels'];im=baby(t);z=ss(q,0,.8);v,p=view(im,lp(150,138,z),lp(262,286,z),lp(1.3,1.6,z));H_(v,t);LB(v,t,c['feels']+.03,c['cord']-.02,'THE BABY','FEELS IT',None,RED);return v
def cord(t):
    q=t-c['cord'];im=baby(t,cord=1.);v,p=view(im,lp(150,172,ss(q,0,.7)),lp(230,190,ss(q,0,.7)),lp(1.14,1.42,ss(q,0,.7)));H_(v,t);B=card(v,q,'IT MUST BE','THE CORD',176)
    if t>c['but']:cross(v,t-c['but'],*B)
    LB(v,t,c['could']+.02,c['but']+.6,'IT COULD BE...','',None,GO);return v
# ------------------------------------------------ look at her
def paleface(t):
    q=t-c['pale'];sk=t>c['sick'];i=1 if q<.45 or not sk else (3 if .95<q<1.10 else 2);w=2.4*math.sin(t*3.1)*(1 if sk else .3);im=bust(FACE['sick'],i,152+w,304+1.5*math.sin(t*2),1.,rot=w*.8,bg=u8(WALLB*np.array([.80,.84,.92])))
    if sk:
        for j in range(5):
            u=(t*.45+j*.37)%1;x=(112,192,124,180,150)[j]+w;y=lp(198,220,u);z=((X-x)**2+((Y-y)*.75)**2<7)&(np.abs(X-x)<3);im[z]=(206,236,248);im[int(y)-1,int(x)-1]=(255,255,255)
    v,p=view(im,150,lp(262,266,ss(q,0,1.4)),1.13+.07*ss(q,0,1.4));H_(v,t);LB(v,t,c['pale']+.0,c['sick']-.02,"SHE'S PALE",'',None,(150,160,180));LB(v,t,c['sick']+.02,c['dose']-.02,'SHE FEELS SICK','',None,GRN);return v
TRAY=ramp(np.clip(.50+.06*nz(24,3,4)+.02*nz(1.2,6)+.22*np.exp(-(((X-80)/130)**2+((Y-140)/160)**2)),0,.99),hx('1a5a68 2c7a86 489aa0 74b8b6 a8d6cc dcf2e8'),.95).astype(np.uint8)
def dose(t):
    q=t-c['dose'];im=TRAY.copy();u=ss(q,.1,.85);P_=spline([(82,300),(56,304),(30,330),(44,384),(110,420),(190,404),(250,430),(320,410)],20);q_=[np.round(P_).astype(np.int32)]
    sh=[np.round(P_+[4,7]).astype(np.int32)];cv2.polylines(im,sh,False,(24,84,96),8)
    for w,cc in((9,INK),(6,(150,196,214)),(4,(222,242,248))):cv2.polylines(im,q_,False,cc,w)
    for j in range(16):
        x,y=along(P_,(t*.5+j/16)%1)
        if u>.02:cv2.circle(im,(int(x),int(y)),2,(90,200,230),-1)
    cv2.circle(im,(82,300),17,INK,-1);cv2.circle(im,(82,300),14,(240,244,246),-1);cv2.circle(im,(82,300),8,(120,210,226),-1);k=(np.abs(X-190)<110)&(np.abs(Y-314)<22)&(BB<.55);im[k]=u8(im[k]*.7);syringe(im,122,300,u);v,p=view(im,154,lp(262,268,ss(q,0,1.2)),1.13+.05*ss(q,0,1.2));H_(v,t);clock(v,74,148,40,1.,t);txt(v,(126,148),'10 MIN AGO',VT(32),(255,252,240),'lm') if 0 else None;LB(v,t,c['dose']+.03,c['check']-.02,'SHE JUST HAD','A DOSE',None,GO,378);return v
def cuff(im,t,sq):
    y0=404;sl=np.abs(Y-y0-6*np.sin(X/60.));r=52+3*np.sin(X/17.);k=sl<r;v=np.clip(.80-.42*((Y-y0)/r*.7+.1)-.25*np.clip((Y-y0)/r,0,1)**2+.05*np.sin(X/8.+Y/14.)+.04*nz(4,3),0,.99);im[k]=ramp(v,hx('44597a 627a9c 8299b8 a2b6ce bccde0 d2dfec e4ecf4 f8fbff'),.85)[k];im[np.abs(sl-r)<1.3]=INK
    r2=r+6+5*sq;k=(np.abs(X-150)<72)&(sl<r2);v=np.clip(.66-.40*((Y-y0)/r2*.7)-.2*np.clip((Y-y0)/r2,0,1)**2+.06*np.sin(Y*1.5)*(np.abs(X-150)<66)+.03*nz(1.3,8),0,.99);im[k]=ramp(v,hx('0c1a3c 162c60 244488 3a64b0 6490d0 a0c0ec'),.85)[k];e=(np.abs(np.abs(X-150)-72)<1.4)&(sl<r2)|(np.abs(sl-r2)<1.3)&(np.abs(X-150)<73);im[e]=INK;k=(np.abs(X-190)<16)&(sl<r2-3);im[k]=u8(im[k]*.8+30)
    P_=spline([(120,356),(112,330),(126,312),(150,306)],14);[cv2.polylines(im,[np.round(P_).astype(np.int32)],False,cc,w) for w,cc in((11,INK),(7,(60,66,90)),(2,(130,140,170)))]
def check(t):
    q=t-c['check'];im=BLN.copy();sq=ss(q,0,.3)*(1-.6*ss(q,.5,.9));cuff(im,t,sq);val=lp(.98,.13,ss(q,.28,.95));dial(im,150,222,82,val,t);z=ss(t,c['low']-.05,c['low']+.3);v,p=view(im,150,lp(272,246,z),lp(1.13,1.34,z));H_(v,t);LB(v,t,c['check']+.03,c['low']-.02,'CHECK HER','PRESSURE',None,BLU,384);LB(v,t,c['low']+.02,c['turn']-.02,"IT'S LOW",'',None,RED,384);return v
# ------------------------------------------------ put it right
AXT=c['turn']+.92
def turn(t):
    if t<AXT:
        q=t-c['turn'];k=ss(q,.10,.80);im=TOP[int(round(7*k))]['c'].copy();v,p=view(im,lp(150,160,k),lp(204,186,k),lp(1.18,1.36,k));H_(v,t);a=p(236,126)
        if q<.85:arr(v,a[0]+10+5*math.sin(t*10),a[1]+12,1,.35,1.5,MINT)
    else:
        q=t-AXT;k=ss(q,.0,.5);im,z=axim(t,7+int(round(10*k)));vx,vy=z['vein'];v,p=view(im,150,lp(236,238,k),1.13+.03*k);H_(v,t);a=p(vx,vy);ring(v,a,20,t,MINT if k>.5 else HOT,20)
    LB(v,t,c['turn']+.03,c['left']-.02,'TURN HER ON TO','HER LEFT SIDE' if 0 else '',None,GRN) if 0 else None
    LB(v,t,c['turn']+.02,c['run']-.02,'TURN HER ON TO','HER LEFT SIDE',None,GRN);return v
def _bag():
    im=np.zeros((H,W,3),np.uint8);x0=150;d=np.maximum(np.abs(X-x0)-74,np.abs(Y-176)-104);c1=np.hypot(np.maximum(np.abs(X-x0)-52,0),np.maximum(np.abs(Y-176)-82,0))-24;m=c1<0;nk=(np.abs(X-x0)<13)&(Y>270)&(Y<312);top=(np.abs(X-x0)<26)&(Y>56)&(Y<84);m2=m|nk|top
    v=.66-.20*((X-x0)/76.)-.10*((Y-176)/104.)+.05*nz(16,3)+.16*np.exp(-((X-104)/7.)**2)-.25*np.clip((c1+16)/16,0,1)**2;im[m2]=ramp(np.clip(v,0,.99),hx('4a7c94 74a8b8 a2ced4 cceae8 ecfaf6 ffffff'),.85)[m2]
    lb=(np.abs(X-160)<36)&(np.abs(Y-190)<42);im[lb]=(250,250,244);im[lb&(np.abs(Y-162)<8)]=(40,150,160)
    for i,w in enumerate((56,40,50)):im[180+i*13:183+i*13,136:136+w]=(120,140,160)
    h=(np.hypot((X-x0)/1.5,Y-68)<5);im[h]=(20,60,80);e=m2&(cv2.erode(m2.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK;return im,m2
BAG=_bag()
def fluids(t):
    q=t-c['run'];im=TRAY.copy();im=u8(im*np.array([.55,.62,.74]));im[:70,146:154]=(200,210,220);a,m=BAG;im[m]=a[m];lv=lp(112,150,ss(q,-.2,1.2))+2*np.sin(X/12.+t*5);k=m&(Y<lv)&(Y>84)&(BB<.6);im[k]=u8(im[k]*.4+np.array([236,246,250])*.6);k=m&(np.abs(Y-lv)<1.3)&(Y>84);im[k]=(255,255,255)
    # drip chamber
    k=(np.abs(X-150)<21)&(Y>308)&(Y<392);im[k]=u8(im[k]*.45+np.array([210,236,244])*.5);e=((np.abs(np.abs(X-150)-21)<1.3)&(Y>308)&(Y<392))|((np.abs(X-150)<22)&((np.abs(Y-308)<1.3)|(np.abs(Y-392)<1.3)));im[e]=INK;w=368+2*np.sin(X/5.+t*14);k=(np.abs(X-150)<20)&(Y>w)&(Y<391);im[k]=(96,196,220);k=(np.abs(X-150)<20)&(np.abs(Y-w)<1.2);im[k]=(240,255,255);im[128:128+0]=0
    for j in range(2):
        u=(t*4.+j*.5)%1;y=316+50*u*u;ball(im,150,y,5,hx('1c7a9c 4cc0dc a8ecf6 ffffff'))
    im[392:520,146:155]=INK;im[392:520,148:153]=(150,214,230);y=int(392+(t*160)%30)
    for yy in range(y,515,30):im[yy:yy+7,149:152]=(255,255,255)
    v,p=view(im,150,lp(258,274,ss(q,0,.9)),1.13+.05*ss(q,0,.9));H_(v,t);LB(v,t,c['run']+.02,c['call']-.02,'RUN IN FLUIDS','',None,BLU,384);return v
def anaes(t):
    q=t-c['call'];x=lp(230,150,ss(q,-.05,.28));im=bust(FACE['ana'],1 if .62<q<.72 else 0,x,300+2*math.sin(t*2.6),1.);v,p=view(im,150,262,1.13+.07*ss(q,.2,1.2));H_(v,t);LB(v,t,c['call']+.03,c['who']-.02,'CALL THE','ANAESTHETIST',None,GRN,378);return v
def medic(t):
    q=t-c['who'];im=TRAY.copy();im=u8(im*np.array([.55,.62,.74]));im[:,60:72]=INK;im[:,62:70]=(150,214,230);im[:,63:65]=(236,250,255);u=ss(q,.18,.85);y=int((t*180)%34)
    for yy in range(y,H-8,34):im[yy:yy+8,65:68]=(255,255,255)
    k=(np.abs(Y-250)<11)&(X>=66)&(X<98);im[k]=ramp(np.clip(.8-.03*(Y-240),0,.99),hx('8a94a8 c4ccd8 eef2f4 ffffff'),.8)[k];im[(np.abs(np.abs(Y-250)-11)<1.2)&(X>=66)&(X<98)]=INK;cv2.circle(im,(66,250),15,INK,-1);cv2.circle(im,(66,250),12,(240,200,90),-1)
    if u>0:
        L=int(300*ss(q,.2,1.0));z=(X>=62)&(X<70)&(Y>250)&(Y<250+L);im[z]=(255,196,90);z&=((Y-t*180)%16<6);im[z]=(255,240,190)
    syringe(im,112,250,u);v,p=view(im,150,lp(262,280,ss(q,0,1)),1.14+.05*ss(q,0,1));H_(v,t);LB(v,t,c['who']+.03,c['tight']-.02,'WHO CAN GIVE','A MEDICINE',None,GO,378);return v
def tighten(t):
    k=1-ss(t,c['tight']+.08,c['tight']+.72);im=vessel(t,k,0.,FL(t)*1.3,k*.9);r=np.random.default_rng(7)
    for i in range(18):x=150+(1 if i%2 else -1)*(lp(40,74,k)+r.uniform(-8,12));y=(r.uniform(0,520)+t*60)%520;ball(im,x,y,4,GP)
    v,p=view(im,150,lp(284,262,1-k),1.14+.08*(1-k));H_(v,t)
    for s in(-1,1):a=p(150+s*(lp(58,92,k)+3*math.sin(t*9)),252);arr(v,a[0],a[1],-s,0,1.25,MINT)
    LB(v,t,c['tight']+.02,c['norec']-.02,'TIGHTENS','THOSE VESSELS',None,GRN);return v
def norec(t):
    q=t-c['norec'];im=roomside(t,(5,6)[int(t*1.6)%2],P(t),F,dim=.35,pale=.8);v,p=view(im,lp(140,120,ss(q,0,.7)),262,1.14+.10*ss(q,0,.7));H_(v,t);LB(v,t,c['norec']+.03,c['obs']-.02,'NO RECOVERY?','',None,RED);return v
def _doors():
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.60+.10*nz(30,5)-.0004*Y,0,.99),hx('8a6c50 b0906a d2b286 ead0a0 f8e6bc fff6dc'),.95);d=ramp(np.clip(.56+.05*nz(24,7,.2)+.04*np.sin(X*1.7)-.0005*Y,0,.99),hx('0c3a46 145660 22767e 3a969a 66b6b2 a4d8cc'),.9);return im.astype(np.uint8),d.astype(np.uint8)
DW,DD=_doors()
_c=ramp(np.clip(.55+.35*np.exp(-(((X-150)/70)**2+((Y-190)/170)**2))+.05*nz(16,4),0,.99),hx('3c6c84 6c9cac a4c8cc d4ecE4 fff8e2'.lower()),.95).astype(np.uint8)
_k=np.abs(X-150)>34+(np.abs(Y-190))*.30;_c[_k]=u8(_c[_k]*np.array([.78,.84,.92]));_k=Y>250+np.abs(X-150)*.5;_c[_k]=u8(_c[_k]*np.array([.80,.72,.70]))
for _i in range(5):
    _yy=60+_i*26;_w=70-_i*14;_c[_yy:_yy+7,150-_w//2:150+_w//2]=(255,255,246)
def obst(t):
    q=t-c['obs'];im=DW.copy();o=ss(q,.02,.34);w=int(lp(2,96,o));x0,x1,y0=36,264,64;D=(X>x0)&(X<x1)&(Y>y0);im[D]=_c[D];g=lp(.60,1.06,ss(q,.05,1.15));b=abs(math.sin(q*9))*5*(1-ss(q,1.,1.3));f=FACE['obs'];z=im.copy();put(z,f['L'][1 if .72<q<.82 else 0],f['m'],150,lp(268,304,ss(q,.05,1.15))-b,g);k=D|(ss(q,.5,.7)>.5);im[k]=z[k]
    for s in(-1,1):                                     # two leaves swing back
        a,b_=(x0,150) if s<0 else (150,x1);wd=int(114*(1-.80*o));xs=(a,a+wd) if s<0 else (b_-wd,b_);k=(X>=xs[0])&(X<xs[1])&(Y>y0);
        if g>.92:break
        im[k]=DD[k];u=(X-xs[0])/max(wd,1);k2=k&(np.hypot((u-.5)*114*.9,Y-170)<26);im[k2]=(190,226,226);k3=k&(np.abs(np.hypot((u-.5)*114*.9,Y-170)-27)<2.4);im[k3]=(236,240,242);e=k&((X<xs[0]+2)|(X>=xs[1]-2));im[e]=INK
    fr=((np.abs(X-x0)<4)|(np.abs(X-x1)<4))&(Y>y0-5)|(np.abs(Y-y0)<4)&(X>x0-5)&(X<x1+5)
    if g<=.92:im[fr]=(238,240,242)
    v,p=view(im,150,262,1.13+.04*ss(q,0,1.4));H_(v,t);LB(v,t,c['obs']+.02,LAB,'OBSTETRICIAN','NOW' if t>c['now']-.02 else '',None,RED,378);return v
LAB=c['comes']-.02
def comes(t):
    q=t-c['comes'];im=bay(t,ss(q,.05,1.0));v,p=view(im,150,lp(282,270,ss(q,0,1.1)),1.16-.03*ss(q,0,1.2));H_(v,t);LB(v,t,c['comes']+.02,c['little']-.02,'THE TIDE','COMES BACK IN',None,BLU,384);return v
def little(t):
    q=t-c['little'];im=baby(t);z=ss(q,0,1.1);v,p=view(im,lp(136,146,z),lp(282,270,z),lp(1.55,1.18,z));H_(v,t);LB(v,t,c['little']+.02,c['still']-.02,'THE LITTLE HEART','PICKS UP',None,GRN);return v
def still(t):
    q=t-c['still'];im=roomside(t,(2,3)[int(t*1.3)%2] if not .7<q<.82 else 4,P(t),F);z=ss(q,0,1.5);v,p=view(im,lp(124,80,z),lp(262,233,z),lp(1.13,1.85,z));H_(v,t);LB(v,t,c['still']+.03,LOOP-.02,'AND SHE STILL','HAS NO PAIN',None,GRN);return v
SC=[('0',hook),('smile',smile),('ten',tenm),('heart',bheart),('what',what),('epi',spine),('nerv',nerv),('those',tightv),('quiet',quiet),('so',legs),('relax',relax),('tide',tide),('less',less),('press',press),('flat',flat),('heavy',heavy),('plac',plac),('lives',lives),('feels',feels),('cord',cord),('pale',paleface),('dose',dose),('check',check),('turn',turn),('run',fluids),('call',anaes),('who',medic),('tight',tighten),('norec',norec),('obs',obst),('comes',comes),('little',little),('still',still)]
CT=[c[n] for n,_ in SC[1:] if n not in('cord',)]+[AXT,LOOP]
def cuts2(v,t):
    for k in CT:
        d=t-k
        if -.10<d<.13:
            q=1-abs(d)/(.10 if d<0 else .13);b=10 if q>.5 else 5
            if q>.1:v=cv2.resize(cv2.resize(v,(VW//b,VH//b),interpolation=cv2.INTER_AREA),(VW,VH),interpolation=0)
    return v
def frame(t):
    if t>=LOOP:v=hook((t-DUR)*.0+0.)
    else:v=[g for n,g in SC if n=='0' or t>=c[n]][-1](t)
    return cuts2(v,t)
if __name__=='__main__':main('lowtide',frame,DUR,sys.argv)
