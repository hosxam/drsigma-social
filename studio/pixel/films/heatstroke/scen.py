from kit import *
HERE='/home/claude/px/vid/heatstroke/'
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
SAND=hx('3e2410 5c3818 7c5026 9c6a36 bc8848 d4a45e e8c07c f6d89c fff0c4')
CONC=hx('2c2a30 45424a 5e5a62 78747a 928e92 aca8a8 c6c2be dedad4 f2efe8')
def site(shade=False):
    r=np.random.default_rng(3);SX,SY=226,86
    d=np.hypot(X_-SX,Y_-SY);v=.30+.62*np.exp(-(d/120)**1.3)+.22*np.clip(Y_/330,0,1)+.03*noise(H,W,9,4,3)
    im=ramp(np.clip(v,0,.99),hx('3f86a8 5ea2b8 84bcc4 aed2c8 d4e0c2 f0e6b4 fdeeb0 fff6cc fffdf0'),.9)
    I,d=ID_(im);ol=(70,62,64)
    # far towers in haze
    for x,w,h,c in((-6,30,150,0),(20,20,196,1),(44,26,120,0),(92,18,170,1),(112,30,128,0),(150,16,210,1),(168,26,140,0),(206,20,176,1),(230,30,116,0),(264,22,186,1),(284,30,130,0)):
        f=[(166,184,176),(148,170,168)][c];y0=338-h;d.rectangle((x,y0,x+w,340),fill=f);d.rectangle((x,y0,x+3,340),fill=tuple(min(255,q+26) for q in f));d.polygon([(x+w//2-2,y0),(x+w//2,y0-16),(x+w//2+2,y0)],fill=f) if c else 0
        for yy in range(y0+6,336,6):d.line((x+5,yy,x+w-3,yy),fill=tuple(q-18 for q in f))
    # tower crane
    Y1,Y2,Yh=(214,160,30),(250,206,80),(110,74,16)
    for s in range(0,250,10):d.line((116,90+s,126,100+s),fill=Yh);d.line((126,90+s,116,100+s),fill=Yh)
    d.rectangle((115,88,117,340),fill=Y1);d.rectangle((125,88,127,340),fill=Yh);d.line((115,88,115,340),fill=Y2)
    d.line((60,92,246,76),fill=Yh,width=5);d.line((60,91,246,75),fill=Y1,width=3)
    for q in range(0,180,9):d.line((62+q,96-q*.086,66+q,88-q*.086),fill=Yh)
    d.line((121,60,64,91),fill=Yh);d.line((121,60,236,76),fill=Yh);d.polygon([(114,90),(121,58),(128,90)],fill=Y1,outline=Yh);d.rectangle((62,92,80,106),fill=(120,112,112),outline=ol);d.rectangle((127,92,139,106),fill=(230,236,236),outline=ol);d.line((212,80,212,150),fill=Yh);d.rectangle((206,150,218,156),fill=(120,112,112))
    # concrete frame building, left
    im=np.array(I)
    def slab(x0,y0,x1,y1,l,seed=0):
        k=(X_>=x0)&(X_<x1)&(Y_>=y0)&(Y_<y1);n=noise(H,W,2,seed+5);im[k]=ramp(np.clip(l+.05*n+.10*((Y_-y0)<3)-.12*((y1-Y_)<3),0,.99),CONC,.8)[k];im[(k)&((X_<x0+1)|(X_>=x1-1)|(Y_<y0+1)|(Y_>=y1-1))]=(52,44,48)
    k=(X_<104)&(Y_>132)&(Y_<346);im[k]=ramp(np.clip(.20+.05*noise(H,W,5,8)+.0008*X_,0,.99),hx('2a2228 3a3036 4c4046 62545a'),.8)[k]
    for f in range(4):
        y=134+f*54
        for x in(2,34,66,96):slab(x,y,x+9,y+54,.62,f)
        slab(-4,y,110,y+9,.80,f)
    I,d=ID_(im)
    for x in(6,38,70,100):
        for q in(0,3,6):d.line((x+q,134,x+q+(q-3)*.4,114),fill=(120,60,34))
    for f in range(4):                 # scaffold
        y=150+f*54;d.line((0,y,112,y),fill=(60,70,84),width=3);d.line((0,y-1,112,y-1),fill=(170,186,200));d.line((16,y+54,48,y),fill=(110,124,140));d.line((80,y+54,48,y),fill=(110,124,140));d.rectangle((0,y+16,108,y+19),fill=(158,112,62),outline=(70,44,24))
    for x in(16,48,80,110):d.line((x,120,x,346),fill=(60,70,84),width=3);d.line((x-1,120,x-1,346),fill=(178,192,206))
    d.polygon([(52,190),(78,190),(78,240),(52,236)],fill=(38,120,110),outline=(16,50,50));[d.line((52+q,190,52+q,238),fill=(60,160,144)) for q in(5,13,21)]
    # hoarding fence
    for x in range(104,300,28):
        d.rectangle((x,296,x+27,346),fill=(66,120,142),outline=(30,56,72));d.line((x+1,297,x+26,297),fill=(140,190,204));[d.line((x+q,300,x+q,344),fill=(48,96,118)) for q in(7,14,21)]
    d.rectangle((104,316,300,324),fill=(236,226,200));[d.polygon([(x,316),(x+8,316),(x+2,324),(x-6,324)],fill=(214,70,40)) for x in range(108,300,16)]
    im=np.array(I)
    # ground
    g=np.clip((Y_-342)/178,0,1);v=.70-.22*g+.09*noise(H,W,2,11,4)+.10*noise(H,W,12,12,5)+.05*np.sin(Y_*.5+3*noise(H,W,20,13));k=Y_>342+2*np.sin(X_/19);im[k]=ramp(np.clip(v,0,.99),SAND,.9)[k]
    for i in range(150):
        x,y=r.integers(0,W),int(346+170*r.random()**.8);s=1+int((y-340)/70*r.random()*1.6);im[y:y+s,x:x+s+1]=(94,60,32);im[max(0,y-1):y,x:x+s]=(255,236,188)
    I,d=ID_(im)
    for a,b in(((180,520),(150,346)),((250,520),(186,346))):      # tyre tracks
        for q in np.linspace(0,1,34):x=lp(b[0],a[0],q);y=lp(b[1],a[1],q);w=3+9*q;d.line((x-w,y,x+w,y+2),fill=(132,88,44))
    im=np.array(I)
    # cement bags / blocks right
    for i,(x,y,w,h) in enumerate(((236,340,38,18),(256,322,38,18),(272,340,40,18))):slab(x,y,x+w,y+h,.66,i+9)
    I,d=ID_(im);d.polygon([(214,362),(224,326),(228,326),(238,362)],fill=(226,84,30),outline=(80,24,12));d.polygon([(219,346),(222,336),(230,336),(233,346)],fill=(246,240,226));d.rectangle((208,361,244,366),fill=(190,62,22),outline=(80,24,12));d.line((224,327,217,361),fill=(255,150,90))
    im=np.array(I)
    if shade:      # under a tarp: cool light, sun outside
        s=np.clip(im.astype(float)*np.array([.50,.62,.80])+np.array([0,6,18]),0,255).astype(np.uint8);k=(Y_>30+10*np.sin(X_/34))|(Y_<0);m=(Y_>358+6*np.sin(X_/40));b=(np.tile(B8+.5,(66,38))[:H,:W]<ss_arr(Y_,300,370));im2=im.copy();im2=np.clip(im*.82,0,255).astype(np.uint8);im2[b]=s[b];im=im2
        q=36+9*np.abs(np.sin(X_/27));k=Y_<q;fold=.5+.22*np.sin(X_/9+1)+.25*np.cos(X_/27)-.004*Y_+.03*noise(H,W,1.5,3);im[k]=ramp(np.clip(fold,0,.99),hx('0c2c4c 14406a 1f5a8c 2e78ac 4c98c6 7cbadc b4dcf0'),.9)[k];im[(Y_>=q)&(Y_<q+2)]=(10,24,44)
        I,d=ID_(im)
        for x in(8,286):d.rectangle((x,40,x+6,420),fill=(40,48,60));d.rectangle((x+1,40,x+3,420),fill=(150,166,180))
        im=np.array(I)
    return im
def ss_arr(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def ambulance():
    """rgb + mask, faces left, 190 x 120"""
    im=np.zeros((130,200,3),np.uint8);im[:]=(1,2,3);I,d=ID_(im);ol=(24,26,38)
    d.polygon([(52,14),(196,14),(196,104),(8,104),(8,72),(30,64)],fill=(238,240,240),outline=ol);d.polygon([(54,16),(194,16),(194,24),(50,24)],fill=(255,255,255))
    d.polygon([(34,64),(54,26),(84,26),(84,64)],fill=(60,96,120),outline=ol);d.polygon([(42,60),(58,30),(66,30),(50,60)],fill=(150,200,214))
    d.rectangle((92,30,150,56),fill=(60,96,120),outline=ol);d.polygon([(98,54),(108,32),(116,32),(106,54)],fill=(150,200,214))
    d.rectangle((8,74,196,86),fill=(214,44,50));[d.polygon([(x,74),(x+9,74),(x+3,86),(x-6,86)],fill=(250,214,70)) for x in range(14,196,18)]
    d.line((88,24,88,104),fill=(150,160,170));d.line((154,24,154,104),fill=(150,160,170));d.rectangle((94,62,102,65),fill=ol);d.rectangle((8,88,196,104),fill=(200,206,212));d.rectangle((4,96,20,106),fill=(60,64,76),outline=ol);d.rectangle((8,78,16,86),fill=(255,240,170),outline=ol)
    c=(174,42);d.ellipse((c[0]-13,c[1]-13,c[0]+13,c[1]+13),fill=(255,255,255),outline=(40,80,170));d.ellipse((c[0]-11,c[1]-11,c[0]+11,c[1]+11),outline=(40,80,170))
    for g in(90,30,150):gg=math.radians(g);d.line((c[0]-9*math.cos(gg),c[1]-9*math.sin(gg),c[0]+9*math.cos(gg),c[1]+9*math.sin(gg)),fill=(40,90,190),width=5)
    for x in(44,160):d.ellipse((x-17,88,x+17,122),fill=(22,22,30));d.ellipse((x-10,95,x+10,115),fill=(150,158,168),outline=ol);d.ellipse((x-4,101,x+4,109),fill=(70,76,88))
    d.rectangle((76,6,120,14),fill=(50,60,80),outline=ol);im=np.array(I);return im,(im!=(1,2,3)).any(-1)
def tablet(im,x,y,r,tl=.55,rot=0.,cr=0):
    """round white tablet: tl = squash (1 = facing us), thickness follows"""
    th=r*.42*math.sqrt(max(0,1-tl*tl));c,s=math.cos(rot),math.sin(rot);U=(X_-x)*c+(Y_-y)*s;V=-(X_-x)*s+(Y_-y)*c;ry=max(2,r*tl)
    e=lambda dv,g:((U/(r+g))**2+((V-dv)/(ry+g))**2)<1
    body=e(0,0)|e(th,0)|((np.abs(U)<r)&(V>0)&(V<th));o=e(0,1.5)|e(th,1.5)|((np.abs(U)<r+1.5)&(V>0)&(V<th));im[o]=(26,26,40)
    p=hx('5c6680 8490a8 a8b4c6 c8d2de e2e8ee f4f6f8 ffffff');v=.72-.45*(U/r)-.1*(V/r);im[body]=ramp(np.clip(v,0,.99),p,.7)[body]
    f=e(0,0);v=.80-.16*(U/r)-.16*(V/ry);rr=(U/r)**2+(V/ry)**2;v=v-.28*((rr>.74)&(rr<.84))+.12*(rr>.86)-.38*(np.abs(U)<max(1.2,r*.05))+.2*((U>r*.05)&(U<r*.12));im[f]=ramp(np.clip(v,0,.99),p,.6)[f];return o
ICE=hx('1c5f92 2f86ba 58b0d8 8ed2ec bfe8f6 e4f7fd ffffff')
def ice(im,x,y,s,rot=0.,seed=0):
    """clear ice block, three lit faces"""
    c,sn=math.cos(rot),math.sin(rot);R=lambda a,b:(int(round(x+(a*c-b*sn)*s)),int(round(y+(a*sn+b*c)*s)));A=[(-1,-.45),(0,-.9),(1,-.45),(0,0)];L=[(-1,-.45),(0,0),(0,1.0),(-1,.55)];Q=[(0,0),(1,-.45),(1,.55),(0,1.0)]
    k=np.zeros((H,W),np.uint8);n=.05*noise_c(seed)
    for pts,l in((A,.86),(L,.58),(Q,.34)):
        k[:]=0;q=np.array([R(*p) for p in pts],np.int32);cv2.fillPoly(k,[q],1);m=k>0;im[m]=ramp(np.clip(l+n[:H,:W]+.12*np.sin((X_+Y_)*6/s),0,.99),ICE,.8)[m]
    for pts in(A,L,Q):cv2.polylines(im,[np.array([R(*p) for p in pts],np.int32)],True,(226,248,255),1)
    cv2.polylines(im,[np.array([R(*p) for p in((-1,-.45),(0,-.9),(1,-.45),(1,.55),(0,1.),(-1,.55))],np.int32)],True,(12,44,78),1 if s<16 else 2)
    if s>10:cv2.line(im,R(-.8,-.2),R(-.8,.35),(255,255,255),max(1,int(s/14)));cv2.line(im,R(-.62,-.1),R(-.62,.12),(255,255,255),1);cv2.circle(im,R(.45,.3),max(1,int(s*.08)),(200,238,250),1);cv2.circle(im,R(-.35,.5),max(1,int(s*.06)),(240,252,255),1)
_N={}
def noise_c(s):
    if s not in _N:_N[s]=noise(H,W,3,s+40)
    return _N[s]
def tub():
    """front half of a steel stock tank; returns (back layer rgb,mask) (front layer rgb,mask); water ellipse centre (150,306) rx 128 ry 40"""
    cx,cy=150,306;E=lambda rx,ry,dy=0:((X_-cx)/rx)**2+((Y_-cy-dy)/ry)**2;ol=(20,24,38);ST_=hx('1c2434 33405a 50627e 7488a2 9cb0c4 c4d4e0 e8f1f6 ffffff')
    a=np.zeros((H,W,3),np.uint8);k=E(142,50)<1;ang=np.arctan2((Y_-cy)/50,(X_-cx)/142);a[k]=ramp(np.clip(.62-.30*np.cos(ang+2.2)+.05*noise(H,W,2,3),0,.99),ST_,.7)[k];o=(E(142,50)<1.03)&~k;a[o]=ol;inn=E(133,43)<1;a[inn]=(18,44,70)
    f=np.zeros((H,W,3),np.uint8);side=(np.abs(X_-cx)<140*(1-.0004*(Y_-cy)))&(Y_>cy)&(E(142,50)>1)&(((X_-cx)/136)**2+((Y_-452)/42)**2<1|(Y_<452) if False else ((Y_<452)|(((X_-cx)/134)**2+((Y_-452)/44)**2<1)))
    u=(X_-cx)/140;v=.60-.42*u-.25*u*u+.10*np.sin(Y_*.42+0)*(np.abs(Y_-386)<52)+.04*noise(H,W,1.4,8,6)-.0009*(Y_-300);f[side]=ramp(np.clip(v,0,.99),ST_,.8)[side]
    for y in(338,434):
        b=side&(np.abs(Y_-(y+42*np.sqrt(np.clip(1-u*u,0,1))-0*40)+12)<3);f[b]=ramp(np.clip(v+.2,0,.99),ST_,.6)[b]
    eo=side&~(cv2.erode(side.astype(np.uint8),np.ones((3,3)))>0);f[eo]=ol
    rim=(E(142,50)<1)&(E(133,43)>=1)&(Y_>cy-4);fm=side|rim;f[rim]=a[rim];ro=(E(142,50)>=1)&(E(142,50)<1.035)&(Y_>cy);f[ro]=ol;return (a,(E(142,50)<1.03)),(f,fm|ro)
def fan_static():
    im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);I,d=ID_(im);ol=(20,24,38)
    d.rectangle((243,250,251,428),fill=(196,206,214),outline=ol);d.rectangle((245,250,246,428),fill=(250,252,252));d.ellipse((214,418,280,440),fill=(70,82,104),outline=ol);d.ellipse((220,419,274,432),fill=(110,126,152));d.rectangle((244,196,276,220),fill=(70,82,104),outline=ol);d.rectangle((246,198,274,203),fill=(120,138,164));im=np.array(I);return im,(im!=(1,2,3)).any(-1)
def fan(im,t,on=1.):
    a,m=FANS;im[m]=a[m];cx,cy,rx,ry=236,206,30,58;k=((X_-cx)/rx)**2+((Y_-cy)/ry)**2;U=(X_-cx)/rx;V=(Y_-cy)/ry;th=np.arctan2(V,U);r=np.sqrt(k);q=k<1;im[q]=(im[q]*.35+np.array([20,30,46])*.65).astype(np.uint8)
    b=(np.sin(3*(th+r*.9)-t*31*on)>.15)&(r>.16)&(r<.90);im[b]=ramp(np.clip(.62-.3*U-.2*V,0,.99),hx('1f4f78 2f74a4 4e9ac8 86c2e2 c4e6f4'),.7)[b]
    for g in np.linspace(0,np.pi,9)[:-1]:c,s=math.cos(g),math.sin(g);cv2.line(im,(int(cx-c*rx),int(cy-s*ry)),(int(cx+c*rx),int(cy+s*ry)),(206,216,224),1)
    for g in(.35,.62,.86):cv2.ellipse(im,(cx,cy),(int(rx*g),int(ry*g)),0,0,360,(206,216,224),1)
    cv2.ellipse(im,(cx,cy),(rx,ry),0,0,360,(20,24,38),5);cv2.ellipse(im,(cx,cy),(rx,ry),0,0,360,(232,238,242),2);cv2.ellipse(im,(cx,cy),(6,11),0,0,360,(20,24,38),-1);cv2.ellipse(im,(cx-1,cy-1),(4,8),0,0,360,(226,70,60),-1)
FANS=fan_static()
import copy
def dialbase(R=74):
    """thermostat dial, centre (150,250): cool zone lower left, NORMAL top left, HIGH right"""
    im=np.zeros((H,W,3),np.uint8);cx,cy=150,250;r=np.hypot(X_-cx,Y_-cy);a=np.degrees(np.arctan2(Y_-cy,X_-cx));ME=hx('1a1e2c 343c50 56627a 8290a6 b0bccc dce4ec ffffff');l=.5-.42*np.cos(np.radians(a-45));m=r<R+13
    im[m]=ramp(np.clip(l,0,.99),ME,.8)[m];k=(r<R+7)&(r>R+3);im[k]=ramp(np.clip(1-l,0,.99),ME,.8)[k];im[(r<R+15)&(r>=R+13)]=(14,12,22);im[(r<R+3)&(r>R)]=(14,12,22);k=r<=R;im[k]=ramp(np.clip(.72-.10*(X_-cx+Y_-cy)/R+.02*noise(H,W,1.2,4),0,.99),hx('a89c80 c4b898 ded2b2 eee6cc faf4e2 fffcf0'),.7)[k]
    q=(a+210)%360/240;arc=(r<R-7)&(r>R-23)&(((a+210)%360)<240);im[arc]=ramp(np.clip(q,0,.99),hx('2a6fc0 3f9ad8 4cc2b0 58c878 a8d060 f0d048 f8a030 f06a28 dc3830 a81830'),1.)[arc];e=((np.abs(r-(R-7))<.8)|(np.abs(r-(R-23))<.8))&(((a+212)%360)<244);im[e]=(40,32,40)
    for i in range(25):
        g=math.radians(-210+i*10);r1=R-26 if i%3 else R-31;cv2.line(im,(int(cx+math.cos(g)*(R-24)),int(cy+math.sin(g)*(R-24))),(int(cx+math.cos(g)*r1),int(cy+math.sin(g)*r1)),(60,50,56),1 if i%3 else 2)
    return im,(r<R+15)
NRM,HI=-124,-18      # needle angles (deg)
def dial(im,cx,cy,ang,sc=1.,glow=None):
    a,m=DIAL;b=a.copy();g=math.radians(ang);c,s=math.cos(g),math.sin(g);o=(150,250);P_1=lambda u,w:(int(round(o[0]+c*u-s*w)),int(round(o[1]+s*u+c*w)))
    n=math.radians(NRM);nx,ny=o[0]+math.cos(n)*82,o[1]+math.sin(n)*82;cv2.circle(b,(int(nx),int(ny)),6,(14,12,22),-1);cv2.circle(b,(int(nx),int(ny)),4,(70,230,130),-1);b[int(ny)-2:int(ny),int(nx)-2:int(nx)]=(230,255,236)
    for off,col in((3,(150,136,120)),(0,None)):
        q=np.array([P_1(-16,-5),P_1(60,-1.5),P_1(66,0),P_1(60,1.5),P_1(-16,5)])+off;cv2.fillPoly(b,[q.astype(np.int32)],col or (200,36,40))
        if col is None:cv2.fillPoly(b,[np.array([P_1(-16,-5),P_1(60,-1.5),P_1(66,0),P_1(-16,0)],np.int32)],(248,92,72));cv2.polylines(b,[q.astype(np.int32)],True,(50,8,16),1)
    cv2.circle(b,o,13,(14,12,22),-1);k=(X_-o[0])**2+(Y_-o[1])**2<11.5**2;b[k]=ramp(np.clip(.6-.03*(X_-o[0])-.03*(Y_-o[1]),0,.99),hx('343c50 56627a 8290a6 b0bccc dce4ec ffffff'),.6)[k];return put(im,b,m,cx,cy+10*sc,sc)
DIAL=dialbase()
BL=np.array
def flare(im,t,x,y,rad=26):
    """white sun with turning rays"""
    a=np.arctan2(Y_-y,X_-x);d=np.hypot(X_-x,Y_-y);b=np.tile(B8+.5,(66,38))[:H,:W]
    k=(np.sin(a*9+t*.8)*.5+.5>.55)&(d<rad+54+9*math.sin(t*5))&(b<.55*(1-(d-rad)/66));im[k]=(255,250,214);k=(d<rad+16)&(b<.8*(1-(d-rad)/17));im[k]=(255,244,170);im[d<rad]=(255,255,246);k=(d<rad)&(d>rad-3);im[k]=(255,246,180)
if __name__=='__main__':
    s=site();s2=site(True);flare(s,1,226,86);a,m=ambulance();T=tub();q=s2.copy();(b,bm),(f,fm)=T;q[bm]=b[bm];q[fm]=f[fm]
    for i in range(7):ice(q,60+i*30,300+(i%3)*9,12+i%3*2,.3*i-1,i)
    z=s2.copy();z[200:330,95:295][m]=a[m];fan(z,.3);tablet(z,80,200,34,.6,.3);tablet(z,80,120,30,.95,.3);ice(z,80,330,46,0,3);w=bgd();dial(w,150,250,HI);cv2.imwrite('/tmp/hs/5.png',np.concatenate([s,s2,q,z,w],1)[...,::-1])
