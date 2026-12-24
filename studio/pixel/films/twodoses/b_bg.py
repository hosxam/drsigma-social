"""painted places: thigh tissue, night ward, placenta fingers, new-vessel bed, sac surroundings, sky, incubator"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twodoses')
from r3 import *
import film3 as F3
from art import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(18,8,26)
A_='/home/claude/px/vid/twodoses/a/';u8=lambda a:np.clip(a,0,255).astype(np.uint8);cl=lambda a,b,c:np.clip(a,b,c)
MUS=hx('24040e 4a0a1a 78162a a42a36 c84644 e26a58 f49a7c ffccac');FAT=hx('5a2c08 8a4c10 b87420 dc9c38 f2c25c fcdf90 fff4cc');SKI=hx('4a1c1a 7a3a2c a85c42 cc805c e4a47c f4c6a0 fee2c6');CAP=hx('30040e 5a0a18 8a1420 b82830');NGT=hx('080618 100c2a 1c1444 2c2062 40307e 5a489c 7c68ba')
def pdist(P,r=None):
    q=np.ones((H,W),np.uint8);cv2.polylines(q,[np.round(np.asarray(P)*16).astype(np.int32)],False,0,1,shift=4);return cv2.distanceTransform(q,cv2.DIST_L2,5)
def sm(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);return CubicSpline(np.arange(len(P)),P)(np.linspace(0,len(P)-1,n))
def tube(im,D,r,wall=5,lum=CAP,wl=hx('6a1424 9c2c34 cc5046 ee8468 fcc09c')):
    im[D<r+wall+1.5]=(30,4,14);k=D<r+wall;im[k]=ramp(cl(.72-.10*np.abs(D-r-wall*.4)+.05*nz(1.5,4),0,.99),wl,.8)[k];im[D<r+1]=(44,4,14);k=D<r;im[k]=ramp(cl(.46-.012*D+.07*nz(3,8),0,.99),lum,.85)[k]
def tissue():
    s=(X-112)*.559-(Y-330)*.829+3*np.sin(((X-112)*.829+(Y-330)*.559)/24.);u=(X-112)*.829+(Y-330)*.559
    g=.22+.10*nz(30,3)+.42*np.exp(-(((X-40)/110)**2+((Y-60)/120)**2));im=ramp(cl(g,0,.99),NGT,.95).astype(np.uint8)
    for x,y,r in((40,70,16),(96,34,9),(24,150,11),(120,96,7),(70,120,5)):k=(np.hypot(X-x,Y-y)<r)&(BB<.42);im[k]=u8(im[k]*.6+np.array([250,190,110])*.4)
    m=F3.cells(H,W,17,13,MUS,(26,2,12),3,rot=-.59)[0].astype(float);f=.5+.5*np.sin(u*1.5+2*nz(12,5));m=m*(.80+.20*f[...,None]);b=np.abs(((u+16*np.sin(s/40.))/88+.4)%1-.5)>.475;m[b]=m[b]*.35+np.array([170,96,84])*.35
    k=s<30;im[k]=u8(m)[k];fc=F3.cells(H,W,15,14,FAT,(80,34,8),7)[0];k=(s>=30)&(s<70);im[k]=fc[k];k=np.abs(s-30)<2.4;im[k]=(226,170,150);im[np.abs(s-32.6)<.7]=(60,10,20)
    k=(s>=70)&(s<88);v=.50+.16*np.sin(s*1.1+1.5*nz(8,3))+.08*nz(1.4,6)+.012*(s-78);im[k]=ramp(cl(v,0,.99),SKI,.8)[k];k=(s>=83)&(s<88);im[k]=ramp(cl(.78+.10*nz(1.2,3),0,.99),SKI,.8)[k];im[np.abs(s-83)<.8]=(130,56,44);im[np.abs(s-70)<1]=(110,48,24);im[np.abs(s-88.4)<1]=OL
    for x0 in(-60,20,96,150):    # little vessels in the fat
        P=np.array([(112+.829*x0+.559*z+4*math.sin(z/5.+x0),330+.559*x0-.829*z) for z in np.linspace(30,72,30)]);tube(im,pdist(P),1.4,1.6)
    V=sm([(330,560),(232,462),(146,414),(62,398),(-30,330)],90);tube(im,pdist(V),14,5)
    V2=sm([(150,414),(118,380),(98,352),(66,336),(20,300)],50);D=pdist(V2);k=(D<9);im2=im.copy();tube(im2,D,5,3);k=(D<9)&(pdist(V)>12);im[k]=im2[k]
    return dict(im=im,V=V,V2=V2)
def box(im,x0,y0,x1,y1,pal,v=.55,seed=1,ol=OL):
    x0,y0,x1,y1=[int(a) for a in(x0,y0,x1,y1)];a,b,c,d=max(0,y0),min(H,y1),max(0,x0),min(W,x1)
    if a>=b or c>=d:return
    im[max(0,y0-1):y1+1,max(0,x0-1):x1+1]=ol;q=v+.03*nz(5,seed)[a:b,c:d]+.10*(1-(Y[a:b,c:d]-y0)/(y1-y0));q=np.where((Y[a:b,c:d]<y0+2)|(X[a:b,c:d]<x0+2),q+.22,q);q=np.where((Y[a:b,c:d]>y1-3)|(X[a:b,c:d]>x1-3),q-.2,q);im[a:b,c:d]=ramp(cl(q,0,.99),pal,.8)
WL=hx('1c0c2e 2c1444 42205c 5c3074 78448a 985e9e b880b2');WD=hx('281a3e 443058 685078 907898 b8a4b8 e0d2d8 fcf4f2');BLU=hx('0c1236 182456 28407e 4064a6 6490c8 98bce2 d2e8f6');STL=hx('1c2038 3a4260 646e8e 929cb4 c0c8d4 e8ecf0 ffffff')
def moonwin(im,x0,y0,x1,y1):
    box(im,x0-9,y0-9,x1+9,y1+9,WD,.62);v=.15+.55*(Y-y0)/(y1-y0)+.03*nz(12,4);k=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);im[k]=ramp(cl(v,0,.99),hx('0a0a2c 141650 2a2478 54349a 9450a4 d47898 f8b088'),.95)[k]
    r=np.random.default_rng(3)
    for i in range(22):x,y=r.integers(x0+2,x1-2),r.integers(y0+2,y0+(y1-y0)*.55);im[y,x]=(255,244,220)
    mx,my=x0+26,y0+30;k=np.hypot(X-mx,Y-my)<13;im[k]=ramp(cl(.8+.1*nz(3,2)-.02*(X-mx),0,.99),hx('c0a070 e8d0a0 fcf0cc ffffff'),.7)[k];k=(np.hypot(X-mx,Y-my)<30)&(np.hypot(X-mx,Y-my)>=13)&(BB<.25)&(Y>y0)&(X>x0);im[k]=u8(im[k]*.7+np.array([255,230,170])*.3)
    for i in range(12):
        a=x0+i*(x1-x0)/12;h=r.integers(14,44);k=(X>=a)&(X<a+(x1-x0)/12-1)&(Y>y1-h)&(Y<y1);im[k]=(24,14,52);
        for yy in range(int(y1-h+4),int(y1-2),6):
            for xx in range(int(a+2),int(a+(x1-x0)/12-3),4):
                if r.random()<.45:im[yy:yy+2,xx:xx+2]=(255,206,110)
    c=int((x0+x1)/2);im[y0:y1,c-3:c+3]=OL;im[y0:y1,c-2:c+2]=(200,184,196);c=int(y0+(y1-y0)*.42);im[c-3:c+3,x0:x1]=OL;im[c-2:c+2,x0:x1]=(200,184,196)
def ward():
    v=.40+.04*nz(20,2)+.03*nz(1.4,5)-.10*(Y/400)+.30*np.exp(-(((X-60)/120)**2+((Y-190)/150)**2));im=ramp(cl(v,0,.99),WL,.9).astype(np.uint8);k=(X%30<1)&(Y<340);im[k]=u8(im[k]*.82)
    k=(np.abs((X%30)-15)+np.abs((Y%44)-22)<4)&(Y<336);im[k]=u8(im[k]*1.18+8)
    moonwin(im,30,60,142,230)
    # curtain at the right edge of the window
    k=(X>150)&(X<196)&(Y>36)&(Y<346);v=.5+.30*np.sin(X/3.1+.6*np.sin(Y/60.))-.0006*Y;im[k]=ramp(cl(v,0,.99),hx('4a0e2c 7a1c3e ac3450 d85c62 f49078 ffc8a0'),.8)[k];im[36:346,149:151]=OL;im[36:346,195:197]=OL;box(im,10,28,206,36,STL,.5)
    # floor
    k=Y>400;yy=np.maximum(Y-400,0);u=np.floor((X-150)/(34+yy*.20))+np.floor(yy/26);im[k]=ramp(cl(.46+.05*nz(4,3)-.16*(u%2)-.001*yy,0,.99),hx('140c2a 241a44 3c2e66 5a4a88 8070a8 aca0c8'),.85)[k];box(im,-4,384,304,402,WD,.45)
    # moonlight across the floor
    k=(Y>404)&(np.abs(X-70-(Y-404)*.5)<46)&(BB<.34);im[k]=u8(im[k]*.6+np.array([200,170,220])*.42)
    # bed at the left, monitor arm at the right
    box(im,-6,318,70,350,hx('6a80a8 96aac8 c0d0e2 e2ecf4 ffffff'),.6,3);box(im,-6,346,78,372,BLU,.55,4);box(im,-6,372,82,380,STL,.5);box(im,58,380,64,452,STL,.4);box(im,8,380,14,452,STL,.4);box(im,70,280,76,376,STL,.5)
    box(im,262,170,268,470,STL,.55);box(im,240,466,292,474,STL,.45);box(im,212,92,298,172,hx('10122a 20243e 3a4060 5c6484 8890ac'),.5);im[100:164,219:293]=(6,16,26)
    return im
SYN=hx('240a3c 3e1660 5e2c88 8048ac a46cca c898e0 e8c8f4');STR=hx('4a1230 7a2a48 a84c60 cc747c e8a29c f8ccc0 ffeadf')
FG=((44,196,40),(152,140,47),(262,226,42))
def villi():
    v=.36+.10*nz(9,3,2.2)+.05*nz(2,4);im=ramp(cl(v,0,.99),hx('1c0210 3a0618 5e0c22 86182c ae2c38 d04c4a'),.95).astype(np.uint8);ds=[];LP=[]
    for x,t,r in FG:ds.append(np.hypot(X-x-6*np.sin(Y/46.+x),np.minimum(Y-t-r,0))-r-3*np.sin(Y/31.+x))
    d=np.min(ds,0);i=np.argmin(ds,0);u=np.choose(i,[np.where(Y<t+r,np.arctan2(X-x,-(Y-t-r))*r,np.sign(X-x)*(r*1.57+Y-t-r)) for x,t,r in FG]);fr=2.5+2.5*np.sin(u*1.35);k=(d<fr)&(d>=-1);im[k]=ramp(cl(.62+.2*np.sin(u*1.35),0,.99),SYN,.8)[k];k=(d<fr+1.2)&(d>=fr);im[k]=(26,4,30)
    k=(d<0)&(d>-12);q=((u/19.)%1)-.5;v=.46+.08*nz(2,7)-.02*np.abs(d+6)+.10*np.cos(q*6.28);im[k]=ramp(cl(v,0,.99),SYN,.85)[k];e=((q*19)/5.6)**2+((d+6)/3.2)**2;kk=k&(e<1.35);im[kk]=(28,8,50);kk=k&(e<1);im[kk]=ramp(cl(.62-.4*e+.1*nz(1.2,3),0,.99),hx('2a1460 4a2a94 7450c4 a888e8'),.8)[kk];im[(np.abs(d+12.6)<1)]=(50,8,40);im[(np.abs(d+14.4)<.8)]=(250,206,190)
    st=F3.cells(H,W,15,12,STR,(96,26,54),11)[0];k=d<-15.2;im[k]=st[k]
    for x,t,r in FG:
        a=r*.46;b=t+r*.78;P=[(x+6*math.sin(520/46.+x)-a,560),(x+6*math.sin(400/46.+x)-a,400),(x+6*math.sin((b+60)/46.+x)-a,b+60),(x-a*.86,b+4),(x,b-a*.62),(x+a*.86,b+4),(x+6*math.sin((b+60)/46.+x)+a,b+60),(x+6*math.sin(400/46.+x)+a,400),(x+6*math.sin(520/46.+x)+a,560)];P=sm(P,140);LP.append(P);tube(im,pdist(P),7.5,2.6)
    return dict(im=im,d=d,LP=LP)
CSF=hx('062a56 0c4684 1c6cb0 3c98d0 70c4e6 b0e6f6 ecfcff');GMC=hx('1a0a30 2e1450 482274 663a98 885abc ac84d8 d2b6ee')
VP=[[(-20,452),(40,420),(88,350),(70,280),(120,226),(196,214),(250,176),(320,190)],[(88,350),(150,336),(196,300),(192,240),(196,214)],[(150,336),(196,384),(262,372),(320,410)],[(196,384),(180,440),(214,490),(200,540)],[(70,280),(24,236),(-20,230)],[(120,226),(104,186),(140,160),(196,214)]]
def bed_():
    s0=112+5*np.sin(X/34.);d=Y-s0;im=ramp(cl(.62-.002*Y+.06*np.sin(Y/7.+X/23.+nz(16,2))+.10*np.exp(-(((X-70)/70)**2+((Y-30)/60)**2)),0,.99),CSF,.95).astype(np.uint8)
    c=F3.cells(H,W,8.5,7.5,GMC,(16,4,34),21,jit=.36)[0].astype(float);f=.92+.12*nz(24,5);k=d>0;im[k]=u8(c*f[...,None])[k]
    q=((X/13.)%1)-.5;k=(d>0)&(d<18);im[k]=ramp(cl(.60+.14*np.cos(q*6.28)-.012*d+.05*nz(1.5,3),0,.99),hx('3a1a3e 6a3260 9c5480 c87ea0 eab0c0 ffe0dc'),.85)[k];im[k&(np.abs(q)>.455)]=(60,18,56);e=(q*13/3.6)**2+((d-10)/5.)**2;im[(d>0)&(e<1.4)]=(40,10,50);kk=(d>0)&(e<1);im[kk]=(110,70,170);im[np.abs(d)<1.1]=(40,10,40);k=(d<0)&(d>-6)&(np.sin(X*1.9+np.sin(X))>.3);im[k]=(214,150,190);im[np.abs(d-18)<1]=(60,14,50)
    PS=[sm(p,70) for p in VP];DD=np.stack([pdist(p) for p in PS]);R=np.array([1.,.84,.80,.72,.76,.70]);D=np.min(DD/R[:,None,None],0);w=np.exp(-(((X-196)/30)**2+((Y-214)/26)**2));return dict(im=im,D=D.astype(np.float32),w=w.astype(np.float32),P=PS,R=R,d=d.astype(np.float32))
def around():
    im=F3.cells(H,W,16,13,hx('3a0c20 641a30 903044 b84c58 d87470 f0a28e fccab0'),(44,6,22),31)[0].astype(np.uint8)
    for P in([(-20,60),(40,96),(20,200),(-20,210)],[(320,60),(276,90),(296,190),(320,200)],[(-20,330),(30,330),(40,420),(-20,470)],[(320,330),(284,320),(262,430),(320,460)],[(150,330),(152,440),(90,500),(60,540)],[(110,206),(104,216),(110,306),(60,320),(20,320)],[(196,206),(200,216),(196,306),(250,316),(290,316)]):tube(im,pdist(sm(P,60)),6,2.2)
    return im
def sky():
    r=np.random.default_rng(6);a=ramp(cl(.10+.55*(Y/400.)+.04*nz(20,3),0,.99),hx('0a0a2c 12144a 20206c 3a2c8c 5e3e9c 8a56a4'),.95).astype(np.uint8)
    for i in range(70):x,y=r.integers(0,W),r.integers(0,340);a[y:y+1+(i%6==0),x:x+1+(i%6==0)]=(255,240,214)
    b=ramp(cl(.10+.60*(Y/400.)+.04*nz(20,3),0,.99),hx('3a3c94 6058ac 9070b8 c68cb4 eeac9c fccc98'),.95).astype(np.uint8);k=nz(22,8,3.)>1.0;b[k&(BB<.6)]=u8(b[k&(BB<.6)]*.6+np.array([255,226,214])*.4)
    led=np.zeros((H,W),bool);led[392:]=True
    for q,g in((a,.62),(b,.9)):
        v=.52+.10*np.sin(Y/3.+1.6*nz(9,4,6.))+.04*nz(1.5,3)-.0012*(Y-392);z=ramp(cl(v,0,.99),hx('1c1240 342060 503686 7454a8 9c7ec8 c8b0e2'),.85).astype(float)*g;q[led]=u8(z)[led];q[392:396]=u8(np.array([236,206,240])*g);q[389:392]=OL
    return a,b
def incub():
    v=.20+.05*nz(26,3)+.60*np.exp(-(((X-150)/130)**2+((Y-170)/140)**2));im=ramp(cl(v,0,.99),hx('140a26 2a1440 48245c 743c70 a85e7a d88c80 f8c090 ffe8c0'),.95).astype(np.uint8)
    # lamp
    box(im,96,-4,204,30,STL,.55);im[30:38,104:196]=OL;im[30:37,106:194]=(255,236,170);k=(Y>38)&(Y<140)&(np.abs(X-150)<46+(Y-38)*.7)&(BB<.30*(1-(Y-38)/140));im[k]=u8(im[k]*.6+np.array([255,226,160])*.45)
    box(im,34,376,266,470,STL,.60,3);box(im,20,364,280,380,WD,.75,5);box(im,50,396,128,440,hx('10122a 20243e 3a4060 5c6484'),.5)
    for i,cc in enumerate(((90,230,170),(255,200,90),(250,120,130))):cv2.circle(im,(158+i*32,418),10,OL,-1);cv2.circle(im,(158+i*32,418),8,cc,-1);cv2.circle(im,(155+i*32,415),2,(255,255,255),-1)
    for x in(52,238):box(im,x,470,x+12,500,STL,.4);cv2.circle(im,(x+6,504),9,OL,-1);cv2.circle(im,(x+6,504),6,(110,116,140),-1)
    box(im,40,338,260,366,hx('8a6a9c b094bc d4bcd6 eedeec ffffff'),.62,6)      # mattress
    fr=np.zeros((H,W,3),np.uint8);fm=np.zeros((H,W),bool)
    def rr(a,b,c,d,r):return np.hypot(np.maximum(np.maximum(a+r-X,X-c+r),0),np.maximum(np.maximum(b+r-Y,Y-d+r),0))-r
    k=rr(26,142,274,380,34);k=np.where(Y>366,99,k)
    e=np.abs(k+2)<3;fr[e]=ramp(cl(.62-.0012*(X+Y)+.2*(k<-2),0,.99),hx('4a6a90 7aa0c0 b0d4e6 e4f8ff ffffff'),.8)[e];fm|=e;o=(np.abs(k-1.6)<.9)|(np.abs(k+5.4)<.7);fr[o]=(30,26,60);fm|=o
    g=(k<-6)&(((np.abs(X-.42*Y-6)<9)|(np.abs(X-.42*Y+14)<3)))&(BB<.42);fr[g]=(226,246,255);fm|=g;g=(k<-6)&(np.abs(X-.42*Y-150)<5)&(BB<.3);fr[g]=(226,246,255);fm|=g
    for x in(82,218):
        q=np.hypot(X-x,(Y-322)*1.05);o=(q<27)&(q>17);fr[o]=ramp(cl(.62-.012*(X-x)-.014*(Y-322),0,.99),STL,.8)[o];fm|=o;o=(np.abs(q-27.6)<.9)|(np.abs(q-16.6)<.8);fr[o]=OL;fm|=o
    return dict(im=im,fr=fr,fm=fm)
if __name__=='__main__':
    O=dict(tis=tissue(),ward=ward(),vil=villi(),bed=bed_(),arr=around(),sky=sky(),inc=incub());pickle.dump(O,open(A_+'bg.pkl','wb'));q=O['inc']['im'].copy();q[O['inc']['fm']]=O['inc']['fr'][O['inc']['fm']]
    a=np.concatenate([O['tis']['im'],O['ward'],O['vil']['im'],O['bed']['im'],O['arr'],O['sky'][0],O['sky'][1],q],1);cv2.imwrite('/home/claude/px/vid/twodoses/t/bg.png',a[...,::-1])
