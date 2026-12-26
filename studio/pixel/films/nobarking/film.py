"""A small fever after chemo. The farm at night, the fence full of holes, no dogs, and one hour."""
import sys;sys.path[:0]=['/home/claude/px/vid/nobarking','/home/claude/px']
from scen import *
import scen
C,DUR=cues('nobarking',dict(most=('most people',0,-.05),bed=('and go',0,-.05),so=('so why',0,-.06),nine=('9 days',0,-.05),hits=('it hits',0,-.05),but=('but also',0,-.05),white=('where white',0,-.10),lining=('and the lining',0,-.06),farm=('picture a',0,-.05),fence=('the fence',0,-.04),dogs=('and the guard',0,-.05),bact=('so the bacteria',0,-.05),brk=('dont have',0,-.03),walk=('they walk',0,-.05),into=('and into',0,.0),nob=('and nothing',0,-.06),red=('hardly any redness',0,-.05),pus=('hardly any pus',0,-.05),wc=('white cells make',0,-.05),almost=('and she has',0,-.03),fever=('the fever',0,-.05),hus=('her husband',0,.05),lets=('lets see',0,-.05),ward=('the ward',0,-.05),wait=('lets wait',0,-.05),no=('no and',0,-.04),no2=('no',1,-.03),goes=('she goes',0,-.06),blood=('blood is',0,-.05),abx=('and the antibiotic',0,.0),within=('within the',0,-.06),count=('the count',1,-.05),small=('its a',0,-.06),but2=('but on',0,-.05),only=('its the',0,-.04)),tail=.95)
c=C;BED,HIM,WRD,WLK,ARM,FC,ORG,DOR=ld('bed'),ld('him'),ld('ward'),ld('walk'),ld('arm'),ld('face'),ld('org'),ld('door')
lit=lambda o,n=1.,w=.95:u8(o['n'].astype(float)*n+o['w']*w)
wl=lambda o,s=.8:u8(o['f'].astype(float)*1.05+o['s']*s)
def blur(a,box,mul,q=14.):
    x0,y0,x1,y1=box;b=cv2.resize(cv2.resize(a[y0:y1,x0:x1],(24,42),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR).astype(float)*np.array(mul);return u8(np.floor(b/q+BB[...,None]*.9)*q)
BD=[lit(o) for o in BED];BDD=[lit(o,.92,.12) for o in BED];HM_=[lit(o,1.,.62) for o in HIM];WD=[wl(o) for o in WRD]
for a,o in zip(BD+BDD,BED*2):                               # night sky behind the glass
    z=o['sky'];yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];s=(np.array([18,26,70])+np.array([30,44,70])*(yy/200.)[...,None]);a[z]=u8(s[z]);r=np.random.default_rng(4);st=np.zeros(z.shape,bool);st[r.integers(0,200,60),r.integers(0,a.shape[1],60)]=1;a[z&st]=(220,230,255);k=z&(np.hypot(xx-398,yy-58)<13);a[k]=(250,244,220)
for a,o in zip(BD,BED):a[o['shade']]=u8(a[o['shade']]*1.05+np.array([40,26,6]))
NBG=blur(BD[2],(0,40,190,350),(.62,.60,.78));HBG=blur(WD[0],(20,60,290,480),(.80,.84,.92));DAYB=blur(WD[0],(20,0,290,440),(1.08,1.02,.92))
DEEP=bgd('0a0c24 141a40 22305c 36507c',4,(110,190,150)).astype(np.uint8)
def _table(im):
    k=Y>372;n=nz(14,5,.12);v=.62+.10*np.sin(Y/3.1+3*n)+.10*n-.0022*(Y-372)+.22*np.exp(-((X-70)/110)**2-((Y-400)/60)**2);im[k]=ramp(np.clip(v,0,.99),hx('2a1230 4a2038 723642 a05a4c cc8a5e ecba82 fce2b0'),.9)[k];im[np.abs(Y-373)<2]=(20,10,28);z=(Y>375)&(Y<379);im[z]=u8(im[z]*1.25+16);return im
TAB=_table(NBG.copy());TH_=PR['th']
def hg(im,x,y,lv,big=True,s=1.):spr(im,PR['hg' if big else 'hgs'][int(round((1-cl(lv))*16))],x,y,sc=s)
def trickle(im,x,y,t):                                      # grains in the neck keep moving
    for i in range(5):yy=int(y+10+((t*70+i*13)%60));im[yy:yy+2,int(x)+1:int(x)+3]=(255,232,160)
SAND=lambda t:lp(1.,.52,ss(t,.7,c['count']))
def hud(v,t,a=1.):
    """white cells bar"""
    lvl=lp(12,1,WCL(t));y0=26;w=250;x0=10;v[y0+3:y0+33,x0+3:x0+w+3]=(8,6,16);v[y0:y0+30,x0:x0+w]=(16,18,42);col=MINT if lvl>7 else GO if lvl>3 else HOT;v[y0:y0+2,x0:x0+w]=col;txt(v,(x0+8,y0+16),'WHITE CELLS',VT(32),(236,230,240),'lm')
    for i in range(12):
        x=x0+158+int(i*7.4);on=i<lvl-.01 and (lvl>1.5 or (t*2)%1<.72);v[y0+9:y0+23,x:x+5]=col if on else (44,40,72)
        if on:v[y0+9:y0+12,x:x+5]=np.minimum(255,np.array(col)+50)
WCL=lambda t:ss(t,c['white']+.35,c['lining']-.12)
def hour(v,t,lv=None):
    lv=lp(1.,.62,ss(t,c['blood']-.2,c['count'])) if lv is None else lv;y0=26;w=196;x0=10;v[y0+3:y0+33,x0+3:x0+w+3]=(8,6,16);v[y0:y0+30,x0:x0+w]=(16,18,42);v[y0:y0+2,x0:x0+w]=GO;txt(v,(x0+8,y0+16),'ONE HOUR',VT(32),(236,230,240),'lm');v[y0+10:y0+22,x0+116:x0+186]=(44,40,72);e=int(70*lv);v[y0+10:y0+22,x0+116:x0+116+e]=GO;v[y0+10:y0+13,x0+116:x0+116+e]=(255,226,140)
def tick(v,x,y,q,col=MINT,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w_,cc in((9,INK),(5,col)):
        cv2.line(v,P[0],P[1],cc,w_)
        if q>.5:cv2.line(v,P[1],P[2],cc,w_)
def bust(who,i,x,y,s,bg,rot=0.,mul=None):
    im=bg.copy();q=FC[who];a=q['L'][i] if mul is None else u8(q['L'][i]*np.array(mul));put(im,a,q['m'],x,y,s,rot);return im
def wide(a,ox):ox=int(round(cl(ox,0,a.shape[1]-W)));return a[:,ox:ox+W].copy()
def warm(im,k):return im if k<=0 else u8(im*(1+np.array([.10,.03,-.04])*k))
# ------------------------------------------------ scenes
def hook(t,a0=0.):
    im=TAB.copy();q=t-a0;f=cl(q/.17);y=lp(300,416,f*f);an=lp(-28,-7,f)
    if q>.17:u=(q-.17)/.16;y-=9*math.sin(math.pi*cl(u));an+=5*math.sin(math.pi*cl(u))
    on=q>.30;fl=on and (((q-.30)*2.1)%1<.45)
    k=(np.abs(X-126)<118*f)&(np.abs(Y-438)<10)&(BB<.7);im[k]=u8(im[k]*.6);h=cl((q-.50)/.13);hy=lp(-180,268,h*h)
    if h>0:
        z=(((X-228)/(64*h))**2+((Y-386)/11.)**2<1)&(BB<.75);im[z]=u8(im[z]*.55);hg(im,226,hy,SAND(t),s=1.)
        if h>=1:trickle(im,226,hy,t)
    spr(im,rot_(TH_[2 if not on else 1 if fl else 0],an,1.0),126,y)
    if on:
        u=((q-.30)*2.1)%1;r=int(24+60*u)
        if u<.7:
            for g in(-1,1):cv2.ellipse(im,(150,int(y)-2),(r+34,r),0,(-30 if g>0 else 150),(30 if g>0 else 210),(150,255,200),2)
    if .63<q<1.0:
        for i in range(12):a=math.pi*(1+i/11);d=70*ss(q,.63,.95);x=226+d*math.cos(a);yy=386+.35*d*math.sin(a);cv2.circle(im,(int(x),int(yy)),2,(236,190,140),-1)
    dx,dy=shake(q-.63,7);v,p=view(im,150+dx,lp(300,292,ss(q,0,1.4))+dy,1.13+.05*ss(q,0,1.4));return v
def s_hook(t):v=hook(t);LB(v,t,-.14,c['most']-.03,'FEVER: 38.4','',None,RED,56);return v
def _tablet():
    h,w=84,120;y,x=np.mgrid[0:h,0:w].astype(float);b=np.tile(B8,(11,15))[:h,:w];o=np.zeros((h,w,4),np.uint8);P_=hx('5a5878 8884a4 b4b2ca d8d8e6 f2f2f6 ffffff');cx,cy,rx,ry,d=60,34,46,21,17
    top=((x-cx)/rx)**2+((y-cy)/ry)**2;bot=((x-cx)/rx)**2+((y-cy-d)/ry)**2;m=(top<1)|(bot<1)|((np.abs(x-cx)<rx)&(y>cy)&(y<cy+d));v=.42-.42*(x-cx)/rx*.6;v=np.where(top<1,.90-.10*(x-cx)/rx-.10*(y-cy)/ry,v);v=np.where((top<1)&(top>.80),1.02-.35*np.clip((y-cy)/ry,0,1),v)
    l=(y-cy)+.32*(x-cx);k=(top<.80);v=np.where(k&(np.abs(l)<2),.30,v);v=np.where(k&(l>=2)&(l<4),1.1,v);v=v+.03*noise(h,w,1.5,3);o[...,:3]=P_[np.clip((np.clip(v,0,.99)*6+b*.7).astype(int),0,5)];o[...,3]=m*255
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;e&=~m;o[e]=(*INK,255);return o
TABL=_tablet()
def s_most(t):
    q=t-c['most'];
    if t<c['bed']:
        im=TAB.copy();hg(im,226,268,SAND(t));trickle(im,226,268,t);spr(im,rot_(TH_[1 if (q*2.1)%1<.45 else 0],-7,1.),126,lp(416,434,ss(q,0,.3)));f=cl((q-.35)/.16);y=lp(120,366,f*f)-(8*math.sin(math.pi*cl((q-.51)/.16)));
        if q>.30:z=(((X-108)/(44*f+1))**2+((Y-394)/9.)**2<1)&(BB<.8);im[z]=u8(im[z]*.45);spr(im,rot_(TABL,lp(80,0,f)),108,y)
        v,p=view(im,lp(150,136,ss(q,0,1.2)),lp(296,316,ss(q,0,1.2)),lp(1.18,1.32,ss(q,0,1.2)));LB(v,t,c['most']+.02,c['bed']-.02,'MOST PEOPLE','TAKE A TABLET',None,(120,120,150),50);return v
    q=t-c['bed'];z=ss(q,0,.95);im=wide(BD[2 if (t*1.1)%1<.9 else 2],lp(128,60,z));v,p=view(im,150,lp(270,262,z),1.13+.05*z);LB(v,t,c['bed']+.02,c['so']-.02,'AND GO BACK','TO BED',None,(120,120,150),384);return v
def s_so(t):
    q=t-c['so'];i=1 if .75<q<.86 else 0;im=bust('her',i,132,286+1.5*math.sin(t*2.2),1.02,NBG,1.2*math.sin(t*1.3),(.94,.90,1.0));z=ss(q,0,1.5);hy=lp(560,338,ss(q,.02,.24));hg(im,232,hy,SAND(t),s=1.05);trickle(im,232,hy+2,t);v,p=view(im,lp(150,156,z),lp(262,262,z),1.12+.07*z);LB(v,t,c['so']+.02,c['nine']-.02,'SO WHY DOES SHE','HAVE ONE HOUR?',None,RED,384);return v
AMB=PR['bag'].copy();AMB[...,:3]=AMB[...,:3][...,::-1];AMC=PR['ch'].copy();AMC[...,:3]=AMC[...,:3][...,::-1]
for _a in(AMB,AMC):_k=(_a[...,:3].max(2).astype(int)-_a[...,:3].min(2))>34;_a[...,1][_k]=(_a[...,1][_k]*.80).astype(np.uint8)
def s_nine(t):
    q=t-c['nine'];im=DAYB.copy();sw=1.6*math.sin(t*2.1);cv2.line(im,(98,0),(98,60),(110,120,140),5);cv2.line(im,(97,0),(97,60),(210,220,232),2)
    z0=spr(im,rot_(AMB,sw,1.35),98,150);x1=98-2*sw;cv2.line(im,(int(x1),268),(int(x1),300),INK,5);cv2.line(im,(int(x1),268),(int(x1),300),(230,190,120),2);spr(im,AMC,x1,338,sc=1.15);d=(t*2.4)%1;y=int(306+30*d*d);cv2.ellipse(im,(int(x1),y),(3,5),0,0,360,(160,80,14),-1);cv2.ellipse(im,(int(x1),y),(2,3),0,0,360,(255,210,110),-1)
    P_=bez([(x1,398),(x1,470),(210,450),(300,520)],20);p_=[np.round(P_).astype(np.int32)];cv2.polylines(im,p_,False,INK,6);cv2.polylines(im,p_,False,(240,196,130),3)
    n=int(cl((q-.05)/.62)*9);n=max(1,n);x,y=172,112;im[y+5:y+101,x+5:x+95]=(30,34,50);im[y:y+96,x:x+90]=(250,246,232);im[y:y+24,x:x+90]=(200,62,92);im[y-1:y+1,x:x+90]=INK;
    for a in(18,45,72):im[y-7:y+7,x+a-2:x+a+3]=(120,126,150)
    txt(im,(x+45,y+12),'DAYS',VT(32),(255,240,236),'mm');txt(im,(x+45,y+60),str(n),VT(64),(34,26,50),'mm');f=((q-.05)/.62*9)%1
    if q<.67 and n<9:h=int(70*(1-f));z=np.array([238,232,214]);im[y+24+0:y+24+h,x+2:x+88]=z;txt(im,(x+45,y+24+h//2),str(n+1),VT(64),(150,140,150),'mm') if h>40 else None
    z=ss(q,0,1.9);v,p=view(im,lp(156,146,z),lp(248,262,z),1.12+.05*z);LB(v,t,c['nine']+.02,c['hits']-.02,'9 DAYS AGO','CHEMOTHERAPY',None,GO,384);return v
def s_hits(t):
    q=t-c['hits'];im=DEEP.copy();k=.62*ss(q,.12,.95);r=np.random.default_rng(3)
    for i in range(30):x,y=(r.uniform(0,300)+t*12)%300,(r.uniform(0,520)+t*20)%520;im[int(y):int(y)+2,int(x):int(x)+2]=(120,140,190)
    o=PR['tum'][int(k*9)];spr(im,rot_(o,8*math.sin(t*1.5)+q*14,1.28),150,250);rain(im,t,1,26);
    for i in range(10):
        a=r.uniform(0,6.28);u=(q*2.4+i*.1)%1;x,y=150+105*math.cos(a),250+105*math.sin(a);
        if q>.1:cv2.circle(im,(int(x),int(y)),int(3+13*u),(255,214,130),1)
    v,p=view(im,150,258,1.13+.10*ss(q,0,1.));LB(v,t,c['hits']+.02,c['but']-.02,'IT HITS','THE CANCER',None,GRN);return v
def s_but(t):
    q=t-c['but'];im=DEEP.copy();o=ORG['pel'];m=o['m'];dy=58
    def ps(a,m,al=None):put(im,a,m,150,260+dy,1.,0.,al)
    ps(o['im'],m);g=ss(q,.25,.75);u=.5+.5*math.sin(t*6)
    if g>0:ps(u8(ORG['mar']['im']*(1.0+.15*u)),ORG['mar']['m'],.80*g)
    rain(im,t,.8*ss(q,0,.3),20);z=ss(q,.45,1.15)**1.4;v,p=view(im,lp(150,62,z),lp(262,196,z),lp(1.14,2.5,z));LB(v,t,c['but']+.02,c['white']-.02,'BUT ALSO HER','BONE MARROW',None,HOT);return v
def s_white(t):
    q=t-c['white'];k=WCL(t);im=marrow(t,k*1.05);rain(im,t,ss(q,.1,.4)*.9,24);z=ss(q,0,1.4);v,p=view(im,lp(142,152,z),lp(250,266,z),lp(1.42,1.13,z));hud(v,t);LB(v,t,c['white']+.02,c['lining']-.02,'WHERE WHITE CELLS','ARE MADE',None,HOT);return v
def s_lin(t):
    q=t-c['lining'];a=.52
    if q<a:
        im=DEEP.copy();o=ORG['gut'];put(im,o['im'],o['m'],150,300,1.);z=ss(q,.05,a)**1.6;rain(im,t,.6,16);v,p=view(im,lp(150,160,z),lp(236,236,z),lp(1.13,2.2,z))
    else:
        u=q-a;im=gutw(t,150,ss(u,.05,.75));rain(im,t,.7*(1-ss(u,.3,.7)),16);v,p=view(im,150,lp(262,256,ss(u,0,.8)),1.13+.10*ss(u,0,.8));v=mosaic(v,1-u/.12) if u<.12 else v
    hud(v,t);LB(v,t,c['lining']+.02,c['farm']-.02,'AND THE LINING','OF HER GUT',None,HOT);return v
def fall(t):
    k=[i for i in HOLE];od={9:0,3:1,8:2,13:3,4:4,10:5}
    return lambda i:0 if i not in HOLE else (lambda u:cl(u)*(1 if u<1 else 1))((t-c['fence']-.06-od[i]*.15)/.24)
def s_farm(t):
    q=t-c['farm'];z=ss(q,0,1.3);im=farm(t,lp(8,40,z),lambda i:0);v,p=view(im,150,lp(236,270,z),1.12+.02*z);LB(v,t,c['farm']+.02,c['fence']-.02,'PICTURE A FARM','AT NIGHT',None,BLU);return v
def s_fence(t):
    q=t-c['fence'];z=ss(q,0,1.45);im=farm(t,lp(40,120,z),fall(t));v,p=view(im,150,lp(270,292,z),lp(1.14,1.30,z));LB(v,t,c['fence']+.02,c['dogs']-.02,'THE FENCE IS','FULL OF HOLES',None,GO,384);return v
def s_dogs(t):
    q=t-c['dogs'];z=ss(q,0,1.1);im=farm(t,lp(120,260,z),lambda i:1);v,p=view(im,lp(150,158,z),lp(292,342,z),lp(1.30,1.34,z));LB(v,t,c['dogs']+.02,c['bact']-.02,'THE GUARD DOGS','ARE GONE',None,RED,50);return v
def s_bact(t):
    q=t-c['bact'];z=ss(q,.6,1.9);im=gutw(t,lp(0,120,z),1.);v,p=view(im,150,lp(236,262,z),lp(1.34,1.14,z));hud(v,t);LB(v,t,c['bact']+.02,c['brk']-.02,'BACTERIA FROM','HER OWN GUT',None,GRN);LB(v,t,c['brk']+.02,c['walk']-.02,"DON'T HAVE TO",'BREAK IN',None,GO);return v
def godn(t):
    def g(i):
        u=(t-c['walk']-.02-i*.20)/1.55
        return None if u<0 else u
    return g
def s_walk(t):
    a=ss(t,c['into']-.25,c['into']+.55);b=ss(t,c['walk'],c['walk']+.9);im=gutw(t,lp(lp(120,190,b),380,a),1.,godn(t));v,p=view(im,150,lp(262,256,a),lp(1.14,1.18,b));hud(v,t);LB(v,t,c['walk']+.02,c['into']-.02,'THEY WALK','THROUGH THE GAPS',None,GO,384);LB(v,t,c['into']+.02,c['nob']-.02,'AND INTO','HER BLOOD',None,RED,384);return v
def stroll(t0,sp=1.):
    def f(t):
        o=[]
        for i,(x0,x1,y1,d) in enumerate(((290,262,474,.0),(142,236,448,.12),(318,400,498,.30),(290,286,400,.42),(118,196,486,.55),(280,316,480,.2),(142,190,420,.75))):
            u=cl(((t-t0)*sp-d+.55)/2.1);y=lp(318,y1,u);o.append((lp(x0,x1,u),y,8 if y<356 else 11 if y<420 else 15,i%3,i))
        return o
    return f
def s_nob(t):
    q=t-c['nob'];z=ss(q,0,1.3);im=farm(t,lp(110,178,z),lambda i:1,stroll(c['nob']-.45));v,p=view(im,150,lp(318,334,z),lp(1.22,1.28,z));LB(v,t,c['nob']+.02,c['red']-.02,'AND NOTHING','BARKS',None,RED,50);return v
ARM_=ARM['im'].copy()
for _w,_c in((17,INK),(14,(44,62,120)),(9,(86,110,178))):cv2.line(ARM_,(157,227),(262,229),_c,_w)
cv2.line(ARM_,(158,223),(214,224),(196,204,236),3)
def s_red(t):
    q=t-c['red'];im=ARM_.copy();x,y=lp(150,166,ss(q,0,.9)),lp(190,322,ss(q,.05,.95));sk=ARM['skin'];z=sk&(np.hypot(X-176,Y-292)<34)&(BB<.30*(1-np.hypot(X-176,Y-292)/34)+.02);im[z]=u8(im[z]*.8+np.array([230,70,90])*.2);r=np.hypot(X-x,Y-y);k=r>54;im[k]=u8(im[k]*np.array([.70,.68,.84]));
    for R_,w_,cc in((58,9,INK),(58,6,(226,168,60)),(56,2,(255,232,150))):cv2.circle(im,(int(x),int(y)),R_,cc,w_)
    for w_,cc in((15,INK),(11,(120,52,70)),(4,(196,104,116))):cv2.line(im,(int(x+42),int(y+44)),(int(x+110),int(y+122)),cc,w_)
    k=(np.abs((X-x)+(Y-y)+46)<4)&(r<50);im[k]=u8(im[k].astype(float)+60);v,p=view(im,152,lp(258,270,ss(q,0,1.)),1.14);hud(v,t);LB(v,t,c['red']+.02,c['pus']-.02,'HARDLY ANY','REDNESS',None,HOT,384);return v
def s_pus(t):
    q=t-c['pus'];im=TAB.copy();im=u8(im*np.array([.92,1.0,1.1]));f=ss(q,0,.18);z=(((X-154)/112)**2+((Y-392)/20)**2<1)&(BB<.7);im[z]=u8(im[z]*.6);spr(im,rot_(PR['gz'],lp(20,4,f),1.42),150,lp(180,318,f)-5*math.sin(math.pi*cl((q-.18)/.14)));v,p=view(im,150,lp(286,300,ss(q,0,1.)),lp(1.14,1.40,ss(q,.1,1.)));hud(v,t);LB(v,t,c['pus']+.02,c['wc']-.02,'HARDLY ANY','PUS',None,HOT,384);return v
def s_wc(t):
    q=t-c['wc'];x=lp(-20,250,ss(q,-.3,2.6));y=250+10*math.sin(t*2);im=vessel(t,1.,(x,y),ss(t,c['almost']-.05,c['almost']+.6));z=ss(q,0,2.2);v,p=view(im,lp(lp(150,120,.5),158,z),262,lp(1.34,1.13,z));hud(v,t);LB(v,t,c['wc']+.02,c['almost']-.02,'WHITE CELLS','MAKE THOSE',None,BLU,384);LB(v,t,c['almost']+.02,c['fever']-.02,'SHE HAS','ALMOST NONE',None,RED,384);return v
def s_fever(t):
    q=t-c['fever'];i=4 if q>.35 else 2;i=1 if 1.05<q<1.16 else i;im=bust('her',i,150,262+1.5*math.sin(t*2.2),1.02,NBG,1.*math.sin(t*1.3),(.94,.90,1.0));f=ss(q,.05,.28);fl=((q-.3)*2.1)%1<.45;y=lp(560,406,f);spr(im,rot_(TH_[1 if fl else 0],-5,1.06),150,y);u=((q-.3)*2.1)%1
    if q>.3 and u<.7:
        for g in(-1,1):cv2.ellipse(im,(174,int(y)),(int(60+54*u),int(26+54*u)),0,(-30 if g>0 else 150),(30 if g>0 else 210),(150,255,200),2)
    v,p=view(im,150,lp(258,272,ss(q,0,1.5)),1.13+.06*ss(q,0,1.6));hud(v,t);LB(v,t,c['fever']+.02,c['hus']-.02,'THE FEVER MAY BE','HER ONLY WARNING',None,RED,62);return v
def talk(t):return .5+.5*math.sin(t*17)+.4*math.sin(t*29)>.55
def him(t,say):return HM_[2 if say and talk(t) else (0 if ((t+.4)%1.7)<.12 else 1)].copy()
def nurse(t,say,bg=None):
    im=bust('nur',1 if ((t+.2)%2.3)<.1 else 2 if t%1.6<.8 else 0,150,286+1.2*math.sin(t*2),1.04,HBG if bg is None else bg,1.2*math.sin(t*1.7));return im
CA=("SEE HOW YOU ARE","IN THE MORNING");CB_=("WAIT FOR","THE COUNT")
def s_hus(t):
    q=t-c['hus'];im=him(t,t>c['lets']);z=ss(q,0,2.3);v,p=view(im,lp(156,168,z),lp(236,226,z),lp(1.30,1.44,z));LB(v,t,c['hus']+.02,c['lets']-.02,'HER HUSBAND','',None,(120,120,150));
    if t>c['lets']:card(v,t-c['lets'],*CA,y=318)
    return v
def s_ward(t):
    q=t-c['ward'];im=nurse(t,t>c['wait']);spr(im,PR['drum'][int(t*30)%4],70,470,sc=.0001) if 0 else None;z=ss(q,0,2.);v,p=view(im,150,lp(262,256,z),1.12+.08*z);LB(v,t,c['ward']+.02,c['wait']-.02,'THE WARD','',None,(120,120,150))
    if t>c['wait']:card(v,t-c['wait'],*CB_,y=318)
    return v
def s_no(t):
    q=t-c['no'];k=ss(q,-.02,.14);a,_=view(him(t,0),160,250,1.24);b,_=view(nurse(t,0),150,250,1.16);v=a.copy();h=240;s=int(lp(VW,0,k));A=a[78:78+h];B=b[96:96+h];v[:h]=A;v[h:]=B[:,:] if s<=0 else np.concatenate([a[h:,:s],B[:,:VW-s]],1);v[h-2:h+2]=INK
    bx=card(v,1.,*CA,y=134)
    if k>.95:by=card(v,1.,*CB_,y=346);cross(v,t-c['no2'],*by)
    cross(v,q-.10,*bx);return v
def s_goes(t):
    q=t-c['goes'];im=DOR['im'].copy();x0,x1,y0,y1=67,235,84,412;o=ss(q,.10,.55);w_=(x1-x0)//2;g=.5+.5*math.sin(t*1.5)
    for s,xa in((-1,x0-int(w_*.94*o)),(1,x0+w_+int(w_*.94*o))):
        a,b=max(x0,xa),min(x1,xa+w_)
        if b>a:
            z=(X>=a)&(X<b)&(Y>=y0+4)&(Y<y1-2);im[z]=u8(im[z]*np.array([.62,.76,.88])+np.array([20,34,46]));z2=z&(np.abs((X-xa)*1.2+Y*.5-150)<9);im[z2]=u8(im[z2].astype(float)+34)
            for xx in(xa,xa+w_-4):
                if x0<=xx<x1-3:im[y0+2:y1,xx:xx+4]=(40,66,104)
    im[44:80,72:232]=(20,40,96);im[42:44,72:232]=(150,190,240);im[80:82,72:232]=(10,16,40);txt(im,(152,62),'HOSPITAL',VT(32),(255,246,214),'mm')
    z=(Y>412)&(np.abs(X-150)<(60+(Y-412)*1.1))&(BB<.42*o);im[z]=u8(im[z]*.7+np.array([255,214,140])*.35)
    r=np.random.default_rng(2);im[:22][BB[:22]<2]=im[:22][BB[:22]<2]
    f=WLK[int(q*10)%8];k=ss(q,0,1.45);s=lp(1.02,.80,k);yf=lp(470,424,k);A=s;fy=(445-260)*s
    e=(((X-150)/(74*s))**2+((Y-yf)/(10*s))**2<1)&(BB<.7);im[e]=u8(im[e]*.5);put(im,f['im'],f['m'],150,yf-fy,s);v,p=view(im,150,lp(242,246,k),lp(1.10,1.16,k));LB(v,t,c['goes']+.02,c['blood']-.02,'TO HOSPITAL','TONIGHT',None,GRN,384);return v
def s_blood(t):
    q=t-c['blood'];im=HBG.copy();k=Y>404;im[k]=ramp(np.clip(.72+.06*nz(9,4,3.)-.0016*(Y-404),0,.99),hx('4a6078 7088a0 9cb2c2 c6d6de eef6f8'),.85)[k];im[np.abs(Y-404)<1]=INK
    for i,(x,t0) in enumerate(((92,0.),(206,.22))):
        z=(((X-x)/58)**2+((Y-424)/10)**2<1)&(BB<.7);im[z]=u8(im[z]*.6);fl=ss(q,.05+t0,.55+t0);spr(im,PR['bot'][int(round(fl*7))],x,300,sc=1.18);yb=lp(-60,140,ss(q,-.05+t0*.5,.12+t0*.5));P_=bez([(x,yb),(x+6,yb-70),(x+60,60),(x+90,-10)],16);p_=[np.round(P_).astype(np.int32)]
        for w_,cc in((8,INK),(5,(240,170,170)),(3,(176,20,44) if .02+t0<q<.70+t0 else (228,206,214))):cv2.polylines(im,p_,False,cc,w_)
    v,p=view(im,150,lp(272,266,ss(q,0,1.)),1.12+.06*ss(q,0,1.));tick(v,212,86,cl((q-.62)/.16));hour(v,t);LB(v,t,c['blood']+.02,c['abx']-.02,'BLOOD IS TAKEN','',None,RED,384);return v
def s_abx(t):
    q=t-c['abx'];a=.62
    if q<a:
        im=HBG.copy();cv2.line(im,(150,0),(150,40),(210,220,232),4);spr(im,rot_(PR['bag'],1.4*math.sin(t*2),1.5),150,150);spr(im,PR['ch'],150,340,sc=1.25);cv2.line(im,(150,272),(150,306),INK,5);cv2.line(im,(150,272),(150,306),(170,236,240),2);d=(t*3.2)%1;y=int(306+34*d*d);cv2.ellipse(im,(150,y),(3,5),0,0,360,(20,120,140),-1);cv2.ellipse(im,(150,y),(2,3),0,0,360,(200,255,250),-1);cv2.line(im,(150,400),(150,520),INK,6);cv2.line(im,(150,400),(150,520),(190,240,244),3);z=ss(q,0,a);v,p=view(im,150,lp(236,300,z),1.18+.1*z)
    else:
        u=q-a;o=WRD[0];im=WD[0 if (t%1.9)>.1 else 1].copy();L_=o['line']
        for i in range(9):s=(t*.75+i/9)%1;j=s*(len(L_)-1.01);p_=L_[int(j)];cv2.circle(im,(int(p_[0]),int(p_[1])),4,(16,90,110),-1);cv2.circle(im,(int(p_[0]),int(p_[1])),3,(130,250,240),-1)
        z=ss(u,0,1.1);v,p=view(im,lp(132,126,z),lp(262,268,z),1.13+.10*z);v=mosaic(v,1-u/.12) if u<.12 else v
    hour(v,t);LB(v,t,c['abx']+.02,c['within']-.02,'THE ANTIBIOTIC','GOES IN',None,GRN,384);return v
def s_within(t):
    q=t-c['within'];im=vessel(t,1.,None,0.,ss(q,.05,.95));r=np.random.default_rng(7)
    for i in range(34):
        x=(r.uniform(0,330)+t*210)%330-15;y=r.uniform(116,406);cv2.circle(im,(int(x),int(y)),4,INK,-1);cv2.circle(im,(int(x),int(y)),3,(90,226,226),-1);im[int(y)-1:int(y)+1,max(0,int(x)-1):max(0,int(x))+1]=(240,255,255)
    v,p=view(im,150,262,1.13+.08*ss(q,0,.95));hour(v,t);tick(v,212,36,cl((q-.35)/.16));LB(v,t,c['within']+.02,c['count']-.02,'WITHIN THE HOUR','',None,GRN,384);return v
def s_count(t):
    q=t-c['count'];im=HBG.copy();k=Y>372;im[k]=ramp(np.clip(.60+.06*nz(9,4,3.)-.0016*(Y-372),0,.99),hx('4a6078 7088a0 9cb2c2 c6d6de eef6f8'),.85)[k];im[np.abs(Y-372)<1]=INK;spr(im,PR['drum'][int(t*22)%4],150,290+math.sin(t*60)*.8,sc=1.12)
    x,y=66,96;im[y+4:y+104,x+4:x+172]=(30,34,60);im[y:y+100,x:x+168]=(236,238,246);im[y+7:y+93,x+7:x+161]=(12,30,44);txt(im,(x+84,y+30),'COUNT',VT(32),(150,240,220),'mm')
    for i in range(3):cc=(150,240,220) if int(q*5)%4>i else (34,74,84);im[y+58:y+68,x+56+i*22:x+66+i*22]=cc
    v,p=view(im,150,lp(256,262,ss(q,0,1.1)),1.12+.06*ss(q,0,1.1));LB(v,t,c['count']+.02,c['small']-.02,'THE COUNT','CAN COME LATER',None,(120,120,150),384);return v
def s_small(t):
    q=t-c['small'];o=WRD[2];im=WD[1 if .5<q<.6 else 2].copy();L_=o['line']
    for i in range(9):s=(t*.75+i/9)%1;j=s*(len(L_)-1.01);p_=L_[int(j)];cv2.circle(im,(int(p_[0]),int(p_[1])),3,(130,250,240),-1)
    z=ss(q,0,1.1);v,p=view(im,lp(96,84,z),lp(286,290,z),lp(1.9,2.1,z));LB(v,t,c['small']+.02,c['but2']-.02,"IT'S A SMALL",'FEVER',None,RED,384);return v
PRE_=1;BARK=[c['but2']+.42,c['only']+.18,c['only']+.62,c['only']+1.02];LAST=DUR-.30
def dogf(t):
    def f(im,ox):
        op=0;ln=0
        for b in BARK:
            u=(t-b)/.30
            if 0<=u<1:e=math.sin(math.pi*u**.6);op=max(op,e);ln=e
        i=int(round(op*3));D_,tag,mo=PR['dog'][i];x,y=392-ox+(-4*ln),398-2*ln;K=.86;shadow(im,x+4,472,90,10);spr(im,D_,x,y,sc=K);tx,ty=x+K*(tag[0]-D_.shape[1]/2),y+K*(tag[1]-D_.shape[0]/2);mx,my=x+K*(mo[0]-D_.shape[1]/2),y+K*(mo[1]-D_.shape[0]/2)
        for b in BARK:
            u=(t-b)/.42
            if 0<=u<1:
                for g in(0,1,2):
                    r=int(16+64*u+g*11);cv2.ellipse(im,(int(mx),int(my)),(r,r),0,150,214,INK,5 if u<.7 else 3);cv2.ellipse(im,(int(mx),int(my)),(r,r),0,152,212,(255,236,170),2)
        f.tag=(tx,ty)
    return f
def flee(t):
    s=stroll(c['but2']-1.4);k=ss(t,BARK[0]+.1,BARK[0]+2.0);return [(x-90*k*(1 if i%2 else .7),lp(y,316,k*.9),8 if lp(y,316,k*.9)<356 else 11 if y<440 else 15,kd,i) for x,y,sz,kd,i in s(t) if x<330]
def s_dog(t):
    q=t-c['but2'];f=dogf(t);im=farm(t,240,lambda i:1,flee,f,kennels=False);tx,ty=f.tag;z=ss(q,0,1.6);e=0.;ex,ey=0,0
    for b in BARK:
        u=t-b
        if 0<=u<.3:ex,ey=shake(u,3)
    v,p=view(im,lp(lp(150,144,z),tx,e)+ex*(1-e),lp(lp(300,318,z),ty+2,e)+ey*(1-e),lp(lp(1.13,1.24,z),5.2,e))
    LB(v,t,c['but2']+.02,c['only']-.02,'BUT ON THAT FARM','',None,BLU,50);LB(v,t,c['only']+.02,LAST-.10,"IT'S THE ONLY",'DOG LEFT',None,RED,50)
    return v
SC=[('hook0',s_hook),('most',s_most),('so',s_so),('nine',s_nine),('hits',s_hits),('but',s_but),('white',s_white),('lining',s_lin),('farm',s_farm),('fence',s_fence),('dogs',s_dogs),('bact',s_bact),('walk',s_walk),('nob',s_nob),('red',s_red),('pus',s_pus),('wc',s_wc),('fever',s_fever),('hus',s_hus),('ward',s_ward),('no',s_no),('goes',s_goes),('blood',s_blood),('abx',s_abx),('within',s_within),('count',s_count),('small',s_small),('but2',s_dog)]
CT=[c['bed']]+[c[k] for k in('so','nine','hits','but','white','lining','farm','bact','nob','red','pus','wc','fever','hus','ward','goes','blood','abx','within','count','small','but2')]
def s_loop(t):
    q=(t-LAST)/(DUR-LAST);im=TAB.copy();y=lp(-60,300,q**1.5);spr(im,rot_(TH_[2],lp(-64,-28,q),1.),126,y);v,p=view(im,150,300,1.13);return v
SC.append(('last',s_loop));c['last']=LAST;CT.append(LAST)
def frame(t):
    f=s_hook
    for k,g in SC[1:]:
        if t>=c[k]:f=g
    return cuts(f(t),t,C,CT)
if __name__=='__main__':main('nobarking',frame,DUR,sys.argv)
