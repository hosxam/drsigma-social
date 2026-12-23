from kit import *
import art
D_='/home/claude/px/vid/stackedcoins/';LD=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.0,21);N2=noise(H,W,7,22);N3=noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NH=noise(H,W,1.,6,14)
def glow(im,x,y,r,c,a,mask=None):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>DM[y0:y1,x0:x1]*.9
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def paste(im,d,x,y,al=1.):
    """sprite dict at top-left x,y"""
    h,w=d['m'].shape;x,y=int(round(x)),int(round(y));a,b,c,e=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or e<=b:return
    m=d['m'][b-y:e-y,a-x:c-x]
    if al<1:m=m&(DM[b:e,a:c]<al)
    im[b:e,a:c][m]=d['im'][b-y:e-y,a-x:c-x][m]
def shadow(im,cx,cy,rx,ry,a=.5):
    k=(np.hypot((X_-cx)/rx,(Y_-cy)/ry)<1)&(DM<a+.2);im[k]=(im[k]*.5).astype(np.uint8)
# ---------------------------------------------------------- garden wall at sunset
GY=452;WX=196;WY=344
def garden():
    v=np.clip(1-Y_/330+.05*N3*.5,0,.99);im=ramp(v,hx('ffd98a ffb866 fb8f5e e46a68 b84f7c 84408a 543588 30296e'),.9)
    k=np.hypot(X_-72,Y_-236)<30;im[k]=ramp(np.clip(1-(Y_-206)/70,0,.99),hx('ffb060 ffd27a ffeca8 fffbe0'),.8)[k];glow(im,72,236,88,(255,222,150),.7,~k)
    r=np.random.default_rng(3)
    for y,l,c in((96,120,(255,150,120)),(128,190,(255,170,120)),(164,130,(255,190,130)),(62,90,(214,100,130))):
        x0=r.integers(-20,140);b=(np.abs(Y_-y-3*np.sin(X_*.05+y))<5*np.clip(1-np.abs(X_-x0-l/2)/(l/2),0,1)**.6+1.3*N2*0)&(DM<.8);im[b]=c
    # far town
    x=0
    while x<W:
        w=int(r.integers(18,40));h=int(r.integers(24,74));im[318-h:330,x:x+w]=(112,56,104);im[318-h:320-h,x:x+w]=(214,110,110)
        for q in range(3,w-4,8):
            for z in range(8,h-6,12):
                if r.random()<.55:im[318-h+z:318-h+z+5,x+q:x+q+4]=(255,206,116) if r.random()<.6 else (74,38,84)
        x+=w
    for px,ph in((26,150),(150,120)):       # palms
        c=bez([(px,330),(px+4,330-ph*.5),(px+10,330-ph)],16).astype(np.int32);cv2.polylines(im,[c],False,(48,24,48),6);cv2.polylines(im,[c],False,(104,54,70),2);tx,ty=c[-1]
        for a in np.linspace(-2.9,.1,9):p=bez([(tx,ty),(tx+26*math.cos(a),ty+22*math.sin(a)-8),(tx+44*math.cos(a),ty+30*math.sin(a)+20)],14).astype(np.int32);cv2.polylines(im,[p],False,(34,36,52),5);cv2.polylines(im,[p],False,(62,96,72),2)
    # hedge
    h=296+8*np.sin(X_*.07)+5*N2;k=Y_>h;im[k]=ramp(np.clip(.42+.16*N1+.10*N2-.002*(Y_-300),0,.99),hx('10241e 1a3a2a 2a5636 427a42 68a04e a0c866'),.9)[k]
    for i in range(70):x,y=r.integers(0,W),r.integers(306,372);cv2.circle(im,(int(x),int(y)),2,(236,72,130),-1);im[y-1,x-1]=(255,170,200)
    # paving in perspective
    k=Y_>=GY-62;u=(Y_-(GY-78));z=2600/np.maximum(u,1);xx=(X_-110)*z/42;v=.52+.10*N1+.06*N2+.10*S_(X_,220,0)-.20*S_(Y_,GY-40,GY-62);P=ramp(np.clip(v,0,.99),hx('4c2c3e 74465a 9c6664 c48a70 e4b088 f8d6a8'),.9);im[k]=P[k]
    rw=np.floor(z*.40);j=k&((np.abs((z*.40)%1)<.035+.0009*z)|(np.abs((xx*.42+rw%2*.5)%1)<.03));im[j]=(74,40,58)
    # the wall he stands on
    w=(X_>=WX)&(Y_>=WY)&(Y_<GY+8);S,_,_=art.cells(H,W,30,18,hx('4e2c34 7c4a44 a86c54 cc9068 e8b486 fbd8aa'),(52,26,36),11,lw=1.5,jit=.34);im[w]=S[w];sh=w&(X_>WX+3)&(DM<S_(X_,WX+20,W)*.55);im[sh]=(im[sh]*.68).astype(np.uint8)
    c=(X_>=WX-9)&(Y_>=WY-15)&(Y_<WY+3);im[c]=ramp(np.clip(.74-.03*(Y_-WY+15)+.08*N1,0,.99),hx('6a3e40 9a6656 c8926e e8bc8e fbe0b8'),.8)[c];o=(X_>=WX-10)&((np.abs(Y_-WY+15.5)<.6)|(np.abs(Y_-WY-3)<.8));im[o]=(46,22,34);im[(np.abs(X_-WX+9.5)<.6)&(Y_>WY-16)&(Y_<WY+3)]=(46,22,34);im[(np.abs(X_-WX)<.6)&(Y_>WY+3)&(Y_<GY+8)]=(46,22,34)
    k=(X_>WX-46)&(X_<WX)&(Y_>GY-6)&(Y_<GY+16)&(DM<.6*(X_-WX+46)/46);im[k]=(im[k]*.55).astype(np.uint8)
    return im
# ---------------------------------------------------------- floor seen from behind his heels
FY=459
def room_heels():
    v=.60+.06*N3+.03*N1-.16*S_(X_,120,320);im=ramp(np.clip(v,0,.99),hx('0c3a3e 145054 20696a 34867f 58a698 8cc8b4'),.9)
    for y in range(0,392,46):im[y:y+1]=(im[y:y+1]*.62).astype(np.uint8);im[y+1:y+2]=np.clip(im[y+1:y+2]*1.18,0,255).astype(np.uint8)
    for j,y in enumerate(range(0,392,46)):
        for x in range((j%2)*30-10,W,60):
            if x>=0:im[y:y+46,x:x+1]=(im[y:y+46,x:x+1]*.62).astype(np.uint8)
    im[388:404]=ramp(np.clip(.8-.05*(Y_[388:404]-388)+.05*N1[388:404],0,.99),hx('5a6a70 8ea2a4 c2d2ce ecf4ec'),.8);im[387]=(16,34,40);im[404]=(16,34,40)
    k=Y_>404;z=1400/np.maximum(Y_-372,20);px=(X_-150)*z/20;w=.46+.10*np.sin(px*.0+0)+.11*noise(H,W,1.2,8,1.)*.4+.07*np.sin(px*2.3+1.5*N3);pl=np.floor(px/3.2);w=w+.10*((pl*7.3)%1-.5)+.10*S_(Y_,404,520);im[k]=ramp(np.clip(w,0,.99),hx('3a2230 5c3638 86523e b07850 d6a26c f2cc94'),.9)[k];j=k&(np.abs((px/3.2)%1)<.03);im[j]=(48,26,36)
    k=(np.abs(Y_-FY-1)<4.2);im[k]=ramp(np.clip(.75+.12*N1-.05*(Y_-FY),0,.99),hx('8a5a08 c88a10 f0bc24 ffe060 fff4b0'),.8)[k];im[(np.abs(np.abs(Y_-FY-1)-4.8)<.5)]=(60,34,30)
    return im
# ---------------------------------------------------------- soft backdrops
def drape(pal,seed=2,cr=.09):
    v=.52+.13*noise(H,W,34,seed)+.10*np.sin(X_*.045+Y_*.021+2.2*noise(H,W,40,seed+1))+.03*N1+.14*np.exp(-((X_-90)**2+(Y_-150)**2)/30000);return ramp(np.clip(v,0,.99),hx(pal),.9)
def glassbg(pal='05060f 0a0e20 101834 182650 22386e',glo=(150,300,150)):
    im=bgd(pal,4,glo)
    for g in range(0,W,30):im[:,g][DM[:,g]<.35]=(30,52,96)
    for g in range(0,H,30):im[g][DM[g]<.35]=(30,52,96)
    return im
def glasslay(im,g,bone=True,al=.95,tint=(70,160,220)):
    """see-through leg over im"""
    m=g['skm'];f=g['fr'].astype(float);k=m&(DM<.62);im[k]=np.clip(im[k]*.72+np.array([10,34,62]),0,255).astype(np.uint8)
    if bone:d=g['b'];im[d['m']]=d['im'][d['m']]
    lv=np.round((np.clip(f,0,1)*1.1+(DM-.5)*.25)*5)/5;k=m&(lv>.15);im[k]=np.clip(im[k]*(1-.55*lv[k][:,None])+np.array(tint)*lv[k][:,None]*.95,0,255).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(120,214,246);return im
# ---------------------------------------------------------- X-ray films
XP=hx('04060a 0a1018 131c28 1f2c3a 2e3e4e 415365 57697c 6f8194 899aab a5b4c2 c0ccd7 d8e1e8 ecf2f5 fbfdfd')
XV=LD('xr').astype(float)[0:346]
def film_im(sc,w,h,flip=False,dx=0,dy=0,tag='L'):
    """film rendered at scale sc into w x h"""
    A=np.float32([[1/sc,0,120+dx-w/2/sc],[0,1/sc,186+dy-h/2/sc]]);v=cv2.warpAffine(XV.astype(np.float32),A,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=.02)
    if flip:v=v[:,::-1]
    b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=XP[np.clip(np.floor(np.clip(v,0,.999)*len(XP)+b*.8),0,len(XP)-1).astype(int)].copy();txt(im,(w-9 if not flip else 9,16),tag,VT(32),(236,242,245),'mm');return im
def lightbox(films,glo=True):
    """dark reading room with films on the light box; films=[(x,y,im)]"""
    im=ramp(np.clip(.30+.08*N3+.03*N1+.5*np.exp(-((X_-150)**2/26000+(Y_-215)**2/60000)),0,.99),hx('07060f 0e0c1e 171432 231e4a 342c66 4a4084'),.9)
    x0=min(f[0] for f in films)-9;y0=min(f[1] for f in films)-9;x1=max(f[0]+f[2].shape[1] for f in films)+9;y1=max(f[1]+f[2].shape[0] for f in films)+9
    im[y0-7:y1+8,x0-7:x1+7]=(14,12,24);im[y0-5:y1+6,x0-5:x1+5]=(96,102,124);im[y0-5:y0-3,x0-5:x1+5]=(176,184,204);im[y0:y1,x0:x1]=(206,226,238);k=np.zeros((H,W),bool);k[y0:y1,x0:x1]=1;k&=DM<.4;im[k]=(236,248,252)
    for x,y,f in films:
        h,w=f.shape[:2];im[y:y+h,x:x+w]=f
        for cx in(x+w//4,x+3*w//4):im[y-10:y+2,cx-7:cx+7]=(52,54,70);im[y-10:y-8,cx-7:cx+7]=(140,146,166)
    return im
# ---------------------------------------------------------- door frame with growth marks
def doorway():
    v=.62+.05*N3+.02*N1-.14*S_(X_,60,320);im=ramp(np.clip(v,0,.99),hx('7a4a1c a87028 d29a3a ecc05c fadc8c fff0be'),.9);k=(((X_-Y_*0)//1).astype(int)%26<2);im[k]=(im[k]*.90).astype(np.uint8)
    for y in range(20,400,52):
        for x in range((y//52)%2*26+8,W,52):cv2.circle(im,(x,y),3,(236,128,84),-1);im[y-1,x-1]=(255,190,140)
    k=(X_>214);im[k]=ramp(np.clip(.66+.05*NV+.04*N1-.002*(X_-214),0,.99),hx('5a7a84 86a6aa b4ccc8 dceade fbfdf2'),.8)[k];im[(np.abs(X_-214)<1)]=(40,34,40);im[(np.abs(X_-252)<1)]=(90,110,118)
    k=(X_>253);im[k]=ramp(np.clip(.46+.10*NV+.03*N1,0,.99),hx('173a52 20506c 2e6c88 4a8ea6 78b4c2'),.8)[k]
    k=Y_>452;im[k]=ramp(np.clip(.5+.12*NH+.10*(Y_-452)/70,0,.99),hx('4a2626 74402e a0623e c88a56 e8b680'),.9)[k];im[(Y_>438)&(Y_<=452)&(X_<214)]=(250,240,214);im[(np.abs(Y_-438)<1)&(X_<214)]=(120,78,40);im[(np.abs(Y_-452)<1)]=(50,26,30)
    return im
# ---------------------------------------------------------- clinic
def clinic():
    v=.62+.05*N3+.02*N1-.12*S_(Y_,0,400);im=ramp(np.clip(v,0,.99),hx('2a2250 3c3270 544a92 7468b0 9a8ecc c4bae4'),.9)
    im[330:336]=(226,220,246);k=(Y_>336)&(Y_<436);im[k]=ramp(np.clip(.5+.04*N1,0,.99),hx('2c5a64 3c7a80 56989a 7cb8b4'),.8)[k]
    k=Y_>=436;im[k]=ramp(np.clip(.5+.06*N1+.14*(Y_-436)/84-.10*S_(np.abs(X_-150),30,150),0,.99),hx('3c3450 5a5070 7c7294 a49cb8 ccc6da'),.9)[k];im[434:437]=(30,24,48)
    for x in range(-60,W+60,40):
        a=(int(150+(x-150)*.7),437);b=(int(150+(x-150)*1.5),519);cv2.line(im,a,b,(84,76,110),1)
    im[470]=(84,76,110)
    # window
    im[54:176,192:300]=(30,24,48);im[58:172,196:300]=ramp(np.clip(1-(Y_[58:172,196:300]-58)/130,0,.99),hx('fbe2b0 f8c890 b0d8e8 78bce0'),.9);im[112:116,196:300]=(232,226,248);im[58:172,246:250]=(232,226,248);im[172:180,188:300]=(240,236,250);im[180:182,188:300]=(30,24,48)
    # couch, boy sits on the right edge side
    x0,x1=138,300;im[318:350,x0:x1]=ramp(np.clip(.72-.018*(Y_[318:350,x0:x1]-318)+.05*N1[318:350,x0:x1],0,.99),hx('123c48 1c5a66 2c8088 4aa8a8 84d0c4'),.8);im[312:320,x0:x1]=(240,238,248);im[320:322,x0:x1]=(150,144,180);im[311]=np.where((X_[311]>x0)[:,None],(30,24,48),im[311]);im[350:352,x0:x1]=(20,24,40);im[311:352,x0-1:x0+1]=(20,24,40)
    for x in(156,282):im[352:452,x:x+9]=(150,156,184);im[352:452,x:x+2]=(222,226,240);im[352:452,x+8:x+9]=(40,36,60)
    im[404:410,156:290]=(130,136,166);return im
