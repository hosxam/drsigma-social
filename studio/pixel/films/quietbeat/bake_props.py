import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);AD='/home/claude/px/vid/quietbeat/a/';T_='/home/claude/px/vid/quietbeat/t/';O={}
def box(im,x0,y0,x1,y1,c):im[max(0,int(y0)):int(y1),max(0,int(x0)):int(x1)]=c
r=np.random.default_rng(3)
# ---------------- room before sunrise: apricot plaster, arched window with rain, cedar shelf
v=.60+.05*noise(H,W,2,3)+.035*noise(H,W,26,4)-.12*(X/W)-.05*(Y/H)
im=ramp(np.clip(v,0,.99),hx('4a2430 7a3c3c a85a48 cc7a58 e49a70 f4ba90 fcd6b0 fff0d6'),.9)
# painted band of small arches along the wall
for x0 in range(-10,W,30):
    e=((X-x0-15)/11)**2+((Y-352)/16)**2;k=(np.abs(np.sqrt(e)-1)<.10)&(Y<=354);im[k]=(150,66,70);k=(np.abs(X-x0-15)<12)&(Y>354)&(Y<372)&(np.abs(np.abs(X-x0-15)-11)<1.2);im[k]=(150,66,70)
im[372:376]=(120,48,58);im[376:378]=(250,204,164)
# window, right side, night blue
wx,wy,wr=246,120,46
def arch(m):return (((X-wx)/(wr+m))**2+((Y-wy)/(wr+m))**2<1)&(Y<=wy)|((np.abs(X-wx)<wr+m)&(Y>wy)&(Y<250+m))
im[arch(9)]=(40,18,24);w_=ramp(np.clip(.55+.10*noise(H,W,1.2,8,6),0,.99),hx('3a1c1c 64302c 8e4c38 b8744c dca070'),.8);k=arch(7);im[k]=w_[k];im[arch(1)]=(30,14,24)
sky=ramp(np.clip(.25+.62*(Y-70)/190+.06*noise(H,W,9,9,3),0,.99),hx('10183a 1a2a56 2c4478 4a6698 7c8cb4 b8a8bc e8bca8'),.9);k=arch(0);im[k]=sky[k]
for x,h in((206,40),(222,66),(238,30),(252,84),(268,50),(284,36)):
    b=arch(0)&(np.abs(X-x)<7)&(Y>250-h);im[b]=(22,26,58);z=b&((X.astype(int))%4==1)&((Y.astype(int))%6<2);im[z&(noise(H,W,2,8)>.1)]=(250,200,110)
k=arch(0)&((np.abs(X-wx)<2.2)|(np.abs(Y-170)<2.2));im[k]=(110,56,42)
O['win']=arch(0)&~((np.abs(X-wx)<2.2)|(np.abs(Y-170)<2.2));O['room']=im.copy()
# table
ty=404;tb=ramp(np.clip(.55+.13*noise(H,W,1.0,8,14)+.07*noise(H,W,5,2,9)-.10*(X/W),0,.99),hx('241014 44201c 6c3626 965436 c07c4c e2aa70'),.8);t=np.zeros((H,W,3),np.uint8);k=Y>ty;t[k]=tb[k];box(t,0,ty,W,ty+2,(255,214,150));box(t,0,ty-1,W,ty,(30,12,16));O['table']=t;O['ty']=ty
# ---------------- wooden brush with strands of hair, tea glass
def brush():
    s=np.zeros((60,130,4),np.uint8);yy,xx=np.mgrid[0:60,0:130].astype(float)
    k0=(((xx-88)/34)**2+((yy-24)/15)**2<1)|((np.abs(yy-24-.0*(xx))<5.5)&(xx>6)&(xx<70))|(((xx-9)/7)**2+((yy-24)/7)**2<1)
    for x in range(62,116,5):cv2.line(s,(x,36),(x+1,50),(30,16,20,255),3)
    for x in range(62,116,5):cv2.line(s,(x,36),(x+1,49),(238,226,206,255),1)
    o=cv2.dilate(k0.astype(np.uint8),np.ones((3,3)))>0;s[o]=(30,14,16,255);v=.62-.018*(yy-14)+.08*np.sin(yy*1.6+np.sin(xx/9)*1.5);q=ramp(np.clip(v,0,.99),hx('4a2014 7c3c20 b06434 dc9450 f8c888'),.8);s[k0,:3]=q[k0];s[(np.abs(yy-15)<1.2)&(xx>70)&(xx<104)&k0]=(255,234,190,255)
    rr=np.random.default_rng(5)
    for i in range(26):
        x0=rr.uniform(60,112);p=bez([(x0,rr.uniform(34,46)),(x0+rr.uniform(-26,18),rr.uniform(40,58)),(x0+rr.uniform(-46,22),rr.uniform(48,57)),(x0+rr.uniform(-40,16),rr.uniform(38,58))],14);cv2.polylines(s,[np.round(p).astype(np.int32)],False,((44,22,24,255) if i%3 else (110,62,48,255)),1)
    return s
O['brush']=brush()
def glass():
    s=np.zeros((58,44,4),np.uint8);yy,xx=np.mgrid[0:58,0:44].astype(float);w=lambda y:12+3.5*np.cos((y-6)/44*2*np.pi)*.9+1.5*(y<10);k=(np.abs(xx-22)<w(yy))&(yy>4)&(yy<50);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;s[o]=(34,16,24,255);s[k]=(214,226,226,255);l=(np.abs(xx-22)<w(yy)-2)&(yy>14)&(yy<47);q=ramp(np.clip(.75-.03*(xx-14),0,.99),hx('5a1408 8e2c10 c4561c ec8c34 ffc870'),.8);s[l,:3]=q[l];s[(np.abs(xx-15)<1)&k]=(255,250,236,255);e=((xx-22)/20)**2+((yy-52)/5)**2<1;s[e&~k]=(34,16,24,255);e=((xx-22)/18)**2+((yy-51)/3.6)**2<1;s[e&~k]=(244,232,216,255);return s
O['glass']=glass()
# ---------------- calendar pages
def page(name,mark,n0):
    """mark: 'empty' dashed ring, 'full' red dot, None"""
    w,h=132,158;s=np.zeros((h,w,4),np.uint8);s[5:,4:]=(16,10,24,120);s[0:h-5,0:w-5]=(28,22,40,255);yy,xx=np.mgrid[0:h,0:w].astype(float);p=ramp(np.clip(.80+.05*noise(h,w,2,3)-.14*yy/h-.05*xx/w,0,.99),hx('b4a69c d4c8b8 ece2d0 f8f2e4 fffdf6'),.7);s[2:h-7,2:w-7,:3]=p[2:h-7,2:w-7]
    s[2:36,2:w-7,:3]=(36,70,160);s[2:5,2:w-7,:3]=(120,164,240);s[33:36,2:w-7,:3]=(18,34,92)
    for x in range(12,w-10,14):s[0:9,x-2:x+3]=(28,22,40,255);s[0:7,x-1:x+2]=(214,220,230,255)
    I=Image.fromarray(s[...,:3].copy());D=ImageDraw.Draw(I);D.fontmode='1';D.text((63,21),name,font=VT(32),fill=(255,250,236),anchor='mm')
    n=0
    for a in range(5):
        for b in range(7):
            x,y=8+b*17,44+a*21
            if a*7+b<n0 or n>=30:continue
            n+=1;D.rectangle((x,y,x+13,y+15),outline=(200,188,176));D.text((x+7,y+8),str(n),font=SK,fill=(96,86,104),anchor='mm')
    s[...,:3]=np.array(I);cx,cy=63,96
    if mark=='full':
        d=np.hypot(xx-cx,yy-cy);k=d<27;s[k,:3]=(130,14,38);k=d<25;q=ramp(np.clip(.72-.010*((xx-cx)+(yy-cy)),0,.99),hx('8c1230 b81e3c dc3850 f46870 ffa8a0'),.8);s[k,:3]=q[k]
    if mark=='empty':
        d=np.hypot(xx-cx,yy-cy);a=(np.arctan2(yy-cy,xx-cx)*9/math.pi)%2<1.35;k=(d<24.5);s[k,:3]=p[k];k=(np.abs(d-27)<4.5)&a;s[k,:3]=(130,14,38);k=(np.abs(d-27)<3)&a;s[k,:3]=(232,48,70)
    return s
O['pg']={n:page(n,m,o) for n,m,o in(('JAN','empty',3),('FEB','empty',6),('MAR','empty',6),('APR',None,2),('DEC','full',1),('X',None,4))}
# ---------------- velvet: the lining close up, hanging from the muscle
YB=112;q=Y-YB-3*np.sin(X/41);n1=noise(H,W,1.1,3);n2=noise(H,W,2.4,4);n3=noise(H,W,7,5)
v=.46+.16*np.sin((q*1.0+9*np.sin(X/40)+7*n3)/4.2)+.05*n1+.10*np.clip(q/90,-1,0);top=ramp(np.clip(v,0,.99),hx('3a0e18 641e26 943c34 bc5e48 da8462 f0ac86 fcd2b0'),.8)
for i in range(70):x,y=r.uniform(0,W),r.uniform(0,104);cv2.ellipse(top,(int(x),int(y)),(5,1),float(10*math.sin(x/40)),0,360,(92,28,60),-1)
k=(q>-3)&(q<22);z=ramp(np.clip(.42+.06*n1+.10*np.sin(X/5.),0,.99),hx('7a1c3c a8364e cc5c60 e88a7c f8b8a0'),.8);top[k]=z[k];top[np.abs(q+3)<1]=(74,12,32);top[np.abs(q+4.6)<.7]=(255,214,180)
fun,_,_=cells(H,W,7.5,6.5,hx('8a2044 b43a56 d85e6a f08a84 fcb4a0 ffd8c4 fff0e2'),(140,36,66),seed=6,nuc=(2.2,1.6,((96,22,84),(134,42,118),(178,86,154)),.75),jit=.45,lw=.8)
D_=(Y-YB-18)                                    # 0 at the break line
TH=176.
GX=np.arange(-4,W+20,27.);lx=[]
for i,x0 in enumerate(GX):                      # tubular glands, open below
    xc=x0+4.5*np.sin(Y/ (9+i%3) +i*1.7)*np.clip(1.15-D_/TH,.25,1);d=np.abs(X-xc);wv=1+.18*np.sin(Y/4.+i)
    k=d<9.5*wv;fun[k]=(120,24,56);k=d<8.3*wv;c=(Y/4.6+i*.4)%1;vv=.66-.25*np.clip(np.abs(c-.5)*2-.55,0,1)-.10*(X-xc)/8+.04*n1;fun[k]=ramp(np.clip(vv,0,.99),hx('b43458 d85a6c f08c88 fcbca8 ffe0cc'),.6)[k];e=((d-6.3)/1.5)**2+((c-.5)/.3)**2<1;fun[e]=(112,34,116);k=d<3.4*wv;fun[k]=(134,36,66);k=d<2.4*wv;fun[k]=ramp(np.clip(.5+.2*(X-xc)/3,0,.99),hx('4a1230 7a2848 a84c60'),.6)[k];lx.append(xc)
sp_=[]
for i,x0 in enumerate(GX[:-1]):                 # coiled little arteries between them
    if i%2:continue
    yy=np.linspace(YB-6,YB+18+TH*.80,240);xx=x0+13.5+5*np.sin((yy-YB)/3.6);p=np.stack([xx,yy],1);l=np.zeros((H,W),np.uint8);
    for w,col in((5,(80,6,26)),(3,(206,36,48)),(1,(255,120,104))):cv2.polylines(fun,[np.round(p-(w==1)).astype(np.int32)],False,col,w)
    sp_.append(p)
surf=TH+5*np.sin(X/13)+3*np.sin(X/6.+1);u=D_-surf;c=(X/5.)%1;k=(u>-10);vv=.66-.30*np.clip(np.abs(c-.5)*2-.5,0,1);fun[k]=ramp(np.clip(vv+.02*(u+10),0,.99),hx('b43458 d85a6c f08c88 fcbca8 ffe0cc fff6ea'),.6)[k];e=((c-.5)/.3)**2+((u+5.4)/2.4)**2<1;fun[e]=(112,34,116);fun[np.abs(u+10.6)<.7]=(134,36,66);fun[np.abs(u)<1.2]=(255,244,226)
O['top']=top;O['fun']=fun;O['fm']=(D_>0)&(u<0.8);O['tm']=(q<22);O['TH']=TH;O['YB']=YB;O['sp']=sp_
O['cav']=ramp(np.clip(.30+.12*noise(H,W,16,8)+.05*n2-.10*(X/W)+.10*(Y/H),0,.99),hx('10040c 200a18 341226 4c1c34 662a40'),.9)
# ---------------- beads and the early embryo
def ball(R,pal,line):
    S_=int(R*2+5)|1;i=np.zeros((S_,S_,3),np.uint8);i[:]=(1,2,3);M.blob(i,S_//2,S_//2,R,R,pal,line);a=int(S_/2-R*.45);b=max(1,int(R*.35));i[a:a+b,a:a+b]=(255,255,240);return np.dstack([i,((i!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['gold']=[ball(z,hx('5a2c04 9a5a08 dc9a18 fcc83c ffec88 fffdd8'),(58,24,4)) for z in(3,4.2,6,9,12)]
O['green']=[ball(z,hx('06403a 0c6a58 18a07c 4cd8a0 a8fcd0 f0fff4'),(4,36,40)) for z in(3,4.2,6,9)]
def blast(R,ph):
    S_=int(R*2+14)|1;c=S_//2;i=np.zeros((S_,S_,3),np.uint8);i[:]=(1,2,3);y,x=np.mgrid[0:S_,0:S_]-c;d=np.hypot(x,y);k=d<R*.9;q=ramp(np.clip(.40+.35*(-x-y)/(2*R)+.06*noise(S_,S_,3,2),0,.99),hx('8a4a30 c07c48 e8b070 fcdca0 fff6d8'),.8);i[k]=q[k];n=int(round(R*2*math.pi*.9/(R*.36)))
    for j in range(n):a=2*math.pi*j/n+ph;M.blob(i,c+R*.92*math.cos(a),c+R*.92*math.sin(a),R*.25,R*.22,hx('a85a3c d88a58 f4b880 ffdcac fff8e0'),(84,34,34),rot=a)
    rr=np.random.default_rng(3)
    for j in range(13):a=rr.uniform(-1.1,1.1)-2.2+ph;m=rr.uniform(.30,.62);M.blob(i,c+R*m*math.cos(a),c+R*m*math.sin(a),R*.19,R*.18,hx('b03c5c dc6474 f89890 ffc8b4 fff0e4'),(96,20,50))
    return np.dstack([i,((i!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['blast']=[blast(27,a) for a in np.linspace(0,2*math.pi/16,4,endpoint=False)];O['blS']=blast(11,0.)
# ---------------- pregnancy test stick, lying flat (own shape: ivory with a sea-green cap)
def stick(two):
    w,h=230,54;s=np.zeros((h,w,4),np.uint8);yy,xx=np.mgrid[0:h,0:w].astype(float);R=17
    def cap(x0,x1,R):cx=np.clip(xx,x0+R,x1-R);return np.hypot(xx-cx,yy-26)<R
    b=((xx>58)&(xx<200)&(np.abs(yy-26)<19))|cap(180,226,12)|((xx>190)&(xx<214)&(np.abs(yy-26)<12));g=cap(4,70,19)&(xx<62)
    a=b|g;o=cv2.dilate(a.astype(np.uint8),np.ones((3,3)))>0;s[o]=(24,26,38,255);v=.80-.019*(yy-10)+.02*noise(h,w,1.4,2);q=ramp(np.clip(v,0,.99),hx('8c8890 b8b2b2 dcd6d0 f2eee4 fffdf6'),.8);s[b,:3]=q[b];q=ramp(np.clip(v,0,.99),hx('06403e 0e6a60 1c9884 50c8ac a8f0d8'),.8);s[g,:3]=q[g];s[(np.abs(xx-61)<1.2)&a]=(24,26,38,255)
    for x in(26,33,40):s[16:37,x:x+2]=(8,70,64,255)
    k=(xx>200)&a;s[k,:3]=np.clip(s[k,:3]*np.array([.98,.95,.90]),0,255)
    k=(np.abs(xx-118)<37)&(np.abs(yy-26)<11);s[k]=(60,60,76,255);k=(np.abs(xx-118)<35)&(np.abs(yy-26)<9);s[k]=(255,253,250,255);s[17:19,83:154]=(206,206,214,255)
    s[35:38,160:178]=(170,166,170,255);return s
O['stick']=stick(0);O['wx']=(83,153);O['wy']=(17,36)
# ---------------- column backdrop
O['deep']=bgd('051418 0a242c 103a46 185464 227084 3490a0',5,(150,210,170));O['deepw']=bgd('100a1c 1e1230 321e4a 4a2e64 6a4480 8c609c',9,(150,200,170));O['cloth']=None
fx=noise(H,W,1.2,5,4.);wv=((X.astype(int)//3+Y.astype(int)//3)%2)*.05;O['felt']=ramp(np.clip(.50+wv+.05*fx+.10*noise(H,W,30,2)-.12*(Y/H),0,.99),hx('0a1a3a 122c5c 1e4282 305ea6 5484c4 8cb0de'),.7)
pickle.dump(O,open(AD+'props.pkl','wb'))
z=np.zeros((H,W,3),np.uint8);z[:]=(60,90,130)
for a,x,y in((O['pg']['JAN'],70,84),(O['pg']['DEC'],210,84),(O['stick'],130,200),(O['brush'],80,270),(O['glass'],180,270),(O['blast'][0],240,270),(O['blS'],270,320),(O['gold'][4],20,330),(O['gold'][2],50,330),(O['green'][3],80,330),(O['green'][1],100,330)):put(z,a[...,:3],a[...,3]>0,x,y)
m=O['cav'].copy();m[O['tm']]=O['top'][O['tm']];m[O['fm']]=O['fun'][O['fm']];rm=O['room'].copy();k=Y>ty;rm[k]=O['table'][k]
cv2.imwrite(T_+'p.png',cv2.resize(np.concatenate([rm,m,z,O['deep'],O['felt']],1),None,fx=1.35,fy=1.35,interpolation=0)[...,::-1])
