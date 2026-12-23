from people2 import *
import tis as TI
from tis import tissue,NC,CID,cen,PR,spr_,bead,shd,pt
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BED,ORG,HOS,TOR=_l('bed'),_l('org'),_l('hosp'),_l('torsY');X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W]
INK=(16,6,22);n1,n2,n6,n20=[noise(H,W,s,i+30) for i,s in enumerate((1,2,6,20))]
YL=(244,190,36);VI=(206,90,232);TE=(30,150,130);RO=(214,80,110);BL_=(76,120,214);RD=(226,52,60)
def dim(im,m,k=.5):im[m]=(im[m]*k).astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0)&(BB[:im.shape[0],:im.shape[1]]<.85);im[mm]=(im[mm]*k).astype(np.uint8)
def soft(pal,gx,gy,gr=150,b=.26,g=.36,seed=0):return ramp(np.clip(b+.05*n20+.02*n2+g*np.exp(-(((X-gx)/gr)**2+((Y-gy)/(gr*1.25))**2)),0,.99),hx(pal),.9).astype(np.uint8)
AUBB=soft('0c0618 180c2a 261540 362056 482e6c 5e4084 76569c 9274b4',110,140);ROSEB=soft('2a0a18 48142a 6c2440 903a56 b0546a c8707e dc8e94',110,150);DARK=soft('05040c 0a0816 120e24 1c1634 2a2048 3c2e60',150,220);PLUMB=soft('100420 1c0834 2c104c 401a68 583084 7450a0',130,200)
# headboard behind the big face : buttoned plum velvet
def _hb():
    p=X/84.+Y/118.;q=X/84.-Y/118.;a=p-np.floor(p);b=q-np.floor(q);c=np.minimum(np.minimum(a,1-a),np.minimum(b,1-b));gx=np.where(np.minimum(a,1-a)<np.minimum(b,1-b),np.sign(a-.5),np.sign(b-.5));f=np.clip(c/.30,0,1)
    v=.20+.30*f**.6-.13*((a-.5)+.0*(b-.5))-.10*((a-.5)-(b-.5))+.03*n2+.05*n20+.16*np.exp(-(((X-90)/120)**2+((Y-120)/160)**2));im=ramp(np.clip(v,0,.99),hx('0c0618 1a0d2c 291744 3a235c 4e3376 684a92 8668ac a68cc6'),.9).astype(np.uint8)
    d=np.hypot(((p+q+1)%2-1)*42 if 0 else np.minimum(a,1-a)*0,0)
    for i in range(-2,8):
        for j in range(-5,8):
            x=(i+j)*42.;y=(i-j)*59.
            if -9<x<W+9 and -9<y<H+9:cv2.circle(im,(int(x),int(y)),6,(20,10,34),-1);cv2.circle(im,(int(x),int(y)),4,(176,120,44),-1);cv2.circle(im,(int(x)-1,int(y)-1),2,(248,212,130),-1)
    return im
HB_=_hb();HBill=np.clip(HB_*np.array([.52,.62,.92]),0,255).astype(np.uint8)
MP={k:Man(k,'Y') for k in('bust','head','eyes')};FAT=Man('bust','F')
def face(im,M_,a,x,y,sc,rot=0.):shadow(im,M_.m,x,y,sc,rot,9,.55);put(im,a,M_.m,x,y,sc,rot)
def thermo(im,x,y,q,rot=0.,sc=1.):
    """glass thermometer, no figures : just the red column"""
    h,w=170,34;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);yy,xx=np.mgrid[0:h,0:w];b=(np.abs(xx-17)<8)&(yy>8)&(yy<140)|((xx-17)**2+(yy-10)**2<64)|((xx-17)**2+(yy-148)**2<196);m|=b;e=b&~(cv2.erode(b.astype(np.uint8),np.ones((3,3)))>0);a[b]=(214,230,240);a[b&(xx<13)]=(248,252,255);a[b&(xx>21)]=(150,176,204)
    c=(np.abs(xx-17)<3)&(yy<150)&(yy>16);a[c]=(120,140,170);lv=int(lp(128,22,q));c=(np.abs(xx-17)<3)&(yy<150)&(yy>lv)|((xx-17)**2+(yy-148)**2<110);a[c]=(222,34,48);a[((xx-13)**2+(yy-144)**2<10)]=(255,170,170)
    for i in range(9):yy0=30+i*12;a[yy0:yy0+1,22:(25 if i%2 else 23)]=INK
    a[e]=INK;put(im,a,m,x,y,sc,rot)
def pages(im,x,y,w,h,q,seed=0,num=None,back=False):
    """wall calendar; q 0..1 top page moves (tears off, or flies back on)"""
    s=(X>x+6)&(X<x+w+6)&(Y>y+8)&(Y<y+h+8);dim(im,s,.45);im[y-2:y+h+2,x-2:x+w+2]=INK;im[y:y+h,x:x+w]=(248,242,230);b=max(12,h//5);im[y:y+b,x:x+w]=(206,56,84);im[y:y+3,x:x+w]=(246,140,150)
    for a in(.25,.75):cx=int(x+w*a);cv2.circle(im,(cx,y+b//3),max(3,w//26),INK,-1);im[max(0,y-b//2):y+b//3,cx-2:cx+2]=(226,230,238)
    def cells(A,x0,y0,w,h,sd):
        cw=(w-8)/7;ch=(h-8)/5;r=np.random.default_rng(sd)
        for r_ in range(5):
            for c in range(7):
                xx=int(x0+5+c*cw);yy=int(y0+5+r_*ch);A[yy:yy+int(ch*.62),xx:xx+max(2,int(cw*.66))]=(206,196,188) if c<5 else (236,176,176)
    cells(im,x,y+b,w,h-b,0)
    if 0<q<1:
        k=1-q if back else q;pw,ph=w,h-b;A=np.full((ph,pw,3),(252,248,238),np.uint8);cells(A,0,0,pw,ph,1);A[:2]=INK;A[-2:]=INK;A[:,:2]=INK;A[:,-2:]=INK;put(im,A,np.ones((ph,pw),bool),x+w/2+190*k*k,y+b+ph/2+230*k*k-60*math.sin(k*3.1),1.,-70*k)
# ------------------------------------------------ bed
def _sky(ill):
    v=.62-.0010*Y+.10*np.clip(n20,0,2)+.02*n2;im=ramp(np.clip(v,0,.99),hx('2c3c78 3c5498 5474b8 7498d2 9cc0e6 c8e0f4 f2fafe') if not ill else hx('141a3c 1e2854 2c386e 3e4c88 5664a2 7682b8'),.9).astype(np.uint8)
    t=Y>96+14*np.sin(X*.05)+9*n6;im[t]=ramp(np.clip(.40+.12*n6+.05*n2,0,.99),hx('0c2c1c 184a28 2a6c34 46903e 74b450 a8d468') if not ill else hx('081420 0e2030 183042 264458'),.9).astype(np.uint8)[t];return im
SKYD,SKYI=_sky(0),_sky(1)
def _yel(a,m,scl,y):
    a=a.copy();g=(a[m].astype(float)@np.array([.3,.59,.11]))[:,None];a[m]=np.clip((a[m]*.42+np.clip(g*np.array([1.34,1.10,.26])+np.array([16,10,0]),0,255)*.58)*y+a[m]*1.0*(1-y)+16,0,255).astype(np.uint8)
    if y>.2:a[scl]=(252,222,40)
    return a
def bedshot(kind,i,light='day',yel=0.):
    o=BED[kind][i];k=(kind,i,light,yel)
    if k not in _bc:
        a=_yel(o[light],o['skin'],o['scl'],yel);f=o['food']
        if light=='day':a[f]=np.clip(a[f]*np.array([1.16,1.08,.92])+8,0,255).astype(np.uint8)
        s=o['sky'];a[s]=(SKYD if light=='day' else SKYI)[s]
        if light=='day' and kind!='cl':q=~s&(((X*.8+Y)%170)<34)&(Y>200)&(BB<.20);a[q]=np.minimum(255,a[q].astype(int)+38).astype(np.uint8)
        _bc[k]=a
    return _bc[k].copy()
_bc={}
def dust(im,t,n=16,c=(255,240,200)):
    for i in range(n):x=(i*71+t*9*(1+i%3))%W;y=(i*127-t*7*(1+i%2)+9*math.sin(t+i))%330;im[int(y),int(x)]=c
def steam(im,x,y,t,n=5):
    for i in range(n):
        u=(t*.45+i/n)%1;xx=x+(i-n/2)*9+7*math.sin(u*7+i*2);yy=y-62*u;r=3+6*u;k=((X-xx)**2+((Y-yy)*.6)**2<r*r)&(BB<.42*(1-u)*min(1,u*6));im[k]=(im[k]*.35+np.array([255,252,244])*.65).astype(np.uint8)
# ------------------------------------------------ dirty water
def cyl_glass(im,cx,y0,y1,r,lev,pal,t,tilt=0.,lid=None,label=None,specks=0,swirl=1.,surf=None):
    """a clear jar seen from slightly above; lev = y of the liquid surface"""
    ry=r*.24;x=X-cx;a=np.clip(1-(x/r)**2,0,1);yb=y1+ry*np.sqrt(a);yt=y0-ry*np.sqrt(a);body=(np.abs(x)<r)&(Y<yb)&(Y>y0)
    s=(((X-cx-r*.35)/(r*1.25))**2+((Y-y1-ry*.5)/(ry*1.5))**2<1)&(BB<.85);dim(im,s,.5)
    g=body;im[g]=(im[g]*.58+np.array([170,206,222])*.42).astype(np.uint8);L=lev+x*math.tan(tilt);lq=body&(np.abs(x)<r-4)&(Y>L)&(Y<y1+ry*np.sqrt(np.clip(1-(x/(r-4))**2,0,1))-5)
    v=.50+.30*np.sqrt(a)-.22*(x/r)-.0016*(Y-lev)+.05*n2+swirl*.09*np.sin(X*.05+Y*.035+t*1.3+2.2*n20)+.05*n6;im[lq]=ramp(np.clip(v,0,.99),hx(pal),.9).astype(np.uint8)[lq]
    e=((x/(r-4))**2+((Y-L)/(ry*.86))**2<1);im[e]=ramp(np.clip(.74+.12*np.sin(X*.12+t*3)+.05*n2,0,.99),hx(surf or pal),.9).astype(np.uint8)[e];q=np.abs((x/(r-4))**2+((Y-L)/(ry*.86))**2-1)<.05;im[q]=(im[q]*.6+np.array([250,255,240])*.4).astype(np.uint8)
    for i in range(specks):
        px=cx+(r-14)*math.sin(i*2.4+t*.35)*((i*.37)%1)**.5;py=lev+16+((i*47+t*(4+i%5))%max(8,(y1-lev-14)));q_=1+i%2;im[int(py):int(py)+q_,int(px):int(px)+q_+1]=(66,50,22) if i%3 else (150,150,70)
    for sx,w,c in((-.80,5,(238,250,255)),(-.62,2,(214,236,246)),(.84,3,(196,224,240))):
        k=body&(np.abs(x-sx*r)<w)&(BB<.72)&(Y>y0+12)&(Y<y1-6);im[k]=(im[k]*.35+np.array(c)*.65).astype(np.uint8)
    for d in(0,):
        e=(np.abs(np.abs(x)-r)<1.4)&(Y>y0)&(Y<y1);im[e]=INK;q=(x/r)**2+((Y-y1)/ry)**2;e=(np.abs(q-1)<.045)&(Y>y1);im[e]=INK
    if lid is None:q=(x/r)**2+((Y-y0)/ry)**2;im[np.abs(q-1)<.05]=INK;im[np.abs(q-.92)<.035]=(236,248,255)
    else:
        k=(np.abs(x)<r+6)&(Y>y0-26)&(Y<y0+8+ry*np.sqrt(np.clip(1-(x/(r+6))**2,0,1)));lv=.48+.26*np.sqrt(np.clip(1-(x/(r+6))**2,0,1))-.28*x/r+.10*np.sin(np.arcsin(np.clip(x/(r+6),-1,1))*38);im[k]=ramp(np.clip(lv,0,.99),hx(lid),.8).astype(np.uint8)[k];q=(x/(r+6))**2+((Y-y0+26)/(ry+1))**2;k2=q<1;im[k2]=ramp(np.clip(.74-.16*x/r+.03*n2,0,.99),hx(lid),.8).astype(np.uint8)[k2];im[np.abs(q-1)<.05]=INK;e=(np.abs(np.abs(x)-r-6)<1.2)&(Y>y0-26)&(Y<y0+8);im[e]=INK;q=(x/(r+6))**2+((Y-y0-8)/ry)**2;im[(np.abs(q-1)<.05)&(Y>y0+8)]=INK
def wood(im,y,pal='1a0a10 34161a 542826 764034 985c46 ba7e5e d8a47e'):
    k=Y>y;v=.46+.10*np.sin(Y*.9+2*n6+X*.02)+.05*n1+.12*np.exp(-(Y-y)/40.)-.10*(((Y-y)%46)<2);im[k]=ramp(np.clip(v,0,.99),hx(pal),.9).astype(np.uint8)[k];im[(np.abs(Y-y)<1.5)]=INK
def water(t,q):
    """q 0..1 he drinks it"""
    im=ROSEB.copy();wood(im,392);lv=lp(172,330,q);cyl_glass(im,150,128,388,78,lv,'20200c 3a3a14 5c5a20 7e7a30 a09a46 c0b868 dcd694',t,.10*math.sin(t*5)*(1-q)+.02*math.sin(t*9),specks=46)
    for i in range(7):
        y=lv+30+((i*61+t*(9+i))%max(20,(378-lv-34)));x=150+54*math.sin(i*2.1+t*.6);TI.virus(im,dict(S=1.),x,y,t,i,'v2')
    return im
# ------------------------------------------------ gut to liver
def _path(P,u):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return float(np.interp(u*l[-1],l,P[:,0])),float(np.interp(u*l[-1],l,P[:,1]))
def over(im,d,al=None,k=None):
    m=d['m'] if al is None else d['m']&(BB<al);im[m]=d['im'][m] if k is None else np.clip(d['im'][m]*np.array(k),0,255)
GP=[(118,215),(124,250),(150,262),(178,232),(196,206),(214,236),(258,250),(270,268),(240,300),(196,300),(160,318),(196,332),(240,352),(206,372),(168,365)]
def gut(t,q,arr=0.):
    """q: progress of the beads 0..2 (0-1 in the bowel, 1-2 up the vein)"""
    g=ORG['gut'];im=PLUMB.copy();al=np.zeros((H,W),bool)
    for k in('co','liv','sb'):al|=g[k]['m']
    s=np.roll(np.roll(al,10,0),7,1)&~al;dim(im,s,.45);over(im,g['co'],None,(.62,.62,.8));over(im,g['liv']);m=g['pv']['m'];
    sb=g['sb'];p=.5+.5*np.sin(Y*.09-t*5);over(im,sb);k=sb['m']&(p>.88)&(BB<.4);im[k]=np.minimum(255,im[k].astype(int)+40)
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(14,14,40);over(im,g['pv'])
    if arr>0:k=g['liv']['m']&(BB<.55*arr*np.clip(1.3-np.hypot(X-110,Y-165)/(30+110*arr),0,1));im[k]=(im[k]*.45+np.array([200,60,226])*.55).astype(np.uint8)
    V=g['pv_p'];B_=g['br']
    for i in range(18):
        u=q-i*.045
        if u<0:continue
        if u<1:x,y=_path(GP,u);x+=5*math.sin(i*2.7);y+=5*math.cos(i*1.9)
        elif u<2:x,y=_path([(168,365)]+list(V),min(1,(u-1)));x+=2*math.sin(i*2.7+t*5)
        if u>=1.75:
            w=min(1,(u-1.75)/.5);T=[(60,150),(90,120),(130,115),(150,150),(180,130),(60,200),(100,170),(40,170)][i%8];x,y=lp(V[-1][0],T[0]+((i*17)%23-11),w),lp(V[-1][1],T[1]+((i*29)%19-9),w)
        TI.virus(im,dict(S=1.),x,y,t,i,'v2')
    return im
def hero(t,q):
    im=PLUMB.copy();r=q
    for i in range(12):
        a=i*2.4;d=(40+i*14+(t*22)%40);x,y=150+d*math.cos(a+t*.2),250+d*1.3*math.sin(a+t*.2);TI.virus(im,dict(S=1.),x,y,t,i,'v2' if i%3 else 'v3')
    L=PR['v4'];a,m=L[int(t*11)%len(L)];sc=lp(.25,1.02,r);shadow(im,m,150,232,sc,0,14,.45);put(im,a,m,150,232,sc);return im
# ------------------------------------------------ torso
_g=(TOR['im']@np.array([.3,.59,.11]))/255.;XR=ramp(np.clip(_g*.62-.02,0,.99),hx('0a0420 160a38 261454 3a2274 543698 7454bc 9c80da ccb8f2'),.8).astype(np.uint8);_e=TOR['m']&(cv2.erode(TOR['m'].astype(np.uint8),np.ones((3,3)))==0);XR[_e]=(196,160,255)
def torso(t,wipe,ache=0.):
    im=HBill.copy();shadow(im,TOR['m'],150,260,1.,0,10);yy=lp(-10,540,wipe);k=TOR['m'];im[k]=np.clip(TOR['im'][k]*np.array([.80,.86,1.]),0,255).astype(np.uint8);x=k&(Y<yy);im[x]=XR[x];b=ORG['body']
    for d in(b['co'],b['sb'],b['liv']):
        m=d['m']&(Y<yy);f=(.55,.5,.8) if d is not b['liv'] else (1,1,1);im[m]=np.clip(d['im'][m]*np.array(f),0,255).astype(np.uint8)
    # lower ribs drawn over it
    for i in range(6):
        for s in(-1,1):
            u=np.linspace(0,1,40);px=150+s*(12+84*np.sin(u*1.75));py=248+i*21+52*u**1.5-10*np.sin(u*3.1)-6;P=np.stack([px,py],1).astype(np.int32);z=np.zeros((H,W),np.uint8);cv2.polylines(z,[P],False,1,5);q=(z>0)&k&(Y<yy)&(BB<.46);im[q]=(im[q]*.35+np.array([226,214,250])*.65).astype(np.uint8)
    if ache>0:
        m=b['liv']['m'];p=.5+.5*math.sin(t*11);q=m&(BB<.30+.45*p);im[q]=(im[q]*.45+np.array([255,70,50])*.55).astype(np.uint8);c=np.argwhere(m).mean(0)
        for i in range(3):r=(t*70+i*26)%78;e=np.abs(np.hypot(X-c[1],Y-c[0])-26-r)<1.4;im[e&(BB<1-r/90)]=(255,120,96)
    q=np.abs(Y-yy)<2;im[q]=(230,200,255);return im
# ------------------------------------------------ urine
def urine(t,q):
    im=soft('06201e 0c3834 14524c 206e66 308a80 48a498 68bab0',120,150,170,.30,.34).copy();g=((X%44)<1.5)|((Y%44)<1.5);im[g&(Y<372)]=(im[g&(Y<372)]*.66).astype(np.uint8);wood(im,376,'2c2a3c 4a4860 6e6c86 9492aa b8b6ca d8d6e4 f4f2fa')
    a='b08a20 d0aa34 e8c850 f4dc78 fcecaa fff6d0';b='180a04 2c1206 481e0a 682e0e 8a4214 aa5a20 c87a3a'
    lv=164;cyl_glass(im,150,140,360,74,lv,a,t,lid='0a1a50 14307c 2450ac 3c74d0 649ae6 9cc4f6 d8ecff')
    if q>0:
        c=im.copy();cyl_glass(c,150,140,360,74,lv,b,t,lid='0a1a50 14307c 2450ac 3c74d0 649ae6 9cc4f6 d8ecff');fr=lp(150,390,q)+16*np.sin(X*.07+t*4)+10*n6+8*n20;k=(Y<fr)&(BB<np.clip((fr-Y)/36,0,1));im[k]=c[k]
    k=(np.abs(X-162)<42)&(Y>236)&(Y<306);im[k]=ramp(np.clip(.88-.10*(X-150)/60+.02*n2,0,.99),hx('8a8496 b0aabc d2ccd8 ece8ee fcfafc'),.6).astype(np.uint8)[k];e=(np.abs(np.abs(X-162)-42)<1)&(Y>236)&(Y<306)|(np.abs(X-162)<43)&((np.abs(Y-236)<1)|(np.abs(Y-306)<1));im[e]=INK;txt(im,(162,262),'URINE',VT(32),(30,22,44),'mm')
    for i in range(3):im[282+i*7:284+i*7,132:132+(56,44,50)[i]]=(150,144,166)
    return im
# ------------------------------------------------ smoke and fire
_fr=np.random.default_rng(8);EMB=[(_fr.uniform(-60,60),_fr.uniform(0,1),_fr.uniform(.4,1.)) for _ in range(40)]
def _fn(dy,s,k):return np.roll(noise(H,W,s,k),int(dy)%H,0)
_F1,_F2,_S1,_S2=noise(H,W,9,71),noise(H,W,17,72),noise(H,W,15,73),noise(H,W,34,74)
def fire(t,q):
    """q 0..1 flame dies, yellow smoke swells"""
    im=ramp(np.clip(.20+.05*n20+.02*n2+(.45-.25*q)*np.exp(-(((X-150)/130)**2+((Y-400)/150)**2)),0,.99),hx('050610 0a0e20 101a34 1a2a4a 2c3a5e 5a4454 965a3a'),.9).astype(np.uint8)
    for i in range(40):x,y=(i*83)%W,(i*57)%210;im[y,x]=(190,200,230)
    k=Y>404+3*n6;im[k]=ramp(np.clip(.34+.07*n2+.10*n6+(.45*(1-q*.7))*np.exp(-(((X-150)/70)**2+((Y-420)/26)**2)),0,.99),hx('08080e 14121a 241c22 3a2a2a 5e3e30 965c34 da9040'),.9).astype(np.uint8)[k]
    # smoke first, so the flame stands in front of it
    yy=380-Y;h=np.clip(yy/360.,0,1);wd=(12+84*h**.8)*(.45+.75*q);cx=150+16*np.sin(Y*.018+t*1.5)*h*2+6*np.sin(Y*.05+t*2.3);n=.62*np.roll(_S1,-int(t*62)%H,0)+.55*np.roll(_S2,-int(t*38)%H,0);d=1-np.abs(X-cx)/wd+.42*n;al=np.clip(d*1.4,0,1)*np.clip(yy/26.,0,1)*(.15+.95*q)*(1-.25*h);sm=ramp(np.clip(.52+.20*n-.20*(X-cx)/wd*.8+.10*h,0,.99),hx('4a3006 7a5410 aa7c1c d2a42e eec64c fae080 fff2b8'),.95).astype(np.uint8);k=(yy>0)&(BB<al);im[k]=sm[k]
    # logs
    for (x0,y0,x1,y1) in((82,424,214,396),(88,394,220,424),(112,432,196,428)):
        a=np.array([x0,y0],float);b=np.array([x1,y1],float);u=b-a;L=np.hypot(*u);u/=L;s=(X-x0)*u[0]+(Y-y0)*u[1];n_=-(X-x0)*u[1]+(Y-y0)*u[0];k=(s>0)&(s<L)&(np.abs(n_)<9.5);v=.40+.32*np.sqrt(np.clip(1-(n_/9.5)**2,0,1))-.030*n_+.09*np.sin(s*.33+2*n6)+.04*n1;im[k]=ramp(np.clip(v,0,.99),hx('140808 2a1210 46201a 6a3626 925238 ba7a54'),.9).astype(np.uint8)[k];e=(s>-1)&(s<L+1)&(np.abs(np.abs(n_)-9.5)<1);im[e]=INK;c=((X-x1)/5.)**2+((Y-y1)/9.5)**2;im[c<1]=(206,150,96);im[(c<1)&(np.sin(c*9)>.4)]=(150,96,58);im[np.abs(c-1)<.14]=INK
    em=(np.abs(Y-412-5*np.sin(X*.1))<9)&(np.abs(X-150)<62)&(n2+.4*math.sin(t*7)>.5);im[em]=(255,140,40);im[em&(n1>.9)]=(255,226,130)
    hh=lp(228,34,q**.8);ww=lp(66,26,q);f=np.zeros((H,W));y1=(412-Y)/hh;nn=.55*np.roll(_F1,-int(t*150)%H,0)+.45*np.roll(_F2,-int(t*96)%H,0);cx=150+9*np.sin(Y*.04+t*7)*np.clip(y1,0,1)
    for i,(o,s) in enumerate(((0,1.),(-24,.62),(26,.70))):g=1-np.abs(X-cx-o*(ww/60))/(ww*s*np.clip(1.06-y1/s,0,1)**.62*(.55+.6*np.clip(y1*5,0,1))+1e-6);f=np.maximum(f,np.where((y1>0)&(y1<s*1.04),g+.26*nn,0))
    k=f>.08;im[k]=ramp(np.clip(.10+.95*f-.10*y1,0,.99),hx('8a1408 c42c0c ee5a14 fc8e24 ffbe44 ffe684 fffbdc'),.8).astype(np.uint8)[k]
    for x,p,s in EMB:
        u=(t*s*.6+p)%1;yy=400-250*u*(1-.6*q);xx=150+x*(1-.7*q)+14*math.sin(u*9+p*20)
        if s>q*.95 and u<.9:im[int(yy):int(yy)+2,int(xx):int(xx)+2]=(255,200,90) if u<.5 else (230,90,40)
    return im
# ------------------------------------------------ gauges and the chart
def hud(v,t,vir,yel,q=1.):
    y=int(lp(-62,22,q));hh=48
    if y<0:return
    for x,w,nm,k,c,c2 in((9,122,'VIRUS',vir,(208,84,236),(248,176,255)),(139,122,'YELLOW',yel,(248,190,32),(255,238,150))):
        v[y+3:y+hh+3,x+3:x+w+3]=(6,4,12);v[y-1:y+hh+1,x-1:x+w+1]=(12,6,22);v[y:y+hh,x:x+w]=(26,16,44);v[y:y+2,x:x+w]=c;txt(v,(x+7,y+1),nm,VT(32),c2);n=11;f=cl(k)*n
        if nm=='VIRUS':spr_(v,PR['v2'][int(t*6)%8],x+w-15,y+16)
        else:cv2.circle(v,(x+w-15,y+16),6,(120,70,6),-1);cv2.circle(v,(x+w-15,y+16),5,(252,196,44),-1);cv2.circle(v,(x+w-17,y+14),1,(255,250,210),-1)
        for i in range(n):x0=x+6+i*10;v[y+32:y+42,x0:x0+8]=c if i<f-.5 or (i<f and int(t*12)%2) else (54,42,72);v[y+32:y+34,x0:x0+8]=c2 if i<f-.5 else (66,54,86)
VC=lambda u:np.interp(u,[0,.10,.28,.42,.52,.66,.80,1.],[0,.05,.72,.96,.86,.46,.16,.03]);YC=lambda u:np.interp(u,[0,.50,.60,.72,.84,1.],[0,.0,.10,.52,.86,.93])
def chart(t,q,q2=None):
    """two lines on one clock ; q 0..1 = how far time has run"""
    im=soft('0c0820 160e34 22184a 302462 42347c 5a4a98',150,200,180,.30,.25).copy();x0,x1,y0,y1=46,250,118,316;g=(((X-x0)%34)<1)|(((Y-y0)%33)<1);k=g&(X>x0)&(X<x1)&(Y>y0)&(Y<y1);im[k]=(78,64,128)
    U=np.linspace(0,1,240);sm=lambda f:gf(f(U),7,mode='nearest');
    for f,c,cd,c2 in((sm(YC),(250,192,36),(120,78,10),(255,240,160)),(sm(VC),(214,92,240),(92,26,112),(252,196,255))):
        n=max(2,int(240*q));xs=x0+U[:n]*(x1-x0);ys=y1-f[:n]*(y1-y0-8);yi=np.interp(X[0],xs,ys,left=999,right=999);k=(Y>yi[None])&(Y<y1)&(X>x0)&(BB<.34);im[k]=(im[k]*.35+np.array(c)*.65).astype(np.uint8)
        P=[np.stack([xs,ys],1).astype(np.int32)];cv2.polylines(im,P,False,INK,8);cv2.polylines(im,P,False,cd,6);cv2.polylines(im,P,False,c,4);cv2.polylines(im,[P[0]-[0,1]],False,c2,1)
        if f is not None:
            hx_,hy_=xs[-1],ys[-1]
            if c[2]>200:TI.virus(im,dict(S=1.),hx_,hy_,t,0,'v3')
            elif f[n-1]>.02:bead(im,hx_,hy_,9)
    im[y1:y1+3,x0-3:x1+4]=(236,226,250);im[y0-8:y1+3,x0-3:x0]=(236,226,250);cv2.fillPoly(im,[np.array([(x1+2,y1-6),(x1+13,y1+1),(x1+2,y1+8)],np.int32)],(236,226,250));txt(im,(x0+4,y1+6),'TIME',VT(32),(220,208,244))
    if q>.34:txt(im,(x0+44,y0-4),'VIRUS',VT(32),(246,170,255),'mm',INK)
    if q>.80:txt(im,(x1-38,y0-12),'YELLOW',VT(32),(255,220,90),'mm',INK)
    return im
# ------------------------------------------------ warning signs
def arm(t,q,yel=1.):
    im=soft('14040c 260814 3e0e1e 5c182a 7c263a 9c3c4e',110,160,160,.30,.30).copy();A=PR['arm'];a=A['im'].astype(float);h,w=A['m'].shape
    if 'a' not in _tc:
        sk=(a[...,0]>a[...,2]+26);g=(a@np.array([.3,.59,.11]))[...,None];b=np.where(sk[...,None],np.clip(a*.5+g*np.array([1.2,1.,.3])*.5,0,255),a);_tc['a']=b;yy,xx=np.mgrid[0:h,0:w];_tc['xy']=(xx,yy);_tc['n']=noise(h,w,7,5);_tc['bb']=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    b=_tc['a'].copy();xx,yy=_tc['xy'];nn=_tc['n'];BB_=_tc['bb']
    for i,(cx,cy,r) in enumerate(((206,300,30),(222,392,24),(188,430,17),(232,250,14))):
        k=cl(q*1.8-i*.22)
        if k<=0:continue
        d=np.hypot((xx-cx)/1.0,(yy-cy)/1.35)/(r*k)+.16*nn;m=A['m']&(d<1);z=m&(BB_<.92-.45*d);b[z]=(b[z]*np.array([.50,.30,.56])+np.array([30,6,44]));z=m&(d>.66)&(BB_<.4);b[z]=b[z]*.6+np.array([96,96,30])*.4
    b=np.clip(b,0,255).astype(np.uint8);shadow(im,A['m'],150,196,1.02,-24+1.2*math.sin(t*2),12,.5);put(im,b,A['m'],150,196,1.02,-24+1.2*math.sin(t*2));return im
_tc={}
def liver(t,q):
    o=ORG['one'];im=soft('0a0410 160820 260e30 3a1842 52285a',150,240,160,.30,.32).copy();m=o['liv']['m'];s=np.roll(np.roll(m,13,0),9,1)&~m;dim(im,s,.4);im[m]=o['liv']['im'][m];k=m&(np.clip((q*1.5-.25)+(X-230)/420.*-1*.0+.13*n20+.05*n6-(np.hypot(X-110,Y-200)/420.),0,1)>BB*.62);im[k]=o['livs']['im'][k]
    if q>.1:
        e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
        if int(t*6)%2:im[e]=(255,70,70)
    return im
def hospital(t,k):
    F=HOS['fr'];i=int(round(cl(k)*3));im=F[i]['im'].copy();P=HOS['sign'];y=(P[0][1]+P[2][1])/2;on=not(.10<(t%1.7)<.16);txt(im,(150,int(y)+1),'EMERGENCY',VT(48),(255,248,240) if on else (190,130,130),'mm',(70,8,18));return im
# ------------------------------------------------ glass pushed away
from trimesh import Trimesh as _T
def drink(im,x,y,t,sl=0.):
    """tumbler of amber drink"""
    c=im;xx=X-x;r=46;y0,y1=y-52,y+48;ry=11;a=np.clip(1-(xx/r)**2,0,1);b=(np.abs(xx)<r)&(Y>y0)&(Y<y1+ry*np.sqrt(a));s=(((X-x-20)/70)**2+((Y-y1-8)/16)**2<1)&(BB<.85);dim(c,s,.5);c[b]=(c[b]*.55+np.array([176,206,226])*.45).astype(np.uint8);lv=y-14+xx*math.tan(sl)+2*np.sin(X*.1+t*8)*abs(sl)*4;q=b&(np.abs(xx)<r-4)&(Y>lv)&(Y<y1-4);v=.52+.26*np.sqrt(a)-.22*xx/r+.06*n6-.002*(Y-y);c[q]=ramp(np.clip(v,0,.99),hx('4a1604 7c2c08 b04a10 d86e1c f29a38 fcc468 ffe6a8'),.9).astype(np.uint8)[q]
    e=((xx/(r-4))**2+((Y-lv)/9)**2<1);c[e]=(252,190,92);e=np.abs((xx/(r-4))**2+((Y-lv)/9)**2-1)<.08;c[e]=(255,232,170)
    for i,(ox,oy,ro) in enumerate(((-15,0,14),(14,6,38))):
        P=cv2.boxPoints(((x+ox,float(y-16+oy+1.5*math.sin(t*3+i))),(24,24),ro+20*sl)).astype(np.int32);z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[P],1);k=(z>0)&(BB<.72);c[k]=(c[k]*.3+np.array([236,244,250])*.7).astype(np.uint8);cv2.polylines(c,[P],True,(255,255,255),1)
    for sx,w in((-.80,4),(.78,2)):k=b&(np.abs(xx-sx*r)<w)&(BB<.7);c[k]=(248,252,255)
    c[(np.abs(np.abs(xx)-r)<1.3)&(Y>y0)&(Y<y1)]=INK;q=(xx/r)**2+((Y-y1)/ry)**2;c[(np.abs(q-1)<.07)&(Y>y1)]=INK;q=(xx/r)**2+((Y-y0)/ry)**2;c[np.abs(q-1)<.08]=INK;c[(np.abs(q-.86)<.05)]=(240,250,255)
_pl=PR['palm'];_pa=_pl['im'].astype(float);_ps=(_pa[...,0]>_pa[...,2]+26);_pg=(_pa@np.array([.3,.59,.11]))[...,None];PALM=np.where(_ps[...,None],np.clip(_pa*.5+_pg*np.array([1.2,1.,.3])*.5,0,255),_pa).astype(np.uint8)
def alcohol(t,q):
    im=soft('041c18 08302a 0e4a40 16665a 227f70 36988a',120,150,160,.30,.32).copy();wood(im,300);x=lp(150,256,q**1.3);drink(im,x,262,t,-.12*math.sin(min(1,q*2)*3.1));hx_=lp(-120,x-190,min(1,q*6)) if q>0 else lp(-150,-40,cl((t%9)));return im
def push_(im,x,y,rot=-84):shadow(im,_pl['m'],x,y,.86,rot,12,.5);put(im,PALM,_pl['m'],x,y,.86,rot)
# ------------------------------------------------ the family behind shields
def shield(im,x,y,s,q,t,c=((8,60,70),(40,170,176),(150,240,236))):
    if q<=0:return
    k=1+.35*(1-min(1,q))**2;u=(X-x)/(s*k);v=(Y-y)/(s*1.22*k);w=np.where(v<0,.92+.06*np.cos(u*3.1),.92*np.sqrt(np.clip(1-(np.clip(v,0,1))**1.9,0,1)));top=-.82-.10*np.cos(u*3.14)*(np.abs(u)<.95)+.08*np.abs(u);m=(np.abs(u)<w)&(v>top)&(v<1);z=cv2.erode(m.astype(np.uint8),np.ones((9,9)))>0;rim=m&~z;fl=z&(BB<.40*min(1,q));im[fl]=(im[fl]*.4+np.array(c[1])*.6).astype(np.uint8);gl=z&(np.abs(((u-v*.6)+t*.9)%2.4-1.2)<.13)&(BB<.6);im[gl]=np.minimum(255,im[gl].astype(int)+70).astype(np.uint8);im[rim]=ramp(np.clip(.62-.30*u-.25*v,0,.99),hx('083c46 107078 20a0a4 5ccccc b0f0ec f4fffc'),.8).astype(np.uint8)[rim];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=INK;e=z&~(cv2.erode(z.astype(np.uint8),np.ones((3,3)))>0);im[e]=(8,50,60)
def family(t,q):
    im=ROSEB.copy();k=(X<150);im[~k]=soft('0c1430 16204a 243266 364884 4c62a2 667ebc',220,150)[~k];b=1.5*math.sin(t*1.7)
    a=wife(.95*blink(t,3.1,.5),.75,0.,(.1,0));c=im.copy();shadow(c,WF['m'],82,352+b,.70,0,8,.6);put(c,a,WF['m'],82,352+b,.70);im[k]=c[k]
    A=FAT.draw(open=(blink(t,2.6),)*2,smile=.7);c=im.copy();face(c,FAT,A,222,352-b,.68);im[~k]=c[~k];im[:,148:152]=INK;im[:,149:151]=(240,200,120)
    for i,x in enumerate((80,222)):shield(im,x,384,48,cl((q-i*.22)/.18),t)
    for i in range(6):   # particles bounce off
        u=(t*.9+i/6)%1;x0=80 if i%2 else 222;an=(-.35,.25,.9)[i//2] if x0>150 else math.pi-(-.35,.25,.9)[i//2]
        if q>.5:d=lp(150,72,u*2) if u<.5 else lp(72,170,(u-.5)*2);TI.virus(im,dict(S=1.),x0+d*math.cos(an),384+d*math.sin(an),t,i,'v2')
    return im
# ------------------------------------------------ blood tube, report
def tube(t,q):
    im=soft('2a0a18 48142a 6c2440 903a56 b0546a c8707e',110,140,160,.28,.34).copy();r=36;cx=150;y0,y1=120,344;x=X-cx;s=np.roll(np.roll((np.abs(x)<r)&(Y>y0-40)&(Y<y1+20),12,0),14,1)&(BB<.85);dim(im,s,.5);bt=y1+r*.9*np.sqrt(np.clip(1-(x/r)**2,0,1));b=(np.abs(x)<r)&(Y>y0)&(Y<bt);im[b]=(im[b]*.42+np.array([184,214,230])*.58).astype(np.uint8);lv=lp(y1+20,176,q)+2.5*np.sin(X*.15+t*9)*(1-q)*2;sh=.52+.30*np.sqrt(np.clip(1-(x/r)**2,0,1))-.26*x/r+.04*n2+.04*n6;k=b&(np.abs(x)<r-4)&(Y>lv)&(Y<bt-4);im[k]=ramp(np.clip(sh-.05,0,.99),hx('200208 420612 6e0c1c 9a1826 c22c36 e2544e'),.9).astype(np.uint8)[k]
    if q<1:
        k=(np.abs(x-2*np.sin(Y*.1+t*20))<3)&(Y>y0)&(Y<lv);im[k]=(196,34,44)
    e=np.abs((x/(r-4))**2+((Y-lv)/6)**2-1)<.14;im[e&b]=(240,110,100)
    k=b&(np.abs(X-cx-0)<r-1)&(Y>226)&(Y<300);im[k]=ramp(np.clip(.66+.24*np.sqrt(np.clip(1-(x/r)**2,0,1))-.16*x/r,0,.99),hx('7a7488 a8a2b4 d0cad8 ece8f0 fcfafe'),.7).astype(np.uint8)[k]
    for i,w in enumerate((40,30,44,24)):im[240+i*13:243+i*13,cx-22:cx-22+w]=(96,88,120)
    for sx,w in((-.76,4),(-.52,1),(.80,2)):k=b&(np.abs(x-sx*r)<w)&(BB<.62);im[k]=(im[k]*.3+np.array([250,252,255])*.7).astype(np.uint8)
    e=(np.abs(np.abs(x)-r)<1.4)&(Y>y0)&(Y<y1);im[e]=INK;e=(np.abs(Y-bt)<1.4)&(np.abs(x)<r);im[e]=INK
    k=(np.abs(x)<r+7)&(Y>y0-46)&(Y<y0+12);im[k]=ramp(np.clip(.50+.28*np.sqrt(np.clip(1-(x/(r+7))**2,0,1))-.30*x/r+.12*np.sin(np.arcsin(np.clip(x/(r+7),-1,1))*30),0,.99),hx('3a2004 6a3e08 9c6610 cc9020 ecb83c fad878 fff2c0'),.8).astype(np.uint8)[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=INK;return im
def report(t,q,q2):
    im=soft('2a0a18 48142a 6c2440 903a56 b0546a c8707e',110,140,160,.28,.34).copy();y=int(lp(540,96,q));x0,x1=36,264;h=270;k=(X>x0+8)&(X<x1+8)&(Y>y+10)&(Y<y+h+10);dim(im,k,.45);k=(X>x0-2)&(X<x1+2)&(Y>y-2)&(Y<y+h+2);im[k]=INK;k=(X>x0)&(X<x1)&(Y>y)&(Y<y+h);im[k]=ramp(np.clip(.86+.02*n2-.0004*(Y-y),0,.99),hx('a8a2b0 ccc8d2 e8e4ea f8f6f8 ffffff'),.6).astype(np.uint8)[k];k&=(Y<y+40);im[k]=(58,92,176)
    if y<400:
        txt(im,(150,y+20),'BLOOD TEST',VT(32),(255,255,255),'mm')
        for i in range(2):im[y+62+i*16:y+66+i*16,56:56+(130,96)[i]]=(178,172,190)
        if y<250:
            k=(X>48)&(X<252)&(Y>y+112)&(Y<y+176);im[k]=(255,238,170);e=k&~((X>50)&(X<250)&(Y>y+114)&(Y<y+174));im[e]=(200,140,20);txt(im,(136,y+145),'HEPATITIS A',VT(32),(40,16,50),'mm')
            for i in range(3):im[y+200+i*18:y+204+i*18,56:56+(150,110,134)[i]]=(178,172,190)
            if q2>0:
                P=[(216,y+146),(226,y+157),(246,y+130)];n=2 if q2<.5 else 3;P=[np.array(P[:n],np.int32)];cv2.polylines(im,P,False,INK,9);cv2.polylines(im,P,False,(38,190,120),5)
    return im
