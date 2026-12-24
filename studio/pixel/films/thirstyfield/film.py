"""Diabetic retinopathy: a desert farm fed by thin pipes, inside an eye that reads perfectly."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/thirstyfield')
from kit import *
import kit
import scene as SC,macro as MA,props as PR
from eng import *
from scene import ground,gz,pline,MX,MY,DX,DY,EX,EY
sys.path.append('/home/claude/px/vid/glaucoma');import eyef as EF
import secx
SKE,SC0,SC1=pickle.load(open(AD+'eye.pkl','rb'));SEC=pickle.load(open(AD+'sec.pkl','rb'));BALL=pickle.load(open(AD+'ball.pkl','rb'))
C,DUR=cues('thirstyfield',dict(face=('on the',0,.02),eye=('so how',0,-.08),same=('that same',0,-.05),farm=('picture a',0,-.08),fed=('fed by',0,-.08),ret=('thats his',0,-.08),pipes=('the pipes',0,-.08),small=('his smallest',0,-.05),years=('years of',0,-.10),weak=('weaken them',0,-.05),bulge=('they bulge',0,-.08),leak=('they leak',0,-.08),close=('some close',0,-.08),out=('so out',0,-.08),dry=('a field',0,-.05),no=('he doesnt',0,-.08),reads=('he reads',0,-.08),green=('and the center',0,-.05),call=('the dry',0,-.08),calls=('calls for',0,-.05),new=('so new',0,-.08),flim=('but theyre',0,-.05),burst=('they burst',0,-.06),jelly=('into the',0,-.08),scar=('they scar',0,-.08),pull=('and that',0,-.06),orr=('or the',0,.12),swell=('and it',0,-.06),blur=('now the',0,-.08),late=('years late',0,-.06),fine=('so i',0,-.10),isnt=('isnt a',0,-.05),drops=('put drops',0,-.10),look=('and look',0,-.06),back=('back of',0,.02),every=('every year',0,-.08),t2=('in type',0,-.08),t1=('in type',1,-.08),five=('within five',0,-.05),found=('found early',0,-.08),treat=('it can',0,-.05),again=('he read the',0,-.08),now=('now look',0,-.08),where=('where he',0,-.05)),tail=1.0)
c=C;AMB=(230,160,30);TL=(20,150,138);RN=np.random.default_rng(11).random((160,5));CUT=['face','eye','farm','pipes','years','leak','close','out','no','reads','call','jelly','orr','swell','blur','fine','drops','look','back','every','found','again','now']
rnd=lambda x,n:int(round(cl(x)*n))
# ------------------------------------------------ score: what he sees against what the eye has left
def gauge(v,t,t0,see,ret,t1=99):
    if t<t0 or t>t1:return
    y=int(lp(-60,24,ss(t,t0,t0+.18)));x,w,h=12,246,50
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(18,14,24);v[y-1:y+h+1,x-1:x+w+1]=(168,150,170);v[y:y+h,x:x+w]=(20,14,34)
    for j,(s,q,al) in enumerate((('WHAT HE SEES',see,(80,236,160)),('RETINA HEALTH',ret,(255,170,64)))):
        yy=y+5+j*22;txt(v,(x+7,yy+5),s,SK,(232,222,214));n=14;f=int(round(n*cl(q)));col=al if q>.45 else (255,78,84)
        for i in range(n):a=x+88+i*11;v[yy+1:yy+17,a:a+9]=col if i<f else (52,42,66);v[yy+1:yy+3,a:a+9]=(255,250,240) if i<f else (72,60,86)
def eyev(t,rp,cam,blink=0.,dx=0.):
    im=EF.front(SKE,[SC0]*9,rp+.5*math.sin(t*3),0,0,blink,0,dx,0,1.);return view(im,*cam)
def ptr(cam,x,y,z=None):
    z=gz(x,y)+4 if z is None else z;a=cam.p([x,y,z]);return int(cl(a[0],8,VW-8)),int(cl(a[1],8,VH-120))
# ------------------------------------------------ fragile new pipes at the border of the thirsty field
NVX,NVY=486,560
def _nv():
    r=np.random.default_rng(21);O=[]
    for j in range(36):
        x,y=NVX+r.normal(0,44),NVY+r.normal(0,30);z=gz(x,y);a=r.uniform(0,6.28);P=[(x,y,z-2)];up=r.uniform(3.2,6.4);tw=r.uniform(-.7,.7)
        for i in range(17):a+=tw+r.normal(0,.35);x+=5.2*math.cos(a);y+=5.2*math.sin(a);z+=up*(1-i/15);P.append((x,y,z))
        O.append((np.array(P),r.uniform(0,.45),r.uniform(.55,1.15)))
    return O
NV=_nv()
def sprouts(v,cam,t,g,wilt=0.,burst=0.):
    I=sorted(range(len(NV)),key=lambda i:-cam.p(NV[i][0][0])[2])
    for i in I:
        P,d,w=NV[i];k=cl((g-d)/.55)
        if k<=0:continue
        n=max(2,int(k*(len(P)-1))+1);Q=P[:n].copy();u=np.linspace(0,n/len(P),n)[:,None];Q+=u*np.array([3.2*math.sin(t*5+i),2.4*math.cos(t*4.3+i*2),0]);Q[:,2]=np.maximum(Q[:,2]-wilt*(Q[:,2]-P[0][2])*.95,P[0][2]-1)
        co=((40,6,14),(224,52,44),(255,150,112)) if wilt<.6 else ((40,30,34),(140,112,108),(190,164,150))
        pline(v,cam,Q,w,[(3,co[0]),(0,co[1])]);x,y,z=cam.p(Q[-1])
        if z>4 and 3<x<VW-3 and 3<y<VH-3:rr=max(1,int(1.7*cam.F/z*1.1));cv2.circle(v,(int(x),int(y)),rr+1,co[0],-1);cv2.circle(v,(int(x),int(y)),rr,co[2],-1)
def puff(v,x,y,r,al,seed,pal=hx('3a0410 6e0a18 a41622 d23230 f0604a')):
    """dithered ball of cloud"""
    r=int(r);x,y=int(x),int(y);x0,x1,y0,y1=max(0,x-r),min(VW,x+r),max(0,y-r),min(VH,y+r)
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1];d=np.hypot(X-x,Y-y)/r+.16*np.sin(X/(r*.22)+seed)+.14*np.sin(Y/(r*.19)+seed*2);m=(BV[y0:y1,x0:x1]<al*np.clip(1.25-d*1.25,0,1));z=np.clip(.55-.35*((X-x)+(Y-y)*1.2)/r*.7-.2*d,0,.99);q=v[y0:y1,x0:x1];q[m]=pal[(z*len(pal)).astype(int)][m]
def spray(v,cam,t,b):
    """the new pipes give way: drops first, then a red cloud climbing into the jelly"""
    if b<=0:return
    z0=gz(NVX,NVY)+30
    for i in range(16):
        a,e,f,g,h=RN[i];q=cl(b*1.1-.10*a)
        if q>0:x,y,z=cam.p([NVX+(e-.5)*(40+190*q),NVY+(f-.5)*(30+130*q),z0+(30+150*g)*q**.7]);(z>4) and puff(v,x,y,(14+36*q*(0.5+h))*cam.F/z*1.1,.95,i+t*.8)
    for i in range(70):
        a,e,f,g,h=RN[i+16];q=b*(1.2+.8*h)-a*.5
        if 0<q<1.1:
            x,y,z=cam.p([NVX+(e-.5)*230*q,NVY+(f-.5)*190*q,z0+(150+90*g)*q-170*q*q])
            if z>4 and 3<x<VW-3 and 3<y<VH-3:rr=max(1,int(3.6*cam.F/z));cv2.circle(v,(int(x),int(y)),rr+1,(40,4,12),-1);cv2.circle(v,(int(x),int(y)),rr,(222,40,44),-1);v[int(y)-rr//2,int(x)-rr//2]=(255,190,170)
def seccloud(im,m,t,k,x0,y0):
    """blood hanging in the clear jelly, sinking slowly"""
    d=np.full((H,W),9.)
    for i in range(16):
        a,e,f,g,h=RN[i+90];q=cl(k*1.25-.25*a);x=x0+(e-.62)*150*q+4*math.sin(t+i);y=y0+(f*.9-.12)*190*q+8;r=10+34*q*(.4+h);d=np.minimum(d,np.hypot(X_-x,(Y_-y)*.92)/r)
    d+=.12*np.sin(X_/7+t*1.4+np.sin(Y_/11)*2)+.10*np.sin(Y_/6-t);a=np.clip(1.15-d,0,1)*min(1,k*3);TB=np.tile(B8+.5,(66,38))[:H,:W];q=m&(TB<a*.95);im[q]=ramp(np.clip(.62-.30*d+.10*np.sin(X_/9+Y_/13+t),0,.99),hx('3a0410 6e0a18 a41622 d23230 f0604a'),.8)[q]
def fpanel(t,cam,sick,dry,fl=0.):
    """fundus photograph: round field on black, notch at the side"""
    v=ground(t,cam,dry=dry,fun=1.,flow=0.,sick=sick,haze=0);Y,X=np.mgrid[0:VH,0:VW];d=np.hypot(X-135,Y-232);m=(d>129)&~((np.abs(Y-140)<9)&(X>222)&(d<136));v[m]=(6,4,8);r=(d>126)&(d<=129);v[r]=(v[r]*.5).astype(np.uint8);return v
LAS=[(EX+a,EY+b) for a,b in [(-70,40),(-20,70),(36,74),(84,52),(-94,-14),(-40,14),(14,22),(66,4),(110,-6),(-66,-60),(-10,-36),(44,-46),(92,-60),(10,-90),(120,64),(62,112),(-46,112)]]
def spots(v,cam,n):
    for x,y in LAS[:n]:
        a=np.linspace(0,6.28,14);z=gz(x,y,SC.Hfu)+1;P=np.stack([x+11*np.cos(a),y+11*np.sin(a),z+0*a],1);q=cam.p(P)
        if (q[2]>4).all():
            Q=np.stack(q[:2],1);k=np.round(Q).astype(np.int32);cv2.fillPoly(v,[k],(70,34,24));k=np.round((Q-Q.mean(0))*.74+Q.mean(0)).astype(np.int32);cv2.fillPoly(v,[k],(244,232,200));k=np.round((Q-Q.mean(0))*.4+Q.mean(0)-[.6,.6]).astype(np.int32);cv2.fillPoly(v,[k],(255,255,248))
def board(v,t):
    """two calendars as two roads: when the yearly look begins"""
    for j,(k,nm,t0) in enumerate((('t2','TYPE 2',c['t2']),('t1','TYPE 1',c['t1']))):
        q=ss(t,t0-.05,t0+.13)
        if q<=0:continue
        y=int(lp(-150,44+j*156,q)) if j==0 else int(lp(VH+20,44+j*156,q));x0,x1=14,256;h=142
        if y+h<4 or y>VH-4:continue
        s=np.s_[max(0,y):max(0,min(VH,y+h)),x0:x1];v[max(0,y+4):max(0,min(VH,y+h+4)),x0+4:x1+4]=(8,6,12);v[max(0,y-2):max(0,min(VH,y+h+2)),x0-2:x1+2]=(18,14,24);v[s]=CREAM[s]
        if y<2 or y+h>VH-2:continue
        v[y:y+34,x0:x1]=(24,132,130) if j==0 else (120,62,150);v[y:y+3,x0:x1]=(150,230,220) if j==0 else (214,160,236);txt(v,(x0+10,y+19),nm,VT(32),(255,255,244),'lm')
        n=8;X=[x0+22+i*28 for i in range(n)];yy=y+88;b=t-t0;first=0 if j==0 else 5
        cv2.line(v,(x0+8,yy),(x1-8,yy),(150,136,120),5);cv2.line(v,(x0+8,yy-1),(x1-8,yy-1),(196,182,160),1)
        for i,x in enumerate(X):v[yy-6:yy+7,x-1:x+1]=(90,78,80)
        fx=X[0];cv2.line(v,(fx-9,yy),(fx-9,yy-40),(40,30,40),3);cv2.fillPoly(v,[np.array([(fx-8,yy-41),(fx+18,yy-34),(fx-8,yy-26)])],(226,52,60));txt(v,(fx+22,yy-40),'DIAGNOSIS',SK,(90,60,70))
        if j==1:
            u=ss(t,t0+.12,c['five']+.35);xe=int(lp(X[0],X[5],u));k=np.zeros((VH,VW),bool);k[yy-3:yy+3,X[0]:xe]=True;v[k]=(236,160,50)
            if t>c['five']+.1:txt(v,(X[5],yy+34),'5 YEARS',VT(32),(120,62,150),'mm')
        else:txt(v,(X[0]-12,yy+34),'FROM THE START' if t>c['t2']+.42 else '',VT(32),(24,120,118),'lm')
        for i in range(first,n):
            z=cl((b-(.38 if j==0 else c['five']-t0+.28)-(i-first)*(.09))/.14)
            if z>0:eyeicon=PR.eyeicon;eyeicon(v,X[i],yy,8 if i>first else 11,(20,150,138) if j==0 else (140,70,176),z)
# ------------------------------------------------ film
def frame(t):
    if t<c['face']:                                   # 1 he reads down to the smallest line
        k=ss(t,.10,1.18);cx,cy,z=450,lp(660,1050,k),math.exp(lp(math.log(.285),math.log(.74),k));v,p=PR.chart(cx,cy,z)
        for i,(s,h,yc) in enumerate(PR.ROWS):
            q=(t-.06-i*.15)/.12
            if q>0:
                x1=PR.ROWB[i][2];a,b=p(min(x1+46,742),yc) if i<6 else p(566,1158);PR.tick(v,int(a),int(b),max(4,int((26 if i<6 else 34)*z)),cl(q))
            if 0<q<1.6 and i<7:x0,y0,x1,y1=PR.ROWB[i];a,b=p(x0-12,y1+9);e,_=p(x1+12,0);v[int(cl(b,0,VH-3)):int(cl(b,0,VH-3))+2,int(cl(a,0,VW)):int(cl(e,0,VW))]=(226,60,70)
        if k<.75:PR.back(v,t,y=int(196+260*k),x=int(-6*k),sc=1+.35*k)
        LB(v,t,.04,c['eye']-.05,'HE READS THE','SMALLEST LINE',None,TL)
    elif t<c['eye']:                                  # 2 pleased with himself
        a=c['face'];im=PR.him(t,smile=.75,gaze=(-2.2,.3),brow=.4,dy=26);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['eye'],(150,232,1.34))]));PR.tick(v,226,60,17,cl((t-a-.05)/.14));LB(v,t,.04,c['eye']-.05,'HE READS THE','SMALLEST LINE',None,TL)
    elif t<c['farm']:                                 # 3 through the pupil, down to the dry patch
        a=c['eye'];b=c['same'];z=math.exp(lp(math.log(1.12),math.log(2.0),ss(t,a,a+.75)))*(1+7*ss(t,a+.62,b+.25)**2);rp=lp(18,25,ss(t,a,b));k=t-a
        cam=ck(t,[(a,(620,640,20,900,-34,50)),(b,(560,590,20,760,-34,46)),(c['farm'],(EX+20,EY+20,20,330,-40,42))]);g=ground(t,cam,dry=.72);R=rp*z
        if R<290:
            v,p=eyev(t,rp,(148,lp(248,240,ss(t,a,a+.6)),max(1.1,z)));q=p(148,240);Y,X=np.mgrid[0:VH,0:VW];d=np.hypot(X-q[0],Y-q[1]);m=(d<R-2)&(BV<ss(t,a+.25,a+.8)*1.1);v[m]=g[m];e=(d>=R-3)&(d<R);v[e]=(10,6,12)
        else:v=g
        if t<b:LB(v,t,a+.02,b+.02,'HOW IS DIABETES','RUINING THAT EYE?',None,RED)
        else:LB(v,t,b+.06,c['farm']-.04,'LOOK AT','THE EDGE',ptr(cam,EX,EY) if R>=290 else None,RED)
    elif t<c['pipes']:                                # 4 the farm ... is his retina
        a=c['farm'];f=c['fed'];r=c['ret'];cam=ck(t,[(a,(860,470,36,360,-32,11)),(f,(840,590,30,330,-24,20)),(r,(790,760,10,430,-12,36)),(c['pipes'],(760,770,0,760,-6,54))])
        w=None if t<r+.08 else 20+1500*ss(t,r+.08,r+.80)**1.4;v=ground(t,cam,fun=0. if w is None else (.0 if w<900 else 1.),wipe=w,flow=1.)
        LB(v,t,a+.04,f-.04,'PICTURE A FARM','IN THE DESERT',None,AMB);LB(v,t,f,r-.04,'FED BY THIN','WATER PIPES',ptr(cam,DX,DY),BLU);LB(v,t,r+.02,c['pipes']-.03,"THAT'S HIS",'RETINA',None,RED)
    elif t<c['years']:                                # 5 pipes are capillaries
        a=c['pipes'];s=c['small'];cam=ck(t,[(a,(470,520,10,600,-16,60)),(c['years'],(450,470,16,330,-10,58))]);v=MA.scene(t,cam);LB(v,t,a+.03,s-.03,'THE PIPES ARE','BLOOD VESSELS',None,RED);LB(v,t,s,c['years']-.04,'HIS SMALLEST','BLOOD VESSELS',(lambda q:(int(q[0]),int(q[1])))(cam.p([*MA.at(3,.45),30])),RED)
    elif t<c['leak']:                                 # 6 sugar, weak walls, then they bulge
        a=c['years'];b=c['bulge'];cam=ck(t,[(a,(400,232,20,330,-20,58)),(b,(436,222,22,270,-8,58)),(c['leak'],(436,212,30,226,4,60))]);w=ss(t,a+.3,b);u=ss(t,b,b+.5);v=MA.scene(t,cam,bul=u,weak=w)
        for i in range(26):
            f=RN[i];q=(f[0]+t*.22*(1 if 1 else 0))%1;po=MA.at(2 if i%4 else 3,.02+.96*q);x,y,z=cam.p([po[0]+(f[1]-.5)*34,po[1]+(f[2]-.5)*40-6,34+34*f[3]+5*math.sin(t*3+i)])
            if z>60:MA.cube(v,x,y,(4.4+3.4*f[4])*cam.F/z,t*1.6+i,.6+i*.9+t)
        LB(v,t,a+.04,c['weak']-.03,'YEARS OF','HIGH SUGAR',None,AMB);LB(v,t,c['weak'],b-.03,'THE WALLS','GROW WEAK',(lambda q:(int(q[0]),int(q[1])))(cam.p([*MA.at(2,.52),26])),RED);LB(v,t,b,c['leak']-.03,'THEY BULGE','',(lambda q:(int(q[0]),int(q[1])))(cam.p([*MA.at(2,.42)-[0,18],40])),RED)
    elif t<c['close']:                                # 7 leak
        a=c['leak'];cam=ck(t,[(a,(440,500,16,280,10,60)),(c['close'],(436,520,10,340,4,62))]);k=ss(t,a-.05,c['close']+.1);v=MA.scene(t,cam,bul=1.,leak=.12+.72*k,weak=.8);p0=MA.at(3,.40)
        for i in range(22):
            f=RN[i+30];q=(t*1.5+f[0])%1;x,y,z=cam.p([p0[0]+(f[1]-.5)*150*q,p0[1]-14+(f[2]*1.1-.1)*130*q,48+70*q-98*q*q])
            if z>10:rr=max(2,int((3+3*f[3])*cam.F/z));cv2.circle(v,(int(x),int(y)),rr+1,(70,44,6),-1);cv2.circle(v,(int(x),int(y)),rr,(246,204,72),-1);cv2.circle(v,(int(x-rr*.3),int(y-rr*.3)),max(1,rr//3),(255,252,220),-1)
        LB(v,t,a+.02,c['close']-.03,'THEY LEAK','',None,AMB)
    elif t<c['out']:                                  # 8 close
        a=c['close'];cam=ck(t,[(a,(440,726,14,290,-14,58)),(c['out'],(470,740,10,360,-10,60))]);v=MA.scene(t,cam,bul=1.,shut=ss(t,a,a+.6),leak=.84,weak=.6);LB(v,t,a+.02,c['out']-.03,'SOME CLOSE','',(lambda q:(int(q[0]),int(q[1])))(cam.p([*MA.at(4,.40),14])),RED)
    elif t<c['no']:                                   # 9 out at the edge a field goes dry
        a=c['out'];d=c['dry'];cam=ck(t,[(a,(640,640,20,560,-30,38)),(d,(480,540,24,430,-34,38)),(c['no'],(430,500,24,400,-44,42))]);k=ss(t,d-.25,c['no']-.15);v=ground(t,cam,dry=.05+.80*k);gauge(v,t,a+.12,1.,lp(.92,.62,k));LB(v,t,a+.03,d-.03,'OUT AT','THE EDGE',ptr(cam,EX+10,EY+10),AMB);LB(v,t,d,c['no']-.03,'A FIELD','GOES DRY',ptr(cam,EX+10,EY+10),RED)
        for i in range(24):                           # dust lifting off the dead ground
            f=RN[i+60];q=(t*.8+f[0])%1
            if k>.25:x,y,z=cam.p([EX+(f[1]-.5)*230+50*q,EY+(f[2]-.5)*230,gz(EX,EY)+6+70*q*f[3]]);(z>5) and puff(v,x,y,9+16*q,.42*(1-q)*k,i,hx('6e4e50 8e6a62 ab877a c6a594 dec4b2'))
    elif t<c['reads']:                                # 10 he does not notice
        a=c['no'];im=PR.him(t,smile=.35,gaze=(-1.5+1.2*math.sin(t*2.5),0),brow=.2,dy=26);v,p=view(im,*keys(t,[(a,(150,240,1.30)),(c['reads'],(150,250,1.16))]));gauge(v,t,a-.3,1.,.62);LB(v,t,a+.03,c['reads']-.03,"HE DOESN'T",'NOTICE',None,AMB)
    elif t<c['call']:                                 # 11 the centre is still green
        a=c['reads'];g=c['green'];cam=ck(t,[(a,(MX,MY,0,300,0,80)),(g,(MX,MY,0,430,-4,78)),(c['call'],(MX-60,MY-70,0,1010,-8,72))]);v=ground(t,cam,dry=.85);x,y,_=cam.p([MX,MY,8]);rr=54*cam.F/_;q=(t*.9)%1
        if t<g:                                       # letters fall on the centre only
            kx=ss(t,a+.02,a+.3)
            for i,ch in enumerate('DHNRVC'):
                s=int(24*kx)+2;gl=PR.glyph(ch,s);X0=int(x-3*34+i*34+5);Y0=int(y-s/2+2*math.sin(t*4+i));m=np.zeros((VH,VW),bool);m[Y0:Y0+s,X0:X0+s]=gl;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;v[o]=(6,24,16);v[m]=(255,255,230)
        for R,al in((rr*(1.04+.25*q),1-q),(rr*1.04,1)):
            Y,X=np.mgrid[0:VH,0:VW];d=np.abs(np.hypot(X-x,Y-y)-R);m=(d<1.6)&(BV<al);v[m]=(255,250,190)
        gauge(v,t,a-.3,1.,.60);LB(v,t,a+.04,g-.03,'HE READS WITH','THE CENTRE',None,TL);LB(v,t,g,c['call']-.03,'THE CENTRE IS','STILL GREEN',(int(x),int(y+rr*.6)),TL)
    elif t<c['jelly']:                                # 12 call for help, new pipes, they burst
        a=c['call'];n=c['new'];f=c['flim'];b=c['burst'];cam=ck(t,[(a,(440,500,24,470,-38,46)),(n,(NVX-10,NVY-20,34,340,-30,34)),(f,(NVX,NVY,42,210,-20,24)),(b,(NVX,NVY,46,190,-6,22)),(c['jelly'],(NVX,NVY,74,300,6,18))]);sh=shake(t-b,5)
        if t>b:cam=Cam(*[lp(p,q,ss(t,b,c['jelly'])) for p,q in zip((NVX,NVY,46,190,-6,22),(NVX,NVY,74,300,6,18))],dx=sh[0]*.5,dy=sh[1]*.5)
        v,ix,ds=ground(t,cam,dry=.85,ret=True)
        if t<n+.5:                                    # rings of a distress call spread over the ground
            D=SC.DR[np.maximum(ix,0)];al=1-ss(t,n,n+.5)
            for j in range(3):q=((t-a)*.85+j/3)%1;m=(np.abs(D-(.1+1.5*q))<.035)&(ix>=0)&(BV<(1-q)*1.2*al)&(ss(t,a,a+.2)>.2);v[m]=(255,226,130)
        G=ss(t,n-.05,f+.55);sprouts(v,cam,t,G*1.05);spray(v,cam,t,(t-b)/1.25)
        gauge(v,t,a-.3,1.,lp(.60,.42,ss(t,b,c['jelly'])))
        LB(v,t,a+.04,c['calls']-.02,'THE DRY FIELD','',ptr(cam,EX,EY),RED) if t<c['calls'] else None;LB(v,t,c['calls'],n-.03,'CALLS','FOR HELP',None,AMB);LB(v,t,n,f-.03,'NEW PIPES','GROW',ptr(cam,NVX,NVY,gz(NVX,NVY)+36),RED);LB(v,t,f,b-.03,"BUT THEY'RE",'FLIMSY',None,RED);LB(v,t,b,c['jelly']-.03,'THEY BURST','AND BLEED',None,RED)
    elif t<c['orr']:                                  # 13 the same thing in the real eye: blood in the jelly, then scar
        a=c['jelly'];s=c['scar'];pu=c['pull'];x0,y0=300+.80*300*0,0
        vs,cx,cy=secx.VIEWS['top'];x0,y0=cx+.78*vs*math.cos(math.radians(-60)),cy+.78*vs*math.sin(math.radians(-60))
        if t<s:im,m=[q.copy() for q in SEC['nv',8]];seccloud(im,m,t,ss(t,a-.25,s+.2),x0,y0);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(s,(150,262,1.22))]));LB(v,t,a+.02,s-.03,'INTO THE','CLEAR JELLY',p(120,330),BLU)
        else:
            i=rnd(lp(.0,.32,ss(t,s,pu)) if t<pu else lp(.32,1.,ss(t,pu,c['orr']-.25)),12);im,m=[q.copy() for q in SEC['scar',i]];seccloud(im,m,t,.62,x0-10,y0+135);sh=shake(t-pu-.3,3);v,p=view(im,*keys(t,[(s,(150+sh[0],230+sh[1],1.16)),(c['orr'],(140+sh[0],236+sh[1],1.36))]));LB(v,t,s+.02,pu-.03,'THEY SCAR','',p(107,204),RED);LB(v,t,pu,c['orr']-.03,'AND PULL THE','RETINA OFF',p(150,lp(196,236,ss(t,pu,c['orr']-.3))),RED)
        gauge(v,t,a-.3,1.,lp(.42,.26,ss(t,pu,c['orr'])))
    elif t<c['swell']:                                # 14 or the leak reaches the centre
        a=c['orr'];e=c['swell'];cam=ck(t,[(a,(MX+10,MY+50,0,470,-12,48)),(e,(MX,MY+10,0,330,-6,52))]);v=ground(t,cam,dry=.85,flood=lp(.18,.88,ss(t,a-.1,e+.05)));gauge(v,t,a-.3,lp(1,.86,ss(t,a+.6,e)),.40);LB(v,t,a+.03,e-.03,'OR THE LEAK HITS','THE CENTRE',ptr(cam,MX,MY),AMB)
    elif t<c['blur']:                                 # 15 the centre swells (section through the macula)
        a=c['swell'];e=c['blur'];im=SEC['sw',rnd(ss(t,a,e-.1),10)][0];v,p=view(im,*keys(t,[(a,(150,270,1.12)),(e,(140,276,1.5))]));gauge(v,t,a-.3,lp(.86,.55,ss(t,a,e)),.36);LB(v,t,a+.02,e-.03,'IT SWELLS','',p(116,284),RED)
    elif t<c['fine']:                                 # 16 letters blur, years late
        a=c['blur'];l=c['late'];v,p=PR.blurchart(450,lp(1010,960,ss(t,a,c['fine'])),lp(.74,.60,ss(t,a,c['fine'])),lp(.0,1.,ss(t,a+.12,l+.2)),t);gauge(v,t,a-.3,lp(.55,.22,ss(t,a,l)),.34);LB(v,t,a+.02,l-.03,'NOW THE','LETTERS BLUR',None,RED);LB(v,t,l,c['fine']-.03,'YEARS LATE','',None,RED)
    elif t<c['drops']:                                # 17 "I see fine"
        a=c['fine'];im=PR.him(t,smile=.5,gaze=(0,0),brow=.35,dy=10,mouth=.35*max(0,math.sin((t-a)*13)) if t<c['isnt']-.1 else 0.);v,p=view(im,*keys(t,[(a,(150,220,1.16)),(c['drops'],(150,226,1.26))]));x=card(v,t-a-.05,'"I SEE','FINE"',286);cross(v,t-c['isnt']-.02,*x);LB(v,t,c['isnt'],c['drops']-.03,"ISN'T A TEST",'',None,RED)
    elif t<c['look']:                                 # 18 drops, pupil opens
        a=c['drops'];hit=a+.36;rp=lp(17,37,ss(t,hit,c['look']));v,p=eyev(t,rp,keys(t,[(a,(148,226,1.10)),(c['look'],(148,232,1.26))]));x,y=p(148,240);by=int(lp(-10,128,ss(t,a-.05,a+.2)));q=(t-a-.18)/.18
        PR.bottle(v,int(x),by,cl(1-abs(t-a-.2)/.12))
        if 0<q<1:yy=int(lp(by+4,y-10,q*q));cv2.circle(v,(int(x),yy),7,(20,50,80),-1);cv2.circle(v,(int(x),yy),6,(120,206,240),-1);cv2.circle(v,(int(x)-2,yy-2),2,(255,255,255),-1)
        r=t-hit
        if 0<r<.5:
            for j in(0,.12):
                if r>j:cv2.ellipse(v,(int(x),int(y-6)),(int(12+150*(r-j)),int(6+80*(r-j))),0,0,360,(214,246,255),2)
        LB(v,t,a+.02,c['look']-.03,'PUT DROPS IN','',None,TL)
    elif t<c['back']:                                 # 19 real eyeball, cut open: light goes to the back
        a=c['look'];q=ss(t,a+.02,c['back']-.05);im=BGB.copy();d=BALL[1];sc=.98;m=put(im,d['im'],d['m'],156,236,sc);x0,y0=-20,240;x1,y1=lp(-20,248,q),lp(240,231,q)
        P=np.array([(-20,222),(56,226),(x1,y1-10-4*q),(x1,y1+8+4*q),(56,250),(-20,256)] if x1>56 else [(-20,222),(x1,224),(x1,252),(-20,256)],float);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.round(P).astype(np.int32)],1);k=(k>0)&(np.tile(B8+.5,(66,38))[:H,:W]<.62);im[k]=np.clip(im[k]*.45+np.array([150,146,104]),0,255);v,p=view(im,*keys(t,[(a,(140,240,1.12)),(c['back'],(176,238,1.45))]));LB(v,t,a+.02,c['every']-.03,'LOOK AT THE','BACK OF THE EYE',None,TL)
    elif t<c['every']:                                # 20 the photograph of the back of the eye
        a=c['back'];cam=ck(t,[(a,(MX-20,MY-40,0,960,0,89)),(c['every'],(MX-36,MY-60,0,900,0,89))]);v=fpanel(t,cam,.8,.85);k=1-ss(t,a,a+.42);v=np.clip(v+(np.array([255,236,206])-v)*k*.55*(np.hypot(*(np.mgrid[0:VH,0:VW]-np.array([232,135])[:,None,None]))<129)[...,None],0,255).astype(np.uint8);x,y,_=cam.p([EX+40,EY+60,30]);r=ss(t,a+.2,a+.42)
        if r>0:cv2.ellipse(v,(int(cl(x,40,230)),int(y)),(44,40),0,-90,-90+int(360*r),(60,14,20),6);cv2.ellipse(v,(int(cl(x,40,230)),int(y)),(44,40),0,-90,-90+int(360*r),(120,255,214),3)
        LB(v,t,c['look']+.02,c['every']-.03,'LOOK AT THE','BACK OF THE EYE',None,TL)
    elif t<c['t2']-.05:                               # 21 every year
        a=c['every'];v=(ground(t,ck(t,[(a,(MX,MY,0,900,0,80)),(c['t2'],(MX,MY,0,840,6,78))]),dry=.7,fun=1.,sick=.8,flow=.6)*.42).astype(np.uint8);n=(t-a)/.24;j=int(n);PR.page(v,135,int(lp(-110,210,ss(t,a-.05,a+.14))),190,176,'EVERY YEAR','',cl((n-j-.35)/.65) if j<3 else 0.);y=230;PR.eyeicon(v,135,int(lp(-90,y,ss(t,a-.05,a+.14))),30,[(20,150,138),(60,130,230),(140,70,176),(20,150,138)][min(j,3)],cl(((n-j)/.22)));LB(v,t,a+.05,c['t2']-.08,'EVERY YEAR','',None,TL)
    elif t<c['found']:                                # 22 type 2, type 1
        a=c['t2'];v=(ground(t,ck(t,[(a-.05,(MX,MY,0,840,6,78)),(c['found'],(MX,MY,0,760,16,74))]),dry=.7,fun=1.,sick=.8,flow=.6)*.42).astype(np.uint8);board(v,t);LB(v,t,a+.05,c['t1']-.04,'TYPE 2: FROM','THE START',None,TL);LB(v,t,c['t1']+.05,c['found']-.03,'TYPE 1: WITHIN','5 YEARS',None,(140,70,176))
    elif t<c['again']:                                # 23 found early, treated: laser seals the thirsty edge
        a=c['found'];cam=ck(t,[(a,(480,540,10,560,-34,46)),(c['again'],(440,500,16,430,-30,40))]);n=int(cl((t-a-.12)/1.05)*len(LAS));v=ground(t,cam,dry=.70,fun=1.,sick=.35*(1-ss(t,a,c['again'])),flow=.8);spots(v,cam,n);sprouts(v,cam,t,1.05,wilt=ss(t,a+.25,c['again']-.3))
        if 0<n<len(LAS):
            x,y=LAS[n];p1=cam.p([x,y,gz(x,y,SC.Hfu)]);q=(int(p1[0]),int(p1[1]));s=(236,-10)
            for w_,co in((9,(10,90,60)),(5,(60,226,140)),(2,(226,255,236))):cv2.line(v,s,q,co,w_)
            for r,co in((11,(60,226,140)),(6,(240,255,244))):cv2.circle(v,q,r,co,2 if r>9 else -1)
        LB(v,t,a+.02,c['treat']-.03,'FOUND EARLY','',None,TL);LB(v,t,c['treat'],c['again']-.03,'IT CAN','BE TREATED',None,TL)
    elif t<c['now']:                                  # 24 the smallest line again
        a=c['again'];k=ss(t,a,c['now']);v,p=PR.chart(450,lp(1000,1050,k),lp(.62,.76,k));h=p(566,1158);PR.tick(v,int(h[0]),int(h[1]),24,cl((t-a-.35)/.14));x0,y0,x1,y1=PR.ROWB[6];q=ss(t,a+.05,a+.6);A,B=p(x0-12,y1+9),p(lp(x0-12,x1+12,q),0);v[int(A[1]):int(A[1])+2,int(max(0,A[0])):int(max(0,B[0]))]=(226,60,70);LB(v,t,a+.03,c['now']-.03,'HE READ THE','SMALLEST LINE',None,TL)
    else:                                             # 25 now look where he can't -> back to the first frame
        a=c['now'];e=DUR-.40;cam=ck(t,[(a,(MX,MY,0,420,-10,62)),(a+.35,(MX-30,MY-30,0,470,-16,56)),(e,(EX+20,EY+20,20,320,-40,42)),(DUR,(EX+20,EY+20,20,300,-40,42))]);v=ground(t,cam,dry=.80);x,y=ptr(cam,EX+10,EY+10);r=ss(t,c['where']+.1,c['where']+.45)
        if r>0:
            for w_,co in((7,(60,14,20)),(3,(255,232,120))):cv2.ellipse(v,(x,min(y,250)),(78,58),0,-90,-90+int(360*r),co,w_)
        LB(v,t,a+.03,c['where']-.03,'NOW LOOK','',None,RED);LB(v,t,c['where'],e-.02,"WHERE HE CAN'T",'',None,RED)
        if t>e:
            w=(t-e)/.40
            if w>.4:v=frame(0.)
            v=mosaic(v,max(0,1-abs(w-.4)/.4))
    return cuts(v,t,C,CUT)
BGB=bgd('04121a 0a222c 123642 1e4c5a',6,(60,120,110))
if __name__=='__main__':main('thirstyfield',frame,DUR,sys.argv)
