"""painted insides: a vein that opens, the blocked artery and the balloon, the drip"""
from kit import *
import kit
_b=kit._b;X,Y=X_,Y_
HERE='/home/claude/px/vid/rvspray/'
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def ball(r,pal,line=(20,3,10)):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
RC=RB[0];RCB=[]
for s in RC:                                              # blue-ish red cells: blood that still needs oxygen
    q=s.copy();g=q[...,:3].astype(float);q[...,:3]=np.clip(g*[.66,.52,.95]+[8,0,34],0,255);RCB.append(q)
AIRB=[ball(r,OX,(8,20,40)) for r in(2.4,3.2,4.2,5.2)];THN=[ball(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(3.0,4.2,5.4)]
def wall(d,s,seed=1,pal=0,empty=None):
    """vessel wall in layers. d = distance outside the lumen edge, s = distance along it"""
    n=noise(H,W,2,seed);n3=noise(H,W,7,seed+1);INT=hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6');MUS_=hx('2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8');ADV=hx('4a2418 7a4428 a86c40 cc9a64 e8c896 faeccc') if pal==0 else hx('2a1c3a 48305a 6a4a7e 8e6ca0 b498c0 dcc8e0')
    im=np.zeros((H,W,3),np.uint8);p=(s/27)%1;c=.5+.22*np.cos((p-.5)*2*np.pi)+.03*n-.055*(d-2);a=ramp(np.clip(c+.2,0,.99),INT,.6);im[:]=a
    nu=(np.abs(p-.5)<.20)&(np.abs(d-6-1.2*np.cos((p-.5)*6))<2.1);im[nu]=(96,40,104);im[nu&(d<5.6)]=(158,88,156);im[(p<.06)&(d>1.5)]=(96,20,40);im[d<1.7]=(255,226,214)
    k=(d>10)&(d<=12.4);im[k]=(58,10,28);im[k&((s+4*np.sin(s*.5))%9<5)]=(250,196,150)
    k=(d>12.4)&(d<=33);v=.46+.24*np.sin(d*1.18+1.8*np.sin(s*.055)+n3)+.07*n-.012*(d-12);q=ramp(np.clip(v,0,.99),MUS_,.7);im[k]=q[k];nn=k&(np.sin(s*.16+d*.9)>.90)&(np.sin(d*1.18+1.8*np.sin(s*.055)+n3)>.2);im[nn]=(86,24,70)
    k=(d>33)&(d<=46);v=.5+.28*np.sin(d*.8+2.6*np.sin(s*.04+1)+1.5*n3)+.05*n;q=ramp(np.clip(v,0,.99),ADV,.7);im[k]=q[k];im[np.abs(d-33)<.8]=(36,8,20);im[np.abs(d-46)<.9]=(24,8,20);return im
def musc(seed=4,rot=.35,pal='1c0408 3a0a12 60141c 8a2628 b0443c d06e58 eca084'):
    """long muscle fibres of the calf"""
    u=X*math.cos(rot)+Y*math.sin(rot);w=-X*math.sin(rot)+Y*math.cos(rot);n=noise(H,W,3,seed);wv=5*np.sin(w/50.);f=((u+wv)/17)%1;v=.24+.52*np.sin(np.pi*f)**.8+.05*n-.10*(f>.72)+.07*np.sin(w*1.05);im=ramp(np.clip(v,0,.99),hx(pal),.75);im[f<.07]=(20,4,10);k=(np.sin(w/23+np.floor((u+wv)/17)*2.4)>.93)&(f>.72)&(f<.9);im[k]=(86,30,86);return im
DROP=[ball(r,'5a3a08 a8741a e8b43c ffe08a fff8d8 ffffff',(50,26,4)) for r in(2.6,3.6,4.8)]
LUMP=hx('08020a 160512 280a1c 3c1228 521a32')
def _vein(hw):
    wv=3*np.sin(Y/37.)+2*np.sin(Y/19.+1);dv=np.abs(X-150-wv)-hw;im=BGM.copy();k=dv<=46;w=wall(np.clip(dv,0,99),Y*(1+(hw-30)/260.)+3*np.sin(Y/9),3);im[k]=w[k];k=dv<=0;l=ramp(np.clip(.62-.55*np.abs((X-150-wv)/hw)**2+NV+.10*np.cos((X-128)/38.),0,.99),LUMP,.9);im[k]=l[k];return im.astype(np.uint8)
VW_=np.linspace(26,92,12)
def _jam(q):
    """q 0 blocked .. 1 opened"""
    hw=60-52*np.exp(-((X-150)/46.)**4)*(1-q)-3*np.exp(-((X-150)/46.)**4)*q;c=JY+4*np.sin(X/40.);d=np.abs(Y-c)-hw;D=np.abs(Y-c)-60
    im=cells(H,W,30,26,hx('1c0408 3a0a12 60141c 8a2628 b0443c d06e58'),(20,4,10),12,nuc=(4,3,[(60,20,60),(96,40,92),(134,70,120)],.5))[0].astype(np.uint8);k=D<=46;w=wall(np.clip(D,0,99),X,6);im[k]=w[k]
    k=(D<=0);pl=cells(H,W,9,8,hx('6a4a14 9a7224 c89c3c ecc868 fbe8a4'),(90,58,16),5)[0];im[k]=pl[k];e=k&(d<4.5);im[e]=ramp(np.clip(.75-.1*d+.06*noise(H,W,2,8),0,.99),hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6'),.7)[e]
    k=d<=0;l=ramp(np.clip(.66-.5*np.abs((Y-c)/np.maximum(hw,1))**2+NV,0,.99),hx('16040a 300810 50101a 741a24 942a2e'),.9);im[k]=l[k];im[np.abs(d)<.9]=(30,4,12);return im.astype(np.uint8)
JY=250
def build():
    f=HERE+'a/ves.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    global BGM,NV;BGM=musc();NV=.05*noise(H,W,3,9);o=dict(v=[_vein(h) for h in VW_],j=[_jam(q) for q in np.linspace(0,1,9)]);pickle.dump(o,open(f,'wb'));return o
V_=build()
_r=np.random.default_rng(3);VC=[(_r.uniform(-1,1),_r.uniform(0,H+60),_r.integers(8),_r.uniform(.8,1.25),_r.uniform(0,6.3)) for _ in range(120)]
def vein(t,o,travel,drops=None):
    """o 0 tight .. 1 wide open; travel px the blood has moved up; drops: seconds since the spray arrived"""
    i=int(round(cl(o)*(len(VW_)-1)));im=V_['v'][i].copy();hw=VW_[i]
    for j,(u,y0,k,v,ph) in enumerate(VC[:int(lp(56,120,o))]):
        y=(y0-travel*v*(1-.35*u*u))%(H+60)-30;x=150+3*math.sin(y/37)+2*math.sin(y/19+1)+u*(hw-10)+2*math.sin(t*1.3+ph);M.spr(im,RCB[int(k+t*lp(2.2,.8,o)+ph)%8],x,y+(1.6*math.sin(t*2+ph) if o>.5 else 0))
    if drops is not None:
        for j in range(26):
            sd=1 if j%2 else -1;q=(drops-.02*j)/.42
            if q<0:continue
            y=30+(j*83)%460;x0=150+((j*37)%40-20);x=lp(x0,150+sd*(hw+20),min(1,q)**1.2)+3*math.sin(y/37)
            if q<1.6:M.spr(im,DROP[j%3],x,y)
    return im
def arrows(im,o,t):
    if .05<o<.98:
        hw=lp(26,92,o)
        for y in(150,260,370):
            for s in(-1,1):
                x=150+s*(hw+8+4*math.sin(t*14));p=np.array([(x,y-9),(x,y+9),(x+s*15,y)],np.int32);cv2.fillPoly(im,[p],(255,220,120));cv2.polylines(im,[p],True,(40,20,8),1)
def artery(t,q,wire,flow):
    """q balloon 0..1 ; wire 0..1 advanced ; flow 0..1"""
    im=V_['j'][int(round(cl(q)*8))].copy();yc=lambda x:JY+4*math.sin(x/40.);hw=lambda x:60-(52-49*q)*math.exp(-((x-150)/46.)**4)
    r=np.random.default_rng(9)
    if q<.55:                                             # red clot in the gap
        for i in range(40):
            x=150+r.uniform(-34,34);h=hw(x)-1;y=yc(x)+r.uniform(-1,1)*max(1,h);s=r.uniform(3,6)*(1-q);_b(im,x,y,s,hx('2c0410 4a0a18 7a1420 ae3230 d86a50'),(20,2,8)) if s>1.4 else None
    n=int(46+40*flow)
    for i in range(n):
        u,p,k,v=r.uniform(-1,1),r.uniform(0,1),int(r.integers(8)),r.uniform(.8,1.2)
        if flow>.02:x=(p*340+flow*330*(t-0)*v)%340-20
        else:x=-14+118*p**.8+1.5*math.sin(t*6+i)
        h=hw(x)-9
        if h<8 or (q>.3 and flow<.02 and abs(x-150)<56):continue
        M.spr(im,RB[0][int(k+t*2)%8],x,yc(x)+u*h+1.2*math.sin(t*4+i))
    if wire>0:
        x1=int(lp(-20,268,cl(wire*1.5)));P=np.array([(x,yc(x)+1.5*math.sin(x/9.)*(x>200)) for x in range(-20,x1+1,4)]).round().astype(np.int32)
        if len(P)>1:
            for w_,c in((5,(12,16,28)),(3,(150,164,184)),(1,(244,250,255))):cv2.polylines(im,[P],False,c,w_)
        xb=int(lp(-60,150,ss(wire,.4,1.)))
        cv2.line(im,(-5,int(yc(0))),(xb-44,int(yc(xb-44))),(14,20,40),11);cv2.line(im,(-5,int(yc(0))),(xb-44,int(yc(xb-44))),(60,120,190),8);cv2.line(im,(-5,int(yc(0))-2),(xb-44,int(yc(xb-44))-2),(170,214,250),2)
        b=max(6,(hw(150)-2) if q>0 else 6);u=(X-xb)/50.;v=(Y-yc(xb))/b;m=(np.abs(u)**4+v**2)<1;o=(np.abs((X-xb)/52.)**4+((Y-yc(xb))/(b+2))**2)<1;im[o&~m]=(10,20,44);s=ramp(np.clip(.66-.42*v-.25*v*v+.3*np.exp(-((v+.55)/.16)**2),0,.99),hx('0c2c5a 1a5490 2f82c4 62b2e6 a8dcfa eafaff'),.9);im[m]=s[m]
        # stent mesh
        g=m&((np.abs(((X-xb)/11.+v*2.2)%2-1)<.16)|(np.abs(((X-xb)/11.-v*2.2)%2-1)<.16))&(np.abs(X-xb)<40);im[g]=(226,232,240)
    return im
def stent(im,q):
    return im

if __name__=='__main__':
    o=[vein(0,0,0),vein(0,.5,0,.2),vein(0,1,0),artery(0,0,0,0),artery(0,0,1,0),artery(0,.5,1,0),artery(0,1,1,1)];arrows(o[1],.5,0)
    cv2.imwrite('/tmp/rv/ve.png',np.concatenate(o,1)[...,::-1])
