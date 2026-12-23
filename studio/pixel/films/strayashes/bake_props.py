import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);HERE='/home/claude/px/vid/strayashes/';O={}
EMB=hx('1a0408 4a0a0a 8e1a0c d0400e f47a1c fcb43c ffe07c fff8d4');r=np.random.default_rng(3)
def sm(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
# ---------------- backdrops: cold ash cloud with ember light from below
def ashbg(seed,warm=.5):
    v=.26+.13*noise(H,W,34,seed)+.07*noise(H,W,11,seed+1)+.03*noise(H,W,3,seed+2)+.16*np.exp(-(((X-150)/150)**2+((Y-230)/170)**2));im=ramp(np.clip(v,0,.99),hx('06070d 0e1119 191e2a 272e3c 3a4252 525a6a 707684'),.9);k=(np.tile(B8+.5,(66,38))[:H,:W]<warm*sm(Y,330,560)*(1+.5*noise(H,W,20,seed+3)));im[k]=(im[k]*.55+np.array([120,44,18])*.45).astype(np.uint8);return im
O['ash']=ashbg(4);O['ash2']=ashbg(9,.25)
# ---------------- calendar page: same day ringed every month
def page(name,n0,wide=126,h=140):
    w=wide;s=np.zeros((h,w,4),np.uint8);s[5:,4:]=(8,8,14,255);s[0:h-5,0:w-5]=(20,16,26,255);yy,xx=np.mgrid[0:h,0:w].astype(float);p=ramp(np.clip(.80+.05*noise(h,w,2,3)-.14*yy/h-.05*xx/w,0,.99),hx('aaa29c cac2b8 e4dccf f4ede0 fffbf2'),.7);s[2:h-7,2:w-7,:3]=p[2:h-7,2:w-7]
    s[2:34,2:w-7,:3]=(62,66,86);s[2:5,2:w-7,:3]=(132,138,162);s[31:34,2:w-7,:3]=(30,30,46)
    for x in range(12,w-10,14):s[0:9,x-2:x+3]=(20,16,26,255);s[0:7,x-1:x+2]=(214,220,230,255)
    I=Image.fromarray(s[...,:3].copy());D=ImageDraw.Draw(I);D.fontmode='1';D.text((w//2-2,20),name,font=VT(32),fill=(255,248,232),anchor='mm');n=0
    for a in range(5):
        for b in range(7):
            x,y=7+b*16,40+a*18
            if a*7+b<n0 or n>=30:continue
            n+=1;D.rectangle((x,y,x+13,y+14),outline=(196,186,178));D.text((x+7,y+7),str(n),font=SK,fill=(90,84,100),anchor='mm')
    s[...,:3]=np.array(I);cx,cy=7+4*16+7,40+2*18+7;d=np.hypot((xx-cx)*.94,yy-cy)+.8*np.sin(np.arctan2(yy-cy,xx-cx)*2+1);k=d<12;s[k&(np.abs(xx-cx)<7)&(np.abs(yy-cy)<7),:3]=(250,214,190);D2=Image.fromarray(s[...,:3].copy());q=ImageDraw.Draw(D2);q.fontmode='1';q.text((cx,cy),str(2*7+4-n0+1),font=SK,fill=(120,10,24),anchor='mm');s[...,:3]=np.array(D2)
    k=np.abs(d-14.5)<4;s[k,:3]=(110,10,24);k=np.abs(d-14.5)<2.8;s[k,:3]=(236,46,48);k=(np.abs(d-15.4)<.8)&(xx+yy<cx+cy);s[k,:3]=(255,150,120);return s
O['pg']={n:page(n,o) for n,o in(('APR',2),('MAY',3),('JUN',1),('JUL',4),('AUG',2),('SEP',3))};O['ring']=(7+4*16+7-126/2,40+2*18+7-140/2)
# ---------------- ultrasound picture of a normal pelvis (womb side on, thin lining)
us=pickle.load(open('/home/claude/px/vid/onedrop/a/props.pkl','rb'))['usT'];O['us']=us
def filmspr(stamp):
    w,h=150,186;s=np.zeros((h,w,4),np.uint8);s[6:,5:]=(6,6,12,255);s[:h-6,:w-5]=(16,18,28,255);s[1:h-7,1:w-6]=(58,66,84,255);s[3:h-9,3:w-8]=(9,11,18,255);a=us[60:400:2,16:284:2];hh,ww=a.shape[:2];x0,y0=5,8;a=a[:h-20,:w-14];s[y0:y0+a.shape[0],x0:x0+a.shape[1],:3]=np.clip(a.astype(int)*1.15+4,0,255);s[3:h-9,3:5,:3]=(96,106,128)
    I=Image.fromarray(s[...,:3].copy());D=ImageDraw.Draw(I);D.fontmode='1'
    for i in range(6):D.rectangle((w-16,20+i*22,w-13,30+i*22),fill=(150,160,176))
    s[...,:3]=np.array(I);return s
O['film']=filmspr(0)
def stamp(tx,col):
    w,h=len(tx)*14+20,38;I=Image.new('RGB',(w,h),(1,2,3));D=ImageDraw.Draw(I);D.fontmode='1';D.rectangle((1,1,w-2,h-2),fill=(236,246,232));D.rectangle((1,1,w-2,h-2),outline=(10,24,20),width=2);D.rectangle((4,4,w-5,h-5),outline=col,width=2);D.text((w//2,h//2),tx,font=VT(32),fill=col,anchor='mm');a=np.array(I);return np.dstack([a,((a!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['ok']=stamp('NORMAL',(16,130,84))
# ---------------- flakes and flat patches, by heat
def blobs(R,seed,sq=.8):
    S_=int(R*2+8)|1;c=S_//2;y,x=np.mgrid[0:S_,0:S_]-c;a=np.arctan2(y,x);q=np.random.default_rng(seed);rad=R*(1+.10*np.sin(a*2+q.uniform(0,6))+.07*np.sin(a*3+q.uniform(0,6))+.05*np.sin(a*7+q.uniform(0,6)));return np.hypot(x,y/sq)/rad,noise(S_,S_,max(1.2,R/5),seed),noise(S_,S_,max(1.,R/9),seed+5),x,y
def patch(R,seed,heat,sq=.8):
    d,n,n2,x,y=blobs(R,seed,sq);s=np.zeros(d.shape+(4,),np.uint8);bb=np.tile(B8+.5,(9,9))[:d.shape[0],:d.shape[1]];k=(d<1.16)&(bb<(1.16-d)*3.4);s[k]=(44,16,20,255);k=d<1;v=.34+.12*n-.010*(x+y)*12/R;s[k,:3]=ramp(np.clip(v,0,.99),hx('0c0a12 1c1822 302a36 4a434e 6c6470 948c96'),.9)[k];cr=np.abs(n+.4*n2)<(.10+.75*heat);g=np.clip(heat*(1.15-d*.75)+.16*n2,0,.99);k2=(d<1)&cr&(heat>.03);s[k2,:3]=ramp(g,EMB,.8)[k2];rim=(d<1)&(d>1-min(.34,2.2/R));s[rim,:3]=ramp(np.clip(.18+.62*heat+.1*n2,0,.99),EMB,.7)[rim];return s
O['spot']={R:[[patch(R,sd*7+R,h/7) for h in range(8)] for sd in range(4)] for R in(4,6,9,14,24)}
O['flake']=[[patch(R,30+sd,.55+.12*j,.62) for j in range(4)] for R in(3.2,4.5,6.5) for sd in range(3)]
def ball(R,pal,line):
    S_=int(R*2+5)|1;i=np.zeros((S_,S_,3),np.uint8);i[:]=(1,2,3);M.blob(i,S_//2,S_//2,R,R,pal,line);a=int(S_/2-R*.45);b=max(1,int(R*.35));i[a:a+b,a:a+b]=(255,255,240);return np.dstack([i,((i!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['gold']=[ball(z,hx('4a3a08 8c7210 d4b024 f8dc58 fff6b0 fffff0'),(44,30,4)) for z in(2.4,3.4,4.6)]
def drop(R):
    h,w=int(R*3.4)|1,int(R*2+6)|1;y,x=np.mgrid[0:h,0:w].astype(float);cx=w//2;cy=h-R-3;t=np.clip((cy-y)/(R*2),0,1);wd=np.where(y>cy,np.sqrt(np.clip(R*R-(y-cy)**2,0,None)),R*(1-t)**1.25);k=(np.abs(x-cx)<wd+.3)&(y>2);s=np.zeros((h,w,4),np.uint8);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;s[o]=(30,4,12,255);v=.55-.045*((x-cx)+(y-cy)*.6)*6/R;s[k,:3]=ramp(np.clip(v,0,.99),hx('4a0612 7e0c1c b4182a dc3640 f87068 ffc0b0'),.8)[k];return s
O['drop']=[drop(z) for z in(3,4.5,7)]
# ---------------- cross-section of the belly lining: where one patch takes root
YS=212;q=Y-YS-5*np.sin(X/46.)-2*np.sin(X/17.+1);n1=noise(H,W,1.1,3);n2=noise(H,W,2.4,4);n3=noise(H,W,9,5)
cv=ramp(np.clip(.24+.12*noise(H,W,22,8)+.05*n2+.10*(Y/YS),0,.99),hx('080810 121420 1e2232 2e3448 444a60'),.9)
tis,_,_=cells(H,W,13,11,hx('5a1c30 86303e b04c4e d0705e e89a7c f8c4a2 ffe4cc'),(84,20,36),seed=6,nuc=(3.2,2.4,((74,22,70),(104,34,94),(150,70,130)),.75),jit=.45,lw=1.1)
dk=np.clip(1-(q-20)/330,.45,1)[...,None];tis=(tis*dk).astype(np.uint8)
for i in range(26):                                     # collagen between the cells
    x0,y0=r.uniform(-20,W),r.uniform(YS+40,H);p=bez([(x0,y0),(x0+40,y0-14+r.uniform(-8,8)),(x0+80,y0+r.uniform(-10,14)),(x0+130,y0+r.uniform(-12,12))],30);cv2.polylines(tis,[np.round(p).astype(np.int32)],False,(96,30,48),3);cv2.polylines(tis,[np.round(p).astype(np.int32)],False,(222,158,130),1)
c_=(X/9.+.3*np.sin(Y/9))%1;k=(q>-1)&(q<11);v=.62-.30*np.clip(np.abs(c_-.5)*2-.55,0,1)-.02*q+.04*n1;tis[k]=ramp(np.clip(v,0,.99),hx('8a3440 b85a58 dc8674 f4b496 ffdcc0 fff4e4'),.7)[k];k=(((c_-.5)/.28)**2+((q-5.5)/2.6)**2<1);tis[k]=(98,30,84);tis[np.abs(q+1)<1.3]=(40,8,20);k=(q>=11)&(q<13);tis[k]=(110,30,46)
VY=432.                                               # the big vessel underneath
vb=VY+9*np.sin(X/52.+.6);e=np.abs(Y-vb);k=e<25;tis[k]=(44,6,20);k=e<23;v=.66-.02*(Y-vb)-.0*X+.05*n1;tis[k]=ramp(np.clip(v,0,.99),hx('6a1420 9c2430 c84440 e8705c fca888'),.8)[k];k=e<16;tis[k]=ramp(np.clip(.40+.06*n2-.012*(Y-vb),0,.99),hx('3a0614 5c0c1e 84162a a82434'),.8)[k]
b=cv.copy();k=q>-2.3;b[k]=tis[k];O['sec']=b;O['secq']=q.astype(np.float32);O['VY']=VY
# the patch itself: glands and stroma, ash-dark rim
def nest():
    w,h=176,104;yy,xx=np.mgrid[0:h,0:w].astype(float);u=(xx-88)/80;v0=(yy-50)/42;a=np.arctan2(v0,u);d=np.hypot(u,v0)*(1+.05*np.sin(a*5+1)+.04*np.sin(a*9));s=np.zeros((h,w,4),np.uint8);k=d<1.04;s[k]=(30,6,18,255)
    st,_,_=cells(h,w,6,5.5,hx('5a1030 8a1e40 b63a50 d86264 f09480 ffc8ac'),(70,8,34),seed=3,nuc=(1.8,1.3,((60,14,60),(96,30,88),(140,60,120)),.8),jit=.45,lw=.8);k=d<1;s[k,:3]=st[k]
    for (cx,cy,R) in((46,46,13),(78,34,15),(112,44,14),(66,66,11),(98,70,12),(134,54,9),(28,54,8)):
        aa=np.arctan2(yy-cy,xx-cx);q=np.hypot(xx-cx,(yy-cy)*1.1)/(R*(1+.10*np.sin(aa*3+cx)));k=(q<1.12);s[k,:3]=(76,10,34);k=q<1.0;c=((aa/(2*math.pi))*R*1.15)%1;v=.72-.35*np.clip(np.abs(c-.5)*2-.5,0,1);s[k,:3]=ramp(np.clip(v,0,.99),hx('a83c50 d8686a f4a08c ffd2b8 fff0e0'),.6)[k];k=(((c-.5)/.3)**2+((q-.86)/.09)**2<1);s[k,:3]=(92,24,86);k=q<.60;s[k,:3]=ramp(np.clip(.4+.1*np.sin(xx),0,.99),hx('3a0614 5c0c1e 84162a'),.7)[k]
    k=(d<1)&(d>.90);s[k,:3]=ramp(np.clip(.4+.25*noise(h,w,2,4),0,.99),hx('14101a 2a222c 443a44 6a5e66'),.8)[k];return s
O['nest']=nest()
# ---------------- one stretch of belly lining seen from above: a round lump and flat specks, then the same field as the scan draws it
v=.52+.09*noise(H,W,26,11)+.05*noise(H,W,7,12)+.02*n1-.10*(Y/H)+.05*np.sin((X*.5+Y)/23+2*noise(H,W,30,2));ts=ramp(np.clip(v,0,.99),hx('5a1c2c 86323c b05250 d07864 e69e80 f6c6a4 ffe6cc'),.9)
for i in range(11):
    x0=r.uniform(0,W);y0=r.uniform(-20,H);p=[(x0,y0)];a=r.uniform(0,6.28)
    for j in range(24):a+=r.normal(0,.33);p.append((p[-1][0]+8*math.cos(a),p[-1][1]+8*math.sin(a)))
    p=np.round(bez(p[::4],70)).astype(np.int32) if False else np.round(np.array(p)).astype(np.int32);cv2.polylines(ts,[p],False,(150,44,54),3);cv2.polylines(ts,[p],False,(214,78,74),1)
k=(((X-90)*.8+(Y-60)*.6)%37<1.4)&(noise(H,W,9,14)>1.25);ts[k]=(255,226,200)
LX,LY,LR=150,196,56;d=np.hypot(X-LX,Y-LY)/LR;k=(np.hypot(X-LX-10,Y-LY-13)/LR<1.06);ts[k]=(ts[k]*.5).astype(np.uint8);k=d<1.04;ts[k]=(40,8,20);k=d<1;nz=np.sqrt(np.clip(1-d*d,0,1));li=-.48*(X-LX)/LR-.6*(Y-LY)/LR+.64*nz;v=.12+.66*np.clip(li,0,1)+.05*noise(H,W,5,20)+.30*np.clip(li,0,1)**24;ts[k]=ramp(np.clip(v,0,.99),hx('2a0a1e 4c1430 742444 9c3c56 c46068 e4907c f8c4a4 fff0dc'),.9)[k]
for i in range(5):a=2.2+i*.8;p=[(LX+LR*q*math.cos(a+.5*q*math.sin(i)),LY+LR*q*math.sin(a+.5*q*math.sin(i))) for q in np.linspace(.25,.95,14)];cv2.polylines(ts,[np.round(np.array(p)).astype(np.int32)],False,(122,26,52),1)
O['ts']=ts;O['lump']=(LX,LY,LR);O['specks']=[(66,388,2,0),(118,362,1,1),(168,398,2,2),(222,368,1,3),(92,430,1,2),(204,430,2,1),(142,440,1,0),(250,410,0,1),(46,430,0,3),(150,352,0,2),(188,352,0,0),(258,446,1,3)]
sp=noise(H,W,1.0,31,1.9);s2=noise(H,W,2.6,32,2.);s3=noise(H,W,12,33);v=.34+.10*s3+.11*sp+.07*s2+.05*np.sin(Y/9.+s3*2);k=d<1;v=np.where(k,.10+.04*sp+.03*s2,v);v=np.where(np.abs(d-1.02)<.06,.86+.08*sp,v);v=np.where((np.abs(X-LX)<LR*.8)&(Y>LY+LR*1.05)&(Y<LY+LR*2.1),v+.20*(1-(Y-LY-LR)/LR),v);O['tsg']=ramp(np.clip(v,0,.99),hx('05080c 0e141c 1a242e 2c3a46 44555f 62747c 86969a adb9b8 d2d8d2 f4f4ea'),.8)
# ---------------- medicines: a tablet strip, a hormone strip with arrows
def strip(w,h,nx,ny,R,pal,pill,line):
    s=np.zeros((h,w,4),np.uint8);yy,xx=np.mgrid[0:h,0:w].astype(float);s[6:,5:]=(8,8,14,255);s[:h-6,:w-5]=line+(255,);v=.62+.10*np.sin((xx+yy)/3.)*.5+.06*noise(h,w,2,3)-.18*((xx+yy)/(w+h));k=(yy>1)&(yy<h-8)&(xx>1)&(xx<w-7);s[k,:3]=ramp(np.clip(v,0,.99),pal,.8)[k];P=[]
    for j in range(ny):
        for i in range(nx):
            cx,cy=(i+.5)*(w-7)/nx+1,(j+.5)*(h-8)/ny+1;P.append((cx,cy));d=np.hypot(xx-cx,yy-cy);k=d<R+3;s[k,:3]=(s[k,:3]*.55).astype(np.uint8);k=d<R;v=.72-.030*((xx-cx)+(yy-cy))*8/R;s[k,:3]=ramp(np.clip(v,0,.99),pill,.8)[k];k=(np.abs(d-R-1.5)<.9)&(xx+yy<cx+cy);s[k,:3]=(255,255,250);k=np.hypot(xx-cx+R*.35,yy-cy+R*.4)<R*.22;s[k,:3]=(255,255,255)
    return s,P
SIL=hx('4a5062 6c7488 949cae bcc4d0 dee4ea f8fafc');O['tabs'],O['tabp']=strip(172,120,3,2,19,SIL,hx('9a8c84 c4b8ac e6dccf faf4e8 ffffff'),(24,24,36))
O['horm'],O['hormp']=strip(214,150,7,4,9.5,hx('1c3a4a 2c5668 447c8c 6aa4ac 9cccca d2ecdf'),hx('8a3a08 c4681a f09c3c ffcc78 fff0c4'),(10,20,30))
def tab(R):
    S_=2*R+9;yy,xx=np.mgrid[0:S_,0:S_].astype(float)-S_//2;s=np.zeros((S_,S_,4),np.uint8);k=(np.hypot(xx,(yy)*1.35)<R+1.5)|((np.abs(xx)<R+1.5)&(yy>0)&(np.hypot(xx,(yy-R*.34)*1.35)<R+1.5));s[k]=(34,28,40,255);k=(np.hypot(xx,(yy-R*.30)*1.35)<R)|((np.abs(xx)<R)&(yy>0)&(yy<R*.3));s[k,:3]=(168,156,152);k=np.hypot(xx,yy*1.35)<R;s[k,:3]=ramp(np.clip(.80-.008*(xx+yy)*24/R,0,.99),hx('b0a49c d8cec4 f4ece0 ffffff'),.8)[k];k=(np.abs(yy)<1.6)&(np.abs(xx)<R*.75);s[k,:3]=(150,138,136);return s
O['tab']=tab(34)
# ---------------- knitted baby shoes
def bootie():
    w,h=112,104;yy,xx=np.mgrid[0:h,0:w].astype(float);sole=(((xx-60)/46)**2+((yy-76)/20)**2<1);foot=(((xx-66)/40)**2+((yy-66)/25)**2<1);leg=(np.abs(xx-38-.05*(yy-40))<22)&(yy>22)&(yy<78);cuff=(np.abs(xx-38)<26)&(yy>12)&(yy<31);k=foot|leg|sole;s=np.zeros((h,w,4),np.uint8);o=cv2.dilate((k|cuff).astype(np.uint8),np.ones((3,3)))>0;s[o]=(34,20,30,255);PAL=hx('6a4a1c a07830 d0a450 ecca7c fce8b0 fffbe4');f=lambda v:ramp(np.clip(v,0,.99),PAL,.8)
    kn=.12*np.abs(np.sin(xx*.62+np.where((yy.astype(int)//4)%2==0,1.0,-1.0)*(yy%4)*.35))+.05*np.sin(yy*1.57);v=.93-.0042*(xx-20)-.0050*(yy-20)-kn;s[k,:3]=f(v)[k];kk=cuff;v=.86-.006*(xx-14)-.16*(np.sin(xx*1.05)<-.3);s[kk,:3]=f(v)[kk];k=np.abs(yy-31)<1;s[k&cuff|(k&leg),:3]=(120,84,40);k=sole&~foot&(yy>78);s[k,:3]=f(.55-.004*xx-kn*.5)[k]
    for x,y in((50,42),(26,42)):cv2.circle(s,(x,y),7,(150,30,30,255),-1);cv2.circle(s,(x,y),5,(240,96,60,255),-1)
    cv2.circle(s,(38,42),4,(150,30,30,255),-1);cv2.circle(s,(38,42),3,(255,150,100,255),-1);return s
O['boot']=bootie()
O['cloth']=ramp(np.clip(.44+((X.astype(int)//3+Y.astype(int)//3)%2)*.05+.05*noise(H,W,1.2,5,4.)+.10*noise(H,W,30,2)-.12*(Y/H),0,.99),hx('12141e 20242f 323846 485062 646c7e 868e9e'),.7)
pickle.dump(O,open(HERE+'a/props.pkl','wb'))
z=O['cloth'].copy()
def pt(a,x,y,s=1.):put(z,a[...,:3],a[...,3]>0,x,y,s)
pt(O['pg']['APR'],70,80);pt(O['film'],220,100);pt(O['ok'],220,40);pt(O['tabs'],90,220);pt(O['tab'],230,230);pt(O['horm'],110,360);pt(O['boot'],240,330)
for i,R in enumerate((4,6,9,14,24)):
    for j,h in enumerate((0,3,7)):pt(O['spot'][R][i%4][h],20+i*36+R,450+j*22)
for i in range(9):pt(O['flake'][i][2],200+i*11,420)
for i in range(3):pt(O['drop'][i],220+i*20,460);pt(O['gold'][i],220+i*20,490)
a=O['sec'].copy();n=O['nest'];put(a,n[...,:3],n[...,3]>0,150,250)
cv2.imwrite(HERE+'t/p.png',cv2.resize(np.concatenate([z,O['ash'],a,O['ts'],O['tsg']],1),None,fx=1.3,fy=1.3,interpolation=0)[...,::-1])
