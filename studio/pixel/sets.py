from art import *
from micro import blob,kion,spr
import cv2
from PIL import Image,ImageDraw,ImageFont
W,H=300,520
import pickle
BK=pickle.load(open('mesh/bake.pkl','rb'))
SL=hx('07090f 0d1119 151b26 212a37 34404f 4e5d6e 71828f 9fb0b8 d3e0e2')
def tubeden(acc,X,Y,pts,r,a,taper=0):
    d,t=polyd(X,Y,pts);R=r*(1-taper*t);q=d/R;k=q<1;v=(.42+.75*np.clip((q-.45)/.45,0,1)*np.clip((1-q)/.12,0,1))*a;acc[k]=np.maximum(acc[k]*.55+v[k]*.75,v[k])
def spine(acc,X,Y,cx,y0,y1,s=1.):
    y=y0
    while y<y1:
        u=(X-cx)/(15*s);v=(Y-y)/(9.5*s);b=np.maximum(np.abs(u)*(1+.12*np.abs(v)**2*0-.10*(1-v*v)),np.abs(v));k=b<1;e=(b>.84)&k;acc[k]=np.maximum(acc[k],.5);acc[e]=.82
        for sx in(-1,1):
            q=np.hypot((X-cx-sx*10*s)/(2.6*s),(Y-y+2)/(3.6*s));acc[q<1]=.74;acc[q<.5]=.6
            tubeden(acc,X,Y,[(cx+sx*13*s,y-2),(cx+sx*25*s,y-5*s)],3.6*s,.62)
        q=np.hypot((X-cx)/(1.8*s),(Y-y-4)/(6*s));acc[q<1]=.72
        y+=23*s
def finish(acc,seed):
    Y,X=np.mgrid[0:H,0:W];n=noise(H,W,1.1,seed)*.018+noise(H,W,14,seed+1)*.03;return ramp(np.clip(acc*1.08+n,0,.99),SL,.75)
def chest():
    Y,X=np.mgrid[0:H,0:W].astype(float);a=np.full((H,W),.12);cx=150
    body=((X-cx)/150)**4+((Y-330)/300)**4<1;a[body]=.17
    for sx in(-1,1):
        k=((X-cx-sx*66)/54)**2+((Y-262)/138)**2<1;a[k]=.09
    spine(a,X,Y,cx,12,H,1.)
    for i in range(10):
        y=86+i*36;w=[62,86,104,116,124,128,130,130,126,118][i]
        for sx in(-1,1):
            tubeden(a,X,Y,bez([(cx+sx*14,y),(cx+sx*w*.55,y-30),(cx+sx*w*1.12,y-6),(cx+sx*w,y+44)],18),5.4,.55)
            if i<8:tubeden(a,X,Y,bez([(cx+sx*w,y+44),(cx+sx*w*.98,y+78),(cx+sx*w*.6,y+92),(cx+sx*30,y+66)],14),4.6,.36)
    for sx in(-1,1):
        tubeden(a,X,Y,bez([(cx+sx*16,70),(cx+sx*60,46),(cx+sx*90,78),(cx+sx*140,48)],18),6.5,.8);tubeden(a,X,Y,bez([(cx+sx*112,66),(cx+sx*96,130),(cx+sx*112,190),(cx+sx*132,214)],14),4,.5)
        blobd=np.hypot((X-cx-sx*146)/17,(Y-72)/19);a[blobd<1]=.55;a[(blobd<1)&(blobd>.82)]=.8
    return finish(a,3)
KID=hx('2c0a14 541421 832230 ae3a3c d15c50 ec8a70 ffc09c')
def kshape(X,Y,cx,cy,sx,s=1.):
    U=(X-cx)*sx/(33*s);V=(Y-cy)/(52*s);r=np.hypot(U+.0,V);th=np.arctan2(V,U);b=1-.40*np.exp(-(th/.52)**2)+.05*np.cos(2*th);return r/b,U,V,th
def abdomen():
    Y,X=np.mgrid[0:H,0:W].astype(float);a=np.full((H,W),.12);cx=150
    body=np.abs(X-cx)<112+16*np.cos((Y-120)/80);a[body]=.18;d=np.abs(np.abs(X-cx)-(112+16*np.cos((Y-120)/80)));a[d<1.6]=.5
    spine(a,X,Y,cx,14,372,1.12)
    for i in range(3):
        for sx in(-1,1):tubeden(a,X,Y,bez([(cx+sx*16,34+i*34),(cx+sx*64,20+i*34),(cx+sx*108,50+i*36),(cx+sx*(112-i*22),104+i*32)],16),5.4,.5)
    for sx in(-1,1):
        tubeden(a,X,Y,bez([(cx+sx*18,372),(cx+sx*40,330),(cx+sx*112,316),(cx+sx*112,372),(cx+sx*84,430)],22),8,.66);k=np.hypot((X-cx-sx*62)/38,(Y-372)/34)<1;a[k]=np.maximum(a[k],.3)
        tubeden(a,X,Y,bez([(cx+sx*84,430),(cx+sx*40,420),(cx+sx*8,440)],12),8,.6);tubeden(a,X,Y,bez([(cx+sx*8,444),(cx+sx*34,484),(cx+sx*72,470),(cx+sx*84,432)],14),7,.55)
        q=np.hypot((X-cx-sx*100),(Y-428))/19;a[q<1]=.5;a[(q<1)&(q>.84)]=.85
    k=(np.abs(X-cx)<24-(Y-372)*.22)&(Y>372)&(Y<430);a[k]=np.maximum(a[k],.42)
    im=finish(a,9)
    def tube(pts,r,p,ol=(20,5,14)):
        d,t=polyd(X,Y,pts);im[d<r+1.1]=ol;dx,_=polyd(X+r*.3,Y+r*.35,pts);v=np.clip(.95-dx/r*.62,0,.99);z=ramp(v,p,.5);im[d<r]=z[d<r]
    VE=hx('1d1230 33204f 4f3474 7250a0 9b7fc8 c9b6ea');AR=hx('3a0a12 6b111c a01c26 cf2f33 ea5648 ff9a80');UR=hx('5c2c20 8e5238 c08a64 e2b88e f6dcbc')
    tube([(138,0),(138,330)],9,VE);tube([(160,0),(160,330)],8,AR)
    a,m,d=BK['ks'];k=.33;h,w=m.shape
    for sx,(ox,oy) in KPOS.items():
        fx=(lambda x:ox+x*k) if sx>0 else (lambda x:ox+w-x*k)
        yv,ya=oy+206*k,oy+188*k;tube([(fx(6),yv),(138,yv-3)],4,VE);tube([(fx(6),ya),(160,ya-5)],3.4,AR);tube(URET[sx],2.6,UR)
        A,Q=(a,m) if sx>0 else (a[:,::-1],m[:,::-1]);im[oy:oy+h,ox:ox+w][Q]=A[Q]
    blob(im,150,412,36,29,hx('2c0c18 501a28 7c303a a84c50 cc7068 e89c88 f8c8ae'),(26,6,14));blob(im,150,415,28,21,hx('5b3a10 8c5a18 bf8424 e5ae3c f8d876 fff3c0'),(90,30,36))
    for x,y in((128,392),(172,392)):blob(im,x,y,5,5,hx('501a28 7c303a a84c50 cc7068 e89c88'),(26,6,14))
    return im
KPOS={1:(178,126),-1:(36,134)}
def _u(sx):
    ox,oy=KPOS[sx];w=BK['ks'][1].shape[1];f=lambda p:(ox+p[0]*.33 if sx>0 else ox+w-p[0]*.33,oy+p[1]*.33);u=[f(p) for p in BK['ks'][2]['ur']];return np.array(u+[tuple(q) for q in bez([u[-1],(u[-1][0]-sx*2,u[-1][1]+50),(150+sx*34,350),(150+sx*22,393)],20)[1:]])
URET={1:_u(1),-1:_u(-1)}
SK=hx('4a1e1e 7c3a2c a9583e cd7b56 e39d73 f3bf95 ffe0bd')
def arm(sw,sh,s=62,cx=0.,cy=0.):
    o=np.array([.22,-.10,0.]);u=np.array([-.80,.50,0.]);u/=np.linalg.norm(u);w=np.array([.50,.80,0.]);w/=np.linalg.norm(w);z=np.array([0,0,1.])
    T=lambda a,b,c=0.:tuple(o+u*a+w*b+z*c);P=[]
    P+=[[0,*T(-3.4,-.10,-.1),*T(-1.7,-.03,-.02),.80,.66,1,1,.3],[0,*T(-1.7,-.03,-.02),*T(-.25,0,0),.66,.42,1,1,.3]]
    kn=[(1.05,.42),(1.16,.14),(1.10,-.15),(.95,-.41)];L=[(.42,.30,.24),(.48,.34,.25),(.44,.32,.25),(.34,.24,.22)];an=[.20,.05,-.08,-.24]
    for i,((a,b),l,t) in enumerate(zip(kn,L,an)):
        P+=[[0,*T(-.1,b*.55,.0),*T(a,b,.06),.33,.20,1,1,.22]]
        p=[(a,b,.08)];zz=[.12,.02,-.12]
        for q,k in zip(l,zz):p.append((p[-1][0]+q*math.cos(t),p[-1][1]+q*math.sin(t),k))
        rr=[.185,.16,.145,.125] if i<3 else [.155,.135,.12,.105];P+=[[0,*T(*p[j]),*T(*p[j+1]),rr[j],rr[j+1],1,1,.05] for j in range(3)]
        e=T(p[3][0]+.0*math.cos(t),p[3][1],p[3][2]+.085);P+=[]
        kn[i]=(kn[i],p,t)
    P+=[[0,*T(.1,.34,-.02),*T(.62,.74,.0),.28,.19,1,1,.2],[0,*T(.62,.74,.0),*T(.98,.90,.02),.17,.15,1,1,.08],[0,*T(.98,.90,.02),*T(1.24,.95,-.02),.15,.115,1,1,.06]]
    O=scene(P,sw,sh,cx,cy,s);v=np.clip((lit(O,(-.35,.7,.6))-.2)*1.12,0,.99);X=O[...,4]-o[0];Y=O[...,5]-o[1];A=X*u[0]+Y*u[1];B=X*w[0]+Y*w[1];m=O[...,0]>0
    for (kk,p,t) in kn:
        for j,am in((0,.20),(1,.13),(2,.09)):
            q=p[j];d=((A-q[0])*math.cos(t)+(B-q[1])*math.sin(t));e=(-(A-q[0])*math.sin(t)+(B-q[1])*math.cos(t));f=(np.abs(e)<.13)&(np.abs(d)<.12);
            if j:v[f&(np.abs(np.abs(d)-.035)<.012)]-=.2
        if True:
            ten=np.abs(B-(p[0][1]*np.clip((A+.1)/(p[0][0]+.1),0,1)*.95))<.05;k=ten&(A>.15)&(A<p[0][0]-.1);v[k]+=.05
    im=ramp(np.clip(v,0,.99),SK,.65)
    for pts in(bez([(-1.9,.25),(-1.0,.05),(-.4,.25),(.75,.27)],14),bez([(-.5,.2),(.1,-.1),(.5,-.05),(.8,-.0)],10)):
        d,_=polyd(A,B,pts);k=(d<.022)&m;im[k]=(150,104,116);d2,_=polyd(A-.02,B+.03,pts);k=(d2<.02)&m&(d>.022);im[k]=im[k]*.88
    for (kk,p,t) in kn+[((0,0),[(0,0,0),(0,0,0),(.98,.90,0),(1.24,.95,0)],.15)]:
        q=p[3];d=((A-q[0]-.0)*math.cos(t)+(B-q[1])*math.sin(t))/.115;e=(-(A-q[0])*math.sin(t)+(B-q[1])*math.cos(t))/.082;r=np.maximum(np.abs(d),np.abs(e))*.5+np.hypot(d,e)*.5;im[(r<1.18)&m]=(150,78,62);im[(r<1)&m]=(250,206,190);im[(r<1)&m&(d>.55)]=(255,240,228);im[(r<.7)&m&(e>.1)&(d<.3)]=(255,226,212)
    e=edges(O,.10);im[e]=(46,16,22)
    pt=lambda a,b:(((o+u*a+w*b)[0]-cx)*s+sw/2,-((o+u*a+w*b)[1]-cy)*s+sh/2)
    return im,m,pt
FN=lambda f,s:ImageFont.truetype(f,s)
def ptext(d,xy,t,f,s,fill,anchor='lt'):
    d.fontmode='1';d.text(xy,t,font=FN(f,s),fill=fill,anchor=anchor)
def panel(d,b,f,hi,lo,ol,r=0):
    x0,y0,x1,y1=b;d.rectangle(b,fill=ol);d.rectangle((x0+1,y0+1,x1-1,y1-1),fill=f);d.line((x0+1,y0+1,x1-1,y0+1),fill=hi);d.line((x0+1,y0+1,x0+1,y1-1),fill=hi);d.line((x0+1,y1-1,x1-1,y1-1),fill=lo);d.line((x1-1,y0+1,x1-1,y1-1),fill=lo)
MONB=(100,60,194,132);PUMPB=(200,166,282,228)
def bedside():
    Y,X=np.mgrid[0:H,0:W].astype(float);n=noise(H,W,1,2);im=ramp(np.clip(.55+.02*n+.18*(1-Y/300)-.1*np.abs(X-150)/150,0,.99),hx('b7a68b cbbb9e dccdb0 eadec4 f5ecd8'),.8)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(40,34,46)
    for x in range(-10,W,62):d.line((x,0,x,300),fill=(176,158,130));d.line((x+1,0,x+1,300),fill=(248,240,222))
    # wall rail and oxygen panel
    panel(d,(-4,150,304,168),(150,190,190),(206,232,228),(96,138,142),ol)
    for x,c in((22,(236,236,240)),(44,(96,170,120)),(66,(84,130,196))):panel(d,(x-8,153,x+8,166),c,(255,255,255),(120,120,130),ol);d.ellipse((x-3,156,x+3,162),fill=(50,50,62))
    # lamp
    d.polygon([(214,0),(296,0),(278,26),(232,26)],fill=ol);d.polygon([(216,0),(293,0),(276,24),(234,24)],fill=(196,208,214));d.rectangle((236,20,274,24),fill=(255,250,214))
    # cabinet
    for x in(-6,34):panel(d,(x,34,x+38,112),(226,232,226),(255,255,255),(170,182,180),ol);d.rectangle((x+31,68,x+33,80),fill=(110,122,128))
    d.rectangle((0,38,28,66),fill=(142,196,210));
    for i,c in enumerate(((226,96,84),(244,190,80),(90,170,150),(120,110,190))):d.rectangle((1+i*7,50,5+i*7,65),fill=c,outline=ol);d.rectangle((2+i*7,46,4+i*7,49),fill=(245,245,245))
    # iv pole
    for x0 in(238,):
        d.rectangle((x0,30,x0+5,330),fill=ol);d.rectangle((x0+1,30,x0+3,330),fill=(196,206,212));d.rectangle((x0+1,30,x0+1,330),fill=(250,252,252));d.rectangle((x0-26,34,x0+31,38),fill=ol);d.rectangle((x0-25,35,x0+30,36),fill=(214,222,226))
    # monitor
    x0,y0,x1,y1=MONB;panel(d,(x0-6,y0-6,x1+6,y1+14),(206,214,216),(248,250,250),(140,152,158),ol);d.rectangle((x0-1,y0-1,x1+1,y1+1),fill=ol);d.rectangle((x0,y0,x1,y1),fill=(6,18,22));d.rectangle((140,y1+15,156,152),fill=(150,162,168),outline=ol)
    for i,c in enumerate(((90,200,140),(240,190,80),(220,90,84))):d.rectangle((x0+4+i*9,y1+5,x0+9+i*9,y1+9),fill=c,outline=ol)
    im=np.array(I)
    # saline + potassium bags (drawn sculpted)
    def bag(cx,cy,w,h,pal,lab,col,lev):
        U=(X-cx)/w;V=(Y-cy)/h;r=(np.abs(U)**4+np.abs(V)**4)**.25;v=.55-.3*U-.18*V+.25*(np.abs(U+.55)<.1);liq=V>lev;v=np.where(liq,v-.16,v+.16);k=r<1;z=ramp(np.clip(v,0,.99),pal,.6);im[k]=z[k];im[(r>=1)&(r<1+1.4/w)]=(34,30,48);im[(np.abs(V-lev)<.6/h)&(r<.97)]=pal[-1]
        J=Image.fromarray(im);q=ImageDraw.Draw(J);q.rectangle((cx-w+3,cy-6,cx+w-3,cy+7),fill=(250,248,240),outline=(34,30,48));ptext(q,(cx+1,cy+1),lab,'silk.ttf',8,col,'mm');q.rectangle((cx-2,cy-h-7,cx+2,cy-h),fill=(230,236,240),outline=(34,30,48));q.rectangle((cx-2,cy+h,cx+2,cy+h+7),fill=(230,236,240),outline=(34,30,48));im[:]=np.array(J)
    bag(220,78,15,31,hx('5a9ab4 86c2d6 b4e0ea dcf4f6 ffffff'),'NaCl',(30,80,110),-.45);bag(262,74,14,27,hx('4a2796 7446c4 a077e8 cbb0fb f1e6ff'),'K+',(84,40,170),-.35)
    I=Image.fromarray(im);d=ImageDraw.Draw(I)
    # syringe pump
    x0,y0,x1,y1=PUMPB;panel(d,(x0,y0,x1,y1),(230,234,236),(255,255,255),(150,162,170),ol);panel(d,(x0+5,y0+24,x1-28,y1-8),(8,24,28),(8,24,28),(8,24,28),ol)
    for i in range(6):panel(d,(x1-24+(i%2)*10,y0+25+(i//2)*10,x1-16+(i%2)*10,y0+32+(i//2)*10),(176,188,196),(240,244,246),(120,134,142),ol)
    d.rectangle((x0+6,y0+6,x1-22,y0+18),fill=(220,240,240),outline=ol);d.rectangle((x0+7,y0+8,x0+38,y0+16),fill=(240,176,44));d.line((x0+7,y0+9,x0+38,y0+9),fill=(255,226,120));d.rectangle((x1-22,y0+9,x1-10,y0+14),fill=(150,162,170),outline=ol);d.rectangle((x1-10,y0+4,x1-7,y0+20),fill=(196,206,212),outline=ol)
    im=np.array(I)
    # bed / blanket
    top=268+10*np.sin(X/46+.6)+5*np.sin(X/19);
    a=Y>top;fold=np.zeros((H,W))
    for i,(x0,sl,am,wd) in enumerate(((20,.35,.30,16),(78,-.25,.26,12),(140,.12,.30,18),(206,-.4,.24,13),(262,.3,.30,17),(110,.6,.16,9),(30,-.5,.18,10))):
        q=(X-x0-sl*(Y-300)-10*np.sin(Y/37+i))/wd;fold+=am*np.exp(-q*q)-am*.9*np.exp(-(q-1.5)**2)
    v=.46+fold+.10*np.exp(-((Y-top)/9)**2)-.12*(Y-300)/220+.02*n;z=ramp(np.clip(v,0,.99),hx('04363a 07504f 0c6b66 14877f 23a598 55c9b8 a4ecdc'),.7);im[a]=z[a];im[np.abs(Y-top)<1]=(8,34,40)
    k=(Y>top+3)&(Y<top+5);im[k]=(190,246,232)
    ar,m=BK['hand'];oy=226;hh_=min(H-oy,m.shape[0]);ar,m=ar[:hh_],m[:hh_];ar,m=np.roll(ar,17,1),np.roll(m,17,1);m[:,:17]=False;sh=np.zeros((H,W),bool);sh[oy+8:oy+hh_,5:]=m[:hh_-8,:-5];sh&=a;im[sh]=(im[sh]*.42).astype(np.uint8)
    sub=im[oy:oy+hh_];sub[m]=ar[m]
    px=lambda a_,b_:(lambda q:(q[0]+17,q[1]+oy))(BK['hp'][min(BK['hp'],key=lambda k:(k[0]-a_)**2+(k[1]-b_)**2)])
    I=Image.fromarray(im);d=ImageDraw.Draw(I);tip,ent,hub,end=px(.0,.05),px(.2,0),px(.3,-.05),px(.45,-.1)
    q=np.array([px(.05,-.2),px(.4,-.25),px(.45,.1),px(.1,.15)]);ov=np.array(I).astype(float);mk=Image.new('1',(W,H));ImageDraw.Draw(mk).polygon([tuple(x) for x in q],fill=1);mk=np.array(mk);ov[mk]=ov[mk]*.42+np.array([236,246,248])*.58;I=Image.fromarray(ov.astype(np.uint8));d=ImageDraw.Draw(I);d.polygon([tuple(x) for x in q],outline=(150,120,116));c=q.mean(0);d.line([tuple(q[0]*.93+c*.07),tuple(q[1]*.93+c*.07)],fill=(255,255,255))
    d.line([tip,ent],fill=(130,150,176),width=2);d.line([ent,end],fill=(40,34,46),width=9);d.line([ent,hub],fill=(236,240,244),width=6);d.line([hub,end],fill=(64,150,214),width=7);d.line([(hub[0],hub[1]-2),(end[0],end[1]-2)],fill=(150,212,248),width=2)
    wg=[(hub[0]+a_,hub[1]+b_) for a_,b_ in((-4,-10),(4,-8),(5,8),(-3,10))];d.polygon(wg,fill=(64,150,214),outline=(40,34,46));d.line([wg[0],wg[1]],fill=(150,212,248))
    p2=end
    im=np.array(I);ln=np.concatenate([bez([p2,(p2[0]-26,p2[1]-14),(p2[0]-22,p2[1]-52),(p2[0]+26,p2[1]-44)],20),bez([(p2[0]+26,p2[1]-44),(p2[0]+84,p2[1]-34),(262,318),(246,262),(214,246),(220,228)],34)[1:]]);dd,_=polyd(X,Y,ln);im[dd<2.4]=(52,66,80);im[dd<1.5]=(226,240,244)
    return im,ln,px
def kclose():
    Y,X=np.mgrid[0:H,0:W].astype(float);a=np.full((H,W),.13);spine(a,X,Y,-6,20,H,2.3)
    for i in range(4):tubeden(a,X,Y,bez([(20,10+i*120),(120,-40+i*120),(290,10+i*124),(310,150+i*120)],18),12,.36)
    im=finish(a,21);A,M,d=BK['k1'];ox,oy=8,64;im[oy:oy+M.shape[0],ox:ox+M.shape[1]][M]=A[M];return im,(lambda p:(ox+p[0]*1.05,oy+p[1]*1.05)),d
if __name__=='__main__':
    b=bedside()[0];k=abdomen();c=chest();a,m=BK['heart'][10];c[38:38+420,15:285][m]=a[m];d=chest()*0+np.array([13,17,25],np.uint8);A,M,_=BK['k1'];d[70:70+M.shape[0],14:14+M.shape[1]][M]=A[M]
    s=np.concatenate([q[:480,15:285] for q in(b,k,c,d)],1);cv2.imwrite('s.png',cv2.resize(s[...,::-1],None,fx=2,fy=2,interpolation=0))
