"""eye-test room, chart, his face, bottle, planner"""
from eng import *
from mfac import Man,ld
OL=(20,3,10);TB=np.tile(B8+.5,(66,38))[:H,:W]
SHT=hx('0c1030 161e4c 22306e 304690 4260b0 5a7cca 7a9ade 9ebaec c4d8f6 e4eefc')
class Him(Man):
    def __init__(s,n):
        super().__init__(n);im=s.im;y,x=np.mgrid[0:s.h,0:s.w];col=np.interp(np.arange(s.w),[0,60,84,110,150,190,216,240,300],[285,285,289,319,333,319,289,285,285])[None]+0*y
        lum=(im@np.array([.3,.59,.11]))/255;b=np.tile(B8,(66,38))[:s.h,:s.w];sk=(im[...,0].astype(int)>im[...,2]+18)
        k=s.m&(y>col)&sk;im[k]=SHT[np.clip((lum*1.05*9+b*.8).astype(int),1,9)][k];d=y-col
        mb=cv2.medianBlur(im,9);e=s.m&(d>12)&(im.sum(-1)<150)&(cv2.erode(s.m.astype(np.uint8),np.ones((7,7)))>0);e=cv2.dilate(e.astype(np.uint8),np.ones((3,3)))>0;e&=s.m&(d>12)&(y<400);im[e]=mb[e]
        bn=s.m&(d>=0)&(d<11)&(x>78)&(x<222);im[bn]=SHT[np.clip((lum*.5*9+b*.7+1.2-.12*abs(d-5)).astype(int),0,8)][bn]
        for a,q in((0,1.6),(10,11.3)):e=s.m&(d>=a)&(d<q)&(x>76)&(x<224);im[e]=(12,14,34)
        for i in range(3):yy=361+i*34;cv2.circle(im,(150,yy),3,(24,30,66),-1);cv2.circle(im,(150,yy-1),2,(220,232,250),-1)
        e=s.m&(np.abs(x-150-7)<1)&(y>col+11);im[e]=(30,42,96);s.im=im;s.C={}
HIM=Him('man')
def backhead():
    """the same head from behind: hair where the face was"""
    im,m=HIM.im.copy(),HIM.m;y,x=np.mgrid[0:H,0:W];r=np.random.default_rng(2);n=GF_(r.standard_normal((H,W)),(2.6,.6));n/=n.std()
    q=((x-150)/88.)**2+((y-145)/116.)**2;hair=m&(((q<1)&(y<219+10*np.sin(x/9.)))|((np.abs(x-150)<70)&(y<219)));v=.34+.13*n+.34*np.clip(-(x-150)*.006-(y-133)*.004,-.6,.7)
    im[hair]=qr(v,hx('08080c 100f16 191722 24212e 322e3c 443f4e 5c5666 7a7484'),np.tile(B8,(66,38))[:H,:W])[hair];b=m&~hair&(np.abs(x-150)<66)&(y<291);v=.40-.0022*(x-150)-.10*np.exp(-((y-229)/14.)**2)+.03*n;im[b]=qr(v,hx('2a100c 48201a 6a3626 8a4c32 a86440 c07e52 d69a6a e6b486'),np.tile(B8,(66,38))[:H,:W])[b]
    e=m&(y>286);q=.52-.0016*(x-150)+.10*np.sin((x-150)/16.)*np.exp(-((y-420)/90.)**2)+.05*n-.16*np.exp(-((y-290)/9.)**2);im[e]=qr(q,SHT,np.tile(B8,(66,38))[:H,:W])[e];e=m&(y>284)&(y<299)&(np.abs(x-150)<74);im[e]=qr(.26+.02*n,SHT,np.tile(B8,(66,38))[:H,:W])[e];e=m&(np.abs(y-299)<1.2)&(np.abs(x-150)<74);im[e]=(12,14,34);return im,m
from scipy.ndimage import gaussian_filter as GF_
BKH=backhead()
# ------------------------------------------------ chart: 900 x 1560, looked at through its own camera
CW,CHH=900,1560;ROWS=[('K',250,250),('R D',150,480),('H V N',104,660),('C O S Z',76,808),('N K D R H',56,928),('V S O C Z K',40,1024),('D H N R V C',29,1100)]
LET={'K':['1000110001','1001100011','1011000110','1110001100','1100011000','1110001100','1011000110','1001100011','1000110001']}
def glyph(ch,s):
    """square-block letter drawn on a 5 x 5 grid, s px high"""
    k=5;n=np.zeros((60,60),np.uint8);w=12;L=lambda a,b,t=w:cv2.line(n,a,b,1,t);R=lambda x0,y0,x1,y1:n.__setitem__((slice(y0,y1),slice(x0,x1)),1)
    if ch=='K':R(0,0,12,60);cv2.fillPoly(n,[np.array([(44,0),(60,0),(28,34),(17,34),(12,30)])],1);cv2.fillPoly(n,[np.array([(20,28),(32,20),(60,60),(43,60)])],1)
    elif ch=='R':R(0,0,12,60);R(0,0,46,12);R(0,25,46,37);cv2.ellipse(n,(42,18),(18,19),0,-90,90,1,-1);n[12:25,12:40]=0;cv2.ellipse(n,(40,18),(8,7),0,-90,90,0,-1);cv2.fillPoly(n,[np.array([(22,34),(38,34),(60,60),(43,60)])],1)
    elif ch=='D':cv2.ellipse(n,(28,30),(32,30),0,-90,90,1,-1);R(0,0,28,60);cv2.ellipse(n,(27,30),(20,18),0,-90,90,0,-1);n[12:48,12:27]=0
    elif ch=='H':R(0,0,12,60);R(48,0,60,60);R(0,24,60,36)
    elif ch=='V':cv2.fillPoly(n,[np.array([(0,0),(14,0),(30,42),(46,0),(60,0),(36,60),(24,60)])],1)
    elif ch=='N':R(0,0,12,60);R(48,0,60,60);cv2.fillPoly(n,[np.array([(0,0),(14,0),(60,60),(46,60)])],1)
    elif ch in'CO':
        cv2.circle(n,(30,30),30,1,-1);cv2.circle(n,(30,30),18,0,-1)
        if ch=='C':n[24:36,34:]=0
    elif ch=='S':
        cv2.ellipse(n,(30,18),(29,18),0,0,360,1,-1);cv2.ellipse(n,(30,42),(29,18),0,0,360,1,-1);cv2.ellipse(n,(30,18),(17,7),0,0,360,0,-1);cv2.ellipse(n,(30,42),(17,7),0,0,360,0,-1);n[17:25,40:]=0;n[36:43,0:20]=0
    elif ch=='Z':R(0,0,60,12);R(0,48,60,60);cv2.fillPoly(n,[np.array([(43,10),(60,10),(17,50),(0,50)])],1)
    return cv2.resize(n,(s,s),interpolation=0)>0
BX=(110,60,790,1200);ROWB=[]
def mkchart():
    Y,X=np.mgrid[0:CHH,0:CW].astype(np.float32);n=cv2.resize(noise(260,150,1.6,5).astype(np.float32),(CW,CHH),interpolation=0);n2=cv2.resize(noise(260,150,9,6).astype(np.float32),(CW,CHH),interpolation=0);x0,y0,x1,y1=BX;q=6
    b=np.repeat(np.repeat(tileb(CHH//q+1,CW//q+1),q,0),q,1)[:CHH,:CW];d=np.maximum(np.maximum(x0-X,X-x1),np.maximum(y0-Y,Y-y1));glow=np.exp(-np.clip(d,0,999)/230.)
    im=qr(.10+.55*glow+.035*n+.05*n2,hx('041016 07202a 0c3640 145460 1f7680 3a9a9c 6cc0b8 aae2d2'),b)
    dd=(Y>1330);im[dd]=qr(.08+.40*glow+.03*n,hx('06080e 0c121c 141e2c 1f2e40 30445a 486076 688296'),b)[dd];im[(np.abs(Y-1330)<7)]=(8,14,20);im[(np.abs(Y-1342)<5)]=(70,120,130)
    im[(d<26)]=(10,14,20);k=d<21;im[k]=qr(.62-.0005*(Y-600)+.03*n,hx('28343c 465660 6c7e88 98a8b0 c4d0d4 eef4f4'),b)[k];im[d<5]=(10,14,20);k=d<=0;im[k]=qr(.80+.12*np.exp(-((X-450)/420)**2-((Y-560)/640)**2)-.02*n2,hx('b8ccc4 d4e4d8 e8f2e4 f6faee fffff8'),b)[k]
    for s,h,yc in ROWS:
        L_=s.split();gap=h*.95 if len(L_)>2 else h*.9;w=len(L_)*h+(len(L_)-1)*gap;x=450-w/2;y=yc-h//2
        for ch in L_:
            g=glyph(ch,h);im[y:y+h,int(x):int(x)+h][g]=(16,18,26);x+=h+gap
        ROWB.append((450-w/2,y,450+w/2,y+h))
    return im
CHART=mkchart()
def chart(cx,cy,z,src=None):
    """camera on the chart: centre (chart px) and zoom (screen px per chart px)"""
    A=np.float32([[1/z,0,cx-VW/2/z],[0,1/z,cy-VH/2/z]]);v=cv2.warpAffine(CHART if src is None else src,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return v,lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2)
def tick(v,x,y,s,k=1.,col=(40,220,140)):
    P=[(x-s,y),(x-s*.3,y+s*.75),(x+s,y-s*.9)];n=bez(P,2) if 0 else P
    q=[P[0],(lp(P[0][0],P[1][0],cl(k*2)),lp(P[0][1],P[1][1],cl(k*2)))]
    if k>.5:q.append((lp(P[1][0],P[2][0],cl(k*2-1)),lp(P[1][1],P[2][1],cl(k*2-1))))
    q=[np.round(q).astype(np.int32)];w=max(2,int(s*.45));cv2.polylines(v,q,False,(6,40,30),w+3);cv2.polylines(v,q,False,col,w);cv2.polylines(v,[q[0]-1],False,(200,255,226),max(1,w//3))
def blurchart(cx,cy,z,k,t):
    v,p=chart(cx,cy,z)
    if k<=0:return v,p
    Y,X=np.mgrid[0:VH,0:VW].astype(np.float32);d=np.exp(-((X-VW/2)/120)**2-((Y-VH/2)/150)**2);a=k*9*d;mx=X+a*np.sin(Y/13+t*2)+.6*a*np.sin(X/9-t);my=Y+a*np.sin(X/15-t*1.6)
    w=cv2.remap(v,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g=cv2.GaussianBlur(w,(0,0),.6+6.5*k).astype(np.float32);g=g-26*k*d[...,None]*np.array([1,.9,1.1]);q=20.;return np.clip(np.floor(g/q+BV[...,None])*q,0,255).astype(np.uint8),p
WALLB=None
def room(t):
    global WALLB
    if WALLB is None:
        v,_=chart(250,700,.62);c=cv2.resize(cv2.resize(CHART[100:1500,60:860],(100,174),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);WALLB=(c*.0).astype(np.uint8)
        n=noise(H,W,1.2,3);n2=noise(H,W,20,4);WALLB=qr(.20+.24*np.exp(-((X_-40)/130)**2-((Y_-190)/210)**2)+.05*n2+.02*n,hx('041016 07202a 0c3640 145460 1f7680 3a9a9c 6cc0b8'),np.tile(B8,(66,38))[:H,:W])
        # a cabinet with trial lenses behind him
        I=Image.fromarray(WALLB);d=ImageDraw.Draw(I)
        for j in range(4):
            y=70+j*92;d.rectangle((206,y,310,y+80),fill=(9,34,44),outline=(3,12,18));d.rectangle((210,y+4,306,y+8),fill=(30,92,104))
            for i in range(3):
                x=222+i*28;cc=[(214,150,60),(70,170,200),(190,70,90)][(i+j)%3];d.ellipse((x-9,y+30,x+13,y+52),fill=(4,16,22),outline=cc);d.ellipse((x-6,y+33,x+10,y+49),fill=(38,100,116));d.line((x-3,y+38,x+2,y+35),fill=(190,236,240))
        WALLB=np.array(I)
    return WALLB.copy()
def him(t,dx=0,dy=0,sc=1.,**k):
    q=(t%2.9)-2.1;bl=max(0.,1-abs(q)/.09);im=room(t);k.setdefault('smile',.3);k.setdefault('gaze',(-1,0));f=HIM.face(open=(1-bl,1-bl),pup=(2.3,2.3),**k);y=284+dy+1.4*math.sin(t*2.1);s=np.roll(np.roll(HIM.m,8,0),9,1);a=put(np.zeros_like(im),HIM.im,s,150+dx,y,sc);im[a]=(im[a]*.55).astype(np.uint8);m=put(im,f,HIM.m,150+dx,y,sc)
    k=m&(TB<np.clip((X_-150-dx)/170.,0,.55));im[k]=(im[k]*np.array([.52,.56,.70])).astype(np.uint8);return im     # light comes from the chart
def back(v,t,y=0,x=0,sc=1.):
    """his head and shoulders in front of the chart, lit round the edge"""
    im=np.zeros((H,W,3),np.uint8);a,m=BKH;k=put(im,a,m,150+x,330+y+1.4*math.sin(t*2),sc);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;in_=k&~(cv2.erode(k.astype(np.uint8),np.ones((5,5)))>0)
    q=im.copy();q[k]=(im[k]*np.array([.42,.46,.60])).astype(np.uint8);z=in_&(TB<.85);q[z]=np.clip(im[z]*.6+np.array([70,130,120]),0,255);s=np.s_[20:20+VH,15:15+VW];w=o[s]&~k[s];v[w]=(4,8,12);v[k[s]]=q[s][k[s]];return v
def bottle(v,x,y,sq=0.):
    """plain dropper bottle held upside down, no brand"""
    I=Image.fromarray(v);d=ImageDraw.Draw(I);w=int(27-5*sq)
    d.rounded_rectangle((x-w-2,y-118,x+w+2,y-30),9,fill=OL);d.rounded_rectangle((x-w,y-116,x+w,y-32),8,fill=(226,238,244));d.rectangle((x-w+5,y-108,x-w+10,y-42),fill=(255,255,255));d.rectangle((x+w-9,y-110,x+w-2,y-38),fill=(160,186,204));d.rectangle((x-w,y-98,x+w,y-58),fill=(40,150,160));d.rectangle((x-w,y-98,x+w,y-94),fill=(120,220,220))
    d.polygon([(x-16,y-32),(x+16,y-32),(x+7,y-12),(x-7,y-12)],fill=(206,222,232),outline=OL);d.polygon([(x-7,y-13),(x+7,y-13),(x+3,y),(x-3,y)],fill=(240,248,250),outline=OL);v[:]=np.array(I)
    # drop icon on the band
    cv2.circle(v,(x,y-74),7,(255,255,255),-1);cv2.fillPoly(v,[np.array([(x-6,y-78),(x+6,y-78),(x,y-91)])],(255,255,255))
def eyeicon(v,x,y,s,col=(20,150,138),k=1.):
    if k<=0:return
    w=int(s*1.5);h=max(1,int(s*.8*k));cv2.ellipse(v,(x,y),(w+2,h+2),0,0,360,(18,14,24),-1);cv2.ellipse(v,(x,y),(w,h),0,0,360,(250,250,244),-1);r=int(min(h,s*.62));cv2.circle(v,(x,y),r,col,-1);cv2.circle(v,(x,y),max(1,r//2),(10,10,18),-1);v[y-r//2:y-r//2+2,x-r//2:x-r//2+2]=(255,255,255)
def page(v,x,y,w,h,top,mid,flip=0.):
    """tear-off page"""
    x0,y0=x-w//2,y-h//2
    for o in(8,4):v[y0+o:y0+h+o,x0+o//2:x0+w+o//2]=(200,190,168) if o==4 else (18,14,22);cv2.rectangle(v,(x0+o//2,y0+o),(x0+w+o//2,y0+h+o),(18,14,22),1)
    v[y0-2:y0+h+2,x0-2:x0+w+2]=(18,14,22);v[y0:y0+h,x0:x0+w]=CREAM[y0:y0+h,x0:x0+w];v[y0:y0+34,x0:x0+w]=(24,132,130);v[y0:y0+3,x0:x0+w]=(130,226,214);txt(v,(x,y0+19),top,VT(32),(255,255,244),'mm')
    for a in(x0+22,x0+w-26):v[y0-9:y0+8,a:a+5]=(40,30,40);v[y0-9:y0+8,a+1]=(214,214,224)
    if mid:txt(v,(x,y0+34+(h-34)//2),mid,VT(48),(34,24,34),'mm')
    if flip>0:
        hh=int((h-34)*(1-flip));
        if hh>2:v[y0+34:y0+34+hh,x0:x0+w]=CREAM[y0+34:y0+34+hh,x0:x0+w];yy=y0+34+hh;c=int(16*math.sin(math.pi*flip));v[yy:yy+c,x0:x0+w]=(214,204,182);v[yy+c-1:yy+c+1,x0:x0+w]=(18,14,22)
if __name__=='__main__':
    a,_=chart(450,700,.30);back(a,0,60,0,1.);b,_=chart(450,1060,.62);c=him(0)[20:500,15:285];d,_=blurchart(450,1060,.62,1,1);e=(d*.4).astype(np.uint8);bottle(e,80,200);eyeicon(e,200,150,20);page(e,135,340,170,130,'EVERY','1 YEAR')
    tick(b,220,300,14);cv2.imwrite(HERE+'t2.png',cv2.resize(np.concatenate([a,b,c,d,e],1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
