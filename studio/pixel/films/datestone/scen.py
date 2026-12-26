"""drawing for datestone"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/datestone']
from kit import *
import kit
from dman import Man
HERE='/home/claude/px/vid/datestone/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
SH,ST_,WK,SO,CL_,HN,LG,FE=pk('shoe'),pk('street'),pk('walk'),pk('soles'),pk('clinic'),pk('hands'),pk('legs'),pk('feet')
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];AMB=(255,206,96);TEAL=(20,150,138);u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(11).random((600,6))
def dz(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def paste(im,a,m,x,y,al=1.,tint=None,ctr=True):
    h,w=m.shape
    if ctr:x-=w/2;y-=h/2
    x,y=int(round(x)),int(round(y));H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(dz(y1-y0,x1-x0)<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def warp(a,m,anc,to,ang=0.,s=1.,out=(H,W)):
    """sprite rotated about anc and put at to"""
    M_=cv2.getRotationMatrix2D((float(anc[0]),float(anc[1])),ang,s);M_[0,2]+=to[0]-anc[0];M_[1,2]+=to[1]-anc[1]
    return cv2.warpAffine(a,M_,(out[1],out[0]),flags=0),cv2.warpAffine(m.astype(np.uint8),M_,(out[1],out[0]),flags=0)>0
def glow(im,x,y,r,k,col=AMB,mx=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=B8[yy%8,xx%8]+.5<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mx)+np.array(col)*mx)
def ring(im,x,y,r,col=(255,240,200),w=2):
    if r>1:cv2.circle(im,(int(x),int(y)),int(r),col,w)
def dust(im,t,n=20,col=(255,236,200),vy=5):
    for a,b,c_,d,e,_ in RR[:n]:
        x=int((a*W+t*(4+8*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*vy*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def arrow(im,x,y,d=1,col=(255,214,90)):
    """small arrow pointing down (1) or up (-1)"""
    P=np.array([(-3,-14),(3,-14),(3,-4),(8,-4),(0,6),(-8,-4),(-3,-4)])*[1,d]+[x,y];cv2.fillPoly(im,[np.int32(P)],col);cv2.polylines(im,[np.int32(P)],True,(20,8,14),1)
# ------------------------------------------------ street
def dusk(a,k):
    """k 0 day .. 1 evening"""
    if k<=0:return a
    return u8(a*lpv((1,1,1),(.74,.52,.66),k)+np.array([26,6,30])*k)
lpv=lambda a,b,k:np.array(a,float)*(1-k)+np.array(b,float)*k
SW,SC=ST_['wide'],ST_['close'];_yy=np.arange(520)[:,None]/520
SWE,SCE=dusk(SW,1.),dusk(SC,1.);WEV=[(dusk(f['im'],.8)) for f in WK]
GY=ST_['gy']
def street(t,x0,ph,ev=False,mx=150):
    """x0 scroll in px, ph walk phase"""
    A=SWE if ev else SW;x0=int(np.clip(x0,0,A.shape[1]-300));im=A[:,x0:x0+300].copy()
    if im.shape[0]<H:im=np.pad(im,((0,H-im.shape[0]),(0,0),(0,0)),mode='edge')
    i=int(ph*len(WK))%len(WK);f=WK[i];a=WEV[i] if ev else f['im'];ox,oy=f['o'];dy=GY-(200+(260-200))*0;oyy=oy+60
    k=(((X-mx-14)/74)**2+((Y-(GY+4))/9)**2<1)&(DZ<.75);im[k]=u8(im[k]*np.array([.42,.44,.62]));paste(im,a,f['m'],mx-120+ox,oyy,ctr=False);dust(im,t,18);return im
# ------------------------------------------------ the sliced shoe
CU=SH['cut'];CA=(SH['cutp'][0]-CU['o'][0],SH['cutp'][1]-CU['o'][1]);_nm=CU['names'];_sm=np.isin(CU['pid'],[_nm.index('stone')])
CUI=CU['im'];CUE=dusk(CUI,.7);CU0=CUI.copy();CUE[_sm]=CUI[_sm]
G0=404.    # screen y of the ground under the shoe
CH_=CU['m'].shape[0];CU0[cv2.dilate(_sm.astype(np.uint8),np.ones((3,3)))>0]=(56,162,148)
def cutshoe(im,x,lift,ang=0.,ev=False,ringk=0.,t=0.,bare=False):
    """x = stone x; lift px; ang about the ball of the foot"""
    a=CU0 if bare else CUE if ev else CUI;ty=G0-(CH_-1-CA[1])-lift
    k=(((X-x+50)/(112+lift*.3))**2+((Y-G0-2)/(9))**2<1)&(DZ<.8-lift*.004);im[k]=u8(im[k]*np.array([.40,.42,.60]))
    A,M_=warp(a,CU['m'],CA,(x,ty),ang);im[M_]=A[M_]
    if not bare:glow(im,x,ty+3,24,.35+.65*ringk,(255,220,110),.35+.3*ringk)
    if ringk>0:
        r=(1-ringk)*60+12;ring(im,x,ty,r,(255,236,170),2);ring(im,x,ty,r*.6,(255,120,70),1)
    return ty
def puff(im,x,q,n=26):
    if 0<=q<.5:
        for a,b,c_,d,e,g in RR[200:200+n]:
            s=1 if a>.5 else -1;xx=x-50+s*(100+q*190*b);yy=G0+3-q*110*c_+q*q*170;r=int(3*(1-q*2)+1);cv2.circle(im,(int(xx),int(yy)),r,(250,226,190) if d>.4 else (206,170,140),-1)
def gait(t,T_=.70,v=235.):
    """one foot: x offset, lift, angle, time since last contact"""
    p=(t%T_)/T_;st=.58
    if p<st:u=p/st;x=v*T_*st*(.5-u);l=0;a=-26*ss(u,.62,1.) if True else 0;return x,0,a,p*T_
    u=(p-st)/(1-st);x=v*T_*st*(-.5+u*u*(3-2*u));return x,46*math.sin(math.pi*u),lp(-26,10,ss(u,0,.75))*(1-ss(u,.8,1)),p*T_
def closebg(x0,ev=False):A=SCE if ev else SC;x0=int(np.clip(x0,0,A.shape[1]-300));return A[:,x0:x0+300].copy()
# ------------------------------------------------ big shoe, looking at the stone
BG_=SH['big'];BP_=SH['bigp']
def bigshoe(t,k=1.,ev=False):
    im=np.zeros((H,W,3),np.uint8);im[:]=BGB;x,y=150,330;A,M_=warp(BG_['im'],BG_['m'],BP_,(x,y+1.5*math.sin(t*3)));im[M_]=A[M_];glow(im,x,y,46,.55+.25*math.sin(t*9),(255,220,110),.35)
    for s in range(2):q=(t*1.1+s*.5)%1;ring(im,x,y,16+q*62,(255,232,160) if q<.5 else (200,130,90),2 if q<.5 else 1)
    return im
BGB=bgd('0c2230 123446 1a4a5c 246270 327c84 469696',4,(150,300,170));_g=Y>338;BGB[_g]=ramp(np.clip(.52+.05*noise(H,W,2,5)-.12*((X+Y*.3)%90<2)-.002*(Y-384),0,.99),hx('2a2434 40364a 5a4c60 766474 928086 ae9c9a c6b6ae'),.9)[_g]
# ------------------------------------------------ see-through legs
BK=hx('04101a 081a28 0c2636 123446');FL_=hx('06303a 0c4650 145e66 20787c 349692 58b4a8 8cd2c0 c4eee0')
def comp(o,seed):
    h,w=o['sm'].shape;b=dz(h,w);im=ramp(np.clip(.45+.12*noise(h,w,40,seed),0,.99),BK,.9).astype(float);im[::26]*=1.25;im[:,::26]*=1.25;k=o['sm'];r=np.clip(np.floor(o['rim']*8+b)/8,0,1)[...,None];f=ramp(np.clip(.22+.62*o['rim'],0,.99),FL_,.9);im[k]=f[k]*(.62+.5*r[k]);q=o['bone']['m']&(k|(np.arange(h)[:,None]<0));im[q]=o['bone']['im'][q]*np.array([.86,.86,.88]);return u8(im)
from scipy.spatial import cKDTree
LEG={}
for n,o in LG.items():
    b=comp(o,5);mir=n!='side';P1=o['p1'];U1=np.linspace(0,1,len(P1));pts=[P1];us=[U1]
    for p in o['pt']:
        j=int(np.argmin(np.hypot(*(P1-p[0]).T)));pts.append(p);us.append(np.linspace(U1[j],1,len(p)))
    pts=np.concatenate(pts);us=np.concatenate(us)
    if mir:pts=np.concatenate([pts,pts*[-1,1]+[300,0]]);us=np.r_[us,us]
    U=us[cKDTree(pts).query(np.stack([X.ravel(),Y.ravel()],1))[1]].reshape(H,W);nm=o['n1']['m'];on=b.copy();off=b.copy()
    if 'n2' in o and o['n2']['m'].any():
        k=o['n2']['m'];on[k]=o['n2']['im'][k];off[k]=on[k]
    e=(cv2.dilate(nm.astype(np.uint8),np.ones((3,3)))>0);g=(o['n1']['im']@np.array([.3,.59,.11]))[...,None]*np.array([.40,.42,.56])
    on[e]=(14,10,12);off[e]=(8,8,16);on[nm]=o['n1']['im'][nm];off[nm]=u8(g+18)[nm];LEG[n]=dict(on=on,off=off,U=U,nm=nm,e=e,p=P1,sm=o['sm'],mir=mir)
    LEG[n]['numb']=u8(off*np.array([.50,.40,.62])+np.array([16,4,30]))
def legs(t,n,off=2.,sock=0.,pulse=None,dead=None,both=True,gone=0.):
    """nerve lit where u<off; sock = share of the picture (from below) that has gone numb; pulse = (u, strength)"""
    L=LEG[n];im=L['on'].copy();fl=.012*math.sin(t*17);k=L['e']&(L['U']>off+fl);im[k]=L['off'][k]
    if sock>0:
        y0=H-sock;k=L['sm']&(Y+3*np.sin(X*.2)>y0);z=L['numb'];kk=k&(DZ<.92);im[kk]=z[kk];e=k&(Y+3*np.sin(X*.2)<y0+2);im[e]=(170,120,230)
    N=len(L['p']);
    if off>0:
        for i in range(9 if n!='side' else 4):
            u=1-((t*.55+i/9)%1);
            if u<off-.02 and pulse is None:
                p=L['p'][int(u*(N-1))];glow(im,p[0],p[1],9,.7,(255,250,200),.7)
                if L['mir']:glow(im,300-p[0],p[1],9,.7,(255,250,200),.7)
    if pulse is not None:
        u,s=pulse
        for j in range(8):
            p=L['p'][int(cl(u+j*.012)*(N-1))]
            for x in((p[0],300-p[0]) if L['mir'] and both else (p[0],)):glow(im,x,p[1],(20-1.6*j)*(.5+.5*s),s*(1-.1*j),(255,246,190) if j<3 else (255,150,60),.8)
    if gone>0:
        k=L['sm']&(Y>FT0)&(X>150);d=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;q=(d&(DZ<gone*1.05));im[q]=np.where((BKG>0),BKG,0)[q];ed=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0)&(((X+Y)//7).astype(int)%2==0)
        if gone>.5:im[ed]=(250,226,190)
    return im
BKG=comp(dict(sm=np.zeros((H,W),bool),rim=np.zeros((H,W)),bone=dict(m=np.zeros((H,W),bool),im=np.zeros((H,W,3)))),5);FT0=296
SP=SO['p']
# ------------------------------------------------ nerve close up, sugar
def _nerve():
    bg=ramp(np.clip(.42+.13*noise(H,W,16,3)+.05*noise(H,W,3,4)-.0006*np.abs(Y-250),0,.99),hx('120818 1e0e26 2e1636 402048 562c5a 6e3c6c'),.9);on=bg.copy();off=bg.copy();mk=np.zeros((H,W),bool)
    for i,yc in enumerate((92,160,232,304,376)):
        yl=yc+13*np.sin(X*.021+i*1.3)+5*np.sin(X*.05+i);r0=26;seg=(X+i*37)%86;pin=1-.42*np.exp(-((seg-43)/5.)**2);r=r0*pin;d=(Y-yl)/r;k=np.abs(d)<1;v=np.sqrt(np.clip(1-d*d,0,1))*.52+.30-.30*d+.03*noise(H,W,1.5,i)+.05*np.sin(Y*1.2+X*.05);v2=v-.35*np.exp(-((seg-43)/3.)**2)
        on[k]=ramp(np.clip(v2,0,.99),hx('3a1e08 6a3a0c 98600f c48a1c e6b338 fad062 ffe594 fff4c6'),.9)[k];c=np.abs(Y-yl)<6;core=np.abs(d)<.26;on[core]=ramp(np.clip(.75-.6*d,0,.99),hx('8a4a10 c87a20 f6b84a ffe08a fffbe0'),.6)[core]
        n=noise(H,W,5,20+i);k2=k&(n>.05);off[k]=ramp(np.clip(.25+.2*np.sqrt(np.clip(1-d*d,0,1))-.1*d,0,.99),hx('140c1c 20162a 2e223a 3e304a'),.8)[k];off[k2]=ramp(np.clip(v2*.8,0,.99),hx('201c2c 3a3448 544c62 70687c 8e8698 aca6b2'),.9)[k2];c=np.abs(Y-yl)<(4.5-1.5*np.sin(X*.3+i));off[c]=ramp(np.clip(.6-.5*d,0,.99),hx('2c2434 4a4052 6a6072 8a8092'),.6)[c]
        e=(np.abs(np.abs(d)-1)<1.3/r);on[e]=(18,6,14);off[e]=(12,8,18);mk|=k
    return on,off
NON,NOF=_nerve();_wn=noise(H,W,7,31);_wn=(_wn-_wn.min())/np.ptp(_wn)
def cube(s):
    w=int(s*2+4);im=np.zeros((w*2,w*2,3),np.uint8);c=np.array([w,w]);a=s*.87;f=[((0,-s),(a,-s/2),(0,0),(-a,-s/2)),((-a,-s/2),(0,0),(0,s),(-a,s/2)),((a,-s/2),(0,0),(0,s),(a,s/2))]
    for q,col in zip(f,((255,255,255),(206,226,250),(140,168,214))):cv2.fillPoly(im,[np.int32(np.array(q)+c)],col)
    m=im.any(-1);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=(16,20,44);return im,o
CB=[cube(s) for s in(6,8,11,14)]
def nerve(t,q,wear):
    im=NON.copy();f=_wn*.45+(1-X/W)*.75;k=f<wear*1.3-.05;im[k]=NOF[k];e=np.abs(f-(wear*1.3-.05))<.012;im[e]=u8(im[e]*.4+np.array([255,120,60])*.6)
    n=int(16+44*ss(q,0,1.4))
    for i in range(n):
        a,b,c_,d,e_,g=RR[i];x=(a*360+t*(26+34*c_))%360-30;y=b*500+8*math.sin(t*1.7+d*6);s,m=CB[int(d*4)%4];paste(im,s,m,x,y)
    return im
# ------------------------------------------------ the sole in section
def _sect():
    im=np.zeros((H+80,W,3),np.uint8);h=H+80;yy,xx=np.mgrid[0:h,0:W].astype(float);base=352
    ft,_,_=cells(h,W,26,22,hx('6a3410 96561a c08030 e0a850 f4cc7c fce8b0'),(70,26,14),3,nuc=(2,2,hx('8a4a1c b8762c dca04a'),.2));im[:]=ft
    n=noise(h,W,1.5,3);w=noise(h,W,9,6)
    # fibrous strands through the fat
    for x0,dx in((40,14),(96,-10),(206,12),(262,-16)):
        d=np.abs(xx-x0-dx*np.sin(yy*.03)-3*w);k=(d<4.2)&(yy>150);im[k]=ramp(np.clip(.7-.12*d+.06*n,0,.99),hx('6a2c30 9c5048 c87e6c e8ae96 fad8c4'),.8)[k]
    k=(yy>296+5*np.sin(xx*.06)+2*w);im[k]=ramp(np.clip(.52+.09*np.sin((yy+6*w)*.9+xx*.08)+.08*n,0,.99),hx('5a1a24 822c36 aa444a c8625e e08678 f2ac9a fcd2c2'),.9)[k]
    # epidermis with ridges
    ep=325+6*np.sin(xx*.42)*(1-.3*np.sin(xx*.05));k=yy>ep;im[k]=ramp(np.clip(.60+.08*n-.010*(yy-ep)*0,0,.99),hx('4a1a34 6c2c48 94465c b86470 d68a86'),.9)[k];e=np.abs(yy-ep)<1.2;im[e]=(74,20,40);k=yy>ep+13;im[k]=ramp(np.clip(.62+.10*np.sin(yy*1.9+w)+.05*n,0,.99),hx('8a5434 b47a50 d6a272 ecc496 f8dfb8'),.8)[k]
    im[(yy>base)]=0
    # bone (the ball of the big toe) with its cartilage cap
    cx,cy=150,66;q=np.sqrt(((xx-cx)/112)**2+((yy-cy)/118)**2);k=q<1;im[k]=ramp(np.clip(.70-.0016*(xx-90)-.0010*(yy-20)+.05*n,0,.99),hx('8a7458 b09a78 d0bc98 e8d8ba f8eed8 ffffff'),.8)[k];tb=noise(h,W,3.2,9)>.25;k=(q<.90)&tb;im[k]=ramp(np.clip(.45+.12*noise(h,W,2,12)+.002*(150-xx),0,.99),hx('3a1a1c 5e2c28 864438 a8604a'),.8)[k];k=(q>=1)&(q<1.05);im[k]=(20,8,14)
    # little vessels
    for i,x0 in enumerate((24,72,118,182,232,280)):
        for s,col in((-2,(196,44,50)),(3,(74,84,176))):
            P=[(int(x0+s+4*math.sin(y*.07+i)),y) for y in range(190,322,4)];cv2.polylines(im,[np.int32(P)],False,(28,8,18),5);cv2.polylines(im,[np.int32(P)],False,col,3)
    nv=[(18,150),(60,214),(104,262),(136,296),(150,318)];nv2=[(104,262),(178,290),(196,316)];return im,nv,nv2
SEC,NV1,NV2=_sect()
_n1=noise(H,W,4,41);_n2=noise(H,W,2,42)
def _under():
    im=np.zeros((H,W,3),np.uint8);v=.55+.05*noise(H,W,1.2,3);im[:]=ramp(np.clip(v-.14*(((X//5+Y//5)%2)==0)*0+.10*(np.hypot(X%9-4,Y%9-4)<2.2)*-1,0,.99),hx('06302e 0c4a46 146660 20847a 38a294 5abeac 86d6c2'),.9);k=Y>424;im[k]=ramp(np.clip(.7+.06*noise(H,W,1.5,8)-.002*(Y-424),0,.99),hx('443e48 625a60 847a7a a69a94 c4b8ac dacfc0'),.9)[k];im[np.abs(Y-424)<1.5]=(16,10,20);return im
UND=_under();SB=SH['stoneB']
SBs=[cv2.resize(SB[0],None,fx=.62,fy=.62,interpolation=0),cv2.resize(SB[1].astype(np.uint8),None,fx=.62,fy=.62,interpolation=0)>0]
def rod(im,x,y,a,L=9,col=((40,120,60),(110,214,96),(214,255,170))):
    c,s=math.cos(a)*L/2,math.sin(a)*L/2;p,q=(int(x-c),int(y-s)),(int(x+c),int(y+s));cv2.line(im,p,q,(8,20,14),7);cv2.line(im,p,q,col[0],5);cv2.line(im,p,q,col[1],3);cv2.line(im,(p[0],p[1]-1),(q[0],q[1]-1),col[2],1)
def section(t,press,open_,germ=0.,bone=0.,stone=True,q=0.,fail=None):
    """press 0..1 how hard the stone sits in the skin; open_ 0..1 depth of the sore; germ seconds since germs came"""
    im=UND.copy();sy=385-3*press;dn=(16+17*press)*np.exp(-((X-150)/50)**2)
    yb=364-dn;sh=(Y<yb);src=Y+(352-yb)*np.clip((Y-150)/200,0,1);a=cv2.remap(SEC,X.astype(np.float32),src.astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);im[sh]=a[sh]
    # paler where the stone squeezes the blood out
    k=sh&(DZ<.75*press*np.exp(-(((X-150)/44)**2+((Y-yb+16)/24)**2)));im[k]=u8(im[k]*.6+np.array([255,226,206])*.4)
    # nerve, dead grey
    def P_(p):p=np.array(p,float);return np.stack([p[:,0],p[:,1]-(16+17*press)*np.exp(-((p[:,0]-150)/50)**2)*np.clip((p[:,1]-150)/200,0,1)],1)
    pts=bez(P_(NV1),40) if False else P_(NV1);p2=P_(NV2)
    for p in(pts,p2):cv2.polylines(im,[np.int32(p)],False,(14,8,18),9);cv2.polylines(im,[np.int32(p)],False,(96,90,112),6);cv2.polylines(im,[np.int32(p-[1,1])],False,(150,144,164),2)
    if open_>0:
        D=14+96*open_;Wd=(13+17*open_)*(1+.10*_n1+.05*np.sin(Y*.35));top=yb-D;u=(Y-top)/np.maximum(D,1);prof=np.sqrt(np.clip(u,0,1))*(1+.12*np.clip(u-.8,0,1)*5*0);k=sh&(u>0)&(np.abs(X-150)<Wd*prof+2*_n2*.5);rim_=sh&(u>-.10)&(np.abs(X-150)<Wd*np.sqrt(np.clip(u+.12,0,1.2))+4);r2=rim_&~k;im[r2]=ramp(np.clip(.62+.09*_n2-.004*(X-150),0,.99),hx('7a2a34 a84450 cc6a6c e89890 f8c4b6'),.9)[r2];sd=np.abs(X-150)/np.maximum(Wd*prof,1);im[k]=ramp(np.clip(.26+.34*sd**2+.05*_n2-.0008*(X-150),0,.99),hx('2c0c1c 47162a 68243a 8c3a4a ae5860 cc7e7c'),.9)[k]
    if bone>0:
        qd=np.sqrt(((X-150)/112)**2+((Y-66)/118)**2);k=(qd<1)&(DZ<bone*(.55+.2*math.sin(t*5))*np.exp(-(((X-150)/70)**2+((Y-184)/60)**2))*1.5);im[k]=u8(im[k]*.45+np.array([255,96,30])*.55);ring(im,150,178,20+((t*1.1)%1)*46,(255,170,80),1)
    e=np.abs(Y-yb)<1.4;im[e]=(26,8,16)
    if stone:
        k=(((X-150)/70)**2+((Y-sy-22)/12)**2<1)&(DZ<.6)&~sh;im[k]=u8(im[k]*.4);paste(im,SBs[0],SBs[1],150,sy)
    if germ>0:
        top=364-(16+17*press)-(14+96*open_)
        for i in range(34):
            a_,b_,c_,d_,e_,g_=RR[60+i];p=cl(germ*1.15-.55*b_-.02);
            if p<=0:continue
            s=1 if a_>.5 else -1;x=lp(150+s*(120+30*c_),150+(c_-.5)*34,ss(p,0,.45));y=lp(372,346,ss(p,0,.4));g2=ss(p,.4,1.);y=lp(y,top+10+(d_)*70,g2);x+=(e_-.5)*46*ss(p,.75,1.)*(1 if d_>.5 else .4);rod(im,x+2*math.sin(t*6+i),y+2*math.cos(t*5+i),d_*6+t*.8*(1 if i%2 else -1),9+3*g_)
    if fail is not None and fail<.9:
        L_=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];z=L_[-1]*(1-.42*ss(fail,0,.55));p=(np.interp(z,L_,pts[:,0]),np.interp(z,L_,pts[:,1]));g=1-ss(fail,.3,.7);glow(im,p[0],p[1],24*g+4,.95*g,(255,230,130),.8)
        if fail>.45:
            for i in range(7):a_=i*.9;r=(fail-.45)*50;cv2.circle(im,(int(p[0]+r*math.cos(a_)),int(p[1]+r*math.sin(a_))),1,(170,160,190),-1)
    return im
# ------------------------------------------------ the narrowed artery
def _art():
    im=np.zeros((H,W,3),np.uint8);w=noise(H,W,8,5);n=noise(H,W,1.4,6);bg,_,_=cells(H,W,30,24,hx('3a1016 561c22 762c2e 98443e'),(24,6,12),8,nuc=(3,3,hx('5a2430 8a4048 b06064'),.6));im[:]=bg
    c=150+10*np.sin(Y*.012);d=np.abs(X-c);R0=64;pl=43*np.exp(-((Y-232)/58)**4)+3*np.sin(Y*.11)*np.exp(-((Y-232)/70)**2);r=R0-pl*(1+.12*np.sign(X-c));
    k=d<R0+34;im[k]=ramp(np.clip(.55+.16*np.sin((d+1.5*w)*.62)+.06*n-.0010*(X-90),0,.99),hx('5a1418 841f24 ac3230 cc4c42 e67060 f6a088'),.9)[k];k=(d>R0+30)&(d<R0+36);im[k]=ramp(np.clip(.6+.1*n,0,.99),hx('8a4a30 c08a58 e8c08a'),.8)[k];k=d<R0+3;im[k]=ramp(np.clip(.7+.1*np.sin(Y*.4),0,.99),hx('8a2c34 c8545a f49a90 ffd0c0'),.8)[k]
    k=(d<R0)&(d>=r);im[k]=ramp(np.clip(.66+.13*noise(H,W,3,9)+.07*n-.0022*(X-110),0,.99),hx('6a3c08 9c6412 cc9428 eabc4a f8dc82 fff2c0'),.9)[k];e=np.abs(d-r)<1.5;im[e]=(40,10,16);k=d<r-1;im[k]=ramp(np.clip(.36+.10*noise(H,W,12,3)-.12*(d/np.maximum(r,1))**3,0,.99),hx('1e040c 340814 4e0e1c 6c1626 8c2430'),.9)[k];return im,c[:,0],r
ARI,ARC,ARR=_art();ARp=np.minimum(ARR[np.arange(H),np.clip((ARC-1),0,299).astype(int)],ARR[np.arange(H),np.clip(ARC+1,0,299).astype(int)])
def artery(t,k=1.):
    im=ARI.copy();n=46
    for i in range(n):
        a,b,c_,d,e,g=RR[i];slow=1.
        y=(b*300+t*46*(.7+.6*c_))%300-20 if i<36 else ((b*600+t*62)%600)-30
        yi=int(np.clip(y,0,H-1));r=ARp[yi];x=ARC[yi]+(a-.5)*2*max(0,r-11)
        if i<36 and y>205:continue
        M.spr(im,RB[0][int(i+t*3)%8],x,y+2*math.sin(t*4+i))
    return im
# ------------------------------------------------ soles, thread, ticks
def _sheet(p,seed):
    v=.62+.07*noise(H,W,26,seed)+.05*np.sin((X*.5+Y*.9+16*noise(H,W,30,seed+1))*.07)+.02*noise(H,W,1.2,3);return ramp(np.clip(v,0,.99),hx(p),.9)
SHB=_sheet('3a3a6a 54548a 7272a8 9494c4 b6b6dc d4d4ee ececfa',4);_k=cv2.warpAffine(SO['m'].astype(np.uint8),np.float32([[1,0,9],[0,1,10]]),(300,520),flags=0)>0;_q=_k&(DZ<.8);SHB[_q]=u8(SHB[_q]*np.array([.46,.44,.66]));SOI=SHB.copy();SOI[SO['m']]=SO['im'][SO['m']]
def sore(im,x,y,s=1.):
    d=np.hypot(X-x,(Y-y)*1.05)+1.1*_n2;k=(d<15*s)&(DZ<.55);im[k]=u8(im[k]*.72+np.array([236,110,96])*.28);k=d<9*s;im[k]=ramp(np.clip(.66+.05*_n2,0,.99),hx('b4604c d28468 ecb090 fbd4ba'),.8)[k];k=d<6.2*s;im[k]=ramp(np.clip(.55+.06*_n2+.01*(Y-y),0,.99),hx('8a3444 aa4a54 c86a6c e29088'),.8)[k]
def tick(im,x,y,s,q):
    u=ss(q,0,.16)
    if u<=0:return
    P=np.array([(-1,.05),(-.35,.7),(1,-.75)])*s*(1.6-.6*u)+[x,y]
    for c,w in(((14,30,24),11),((60,214,130),7),((190,255,210),2)):cv2.polylines(im,[np.int32(P)],False,c,w)
PEN=HN['pen'];PT=PEN['tip']
def testfoot(t,q,at=1,dx=0.):
    """hand with the nylon thread; q = seconds since the hand came"""
    im=SOI.copy();x,y=SP[0 if at else 1];u=ss(q,.0,.42);pr=ss(q,.42,.62)*(1-ss(q,1.3,1.5))+ss(q,1.6,1.78);s=.78
    hx_,hy_=lp(330,x+46-14*pr,u),lp(470,y+40-12*pr,u);A,M_=warp(PEN['im'],PEN['m'],PT,(hx_,hy_),0,s)
    k=cv2.warpAffine(M_.astype(np.uint8),np.float32([[1,0,12],[0,1,16]]),(300,520),flags=0)>0;k&=DZ<.5;im[k]=u8(im[k]*.55)
    # the thread
    ex,ey=(x+2,y+2) if u>=1 else (hx_-44,hy_-38);a=np.array([ex,ey]);b=np.array([hx_,hy_]);md=(a+b)/2+np.array([-.7,.75])*26*pr;T=np.linspace(0,1,24)[:,None];P=a*(1-T)**2+2*md*T*(1-T)+b*T*T
    if pr>.05:glow(im,x,y,22,.7*pr,(255,240,170),.5);ring(im,x,y,9+3*math.sin(t*9),(255,246,200),1)
    cv2.polylines(im,[np.int32(P+[2,3])],False,(90,50,40),2);cv2.polylines(im,[np.int32(P)],False,(20,30,50),4);cv2.polylines(im,[np.int32(P)],False,(226,250,255),2);im[M_]=A[M_];return im
# ------------------------------------------------ home feet
_f5=FE[5];_l=(_f5['im']@np.array([.3,.59,.11]))/255.;FH=_f5['im'].copy();_c=_f5['m']&~_f5['foot'];FH[_c]=ramp(np.clip(_l*1.25,0,.99),hx('080e28 0e1a42 162a62 203c84 2e52a4 4069be 5a84d2 7ca2e2 a2c0ee'),.7)[_c];_hem=_c&((_f5['im'][...,0].astype(int)-_f5['im'][...,2])>70)&((_f5['im'][...,1].astype(int)-_f5['im'][...,2])>40);FH[_hem]=ramp(np.clip(_l*1.0,0,.99),hx('0e1a42 203c84 4069be 7ca2e2 cadcf8'),.7)[_hem]
def _rug():
    u=(X-150)/1.0;v=(Y-250)*1.6;im=ramp(np.clip(.55+.05*noise(H,W,1,4)+.04*np.sin(Y*1.6),0,.99),hx('3a0c1c 5c162a 822438 a43a48 c05a5c'),.9);dm=(np.abs((u+800)%80-40)/40+np.abs((v+800)%112-56)/56);k=dm<.62;im[k]=ramp(np.clip(.6+.06*noise(H,W,1,5)+.04*np.sin(Y*1.6),0,.99),hx('6a3a12 9c6420 cc943c eec468 fce6a4'),.9)[k];k=dm<.40;im[k]=ramp(np.clip(.55+.06*noise(H,W,1,6)+.04*np.sin(Y*1.6),0,.99),hx('062e38 0e4a54 1a6a70 308c8c 5cb0a8'),.9)[k];k=dm<.14;im[k]=(250,230,180);e=np.abs(dm-.62)<.03;im[e]=(40,10,24);return im
RUG=_rug();_k=cv2.warpAffine((_f5['m']&(Y>250)).astype(np.uint8),np.float32([[1,0,8],[0,1,9]]),(300,520),flags=0)>0;_q=_k&(DZ<.8);RUG[_q]=u8(RUG[_q]*np.array([.4,.4,.55]));HOM=RUG.copy();HOM[_f5['m']]=FH[_f5['m']]
def homefeet(t,q):
    im=HOM.copy();x=lp(20,280,(q*.9)%1);k=(np.abs(X-x+.25*(Y-300))<13)&_f5['foot'];im[k]=u8(im[k]*.75+np.array([255,250,210])*.30);return im
def week(v,t,t0,step):
    x0,y0=14,30
    for i,c in enumerate('MTWTFSS'):
        x=x0+i*35;v[y0+3:y0+41,x+3:x+35]=(12,8,18);v[y0-1:y0+39,x-1:x+33]=(24,14,30);v[y0:y0+38,x:x+32]=CREAM[100:138,100:132];v[y0:y0+11,x:x+32]=(214,60,66);txt(v,(x+16,y0+6),c,SK,(255,244,224),'mm');tick(v,x+16,y0+25,9,t-t0-i*step)
# ------------------------------------------------ face, clinic
MB=Man('bust')
BGN=_sheet('1c3a4e 285068 386a84 4e869e 70a4b6 98c2cc',9);BGS=cv2.GaussianBlur(SW[:, 560:860],(0,0),5);BGS=u8(np.floor(BGS/22.+DZ[...,None]*.9)*22)
def face(t,bg,mouth=0.,**k):
    im=bg[:H].copy();a=MB.draw(mouth=mouth,**k);b=int(round(1.3*math.sin(t*2.4)));m=MB.m;h,w=m.shape;x0=(w-300)//2;paste(im,a[:,x0:x0+300],m[:,x0:x0+300],0,34+b,ctr=False);return im
def _cl():
    o=[]
    for a in CL_['im']:
        a=a.copy();yy=np.nonzero(a.any(-1).any(1))[0].max();
        for x in range(300):
            c=np.nonzero(a[:,x].any(-1))[0].max()
            a[c+1:,x]=a[np.maximum(0,c-(np.arange(H-c-1)%20)-1),x]
        s=cv2.resize(SO['im'][110:400],(44,74),interpolation=1) if 0 else SO['im'][110:400:6,10:290:6];m=SO['m'][110:400:6,10:290:6];paste(a,s,m,229,96);o.append(a)
    return o
CLI=_cl()
def clinic(t,i):im=CLI[i].copy();dust(im,t,14);return im
# ------------------------------------------------ tipping the shoe
CLW=HN['claw'];_c=CLW['im'] if isinstance(CLW,dict) else CLW[0];_m=CLW['m'] if isinstance(CLW,dict) else CLW[1]
def _slv():
    a=_c.copy();r,g,b=[a[...,i].astype(int) for i in(0,1,2)];h,w=_m.shape;xx=np.arange(w)[None]+0*np.arange(h)[:,None];l=(a@np.array([.3,.59,.11]))/255.;s=(np.max(a,-1).astype(int)-np.min(a,-1)<np.max(a,-1)*.34)&(xx>w*.55)&_m;s=cv2.morphologyEx(s.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7)))>0;a[s]=np.asarray(hx('16040e 2c0a1c 45112c 60193c 7c254c 98365f b04e74 c66e8c d994a8 eabec8 f8e4e8'))[np.clip((l*.95*11).astype(int),0,10)][s];a[~_m]=0;return a
CLI_=_slv();CLm=_m>0
def tipshoe(im,t,a,lift,hand=1.,x=150,y=235):
    """a 0..7 frame index"""
    i=int(round(cl(a/7)*7));I,m=SH['tip'][i];sx=lift
    k=(((X-x)/86)**2+((Y-G0-2)/9)**2<1)&(DZ<.5);im[k]=u8(im[k]*np.array([.42,.44,.62]));paste(im,I,m,x,y)
    if hand>0:
        s=.62;A=cv2.resize(CLI_,None,fx=s,fy=s,interpolation=0);M_=cv2.resize(CLm.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0;ang=math.radians([0,-20,-42,-66,-90,-112,-128,-138][i]);tx,ty=x+math.cos(ang)*62-0,y+math.sin(ang)*62;paste(im,A,M_,tx+76+(1-hand)*200,ty+4)
STO=SH['stone']
def stone(im,x,y,a,s=1.):
    I,m=STO[int(a/15)%12]
    if s!=1:I=cv2.resize(I,None,fx=s,fy=s,interpolation=0);m=cv2.resize(m.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0
    paste(im,I,m,x,y)
# ------------------------------------------------ the score
def hud(v,t,wound,q=9,pain=0.,hot=False):
    u=ss(q,0,.16)
    if u<=0:return
    x,w,h=10,190,50;y=int(lp(-56,24,u));a=max(0,y);v[a+3:y+h+3,x+3:x+w+3]=(4,4,10);v[a:y+h,x:x+w]=(10,16,30)
    if y<0:return
    v[y:y+2,x:x+w]=(255,206,96);cv2.line(v,(x+6,y+26),(x+w-7,y+26),(40,50,76),1)
    for r,(s,n,c0) in enumerate((('PAIN',pain,(255,206,96)),('WOUND',wound,(255,84,92)))):
        yy=y+15+r*22;txt(v,(x+8,yy),s,VT(32),(236,230,214),'lm')
        for i in range(10):
            cx=x+78+i*11;v[yy-6:yy+6,cx:cx+9]=(34,40,64);f=n-i
            if f>=1 or (f>0 and int(t*8)%2):v[yy-6:yy+6,cx:cx+9]=c0;v[yy-6:yy-4,cx:cx+9]=tuple(min(255,int(q_*1.15+20)) for q_ in c0)
def leaf(v,x,y,q,n):
    """calendar page: q seconds since the flip began"""
    w,h=84,72;x,y=int(x),int(y);v[y+4:y+h+4,x+4:x+w+4]=(10,6,18);v[y-2:y+h+2,x-2:x+w+2]=(24,14,30);v[y:y+h,x:x+w]=CREAM[100:100+h,100:100+w];v[y:y+20,x:x+w]=(214,60,66)
    for i in(18,42,66):cv2.circle(v,(x+i,y+2),4,(40,30,50),-1);cv2.circle(v,(x+i,y+1),2,(200,200,214),-1)
    txt(v,(x+w//2,y+37),'EVERY',VT(32),(30,22,40),'mm');txt(v,(x+w//2,y+57),'YEAR',VT(32),(30,22,40),'mm')
    if 0<q<.42:
        u=q/.42;hh=int((h-20)*(1-u));o=int(20*u);
        if hh>3:v[max(0,y+20-o):y+20-o+hh,x+int(10*u):x+w+int(10*u)]=(226,214,190);cv2.rectangle(v,(x+int(10*u),max(0,y+20-o)),(x+w+int(10*u),y+20-o+hh),(24,14,30),1)
