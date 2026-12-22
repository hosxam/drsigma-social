"""painted places: her room, inside the calf vein, the lung artery, the air sacs"""
from kit import *
import kit
_b=kit._b
A_='/home/claude/px/vid/pe/a/'
X,Y=X_,Y_
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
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
# --------------------------------------------------------------- the deep vein of the calf (blood goes up)
VX,VW2=150,70
_wv=3*np.sin(Y/37.)+2*np.sin(Y/19.+1);_dv=np.abs(X-VX-_wv)-VW2
VEIN=musc();_k=_dv<=46;_w=wall(np.clip(_dv,0,99),Y+3*np.sin(Y/9),3);VEIN[_k]=_w[_k]
LUMP=hx('08020a 160512 280a1c 3c1228 521a32');_k=_dv<=0;_l=ramp(np.clip(.62-.55*np.abs((X-VX-_wv)/VW2)**2+.05*noise(H,W,3,9)+.12*np.sin(X*.05+Y*.012)*0+.10*np.cos((X-VX+22)/38.),0,.99),LUMP,.9);VEIN[_k]=_l[_k]
VL=(VEIN.copy(),_dv<=0)
CLT=hx('14020a 2c0410 4a0a18 6c121e 8e1c26 ae3230 cc5846 e89474')
_t,_id,_g=cells(H,W,10,9,CLT,(34,4,14),8,jit=.45);_n=noise(H,W,5,21);_n2=noise(H,W,11,22);_n1=noise(H,W,1.6,23)
CT=ramp(np.clip(.36+.10*_n+.10*_n2+.10*_n1,0,.99),CLT,.8);CT=np.where((RIM<.52)[...,None],_t,CT).astype(np.uint8);_z=np.abs(_n+.4*_n2);CT[_z<.13]=(226,164,136);CT[(np.roll(_z,1,0)<.13)&(_z>=.13)]=(40,6,16)
SEED=(96,292)
_F=np.hypot((X-SEED[0]-8)/1.0,(Y-SEED[1]+18)/1.55)+7*_n2*.8+2.2*_n
SPLIT=226+6*np.sin(X/8.)+4*np.sin(X/3.7)                    # where it tears
def clotmask(g):return (_F<g)&(_dv<-1)
def shade(im,m,tex,dx=0,dy=0):
    """paint a clot mask with bevel light from the upper left"""
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);t=tex.astype(int);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(d,9).astype(np.float32),(5,5),0));l=np.clip((gx+gy)*70,-60,60);t=t+(l*(d<9))[...,None].astype(int)*[1,.62,.55];im[m]=np.clip(t,0,255).astype(np.uint8)[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(16,2,8)
_r=np.random.default_rng(3);VC=[(_r.uniform(-1,1),_r.uniform(0,H+60),_r.integers(8),_r.uniform(.8,1.25),_r.uniform(0,6.3)) for _ in range(125)]
def leaflet(im,sd,op):
    """one valve cusp: from the wall, up and in; op 1 open (against the wall) .. 0 shut"""
    x0=VX+sd*(VW2+1);P=bez([(x0,352),(x0-sd*lp(44,10,op),352),(x0-sd*lp(66,20,op),300),(x0-sd*lp(66,17,op),lp(246,236,op))],22);p=[P.round().astype(np.int32)]
    q=np.array(P);n=len(q)
    for o,c in((1.6,(24,4,14)),(0,(168,78,92)),(-1.6,(232,152,146)),(-3.1,(255,226,210))):
        for i in range(n-1):
            w=7.0-4.6*i/n+o
            if w>.6:cv2.line(im,tuple(q[i].round().astype(int)),tuple(q[i+1].round().astype(int)),c,max(1,int(round(w*1.5))))
def veinscene(t,travel,g,snap=None,op=.8,slow=0.,bluesh=True):
    """travel: how far the blood has moved (px); g: clot size; snap: seconds since the piece tore off"""
    im=VL[0].copy();m=clotmask(g) if g>0 else None
    for i,(u,y0,k,v,ph) in enumerate(VC):
        y=(y0-travel*v*(1-.35*u*u))%(H+60)-30;x=VX+u*(VW2-10)+3*math.sin(t*1.3+ph)*(1-.6*slow)
        if m is not None and 0<=y<H and m[int(y),int(cl(x,0,W-1))]:continue
        M.spr(im,RCB[int(k+t*(1.4-1.1*slow)+ph)%8],x,y+(1.2*math.sin(t*2+ph) if slow else 0))
    if g>0:
        if snap is None or snap<0:shade(im,m,CT)
        else:
            shade(im,m&(Y>=SPLIT),CT);u=m&(Y<SPLIT);dy=-(26*snap+420*snap*snap);A=cv2.getRotationMatrix2D((120,190),16*math.sin(snap*3.2)+10*snap,1.);A[0,2]+=22*ss(snap,0,.6);A[1,2]+=dy;J=np.zeros_like(im);shade(J,u,CT);J=cv2.warpAffine(J,A,(W,H),flags=0);q=cv2.warpAffine(cv2.dilate(u.astype(np.uint8),np.ones((3,3))),A,(W,H),flags=0)>0;im[q]=J[q]
            r=np.random.default_rng(6)
            for i in range(26):
                vx,vy=r.uniform(-60,70),r.uniform(-190,-20);x,y=110+r.uniform(-30,34)+vx*snap,226+vy*snap
                if snap<1.2:M.spr(im,_CR[i%3],x,y)
    leaflet(im,-1,op*.55 if g>30 else op);leaflet(im,1,op);return im
_CR=[ball(r,CLT[1:],(16,2,8)) for r in(2.2,3.2,4.4)]
# --------------------------------------------------------------- lung artery, long section, clot wedged (blood goes right)
JY=214;HWJ=lambda x:44+42*(1-(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x,float)-70)/150,0,1)))
_dj=(np.abs(Y-JY-3*np.sin(X/33.))-HWJ(X))*.97
JAM=cells(H,W,30,26,hx('180a18 2c1428 42203a 5c304c 784460 965e78'),(8,3,10),12,nuc=(4,3,[(60,26,70),(96,48,104),(134,78,138)],.6))[0].astype(np.uint8);_k=_dj<=46;_w=wall(np.clip(_dj,0,99),X,6,1);JAM[_k]=_w[_k];_k=_dj<=0;_l=ramp(np.clip(.66-.5*np.abs((Y-JY)/HWJ(X))**2-.10*(X/300)+.05*noise(H,W,3,19),0,.99),hx('0a0208 1c0510 340a1a 4e1224 6a1c30'),.9);JAM[_k]=_l[_k]
_nj=5*_n2+2.5*_n;_jm=(np.abs(X-176)<56-16*((Y-JY-3)/HWJ(X))**2+_nj*.75)&(_dj<-1);JM={}
_jt=CT
JC=[(_r.uniform(-1,1),_r.uniform(0,1),_r.integers(8),_r.uniform(0,6.3)) for _ in range(64)]
FIB=[(_r.uniform(0,6.28),_r.uniform(.5,1.),_r.uniform(-.5,.5)) for _ in range(30)]
def jamscene(t,thin=None,push=0.):
    """thin: seconds since the blood thinner arrived"""
    im=JAM.copy();j=int(round(2.0*max(0,math.sin(t*7.4))**4))
    for i,(u,q,k,ph) in enumerate(JC):                      # crowded behind the clot, trembling with each beat
        x=-14+138*q**.8+j*1.5+1.4*math.sin(t*5+ph);y=JY+3*math.sin(x/33)+u*(float(HWJ(x))-11)+1.4*math.cos(t*4+ph)
        if x<128-22*u*u*0:M.spr(im,RCB[int(k+t*1.2)%8],x,y)
    for i in range(3):                                      # a few strays beyond
        M.spr(im,RCB[(i*3+int(t))%8],262+i*17+4*math.sin(t+i),JY+(-14,12,-2)[i]+2*math.cos(t*1.3+i*2))
    m=np.roll(_jm,j,1)&(_dj<-1);T=np.roll(_jt,j,1);shade(im,m,T)
    if thin is None or thin>-1:
        for i,(a,l,b) in enumerate(FIB):                    # new threads trying to grow on the clot
            y0=JY+3+math.sin(a)*60*l;x0=128+14*(math.sin(a)*l)**2+j
            u=.5+.5*math.sin(t*2.2+i*1.7);L=(10+20*l)*(u if thin is None or thin<.6+.03*i else u*max(0,1-(thin-.6-.03*i)*3))
            if L>3:
                p=np.array([(x0,y0),(x0-L*.5,y0+4*math.sin(t*3+i)),(x0-L,y0+L*b)]).round().astype(np.int32);cv2.polylines(im,[p],False,(60,30,8),3);cv2.polylines(im,[p],False,(250,206,110),1)
    if thin is not None:
        r=np.random.default_rng(9)
        for i in range(70):
            u,v,w=r.uniform(-1,1),r.uniform(0,1),r.uniform(0,1);q=thin*(1.0+.5*v)-w*1.1
            if q<=0:continue
            yt=JY+3+u*62;xe=126-34*0+26*(u*u)+r.uniform(-7,3);xe=176-54+16*(u*62/(float(HWJ(124))))**2-6+r.uniform(-5,3);x=min(xe,-14+230*q);y=JY+u*(float(HWJ(max(0,x)))-9)
            M.spr(im,THN[i%3],x+(1.5*math.sin(t*4+i) if x<xe else j),y+1.2*math.cos(t*4+i))
    return im
# --------------------------------------------------------------- air sacs with an empty vessel round them
SAC=[(150,176,46),(84,150,41),(216,150,41),(66,224,44),(234,224,44),(104,292,45),(196,292,45),(150,238,44)]
def _sacs():
    d=np.full((H,W),99.);
    for x,y,r in SAC:d=np.minimum(d,np.hypot(X-x,Y-y)-r)
    duct=np.where(Y<176,np.abs(X-150-4*np.sin(Y/21))-19,99.);k=8.;h=np.clip(.5+.5*(d-duct)/k,0,1);return d*(1-h)+duct*h-k*h*(1-h)
_ds=_sacs()
_af=np.minimum(np.abs(X-lp(128,152,np.clip((Y-352)/168,0,1))-5*np.sin(Y/26))-23,np.where(Y<350,99,99));AFX=lambda y:lp(128,152,cl((y-352)/168))+5*math.sin(y/26)
_as=np.where(Y>346,_af,99.)
def _alv():
    n=noise(H,W,2,31);n3=noise(H,W,9,32);bg=cells(H,W,24,20,hx('140a1c 241430 382048 503262 6c4880 8a66a0'),(8,4,14),33,nuc=(3.4,2.8,[(60,40,90),(94,68,130),(130,100,164)],.5))[0].astype(np.uint8);im=bg
    # capillary sleeve: grey, empty
    cap=(_ds>5)&(_ds<21);v=.60-.030*np.abs(_ds-10)*1.0+.05*n+.10*np.sin(_ds*.5);q=ramp(np.clip(v,0,.99),hx('221e30 38344a 545066 747086 9894a6 beBAC6 e4e0e6'),.75);im[cap]=q[cap];lum=(_ds>8.5)&(_ds<17.5);v=.40+.08*n3+.05*n-.03*np.abs(_ds-13);q=ramp(np.clip(v,0,.99),hx('16131f 282434 3c384c 565268 767288'),.8);im[lum]=q[lum];im[np.abs(_ds-21)<.9]=(12,8,20);im[np.abs(_ds-8.5)<.6]=(196,190,206);im[np.abs(_ds-17.5)<.6]=(24,18,36)
    # thin pink wall of the sac
    th=np.arctan2(Y-222,X-150);k=(_ds>0)&(_ds<=5.4);v=.62-.05*_ds+.08*n;q=ramp(np.clip(v,0,.99),hx('8a3450 bc5c70 e08e92 f8c0b6 ffe6da'),.6);im[k]=q[k];nu=k&(np.sin(X*.23)*np.sin(Y*.21)>.62)&(_ds>1.3);im[nu]=(112,48,116);im[np.abs(_ds)<.9]=(255,232,222);im[np.abs(_ds-5.4)<.6]=(60,14,40)
    # clean air inside
    k=_ds<-.8;v=.30+.012*np.clip(-_ds,0,40)+.05*n3+.22*np.exp(-((X-150)**2/900+(Y-60)**2/16000));q=ramp(np.clip(v,0,.99),hx('0a1a30 10294a 183e68 235a8a 3a80ae 66aed0'),.9);im[k]=q[k];k=(_ds<-.8)&(_ds>-5);im[k&((X+Y*1.0)%2<1)]=(74,130,170)
    return im,bg
ALV,ALB=_alv()
_ar=(_as<=30);_wr=wall(np.clip(_as,0,99),Y,41,1);_u=_ar&(_ds>21);ALV[_u]=_wr[_u];_u=(_as<=0)&(_ds>17.5);_l=ramp(np.clip(.55-.4*np.abs(_as/-23-0)*0+.06*noise(H,W,3,44),0,.99),hx('14101c 241c2c 382c3e 4e4056'),.9);ALV[_u]=_l[_u]
_jy=400;ACm=(((X-AFX(400))/24.)**2+((Y-_jy)/36.)**2+_nj*.03<1)&(_as<-1)
AIRP=[(_r.uniform(0,1),int(_r.integers(8)),_r.uniform(-1,1),_r.uniform(-1,1),_r.uniform(0,6.3)) for _ in range(96)]
def alvscene(t,b,fill=1.,bounce=0.,glow=0.):
    """b breath 0..1; fill how many air beads are in"""
    im=ALV.copy();j=int(round(2*max(0,math.sin(t*7.4))**4))
    for i in range(30):                                     # blood piles up under the clot
        r=np.random.default_rng(100+i);y=448+80*r.uniform();x=AFX(y)+r.uniform(-14,14)+math.sin(t*5+i);M.spr(im,RCB[(i+int(t*1.3))%8],x,y-j)
    shade(im,np.roll(ACm,-j,0)&(_as<-1),np.roll(CT,-j,0))
    for i,(x,y) in enumerate(((66,292),(236,300),(24,196),(273,170))):M.spr(im,RCB[(i*2)%8],x+1.5*math.sin(t+i),y+1.5*math.cos(t*1.2+i))
    for i,(u,s,a,c,ph) in enumerate(AIRP):
        if i>fill*96:break
        sx,sy,sr=SAC[s];e=.35+.65*b;tx,ty=sx+a*(sr-9)*.72,sy+c*(sr-9)*.72;q=ss(e,.10+.35*u,.55+.45*u)
        if bounce>0:                                        # beads run into the wall and come back
            w=(t*1.6+u*3)%1;an=ph;rr=(sr-7)*abs(math.sin(math.pi*w));tx,ty=lp(tx,sx+math.cos(an)*rr,bounce),lp(ty,sy+math.sin(an)*rr,bounce)
        x0,y0=150+a*12,20+60*u;mx,my=150+a*12,150
        if q<.5:x,y=lp(x0,mx,q*2),lp(y0,my,q*2)
        else:x,y=lp(mx,tx,q*2-1),lp(my,ty,q*2-1)
        x+=1.6*math.sin(t*4+ph);y+=1.6*math.cos(t*3.4+ph)
        if _ds[int(cl(y,0,H-1)),int(cl(x,0,W-1))]<-3:M.spr(im,AIRB[i%4],x,y)
    return im
# --------------------------------------------------------------- her room at night
BED_Y=345
def room(lit=1.):
    n=noise(H,W,2,3);v=.34+.10*noise(H,W,30,4)*.4+.30*np.exp(-((X-60)**2/9000+(Y-215)**2/9000))+.03*n-.0005*Y;im=ramp(np.clip(v,0,.99),hx('0c1026 141b38 1e2a4c 2c3d62 40557a 5a7492 7a96ac'),.9)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(10,10,24)
    d.rectangle((0,256,W,262),fill=(70,92,122),outline=ol);im=np.array(I);k=(Y>262)&(Y<440);im[k]=(im[k]*.80).astype(np.uint8)
    for x in range(0,W,38):im[263:440,x]=(16,22,44);im[263:440,x+1]=np.minimum(255,im[263:440,x+1]+18)
    k=Y>=440;fl=ramp(np.clip(.36+.10*np.sin(Y*.9)*0+.05*n+.14*np.exp(-((X-120)/90)**2)-.002*(Y-440),0,.99),hx('0a0c1c 14182e 20283f 303b56 445070'),.9);im[k]=fl[k];im[440:443]=(8,8,20)
    I=Image.fromarray(im);d=ImageDraw.Draw(I)               # window with the city
    x0,y0,x1,y1=196,84,284,206;d.rectangle((x0-5,y0-5,x1+5,y1+7),fill=(86,104,134),outline=ol);d.rectangle((x0,y0,x1,y1),fill=(12,16,44));r=np.random.default_rng(5);x=x0
    for i in range(9):
        w=int(r.integers(8,16));h=int(r.integers(26,86));d.rectangle((x,y1-h,min(x1,x+w),y1),fill=(20,24,58));[d.point((xx,yy),fill=(255,206,110) if r.uniform()<.5 else (90,110,170)) for yy in range(y1-h+4,y1,5) for xx in range(x+2,min(x1,x+w)-1,4) if r.uniform()<.6];x+=w
        if x>x1:break
    for i in range(16):d.point((int(r.integers(x0,x1)),int(r.integers(y0,y0+40))),fill=(200,210,240))
    d.line(((x0+x1)//2,y0,(x0+x1)//2,y1),fill=(86,104,134),width=4);d.line((x0,150,x1,150),fill=(86,104,134),width=4);d.rectangle((x0-9,y1+6,x1+9,y1+13),fill=(120,140,168),outline=ol);im=np.array(I)
    return im
def bedframe(im):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(12,10,24)
    d.rectangle((14,392,300,404),fill=(108,122,148),outline=ol);d.rectangle((14,393,300,395),fill=(176,190,210))
    for x in(34,270):d.rectangle((x,404,x+8,446),fill=(92,106,132),outline=ol);d.rectangle((x+1,404,x+3,446),fill=(150,166,190));d.ellipse((x-3,444,x+11,458),fill=(30,32,50),outline=ol);d.ellipse((x+1,448,x+7,454),fill=(120,130,150))
    d.rectangle((3,268,13,410),fill=(108,122,148),outline=ol);d.rectangle((4,269,6,409),fill=(182,196,214));im=np.array(I)
    k=(X>14)&(Y>BED_Y-2)&(Y<392);v=.74-.010*(Y-BED_Y)+.05*noise(H,W,3,7)+.04*np.sin(X/9+Y/5);q=ramp(np.clip(v,0,.99),hx('3a3f66 5a6290 8890b8 b2b8d6 d6daec f2f4fc'),.7);im[k]=q[k];im[BED_Y-3:BED_Y-1,14:]=(20,18,36);return im
def pillow(im,y=0):
    k=((X-46)/40.)**4+((Y-(330+y))/19.)**4<1;v=.80-.016*(Y-318-y)-.004*(X-30)+.05*np.sin(X/6+Y/9)+.03*noise(H,W,2,8);q=ramp(np.clip(v,0,.99),hx('4a4e7a 7078a4 9aa2c8 c4cae2 e6eaf6 ffffff'),.7);im[k]=q[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(16,14,32)
ROOM0=bedframe(room());BDY=pk('body')
_fold=noise(H,W,3,12)
def blanket(im,x0=168,wob=0.,col=0,top=None):
    """over the legs, hanging down the side of the bed"""
    yt=BED_Y-6-62*np.clip((X-x0)/22,0,1)**.55-3*np.sin(X/21+.8)-14*np.exp(-((X-292)/14)**2) if top is None else top;yb=424+5*np.sin(X/13+wob)+3*np.sin(X/6.);k=(X>x0+3*np.sin(Y/9))&(Y>yt)&(Y<yb)
    f=np.sin(X/7.5+1.4*np.sin(Y/28)+wob*.6)*np.clip((Y-352)/30,0,1)+.6*np.sin((X*.5+Y)/9)*np.clip((372-Y)/30,0,1);v=.62+.17*f-.0022*(Y-300)+.04*_fold+.12*np.clip(1-(Y-yt)/5,0,1);p=hx('24102c 421c48 663062 8c4a7a b06e92 d29cae f0ccd0') if col==0 else hx('04201e 0a3834 12564e 1e7a6c 3aa08e 74c8b4 c0ecdc');q=ramp(np.clip(v,0,.99),p,.75);im[k]=q[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k&(X>x0-6);im[e]=(16,6,22)
    s=k&(np.abs(Y-(yb-8))<1.2);im[s]=np.minimum(255,im[s].astype(int)+46).astype(np.uint8)
def bedscene(t,sit=0.,br=0.,op=0.,tint=1.):
    """sit 0 lying .. 1 sat up; op: operating light and drape"""
    im=ROOM0.copy();pillow(im);a,m=BDY['bed'][int(round(cl(sit)*11))];k=np.zeros((H,W),bool);dy=150-int(round(br))
    h=min(300,H-dy);s=im[dy:dy+h];o=cv2.dilate(m[:h].astype(np.uint8),np.ones((3,3)))>0;s[o]=(14,8,22);s[m[:h]]=a[:h][m[:h]];blanket(im,168,.5*math.sin(t*1.1))
    if op>0:
        d=im.copy();blanket(d,92,.3*math.sin(t),1,BED_Y-66-4*np.sin(X/17.)-10*np.exp(-((X-288)/16)**2)-2*np.sin(X/7.)+30*np.clip((104-X)/14,0,1));g=RIM<op*1.05;im[g]=d[g];c=np.clip(1.25-((X-150)/(26+.42*(Y-120)))**2,0,1)*(Y>128)*op;w=np.clip(c,0,1);im=np.clip(im*(.40+.60*(1-op)+.95*w[...,None]*op)+np.array([30,40,34])*w[...,None]*(RIM<w*.7)[...,None],0,255).astype(np.uint8)
        y=int(lp(-60,96,op))
        for x,r in((150,40),(92,24),(208,24)):
            yy=y+(8 if r<30 else 0);cv2.line(im,(150,-10),(x,yy),(16,20,34),9);cv2.line(im,(150,-10),(x,yy),(120,136,160),5);cv2.ellipse(im,(x,yy),(r+3,int(r*.5)+3),0,0,360,(12,14,28),-1);cv2.ellipse(im,(x,yy),(r,int(r*.5)),0,0,360,(150,166,188),-1);cv2.ellipse(im,(x,yy+3),(r-4,int(r*.5)-4),0,0,360,(255,250,220),-1)
            for i in range(6):an=i*1.047;cv2.circle(im,(int(x+math.cos(an)*r*.55),int(yy+3+math.sin(an)*r*.25)),max(2,r//10),(255,255,255),-1)
    return im
def standscene(t,q):
    """she gets up, on the far side of the bed"""
    im=ROOM0.copy();pillow(im);i=int(round(cl(q)*5));a,m=BDY['st'][i];y=int(lp(128,42,ss(q,0,1)));A=np.float32([[1,0,62],[0,1,y]]);aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;K=im.copy();K[o]=(14,8,22);K[mm]=aa[mm];g=(Y<BED_Y-2)|(X<3);im[g]=K[g]
    blanket(im,196,.4*math.sin(t),0,BED_Y-10-9*np.sin(X/15.)-6*np.sin(X/7.));return im
if __name__=='__main__':
    G=[bedscene(0,0),bedscene(0,1),bedscene(0,0,0,1),standscene(0,0),standscene(0,1),veinscene(1,0,0),veinscene(1,0,72,slow=1),veinscene(1,0,96,.35),jamscene(1),jamscene(1,1.4),alvscene(1,1),alvscene(1,.2)]
    cv2.imwrite('/tmp/pe/s1.png',np.concatenate(G[:6],1)[...,::-1]);cv2.imwrite('/tmp/pe/s2.png',np.concatenate(G[6:],1)[...,::-1])
