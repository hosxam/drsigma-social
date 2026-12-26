"""kitchen, face, hand, throat, organs, bottles"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/heavykettle','/home/claude/px/vid/kettleclock']
from kit import *
import importlib.util as _u
def _load(n,p):s=_u.spec_from_file_location(n,p);m=_u.module_from_spec(s);s.loader.exec_module(m);return m
KC=_load('kcscen','/home/claude/px/vid/kettleclock/scen.py')
from sec import section,fibres,bead,clump
paste,shadow,dust,light,iris,halo,resz,u8,steam=KC.paste,KC.shadow,KC.dust,KC.light,KC.iris,KC.halo,KC.resz,KC.u8,KC.steam
HERE='/home/claude/px/vid/heavykettle/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));HN,FC,BD=pk('hand'),pk('face'),pk('body')
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];RR=np.random.default_rng(9).random((300,5))
_f=open('/home/claude/px/vid/kettleclock/facepe.py').read();assert 'by=.86' in _f;_g={};exec(_f.replace('by=.86','by=1.10').replace("im[cr]*.62","im[cr]*.74").replace("(v<yu+.105+.05*np.clip(u,0,1))","(v<yu+.045)").replace("im[lash]=(24,10,14)","im[lash]=(52,22,34)").replace("wing=fr&","wing=(u>9)&fr&"),_g);EX,EY,EW=_g['EX'],_g['EY'],_g['EW']
VIO=hx('260a24 3e143a 5a2454 74386c 8c4e82 a4689a bc88b0 d4aeca ead2e2')
def NZE(x,y):return np.sin(x*900+3*np.sin(y*700))*.5+np.sin(y*1300+2*np.sin(x*1100))*.5
def helio(im,P,sk,o,k=1.):
    """violet, slightly swollen upper lids, both sides; a trace along the lower lid"""
    im=im.astype(float);x,y,z=P[...,0],P[...,1],P[...,2];fr=sk&(z>-.045);g=im@np.array([.3,.59,.11])/255.;dz=np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
    for ex,s in EX:
        u=(x-ex)/EW*s;v=(y-EY)/EW;a=np.clip(1-u*u,0,1);yu=.60*o*a**.62+.05*u-.03;yl=-.30*o*a**.8+.05*u-.03;top=1.02-.22*np.clip(u,0,1.3)**2;q=(v-yu)/np.maximum(top-yu,.05)
        nz=NZE(x,y);w=np.clip((1.52-np.abs(u-.06)+.22*nz)/.62,0,1)*np.clip((1.34-q+.20*nz)/.60,0,1)*(q>-.02);dome=np.sqrt(np.clip(1-((q-.46)/.52)**2,0,1))*np.clip(1.25-np.abs(u),0,1)**.5;sh=-.03+g*.50+.42*dome*(1.15-.55*q-.18*u*s)-.20*np.exp(-((q-1.02)/.13)**2)-.16*np.exp(-(q/.10)**2)+.05*nz
        m=fr&(w*k*1.10>dz);r=VIO[np.clip(np.floor(np.clip(sh,0,.99)*9+(dz-.5)*.8),0,8).astype(int)];mxw=(.42+.40*w)[...,None];im[m]=(im*(1-mxw)+r*mxw)[m]
        bag=np.exp(-((v-yl+.42)/.16)**2)*np.clip(1.05-np.abs(u),0,1);cr=np.exp(-((v-yl+.66+.10*u*u)/.05)**2)*np.clip(1.05-np.abs(u),0,1);im[fr]=(im*(1+.16*bag[...,None]-.26*cr[...,None]))[fr]
        w=np.clip((1.05-np.abs(u))/.3,0,1)*np.clip(1-(yl-.05-v)/.34,0,1)*(v<yl);m=fr&(w*k*.55>dz);im[m]=(im*.62+np.array([136,74,126])*.38)[m]
    return im
def face(t,key='B',o=.80,worry=.45,gaze=(0,0),k=1.,smile=0.,bg=None,blink=True):
    d=FC[key];im=(ROOM if bg is None else bg).copy();dust(im,t,18)
    if blink and (t*.31+.55)%1<.045:o=.08
    P=d['P'].astype(float);a=_g['paint'](helio(d['im'],P,d['face'],o,k),P,d['face'],o,worry,gaze,1.,0.,smile);m=d['m'].copy();y=int(round((1.2 if key=='B' else .8)*math.sin(t*2)));ol=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([20,12,26],np.uint8),ol,0,y);paste(im,a,m,0,y)
    if y>0:im[:y]=im[y:y+1] if key=='E' else im[:y]
    if y<0:im[y:]=im[y-1:y]
    return im
def eyepx(key,i):P=FC[key]['P'];e=np.where(FC[key]['face'],np.hypot(P[...,0]-EX[i][0],P[...,1]-EY-.009),9);j=e.argmin();return j%300,j//300
EP={k:[eyepx(k,i) for i in(0,1)] for k in 'BE'}
def _room():
    """clinic: warm wall, blue curtain, soft lamp"""
    im=np.zeros((H,W,3));q=(Y/H)[...,None];im[:]=np.array((226,178,120))*(1-q)+np.array((150,92,84))*q;k=X<92;c=.5+.32*np.sin(X*.30+.6*np.sin(Y*.012))+.1*np.sin(X*.9);im[k]=(np.array([26,96,110])*(1-c[...,None])+np.array([92,190,186])*c[...,None])[k];im[(X>=92)&(X<98)]=(90,50,60)
    k=(X>196)&(X<282)&(Y>50)&(Y<170);im[k]=(70,48,70);k=(X>202)&(X<276)&(Y>56)&(Y<164);im[k]=(236,222,196);k&=(np.abs((Y-70)%20-3)<2)&(X>212)&(X<266-((Y//20)%3)*9);im[k]=(150,136,150);im=cv2.GaussianBlur(im.astype(np.float32),(0,0),3.2);im*=1+.03*noise(H,W,9,4)[...,None];return u8(np.floor(im/14.+DZ[...,None])*14.)
ROOM=_room()
# ------------------------------------------------- the stove
CT=352
def _kitchen():
    n1,n3=noise(H,W,24,3),noise(H,W,3,5);s=40;gx,gy=X%s,(Y+8)%s;v=.60+.07*n1+.16*(1-X/W)-.12*Y/H+.03*n3;im=ramp(np.clip(v,0,.99),hx('5a6a78 8498a0 aec0c0 d2dcd4 ecefe4 fbfaf2'),.9);i,j=(X//s).astype(int),((Y+8)//s).astype(int);r=np.hypot(gx-20,gy-20);p=np.abs(np.sin(np.arctan2(gy-20,gx-20)*2))
    k=((i+j)%2==0)&((np.abs(r-13)<1.8)|(r<4)|((r<11)&(p>.72)));im[k]=ramp(np.clip(v-.1,0,.99),hx('0c2a5a 1c4a8a 3a70b4 6c9cd0 a8c8e6'),.9)[k];k=((i+j)%2==1)&(np.abs(gx-20)+np.abs(gy-20)<8);im[k]=ramp(np.clip(v-.08,0,.99),hx('8a3a10 c06a20 e49a3c f4c878'),.9)[k]
    k=(gx<2)|(gy<2);im[k]=u8(im[k]*.66);k=((gx>=2)&(gx<4))|((gy>=2)&(gy<4));im[k]=u8(im[k]*1.06+8)
    k=Y>CT-16;w=.42+.10*np.sin(Y*.5)*0+.10*n1+.18*np.exp(-((X-70-(Y-CT)*.4)/50)**2)-.0016*(Y-CT)+.03*n3;im[k]=ramp(np.clip(w,0,.99),hx('10141e 222a38 3c4656 5e6a7a 8894a0 b8c2ca e6ecf0'),.9)[k];im[CT-18:CT-15]=(236,242,246);im[CT-15:CT-13]=(40,46,60)
    k=Y>446;im[k]=ramp(np.clip(.42+.1*n1-.002*(Y-446),0,.99),hx('0c0e16 1a1e2a 2c3240 485062 6c7688'),.9)[k];im[444:447]=(12,12,20)
    for x in(60,150,240):
        cv2.circle(im,(x,480),19,(10,10,18),-1);cv2.circle(im,(x,479),16,(150,40,44),-1);cv2.circle(im,(x-4,474),6,(226,110,100),-1);cv2.line(im,(x,479),(x,466),(255,236,214),2)
    cv2.ellipse(im,(140,CT+14),(92,20),0,0,360,(12,12,20),-1);cv2.ellipse(im,(140,CT+12),(70,13),0,0,360,(70,76,92),-1);cv2.ellipse(im,(140,CT+11),(54,9),0,0,360,(26,28,40),-1);return im
KIT=_kitchen()
def stove(t,lift=0.,shk=0.,grip=1.,since=9.,tilt=0.):
    """kettle on the gas; lift in px; since = seconds after the thud"""
    im=KIT.copy();light(im,t,.34,(255,226,160),0,CT-18)
    for i in range(22):       # the ring of flame
        a=3.14159*(i+.5)/22*2;x=140+58*math.cos(a);y=CT+11+9*math.sin(a);h=11+4*math.sin(t*19+i*2.3)+2*math.sin(t*31+i);
        for w,hh,c in((5,h,(30,70,200)),(3,h*.75,(90,170,250)),(1,h*.5,(226,246,255))):cv2.line(im,(int(x),int(y)),(int(x+1.5*math.sin(t*13+i)),int(y-hh)),c,w)
    jx=shk*1.5*math.sin(t*61);jy=shk*1.1*math.cos(t*47);rot=shk*1.2*math.sin(t*38)+tilt;a,m=HN['kettle'][:2]
    for x0,x1 in((52,86),(194,228)):cv2.line(im,(x0,CT+13),(x1,CT-1),(12,12,20),7);cv2.line(im,(x0,CT+12),(x1,CT-2),(108,116,134),3)
    A=cv2.getRotationMatrix2D((132,30),rot,1.);a=cv2.warpAffine(a,A,(300,300),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(300,300),flags=0)>0;kx,ky=8+jx,CT-282-lift+jy
    z=np.zeros((H,W),bool);z[(np.abs(X-142)/(84-.8*lift))**2+(np.abs(Y-CT-8)/11)**2<1]=True;im[z&(DZ<.72)]=u8(im[z&(DZ<.72)]*.35);shadow(im,m,kx+18,ky+10,.45,hi=CT-18);paste(im,a,m,kx,ky)
    steam(im,276+jx,ky+110,t,.55,14)
    g,gm=HN['grip']['im'],HN['grip']['m'];gx,gy=140-120+jx*1.3,ky+28-205+10;gy-=230*(1-grip)
    if gy>0:g=np.concatenate([np.repeat(g[:1],int(gy)+1,0),g]);gm=np.concatenate([np.repeat(gm[:1],int(gy)+1,0),gm]);gy-=int(gy)+1
    shadow(im,gm,gx+16,gy+10,.5,hi=CT-18);paste(im,g,gm,gx,gy)
    if 0<=since<.62:           # water slops out of the spout, a ring runs through the grate
        for i in range(15):
            z=RR[i];vx=20+70*z[0];vy=-60-120*z[1];x=278+vx*since*.8-30*z[4]*since;y=CT-172+vy*since+430*since*since
            if y<CT+20:cv2.circle(im,(int(x),int(y)),2+int(z[2]*2),(40,96,150),-1);cv2.circle(im,(int(x),int(y)),1+int(z[2]*2),(160,220,244),-1)
        for s in(-1,1):
            for j in range(3):x=142+s*(88+since*70+j*9);cv2.line(im,(int(x),CT-4-j*4),(int(x+s*7),CT-7-j*6),(255,240,200),2) if since<.3 else None
    return im
# ------------------------------------------------- people
def stairs(q,t):L=BD['stair'];im=L[int(round(cl(q)*(len(L)-1)))].copy();light(im,t,.34,(255,226,180),0,H);dust(im,t,16);return im
def _bed():
    n=noise(H,W,26,5);v=.50+.10*n+.05*np.sin(X*.42)*(np.abs((X%30)-15)<4)+.14*(1-X/W);im=ramp(np.clip(v,0,.99),hx('3a1838 5e2a50 8a4668 b46c80 d89c9c f0c8b8 fbe6d6'),.9);cx,cy=150,214
    e=((X-cx)/128)**2+((Y-cy)/178)**2;im[e<1.12]=(60,30,20);k=(e<1.10)&(e>.97);im[k]=ramp(np.clip(.6-.35*((X-cx)/128*.6+(Y-cy)/178*.7)+.1*np.sin(np.arctan2(Y-cy,X-cx)*40),0,.99),hx('5a3010 8a5218 c08a30 e8c05c fae8a0'),.8)[k];k=e<=.97;w=.40+.10*n+.22*np.sin((X+Y*.7)*.012+1)**6;im[k]=ramp(np.clip(w,0,.99),hx('143040 24505e 3e7480 669c a4 98c4c4 d0ecE8'.replace('669c a4','669ca4')),.9)[k];return im
MIR=_bed()
def brush(im,x,y,rot=0.):
    c,s=math.cos(rot),math.sin(rot);f=lambda a,b:(int(round(x+a*c-b*s)),int(round(y+a*s+b*c)));P=lambda *q:np.array([f(*z) for z in q],np.int32)
    for w,c0 in((13,(30,12,20)),(9,(170,90,40)),(3,(236,176,104))):cv2.line(im,f(0,16),f(0,44),c0,w)
    for r,c0 in((0,(30,12,20)),(2,(186,100,46))):cv2.ellipse(im,f(0,-6),(15-r,25-r),math.degrees(rot),0,360,c0,-1)
    cv2.ellipse(im,f(-2,-6),(9,18),math.degrees(rot),0,360,(96,44,40),-1)
    for i in range(-2,3):
        for j in range(-4,5):
            if (i/2.6)**2+(j/4.6)**2<1:p=f(-2+i*3.3,-6+j*3.9);cv2.circle(im,p,1,(250,226,190),-1)
def hair(k,t,drop=-1.):
    """k 1 arms up .. 0 fallen; drop = s since the brush left her hand"""
    im=MIR.copy();dust(im,t,14);L=BD['arms'];d=L[int(round(cl(k)*(len(L)-1)))];j=.9*math.sin(t*44)*(k>.4)
    if drop<0:
        x,y=d['h'][0];brush(im,x-2+j,y-8,-.75)
    shadow(im,d['m'],12,12,.5);paste(im,d['im'],d['m'],j,0)
    if drop>=0:
        x0,y0=96,214;y=y0+30*drop+620*drop*drop;brush(im,x0-20*drop,min(y,560),-.75-7*drop)
    return im
def musc(t,sh=0.,hp=0.,both=0.):
    """dark ghost of the clothed body; the shoulder and the hip muscles light up on both sides"""
    im=KC.u8(BGM.copy());a,m=BD['mus']['body'];g=(a@np.array([.3,.59,.11])/255);k=m;b=u8(np.stack([20+50*g,60+110*g,90+130*g],-1));im[k]=b[k];e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(130,226,236);y=int((t*70)%560)-20
    q=k&(np.abs(Y-y)<2);im[q]=u8(im[q]+50);mu,mm,s=BD['mus']['mus']
    for z,w in((s,sh),(~s,hp)):
        q=mm&z
        if w>0:
            p=.5+.5*math.sin(t*7);gl=(cv2.dilate(q.astype(np.uint8),np.ones((9,9)))>0)&~q&k&(DZ<w*(.35+.35*p));im[gl]=(255,170,70);r=q&(DZ<w);im[r]=u8(mu*(1.0+.22*p*w)+np.array([26,8,0])*p)[r]
    return im
BGM=bgd('060a1c 0a1430 102246 18345e',4,(150,230,240))
# ------------------------------------------------- her hand
def hand(t,key='B',dy=0,dx=0):
    im=CLOTH.copy();light(im,t,.35,(255,230,180),0,H);q=HN[key];y=dy+1.0*math.sin(t*2);a,m=q['im'],q['m'];shadow(im,m,dx+14,y+14);paste(im,a,m,dx,y)
    if y<0:z=int(round(y));im[z:]=im[z-1:z]
    return im
def _cloth():
    n=noise(H,W,34,8);v=.46+.14*n+.07*np.sin(X*1.57)*np.sin(Y*1.57)+.12*(1-X/W)+.06*np.sin((X+Y)*.03);im=ramp(np.clip(v,0,.99),hx('3a4a3a 5e7258 8a9c78 b4c09c d8dcc0 f2f0de'),.9);k=(np.abs((X+Y*.1)%74-37)<5);im[k]=ramp(np.clip(v,0,.99),hx('6a2a1c a04a30 cc7a50 e8ac80 f8d8b4'),.9)[k];return im
CLOTH=_cloth();
def _bumps(q):
    im=q['im'].astype(int);k=q['m']&(im[...,2]>im[...,1]+34)&(im[...,0]>im[...,1]+12)&(Y<430);n,l,st,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)));o=[(ce[i][0],ce[i][1],max(st[i][2],st[i][3])/2) for i in range(1,n) if st[i][4]>150];return sorted(o,key=lambda z:-z[1])
BUMP=_bumps(HN['C'])
# ------------------------------------------------- throat, lungs, scan
def chest(t,bite=None,lung=0.,al=1.):
    im=BGM.copy();B,m=FC['X']['bust'];L,lm=FC['X']['lung'];g=FC['X']['g'];gr=B@np.array([.3,.59,.11])/255;b=u8(np.stack([18+56*gr,50+100*gr,84+130*gr],-1));im[m]=b[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(130,226,236);br=1+.02*math.sin(t*2.4)
    pth=np.array([tuple(z) for z in bez([g['mouth'],(g['back'][0]+2,g['back'][1]-20),(g['back'][0]+8,g['back'][1]+8),(g["th"][0]+9,g["th"][1])],30)]+[(g['low'][0]+8,g['low'][1]),(g['end'][0]+6,g['end'][1])],np.int32)
    for w,c in((17,(24,8,24)),(13,(150,66,84)),(7,(206,112,118)),(3,(90,24,44))):cv2.polylines(im,[pth],False,c,w)
    l2=u8(L*(np.array([.42,.46,.60])*(1-lung)+np.array([1.12,1.04,1.])*lung*(1+.10*math.sin(t*6))));k=lm&(DZ<(.62+.38*lung));im[k]=l2[k]
    if bite is not None:
        q=cl(bite/.62);i=q*22;a=int(i);p=pth[a]*(1-(i-a))+pth[min(a+1,29)]*(i-a);st=bite>.62
        if st:p=p+np.array([1.6*math.sin(t*37),1.4*math.cos(t*31)])
        x,y=int(p[0]),int(p[1]);cv2.circle(im,(x,y),9,(40,18,10),-1);cv2.circle(im,(x,y),7,(232,176,96),-1);cv2.circle(im,(x-2,y-2),2,(255,238,190),-1)
        if st:
            for j in range(6):an=j*1.047+t*2;r=17+3*math.sin(t*18);cv2.line(im,(int(x+r*math.cos(an)),int(y+r*math.sin(an))),(int(x+(r+7)*math.cos(an)),int(y+(r+7)*math.sin(an))),(255,96,84),2)
    return im
BEL=asset('belly')
def scan(t,q,found):
    im=BGM.copy();put(im,BEL['im'],BEL['m'],150,250,1.02);im=u8(im*np.array([.55,.52,.72]));mx,my=196,286;p=keys(q,[(0,(70,120,1)),(.35,(214,170,1)),(.62,(96,250,1)),(.95,(mx,my,1))]);x,y=p[0],p[1];r=44;d=np.hypot(X-x,Y-y);k=d<r;src=BGM.copy();put(src,BEL['im'],BEL['m'],150,250,1.02)
    if found>0:
        n=noise(H,W,6,3);rr=(15+2.4*n)*ss(found,0,.4);dd=np.hypot(X-mx,Y-my);z=dd<rr;sh=.62-.4*((X-mx)+(Y-my))/30+.12*n;src[dd<rr+2]=(26,8,30);src[z]=ramp(np.clip(sh,0,.99),hx('2a1238 4a2458 70407a 9a6a9c c8a0c0'),.8)[z]
    im[k]=src[k];th=np.radians(48);P0=(int(x+r*math.cos(th)),int(y+r*math.sin(th)));P1=(int(x+(r+76)*math.cos(th)),int(y+(r+76)*math.sin(th)))
    for w,c in((17,(20,12,26)),(12,(120,58,30)),(4,(214,140,84))):cv2.line(im,P0,P1,c,w)
    for w,c in((9,(20,12,26)),(5,(226,180,84)),(1,(255,244,196))):cv2.circle(im,(int(x),int(y)),r+2,c,w)
    if found>.4:R=int(24+2*math.sin(t*9));cv2.circle(im,(mx,my),R,(255,96,84),2)
    return im,(x,y)
# ------------------------------------------------- medicines, blood tube
def _table():n=noise(H,W,30,6);v=np.where(Y<330,.50+.12*n+.14*(1-X/W)-.1*Y/H,.55+.12*np.sin(X*.02+Y*.22+2.4*n)-.001*(Y-330));im=ramp(np.clip(v,0,.99),hx('14343c 205460 347a84 5aa0a4 92c6c2 cfe8de'),.9);k=Y>=330;im[k]=ramp(np.clip(v,0,.99),hx('3a1c14 643220 925030 bc7848 dca672 f2d2a4'),.9)[k];im[328:331]=(40,20,16);im[331:333]=(250,214,164);return im
TAB=_table()
def meds(t,a,b):
    im=TAB.copy();light(im,t,.34,(255,240,200),0,330)
    for key,q,x,l1,col in(('bot1',a,18,'STEROID',(150,70,10)),('bot2',b,136,'2ND',(10,100,112))):
        if q<=0:continue
        o,m=HN[key][:2];y=150-240*(1-ss(q,0,.22))+(-10*math.sin(cl((q-.22)/.16)*3.14) if .22<q<.38 else 0);shadow(im,m,x+16,y+12,.6);paste(im,o,m,x,y);txt(im,(int(x+75),int(y+118)),l1,VT(32),col,'mm') if y>-60 else None
        if q>.40:
            for i in range(2 if key=='bot1' else 1):
                p=cl((q-.40-i*.12)/.25);xx=x+58+i*36+(8 if key=='bot2' else 0);yy=lp(330,362,p)-22*math.sin(p*3.14);w_=(255,250,240) if key=='bot1' else (250,214,110)
                if p>0:cv2.ellipse(im,(int(xx)+3,int(yy)+4),(13,7),0,0,360,(60,28,20),-1);cv2.ellipse(im,(int(xx),int(yy)+2),(13,7),0,0,360,tuple(int(c*.68) for c in w_),-1);cv2.ellipse(im,(int(xx),int(yy)-1),(13,7),0,0,360,w_,-1);cv2.line(im,(int(xx)-7,int(yy)-1),(int(xx)+7,int(yy)-1),tuple(int(c*.74) for c in w_),1)
    return im
def tube(t,q):
    """her blood in a tube, gold beads floating in it"""
    im=TAB.copy();im=u8(im*.72);x0,x1,y0,y1=112,190,84,404;f=lp(y1-40,170,ss(q,.05,.75));u=(X-(x0+x1)/2)/((x1-x0)/2);bot=y1-39+39*np.sqrt(np.clip(1-u*u,0,1));k=(np.abs(u)<1)&(Y>y0)&(Y<bot);z=(np.abs((X-12-(x0+x1)/2)/39)<1)&(Y>y0+10)&(Y<bot+10)&(DZ<.6);im[z]=u8(im[z]*.45)
    g=.72-.28*u+.2*np.exp(-((u+.55)/.12)**2)-.25*np.abs(u)**6;im[k]=ramp(np.clip(g,0,.99),hx('5a7488 88a4b2 b4ccd2 dceae8 fafcf8'),.8)[k];b=k&(Y>f+1.5*np.sin(X*.2+t*6))&(np.abs(u)<.90);im[b]=ramp(np.clip(.44-.30*u+.35*np.exp(-((u+.55)/.12)**2),0,.99),hx('3c0410 6c0a18 a01824 cc3034 ee6a58 ffc0a8'),.8)[b];im[k&(np.abs(u)>.955)]=(24,20,36);im[(np.abs(Y-bot)<1.5)&(np.abs(u)<1)]=(24,20,36)
    cv2.rectangle(im,(x0-7,y0-46),(x1+7,y0+6),(24,14,30),-1);c=(Y>y0-43)&(Y<y0+3)&(X>x0-4)&(X<x1+4);im[c]=ramp(np.clip(.6-.35*u+.10*np.sin(X*.9),0,.99),hx('5a2c06 94540c cc8a20 f0b840 fce28a'),.8)[c]
    for j in range(40):
        z=RR[40+j];xx=x0+11+z[0]*(x1-x0-22);yy=y1-24-((z[1]+t*.05*(1+z[2]))%1)*(y1-24-f-8)
        if yy>f+7 and j<40*ss(q,.2,.9):bead(im,xx+2*math.sin(t*3+j),yy,4 if j%3 else 5)
    return im
def gauge(v,t,t0,q,y=24,x=12):
    """C.K. in the blood: the score"""
    u=ss(t,t0,t0+.18);yy=int(lp(-60,y,u));w,h=246,44
    if yy<2:return
    q=cl(q);col=(92,226,170) if q<.34 else (255,196,70) if q<.6 else (255,96,84);v[yy+3:yy+h+4,x+3:x+w+4]=(6,5,12);v[yy-2:yy+h+2,x-2:x+w+2]=(236,214,170);v[yy:yy+h,x:x+w]=(26,18,40);cv2.circle(v,(x+16,yy+22),8,(70,30,6),-1);cv2.circle(v,(x+16,yy+22),7,(248,188,44),-1);v[yy+18:yy+20,x+12:x+15]=(255,250,206);txt(v,(x+30,yy+22),'C.K.',VT(32),(248,232,200),'lm')
    x0,x1=x+88,x+w-10;v[yy+11:yy+33,x0-2:x1+2]=(84,70,104);v[yy+13:yy+31,x0:x1]=(14,10,24);n=18
    for i in range(n):
        if (i+.5)/n<q:c=np.array((92,226,170) if i<6 else (255,196,70) if i<11 else (255,96,84));a=x0+1+i*8;v[yy+14:yy+30,a:a+6]=c;v[yy+14:yy+17,a:a+6]=u8(c*.5+128)
def plate(v,q,s,y=196):
    if q<=0:return
    k=1+.5*max(0,1-q/.12);w=int(240*min(1,q/.1));cx=VW//2;h=int(26*k);v[y-h+5:y+h+5,max(0,cx-w//2+5):cx+w//2+5]=u8(v[y-h+5:y+h+5,max(0,cx-w//2+5):cx+w//2+5]*.35);v[y-h-3:y+h+3,cx-w//2-3:cx+w//2+3]=(250,240,214);v[y-h:y+h,cx-w//2:cx+w//2]=(92,34,104);v[y-h:y-h+3,cx-w//2:cx+w//2]=(176,104,186)
    if q>.1:txt(v,(cx,y),s,VT(32),(255,248,232),'mm')
def tabs(v,t,ts,y=76):
    """three checks, ticked open one by one"""
    for i,(a,s) in enumerate(zip(ts,('SWALLOW','LUNGS','CANCER'))):
        on=t>=a;now=on and (i==2 or t<ts[i+1]);x=(6,106,180)[i];w=(97,71,84)[i];c=(196,52,66) if now else (60,48,80);v[y:y+26,x:x+w]=(236,214,170);v[y+2:y+24,x+2:x+w-2]=c if on else (30,22,44);txt(v,(x+w//2,y+13),s,VT(32) if 0 else VT(32),(255,250,236) if on else (120,108,136),'mm')
