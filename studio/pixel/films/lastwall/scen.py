from kit import *
HERE='/home/claude/px/vid/lastwall/'
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def TL(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
TILE=TL(H,W)
BRK=hx('1e0c0a 34160e 4c2214 68301a 864224 a45832 c07444 d8945e ecb884')
WOOD=hx('1c0e08 341a0c 4e2a14 6a3c1e 86502a a2683a be8450 d6a26e ecc498')
STL=hx('0c1218 1a242c 2a3842 3e505c 566c78 728a94 92a8b0 b4c6ca d6e2e2 f4faf8')
FLR=hx('14100e 241c18 362a24 4a3a32 5e4c42 746054 8c7668 a69080 c2ae9c')
VIO=hx('1c0c38 3a1c6c 5e34a4 8656d0 ac82ee cfb0ff eee0ff')
SAFE=hx('06281e 0e4a34 1c7450 36a072 64c896 a0e6be e0fcec')
def slab(im,x0,y0,x1,y1,l,pal,seed=0,sl=.06):
    k=(X_>=x0)&(X_<x1)&(Y_>=y0)&(Y_<y1);n=noise(H,W,2,seed+5);im[k]=ramp(np.clip(l+sl*n+.14*((Y_-y0)<2)-.14*((y1-Y_)<3)+.07*((X_-x0)<2),0,.99),pal,.8)[k];e=k&((X_<x0+1)|(X_>=x1-1)|(Y_<y0+1)|(Y_>=y1-1));im[e]=(16,8,10)
def room():
    row=np.floor(Y_/9).astype(int);off=(row%2)*10;col=np.floor((X_+off)/20).astype(int);r=np.random.default_rng(4);cell=r.uniform(-.10,.10,(80,40))[row%80,col%40];fx=(X_+off)%20;fy=Y_%9
    lx=np.exp(-(((X_-70)/120)**2+((Y_-90)/150)**2));lamp=np.exp(-(((X_-210)/85)**2+((Y_-200)/130)**2))
    v=.17+.34*lx+.36*lamp+cell+.03*noise(H,W,2,3)+.07*(fy<2)-.06*(fy>7)
    im=ramp(np.clip(v,0,.99),BRK,.9);m=(fx<1.5)|(fy<1);im[m]=ramp(np.clip(v*.55+.02,0,.99),BRK,.8)[m]
    # painted dado
    k=(Y_>262)&(Y_<356);im[k]=ramp(np.clip(.16+.30*lx+.40*lamp+cell*.4+.03*noise(H,W,2,9)+.10*(fy<1.5)-.10*((fx<1.2)|(fy>8)),0,.99),hx('0a1a1c 122c2e 1c4042 2a585a 3c7274 548e8e 74aaa8 9cc6c2'),.9)[k];im[(Y_>=260)&(Y_<263)]=(24,12,10)
    # floor
    g=np.clip((Y_-356)/160,0,1);v=.24+.42*np.exp(-(((X_-190)/110)**2+((Y_-440)/70)**2))+.16*lx+.05*noise(H,W,2,11)+.07*noise(H,W,16,12)-.05*g;px=(X_-150)/(.35+.75*g);v-=.10*((np.abs((px+500)%56-28)<.9/(.35+.75*g)))+.10*((np.abs(np.sqrt(g)*7%1-.5)<.03));k=Y_>=356;im[k]=ramp(np.clip(v,0,.99),FLR,.9)[k];im[(Y_>=353)&(Y_<357)]=(18,10,10)
    # window with low sun
    x0,y0,x1,y1=14,52,108,170;k=(X_>x0)&(X_<x1)&(Y_>y0)&(Y_<y1);d=np.hypot(X_-44,Y_-140);im[k]=ramp(np.clip(.42+.55*np.exp(-d/52)+.04*noise(H,W,5,8),0,.99),hx('8a5a34 b87c3e dca04c f2c464 fce08c fff2bc fffdea'),.9)[k]
    I,d=ID_(im);ol=(22,10,10)
    for x in(x0,45,76,x1):d.rectangle((x-2,y0,x+2,y1),fill=(74,44,28),outline=ol)
    for y in(y0,91,131,y1):d.rectangle((x0-2,y-2,x1+2,y+2),fill=(94,58,34),outline=ol)
    d.rectangle((x0-6,y1+2,x1+6,y1+8),fill=(126,82,48),outline=ol)
    # pegboard with tools
    d.rectangle((124,150,196,236),fill=(120,78,44),outline=ol);d.rectangle((126,152,194,154),fill=(170,120,72))
    for a in range(131,194,7):
        for b in range(159,234,7):d.point((a,b),fill=(66,38,22))
    S1,S2,S3=(176,190,196),(100,116,126),(236,244,244)
    d.line((134,162,134,196),fill=S2,width=5);d.line((133,162,133,196),fill=S1,width=2);d.ellipse((128,156,140,168),fill=S1,outline=ol);d.rectangle((132,155,136,162),fill=(120,78,44));d.ellipse((129,192,139,202),fill=S1,outline=ol);d.ellipse((132,195,136,199),fill=(66,38,22))
    d.rectangle((150,172,155,206),fill=(170,60,30),outline=ol);d.rectangle((143,160,164,172),fill=S1,outline=ol);d.line((144,162,163,162),fill=S3)
    d.polygon([(172,158),(178,158),(180,186),(170,186)],fill=S1,outline=ol);d.rectangle((171,186,179,208),fill=(230,160,40),outline=ol);d.line((173,188,173,206),fill=(255,214,110))
    d.line((186,160,186,204),fill=S1,width=2);d.rectangle((183,190,189,210),fill=(40,120,130),outline=ol)
    for i,x in enumerate((130,142,154,166,178)):d.line((x,216,x,230-i),fill=S1,width=2)
    # shelf with tins and spare parts
    d.rectangle((206,196,300,202),fill=(126,82,48),outline=ol);d.rectangle((206,196,300,198),fill=(180,126,78))
    for x,w,h,c in((210,16,26,(150,60,36)),(229,14,20,(60,110,116)),(246,18,30,(190,150,70)),(267,14,18,(96,104,110)),(283,16,24,(130,56,40))):
        d.rectangle((x,196-h,x+w,196),fill=c,outline=ol);d.rectangle((x+2,196-h+2,x+4,194),fill=tuple(min(255,q+60) for q in c));d.rectangle((x-1,196-h-3,x+w+1,196-h+1),fill=tuple(int(q*.7) for q in c),outline=ol)
    im=np.array(I)
    # sun shaft
    s=((X_-14)*.75+52<Y_)&((X_-108)*.75+170>Y_-60)&(X_>14)&(Y_>60);im[s&(TILE<.18)]=np.clip(im[s&(TILE<.18)]*1.0+np.array([70,46,20]),0,255).astype(np.uint8)
    # hanging lamp
    I,d=ID_(im);d.line((232,0,232,34),fill=ol,width=3);d.polygon([(224,34),(240,34),(258,54),(206,54)],fill=(40,96,92),outline=ol);d.line((226,36,210,52),fill=(120,190,180));d.ellipse((222,49,242,62),fill=(255,244,190),outline=(200,140,50));im=np.array(I)
    c=(np.abs(X_-232)<(Y_-54)*.55+22)&(Y_>58)&(Y_<356);k=c&(TILE<.14);im[k]=np.clip(im[k].astype(int)+np.array([64,48,22]),0,255).astype(np.uint8);return im
BW,BH=150,170;_yy,_xx=np.mgrid[0:BH,0:BW].astype(float)
def tank():
    """empty tank sprite; liquid drawn live. origin top-left; opening y 14..44"""
    b=np.zeros((BH,BW,3),np.uint8);m=np.zeros((BH,BW),bool);T=TL(BH,BW);n=noise(BH,BW,2,4)
    f=(_xx>=6)&(_xx<144)&(_yy>=40)&(_yy<142);v=.42+.20*np.exp(-((_xx-34)/22)**2)-.0016*(_xx-60)-.0016*(_yy-40)+.05*n+.05*np.sin(_xx*1.7);v+=.22*(_yy<44)-.18*(_yy>137);ribs=np.abs((_xx+4)%46-23)<3;v+=ribs*(.14*(((_xx+4)%46)<22)-.12*(((_xx+4)%46)>24));b[f]=ramp(np.clip(v,0,.99),STL,.8)[f];m|=f
    # back rim + side rims (perspective)
    top=(_yy>=12)&(_yy<46)&(_xx>=6+(46-_yy)*.42)&(_xx<144-(46-_yy)*.42);b[top]=ramp(np.clip(.66+.05*n,0,.99),STL,.8)[top];m|=top
    ins=(_yy>=16)&(_yy<41)&(_xx>=13+(41-_yy)*.42)&(_xx<137-(41-_yy)*.42);b[ins]=ramp(np.clip(.10+.010*(_yy-16),0,.99),STL,.8)[ins]
    I=Image.fromarray(b);M_=Image.fromarray(m.astype(np.uint8)*255);d=ImageDraw.Draw(I);e=ImageDraw.Draw(M_);ol=(12,8,12)
    for x in(12,126):
        for q,c in((d,(56,72,82)),(e,255)):q.rectangle((x,140,x+12,166),fill=c)
        d.rectangle((x,140,x+12,166),outline=ol);d.line((x+2,142,x+2,165),fill=(150,170,176));e.rectangle((x-3,164,x+15,168),fill=255);d.rectangle((x-3,164,x+15,168),fill=(40,52,60),outline=ol)
    d.line((6,40,6,141),fill=ol);d.line((143,40,143,141),fill=ol);d.line((6,141,143,141),fill=ol);d.line((6,46,143,46),fill=(20,28,34));d.line((7,41,142,41),fill=(236,246,244))
    d.polygon([(74,66),(92,98),(56,98)],fill=(246,196,50),outline=ol);d.line((74,76,74,88),fill=ol,width=3);d.rectangle((73,91,75,93),fill=ol)      # plain warning triangle
    d.rectangle((118,120,134,128),fill=(190,70,40),outline=ol);d.ellipse((108,116,120,132),fill=(150,166,172),outline=ol)
    for x in range(14,140,12):d.point((x,52),fill=(210,224,226));d.point((x,53),fill=ol)
    return np.array(I),np.array(M_)>0,ins
def lidspr():
    b=np.zeros((50,BW,3),np.uint8);yy,xx=np.mgrid[0:50,0:BW].astype(float);t=(yy>=8)&(yy<38)&(xx>=4+(38-yy)*.42)&(xx<146-(38-yy)*.42);f=(yy>=38)&(yy<46)&(xx>=4)&(xx<146);n=noise(50,BW,2,6)
    b[t]=ramp(np.clip(.62+.05*n+.16*np.exp(-((xx-46+yy)/14)**2)+.004*(yy-8),0,.99),hx('2a1206 5a2a0a 8e4a10 c0701a e69a30 f8c058 ffe08c fff6cc'),.8)[t];b[f]=ramp(np.clip(.40+.05*n-.03*(yy-38),0,.99),hx('2a1206 5a2a0a 8e4a10 c0701a e69a30 f8c058 ffe08c fff6cc'),.8)[f];m=t|f
    I,d=ID_(b);ol=(16,8,8);d.line((4,38,145,38),fill=(255,236,170));d.line((4,45,145,45),fill=ol);d.rectangle((58,18,92,24),fill=(60,40,30),outline=ol);d.line((60,19,90,19),fill=(170,130,90));o=np.array(I);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);o[e]=ol;return o,m
def hood():
    """extraction hood and duct, 150 x 250; mouth at the bottom (y 232)"""
    h,w=250,150;yy,xx=np.mgrid[0:h,0:w].astype(float);b=np.zeros((h,w,3),np.uint8);n=noise(h,w,2,8);cx=75
    du=(np.abs(xx-cx)<20)&(yy<170);wd=20+(yy-170)*.80;ho=(yy>=170)&(yy<226)&(np.abs(xx-cx)<wd);li=(yy>=226)&(yy<236)&(np.abs(xx-cx)<67);m=du|ho|li
    u=np.where(du,(xx-cx)/20,np.where(ho,(xx-cx)/np.maximum(wd,1),(xx-cx)/67));v=.56+.30*np.exp(-((u+.45)/.28)**2)-.26*np.clip(u,0,1)+.04*n;v=np.where(du,v+.10*(yy%26<3)-.14*((yy%26>=3)&(yy%26<5)),v);v=np.where(li,v+.12,v);pal=hx('100c12 24202a 3a3642 56525e 74727e 9696a0 b8bac2 d8dce0 f6fafa');b[m]=ramp(np.clip(v,0,.99),pal,.8)[m]
    e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);b[e]=(12,8,12);b[(yy>=226)&(yy<227)&li]=(12,8,12);k=li&(yy>230)&(np.abs(xx-cx)<60);b[k]=(24,16,30);return b,m
def yard():
    r=np.random.default_rng(6);v=.30+.62*np.clip(Y_/360,0,1)+.05*noise(H,W,14,3)+.06*noise(H,W,30,5)*(Y_<260);im=ramp(np.clip(v,0,.99),hx('2c7ea6 4a9cbc 74b8cc a0d0d8 c8e4e2 e8f4ea fbfcf2'),.9);I,d=ID_(im);ol=(30,40,50)
    for x,w,h in((150,26,70),(182,18,110),(206,34,56),(246,20,92),(272,30,64)):d.rectangle((x,330-h,x+w,332),fill=(134,176,184));d.line((x,330-h,x,332),fill=(190,220,220));[d.line((x+4,q,x+w-4,q),fill=(112,154,166)) for q in range(338-h,330,7)]
    d.rectangle((118,300,300,372),fill=(214,190,150),outline=ol);d.rectangle((118,300,300,306),fill=(240,222,186),outline=ol)       # low wall
    for x in range(130,300,34):d.line((x,308,x,370),fill=(180,152,112))
    for px,ph in((250,150),):                                                                       # date palm
        for q in range(0,ph,6):d.polygon([(px-5,372-q),(px+5,372-q),(px+7,366-q),(px-7,366-q)],fill=(140,96,58) if q%12 else (112,74,44),outline=(66,40,24))
        for a in np.linspace(-3.5,.36,13):
            P=[(px+math.cos(a)*L_*58,372-ph+math.sin(a)*L_*44+34*L_*L_) for L_ in np.linspace(0,1,9)];d.line(P,fill=(20,60,40),width=5);d.line(P,fill=(56,130,74),width=2)
            for (xx,yy) in P[2:]:d.line((xx,yy,xx+3,yy+9),fill=(38,100,60));d.line((xx,yy,xx-3,yy+8),fill=(84,160,90))
    d.rectangle((-2,40,112,520),fill=(126,66,38));im=np.array(I);k=X_<112;row=np.floor(Y_/9).astype(int);off=(row%2)*10;fx=(X_+off)%20;fy=Y_%9;c=r.uniform(-.1,.1,(80,40))[row%80,np.floor((X_+off)/20).astype(int)%40]
    q=ramp(np.clip(.55+c+.08*(fy<2)-.24*((fx<1.4)|(fy<1))+.03*noise(H,W,2,3)+.001*X_,0,.99),BRK,.9);im[k]=q[k];im[(X_>=110)&(X_<113)]=ol
    dk=(X_>10)&(X_<84)&(Y_>190);dd=np.hypot(X_-60,(Y_-330)*.6);im[dk]=ramp(np.clip(.55*np.exp(-dd/60)+.08,0,.99),hx('1a0c0c 3c1c12 703818 a86024 dc9438 f8c868'),.9)[dk];I,d=ID_(im);d.rectangle((6,184,88,190),fill=(200,210,206),outline=ol);d.rectangle((6,184,11,520),fill=(160,174,172),outline=ol);d.rectangle((83,184,88,520),fill=(160,174,172),outline=ol)
    im=np.array(I);k=(Y_>=372)&(X_>=112);im[k]=ramp(np.clip(.62+.06*noise(H,W,2,4)+.07*noise(H,W,14,5)-.0012*(Y_-372),0,.99),hx('4a3a34 6e5a4e 92786a b49a88 d0b8a2 e8d6c0 f8ecdc'),.9)[k];return im
if __name__=='__main__':
    a=room();t,m,_=tank();a[290:290+BH,150:300][m]=t[m];b=yard();l,lm=lidspr();h,hm=hood();c=a.copy();c[284:334,150:300][lm]=l[lm];c[40:290,150:300][hm]=h[hm]
    cv2.imwrite(HERE+'s.png',cv2.resize(np.concatenate([a,c,b],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
