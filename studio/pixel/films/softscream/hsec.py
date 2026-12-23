"""painted long section of an HCM heart. wall(sq,th) cached; valves live"""
from kit import *
from scipy.interpolate import splprep,splev
from scipy.ndimage import gaussian_filter
def spl(P,n=160,closed=True):
    P=np.array(P,float)
    if closed:P=np.vstack([P,P[:1]])
    tk,_=splprep(P.T,s=0,per=closed,k=3);return np.stack(splev(np.linspace(0,1,n),tk),1)
def fill(P):
    k=np.zeros((H,360),np.uint8);cv2.fillPoly(k,[np.round(np.asarray(P)*8).astype(np.int32)],1,shift=3);return k>0
W=360;Y_,X_=np.mgrid[0:H,0:W].astype(float)
TL=np.tile(B8+.5,(66,46))[:H,:W]
DT=lambda m:cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
MUS=hx('22060c 430e16 681822 8c242a ac3634 c84c40 de6a52 ee8e6e f8b492 fed8bc')
SEP=hx('2a0610 540c18 82161e aa2228 cc342e e45038 f4744c fc9a6a ffc096 ffe4c8')
CAV=hx('12030a 240610 3a0a16 521020 6c182a 882434 a4343e')
CAVB=hx('0a0618 140c2c 201444 2e1e5c 402c76 563c90 6e52a8')
AOR=hx('3a0a10 6a161a 9c2a28 c84438 e4664e f48c6e fcb496 ffdcc6')
VEN=hx('141236 24205a 383684 5050ac 6e70cc 9294e2 babcf4')
CRM=hx('6a3a30 a06c58 cc9c80 e8c8a8 f8e6cc fffaee')
FAT=hx('6e4210 a06c1c cc982e e8c050 f8de80 fff4bc')
N1=noise(H,W,1.4,11);N2=noise(H,W,5,12);N3=noise(H,W,14,13);N4=noise(H,W,2.4,14)
AX=np.array([[150,206],[168,300],[196,410]],float)         # LV long axis
def axis_x(y):return np.interp(y,[200,300,410],[152,176,200])
def sept(y,sq,th,fl=0.):
    """x of the septal surface facing the cavity"""
    y=np.asarray(y,float);n=np.interp(y,[200,215,245,290,345,394,416],[126,125,124,130,148,176,196]);b=th*(37*np.exp(-((y-262)/33.)**2)+15*np.exp(-((y-335)/46.)**2))
    return n+b+(5*np.exp(-((y-268)/50.)**2)+9*np.exp(-((y-350)/50.)**2))*sq+fl*(3*np.exp(-((y-262)/40.)**2)+9*np.exp(-((y-345)/50.)**2))
def freew(y,sq,th,fl=0.):
    y=np.asarray(y,float);n=np.interp(y,[230,268,318,370,408,416],[240,237,235,226,212,198]);return n-th*5*np.exp(-((y-330)/60.)**2)-(20*np.exp(-((y-322)/52.)**2)+4)*sq-fl*15*np.exp(-((y-325)/55.)**2)
_c={}
PO=fill(spl([(262,132),(296,112),(332,116),(354,146),(352,186),(332,212),(306,208),(300,190),(312,172),(302,160),(284,170),(270,160)]));PC=fill(spl([(266,142),(298,122),(328,126),(344,150),(342,182),(328,202),(314,199),(311,190),(322,172),(312,152),(290,148),(272,154)]))
def wall(sq,th,fl=0.):
    key=(round(sq*10),round(th*8),round(fl*5))
    if key in _c:return _c[key]
    sq,th,fl=key[0]/10,key[1]/8,key[2]/5
    im=BG.copy();s=1-.030*sq;o=np.array([160,250.]);sh=lambda P:(np.array(P,float)-o)*[s,1-.018*sq]+o
    outer=spl(sh([(66,212),(46,250),(46,300),(68,352),(108,400),(158,440),(200,456),(232,440),(256,392),(268,330),(266,274),(254,234),(214,216),(160,206),(110,204)]))
    ap=412-6*sq-6*fl
    ys=np.linspace(207,ap-10,40);LVc=np.concatenate([np.stack([sept(ys,sq,th,fl),ys],1),[[198-2*sq,ap+2]],np.stack([freew(ys[::-1],sq,th,fl),ys[::-1]],1)[:36],[[240,234],[178,209]]])
    LVc=spl(LVc[::2],220);r0=np.linspace(228,396,20)
    rvR=np.interp(r0,[228,262,310,360,396],[101,99,107,128,146]);rvL=np.interp(r0,[228,262,310,360,396],[74,60,70,100,136])+5*sq
    RVc=spl(np.concatenate([np.stack([rvR,r0],1)[::3],np.stack([rvL,r0],1)[::-3]]),160)
    RAo=spl([(24,150),(48,122),(88,124),(112,150),(112,196),(88,222),(48,220),(26,190)]);RAc=spl([(36,154),(54,134),(86,136),(102,158),(102,190),(84,214),(54,210),(38,186)])
    LAo=spl([(178,206),(178,166),(198,134),(240,120),(280,134),(296,176),(286,218),(256,238),(214,224)]);LAc=spl([(189,203),(189,170),(206,145),(240,132),(272,144),(284,178),(274,212),(246,229),(214,217)])
    ao_=lambda g:np.array([(126-g,210),(113-g,190),(124-g,166),(124-g,120),(118-g,70),(104-g,-20),(166+g,-20),(178+g,70),(178+g,120),(176+g,166),(188+g,190),(176+g,210)],float)
    A=lambda g:np.concatenate([spl(ao_(g)[:6],60,False),spl(ao_(g)[6:],60,False)])
    MO,ML,MR,MAo,MAc,Mao,Mac,Mro,Mrc=[fill(p) for p in(outer,LVc,RVc,LAo,LAc,A(8),A(0),RAo,RAc)];MAo=MAo|PO;MAc=MAc|PC
    svc=(np.abs(X_-62-.04*(Y_-60))<17)&(Y_<140);svi=(np.abs(X_-62-.04*(Y_-60))<11)&(Y_<150)
    def tissue(m,pal,l=.55,fib=None,ol=2):
        d=DT(m);gy,gx=np.gradient(gaussian_filter(d,1.3));rim=np.clip(1-d/7.,0,1);v=l+.30*rim*(gx*.6+gy*.75)+.05*N1+.05*N3
        if fib is not None:v+=fib
        im[m]=ramp(np.clip(v,0,.99),pal,.85)[m];im[m&(d<ol)]=(22,4,10)
    def cavity(m,pal,l=.40):
        d=DT(m);im[m]=(0,0,0);shw=np.zeros((H,W));
        for i,g in enumerate((3,7,12,18)):q=np.zeros_like(m);q[g:,g//2:]=m[:-g,:-(g//2)];shw+=(m&~q)*.075
        dd=DT(m);v=l-shw+.055*N4+.06*N3+.05*np.sin(dd*.55+N2*2.2)*(dd<26)+.0007*(Y_-300);im[m]=ramp(np.clip(v,0,.99),pal,.8)[m];e=m&(dd<1.6);im[e]=(255,176,150);e=m&(dd>=1.6)&(dd<2.8);im[e]=(40,6,14)
    if True:
        tissue(svc,VEN,.55);cavity(svi,CAVB);tissue(Mro,MUS,.42);cavity(Mrc|(svi&(Y_>128)),CAVB)
        tissue(MAo,MUS,.52,.05*np.sin(DT(MAo)*1.6));cavity(MAc,CAV,.52)
        dO=DT(MO);dL=cv2.distanceTransform((~ML).astype(np.uint8),cv2.DIST_L2,5)
        lam=.085*np.sin(dL*1.05+2.0*N2+.035*(Y_-X_*.6))+.05*np.sin((Y_*.9+X_*.35)*.55+3*N2)*(N4>.2)-.08*(N4<-1.35)
        tissue(MO,MUS,.50,lam)
        # the sick septum is painted hotter
        sx=(X_>np.interp(Y_[:,0],r0,rvR+3)[:,None])&(X_<axis_x(Y_))&(Y_>205)&(Y_<430)&MO&~ML&~MR
        w=0*Y_;k=sx&(w>TL*.95);d=DT(MO&~ML);v=.50+lam*1.15+.10*np.exp(-((Y_-262)/40.)**2)+.05*N1;im[k]=ramp(np.clip(v,0,.99),SEP,.85)[k]
        cavity(MR,CAVB,.42);cavity(ML,CAV,.46)
        # trabeculae at the apex
        for i in range(7):
            y0=352+i*8;xl=sept(y0,sq,th,fl);cv2.line(im,(int(xl)+2,y0),(int(xl)+9+i%3*3,y0+9),(150,44,46),2);cv2.line(im,(int(xl)+2,y0-1),(int(xl)+8+i%3*3,y0+7),(214,92,76),1)
        # aorta
        tissue(Mao&~(Y_>212),AOR,.56,.05*np.sin(X_*1.5));cavity(Mac&(Y_<212),CAV,.60);im[(Mac|ML)&(np.abs(Y_-209)<5)&(X_>129)&(X_<174)]=im[214:215,150:151].reshape(1,3) if False else im[(Mac|ML)&(np.abs(Y_-209)<5)&(X_>129)&(X_<174)]
        j=(X_>129)&(X_<174)&(Y_>200)&(Y_<217);im[j]=ramp(np.clip(.44+.055*N4+.06*N3+.0007*(Y_-300),0,.99),CAV,.8)[j]
        mo_=fill([(192,199),(214,206),(238,216),(245,231),(234,250),(206,240),(184,224)]);im[mo_]=ramp(np.clip(.44+.055*N4+.06*N3+.0007*(Y_-300),0,.99),CAV,.8)[mo_]
        # grooves: fat and coronaries
        for(x,y)in((254,232),(262,242),(248,224),(56,218),(50,228),(64,222)):M.blob(im,x,y,8,7,FAT,(70,40,8),x)
        for(x,y)in((258,234),(55,222)):cv2.circle(im,(x,y),5,(60,8,14),-1);cv2.circle(im,(x,y),4,(214,60,52),-1);cv2.circle(im,(x-1,y-1),1,(255,200,180),-1)
        # papillary muscle
        fx=float(freew(372,sq,th,fl));hx_,hy=pap(sq,th,fl);P=spl([(fx+3,352),(fx-8,346),(hx_+6,hy+4),(hx_-2,hy-1),(hx_-7,hy+6),(hx_-2,hy+24),(fx-20,392),(fx+1,396)],80);m=fill(P);d=DT(m);im[(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&ML]=(30,5,12);v=.50+.10*np.sin((X_*.9+Y_*.42)*.9)+.05*N1-.02*(X_-hx_)+.2*np.clip(1-d/5,0,1)*(X_<hx_+6);im[m]=ramp(np.clip(v,0,.99),MUS,.8)[m]
    if len(_c)>260:_c.clear()
    _c[key]=im;return im
def pap(sq,th,fl):return 212-9*sq-5*fl,328-10*sq
BG=ramp(np.clip(.30+.10*noise(H,W,26,5)+.10*(1-Y_/H)+.45*np.exp(-(((X_-180)**2+(Y_-250)**2)/(2*150.**2))),0,.99),hx('04120f 08201c 0e322c 184a42 266a5e'),.9).astype(np.uint8)
for i in range(5):       # far ribs, very dark
    y=70+i*96;q=np.abs(Y_-y-.0016*(X_-150)**2+8*np.sin(i))<9;BG[q&(TL<.55)]=(28,74,66)
HA_=np.array([178.,210.]);HB_2=np.array([238.,234.])
def valve(im,sq,th,fl,mo,sam,ao):
    sq,th,fl=round(sq*10)/10,round(th*8)/8,round(fl*5)/5;return _valve(im,sq,th,fl,mo,sam,ao)
def _valve(im,sq,th,fl,mo,sam,ao):
    """mo 1=mitral open, sam 0..1 leaflet dragged to the septum, ao 1=aortic valve open. returns LVOT gap (px), septum x, leaflet x"""
    hx_,hy=pap(sq,th,fl);sx=float(sept(262,sq,th,fl));L=lambda a,b,k:np.array(a,float)*(1-k)+np.array(b,float)*k
    C1=[HA_,(188,236),(201,258),(205,272)];O1=[HA_,(180,238),(184,262),(190,284)];S1=[HA_,(179,228),(sx+6,250),(sx+1,268)]
    a=L(np.array(C1),np.array(O1),mo);a=L(a,np.array(S1),sam);b=L(np.array([HB_2,(226,254),(209,262),(207,275)]),np.array([HB_2,(240,256),(236,272),(228,284)]),mo)+np.array([0,0]);b[1:,0]-=4*sq
    if sam>.3:b=L(b,np.array([HB_2,(228,254),(214,268),(209,280)]),sam)
    ca,cb=[spl(q,30,False) for q in(a,b)]
    for tip,offs in((ca[-1],(-3,2)),(ca[-6],(0,)),(cb[-1],(3,7)),(cb[-7],(8,))):          # chordae
        for o in offs:
            q=np.array([tip,(tip+np.array([hx_+o,hy+2]))/2+[1.5,2],[hx_+o,hy+4]]);q=[np.round(q).astype(np.int32)];cv2.polylines(im,q,False,(40,8,16),3);cv2.polylines(im,q,False,(232,204,176),1)
    for w,q in((7,(26,5,12)),(5,(196,112,88)),(2,(240,196,160))):cv2.line(im,(186,193),(178,210),q,w)
    for c in(ca,cb):
        n=len(c);q=np.round(c).astype(int)
        for w,cl_ in((5,(26,5,12)),(4,(150,96,78)),(3,(224,186,154))):
            for i in range(n):cv2.circle(im,tuple(map(int,q[i])),max(1,int(w-1.4*i/n)) if w!=3 else max(1,int(2.6-1.2*i/n)),cl_,-1)
        for i in range(1,n-1):cv2.circle(im,(int(q[i][0]-1),int(q[i][1]-1)),0,(255,246,226),-1)
    for s,x0 in((1,127),(-1,175)):           # aortic cusps
        op=np.array([(x0,207),(x0-1*s,196),(x0+2*s,180)],float);cl0=np.array([(x0,207),(x0+13*s,206),(151-1*s,193)],float);q=spl(np.vstack([L(cl0,op,ao)[0],L(cl0,op,ao)[1],L(cl0,op,ao)[2]]),14,False) if False else None
        P=L(cl0,op,ao);u=np.linspace(0,1,16)[:,None];q=(1-u)**2*P[0]+2*u*(1-u)*P[1]+u*u*P[2];q=[np.round(q).astype(np.int32)];cv2.polylines(im,q,False,(26,5,12),6);cv2.polylines(im,q,False,(196,146,118),4);cv2.polylines(im,[q[0]-1],False,(255,240,216),1)
    yy=ca[:,1];k=(yy>228)&(yy<276);g=float(np.min(ca[k,0]-sept(yy[k],sq,th,fl)));i=int(np.argmin(np.where(k,ca[:,0]-sept(yy,sq,th,fl),99)));return max(0,g-3),float(sept(yy[i],sq,th,fl)),float(ca[i,0]),float(yy[i])
