"""painted places: his bedroom, the wallpaper behind the lamp, theatre, the scanner screen, the waiting room, the way in"""
from lamp import *
HERE='/home/claude/px/vid/twistedlamp/'
def pk(n):return pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
def ID_(im):I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';return I,d
def soft(k,r):return cv2.GaussianBlur(k.astype(np.float32),(0,0),r)
def star(cx,cy,r,rot=0,n=5,q=.45):return [(cx+(r if i%2==0 else r*q)*math.sin(rot+i*math.pi/n),cy-(r if i%2==0 else r*q)*math.cos(rot+i*math.pi/n)) for i in range(2*n)]
def paper(sc=1.,seed=1,p='1a1838 242250 302e68 3c3c7e 4a4c92 5c62a6'):
    """boy's wallpaper: stars and small planets"""
    v=.42+.10*noise(H,W,24,seed)+.05*noise(H,W,2,seed+1)+.05*(np.sin(X/sc*.42)>.86)-.10*Y/H;im=ramp(np.clip(v,0,.99),hx(p),.8);I,d=ID_(im);j=0
    for yy in np.arange(-10,H+40,46*sc):
        for xx in np.arange(-20+(j%2)*28*sc,W+30,56*sc):
            c=(126,130,196) if (j+int(xx))%3 else (206,176,110);q=(j*7+int(xx/9))%3
            if q==0:d.polygon(star(xx,yy,8*sc,.2),fill=c)
            elif q==1:
                d.ellipse((xx-5*sc,yy-5*sc,xx+5*sc,yy+5*sc),fill=(110,112,182));d.ellipse((xx-5*sc,yy-5*sc,xx+1*sc,yy+1*sc),fill=(150,150,214));d.line((xx-10*sc,yy+3*sc,xx+10*sc,yy-3*sc),fill=c,width=max(1,int(1.4*sc)))
            else:d.polygon(star(xx,yy,4*sc,0,4,.3),fill=c)
        j+=1
    return np.array(I)
def room():
    im=paper(.8);n=noise(H,W,2,8);n9=noise(H,W,12,9)
    # ceiling and cornice
    k=Y<26-.0*X;im[k]=ramp(np.clip(.62+.08*n9+.04*n,0,.99),hx('3a3850 56546e 76748e 9896ae b8b6c8'),.8)[k];im[(Y>=26)&(Y<34)]=ramp(np.clip(.9-.09*(Y-26),0,.99),hx('4a4864 76748e a8a6bc dcdae6'),.6)[(Y>=26)&(Y<34)];im[(Y>=34)&(Y<36)]=(16,14,32)
    I,d=ID_(im);ol=(14,10,24)
    # window with the moon and towers
    d.rectangle((14,78,92,196),fill=ol);d.rectangle((17,81,89,193),fill=(12,20,52));
    r=np.random.default_rng(3)
    for i in range(34):d.point((int(r.integers(19,88)),int(r.integers(83,150))),fill=(200,214,250))
    d.ellipse((58,92,78,112),fill=(250,240,206));d.ellipse((52,88,71,107),fill=(12,20,52))
    x=17
    for w,h in((9,34),(7,52),(10,28),(6,70),(9,40),(8,26),(11,46),(13,32)):
        d.rectangle((x,193-h,min(89,x+w),193),fill=(24,34,74))
        for yy in range(193-h+4,192,5):
            for xx in range(x+2,min(88,x+w-1),3):
                if r.random()<.45:d.point((xx,yy),fill=(255,214,130))
        x+=w
    d.rectangle((51,81,54,193),fill=(196,190,210));d.rectangle((17,134,89,137),fill=(196,190,210));d.rectangle((14,78,92,81),fill=(214,208,226));d.rectangle((10,194,96,201),fill=(214,208,226),outline=ol)
    # curtain
    for x0,x1 in((2,20),(86,106)):
        for x in range(x0,x1):v=.5+.4*math.sin(x*1.1);c=hx('5c1c34 8a2c48 b4485e d87a80')[int(v*3.9)];d.line((x,66,x+(1 if x%5 else 0),226+int(3*math.sin(x))),fill=tuple(int(q) for q in c))
    d.rectangle((0,62,110,66),fill=(214,170,80),outline=ol)
    # poster: rocket
    d.rectangle((118,120,168,196),fill=ol);d.rectangle((120,122,166,194),fill=(238,150,60));d.ellipse((128,164,158,206),fill=(250,214,130));d.rectangle((118,195,168,200),fill=(48,44,98));d.polygon([(143,128),(151,146),(151,170),(135,170),(135,146)],fill=(240,240,236),outline=ol);d.polygon([(135,160),(127,176),(135,172)],fill=(206,52,62),outline=ol);d.polygon([(151,160),(159,176),(151,172)],fill=(206,52,62),outline=ol);d.ellipse((139,146,147,154),fill=(70,150,210),outline=ol);d.polygon([(137,171),(149,171),(143,186)],fill=(255,240,170))
    # door, open, warm hall behind
    d.rectangle((204,108,300,420),fill=(222,216,226),outline=ol);d.rectangle((212,116,300,420),fill=(176,110,52));im=np.array(I);k=(X>=213)&(Y>=117)&(Y<420);v=.50+.40*np.exp(-(((X-262)/60)**2+((Y-190)/110)**2))+.05*n;im[k]=ramp(np.clip(v,0,.99),hx('6a3a24 9a5c34 cc8a48 ecb868 fce0a0 fff6d4'),.9)[k];im[k&(Y>396)]=(108,58,36)
    # floor boards
    k=Y>=404;pz=(Y-404)/116.;u=(X-150)/(1+pz*1.1);pl=np.floor(u/17+40);v=.46+.10*np.sin(pl*2.7)+.08*n9+.06*np.sin(Y*.9+3*np.sin(u*.3)+pl)-.12*pz;im[k]=ramp(np.clip(v,0,.99),hx('2a1420 4a2430 6e3a3c 92544a b6785e d4a07c'),.8)[k];im[k&((u/17+40)%1<.07)]=(26,12,22)
    k=(Y>=396)&(Y<404)&(X<204);im[k]=(206,200,220);im[(np.abs(Y-404)<1)&(X<204)]=ol
    k=((X-120)/116.)**2+((Y-478)/34.)**2<1;e=((X-120)/116.)**2+((Y-478)/34.)**2;v=.55+.25*np.sin(e*22)+.06*n;im[k]=ramp(np.clip(v,0,.99),hx('102a44 1c4c68 30788c 58a8ac a8dccc'),.8)[k];im[(np.abs(e-1)<.035)]=ol
    # bed
    I,d=ID_(im);d.rounded_rectangle((-20,262,20,430),8,fill=(140,84,48),outline=ol);d.rectangle((-10,350,214,424),fill=(116,66,40),outline=ol);im=np.array(I)
    k=(X<20)&(Y>262)&(Y<428);im[k]=ramp(np.clip(.5+.1*np.sin(X*.9)+.1*n9-.0*Y,0,.99),hx('4a2418 74402a a0643c c88e58 e8bc84'),.8)[k];im[(X<21)&(X>18)&(Y>262)&(Y<430)]=ol
    top=338+4*np.sin(X/22.)+2*np.sin(X/7.);k=(X<216+3*np.sin(Y/9.))&(Y>top)&(Y<414+3*np.sin(X/11.))&(X>8);fo=.5+.17*np.sin(X/9.+Y/26.+1.2*np.sin(Y/17.))+.10*np.sin(X/23.-Y/14.)+.04*n+.22*(Y<top+22)-.16*(Y>388);im[k]=ramp(np.clip(fo,0,.99),hx('5a1c10 8e3416 c25a22 e6863a f8b466 ffe0a8'),.8)[k];e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=ol
    k2=k&(((X+Y*.3)%44)<9)&(np.abs(Y-top-40)<200);im[k2]=np.clip(im[k2]*.55+np.array([250,240,214])*.45,0,255)
    # pillow
    q=np.abs((X-42)/38.)**3+np.abs((Y-326)/22.)**3;k=q<1;im[k]=ramp(np.clip(.62-.006*(X-42)-.012*(Y-326)+.05*n9+.03*n,0,.99),hx('5a6086 8a92b4 b8c0d8 dce2ee f8faff'),.8)[k];im[(q>=1)&(q<1.12)]=ol
    # school bag, ball
    I,d=ID_(im);d.ellipse((196,440,236,480),fill=(236,236,240),outline=ol,width=2);d.polygon(star(216,460,8,.1),fill=(30,30,52));[d.line((216+9*math.sin(a),460-9*math.cos(a),216+19*math.sin(a),460-19*math.cos(a)),fill=(30,30,52),width=2) for a in np.arange(5)*1.2566+.1];im=np.array(I);k=((X-216)**2+(Y-460)**2<19**2)&((X-211)**2+(Y-455)**2>17**2);im[k]=(im[k]*.68).astype(np.uint8);return im
def split_light(im,cx,cy):
    """lamp-lit and dark versions of a room"""
    a=im.astype(float);D=np.hypot((X-cx)*.95,(Y-cy)*.62);cone=np.clip(1.16-np.maximum(0,np.abs(X-cx)-40-(Y-cy)*.75)/70,.40,1.16)*s3(Y,cy-70,cy+30)+.55*(1-s3(Y,cy-70,cy+30));L=np.clip(cone*(1.18-D/520),.36,1.2);L=np.floor(L*9+BB*.9+.5)/9;lit=np.clip(a*L[...,None]*np.array([1.16,1.0,.76])+np.array([14,8,0])*L[...,None],0,255);g=a.mean(-1,keepdims=True);dk=np.clip((a*.55+g*.45)*np.array([.26,.32,.56]),0,255);return lit.astype(np.uint8),dk.astype(np.uint8)
def blend(l,d,k):k=cl(k);return l if k>=.99 else d if k<=.01 else np.clip(d+(l.astype(int)-d)*np.clip(np.floor(k*10+BB*.9+.5)/10,0,1)[...,None],0,255).astype(np.uint8)
def wallbg():
    im=paper(1.7,4);n9=noise(H,W,12,9);k=Y<30;im[k]=ramp(np.clip(.62+.08*n9,0,.99),hx('3a3850 56546e 76748e 9896ae b8b6c8'),.8)[k];k=(Y>=30)&(Y<42);im[k]=ramp(np.clip(.95-.06*(Y-30)-.3*(np.abs(Y-37)<1),0,.99),hx('4a4864 76748e a8a6bc dcdae6'),.6)[k];im[(Y>=42)&(Y<45)]=(16,14,32);return im
def anat(seed=3):
    """dark plate for the isolated anatomy"""
    v=.22+.10*noise(H,W,30,seed)+.36*np.exp(-(((X-150)/120)**2+((Y-260)/190)**2));im=ramp(np.clip(v,0,.99),hx('030c10 06181e 0b2830 123c44 1c545a 2c7070'),.95);k=((X.astype(int)%30==0)&(Y.astype(int)%4<2))|((Y.astype(int)%30==0)&(X.astype(int)%4<2));im[k]=np.clip(im[k].astype(int)+[10,24,26],0,255);return im
def theatre():
    v=.36+.08*noise(H,W,22,4)+.42*np.exp(-(((X-150)/100)**2+((Y-300)/170)**2));im=ramp(np.clip(v,0,.99),hx('04181a 0a2e30 124a4a 1e6a66 349088 5cb8aa'),.9);g=((X%38)<1.2)|((Y%38)<1.2);im[g]=(im[g]*.62).astype(np.uint8);g=((X%38)>=1.2)&((X%38)<2.4);im[g]=np.clip(im[g]*1.18+4,0,255);return im
def orlight(im,x,y,on=1.,r=62):
    """ceiling theatre lamp with seven bulbs"""
    ol=(8,14,20);cv2.line(im,(x,-5),(x,y-10),ol,11);cv2.line(im,(x,-5),(x,y-10),(170,186,194),7);cv2.line(im,(x-2,-5),(x-2,y-10),(232,240,244),2)
    if on>.05:
        k=(Y>y)&(np.abs(X-x)<r*.8+(Y-y)*.42)&(RIM<.30*on*np.clip(1-(Y-y)/430,0,1));im[k]=np.clip(im[k]*.55+np.array([232,255,240])*.45,0,255)
    q=((X-x)/r)**2+((Y-y)/(r*.36))**2;im[q<1.10]=ol;k=q<1;im[k]=ramp(np.clip(.62-.4*(X-x)/r*.6-.3*(Y-y)/(r*.36)*.5,0,.99),hx('3a4a54 647884 92a6b0 bccad0 e2ecee'),.8)[k];k=((X-x)/(r-7))**2+((Y-y-2)/(r*.36-5))**2<1;im[k]=(40,58,66)
    for i in range(7):
        a=i*2*math.pi/6;bx,by=(x,y+2) if i==6 else (x+math.cos(a)*r*.60,y+2+math.sin(a)*r*.20);c=(255,255,236) if on>.3 else (86,104,110);cv2.ellipse(im,(int(bx),int(by)),(12,5),0,0,360,ol,-1);cv2.ellipse(im,(int(bx),int(by)),(10,4),0,0,360,c,-1)
        if on>.3:cv2.ellipse(im,(int(bx),int(by)),(14,7),0,0,360,(200,240,220),1)
def waiting():
    n=noise(H,W,2,8);n9=noise(H,W,14,9);v=.55+.08*n9+.03*n-.12*(X/W)+.10*np.exp(-((Y-60)/60.)**2);im=ramp(np.clip(v,0,.99),hx('3a4a3a 566a50 788e68 9cb086 c0d0a6 e0eccc'),.85);k=Y>262;im[k]=ramp(np.clip(v-.10,0,.99),hx('1c3a40 2a5458 3e7272 5c928c 84b4a8'),.85)[k];im[(Y>258)&(Y<264)]=(232,236,220);im[(Y>264)&(Y<266)]=(14,20,24)
    k=Y>408;yq=np.maximum(Y-408,0);u=(X-150)/(1+yq/140.);t=(np.floor(u/26+50)+np.floor(np.log(1+yq/30.)*5))%2;im[k]=ramp(np.clip(.42+.2*t+.05*n9+.03*n,0,.99),hx('2e3440 4c5462 727c88 9ca6ac c8d0d0'),.8)[k];im[(Y>404)&(Y<409)]=(20,24,30)
    I,d=ID_(im);ol=(12,14,22)
    for x in(-52,46,144,242):                 # a row of empty seats
        d.rounded_rectangle((x+4,276,x+88,352),9,fill=(200,92,40),outline=ol,width=2);d.rounded_rectangle((x+9,281,x+83,300),6,fill=(236,136,70));d.rectangle((x+10,404,x+15,446),fill=(120,130,142),outline=ol);d.rectangle((x+76,404,x+81,446),fill=(120,130,142),outline=ol);d.rounded_rectangle((x,352,x+92,378),7,fill=(222,112,50),outline=ol,width=2);d.rectangle((x+5,355,x+87,359),fill=(250,170,100))
    d.rectangle((-5,378,305,388),fill=(96,106,120),outline=ol);d.rectangle((-5,379,305,381),fill=(170,180,190));return np.array(I)
def wallclock(im,x,y,r,h):
    """h in hours"""
    ol=(12,14,22);cv2.circle(im,(x+3,y+4),r+3,(20,30,30),-1);cv2.circle(im,(x,y),r+3,ol,-1);cv2.circle(im,(x,y),r+1,(196,60,56),-1);cv2.circle(im,(x,y),r-4,(246,241,226),-1)
    for i in range(12):a=i*math.pi/6;p=lambda q:(int(round(x+math.sin(a)*q)),int(round(y-math.cos(a)*q)));cv2.line(im,p(r-7),p(r-11 if i%3 else r-14),ol,2)
    for L,a,w,c in((r*.45,h*math.pi/6,5,ol),(r*.68,h*2*math.pi,3,ol)):cv2.line(im,(x,y),(int(round(x+math.sin(a)*L)),int(round(y-math.cos(a)*L))),c,w)
    cv2.circle(im,(x,y),4,(196,60,56),-1)
def entrance():
    """the way in, at night"""
    n=noise(H,W,2,8);n9=noise(H,W,20,9);im=ramp(np.clip(.35+.12*n9+.03*n+.3*(Y/300.),0,.99),hx('050818 0a1030 121c48 1e2e62 30487e'),.9);r=np.random.default_rng(2)
    for i in range(70):im[int(r.integers(4,150)),int(r.integers(0,W))]=(190,204,240)
    I,d=ID_(im);ol=(8,8,18);d.rectangle((18,120,282,400),fill=(74,88,122),outline=ol);
    for yy in range(132,196,30):
        for xx in range(28,270,32):d.rectangle((xx,yy,xx+20,yy+18),fill=(255,216,130) if r.random()<.45 else (38,50,88),outline=ol)
    d.rectangle((18,120,282,124),fill=(140,156,190));im=np.array(I);k=(Y>400);im[k]=ramp(np.clip(.36+.06*n9+.04*n+.5*np.exp(-((X-150)/ (40+np.maximum(Y-400,0)*.8))**2)*np.clip(1.1-(Y-400)/150,0,1),0,.99),hx('0c0e1c 1c2034 343a50 5c5c68 a08c74 e6c894'),.9)[k]
    I,d=ID_(im);d.rectangle((58,204,242,250),fill=ol);d.rectangle((61,207,239,247),fill=(206,34,46));d.rectangle((61,207,239,210),fill=(255,110,104));d.rectangle((50,250,250,262),fill=(160,174,200),outline=ol);d.rectangle((84,262,216,402),fill=(255,232,170),outline=ol,width=2);d.rectangle((148,262,152,402),fill=(90,104,130))
    for x in(84,152):d.rectangle((x+5,268,x+58,396),fill=(255,246,210));d.rectangle((x+5,340,x+58,396),fill=(246,214,150))
    for x in(56,232):d.rectangle((x,262,x+10,402),fill=(130,144,176),outline=ol)
    im=np.array(I);txt(im,(150,228),'EMERGENCY',VT(48),(255,250,240),'mm',(90,8,20));return im
def mother():
    """in a long plum robe, facing left"""
    o=[];P=hx('1a0c26 2e163e 44225a 5c3278 764a94 9268ae b08cc6 d0b4de ecdcf2');HJ_=hx('4a2c10 74481a 9e6c2a c49444 e0b86a f2d698 fff0cc')
    for a,m in pickle.load(open('/home/claude/px/vid/pe/a/body.pkl','rb'))['st'][2:]:
        a,m=a[:,::-1].copy(),m[:,::-1].copy();h,w=m.shape;q=a.astype(int);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=(a@np.array([.3,.59,.11]))/255.;yy,xx=np.mgrid[0:h,0:w];blu=m&(q[...,2]>q[...,0]+8);pk_=m&(q[...,0]>q[...,1]*1.45)&(q[...,2]>q[...,1]*1.12)&(yy<150)
        ys=[y for y in range(h) if m[y].any()];hem=236;L=np.array([[np.nonzero(m[y])[0].min(),np.nonzero(m[y])[0].max()] for y in range(hem,365)]);x0=np.nonzero(blu[hem-30])[0].min();x1=np.nonzero(blu[hem-30])[0].max()
        kk=blu&(yy<hem);a[kk]=P[np.clip(np.floor(np.clip(g*1.05-.05,0,.99)*9+bb*.8),0,8).astype(int)][kk]
        for y in range(150,378):
            u=(y-150)/228.;a0=lp(x0+2,x0-8,u)+1.5*math.sin(y*.07);a1=lp(x1-2,x1+6,u);r=np.arange(int(a0),int(a1)+1);t_=(r-a0)/(a1-a0);v=.60-.42*t_+.16*np.sin(t_*17+y*.012+math.sin(y*.03))*(.35+.65*u);k=(~m[y,r])|(blu[y,r]&(bb[y,r]+.5<(y-196)/44.)) if y<hem else np.ones(len(r),bool);r2=r[k];a[y,r2]=P[np.clip(np.floor(np.clip(v[k],0,.99)*9+bb[y,r2]*.8),0,8).astype(int)];m[y,r2]=True;m[y,:max(0,int(a0))]=False if y>hem else m[y,:max(0,int(a0))]
            if y>hem:m[y,int(a1)+1:]=False
            a[y,int(a0)]=a[y,int(a1)]=(14,6,22)
        a[377:379][m[377:379]]=(14,6,22);a[pk_]=HJ_[np.clip(np.floor(np.clip(g*1.35,0,.99)*7+bb*.8),0,6).astype(int)][pk_];o.append(dict(im=a,m=m))
    return o
if __name__=='__main__':
    R=room();l,d=split_light(R,120,118);im=l.copy();B=Buf();cable(B,(120,20,0),(120,62,0),0,.75);c=lamp(B,(120,62,0),0.,1.,.78);B.draw(im,7);rose(im,120,18,.7);glow(im,c,1,60)
    mo=mother();put(im,mo[3]['im'],mo[3]['m'],262,276,.80);f=pk('fold');put(im,f[0]['im'],f[0]['m'],128,322,.80);wt=waiting();wallclock(wt,210,120,44,4.2)
    th=theatre();orlight(th,150,60)
    cv2.imwrite('/tmp/sc.png',np.concatenate([im,blend(l,d,.0),wallbg(),anat(),th,wt,entrance()],1)[...,::-1])
