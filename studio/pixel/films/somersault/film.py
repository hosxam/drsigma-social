"""Somersault: two hands turn a breech baby from outside."""
import sys;sys.path[:0]=['/home/claude/px/vid/somersault','/home/claude/px']
from kit import *
import kit,cues as K
ME='/home/claude/px/vid/somersault/';_l=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
W_L=K.words(ME+'vo_somersault.json')
SPEC=dict(can=('can you',0,-.06),out=('from the',0,-.05),doc=('a trained',0,-.10),two=('with two',0,-.06),now=('by now',0,-.10),door=('head at',0,-.05),this=('this one',0,-.10),br=('breach',0,-.10),mat=('it matters',0,-.10),wide=('the widest',0,-.05),bot=('when the',0,-.10),notop=('may not',0,-.05),last=('and the head',0,-.06),cs=('so bukka',0,-.10),step=('theres a',0,-.05),lies=('she lies',0,-.10),hb=('they check',0,-.10),med=('a medicine',0,-.10),lift=('one hand',0,-.12),guide=('the other',0,-.05),slow=('and slowly',0,-.04),half=('it works',0,-.10),off=('its offered',0,-.10),hosp=('in a',0,-.10),ready=('with a',0,-.05),every=('it isnt',0,-.10),bleed=('recent bleeding',0,-.08),wat=('broken waters',0,-.06),plac=('or a',0,-.06),stay=('and if',0,-.10),plan=('then you',0,-.10),end=('two hands',1,-.12),worth=('its worth',0,-.06))
C={k:round(K.find(W_L,a,n)+o,3) for k,(a,n,o) in SPEC.items()};DUR=round(W_L[-1][2]+1.02,3);json.dump(dict(c=C,dur=DUR),open(ME+'q.json','w'))
c=C;LOOP=DUR-.36;MINT=(60,196,160);AMB=(236,160,40);CR=(250,240,214)
CUTS=['doc','now','this','mat','cs','lies','hb','lift','half','off','hosp','every','wat','plac','stay','plan','end',LOOP]
BMK=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8);RN=np.random.default_rng(7).random((120,4));XF,YF=X_.astype(np.float32),Y_.astype(np.float32)
POV=_l('pov');GH=_l('ghost');BH=_l('bh');RH=_l('rh');WD=_l('wide');CLN=_l('clin');RO=_l('roll');BIG=_l('big');RG=_l('ring');PEL=_l('pel')
def paste(im,s,x0,y0,al=1.,f=None):
    x0,y0=int(round(x0)),int(round(y0));h,w=s.shape[:2];a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BMK[(y0+b)%8:(y0+b)%8+d-b,(x0+a)%8:(x0+a)%8+e-a]<al)
    T[k]=q[...,:3][k] if f is None else u8(T[k]*f)
def handp(im,o,x,y,sh=8):
    """hand with its knuckles at x,y and a soft shadow"""
    kx,ky=o['k'];s=o['im'];paste(im,s,x-kx+sh*.6,y-ky+sh,1.,.55);paste(im,s,x-kx,y-ky)
def lay(im,a,dx=0,dy=0):
    if dx or dy:a=np.roll(a,(int(dy),int(dx)),(0,1))
    k=a[...,3]>0;im[k]=a[...,:3][k]
def arr(im,x,y,dx,dy,s=1.,col=(255,214,90)):
    n=math.hypot(dx,dy)+1e-6;dx,dy=dx/n,dy/n;p=lambda a,b:(x+(a*dx-b*dy)*s,y+(a*dy+b*dx)*s);q=[np.array([p(10,0),p(0,-8),p(0,-3),p(-10,-3),p(-10,3),p(0,3),p(0,8)]).round().astype(np.int32)];cv2.polylines(im,q,True,(24,8,16),4);cv2.fillPoly(im,q,col)
def motes(im,t,n=30,col=(255,214,150)):
    for i in range(n):
        a,b,e,f=RN[(i*7+3)%120];x=int((a*W+i*31+t*7*(1+e))%W);y=int(lp(30,500,b)+5*math.sin(t*.8+f*6));im[y:y+1+(i%5==0),x:x+1+(i%4==0)]=col
def tick(v,x,y,k,col,s=1.):
    if k<=0:return
    p=[(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)];q=[p[0]]
    if k<.4:q.append((lp(p[0][0],p[1][0],k/.4),lp(p[0][1],p[1][1],k/.4)))
    else:q+=[p[1],(lp(p[1][0],p[2][0],(k-.4)/.6),lp(p[1][1],p[2][1],(k-.4)/.6))]
    q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,False,(16,10,16),8);cv2.polylines(v,q,False,col,4)
def text2(v,x,y,s,col,ol=(30,10,14),f=32,an='mm'):
    for a,b in((-2,0),(2,0),(0,-2),(0,2),(2,2)):txt(v,(x+a,y+b),s,VT(f),ol,an)
    txt(v,(x,y),s,VT(f),col,an)
# ---------- score: head up -> head down
def hud(v,t,k,t0=-9):
    y=int(lp(-54,26,ss(t,t0,t0+.2)))
    if y<-44:return
    x,w,h=14,242,44;v[max(0,y+3):y+h+3,x+3:x+w+3]=(16,6,8);v[max(0,y-1):y+h+1,x-1:x+w+1]=(18,8,12);v[max(0,y):y+h,x:x+w]=(52,18,22)
    if y>0:
        v[y:y+2,x:x+w]=(240,176,80);txt(v,(x+7,y+15),'HEAD UP',VT(32),(255,200,120) if k<.5 else (150,96,84),'lm');txt(v,(x+w-7,y+15),'HEAD DOWN',VT(32),(110,240,190) if k>.9 else (150,96,84),'rm')
        a,b=x+12,x+w-12;v[y+32:y+37,a:b]=(92,40,40);v[y+32:y+37,a:int(lp(a,b,k))]=(76,216,164);
        for i in range(9):v[y+30:y+39,int(lp(a,b-2,i/8)):int(lp(a,b-2,i/8))+2]=(130,70,60)
        kx=int(lp(a,b,k));cv2.circle(v,(kx,y+34),7,(18,8,12),-1);cv2.circle(v,(kx,y+34),6,(255,236,200),-1);an=math.radians(90+180*k);cv2.line(v,(kx,y+34),(int(round(kx+4*math.cos(an))),int(round(y+34-4*math.sin(an)))),(200,40,50),2)
# ---------- backgrounds
def terra(z=0.):
    n=lambda s,k,a=1.:noise(H,W,s,k,a);v=.27+.05*n(26,2,1.5)+.022*n(3,3);a=.42;u=_X_*math.cos(a)+_Y_*math.sin(a);w=-_X_*math.sin(a)+_Y_*math.cos(a);P=52.;du,dw=((u/P)%1-.5),((w/P)%1-.5);r=np.hypot(du,dw);an=np.arctan2(dw,du);st=r<.27+.075*np.cos(an*8);bar=(np.abs(np.abs(du)-.5)<.055)|(np.abs(np.abs(dw)-.5)<.055);lit=cv2.GaussianBlur((st|((r>.40)&(r<.62)&~bar)).astype(np.float32),(0,0),1.3);fall=np.exp(-(((_X_-60)/150)**2+((_Y_-120)/230)**2));return ramp(np.clip(v+.10*fall+.22*lit*fall,0,.99),hx('1c0a10 341218 541e1c 782f20 9c4626 bd6432 d88a48 ecb46c fadc9c'),.95).astype(np.uint8)
_X_,_Y_=X_.astype(float),Y_.astype(float);TB=terra()
def _docface(im,cx,ey,closed=False):
    # kinder face for the doctor: open brow, eyes looking down at her hands
    B=im[ey-7:ey+4,cx-10:cx+11];a=B.astype(int);sat=a.max(-1)-a.min(-1);bad=(a.sum(-1)<190)|((a.min(-1)>165)&(sat<50));bad&=~(a[...,2]>a[...,0])
    yy,xx=np.nonzero(bad)
    for y,x in zip(yy,xx):B[y,x]=((226,156,120),(214,140,104))[(x+y)%2] if abs(x-10)<8 else (190,104,76)
    P=lambda x,y,c_:im.__setitem__((y,x),c_)
    for s in(-1,1):
        ex=cx+5*s
        for i in range(-2,4):P(ex+i*s,ey-4+(1 if i in(-2,3) else 0),(92,52,40))
        if closed:
            for i in range(-2,3):P(ex+i,ey+(1 if abs(i)<2 else 0),(44,18,20))
            continue
        for i in range(-2,3):P(ex+i,ey-1,(40,18,20))
        P(ex+3*s,ey,(40,18,20))
        for i in range(-2,3):P(ex+i,ey,(60,30,22) if abs(i)<2 else (240,226,216))
        P(ex-1,ey+1,(240,226,216));P(ex,ey+1,(40,18,16));P(ex+1,ey+1,(240,226,216));P(ex-1,ey,(120,74,50))
_docface(WD['doc'][0],143,152);_docface(WD['doc'][1],141,163);_docface(WD['blink'],141,163,True)
def pel(im,cy=330,sc=.86,dim=.82):
    a=u8(PEL['im']*np.array([dim,dim*.94,dim*.9]));put(im,a,PEL['m'],150,cy,sc)
PB=TB.copy();pel(PB,352,.84);PBB=TB.copy();pel(PBB,388,1.0)
# ---------- over the sheet
BC_=(192,232)
def hot(im,i,k,t):
    """the baby glows through the cloth"""
    if k<=0:return
    g=GH[i];a,m=g['im'],g['m'];b=BMK<(.46*k+.05*math.sin(t*5));e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);q=m&b;im[q]=u8(im[q]*.08+a[q]*np.array([.92,.80,.58])*.86+np.array([34,20,0]));
    if k>.4:im[e]=(255,232,150)
def pov(t,k,hl=1.,hr=1.,glow=0.,bl=False,jig=0.):
    """k roll 0..1, hl/hr how far each hand has landed"""
    i=int(round(cl(k)*16));im=(POV['blink'] if bl and i==0 else POV['fr'][i]).copy();hot(im,i,glow,t)
    (hx_,hy),(bx,by)=POV['pts'][i];cx,cy=192,230
    # hands ride just outside the two poles
    A=((150,222),(150,262),(176,284))[0:3];kk=cl(k)
    L=np.array(at_([(154,280),(164,312),(196,308)],kk));R=np.array(at_([(264,300),(266,262),(240,228)],kk));br=1.5*math.sin(t*2.1)
    aL=lp(-15,-45,kk);aR=lp(45,75,kk);kL=min((-60,-45,-30,-15,0,15),key=lambda a:abs(a-aL));kR=min((-15,0,15,30,45,60,75),key=lambda a:abs(a-aR))
    oL,oR=BH['L',kL],BH['R',kR];fL=np.array([-60,190])*(1-hl);fR=np.array([90,190])*(1-hr);handp(im,oR,*(R+fR+[jig,br]),sh=6+26*(1-hr));handp(im,oL,*(L+fL+[-jig,br]),sh=6+26*(1-hl));return im
def at_(P,k):k=cl(k)*(len(P)-1);i=int(k);j=min(i+1,len(P)-1);u=k-i;u=u*u*(3-2*u);return tuple(a*(1-u)+b*u for a,b in zip(P[i],P[j]))
def hook(t):
    IN=.26;h=lp(.35,1.,cl((t+.02)/IN)**1.6);q=t-IN;j=3*math.exp(-max(q,0)*9)*math.sin(q*50) if q>0 else 0
    k=.30*ss(t,.30,.62)-.30*ss(t,.95,1.5)+.10*math.sin((t-1.5)*3.4)*ss(t,1.6,2.)*(1-ss(t,2.6,3.));k=max(0,k)+.45*ss(t,c['can']+.3,c['out'])*(1-ss(t,c['out']+.35,c['doc']-.05))
    im=pov(t,k,h,h,glow=1.25*ss(t,.45,.8),jig=j)
    if 0<=q<.35:
        for x,y in((168,244),(236,272)):cv2.ellipse(im,(x,y),(int(14+110*q),int(9+70*q)),0,0,360,(255,240,206),2)
    dx,dy=shake(q,6);z=keys(t,[(0,(156,262,1.12)),(.3,(172,256,1.2)),(c['can'],(178,252,1.24)),(c['doc'],(196,246,1.5))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
    LB(v,t,.08,1.12,'37 WEEKS',"",None,AMB);LB(v,t,1.18,c['can']-.03,'BABY IS SITTING','THE WRONG WAY UP',None,RED);LB(v,t,c['can'],c['doc']-.03,'CAN YOU TURN HIM','FROM OUTSIDE?',None,AMB);return v
# ---------- the room
def docs(t):
    q=t-c['doc'];z=c['two'];i=0 if t<z-.05 else 1;im=(WD['blink'] if i==1 and 0<t-z-.45<.1 else WD['doc'][i]).copy();motes(im,t,34,(255,240,190))
    if 0<=t-z<.3:
        r=int(10+130*(t-z));cv2.ellipse(im,(128,250),(r,int(r*.6)),0,180,360,(255,240,206),2)
    v,p=view(im,*keys(t,[(c['doc'],(140,250,1.14)),(z-.05,(138,232,1.3)),(z+.12,(132,214,1.75)),(c['now'],(130,212,1.95))]));LB(v,t,c['doc']+.06,z-.03,'A TRAINED','DOCTOR CAN',None,MINT);LB(v,t,z,c['now']-.03,'WITH TWO HANDS',"",None,MINT);return v
# ---------- inside
def shine(im,t,mask,k=.5):
    pass
def big(t,key,dy=0,dx=0):
    im=PBB.copy();motes(im,t);o=BIG[key][(0,1,2,3)[int(t*2.4)%4]];lay(im,o['im'],dx,dy+round(1.2*math.sin(t*1.7)));return im
def ring(im,x,y,r,t,col=(255,226,130)):cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,(24,8,16),5);cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,col,2)
OS=(150,392)
def most(t):
    q=t-c['now'];im=big(t,'cep');d=c['door']
    if t>d:ring(im,150,398,lp(60,30,ss(t,d,d+.3)),t,(110,240,190));arr(im,150,430+4*math.sin(t*8),0,1,1.2,(110,240,190))
    v,p=view(im,*keys(t,[(c['now'],(140,238,1.9)),(c['now']+.35,(136,250,1.12)),(d-.1,(140,268,1.2)),(d+.4,(150,346,1.75)),(c['this'],(150,350,1.82))]));LB(v,t,c['now']+.08,d-.03,'MOST BABIES ARE','UPSIDE DOWN',None,MINT,40);LB(v,t,d,c['this']-.03,'HEAD AT','THE DOOR',None,MINT,40);return v
def this(t):
    b=c['br'];im=big(t,'bre')
    if t<b-.1:ring(im,150,392,lp(70,34,ss(t,c['this']+.3,c['this']+.7)),t,(255,120,110))
    v,p=view(im,*keys(t,[(c['this'],(150,346,1.75)),(c['this']+1.1,(150,330,1.6)),(b,(136,248,1.12)),(c['mat'],(136,246,1.16))]))
    LB(v,t,c['this']+.06,b-.03,"THIS ONE'S SITTING",'ON THE DOOR',None,RED,40)
    if t>b:
        k=ss(t,b,b+.12);w=int(190*k);y=378
        if w>8:v[y-24+4:y+24+4,135-w//2+4:135+w//2+4]=(20,8,12);v[y-24:y+24,135-w//2:135+w//2]=(214,48,60);v[y-21:y-19,135-w//2+4:135+w//2-4]=(255,170,150);v[y+18:y+20,135-w//2+4:135+w//2-4]=(255,170,150)
        if k>.8:text2(v,135,y,'BREECH',(255,244,226),(90,10,24),48)
    return v
# ---------- two ways through
def panel(o,t,cx,cy,z,w=131,h=410):
    im=PNB.copy();k=o[...,3]>0;im[k]=o[...,:3][k];return cv2.warpAffine(im,np.float32([[1/z,0,cx-w/2/z],[0,1/z,cy-h/2/z]]),(w,h),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
PNB=bgd('140a12 26121a 3c1c22 5a2c2a 7c4434',5,(150,380,120)).astype(np.uint8)
def dims(v,x0,x1,y,col):
    if x1-x0<4:return
    cv2.line(v,(x0,y),(x1,y),(20,8,12),6);cv2.line(v,(x0,y),(x1,y),col,2)
    for x,s in((x0,1),(x1,-1)):cv2.fillPoly(v,[np.array([(x-s*2,y),(x+s*8,y-6),(x+s*8,y+6)],np.int32)],(20,8,12));cv2.fillPoly(v,[np.array([(x,y),(x+s*6,y-4),(x+s*6,y+4)],np.int32)],col)
def ways(t):
    a=c['mat'];wd=c['wide'];b=c['bot'];n=c['notop'];l=c['last'];v=np.zeros((VH,VW,3),np.uint8);v[:]=(24,10,16)
    z=.92;ka=ss(t,a+.45,b-.1);kb=ss(t,b+.2,n+.55);i=int(round(ka*8));j=int(round(kb*8));bob=int(round(1.3*math.sin(t*2.4)))
    if t<b:                                        # the head fills the frame first
        im=PNB.copy();lay(im,RG['head'][i],0,0);k=ss(t,wd-.1,wd+.25)
        w_,p=view(im,*keys(t,[(a,(150,250,1.14)),(wd-.2,(150,296,1.5)),(wd+.3,(150,312,1.72)),(b,(150,314,1.78))]))
        cy=lp(296,336,ka);x0,y=p(154-49,cy);x1,_=p(154+49,cy);m=(x0+x1)//2;dims(w_,int(lp(m,x0,k)),int(lp(m,x1,k)),y,(110,240,190));v=w_
        LB(v,t,a+.06,wd-.03,'WHY IT MATTERS',"",None,AMB,40);LB(v,t,wd,b-.03,'THE HEAD IS','THE WIDEST PART',None,MINT,40);return v
    s=ss(t,b,b+.22);A=panel(RG['head'][8],t,150,254+bob,z);B=panel(RG['bot'][j],t,150,254-bob,z);X0=int(lp(-134,2,s));X1=int(lp(272,137,s));y0=22;SY=lambda Y:y0+int((Y-254)*z+205)
    def blit(P,x):
        w=P.shape[1];a_=max(0,-x);b_=min(w,VW-x)
        if b_>a_:v[y0:y0+410,x+a_:x+b_]=P[:,a_:b_]
    blit(A,X0);blit(B,X1);yy=SY(386)+8
    if s>.9:
        c0,c1=2+65,137+65;hw=int(46*z);dims(v,c0-hw,c0+hw,yy,(110,240,190));hb=int(lp(2,28.75,kb)*z);dims(v,c1-hb,c1+hb,yy,(255,110,110))
        text2(v,c0,42,'HEAD',(140,250,205));text2(v,c1,42,'BOTTOM',(255,150,140))
        if t>l:                                    # the head still waiting above, wider than the gap
            g=ss(t,l,l+.25);hy=SY(lp(155,189,kb));r=int(49*z);dims(v,int(c1+3-r*g),int(c1+3+r*g),hy,(255,214,90))
            for sx in(-1,1):
                x=c1+sx*hb
                for y in range(hy+8,yy-6,7):v[y:y+3,x:x+2]=(255,110,110)
    LB(v,t,b+.1,n-.03,'BOTTOM FIRST',"",None,RED,392) if False else LB(v,t,b+.1,n-.03,'IF THE BOTTOM','GOES FIRST',None,RED,378);LB(v,t,n,l-.03,'IT MAY NOT','OPEN ENOUGH',None,RED,378);LB(v,t,l,c['cs']-.03,'AND THE HEAD','COMES LAST',None,AMB,378);return v
# ---------- caesarean? not yet
def theatre(t,on=1.,op=0.):
    """double doors of the operating theatre; on = lamp behind, op = how far the lit sign has come up"""
    im=THD.copy();g=on;
    for cx in(98,202):
        d=np.hypot(XF-cx,YF-214);k=d<30;a=THW[int(round(g*7))];im[k]=a[k];e=(d<34)&(d>=30);im[e]=(222,226,232);e=(d<36)&(d>=34);im[e]=(18,10,16)
        for i in range(6):
            an=i*math.pi/3+.3;x,y=int(cx+32*math.cos(an)),int(214+32*math.sin(an));im[y-1:y+2,x-1:x+2]=(120,130,150)
    s=op;col=np.array([70,24,26])*(1-s)+np.array([42,176,128])*s;im[98:132,78:222]=(18,10,16);im[100:130,80:220]=u8(col);im[100:102,80:220]=u8(col*1.3+20)
    if s>.3:
        k=BMK<.35*s*np.exp(-(((XF-150)/110)**2+((YF-115)/46)**2));k[96:134,76:224]=False;im[k]=u8(im[k]*.6+np.array([60,220,160])*.4)
    return im
def _doors():
    n=lambda s,k,a=1.:noise(H,W,s,k,a);im=ramp(np.clip(.52+.04*n(24,3)+.02*n(2,4)-.0004*(_Y_-200),0,.99),hx('2a1010 4a1e18 6e3222 92482c b46238 ce7e4a e29a62 f0b67e f8cc9a'),.9).astype(np.uint8);k=_Y_>430;im[k]=ramp(np.clip(.45+.04*n(9,8,3)+.10*(((_X_-150)/(np.abs(_Y_-330)+1)*7%1)<.06),0,.99),hx('200c10 3c1618 5c2420 7c3426 9c4a30 b8623e cc7c54'),.9).astype(np.uint8)[k]
    k=(_Y_>300)&(_Y_<306);im[k]=(236,238,244)
    im[142:434,36:264]=(18,10,16);im[146:434,40:260]=(214,218,226)
    for x0,x1 in((48,148),(152,252)):
        u=(_X_-x0)/(x1-x0);v=.50+.05*n(18,6)+.02*n(1.6,7)-.12*u-.0005*(_Y_-150);p=ramp(np.clip(v,0,.99),hx('05261c 0a3c2c 11553e 1b7052 2f8d69 55ab85 8accaa'),.9).astype(np.uint8);im[154:432,x0:x1]=p[154:432,x0:x1];im[154:432,x0:x0+1]=(140,206,172);im[154:156,x0:x1]=(140,206,172);im[154:432,x1-2:x1]=(4,24,18);im[372:424,x0+6:x1-6]=u8(ramp(np.clip(.6+.05*n(1.2,9,5)-.2*u,0,.99),hx('5a6472 7e8896 a4aeba c6ced8 e6ecf2'),.9))[372:424,x0+6:x1-6]
    for x in(136,158):im[276:330,x:x+7]=(18,10,16);im[278:328,x+1:x+5]=(222,226,234);im[278:328,x+1:x+2]=(255,255,255)
    return im
def _win(g):
    v=.10+.10*g+.62*g*np.exp(-(((_X_-150)/100)**2+((_Y_-196)/40)**2))+.03*noise(H,W,8,4);im=ramp(np.clip(v,0,.99),hx('04141a 0a2a34 144852 246c74 48989a 88c8c0 ccf0e4 fffff0'),.9).astype(np.uint8)
    for cx in(98,202):                              # round theatre lamp seen through each window
        e=((_X_-cx)/20)**2+((_Y_-200)/8)**2<1;im[e]=(60,74,84);
        for i in(-1,0,1):e=((_X_-cx-i*11)/4.4)**2+((_Y_-201)/3.2)**2<1;im[e]=u8(np.array([96,104,104])*(1-g)+np.array([255,252,220])*g)
        e=(np.abs(_X_-cx)<1.5)&(_Y_<194)&(_Y_>180);im[e]=(60,74,84);e=(_Y_>226)&(np.abs(_X_-cx)<26);im[e]=u8(np.array([20,90,70])*(.5+.6*g))
    return im
THD=_doors();THW=[_win(g) for g in np.linspace(0,1,8)]
def csec(t):
    a=c['cs'];s=c['step'];im=theatre(t,.35);im=u8(im*np.array([.74,.70,.74]));motes(im,t);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['lies'],(150,250,1.24))]));x_,y_=p(150,115);txt(v,(x_,y_),'THEATRE',VT(32),(190,120,100),'mm');b=card(v,t-a-.04,'BOOK A','CAESAREAN?',226);q=t-s
    if q>0:
        cross(v,q,*b);k=ss(q,.24,.40)
        if k>0:                                     # the sticky note
            S_=np.zeros((74,120,4),np.uint8);S_[3:,3:]=(30,14,10,255);S_[:71,:117]=(255,214,84,255);S_[:14,:117]=(244,190,60,255);S_[58:71,96:117]=(226,170,50,255);w=S_[...,:3].copy();txt(w,(58,26),'NOT',VT(32),(70,30,20),'mm');txt(w,(58,50),'YET',VT(32),(70,30,20),'mm');S_[...,:3]=w
            A=cv2.getRotationMatrix2D((60,37),-7,lp(1.5,1,k));A[0,2]+=20;A[1,2]+=23;S_=cv2.warpAffine(S_,A,(160,120),flags=0);h_=v.copy();x0,y0=104,270;m=S_[...,3]>0;v[y0:y0+120,x0:x0+160][m]=S_[...,:3][m]
    LB(v,t,s+.05,c['lies']-.03,"THERE'S A STEP",'BEFORE THAT',None,MINT);return v
# ---------- lie back, heartbeat, relax
def lies(t):
    q=t-c['lies'];k=ss(q,.10,.62);im=WD['lie'][int(round(k*3))].copy();motes(im,t,34,(255,240,190));v,p=view(im,*keys(t,[(c['lies'],(120,250,1.24)),(c['hb'],(116,240,1.42))]));LB(v,t,c['lies']+.05,c['hb']-.03,'SHE LIES BACK',"",None,MINT);return v
def rollim(i,sx=1.,sy=1.,th=None,push=0.):
    im=PB.copy();a=RO['roll'][i]['im']
    if sx!=1. or sy!=1.:A=np.float32([[sx,0,150-150*sx],[0,sy,232-232*sy]]);a=cv2.warpAffine(a,A,(W,H),flags=0)
    if th and push:
        fx,fy=XF.copy(),YF.copy()
        for x,y in th:
            d=np.array([150-x,236-y],float);d/=np.linalg.norm(d)+1e-6;g=np.exp(-((XF-x-d[0]*14)**2+(YF-y-d[1]*14)**2)/(2*26**2))*push;fx-=d[0]*g;fy-=d[1]*g
        a=cv2.remap(a,fx,fy,cv2.INTER_NEAREST)
    lay(im,a);return im
def beat(t):x=(t*2.33)%1;return math.exp(-x*7)+.55*math.exp(-abs(x-.28)*16)
def trace(v,t,t0,y=26):
    """his heartbeat on paper: a wobbling line, no number"""
    k=ss(t,t0,t0+.2);y=int(lp(-70,y,k));x,w,h=14,242,62
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(16,6,8);v[y-1:y+h+1,x-1:x+w+1]=(18,8,12);v[y:y+h,x:x+w]=(255,238,214);v[y:y+h:8,x:x+w]=(246,196,168);v[y:y+h,x:x+w:8]=(246,196,168)
    X=np.arange(w-40);T=t-(w-40-X)*.016;yy=y+h/2+3*np.sin(T*9)+3.5*np.sin(T*5.3+1)+2*np.sin(T*17)-13*np.exp(-((T%2.6-1.1)/.26)**2);n=X
    if len(n)>2:cv2.polylines(v,[np.stack([x+4+n,yy[n]],1).round().astype(np.int32)],False,(190,30,50),2);v[int(yy[-1])-2:int(yy[-1])+3,x+w-38:x+w-33]=(90,10,30)
    b=beat(t);r=9+3*b;hx0,hy0=x+w-18,y+h//2;P=[(hx0+r*1.0*math.sin(a)**3,hy0-r*.85*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/15) for a in np.linspace(0,6.28,40)];P=[np.array(P).round().astype(np.int32)];cv2.fillPoly(v,P,(224,50,66));cv2.polylines(v,P,True,(90,8,24),1)
def heartb(t):
    a=c['hb'];m=c['med'];o=RO['roll'][0];q=t-m;relax=ss(q,.75,1.35) if q>0 else 0;ten=1-relax;pul=.5+.5*math.sin(t*9);sx=1-.035*ten*(.6+.4*pul)*(q>0)+.025*relax;im=rollim(0,sx,1+.012*ten*(q>0))
    hx_,hy=np.array(o['head'])*.52+np.array(o['bot'])*.48;hx_-=2;b=beat(t);d=np.hypot(XF-hx_,YF-hy);k=(d<13+7*b)&(BMK<(.30+.5*b)*np.clip(1.3-d/(20),0,1));im[k]=u8(im[k]*.4+np.array([255,70,70])*.6)
    if q<0:
        for j in range(3):r=((t*1.15+j/3)%1);cv2.circle(im,(int(hx_),int(hy)),int(12+r*52),(255,int(200-90*r),int(170-90*r)),1)
    else:
        al=ss(q,.0,.2)
        for i in range(10):                          # tight wall: arrows in; then the squeeze lets go
            an=math.radians(-28+i*26.5);x,y=133+math.cos(an)*100,224-math.sin(an)*126;s=lp(4,-3,pul)
            if relax<.5 and i%2==0:arr(im,x+math.cos(an)*(18+s),y-math.sin(an)*(18+s),-math.cos(an),math.sin(an),.95*al,(255,120,96))
            elif relax>=.5 and i%2==0:arr(im,x+math.cos(an)*(14-s),y-math.sin(an)*(14-s),math.cos(an),-math.sin(an),.95*min(1,(relax-.5)*3),(110,240,190))
        for i in range(26):                          # medicine arriving in the wall
            e=RN[i];u=q-.25-.5*e[0]
            if u>0:an=math.radians(-40+260*e[1]);rr=lp(1.35,1.02,ss(u,0,.5));x,y=133+math.cos(an)*90*rr,224-math.sin(an)*116*rr;cv2.circle(im,(int(x),int(y)),3,(40,14,10),-1);cv2.circle(im,(int(x),int(y)),2,(255,220,110),-1)
    v,p=view(im,*keys(t,[(a,(144,262,1.7)),(a+.3,(136,246,1.26)),(m,(136,236,1.14)),(c['lift'],(138,238,1.12))]))
    if q<0:trace(v,t,a+.05);LB(v,t,a+.06,m-.03,'THEY CHECK','HIS HEARTBEAT',None,RED)
    else:LB(v,t,m,c['lift']-.03,'A MEDICINE MAY','RELAX THE WOMB',None,AMB)
    return v
# ---------- the turn
def rq(t):
    g=c['guide'];s=c['slow'];return .13*ss(t,c['lift']+.30,g)+.17*ss(t,g+.2,s+.05)+.70*ss(t,s-.05,c['half']-.12)
def hpos(t,k):
    hd=90+180*k;bt=270+180*k;aH=lp(62,150,ss(k,.12,.85));aB=lp(-52,24,ss(k,.30,.95));st=math.sin(math.pi*k);rx,ry=106+17*st,130-6*st;P=lambda a:(135+math.cos(math.radians(a))*rx,224-math.sin(math.radians(a))*(ry if a>0 else ry*.86));return aH,aB,P(aH),P(aB)
def turn(t):
    k=rq(t);i=int(round(k*30));aH,aB,pH,pB=hpos(t,k);lB=ss(t,c['lift'],c['lift']+.22);lH=ss(t,c['guide'],c['guide']+.2);th=[];br=1.2*math.sin(t*3)
    if lB>.9:th.append(pB)
    if lH>.9:th.append(pH)
    im=rollim(i,th=th,push=9.);motes(im,t)
    o=RO['roll'][i]
    for a,p,l,nm in((aB,pB,lB,'bot'),(aH,pH,lH,'head')):
        if l>0:
            ks=[q[1] for q in RH if q[0]==nm];kk=min(ks,key=lambda x:abs(x-a));f=(1-l)*90;handp(im,RH[nm,kk],p[0]+math.cos(math.radians(a))*f+br*.5,p[1]-math.sin(math.radians(a))*f+br,6)
    # little arrows for the way he travels
    if t>c['slow']-.1 and k<.93:
        for (x,y),s in((o['head'],1),(o['bot'],1)):
            dx,dy=x-150,y-240;tx,ty=dy,-dx;arr(im,x+tx*.42,y+ty*.42,tx,ty,1.1,(255,226,120))
    elif t<c['guide'] and t>c['lift']+.25:x,y=o['bot'];arr(im,x-36,y-6-10*((t*2)%1),0,-1,1.2,(255,226,120))
    elif t>c['guide']+.15 and k<.93:x,y=o['head'];arr(im,x-34-8*((t*2)%1),y-22,-1,.35,1.2,(255,226,120))
    dn=ss(k,.93,1.)
    v,p=view(im,*keys(t,[(c['lift'],(152,250,1.24)),(c['guide'],(144,236,1.14)),(c['slow'],(142,238,1.12)),(c['half'],(140,240,1.13))]));hud(v,t,k,c['lift']+.05)
    if dn>0:tick(v,118,96,dn,(110,240,190),1.7)
    LB(v,t,c['lift']+.06,c['guide']-.03,'ONE HAND LIFTS','HIS BOTTOM',None,AMB,378);LB(v,t,c['guide'],c['slow']-.03,'THE OTHER GUIDES','HIS HEAD',None,AMB,378);LB(v,t,c['slow'],c['half']-.03,'SLOWLY, HE ROLLS',"",None,MINT,392);return v
# ---------- about half
def coinface(kind,R=66):
    n=2*R+9;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);bb=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n];pal=hx('3a1604 6a2e08 9a4e10 c87a1a e8a62e fccc54 ffe690 fff8d0') if kind else hx('2a1a20 4a3038 6c4c54 8e6c70 b09090 ccb2ae e4d2cc f8f0ec');v=.50-.30*(x+y)/(1.41*R)+.03*np.sin(x*.9)*np.sin(y*.7);e=(d>R*.86);v=np.where(e,.62-.42*(x+y)/(1.41*R),v);v=np.where(np.abs(d-R*.84)<1.6,.12,v)
    g=RO['roll'][30 if kind else 0];ys,xs=np.nonzero(g['b']);sub=g['b'][ys.min():ys.max()+1,xs.min():xs.max()+1];im_=g['im'][ys.min():ys.max()+1,xs.min():xs.max()+1,:3];s=(R*1.28)/sub.shape[0];w=int(sub.shape[1]*s);h=int(sub.shape[0]*s);M_=cv2.resize(sub.astype(np.uint8),(w,h),interpolation=0)>0;G=cv2.resize(im_,(w,h),interpolation=0)@np.array([.3,.59,.11])/255.
    big_=np.zeros((n,n),bool);L=np.zeros((n,n));y0,x0=(n-h)//2,(n-w)//2;big_[y0:y0+h,x0:x0+w]=M_;L[y0:y0+h,x0:x0+w]=G;v=np.where(big_,.18+.80*L,v);sh=np.roll(big_,(3,3),(0,1))&~big_;v=np.where(sh,v-.25,v);a=np.zeros((n,n,4),np.uint8);a[d<R+3]=(30,10,8,255);k=d<=R;p=pal[np.clip(np.floor(np.clip(v,0,.99)*8+bb*.7),0,7).astype(int)];a[k,:3]=p[k];return a
COIN=[coinface(0),coinface(1)]
def half(t):
    a=c['half'];q=t-a;im=TB.copy();motes(im,t);L=c['off']-a;ld=.92;fl=q<ld;h=math.sin(math.pi*cl(q/ld));y=lp(300,300,0)-150*h;ang=q/ld*5*math.pi if fl else 5*math.pi
    k=(((XF-150)/(80-30*h))**2+((YF-384)/12)**2<1)&(BMK<.6);im[k]=u8(im[k]*.45)
    if fl:
        s=math.cos(ang);f=COIN[0 if s>0 else 1];hh=max(5,int(f.shape[0]*abs(s)));g=cv2.resize(f,(f.shape[1],hh),interpolation=0);
        for d in range(8,0,-1):
            m=g[...,3]>0;e=g.copy();e[...,:3]=(120,58,14) if d%2 else (168,92,22);paste(im,e,150-g.shape[1]/2,y-hh/2+d)
        paste(im,g,150-g.shape[1]/2,y-hh/2)
    else:                                            # it lands: two sides, side by side, equal
        z=ss(q,ld,ld+.22);r=COIN[1];g0=COIN[0];dx=lp(0,60,z);jy=6*math.exp(-(q-ld)*9)*math.sin((q-ld)*40)
        sc=lp(1,.80,z);m=lambda f:cv2.resize(f,None,fx=sc,fy=sc,interpolation=0)
        A,B=m(r),m(g0);paste(im,B,150+dx-B.shape[1]/2+6,280-B.shape[0]/2+7+jy,1,.5);paste(im,B,150+dx-B.shape[1]/2,280-B.shape[0]/2+jy);paste(im,A,150-dx-A.shape[1]/2+6,280-A.shape[0]/2+7+jy,1,.5);paste(im,A,150-dx-A.shape[1]/2,280-A.shape[0]/2+jy)
    v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+ld,(150,262,1.12)),(c['off'],(150,268,1.16))]))
    if q>ld+.2:
        x,y_=p(90,212);tick(v,x-10,y_-12,ss(q,ld+.2,ld+.4),(110,240,190),1.3)
    LB(v,t,a+.10,c['off']-.03,'IT WORKS ABOUT','HALF THE TIME',None,AMB);return v
# ---------- from 37 weeks
def offer(t):
    a=c['off'];q=t-a;im=TB.copy();motes(im,t);x0,y0,w,h=66,112,168,170;im[y0+8:y0+h+8,x0+8:x0+w+8]=u8(im[y0+8:y0+h+8,x0+8:x0+w+8]*.45);im[y0-2:y0+h+2,x0-2:x0+w+2]=(18,8,12);im[y0:y0+h,x0:x0+w]=CREAM[60:60+h,20:20+w];im[y0:y0+40,x0:x0+w]=(24,120,88);im[y0:y0+3,x0:x0+w]=(110,206,160);im[y0+38:y0+40,x0:x0+w]=(8,52,40)
    for x in(x0+30,x0+w-34):im[y0-14:y0+12,x:x+6]=(18,8,12);im[y0-12:y0+10,x+1:x+5]=(206,212,222);im[y0-12:y0+10,x+1:x+2]=(255,255,255)
    txt(im,(x0+w//2,y0+21),'WEEK',VT(48),(255,246,220),'mm')
    f=ss(q,.10,.42);I=np.zeros((130,168,3),np.uint8);I[:]=CREAM[90:220,20:188];S_=Image.new('L',(40,24),0);ImageDraw.Draw(S_).text((20,12),'37',font=VT(32),fill=255,anchor='mm');b=np.array(S_)>120;ys,xs=np.nonzero(b);b=b[ys.min():ys.max()+1,xs.min():xs.max()+1];b=cv2.resize(b.astype(np.uint8),None,fx=4,fy=4,interpolation=0)>0;hh,ww=b.shape;yy,xx=(130-hh)//2,(168-ww)//2;sh=np.zeros(I.shape[:2],bool);sh[yy+4:yy+hh+4,xx+4:xx+ww+4]=b;I[sh]=(214,190,150);sh[:]=False;sh[yy:yy+hh,xx:xx+ww]=b;I[sh]=(186,40,52)
    n=max(2,int(130*f));im[y0+40:y0+40+n,x0:x0+w]=cv2.resize(I,(168,n),interpolation=0)
    if .02<f<.98:im[y0+38+n:y0+42+n,x0:x0+w]=(120,96,70)
    k=ss(q,.45,1.0);X1=int(lp(56,246,k));im[308:322,54:248]=(18,8,12);im[310:320,56:246]=(92,40,40);im[310:320,56:X1]=(76,216,164);im[310:312,56:X1]=(170,250,214)
    if k>.05:arr(im,X1,315,1,0,1.5,(110,240,190))
    v,p=view(im,*keys(t,[(a,(150,248,1.12)),(c['hosp'],(152,246,1.20))]));LB(v,t,a+.08,c['hosp']-.03,'OFFERED FROM','37 WEEKS',None,MINT,384);return v
def hosp(t):
    a=c['hosp'];r=c['ready'];g=ss(t,r+.05,r+.65);im=theatre(t,g,g);
    v,p=view(im,*keys(t,[(a,(150,268,1.12)),(c['every'],(150,236,1.32))]));x,y=p(150,115);txt(v,(x,y),'THEATRE',VT(32),(255,250,226) if g>.4 else (170,96,84),'mm');LB(v,t,a+.06,r-.03,'ONLY IN','A HOSPITAL',None,AMB,378);LB(v,t,r,c['every']-.03,'WITH A THEATRE','READY',None,MINT,378);return v
# ---------- not for everyone
def stopsign(v,x,y,k,kind,R=27):
    if k<=0:return
    R=R*(1+.35*(1-ss(k,0,1)));o=lambda r:[np.array([(x+r*math.cos(math.pi/8+i*math.pi/4),y+r*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]).round().astype(np.int32)];cv2.fillPoly(v,o(R+4),(20,8,12));cv2.fillPoly(v,o(R+2),(255,240,226));cv2.fillPoly(v,o(R-1),(208,36,50));x,y=int(x),int(y);w=(255,244,230)
    if kind==0:cv2.fillPoly(v,[np.array([(x,y-15),(x+9,y+2),(x+7,y+10),(x,y+14),(x-7,y+10),(x-9,y+2)],np.int32)],w);v[y+1:y+7,x-5:x-3]=(208,36,50)
    elif kind==1:
        cv2.ellipse(v,(x,y-3),(12,12),0,115,425,w,3)
        for i,(a,b) in enumerate(((-1,10),(4,15),(-6,16))):v[y+b-2:y+b+3,x+a-1:x+a+2]=w
    else:
        cv2.ellipse(v,(x,y-5),(12,11),0,0,360,w,2);v[y+6:y+16,x-5:x-3]=w;v[y+6:y+16,x+3:x+5]=w;cv2.ellipse(v,(x,y+4),(9,4),0,0,360,w,-1)
def signs(v,t):
    for i,k in enumerate(('bleed','wat','plac')):stopsign(v,59+i*76,64,ss(t,c[k]+.02,c[k]+.16),i)
def every(t):
    a=c['every'];b=c['bleed'];w=c['wat'];pl=c['plac']
    if t<w:
        im=big(t,'bre')
        if t>b-.1:
            for i in range(9):
                e=RN[i+40];u=((t-b)*.75+e[0])%1
                if t-b-.0>u*1.33-.35*e[1]:
                    y=lp(392,470,u*u*.6+u*.4);x=150+(e[2]-.5)*(4 if y<440 else 9)+math.sin(u*5+i);r=2+(i%2);cv2.circle(im,(int(x),int(y)),r+1,(44,4,14),-1);cv2.circle(im,(int(x),int(y)),r,(206,32,44),-1);im[int(y)-1,int(x)-1]=(255,150,140)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b-.1,(150,262,1.16)),(b+.3,(150,356,1.6)),(w,(150,360,1.7))]));signs(v,t);LB(v,t,a+.06,b-.03,"IT ISN'T","FOR EVERYONE",None,RED,378);LB(v,t,b,w-.03,'NOT WITH RECENT','BLEEDING',None,RED,378);return v
    if t<pl:
        q=t-w;im=big(t,'bre');
        for i in range(46):                          # clear fluid runs out through the canal
            e=RN[(i*3)%120];u=((q*1.1)+e[0])%1
            if q>u*.9-.3*e[1]:
                y=lp(386,486,u);sp=1 if y<440 else 1+(y-440)*.10;x=150+(e[2]-.5)*5*sp+math.sin(u*7+i);r=1+(i%3>0);cv2.circle(im,(int(x),int(y)),r+1,(10,40,70),-1);cv2.circle(im,(int(x),int(y)),r,(130,206,244),-1);im[int(y)-1,int(x)]=(240,252,255)
        k=ss(q,0,.12)
        for s in(-1,1):                              # torn edge of the bag of waters
            P=bez([(150+s*46,372),(150+s*26,384),(150+s*(8+6*k),386),(150+s*(9+7*k),396+4*math.sin(t*9+s))],20).round().astype(np.int32);cv2.polylines(im,[P],False,(20,50,80),5);cv2.polylines(im,[P],False,(190,232,250),2)
        v,p=view(im,*keys(t,[(w,(150,350,1.5)),(pl,(150,360,1.75))]));signs(v,t);LB(v,t,w+.03,pl-.03,'BROKEN WATERS',"",None,RED,392);return v
    q=t-pl;im=big(t,'low');ring(im,152,384,lp(80,40,ss(q,.1,.45)),t,(255,120,110));v,p=view(im,*keys(t,[(pl,(150,250,1.14)),(pl+.5,(150,320,1.42)),(c['stay'],(150,326,1.5))]));signs(v,t);LB(v,t,pl+.05,c['stay']-.03,'OR A PLACENTA','BLOCKING THE EXIT',None,RED,378);return v
# ---------- if he stays put, plan together
def stay(t):
    q=t-c['stay'];k=.10*math.sin(q*9)*math.exp(-q*1.2);i=int(round(max(0,.10*ss(q,.05,.3)-.10*ss(q,.4,.65))*30));im=rollim(i,1+.02*math.sin(q*14)*math.exp(-q*3));motes(im,t);v,p=view(im,*keys(t,[(c['stay'],(138,240,1.3)),(c['plan'],(138,240,1.14))]));hud(v,t,.12*ss(q,.05,.3)-.12*ss(q,.4,.65));LB(v,t,c['stay']+.05,c['plan']-.03,'IF HE STAYS PUT',"",None,AMB,392);return v
def _poster(im):
    (x0,y0),(x1,y1)=[(int(a),int(b)) for a,b in CLN['pos']];y0=max(y0,0);g=RO['roll'][0]
    a=cv2.resize(g['im'],(114,198),interpolation=0);a=a[28:158];h=min(a.shape[0],y1-y0);xx=(x0+x1)//2-57;T=im[y0:y0+h,xx:xx+114];k=a[:h,:,3]>0;T[k]=a[:h,:,:3][k];return im
CLP=[_poster(f.copy()) for f in CLN['fr']]
def plan(t):
    q=t-c['plan'];im=(CLP[2] if .55<q<.65 else CLP[0]).copy();motes(im,t,34,(255,240,190))
    k=ss(q,.1,.4);x,y=134,lp(306,252,k)              # the plan between them
    if k>0:
        s=np.zeros((66,58,4),np.uint8);s[2:,2:]=(26,12,14,255);s[:63,:55]=(255,248,228,255);s[:10,:55]=(24,120,88,255)
        for i in range(3):s[18+i*14:26+i*14,5:13]=(30,90,70,255);s[20+i*14:24+i*14,7:11]=(255,248,228,255);s[21+i*14:23+i*14,18:18+(32,26,30)[i]]=(120,104,110,255)
        paste(im,s,x-8,y-60)
        for i in range(3):tick(im,x-4,y-60+18+i*14,ss(q,.5+i*.22,.65+i*.22),(40,170,120),.55)
    v,p=view(im,*keys(t,[(c['plan'],(149,262,1.10)),(c['end'],(149,240,1.12))]));LB(v,t,c['plan']+.05,c['end']-.03,'PLAN THE BIRTH','TOGETHER',None,MINT);return v
# ---------- end
def end(t):
    q=t-c['end'];w=c['worth'];k=ss(t,c['end']+.35,w+.05);im=pov(t,k,ss(q,-.05,.2),ss(q,-.05,.2),glow=1.25*ss(q,.15,.4));motes(im,t,24,(255,240,190));v,p=view(im,*keys(t,[(c['end'],(190,250,1.45)),(w,(170,252,1.26)),(LOOP,(150,262,1.12))]));bk=ss(t,LOOP-.42,LOOP);hud(v,t,k,c['end']+.05);LB(v,t,c['end']+.06,w-.03,'TWO HANDS','ONE SLOW ROLL',None,MINT);LB(v,t,w,LOOP-.02,"IT'S WORTH","ASKING",None,MINT);return v
def frame(t):
    t=float(t)
    if t>=LOOP:im=pov(t,0,.35*ss(t,LOOP,DUR),.35*ss(t,LOOP,DUR));v,_=view(im,150,262,1.12)
    else:
        for a,fn in SC:
            if t<a:break
            g=fn
        v=g(t)
    return cuts(v,t,C,CUTS)
SC=[(-9,hook),(c['doc'],docs),(c['now'],most),(c['this'],this),(c['mat'],ways),(c['cs'],csec),(c['lies'],lies),(c['hb'],heartb),(c['lift'],turn),(c['half'],half),(c['off'],offer),(c['hosp'],hosp),(c['every'],every),(c['stay'],stay),(c['plan'],plan),(c['end'],end)]
if __name__=='__main__':
    if sys.argv[1]=='time':
        import time
        for a,fn in SC:t=max(0,a)+.6;fn(t);z=time.time();[frame(t+i*.03) for i in range(4)];print(fn.__name__,round((time.time()-z)*250),'ms')
    else:main('somersault',frame,DUR,sys.argv)
