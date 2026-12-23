import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/fadedroom']
from kit import *
import kit
HERE='/home/claude/px/vid/fadedroom/'
C,DUR=cues('fadedroom',dict(why=('so why',0,-.06),used=('he used',0,-.08),now=('now he',0,-.07),hol=('they took',0,-.08),same=('he came',0,-.07),imag=('imagine',0,-.08),turns=('turns the',0,-.05),food=('food loses',0,-.08),wakes=('he wakes',0,-.08),reads=('he reads',0,-.07),gone=('and its gone',0,-.03),fault=('and somehow',0,-.08),
  lazy=('that isnt',0,-.07),nolazy=('laziness',0,-.05),brain=('the brain',0,-.08),mood=('mood',0,-.05),inter=('interest',0,-.05),slp=('sleep',0,-.05),out=('out of',0,-.05),week=('a week',0,-.08),reset=('doesnt reset',0,-.05),ask=('so ask',0,-.07),sleeps=('ask how',0,-.06),kindly=('then kindly',0,.18),if_=('ask if',0,-.05),
  yes=('if he',1,-.07),stay=('stay with',0,-.05),help=('and get',0,-.02),five=('five signs',0,-.08),two=('for two',0,-.05),way=('getting in',0,-.05),dep=('thats depression',0,-.06),check=('check his',0,-.08),thy=('thyroid',0,-.10),treat=('and it can',0,-.08),talk=('talking',0,-.06),some=('for some',0,-.07),med=('a medicine',0,-.03),said=('he said',0,-.08),next_=('somebody asked',0,-.08),little=('and a little',0,-.07),back=('back',1,0.)),tail=1.15)
c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
SL,CHEER,BUST,PLATE,BED_,BOOK,THER,BEACH,EMPTY,NOT,CHAIR,JOIN,BOTH,TALK,STAY,LIFT,DOOR,CASE,PILL=[A(n) for n in('slump','cheer','bust','plate','bed','book','therapy','beach','empty','noTab','chair','join','both','talk','stay','lift','door','case','pill')]
TL=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;CY=(50,150,220);VIO=(150,90,210);TEAL=(30,160,150)
P0=lambda n:pickle.load(open('/home/claude/px/vid/'+n,'rb'))
_n=P0('curledhand/a/neck.pkl');NB_,NT_=_n['b'][0],_n['t'][0];TUBE=P0('brickpedal/a/tube.pkl');BR=P0('alcohol/a/brainB.pkl')[0];del _n
RAIN=[(236,70,80),(244,120,60),(250,176,50),(246,220,70),(150,206,80),(60,180,120),(50,180,190),(60,150,230),(100,110,230),(160,90,220),(214,80,190),(240,90,140),(246,130,120),(250,200,120)]
# ------------------------------------------------ how much colour is left, 0..14
KC=[(0,14),(c['imag'],14),(c['imag']+.5,14),(c['turns']+.1,13),(c['food'],10),(c['wakes'],8),(c['reads'],6.6),(c['fault'],5),(c['lazy'],2.6),(c['ask'],2),(c['sleeps'],3),(c['kindly'],3.6),(c['yes'],4),(c['stay'],4),(c['stay']+.4,5),(c['five'],5),(c['talk'],5),(c['some'],7),(c['said'],8),(c['little'],8),(c['back']+.3,10.4),(DUR,10.4)]
lev=lambda t:float(np.interp(t,[a for a,_ in KC],[b for _,b in KC]))
def bar(v,t,t0=None,y=26):
    u=1. if t0 is None else ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-50,y,u));x0,w,h=14,242,34;n=int(round(lev(t)))
    if y<-34:return
    Y0=max(0,y);v[max(0,y+3):y+h+3,x0+3:x0+w+3]=(6,6,10);v[max(0,y-2):y+h+2,x0-2:x0+w+2]=(18,16,24);v[Y0:y+h,x0:x0+w]=(14,18,30)
    txt(v,(x0+7,y+1),'COLOUR',VT(32),(246,241,226))
    for i in range(14):
        x=x0+90+int(i*10.6);a,b=max(0,y+6),y+h-6;cc=RAIN[i]
        if b<=a:continue
        if i<n:v[a:b,x:x+8]=cc;v[a:a+3,x:x+8]=tuple(min(255,q+70) for q in cc);v[b-3:b,x:x+8]=tuple(int(q*.6) for q in cc)
        else:v[a:b,x:x+8]=(66,70,82);v[a+2:b-2,x+2:x+6]=(34,38,50)
# ------------------------------------------------ taking the colour away
_G={}
GP=hx('0a0c14 161a24 242a36 343c4a 475060 5c6676 74808e 8f9aa6 abb4bd c6cdd3 dfe3e6 f0f2f3')
def greyof(im):
    l=(im[...,0].astype(np.uint16)*77+im[...,1].astype(np.uint16)*150+im[...,2].astype(np.uint16)*29)>>8;return GP2[l]
_l=np.arange(256)/255.;GP2=np.stack([np.interp(np.clip(_l**.86*.96,0,1),np.linspace(0,1,12)**1.0,GP[:,i]) for i in range(3)],1).astype(np.uint8)
def tone(im,sat,key=None):
    """dithered: every pixel is in colour or it isn't. sat scalar or map 0..1"""
    if key is None:g=greyof(im)
    else:
        if key not in _G:_G[key]=greyof(im)
        g=_G[key]
    k=TL[:im.shape[0],:im.shape[1]]<np.clip(np.asarray(sat)*1.06-.03,0,1);return np.where(k[...,None],im,g)
def mask(d,*n):
    ids=[i for i,a in enumerate(d['names']) if any(a.startswith(q) for q in n)];return np.isin(d['pid'],ids)
def glowadd(im,x,y,r,col,k):
    if k<=0:return im
    f=np.exp(-((X-x)**2+(Y-y)**2)/(2.*r*r))*k;f=np.floor(f*7+TL*.95)/7;return np.clip(im+f[...,None]*np.array(col),0,255).astype(np.uint8)
def motes(im,t,n=16,seed=2,col=(255,232,170)):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(0,W)+9*math.sin(t*.7+i)+t*r.uniform(-8,8))%W;y=(r.uniform(40,440)-t*r.uniform(3,10))%440
        if math.sin(t*2+i*1.7)>-.3:im[int(y),int(x)]=col
# ------------------------------------------------ the match on the television
TWD,THG=128,74
def runner(v,x,y,p,col,sh,fl=1,sc=1.):
    x,y=int(x),int(y);s=math.sin(p*2*math.pi)
    v[y+17:y+19,x-5:x+7]=(28,92,44);cv2.line(v,(x,y+9),(x+int(5*s),y+17),sh,2);cv2.line(v,(x,y+9),(x-int(5*s),y+17),sh,2)
    v[y+1:y+9,x-2:x+4]=col;v[y+1:y+9,x-2:x]=tuple(int(q*.7) for q in col);cv2.line(v,(x+1,y+3),(x+1+int(5*s),y+8),col,1);v[y-4:y+1,x-1:x+3]=(150,96,66);v[y-5:y-3,x-1:x+3]=(30,20,24)
CRM,GLD,BLU_=(220,50,70),(250,206,70),(60,110,220)
def match(t,goal=None):
    v=np.zeros((THG,TWD,3),np.uint8);xx=np.arange(TWD);v[:]=(44,140,62);v[:,((xx+int(t*14))//14)%2==0]=(56,160,72);v[:20]=(40,34,70);r=np.random.default_rng(3)
    cr=r.integers(0,6,(20//3+1,TWD//3+1));jit=(np.sin(t*9+np.arange(TWD//3+1)*1.7)>.2);PC=np.array([(214,60,80),(246,200,80),(230,230,235),(90,120,220),(150,60,90),(60,50,96)])
    for j in range(6):
        row=PC[cr[j]];x3=np.repeat(row,3,0)[:TWD];y=2+j*3;v[y:y+2]=x3;v[y-1:y][:, np.repeat(jit,3)[:TWD]]=x3[np.repeat(jit,3)[:TWD]]
    v[19:23]=(240,236,220);v[20:22,(xx//10)%2==0]=(214,60,80)
    if goal is not None and t<goal+1.25:                    # the ball goes in
        q=t-goal;gx=12;cv2.rectangle(v,(gx,16),(gx+42,50),(246,246,250),2);b=5*math.exp(-max(0,q)*4)*math.sin(max(0,q)*18) if q>0 else 0
        for i in range(gx+4,gx+42,5):cv2.line(v,(i,18),(i+int(b*math.sin((i-gx)/13)),50),(190,206,220),1)
        for j in range(21,50,5):cv2.line(v,(gx+2,j),(gx+40,j+int(b)),(190,206,220),1)
        k=cl((t-goal+.22)/.22);bx,by=lp(100,gx+22,k),lp(56,30,k)+(min(16,60*max(0,q)**1.5) if q>0 else 0);runner(v,104,42,.2+t*2,CRM,(250,250,250));runner(v,70-4*k,40,t*2.2,BLU_,(240,240,250))
        cv2.circle(v,(int(bx),int(by)),4,(20,24,30),-1);cv2.circle(v,(int(bx),int(by)),3,(250,250,250),-1);v[int(by),int(bx)]=(40,40,50)
        if q>.42 and int(t*9)%4:
            v[26:46,8:62]=(24,18,40);txt(v,(35,37),'GOAL',VT(32),(255,220,90),'mm')
        if q>0:
            for i in range(26):a=r.uniform(0,6.28);s=r.uniform(20,80);x,y=int(gx+20+math.cos(a)*s*q),int(24+math.sin(a)*s*q*.6+40*q*q);
            for i in range(30):
                x,y=int(r.uniform(0,TWD)),int((r.uniform(-30,60)+60*q)%THG);v[y:y+2,x:x+2]=RAIN[i%14]
    else:
        cx=64+34*math.sin(t*.9);cv2.line(v,(int(150-(t*14)%220),24),(int(120-(t*14)%220),THG),(226,240,226),1)
        for i,(ox,oy,cc) in enumerate(((-16,14,CRM),(20,8,BLU_),(-44,4,CRM),(46,20,CRM),(6,27,BLU_))):runner(v,cl(cx+ox+5*math.sin(t*1.3+i),6,TWD-8),26+oy,t*2.4+i*.3,cc,(250,250,250) if cc is CRM else (30,40,90))
        cv2.circle(v,(int(cx-4),int(46+3*math.sin(t*7))),3,(20,24,30),-1);cv2.circle(v,(int(cx-4),int(46+3*math.sin(t*7))),2,(255,255,255),-1)
    v[4:14,4:33]=(20,18,36);v[5:13,5:10]=CRM;v[5:13,27:32]=BLU_;return v
def tvon(im,d,t,goal=None,b=1.):
    q=np.float32(d['pts']['tv']);M_=cv2.getPerspectiveTransform(np.float32([[0,0],[TWD,0],[TWD,THG],[0,THG]]),q);s=cv2.warpPerspective(match(t,goal),M_,(W,H),flags=cv2.INTER_NEAREST);k=mask(d,'t_scr');s=np.clip(s.astype(float)*1.1*b,0,255).astype(np.uint8);im[k]=s[k]
    g=((X+Y*.35)%74<5)&k&(TL<.4);im[g]=np.minimum(255,im[g].astype(int)+50);return im
def rlight(im,d,t,k):
    """light of the screen on whatever faces it"""
    x,y=d['pts']['tv'][0];f=.75+.25*math.sin(t*11)*math.sin(t*4.3);return glowadd(im,x-6,y+26,64,(26,40,52),k*f)
# ------------------------------------------------ helpers
def scene(d,t,sat,tv=True,goal=None,objs=None,light=None,tvsat=None):
    im=d['im'].copy()
    if tv:tvon(im,d,t,goal);im=rlight(im,d,t,.9)
    s=np.full((H,W),float(sat)) if np.isscalar(sat) else sat.copy()
    for n,k in (objs or {}).items():s[mask(d,*n)]=k
    im=tone(im,s)
    if light:im=light(im)
    motes(im,t,14,2,(255,232,170) if np.mean(s)>.4 else (190,198,210));return im
def dayc(v,t,n,x=196,y=70):
    f=(t*1.0);w,h=60,58;v[y+3:y+h+3,x+3:x+w+3]=(8,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+15,x:x+w]=(214,60,72);txt(v,(x+w//2,y+7),'DAY',SK,(255,240,230),'mm');txt(v,(x+w//2,y+37),str(n),VT(48),(30,24,40),'mm')
    for i in(12,w-15):v[y-5:y+4,x+i:x+i+3]=(90,96,110)
def day(t):
    K=[c['imag']+.6,c['turns'],c['turns']+.55,c['turns']+1.1,c['turns']+1.6,c['food']+.0,c['food']+.7,c['wakes'],c['wakes']+.5,c['reads'],c['reads']+.6,c['gone'],c['fault'],c['fault']+.8];return 1+sum(t>=k for k in K[1:])
def knob(v,t,t0,t1,x,y,k):
    u=ss(t,t0,t0+.18)*(1-ss(t,t1-.12,t1))
    if u<=0:return
    y=int(y+(1-u)*260);a0=-2.36
    v_=Image.fromarray(v);d=ImageDraw.Draw(v_);d.rounded_rectangle((x-55,y-53,x+57,y+58),12,fill=(8,8,14));d.rounded_rectangle((x-57,y-57,x+55,y+53),12,fill=(18,16,24));d.rounded_rectangle((x-55,y-55,x+53,y+51),11,fill=(238,231,212));v[:]=np.array(v_)
    for i in range(14):
        a=a0+i/13*4.72;cc=RAIN[i] if i<=k*13+.5 else (150,150,156);q=(int(round(x-1+math.sin(a)*46)),int(round(y-2-math.cos(a)*46)));cv2.circle(v,q,4,(18,16,24),-1);cv2.circle(v,q,3,cc,-1)
    yy,xx=np.mgrid[0:VH,0:VW];r=np.hypot(xx-x+1,yy-y+2);kk=r<35;v[kk]=(18,16,24);g=ramp(np.clip(.62-((xx-x)+(yy-y))/110.+.10*np.sin(np.arctan2(yy-y+2,xx-x+1)*26)*(r>27),0,.99)[:H,:W],hx('0c1020 1c2236 303a54 4a5876 6a7a98 8e9eb8 b8c6d8 e4ecf4'),.8);kk=r<33;v[kk]=g[kk];kk=(r<25)&(r>23);v[kk]=(28,34,54)
    a=a0+k*4.72;cv2.line(v,(int(x-1+math.sin(a)*10),int(y-2-math.cos(a)*10)),(int(x-1+math.sin(a)*29),int(y-2-math.cos(a)*29)),(18,16,24),7);cv2.line(v,(int(x-1+math.sin(a)*10),int(y-2-math.cos(a)*10)),(int(x-1+math.sin(a)*29),int(y-2-math.cos(a)*29)),(255,120,90),3)
def P3(d,q):v=d['view'];a=(np.array(q,float)-v['c'])@v['R'].T;return float(np.ravel(a[0]*v['s']+v['w']/2)[0]),float(np.ravel(v['h']/2-a[1]*v['s'])[0])
def steam(im,x,y,t,k):
    for i in range(34):
        q=(t*.38+i/34)%1;a=i*2.4;px=int(x+14*math.sin(a)+(6+10*q)*math.sin(q*7+a+t*.7));py=int(y-q*92)
        if q<.92 and (i*7%10)/10<k:im[py-1:py+2,px-1:px+2]=np.minimum(255,im[py-1:py+2,px-1:px+2].astype(int)+int(70*(1-q))).astype(np.uint8)
# ------------------------------------------------ beach
def _beach():
    im=np.zeros((H,W,3),np.uint8);hz=212;f=Y/hz;sk=ramp(np.clip(.98-f*.72+.05*noise(H,W,40,3),0,.99),hx('ffe9b8 ffd9a0 b8e8f0 7fd4ee 4fbce6 2c9cdc 1e80cc'),.9);im[:hz]=sk[:hz]
    r=np.hypot(X-226,Y-92);im[(r<30)&(TL<.5)]=(255,244,190);im[r<22]=(255,236,130);im[r<17]=(255,250,206)
    k=np.zeros((H,W),bool)
    for x,y,r in((96,84,15),(116,74,20),(138,82,16),(156,88,10),(210,150,11),(226,143,15),(244,150,11),(262,154,7)):k|=(((X-x)/1.25)**2+(Y-y)**2<r*r)&(Y<(96 if y<100 else 158))
    if 1:pass
    k=k;im[k]=(250,252,255);k2=k&(np.roll(k,-5,0)==0);im[k2]=(200,222,240)
    s=np.clip((Y-hz)/72,0,1);se=ramp(np.clip(.92-s*.62+.06*np.sin(X*.09+Y*.6)+.05*noise(H,W,12,6),0,.99),hx('8ef0e0 4cd8d0 22b8c4 1494b4 0e74a0 0c5a8c'),.8);k=(Y>=hz)&(Y<286);im[k]=se[k]
    sd=ramp(np.clip(.60+.14*noise(H,W,30,7)+.10*noise(H,W,5,8)-.0010*(Y-286)+.03*np.sin(Y*.35+4*np.sin(X*.02)),0,.99),hx('8a5a30 b07c44 cf9e5c e6bd78 f4d596 fdeab8 fff6d8'),.9);k=Y>=286+5*np.sin(X*.045);im[k]=sd[k]
    return im
BCH=_beach()
def umbrella(im,x,y):
    cv2.line(im,(x,y),(x+16,y+150),(60,34,24),5);cv2.line(im,(x,y),(x+16,y+150),(222,190,140),3);a=np.arctan2(Y-y-8,X-x);r=np.hypot((X-x)/62.,(Y-y-8)/40.);k=(r<1)&(Y<y+8+4*np.abs(np.sin(X*.21)));cc=np.array([(236,70,80),(252,240,220)])[((a+np.pi)/(np.pi/7)).astype(int)%2];im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=(40,16,24);sh=(1.05-.4*r)[...,None];im[k]=np.clip(cc*sh,0,255).astype(np.uint8)[k]
umbrella(BCH,46,176)
def beach(t,R):
    im=BCH.copy()
    for i in range(46):
        r=np.random.default_rng(i);x=int((r.uniform(0,W)+12*math.sin(t*.9+i))%W);y=int(216+r.uniform(0,66));w=int(4+10*(y-212)/70)
        if math.sin(t*2.4+i*1.9)>0:im[y:y+1+(y>250),x:min(W,x+w)]=(226,252,250)
    e=286+5*np.sin(X*.045)+7*math.sin(t*1.3);k=(np.abs(Y-e)<3);im[k]=(250,254,252);k=(Y<e)&(Y>e-8)&(TL<.5);im[k]=(150,232,226)
    for i in range(3):
        x=int((40+i*90+t*(12+3*i))%(W+30)-15);y=70+i*22;s=int(3*math.sin(t*6+i));cv2.polylines(im,[np.int32([(x-7,y+s),(x,y),(x+7,y+s)])],False,(40,50,70),2)
    d=BEACH[int(t*2.4)%4];oy=34;m=np.roll(d['m'],oy,0);a=np.roll(d['im'],oy,0);kk=((X-140)/92.)**2+((Y-440)/16.)**2<1;im[kk&(TL<.55)]=(im[kk&(TL<.55)]*.55).astype(np.uint8);im[m]=a[m]
    if R>0:q=np.hypot((X-122)*1.02,(Y-335)*.62);q=np.where(m,0,q);im=tone(im,np.clip((q-R*1.25)/40.+.5,0,1))
    return im
# ------------------------------------------------ brain
BGB=bgd('0a0818 14102c 201a44 2e265e 40387c',7,(150,170,120))
def brainscene(t):
    im=BGB.copy();bal=ss(t,c['out']-.1,c['out']+.3);x0,y0=150,192;a,m=BR['im'],BR['m'];ys,xs=np.nonzero(m);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;sc=250/(xs.max()-xs.min());P=[(63,346,'MOOD',(255,186,70),c['mood'],2.1,.0),(150,346,'INTEREST',(60,214,190),c['inter'],3.3,1.3),(237,346,'SLEEP',(160,130,255),c['slp'],1.5,2.6)]
    L=[]
    for x,y,n,cc,tt,f,ph in P:
        w=math.sin(t*2*math.pi*f+ph)+.5*math.sin(t*2*math.pi*f*1.7+ph*2);k=(.35+.35*w if t>c['out'] else .55+.28*w)*ss(t,tt-.35,tt);L.append(max(0,min(1,k)))
    b=np.zeros((H,W,3),np.uint8);mm=put(b,a,m,x0-(cx-m.shape[1]/2)*sc,y0-(cy-m.shape[0]/2)*sc,sc);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0
    for (x,y,n,cc,tt,f,ph),k in zip(P,L):                         # wires first
        q=bez([(x,y-20),(lp(x,x0,.18),y-50),(lp(x,x0,.38),y0+100),(lp(x,x0,.55),y0+62)],30);qi=[np.round(q).astype(np.int32)];cv2.polylines(im,qi,False,tuple(int(z*(.18+.30*k)) for z in cc),1)
        for j in range(3):
            i=int(((t*(.5+.25*f)+j/3)%1)*29);px,py=q[29-i];cv2.circle(im,(int(px),int(py)),3,tuple(int(z*(.4+.6*k)) for z in cc),-1)
    im[o]=(10,6,16);b2=tone(b,.42+.5*sum(L)/3);im[mm]=b2[mm]
    for (x,y,n,cc,tt,f,ph),k in zip(P,L):
        z=im.copy();z=glowadd(z,lp(x,x0,.35),y0-10+18*math.sin(ph*2),44,np.array(cc)*.62,k);im[mm]=z[mm]
        im=glowadd(im,x,y,30,np.array(cc)*.7,k);sw=0
        w_,h_=33,20;im[y-h_-3:y+h_+4,x-w_-3:x+w_+4]=(10,6,18);im[y-h_-1:y+h_+2,x-w_-1:x+w_+2]=(206,210,226);u=np.clip((.16+.62*k)+.22*(1-np.hypot((X-x+10)/30.,(Y-y+8)/20.)),0,.99);pal=np.array([np.array(cc)*q for q in(.12,.24,.40,.60,.82,1.)]+[np.minimum(255,np.array(cc)*.5+128)]);g=ramp(u,np.clip(pal,0,255).astype(np.uint8),.9);im[y-h_+1:y+h_,x-w_+1:x+w_]=g[y-h_+1:y+h_,x-w_+1:x+w_]
        q=[(int(x-w_+4+a),int(y-9*(.25+.75*k)*math.sin(a*.22*(.6+.25*f)-t*f*5+ph))) for a in range(2*w_-7)];cv2.polylines(im,[np.int32(q)],False,(18,12,30),4);cv2.polylines(im,[np.int32(q)],False,(255,252,240),2)
    motes(im,t,20,8,(150,140,220));return im,P
# ------------------------------------------------ small pictures for tiles
def ico(v,k,x,y,on=1):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(24,18,34);G=lambda a:a if on else (120,124,134)
    if k=='ball':
        d.ellipse((x-12,y-12,x+12,y+12),fill=ol);d.ellipse((x-10,y-10,x+10,y+10),fill=G((250,250,250)));d.polygon([(x,y-5),(x+5,y-1),(x+3,y+5),(x-3,y+5),(x-5,y-1)],fill=ol)
        for a in range(5):q=a*1.2566-1.5708;d.line((x+5*math.cos(q),y+5*math.sin(q),x+10*math.cos(q),y+10*math.sin(q)),fill=ol,width=2)
    if k=='moon':d.ellipse((x-12,y-12,x+12,y+12),fill=ol);d.ellipse((x-10,y-10,x+10,y+10),fill=G((255,214,90)));d.ellipse((x-3,y-12,x+15,y+6),fill=ol if on==2 else (246,241,226))
    if k=='heart':
        for e,cc in((2,ol),(0,G((232,66,86)))):d.ellipse((x-12-e,y-11-e,x+1+e,y+2+e),fill=cc);d.ellipse((x-1-e,y-11-e,x+12+e,y+2+e),fill=cc);d.polygon([(x-12-e,y-2),(x+12+e,y-2),(x,y+12+e)],fill=cc)
        d.rectangle((x-8,y-7,x-5,y-4),fill=(255,220,220))
    v[:]=np.array(I)
def tiles(v,t,ends):
    for i,(n,k,t0,cc) in enumerate((('ENJOY','ball',c['ask'],GOLD),('SLEEP','moon',c['sleeps'],VIO),('SAFE','heart',c['kindly'],RED))):
        u=ss(t,t0+.05,t0+.22)
        if u<=0:continue
        x=14+i*82;w,h=78,64;y=int(lp(-80,68,u));act=t<(ends[i])
        if y<0:continue
        v[y+3:y+h+3,x+3:x+w+3]=(8,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+4,x:x+w]=cc if act else (150,150,156);ico(v,k,x+w//2,y+20);txt(v,(x+w//2,y+48),n,VT(32),(22,18,30),'mm')
def wash(v,k,col=(12,14,26)):return np.clip(v*(1-k)+np.array(col)*k,0,255).astype(np.uint8)
def panel(v,t):
    a=c['five'];x,y,w,h=14,24,242,326;u=ss(t,a,a+.18);hh=int(h*u);y1=y+hh
    if hh<6:return
    v[y+4:y1+4,x+4:x+w+4]=(6,6,10);v[y-2:y1+2,x-2:x+w+2]=(18,16,24);v[y:y1,x:x+w]=CREAM[y:y1,x:x+w]
    if u<1:return
    R=('NO INTEREST','TIRED','WAKES AT 4','CAN\'T FOCUS','FEELS GUILTY')
    for i,n in enumerate(R):
        t0=a+.16+i*.17;yy=y+8+i*31
        if t<t0:continue
        k=ss(t,t0,t0+.10);cc=RAIN[(0,2,8,6,10)[i]];v[yy+3:yy+25,x+10:x+32]=(18,16,24);v[yy+5:yy+23,x+12:x+30]=cc;p=[(x+15,yy+14),(x+20,yy+19),(x+28,yy+8)];cv2.polylines(v,[np.int32(p)],False,(255,255,255),3) if k>.6 else None;txt(v,(x+42,yy-1),n,VT(32),(22,18,30))
    v[y+168:y+170,x+10:x+w-10]=(150,140,130);txt(v,(x+12,y+171),'EVERY DAY, 2 WEEKS' if 0 else '2 WEEKS',VT(32),(22,18,30))
    n=int(14*cl((t-c['two']-.02)/.62)+.001)
    for i in range(14):
        xx=x+12+(i%7)*32;yy=y+206+(i//7)*28;v[yy:yy+24,xx:xx+27]=(18,16,24);v[yy+2:yy+22,xx+2:xx+25]=(224,214,196)
        if i<n:v[yy+2:yy+22,xx+2:xx+25]=(104,112,130);v[yy+2:yy+5,xx+2:xx+25]=(140,148,164);cv2.line(v,(xx+7,yy+7),(xx+19,yy+17),(236,238,244),2);cv2.line(v,(xx+19,yy+7),(xx+7,yy+17),(236,238,244),2)
    if t>c['way']:
        k=ss(t,c['way'],c['way']+.45);yy=y+270;v[yy:yy+40,x+12:x+w-14]=(18,16,24);v[yy+2:yy+38,x+14:x+w-16]=(224,214,196);ww=int((w-30)*k);v[yy+2:yy+38,x+14:x+14+ww]=(196,58,72);v[yy+2:yy+6,x+14:x+14+ww]=(236,110,116);txt(v,(x+w//2,yy+20),'LIFE ON HOLD',VT(32),(255,244,236) if k>.6 else (90,80,90),'mm')
# ------------------------------------------------ blood tube and thyroid
BGL=bgd('08141c 0e2230 163448 204a62 2e6480',12,(130,240,130))
def tubeim(t,t0):
    im=BGL.copy();motes(im,t,22,4,(150,210,220));d=TUBE;m=d['m'];a=d['im'].copy();yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];lv=lp(400,150,ss(t,t0+.05,t0+.62))+2*np.sin(xx*.16+t*9);g=(a@np.array([.3,.59,.11]))/255.;in_=m&(yy>95)&(yy<398)&(np.abs(xx-65)<40)&(yy>lv);bl=ramp(np.clip(g*.95-.12,0,.99),hx('2a0208 52060e 860c18 b81a24 dc3a38 f27a68 ffc0b0'),.8);a[in_]=bl[in_];k=in_&(yy<lv+4);a[k]=(255,140,120)
    k=m&(yy>215)&(yy<300)&(np.abs(xx-65)<43);w=np.clip(1.02-.35*np.abs(xx-52)/43,0,1)[...,None];a[k]=(np.array([246,241,226])*w).astype(np.uint8)[k]
    for j,l in enumerate((226,236,246,256)):q=k&(np.abs(yy-l)<2)&(xx>36)&(xx<(92 if j%2 else 78));a[q]=(60,70,96)
    q=k&(yy>268)&(yy<290)&(xx>34)&(xx<96)&(((xx*7)%11)<5);a[q]=(24,24,36)
    o=np.zeros((H,W,3),np.uint8);put(im,a//5,m,166,276,.92,8);put(im,a,m,152,262,.92,8)
    for i in range(4):
        q=(t-t0-.05-i*.13)/.25
        if 0<q<1 and t<t0+.75:cv2.circle(im,(150+i%2*3,int(lp(118,300,q*q))),4,(40,4,10),-1);cv2.circle(im,(150+i%2*3,int(lp(118,300,q*q))),3,(214,36,44),-1)
    return im
def thyim(t,t0):
    im=BGL.copy();motes(im,t,22,5,(150,210,220));b,T=NB_,NT_;im[b[1]]=(b[0][b[1]]*.62).astype(np.uint8);k=T[1]&(T[2]>np.where(b[1],b[2],-9)-.05);u=ss(t,t0,t0+.25);o=cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0
    if int(t*5)%2 or u<1:im[o&~k]=(255,214,110)
    im[k]=np.clip(T[0][k]*(1.05+.12*math.sin(t*9)),0,255).astype(np.uint8);return im
def bubble(v,x,y,w,h,cols,t,tail,n):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);d.rounded_rectangle((x+3,y+4,x+w+3,y+h+4),12,fill=(20,14,20));d.rounded_rectangle((x-2,y-2,x+w+2,y+h+2),13,fill=(18,16,24));d.polygon([(x+tail-9,y+h),(x+tail+9,y+h),(x+tail+(-6 if tail<w/2 else 6),y+h+17)],fill=(18,16,24));d.rounded_rectangle((x,y,x+w,y+h),11,fill=(246,241,226));d.polygon([(x+tail-6,y+h-1),(x+tail+6,y+h-1),(x+tail+(-5 if tail<w/2 else 5),y+h+12)],fill=(246,241,226))
    r=np.random.default_rng(n);xx,yy=x+10,y+10
    for i in range(9):
        ww=int(r.uniform(14,34))
        if xx+ww>x+w-8:xx=x+10;yy+=14
        if yy>y+h-12:break
        if i<=(t*9):d.rectangle((xx,yy,xx+ww,yy+7),fill=cols[i%len(cols)])
        xx+=ww+6
    v[:]=np.array(I)
# ------------------------------------------------ book
_bk=BOOK[0]
def bookim(t):
    d=_bk;im=d['im'].copy();P=lambda x,z:P3(d,(.42+x,-.915+.40+.028,.50+z));r=np.random.default_rng(6);g=c['gone'];S=[]
    for s in(-1,1):
        for li in range(9):
            z=-.082+li*.0195;x=.018
            while x<.128:
                w=r.uniform(.010,.026);w=min(w,.134-x)
                if not(li==8 and x>.07):S.append((s,x if s>0 else -.150+x,w,z,r.uniform()))
                x+=w+.007
    read=cl((t-c['reads']-.05)/.8)*len(S)
    for i,(s,x,w,z,q) in enumerate(S):
        x0,y0=P(x,z);x1,_=P(x+w,z);k=max(0,t-g-.02-q*.38);y0-=.0
        if k>0:y0-=60*k+150*k*k;x0+=22*k*math.sin(q*40+k*6);x1=x0+(P(x+w,z)[0]-P(x,z)[0])*max(0,1-k*1.2)
        if y0<20 or x1-x0<2:continue
        cc=(40,34,60) if k<=0 else (110,112,130);yy,xx=int(y0),int(x0)
        if s<0 and i<read and k<=0 and i>read-3:im[yy-3:yy+7,xx-1:int(x1)+1]=(255,226,120)
        im[yy:yy+4,xx:int(x1)]=cc
        if k>0:im[yy:yy+1,xx:int(x1)]=(170,172,190)
    return im
LMP=lambda d:d['pts']['lamp']
def lampon(im,d,k,big=1.):
    if k<=0:return im
    x,y=LMP(d);s=mask(d,'l_shade');im=im.copy();q=s&(TL<k);im[q]=np.clip(im[q]*.35+np.array([255,226,140])*.72,0,255).astype(np.uint8);return glowadd(im,x,y+10,96*big,(74,46,8),k)
LB2=lambda v,t,a,b,s1,s2='',acc=RED,y=366,ptr=None:LB(v,t,a,b,s1,s2,ptr,acc,y)
# ------------------------------------------------ the film
def frame(t):
    t=float(t)
    if t<c['used']:                                   # 1 the goal goes in and he doesn't look up
        d=SL[int(t*2.6)%6];q=cl((t-.20)/.95)**.8;r=np.hypot((X-85)/1.0,(Y-330)/1.35)-0*X;s=np.clip((235*(1-q)+44-r)/70.+.5,0,1) if q>0 else 1.;s=np.maximum(s,.0) if q>0 else np.ones((H,W));ts=mask(d,'t_scr');s=np.where(ts,1-.55*ss(t,1.3,2.6),s)
        im=scene(d,t,s,True,.18);v,p=view(im,*keys(t,[(0,(152,268,1.12)),(.45,(150,268,1.14)),(1.3,(128,280,1.2)),(c['why'],(124,284,1.24)),(c['used'],(88,282,1.62))]))
        LB2(v,t,.03,c['why']-.04,"HE SAYS HE'S","JUST TIRED",GOLD);LB2(v,t,c['why'],c['used']-.05,'WHY DID HE STOP','WATCHING?')
    elif t<c['now']:                                  # 2 how it used to be
        a=c['used'];d=CHEER[int((t-a)*11)%6];im=scene(d,t,1.,True,a+.10);im=lampon(im,d,1.)
        r=np.random.default_rng(3)
        for i in range(34):
            x=int(r.uniform(0,W)+6*math.sin(t*5+i));y=int((r.uniform(-120,420)+(t-a)*120));
            if 0<y<H-4 and 0<=x<W-4:im[y:y+3,x:x+3]=RAIN[i%14]
        v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(128,280,1.14)),(c['now'],(122,284,1.2))]),(1.2*math.sin(t*31),1.5*math.sin(t*37),0))]);LB2(v,t,a+.03,c['now']-.05,'HE USED TO','SHOUT AT IT',GRN)
    elif t<c['hol']:                                  # 3 the wall
        a=c['now'];i=int((t-a)*5)%6;d=BUST[i];im=d['im'].copy();im=tone(im,.0);f=.6+.4*math.sin(t*13)*math.sin(t*5.1);k=mask(d,'h_')&(TL<.62*np.clip((X-128)/90,0,1)*f);im[k]=np.clip(im[k]*np.array([.80,1.02,1.26])+np.array([4,14,34]),0,255).astype(np.uint8);motes(im,t,14,3,(190,198,210));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['hol'],(150,246,1.30))]));LB2(v,t,a+.03,c['hol']-.05,'NOW HE LOOKS','AT THE WALL')
    elif t<c['same']:                                 # 4 a postcard: the beach, and he is still grey
        a=c['hol'];d=NOT[int(t*2.6)%4];im=scene(d,t,.0);v0,p=view(im,124,284,1.16);v0=wash(v0,.35);b,_=view(beach(t,58),*keys(t,[(a+.3,(150,268,1.12)),(c['same'],(146,300,1.22))]));k=ss(t,a+.42,a+.78);u=ss(t,a-.02,a+.22);w=int(lp(176,VW,k));h=int(w*VH/VW);bo=int(lp(9,0,k));ro=lp(lp(-26,-5,u),0,k);cxx,cyy=135,lp(-190,lp(196,240,k),u)
        crd=np.zeros((h+2*bo,w+2*bo,3),np.uint8);crd[:]=(246,241,226);crd[bo:bo+h,bo:bo+w]=cv2.resize(b,(w,h),interpolation=0)
        M_=cv2.getRotationMatrix2D((crd.shape[1]/2,crd.shape[0]/2),ro,1);M_[0,2]+=cxx-crd.shape[1]/2;M_[1,2]+=cyy-crd.shape[0]/2;o=cv2.warpAffine(crd,M_,(VW,VH),flags=0);m=cv2.warpAffine(np.ones(crd.shape[:2],np.uint8),M_,(VW,VH),flags=0)>0;v=v0;sh=np.roll(np.roll(m,6,0),5,1);v[sh]=(v[sh]*.4).astype(np.uint8);v[cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0]=(18,16,24);v[m]=o[m];LB2(v,t,a+.10,c['same']-.05,'THEY TOOK','A HOLIDAY',CY)
    elif t<c['imag']:                                 # 5 back, the same
        a=c['same'];d=NOT[int(t*2.6)%4];im=d['im'].copy();tvon(im,d,t);im=tone(im,0.);cs=CASE[0];dx=int(lp(150,0,ss(t,a,a+.32)));m=np.roll(cs['m'],dx,1);m[:,:dx]=0;q=np.roll(cs['im'],dx,1);q=tone(q,1-ss(t,a+.38,a+.95));im[m]=q[m];motes(im,t,14,2,(190,198,210));v,p=view(im,*keys(t,[(a,(130,300,1.14)),(c['imag'],(118,300,1.22))]));LB2(v,t,a+.03,c['imag']-.05,'HE CAME BACK','THE SAME')
    elif t<c['food']:                                 # 6 imagine a room
        a,k=c['imag'],c['turns'];d=EMPTY[0];L_=lev(t)/14;O=[(('p_radio','p_knob'),k+.45),(('p_scarf',),k+.80),(('w_cur',),k+1.10),(('p_leaf','p_pot'),k+1.35),(('w_rug',),k+1.6)];ob={n:1-ss(t,q,q+.22) for n,q in O};im=scene(d,t,1-.30*ss(t,k,c['food']),True,None,ob);im=lampon(im,d,1-.75*ss(t,k,c['food']));v,p=view(im,*keys(t,[(a,(150,262,1.55)),(a+.55,(150,262,1.12)),(k,(156,250,1.14)),(c['food'],(166,236,1.26))]))
        st=(np.floor((t-k)/.28)+ss((t-k)/.28%1,0,.35))*.28;knob(v,t,k-.18,c['food'],78,300,1-.42*cl(st/1.9));dayc(v,t,day(t),196,70) if t>a+.6 else None
        LB2(v,t,a+.03,k-.22,'IMAGINE A ROOM','',GOLD);LB2(v,t,k-.10,c['food']-.05,'THE COLOUR FADES','A BIT EVERY DAY',GOLD);bar(v,t,a+.25)
    elif t<c['wakes']:                                # 7 food
        a=c['food'];d=PLATE[0];w=ss(t,a+.22,a+.92);s=np.clip((X-Y*.25-lp(-190,330,w))/40+.5,0,1);im=d['im'].copy();steam(im,*P3(d,(.36,-.43,.50)),t,1-w);im=tone(im,np.maximum(s,.0));v,p=view(im,*keys(t,[(a,(130,256,1.25)),(c['wakes'],(116,254,1.48))]));dayc(v,t,day(t),196,70);LB2(v,t,a+.03,c['wakes']-.05,'FOOD LOSES','ITS TASTE',GOLD);bar(v,t)
    elif t<c['reads']:                                # 8 four in the morning
        a=c['wakes'];d=BED_[int((t-a)*5)%6];im=np.clip(d['im'].astype(float)*np.array([.50,.62,1.04]),0,235).astype(np.uint8);im=tone(im,.45);q=np.float32(d['pts']['clk']);tx=np.zeros((40,110,3),np.uint8);tx[:]=(10,8,16);bl=int(t*3)%2;txt(tx,(53,21),'4:00' if bl else '4 00',VT(48),(255,96,70),'mm');M_=cv2.getPerspectiveTransform(np.float32([[0,0],[110,0],[110,40],[0,40]]),q);o=cv2.warpPerspective(tx,M_,(W,H),flags=0);k=mask(d,'n_scr');im[k]=o[k];x,y=q.mean(0);im=glowadd(im,x,y-10,54,(70,16,8),.8+.2*bl);motes(im,t,10,5,(110,130,190))
        v,p=view(im,*keys(t,[(a,(110,300,1.36)),(c['reads'],(130,292,1.16))]));dayc(v,t,day(t),196,70);LB2(v,t,a+.03,c['reads']-.05,'AWAKE AT 4','',VIO,76);bar(v,t)
    elif t<c['fault']:                                # 9 the page
        im=tone(bookim(t),.42 if t<c['gone'] else .42*(1-ss(t,c['gone'],c['gone']+.4)));v,p=view(im,*keys(t,[(c['reads'],(120,258,1.45)),(c['gone'],(150,256,1.14)),(c['fault'],(150,250,1.18))]));dayc(v,t,day(t),196,70);LB2(v,t,c['reads']+.03,c['gone']-.04,'HE READS','A PAGE',CY);LB2(v,t,c['gone'],c['fault']-.05,"AND IT'S GONE",'',CY);bar(v,t)
    elif t<c['brain']:                                # 10 my fault; 11 not laziness
        a,z=c['fault'],c['lazy'];d=BUST[6+int((t-a)*4)%4] if t<z else BUST[int(t*5)%3];im=tone(d['im'],.10);motes(im,t,14,3,(190,198,210));v,p=view(im,*keys(t,[(a,(150,236,1.14)),(z,(150,226,1.30)),(c['brain'],(150,226,1.34))]))
        if t<z:
            for i,(x,y,r) in enumerate(((20,84,-7),(164,96,6),(8,262,5),(150,292,-6))):
                q=t-(a+.12+i*.27)
                if q<0:continue
                k=ss(q,0,.12);cd=np.zeros((40,122,3),np.uint8);cd[:]=(18,16,24);cd[2:-2,2:-2]=(226,220,206);txt(cd,(61,19),'MY FAULT',VT(32),(60,50,66),'mm');M_=cv2.getRotationMatrix2D((61,20),r,1+.35*(1-k));M_[0,2]+=x-4;M_[1,2]+=y;o=cv2.warpAffine(cd,M_,(VW,VH),flags=0);m=cv2.warpAffine(np.ones((40,122),np.uint8),M_,(VW,VH),flags=0)>0;s=np.roll(np.roll(m,4,0),4,1);v[s]=(v[s]*.5).astype(np.uint8);v[m]=o[m]
            LB2(v,t,a+.03,z-.05,'EVERYTHING FEELS','LIKE HIS FAULT')
        else:x_=card(v,t-z,"HE'S JUST",'LAZY',300);cross(v,t-c['nolazy']-.05,*x_)
        bar(v,t)
    elif t<c['week']:                                 # 12 inside
        a=c['brain'];im,P=brainscene(t);v,p=view(im,*keys(t,[(a,(150,190,1.9)),(a+.4,(150,236,1.12)),(c['week'],(150,238,1.10))]))
        for x,y,n,cc,tt,f,ph in P:
            if t>tt-.1:
                X0,Y0=p(x,y+38);X0=dict(MOOD=46,INTEREST=135,SLEEP=230)[n];txt(v,(X0,Y0),n,VT(32),cc,'mm',(10,6,18))
        LB2(v,t,a+.35,c['out']-.04,'3 BRAIN SYSTEMS' if 0 else 'BRAIN SYSTEMS','',CY,40);LB2(v,t,c['out'],c['week']-.05,'OUT OF BALANCE','',RED,40)
    elif t<c['ask']:                                  # 13 a week on a beach
        a=c['week'];im=beach(t,46+10*math.sin(t*2));v,p=view(im,*keys(t,[(a,(150,284,1.14)),(c['ask'],(144,312,1.26))]));x_=card(v,t-a-.05,'HE NEEDS','A HOLIDAY',84);cross(v,t-c['reset'],*x_);LB2(v,t,a+.05,c['reset']-.04,'A WEEK','ON A BEACH',CY);LB2(v,t,c['reset'],c['ask']-.05,"DOESN'T","RESET IT");bar(v,t)
    elif t<c['yes']:                                  # 14 a chair is pulled up, three questions
        a,s,k,q=c['ask'],c['sleeps'],c['kindly'],c['if_']
        if t<a+.36:
            d=NOT[0];im=tone(d['im'],.04);ch=CHAIR[0];dx=int(lp(120,0,ss(t,a,a+.32)));m=np.roll(ch['m'],dx,1);m[:,:dx]=0;o=np.roll(ch['im'],dx,1);im[m]=o[m];z=(120,290,1.14)
        elif t<s:
            u=(t-a-.36)/.62;i=int(u*8);d=JOIN[i] if i<8 else BOTH[int(t*3)%4];f=mask(d,'f_','k_ch');im=tone(d['im'],np.where(f,1.,.04));z=keys(t,[(a+.36,(120,290,1.14)),(s,(116,290,1.22))])
        else:
            d=TALK[int(t*(7 if t<s+.75 or q<t<c['yes']-.35 else 3))%8];f=mask(d,'f_','k_ch');fx,fy=d['pts']['fchest'];r=np.hypot(X-fx,Y-fy);im=tone(d['im'],np.where(f,1.,np.clip(lp(.05,.24,ss(t,s,c['yes']))+.42*np.clip(1-r/lp(120,190,ss(t,s,c['yes'])),0,1),0,1)));z=keys(t,[(s,(134,276,1.12)),(k,(134,270,1.14)),(c['yes'],(134,262,1.2))])
        motes(im,t,14,2,(220,214,200));v,p=view(im,*z);tiles(v,t,(s,k,99));LB2(v,t,a+.05,s-.04,'WHAT DO YOU','STILL ENJOY?',GOLD);LB2(v,t,s,k-.04,'HOW DO','YOU SLEEP?',VIO);LB2(v,t,k,q-.04,'THEN KINDLY, ASK','',RED);LB2(v,t,q,c['yes']-.05,'ANY THOUGHTS OF','ENDING HIS LIFE?',RED);bar(v,t)
    elif t<c['help']:                                 # 15 stay
        a,s=c['yes'],c['stay'];i=0 if t<s else int((t-s)/.45*6);d=STAY[i] if i<6 else STAY[6+int(t*3)%4];f=mask(d,'f_','k_ch');x,y=d['pts']['hshL'];r=np.hypot(X-x,Y-y);im=tone(d['im'],np.where(f,1.,np.clip(.30+(.5*np.clip(1.4-r/110,0,1)+.12)*ss(t,s+.25,s+.7),0,1)));im=glowadd(im,x,y,70,(40,24,6),ss(t,s+.2,s+.6));motes(im,t,14,2,(240,220,180));v,p=view(im,*keys(t,[(a,(134,262,1.2)),(s,(134,262,1.2)),(c['help'],(136,266,1.32))]));LB2(v,t,a+.03,s-.04,'IF HE SAYS YES','',GOLD);LB2(v,t,s,c['help']-.04,'STAY WITH HIM','',GRN);bar(v,t)
    elif t<c['five']:                                 # 16 the doctor's door opens
        a=c['help'];u=ss(t,a+.06,a+.62);i=int(u*8.99);d=DOOR[min(8,i)];im=d['im'].copy();fr=mask(d,'d_wall','d_frm','w_floor','d_mat');im=tone(im,np.where(fr,.25+.45*u,1.));k=mask(d,'d_sgn');im[k]=np.clip(im[k]*1.1+20,0,255).astype(np.uint8);x,y=P3(d,(0,-.915+2.26,.09));im=glowadd(im,150,300,90,(50,34,6),u);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['five'],(150,238,1.18))]));X0,Y0=p(x,y);txt(v,(X0,Y0),'DOCTOR',VT(32),(28,60,110),'mm');LB2(v,t,a+.02,c['five']-.05,'GET HIM HELP','TODAY',GRN);bar(v,t) if t<a+0 else None
    elif t<c['check']:                                # 17 the rule
        a=c['five'];d=SL[int(t*2.6)%6];im=tone(d['im'],.05);v,p=view(im,*keys(t,[(a,(90,276,1.5)),(c['dep'],(88,270,1.6)),(c['check'],(82,262,1.75))]));v=wash(v,.45*(1-.7*ss(t,c['dep'],c['dep']+.2)))
        if t<c['dep']+.02:panel(v,t);LB2(v,t,c['way'],c['dep']-.04,'GETTING IN THE','WAY OF HIS LIFE');LB2(v,t,a+.05,c['two']-.04,'FIVE SIGNS','LIKE THESE');LB2(v,t,c['two'],c['way']-.04,'FOR','TWO WEEKS')
        else:LB2(v,t,c['dep']+.02,c['check']-.05,"THAT'S",'DEPRESSION')
    elif t<c['treat']:                                # 18 blood, thyroid
        a,h=c['check'],c['thy']
        if t<h:v,p=view(tubeim(t,a),*keys(t,[(a,(150,262,1.12)),(h,(150,268,1.22))]));LB2(v,t,a+.03,h-.03,'CHECK HIS BLOOD','')
        else:v,p=view(thyim(t,h),*keys(t,[(h,(150,270,1.55)),(h+.3,(150,270,1.34)),(c['treat'],(150,272,1.40))]));LB2(v,t,h,c['treat']-.05,'AND HIS THYROID','',GOLD)
    elif t<c['some']:                                 # 19 talking therapy
        a,k=c['treat'],c['talk'];d=THER[int(t*6)%6];s=.35+.65*ss(t,a+.1,k+.35);x,y=150,300;r=np.hypot(X-x,Y-y);im=tone(d['im'],np.clip(s+(s-.35)*(1-r/200),0,1));motes(im,t,14,2);v,p=view(im,*keys(t,[(a,(150,276,1.12)),(c['some'],(150,282,1.2))]))
        if t>k-.25:q=t-k+.25;bubble(v,14,92,112,52,[RAIN[0],RAIN[2],RAIN[3]],q,34,3)
        if t>k+.35:bubble(v,146,114,110,40,[RAIN[6],RAIN[7],RAIN[9]],t-k-.35,82,5)
        LB2(v,t,a+.03,k-.04,'IT CAN BE','TREATED',GRN);LB2(v,t,k,c['some']-.05,'TALKING THERAPY','',GRN);bar(v,t)
    elif t<c['said']:                                 # 20 one small tablet
        a=c['some'];d=PILL[0];im=d['im'].copy();F=lambda x,z:P3(d,(.42+x,-.915+.408,.50+z));
        for i,(w,cc) in enumerate(((.10,(40,90,150)),(.15,(150,160,180)),(.13,(150,160,180)))):
            q=np.int32([F(-.09,-.145+i*.030),F(-.09+w,-.145+i*.030)]);cv2.line(im,tuple(q[0]),tuple(q[1]),cc,5 if i==0 else 2)
        q=np.int32([F(-.022,.03),F(.022,.03)]);q[:,1]-=9;cv2.line(im,tuple(q[0]),tuple(q[1]),(20,90,130),2);x,y=F(0,.03);im=glowadd(im,x,y-8,54,(40,36,20),ss(t,a+.2,a+.7));im=tone(im,np.clip(lp(.35,1.15,ss(t,a,a+.8))-np.hypot(X-x,Y-y)/700,0,1));v,p=view(im,*keys(t,[(a,(150,262,1.2)),(c['said'],(150,268,1.42))]));LB2(v,t,a+.03,c['med']-.02,'FOR SOME','',CY);LB2(v,t,c['med'],c['said']-.05,'A MEDICINE TOO','',CY);bar(v,t)
    else:                                             # 21 the lamp
        a,n,l=c['said'],c['next_'],c['little'];z=c['back']
        if t<n:d=BUST[int((t-a)*5)%3];im=tone(d['im'],.16);motes(im,t,14,3,(190,198,210));v,p=view(im,*keys(t,[(a,(150,246,1.3)),(n,(150,250,1.18))]));LB2(v,t,a+.03,n-.05,'HE SAID','"TIRED"',GOLD)
        else:
            i=int(cl((t-z+.10)/.62)*8.99) if t>z-.10 else 0;d=LIFT[min(8,i)] if t>z-.10 else BOTH[int(t*2.6)%4];f=mask(d,'f_','k_ch');x,y=LMP(d);on=1. if t>l+.10 else 0.;fl=on*(1 if t>l+.26 or int(t*30)%3 else .3);R=lp(0,430,ss(t,l+.12,DUR-.15));r=np.hypot(X-x,(Y-y)*.85);s=np.where(f,1.,np.maximum(.14,np.clip((R-r)/60+.5,0,1)*fl));im=d['im'].copy();tvon(im,d,t);im=rlight(im,d,t,.6);im=tone(im,s);im=lampon(im,d,fl*ss(t,l+.10,l+.35),1.15);motes(im,t,18,2,(255,226,160));v,p=view(im,*keys(t,[(n,(118,290,1.26)),(l,(118,284,1.2)),(z,(122,282,1.16)),(DUR,(140,268,1.12))]));LB2(v,t,n+.03,l-.05,'SOMEBODY ASKED','ONE MORE THING' if 0 else 'THE NEXT QUESTION',GOLD);LB2(v,t,l,DUR-.12,'AND A LITTLE','COLOUR CAME BACK',GRN)
        bar(v,t)
    return cuts(v,t,C,['used','now','hol','same','imag','food','wakes','reads','fault','lazy','brain','week','ask','sleeps','yes','help','five','check','thy','treat','some','said','next_'])
if __name__=='__main__':main('fadedroom',frame,DUR,sys.argv)
