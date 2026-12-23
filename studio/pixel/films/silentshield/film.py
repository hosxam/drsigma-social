import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/silentshield')
from props import *
import kit;import world;_b=world._b
A_='/home/claude/px/vid/silentshield/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
C,DUR=cues('silentshield',dict(got=('she got',0,-.05),now=('now shes',0,-.08),why=('so why',0,-.08),drv=('driving',0,-.05),four=('shes four',0,-.08),pain=('no pain',0,-.05),well=('she looks',0,-.08),trap=('thats the',0,-.08),down=('go down',0,-.08),clr=('it clears',0,-.08),small=('but a small',0,-.08),turns=('turns toxic',0,-.03),norm=('normally',0,-.08),mops=('mops',0,-.08),much=('too much',0,-.06),thin=('and the shield',0,-.05),gone=('then its',0,-.06),hurt=('and the toxic',0,-.06),liv=('starts on',0,.10),unt=('untreated',0,-.08),d1=('day one',0,-.05),d3=('by day',0,-.08),yel=('yellow',0,-.10),conf=('and confused',0,-.03),smile=('so her smile',0,-.08),send=('dont send',0,-.08),home=('home on',0,.0),vom=('or make',0,-.04),vx=('vomit',0,.0),find=('find out',0,-.02),take=('take a',0,-.08),h4=('four hours',0,-.05),read=('and read',0,-.05),high=('too high',0,-.08),give=('give',0,-.08),reb=('it rebuilds',0,-.08),best=('and it works',0,-.08),h8=('eight hours',0,-.05),still=('while she',0,-.06),sure=('not sure',0,-.08),how=('or how',0,-.05),treat=('treat',0,-.08),end=('shes still',0,-.08),right=('he was',0,-.08)),tail=.95)
c=C;SH=(44,142,224);TX=(232,110,20);OK=(20,150,138);BAD=(214,40,60);AMB_=(230,160,30)
CR,CB_,LV_,CL,OB=[ld(n) for n in('car','cab','liv','clinic','obj')];MSK=ld('msk');BAG=pickle.load(open('/home/claude/px/vid/dammedkidney/a/bag.pkl','rb'))
S=Sim(c['turns']-.25,c['much'],c['gone']+.10,c['hurt']+.05,c['unt']-.2,c['reb']+.08,c['best']-.10)
pp=lambda t,sp,n:(lambda i:i if i<n else 2*n-2-i)(int(t*sp)%(2*n-2))
def paste(im,q,dx=0,dy=0):
    x,y=q['o'];x+=int(round(dx));y+=int(round(dy));m=q['m'];h_,w_=m.shape;ya,yb,xa,xb=max(0,y),min(H,y+h_),max(0,x),min(W,x+w_);s=(slice(ya-y,yb-y),slice(xa-x,xb-x));D=(slice(ya,yb),slice(xa,xb));k=m[s];im[D][k]=q['im'][s][k];o=np.zeros((H,W),bool);o[D]=k;return o
def motes(im,t,n=22,col=(255,226,170),seed=5):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((r.uniform(0,W)+t*r.uniform(-6,9))%W);y=int((r.uniform(0,H)-t*r.uniform(3,12))%H)
        if math.sin(t*r.uniform(1,3)+i)>0:im[y,x]=col
BEAT=8.2                       # sung frames a second
def si(t):return int(t*BEAT+2)%8
def bump(t):return 1.3*math.sin(t*13)*(.5+.5*math.sin(t*2.1))
def quav(im,t,x,y,n=3,col=(255,232,150)):
    """little notes float up from her mouth"""
    for i in range(n):
        u=(t*.62+i/n)%1
        if u>.88:continue
        px=int(x+26*math.sin(u*5+i*2)+(i-1)*20+18*u);py=int(y-96*u);s=1 if u<.15 else 2
        for o,cc in((2,(40,16,30)),(0,col)):
            cv2.ellipse(im,(px,py),(3*s-1+o//2,2*s+o//2),-20,0,360,cc,-1);cv2.line(im,(px+3*s-2,py),(px+3*s-2,py-8*s),cc,1+o);cv2.line(im,(px+3*s-2,py-8*s),(px+6*s,py-5*s),cc,1+o)
def carW(t,i=None,notes=True):
    bg=CR['Wbg'];im=bg['im'].copy();w=bg['win'];im[w]=city(t,1.,-66)[w];i=si(t) if i is None else i;m=paste(im,CR['W'][i],0,bump(t));im=sweep(im,t,.9)
    if notes:quav(im,t,190,118)
    return im,m,i
def carF(t,i=None,notes=False):
    bg=CR['Fbg'];im=bg['im'].copy();w=bg['win'];im[w]=city(t,1.3,-90)[w];i=si(t) if i is None else i;m=paste(im,CR['F'][i],0,bump(t));im=sweep(im,t,.9);
    if notes:quav(im,t,226,170)
    return im
def cabin(t):
    im=CB_['im'][si(t)].copy();w=CB_['win'];im[w]=city(t,.8,30)[w];im=np.roll(im,int(round(bump(t))),0);im=sweep(im,t+.4,1.);y=398
    for j,x in enumerate((40,58,76)):cv2.rectangle(im,(x,470),(x+10,476),((90,240,190),(255,190,80),(120,190,255))[j] if (int(t*3)+j)%4 else (60,50,80),-1)
    return im
LSP=LV_[3];_ys,_xs=np.nonzero(LSP['m']);LCX,LCY,LWD=_xs.mean(),_ys.mean(),np.ptp(_xs)
def xray(t,i,k,glow=1.,shield=None,red=0.):
    """k 0..1 : she turns to blue glass and the liver shows in its place, under the ribs on her right"""
    im,m,_=carW(t,i,False);m=np.roll(MSK[i],int(round(bump(t))),0);g=(im@np.array([.3,.59,.11]))[...,None]/255.;d=np.clip(im*(1-.62*k),0,255);bl=np.clip(g*np.array([90,196,255])*1.15+np.array([4,20,46]),0,255);q=m&(BT<k*1.05);d[~m]=np.clip(d[~m]*np.array([.8,.85,1.1]) if k>.5 else d[~m],0,255);d[q]=bl[q];im=d.astype(np.uint8);ed=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));im[ed&q]=(150,232,255)
    lx,ly,lw,lm=CR['liv'][i];ly+=bump(t);s=lw/LWD
    if k>.4:
        gl=np.clip(1-np.hypot(X_-lx,Y_-ly)/34,0,1)*(.6+.4*math.sin(t*9))*glow;kk=BT<gl*.8;im[kk]=np.clip(im[kk]*.55+(np.array([255,130,60]) if not red else np.array([255,50,50]))*.5,0,255)
    return im,(lx,ly,s)
def livpaste(im,q,sick,x,y,s):
    a=np.where((q['n']+1.1<sick*2.6)[...,None],q['sick'],q['im']) if sick>0 else q['im'];n=(H,W);A=np.float32([[s,0,x-LCX*s],[0,s,y-LCY*s]]);aa=cv2.warpAffine(a,A,(W,H),flags=cv2.INTER_AREA if s<.5 else 0);mm=cv2.warpAffine(q['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=aa[mm];return mm
def xr(t,i,k,z,cx,cy,sick=0.,red=0,tiles=None):
    """x-ray picture that is already zoomed : liver is redrawn sharp at the final size"""
    im,(lx,ly,s)=xray(t,i,k,red=red);wx,wy=cx,cy;w,h=W/z,H/z;A=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]);o=cv2.warpAffine(im,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);X,Y=(lx-cx)*z+W/2,(ly-cy)*z+H/2
    if k>.4:livpaste(o,LSP,sick,X,Y,s*z)
    return o,(X,Y,s*z)
def tileat(im,x,y,sc,on,since):
    if on:bput(im,TI,TM_,x,y,sc)
    elif since<.09:bput(im,np.full_like(TI,255),TM_,x,y,sc*1.15)
    elif since<.5:
        k=(since-.09)/.41
        for z in range(6):a=z*1.047+.3;p_,q_=x+(8+26*k)*sc*math.cos(a),y+(8+26*k)*sc*math.sin(a)+40*k*k;r=5*sc*(1-k)+1;cv2.fillPoly(im,[np.array([(p_-r,q_),(p_+1,q_-r),(p_+r,q_+r*.6)]).astype(np.int32)],(120,210,250))
LBG=bgd('10060e 220c18 3c1622 5c2430',12,(130,240,130))
VP=bez([(196,530),(200,450),(170,380),(120,262)],24);VD,VT_=polyd(X_,Y_,VP)
def liver(t,sick=0.,flow=1):
    im=LBG.copy();motes(im,t,24,(200,90,80));q=LV_[pp(t,4.5,7)]
    # the vein that brings everything from the gut, going in underneath
    k=VD<17;u=VD/17;im[k]=ramp(np.clip(.70-.42*u-.0018*(X_-150)+.05*n1,0,.99),hx('0a0c26 1c2458 304488 5a7cc0 9cbce4 e0f0fa'),.8)[k];im[np.abs(VD-17)<1.2]=(8,8,24);k=VD<9;im[k]=(34,16,50)
    r=np.random.default_rng(3)
    for i in range(22):
        z=(i/22+t*.42)%1;x,y=VP[int(z*23)];j=r.uniform(-6,6)
        if i%2:bput(im,RBC[i%4][0],RBC[i%4][1],x+j,y,.55)
        else:_b(im,x+j,y,4.6,DRG,(50,44,60))
    m=q['m'];s=np.roll(np.roll(m,10,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=np.where((q['n']+1.1<sick*2.6)[...,None],q['sick'],q['im'])[m] if sick>0 else q['im'][m]
    if sick>0:
        e=m&(np.abs(q['n']+1.1-sick*2.6)<.07)&(sick<.95);im[e]=(255,150,60)
    if flow:                       # changed drug washes out over the top, harmless
        for i in range(13):
            z=(r.uniform()+t*.55)%1;a=r.uniform(-1.25,1.0);x0,y0=140+70*math.sin(a),250-46*math.cos(a);R=1+z*1.25;x,y=140+(x0-140)*R*1.15,250+(y0-250)*R*1.2-30*z
            if z<.92:_b(im,x,y,5*(1-.4*z),SAFE,(4,40,40))
    if sick>.05:
        for i in range(10):
            z=(r.uniform()+t*1.1)%1;a=r.uniform(0,6.28);x,y=140+(150*(1-z)+20)*math.cos(a),250+(130*(1-z)+20)*math.sin(a);toxic(im,x,y,4.6,t,i)
    return im
# ---- face chip and score
def _chip(a,x0,y0,w):q=cv2.resize(a[y0:y0+w,x0:x0+w],(38,38),interpolation=cv2.INTER_AREA);return q
_f=CR['Fbg']['im'].copy();_f[CR['Fbg']['win']]=(86,50,110);_g1=_f.copy();paste(_g1,CR['F'][8]);_g2=_f.copy();paste(_g2,CR['F'][2]);FC=[_chip(_g1,76,150,170),_chip(_g2,76,140,170)]
def score(v,t,t0,lev,t1=1e9,face=None):
    if t<t0 or t>t1:return
    y=int(lp(-52,24,ss(t,t0,t0+.15)));x,w,h=14,242,44
    if y<2:return
    lo=lev<.34;bd=(90,190,250) if not lo else (226,44,60);v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y-1:y+h+1,x-1:x+w+1]=(10,8,18);v[y:y+h,x:x+w]=(12,18,38);v[y:y+2,x:x+w]=bd
    f=FC[int(t*3)%2] if face is None else face;v[y+4:y+42,x+3:x+41]=f;cv2.rectangle(v,(x+2,y+3),(x+41,y+42),bd,1)
    txt(v,(x+50,y+h//2+2),'SHIELD',VT(32),(226,240,250),'lm');bx,n=x+136,9
    for i in range(n):
        on=i<lev*n-.01;co=((92,188,246) if not lo else (240,80,70)) if on else ((30,36,60) if not(lo and int(t*6)%2) else (84,20,34));v[y+13:y+32,bx+i*11:bx+i*11+8]=co
        if on:v[y+13:y+16,bx+i*11:bx+i*11+8]=(214,242,255) if not lo else (255,190,170)
def hours(v,t,t0,h,name,col,wedge=None,x=212,y=62,r=30):
    k=ss(t,t0,t0+.16);clock(v,x,lp(-50,y,k),r,h,wedge,col)
def cal(v,t,t0,s,col=(200,40,52),x=186,y=26):
    k=ss(t,t0,t0+.14);y=int(lp(-60,y,k));w,h=72,50
    if y<1:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y-2:y+h+2,x-2:x+w+2]=(16,12,20);v[y:y+h,x:x+w]=(246,240,224);v[y:y+15,x:x+w]=col
    for a in(14,56):v[y-5:y+6,x+a-1:x+a+3]=(60,56,70)
    txt(v,(x+w//2,y+33),s,VT(32),(26,20,32),'mm')
def whatif(v,t):
    v=np.clip(v.astype(float)*np.array([.86,.90,1.06])+np.array([0,2,8]),0,255).astype(np.uint8);o=int(t*40)%16
    for i in range(-o,VW,16):v[2:5,max(0,i):max(0,i+9)]=(210,236,255);v[VH-5:VH-2,max(0,i):max(0,i+9)]=(210,236,255)
    for i in range(-o,VH,16):v[max(0,i):max(0,i+9),2:5]=(210,236,255);v[max(0,i):max(0,i+9),VW-5:VW-2]=(210,236,255)
    return v
def rewind(v,t):
    r=np.random.default_rng(int(t*30));v=v.copy()
    for i in range(7):y=int(r.uniform(0,VH-12));h_=int(r.integers(3,11));v[y:y+h_]=np.roll(v[y:y+h_],int(r.integers(-26,26)),1);v[y]=(230,240,255)
    for i in range(2):x=104+i*30;cv2.fillPoly(v,[np.array([(x+26,210),(x+26,250),(x,230)])],(20,14,26));cv2.fillPoly(v,[np.array([(x+23,215),(x+23,245),(x+4,230)])],(255,255,255))
    return v
def seq(t,n=4):return (3 if (t*.43)%1>.94 else (0,1,0,2)[int(t*2.2)%4])
def bedim(t,key,win,i=None):
    im=CL[key][seq(t) if i is None else i].copy();w=im.sum(-1)==0;q=city(t*.03,1.,60 if win=='winB' else 10);im[w]=(q[w]*np.array([.5,.55,.85])).astype(np.uint8);motes(im,t,16);return im
def dripfx(im,t):
    x,y=CL['cham'];u=(t*2.4)%1;yy=int(y+2+16*u*u);xx=int(x);im[yy:yy+3,xx-1:xx+2]=(200,250,255)
def bottle(t,k):
    im=OB[int(round(cl(k)*(len(OB)-1)))].copy();motes(im,t,14);return im
BBG=bgd('06141e 0c2834 164456 28687a',9,(150,240,130))
def bag(t,a):
    im=BBG.copy();motes(im,t,16,(150,220,220));y=int(lp(120,296,ss(t,a-.05,a+.25)));sw=2.4*math.sin(t*2.6)*(1+2*math.exp(-max(0,t-a-.2)*4));b=BAG['im'];q=np.zeros((H,W,3),np.uint8);m=put(q,b,BAG['m'],150,y,1.0,sw);s=np.roll(np.roll(m,9,0),8,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=q[m];lx,ly=BAG['lab'];lx+=8;ly+=y-260
    for j,w in enumerate((62,44,56,30)):cv2.line(im,(int(lx-34),int(ly-22+j*14)),(int(lx-34+w),int(ly-22+j*14)),(60,130,140),2)
    cx,cy=150,y+(BAG['cham'][1]-260)
    for j in range(3):u=(t*2.4+j/3)%1;_b(im,cx+3-sw,cy-22+42*u*u,3.6,hx_D,(2,24,28))
    return im
hx_D=hx('045048 0c9c84 48e0bc c8fff0')
def okmark(v,x,y,q,s=1.):
    if q<=0:return
    P=[(x-22*s,y),(x-6*s,y+17*s),(x+26*s,y-20*s)];k=cl(q/.2)
    for th,co in((13,(6,40,30)),(8,(50,214,130)),(3,(190,255,214))):
        cv2.line(v,tuple(int(a) for a in P[0]),tuple(int(a) for a in P[1]),co,th);e=(int(lp(P[1][0],P[2][0],k)),int(lp(P[1][1],P[2][1],k)));cv2.line(v,tuple(int(a) for a in P[1]),e,co,th)
def qm(v,x,y,t,s=0):
    y=int(y+4*math.sin(t*5+s));txt(v,(x+2,y+2),'?',VT(48),(20,12,20),'mm');txt(v,(x,y),'?',VT(48),(255,226,120),'mm')
kv=lambda t,K,s=(0,0):[a+b for a,b in zip(keys(t,K),(s[0],s[1],0))]
def hookcam(t):return kv(t,[(0,(150,214,1.30)),(.30,(152,206,1.42))])
def frame(t):
    t=float(t);e=c
    if t<e['got']:
        b=.30
        if t<b:im,_,_=carW(t);v,p=view(im,*hookcam(t))
        else:
            q=t-b;z=lp(1.42,4.4,ss(q,-.02,.36));lx,ly,_,_=CR['liv'][si(b)];im,(X,Y,s)=xr(t,si(b),1.,z,lp(152,lx,ss(q,0,.2)),lp(206,ly,ss(q,0,.2)),0,red=1)
            if q>.12:
                for j,(dx,dy) in enumerate(((-37,-22),(0,-22),(37,-22),(-18,8),(19,8))):sc=1.12*ss(q,.10,.18);tileat(im,X+dx*1.1,Y+dy*1.1,max(.2,sc),j!=1 or q<.27,q-.27)
            v,p=view(im,150,260,1.12)
            if q<.06:flash(v,q)
        LB(v,t,.03,e['got']-.03,'AN HOUR AGO','',None,AMB_)
    elif t<e['now']:
        a=e['got'];im=bottle(t,(t-a)/.95);v,p=view(im,*kv(t,[(a,(150,270,1.12)),(e['now'],(146,284,1.26))]));LB(v,t,a+.02,e['now']-.04,'SHE GOT INTO THE','PARACETAMOL',None,BAD,40)
    elif t<e['why']:
        a=e['now']
        if t<a+.80:im=carF(t,None,True);v,p=view(im,*kv(t,[(a,(150,226,1.25)),(a+.8,(150,214,1.36))]))
        else:im,_,_=carW(t);v,p=view(im,*kv(t,[(a+.8,(150,246,1.12)),(e['why'],(150,236,1.22))]))
        LB(v,t,a+.02,e['why']-.04,"NOW SHE'S SINGING",'IN THE BACK SEAT',None,OK)
    elif t<e['four']:
        a=e['why'];d=e['drv']
        if t<d:im=cabin(t);v,p=view(im,*kv(t,[(a,(150,290,1.12)),(d,(166,262,1.26))]))
        else:im=pov(t,ss(t,d,e['four']+.1));v,p=view(im,*kv(t,[(d,(150,258,1.12)),(e['four'],(150,232,1.28))],(0,bump(t))))
        LB(v,t,a+.02,e['four']-.05,'SO WHY DRIVE TO','THE HOSPITAL?',None,BAD)
    elif t<e['trap']:
        a=e['four'];w_=e['well']
        if t<w_:im,_,_=carW(t);v,p=view(im,*kv(t,[(a,(150,282,1.18)),(e['pain'],(150,276,1.24)),(w_,(150,214,1.42))]));LB(v,t,a+.02,e['pain']-.03,"SHE'S FOUR",'',None,OK);LB(v,t,e['pain'],w_-.04,'NO PAIN','',None,OK)
        else:im=carF(t,9 if .55<t-w_<.72 else 8 if t<w_+.72 else None);v,p=view(im,*kv(t,[(w_,(152,232,1.30)),(e['trap'],(152,220,1.55))]));LB(v,t,w_+.02,e['trap']-.04,'SHE LOOKS','COMPLETELY WELL',None,OK)
    elif t<e['clr']:
        a=e['trap'];d=e['down'];i=8;lx,ly,_,_=CR['liv'][i];k=ss(t,a+.05,a+.28);z,cx,cy=[lp(*q,ss(t,d,e['clr']+.02)) for q in((lp(1.18,1.34,ss(t,a,d)),6.4),(150,lx),(214,ly))];im,(X,Y,s)=xr(t,i,k,z,cx,cy,0,red=t<d);v,p=view(im,150,260,1.12)
        if t<d:
            for j in range(2):u=((t-a)*1.6+j*.5)%1;x,y=p(X,Y);cv2.circle(v,(x,y),int(8+44*u),(255,90,80) if u<.6 else (150,40,60),2)
            edge(v,(200,30,50)) if int(t*6)%2 else None
        LB(v,t,a+.02,d-.04,"THAT'S THE TRAP",'',None,BAD);LB(v,t,d+.02,e['clr']-.04,'GO DOWN TO','HER LIVER',p(X,Y),TX)
    elif t<e['small']:
        a=e['clr'];im=liver(t);v,p=view(im,*kv(t,[(a,(150,262,1.12)),(e['small'],(150,262,1.30))]));LB(v,t,a+.02,e['small']-.04,'IT CLEARS','THE DRUG',None,OK)
    elif t<e['liv']+.12:
        l=e['liv']+.12;rate=float(np.interp(t,[0,e['much']-.1,e['much']+.3,99],[1,1,2.6,2.6]));im=workshop(S,t,rate);n=e['norm'];m_=e['much'];g=e['gone'];h_=e['hurt']
        v,p=view(im,*kv(t,[(e['small'],(150,150,1.35)),(e['turns'],(156,206,1.62)),(n-.1,(160,232,1.62)),(n+.35,(150,286,1.34)),(m_,(150,284,1.20)),(m_+.3,(150,270,1.12)),(e['thin']+.2,(150,292,1.30)),(g,(150,300,1.42)),(h_,(150,320,1.42)),(l,(150,360,1.36))],shake(t-g-.12,5) if t>g else (0,0)))
        LB(v,t,e['small']+.02,e['turns']-.03,'BUT A SMALL PART','',None,TX);LB(v,t,e['turns'],n-.04,'TURNS TOXIC','',None,TX);LB(v,t,n+.02,e['mops']-.03,'A SHIELD INSIDE','THE LIVER',None,SH);LB(v,t,e['mops'],m_-.04,'MOPS IT UP','',None,SH);LB(v,t,m_+.02,e['thin']-.03,'TOO MUCH','',None,BAD);LB(v,t,e['thin'],g-.04,'THE SHIELD','RUNS THIN',None,BAD);LB(v,t,g+.02,h_-.04,"THEN IT'S GONE",'',None,BAD)
        if t>g and t<h_ and int(t*8)%2:edge(v,(214,30,50))
        LB(v,t,h_+.02,l-.03,'AND THE','TOXIC PART',None,TX)
    elif t<e['unt']:
        a=e['liv']+.12;im=liver(t,lp(.18,.80,ss(t,a-.1,e['unt'])),0);v,p=view(im,*kv(t,[(a,(150,262,1.36)),(e['unt'],(146,258,1.18))],shake(t-a,4)));LB(v,t,a+.02,e['unt']-.03,'STARTS ON THE','LIVER ITSELF',None,TX)
    elif t<e['smile']:
        a=e['unt'];d1=e['d1'];d=e['d3'];y_=e['yel'];rw=e['smile']-.30
        if t<d:im=bedim(t,'nodrip','winB') if t<d1+.55 else bedim(t,'okF','winF');v,p=view(im,*(kv(t,[(a,(178,262,1.12)),(d1+.55,(172,250,1.22))]) if t<d1+.55 else kv(t,[(d1+.55,(150,196,1.45)),(d,(150,190,1.55))])))
        else:
            i=(0,1,0,1,2)[int((t-d)*2.6)%5]
            if t<y_:im=bedim(t,'illB','winB',i);v,p=view(im,*kv(t,[(d,(178,262,1.13)),(y_,(150,246,1.34))]))
            else:im=bedim(t,'illF','winF',i);v,p=view(im,*kv(t,[(y_,(152,206,1.36)),(e['smile'],(152,200,1.50))],(3*math.sin(t*2.4),0)))
            if t>e['conf'] and t<rw:qm(v,46,176,t);qm(v,232,150,t,2)
        v=whatif(v,t)
        if t<d:cal(v,t,d1-.02,'DAY 1',(20,150,138))
        else:cal(v,t,d-.2,'DAY 3')
        if t>rw:v=rewind(v,t)
        LB(v,t,a+.02,d1-.03,'UNTREATED','',None,BAD);LB(v,t,d1,d-.04,'SHE CAN LOOK','PERFECT',None,OK);LB(v,t,d+.02,y_-.03,'BY DAY 3','',None,BAD);LB(v,t,y_,e['conf']-.02,'YELLOW','',None,AMB_);LB(v,t,e['conf'],rw,'AND CONFUSED','',None,BAD)
    elif t<e['send']:
        a=e['smile'];k=ss(t,a+.05,a+.30);im=carF(t);v,p=view(im,152,322,1.30);w2,_=view(workshop(S,lp(17.1,18.95,ss(t,a+.1,e['send']-.3)),2.),150,300,1.28);y=int(lp(VH,246,k));v[y:]=w2[y-118 if y-118>=0 else 0:][:VH-y] if y<VH else v[y:]
        if y<VH:v[max(0,y-3):y+3]=(16,10,20);v[y-1:y+1]=(246,241,226)
        LB(v,t,a+.02,e['send']-.04,'HER SMILE TELLS','YOU NOTHING',None,BAD)
    elif t<e['find']:
        a=e['send'];b=e['vom'];im=bedim(t,'nodrip','winB') if t<b else bedim(t,'okF','winF');v,p=view(im,*(kv(t,[(a,(178,262,1.13)),(b,(174,256,1.18))]) if t<b else kv(t,[(b,(150,190,1.40)),(e['find'],(150,186,1.48))])))
        if t<b:B=card(v,t-a,"SHE'S FINE,",'SEND HER HOME',330);cross(v,t-e['home'],*B)
        else:B=card(v,t-b,'MAKE HER','VOMIT',330);cross(v,t-e['vx']+.10,*B)
    elif t<e['take']:
        a=e['find'];im=bottle(t,1-.10*(.5+.5*math.sin(t*9)));v,p=view(im,*kv(t,[(a,(150,270,1.12)),(e['take'],(150,282,1.24))]));k=ss(t,a+.05,a+.85);clock(v,135,int(lp(-70,112,ss(t,a-.05,a+.16))),62,lp(9.,6.,k),(6,lp(9.,6.02,k)) if k<.99 else None,(230,160,30));LB(v,t,a+.02,e['take']-.04,'FIND OUT WHEN','IT HAPPENED',None,AMB_)
    elif t<e['read']:
        a=e['take'];im=tube(t,ss(t,a+.1,e['h4']+.2));v,p=view(im,*kv(t,[(a,(150,262,1.12)),(e['read'],(140,266,1.24))]));k=ss(t,a+.3,e['h4']+.15);clock(v,int(lp(330,208,ss(t,a+.05,a+.3))),150,44,4*k,(0,max(.02,4*k)),(214,40,60));LB(v,t,a+.02,e['h4']-.03,'TAKE A','BLOOD LEVEL',None,BAD);LB(v,t,e['h4'],e['read']-.04,'AT 4 HOURS','',None,BAD)
    elif t<e['give']:
        a=e['read'];h_=e['high'];im=chart(t,ss(t,a-.05,a+.55),ss(t,a+.50,a+.86),t>h_);X,Y=chx(4),132;v,p=view(im,*kv(t,[(a,(150,262,1.12)),(h_-.1,(148,252,1.14)),(e['give'],(140,206,1.62))],shake(t-a-.86,4) if t<h_ else (0,0)));LB(v,t,a+.02,h_-.04,'READ IT','ON THE CHART',None,SH,294);LB(v,t,h_+.02,e['give']-.03,'TOO HIGH?','',None,BAD)
    elif t<e['reb']:
        a=e['give'];im=bag(t,a);v,p=view(im,*kv(t,[(a,(150,250,1.12)),(e['reb'],(150,290,1.24))]));LB(v,t,a+.02,e['reb']-.04,'GIVE','ACETYLCYSTEINE',None,OK)
    elif t<e['best']:
        a=e['reb'];im=workshop(S,t,1.,True,True);v,p=view(im,*kv(t,[(a,(150,190,1.16)),(a+.5,(150,272,1.24)),(e['best'],(150,300,1.36))]));LB(v,t,a+.02,e['best']-.04,'IT REBUILDS','THE SHIELD',None,SH)
    elif t<e['sure']:
        a=e['best'];s_=e['still']
        if t<s_:im=bedim(t,'okB','winB');dripfx(im,t);v,p=view(im,*kv(t,[(a,(150,250,1.12)),(s_,(134,240,1.24))]));k=ss(t,a+.15,e['h8']+.2);clock(v,204,int(lp(-60,84,ss(t,a,a+.18))),50,8*k,(0,max(.02,8*k)),(20,150,138),True,(120,214,170));LB(v,t,a+.02,s_-.04,'BEST IN THE','FIRST 8 HOURS',None,OK)
        else:im=bedim(t,'okF','winF');v,p=view(im,*kv(t,[(s_,(150,212,1.30)),(e['sure'],(150,204,1.44))]));LB(v,t,s_+.02,e['sure']-.04,'WHILE SHE STILL','LOOKS FINE',None,OK)
    elif t<e['treat']:
        a=e['sure'];im=bottle(t,1-.10*(.5+.5*math.sin(t*7)));v,p=view(im,*kv(t,[(a,(150,270,1.12)),(e['treat'],(160,296,1.36))]));clock(v,135,int(lp(-70,112,ss(t,a-.05,a+.14))),58,0,None,(230,160,30),False)
        y=int(lp(-70,112,ss(t,a-.05,a+.14)));qm(v,135,y,t);
        if t>e['how']:qm(v,52,230,t,1);qm(v,222,226,t,2)
        LB(v,t,a+.02,e['how']-.03,'NOT SURE WHEN?','',None,AMB_);LB(v,t,e['how'],e['treat']-.04,'OR HOW MUCH?','',None,AMB_)
    elif t<e['end']:
        a=e['treat'];im=bag(t+9,a+8.6);v,p=view(im,*kv(t,[(a,(150,262,1.32)),(e['end'],(150,250,1.18))],shake(t-a-.05,6)));okmark(v,206,120,t-a-.04,1.2);LB(v,t,a+.0,e['end']-.03,'TREAT','',None,OK)
    else:
        a=e['end'];r_=e['right'];z=DUR-.42
        if t<r_:im=carF(t,None,True);v,p=view(im,*kv(t,[(a,(150,226,1.25)),(r_,(150,214,1.40))]));LB(v,t,a+.02,r_-.04,"SHE'S STILL",'SINGING',None,OK)
        elif t<z:im=cabin(t);v,p=view(im,*kv(t,[(r_,(150,290,1.12)),(z,(176,250,1.36))]))
        else:im,_,_=carW(t-DUR);v,p=view(im,*kv(t,[(z,(150,240,1.14)),(DUR,(150,214,1.30))]))
        LB(v,t,r_+.02,DUR-.10,'HE WAS RIGHT','NOT TO WAIT',None,OK)
    # the score
    if e['norm']<=t<e['unt']:score(v,t,e['norm'],S.level(t))
    elif e['smile']<=t<e['send']:score(v,t,e['smile']+.1,S.level(lp(17.1,18.95,ss(t,e['smile']+.1,e['send']-.3))))
    elif e['reb']<=t<e['best']:score(v,t,e['reb'],S.level(t),face=FCB)
    return cuts(v,t,C,['got','now',e['now']+.80,'why','drv','four','well','clr','small',e['liv']+.12,'unt',e['d1']+.55,'d3','yel','smile','send','vom','find','take','read','give','reb','best','still','sure','treat','end','right',DUR-.42])
_o=CL['okF'][0].copy();_o[_o.sum(-1)==0]=(50,40,90);FCB=_chip(_o,66,150,170)
if __name__=='__main__':main('silentshield',frame,DUR,sys.argv)
