"""the torn artery (live), the wet paper, the jar"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/pinkwater']
from kit import *
import kit
X,Y=X_,Y_;HERE='/home/claude/px/vid/pinkwater/';RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def ball(r,pal,line=(20,3,10)):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
CX,HW,GY,TK=84,54,262,46
cxf=lambda y:CX+4*np.sin(np.asarray(y)/61.)+2*np.sin(np.asarray(y)/23.+1)
gapf=lambda d:27+.20*d+3.2*np.sin(d*.55)+1.6*np.sin(d*1.7+1)
LR,LP=hx('16030a 300610 4e0c18 6c1420 8a1e28 a02c30').astype(float),hx('8a4a5e a8647a c68498 dea4b2 eec2ca fadee2').astype(float)
JR,JP=hx('3a0610 640c18 921622 bc2a30 dc4e48 f4907c').astype(float),hx('9a5268 be7488 dc98a8 f0b8c2 fad4da fff4f6').astype(float)
mixp=lambda a,b,k:(a*k+b*(1-k)).clip(0,255).astype(np.uint8)
NL=9
def wall(d,s,seed=1):
    n=noise(H,W,2,seed);n3=noise(H,W,7,seed+1);INT=hx('7a2030 b03c46 d8685e f09a80 fcc8ac ffeedc');MU=hx('32060e 5c0e1a 8a1a24 b43030 d6503e f08060 ffb894');AD=hx('3a2050 583474 7a5098 9c74b6 c0a0d2 e4d0ee')
    im=np.zeros((H,W,3),np.uint8);p=(s/27)%1;c=.5+.22*np.cos((p-.5)*2*np.pi)+.03*n-.055*(d-2);im[:]=ramp(np.clip(c+.2,0,.99),INT,.6)
    nu=(np.abs(p-.5)<.20)&(np.abs(d-6-1.2*np.cos((p-.5)*6))<2.1);im[nu]=(96,40,104);im[nu&(d<5.6)]=(168,96,170);im[(p<.06)&(d>1.5)]=(110,20,36);im[d<1.7]=(255,232,214)
    k=(d>10)&(d<=12.4);im[k]=(58,10,28);im[k&((s+4*np.sin(s*.5))%9<5)]=(252,204,150)
    k=(d>12.4)&(d<=34);v=.46+.24*np.sin(d*1.18+1.8*np.sin(s*.055)+n3)+.07*n-.012*(d-12);im[k]=ramp(np.clip(v,0,.99),MU,.7)[k];nn=k&(np.sin(s*.16+d*.9)>.90)&(np.sin(d*1.18+1.8*np.sin(s*.055)+n3)>.2);im[nn]=(86,24,70)
    k=d>34;v=.5+.28*np.sin(d*.8+2.6*np.sin(s*.04+1)+1.5*n3)+.05*n;im[k]=ramp(np.clip(v,0,.99),AD,.7)[k];im[np.abs(d-34)<.8]=(36,8,20);im[np.abs(d-46)<.9]=(20,6,20);return im
def _bg():
    c=cxf(Y);D=np.abs(X-c)-HW;R=X>c;g=gapf(np.clip(D,0,60))
    im=cells(H,W,34,25,hx('0c0a26 1a1444 2c2266 443488 5e4ca6 8472c4'),(8,5,22),12,nuc=(4,3,[(30,16,60),(120,70,150),(176,120,196)],.5))[0].astype(np.uint8);k=(D>0)&(D<=TK);w=wall(np.clip(D,0,99),Y+3*np.sin(Y/9),3);im[k]=w[k]
    tear=R&(D>-1)&(np.abs(Y-GY)<g)&(D<=TK+2);lum=(D<=0)|tear
    rim=R&(D>-1)&(D<=TK+2)&(np.abs(Y-GY)>=g)&(np.abs(Y-GY)<g+5);v=.8-.12*(np.abs(Y-GY)-g)+.06*noise(H,W,2,8);im[rim]=ramp(np.clip(v,0,.99),hx('7a2030 b03c46 d8685e f09a80 fcc8ac ffeedc'),.7)[rim]
    u=X-(CX+HW);yj=GY+.0030*np.clip(u-20,0,None)**2;hj=np.where(u<TK,99,30+.20*(u-TK)+3*np.sin(X*.13)+2*np.sin(X*.31));jet=(u>TK-2)&(np.abs(Y-yj)<hj);sh=(u>TK-2)&(np.abs(Y-yj-6)<hj+9)&~jet;im[sh]=(im[sh]*.45).astype(np.uint8)
    e=(dil(lum|jet)&~(lum|jet));im[e]=(24,4,14);return im,lum,jet,yj,hj,tear,D
if os.path.exists(HERE+'a/ves.pkl'):BG,LUM,JET,YJ,HJ,TEAR,DD=pickle.load(open(HERE+'a/ves.pkl','rb'))
else:pickle.dump(_bg(),open(HERE+'a/ves.pkl','wb'));BG,LUM,JET,YJ,HJ,TEAR,DD=pickle.load(open(HERE+'a/ves.pkl','rb'))
_nv=.07*noise(H,W,3,9);_lv=np.clip(.72-.55*np.abs((X-cxf(Y))/HW)**2+_nv+.10*np.cos((X-60)/30.),0,.99);_lv[TEAR]=np.clip(.62+_nv,0,.99)[TEAR]
_dry=ramp(np.clip(.25+.12*noise(H,W,9,21)+.05*noise(H,W,2,5),0,.99),hx('08061a 130e30 201848 32265e 483a7a'),.8).astype(np.uint8)
LV=[]
for i in range(NL):
    q=i/(NL-1);im=BG.copy();a=ramp(_lv,mixp(LR,LP,1-q),.9);im[LUM]=a[LUM];_j=JET&(X>CX+HW+6);im[_j]=_dry[_j];im[JET&~_j]=a[JET&~_j];LV.append(im)
_big=noise(H,W*2,5,31)*.5+noise(H,W*2,14,32)*.6
JET=JET|(TEAR&(X>CX+HW-8))|((X>CX+HW+TK-6)&(X<CX+HW+TK+10)&(np.abs(Y-GY)<30));JX=X[JET].astype(int);JY=Y[JET].astype(int);_rel=np.abs((JY-YJ[JET])/HJ[JET]);_tk=X[JET]<CX+HW+TK;_rel[_tk]=(np.abs(JY-GY)/34.)[_tk]*.75
_u=X[JET]-(CX+HW+TK);_bj=RIM[JET]
_r=np.random.default_rng(3);VC=[(_r.uniform(-1,1),_r.uniform(0,H+60),int(_r.integers(8)),_r.uniform(.8,1.25),_r.uniform(0,6.3)) for _ in range(150)]
FIB=[ball(r,'5a3a08 a8741a e8b43c ffe08a fff8d8 ffffff',(50,26,4)) for r in(2.6,3.4)];PLT=[ball(r,'5a4a70 8a7aa4 b8aacc dcd2e8 f8f4fc',(40,26,60)) for r in(4.,5.2)]
WD=[ball(r,'123a68 2468a4 48a0d8 8cd0f4 d4f0ff ffffff',(8,20,44)) for r in(2.4,3.4,4.6)]
def _clots():
    """a net grown in steps: caught cells, platelets, then threads"""
    r=np.random.default_rng(11);S=150;O=[];C=(S//2,S//2);P=[]
    for _ in range(9000):
        if len(P)>=92:break
        x,y=r.uniform(-34,34),r.uniform(-42,42)
        if (x/35)**2+(y/43)**2<(.86+.16*math.sin(3*math.atan2(y,x)+1)+.10*math.sin(7*math.atan2(y,x)))**2 and all((x-a)**2+(y-b)**2>34 for a,b,_ in P):P.append((x,y,r.random()))
    P.sort(key=lambda p:abs(p[1])*-1+p[2]*22);th=[]
    for i in range(80):
        a=r.uniform(0,6.28);b=a+r.uniform(1.6,4.4);k0,k1=r.uniform(.45,1.06,2);p0,p1=(39*k0*math.cos(a),47*k0*math.sin(a)),(39*k1*math.cos(b),47*k1*math.sin(b));m=((p0[0]+p1[0])/2+r.uniform(-14,14),(p0[1]+p1[1])/2+r.uniform(-14,14));th.append(bez([p0,m,p1],12))
    for lv in(.18,.34,.5,.62,.8,1.):
        im=np.zeros((S,S,3),np.uint8);im[:]=(1,2,3)
        for w,c in((2,(96,40,26)),(1,(206,150,96))):
            for q in th[40:40+int(26*lv)]:cv2.polylines(im,[np.round(q+C).astype(np.int32)],False,c,w)
        for j,(x,y,k) in enumerate(P[:int(92*min(1,lv*1.5))]):
            if k<.22:M.spr(im,PLT[j%2],C[0]+x,C[1]+y)
            else:M.spr(im,RB[0][int(k*8)],C[0]+x,C[1]+y)
        for qi,q in enumerate(th[:int(26*lv)]):
            q=np.round(q+C).astype(np.int32)
            for w,c in((3 if lv>.7 and qi<7 else 2,(120,56,30)),(2,(236,196,120)) if lv>.7 and qi<7 else (1,(230,190,116)),(1,(255,240,200))):cv2.polylines(im,[q],False,c,w)
        O.append((im,(im!=(1,2,3)).any(-1)))
    return O
CLT=_clots()
def clot(im,lv,x=0.,y=0.,rot=0.,sc=1.,al=None):
    i=int(np.clip(round(lv*5),0,5));a,m=CLT[i];put(im,a*0+np.array([18,3,8],np.uint8),dil(m),162+x,GY+y,sc,rot,al);put(im,a,m,162+x,GY+y,sc,rot,al)
def ves(t,q=0.,q2=None,front=None,leak=1.,net=None,tr=None,acid=0.,cold=0.,rush=0.,fib=0.):
    """q dilution 0 red .. 1 pink; q2+front: watery blood above the front line; leak: 0 sealed .. 1 pouring; net=(lv,x,y,rot,sc)"""
    i=int(round(cl(q)*(NL-1)));im=LV[i].copy();tr=t*150 if tr is None else tr;fr=None
    if front is not None:
        fr=front+7*np.sin(X*.11+t*9)+5*np.sin(X*.23-t*13);k=LUM&(Y<fr);j=LV[int(round(cl(q2)*(NL-1)))];im[k]=j[k];e=LUM&(np.abs(Y-fr)<2);im[e]=(226,244,255)
    dens=lambda y:(q2 if (front is not None and y<front) else q)
    if leak>.02:
        qq=(q2 if front is not None and front>GY else q);w=1.*leak**.5;v=.80-.42*(_rel/w)**2+.42*_big[JY,(JX-int(t*190))%(W*2)]+.05*np.sin(_u*.2-t*20);k=(_bj<(JX-(CX+HW-10))/20.)&(_rel<w*(1+.05*np.sin(_u*.12-t*15)));p=mixp(JR,JP,1-qq);c=ramp1(v,p,_bj);im[JY[k],JX[k]]=c[k]
    # red cells: along the vessel, and out through the tear
    n=150
    for j,(u,y0,k,s,ph) in enumerate(VC):
        out=j%3==0
        if out:
            if leak<.05:continue
            z=((y0/(H+60))+tr*s/620)%1
            if j/n>lp(.97,.20,q2 if (front is not None and front>z*200) else q):continue
            if z<.42:a=z/.42;yy=lp(-20,GY-10+u*14,a);x=cxf(yy)+lp(u*40,38,a**3)
            else:a=(z-.42)/.58;x=cxf(GY)+38+a*200;yy=GY-10+u*14+.0030*max(0,x-CX-HW-20)**2+u*a*24*leak
            if z>.42 and leak<.5 and j%2:continue
        else:
            yy=(y0+tr*s*(1-.35*u*u))%(H+60)-30;x=float(cxf(yy))+u*(HW-11)+2*math.sin(t*1.3+ph)
            if j/n>lp(.99,.24,dens(yy)):continue
        M.spr(im,RB[0][int(k+t*2.2+ph)%8],x,yy)
    # clotting threads (short gold rods) thin out with the blood
    for j,(u,y0,k,s,ph) in enumerate(VC[:26]):
        yy=(y0*1.3+tr*s*.8)%(H+60)-30
        if (j+.5)/26>fib*(1-.92*dens(yy)):continue
        x=float(cxf(yy))-u*(HW-12);a=ph+t*1.5;d=(7*math.cos(a),7*math.sin(a));p=np.array([(x-d[0],yy-d[1]),(x+d[1]*.3,yy-d[0]*.3),(x+d[0],yy+d[1])],np.int32)
        for w,c in((4,(60,34,8)),(2,(244,196,84)),(1,(255,246,200))):cv2.polylines(im,[p],False,c,w)
    if rush>0:                                            # clear water shooting past
        for j in range(int(46*rush)):
            u,y0,k,s,ph=VC[j+60];yy=(y0+tr*2.1*s)%(H+60)-30
            if front is not None and yy>front+10:continue
            x=float(cxf(yy))+u*(HW-6);M.spr(im,WD[j%3],x,yy);
            if j%2:cv2.line(im,(int(x),int(yy)-22),(int(x),int(yy)-6),(206,238,255),1)
    if net is not None:clot(im,*net)
    if acid>0:
        m=(LUM|JET)&(RIM<.92);im[m]=np.clip(im[m]*(1-.30*acid)+np.array([190,150,16])*.30*acid,0,255).astype(np.uint8)
        for j in range(int(22*acid)):
            u,y0,k,s,ph=VC[j+100];yy=(y0-t*36*s)%(H+20)-10;x=float(cxf(yy))+u*(HW-8);cv2.circle(im,(int(x),int(yy)),2+j%3,(60,70,0),-1);cv2.circle(im,(int(x),int(yy)),1+j%3,(214,236,70),-1);im[int(yy)%H,int(x)-1]=(255,255,220)
    if cold>0:
        k=~(LUM|JET);g=(im@np.array([.3,.59,.11]))[...,None];b=np.clip(g*np.array([.62,.86,1.15])+np.array([8,24,54]),0,255);im[k]=(im*(1-.72*cold)+b*.72*cold)[k].astype(np.uint8);k=(FRO<cold*.40)&(RIM<.8);im[k]=(214,240,255)
    return im
def ramp1(v,p,b):n=len(p);return p[np.clip(np.floor(np.clip(v,0,.999)*n+(b-.5)*.9),0,n-1).astype(int)]
_f1=np.abs(np.sin(X*.09+2.4*noise(H,W,16,41))+np.sin(Y*.08+2.2*noise(H,W,14,42)));FRO=np.where(DD>0,.25+.55*np.clip(_f1,0,2)/1.2+.012*np.minimum(DD,40)*0,9.);FRO[(X>CX+HW+TK+30)]+=.0;FRO=np.where((DD>0)&(DD<4),.05,FRO)
# ---------------- wet paper
def paper(t,wet,hole):
    """ruled notebook sheet stretched flat; a wet patch spreads, sags, then a drop goes through"""
    cx,cy=150,236;d=np.hypot((X-cx),(Y-cy)*.86);R=30+116*wet;w=np.clip(1-d/np.maximum(R*(1+.10*NP1),1),0,1);sag=26*wet*np.exp(-(d/74)**2);Yp=Y-sag*1.1;v=.80+.05*NP2+.035*NP3-.05*(X/W)
    sl=np.gradient(sag,axis=0)*.9+np.gradient(sag,axis=1)*.5;v=v-sl*.55-.20*np.clip(w*5,0,1)-.10*np.exp(-((d-R)/4)**2)*(wet>.05);wr=np.sin(np.arctan2(Y-cy,X-cx)*17+NP1*3)*np.exp(-((d-62)/34)**2)*wet;v+=.07*wr;im=ramp(np.clip(v,0,.99),hx('3c4258 5c647c 8088a0 a6aec2 c8ced8 e2e4e2 f6f2e4 fffcf2'),.8).astype(np.uint8)
    ln=np.abs((Yp-14)%30-15)<.9+1.6*(w>.05)*(.5+.5*NP3);im[ln]=np.where((w>.05)[ln][:,None],(116,150,206),(96,132,206));k=np.abs(X-46-sag*.1)<1.2;im[k]=(224,96,110)
    im[(w>.12)&(np.sin(X*.7+NP3*4)*np.sin(Y*.5+NP2*5)>.86)]=(250,252,255)
    if hole>0:
        r=52*hole*(1+.22*np.sin(np.arctan2(Y-cy-24,X-cx)*7+1)+.16*NP2);dh=np.hypot(X-cx,(Y-cy-24)*.9)-r;k=dh<0;im[k]=ramp(np.clip(.3+.1*NP1-.003*Y,0,.99),hx('0a0820 141036 221a50 382c6c'),.8)[k];e=(dh>=0)&(dh<4);im[e]=ramp(np.clip(.9-.1*dh+.1*NP3,0,.99),hx('8088a0 c8ced8 f6f2e4 ffffff'),.7)[e];im[(dh>=4)&(dh<5.2)]=(92,100,124)
        for j in range(7):a=j*.9+.4;x,y=cx+math.cos(a)*r.mean()*.8,cy+24+math.sin(a)*18+60*hole*hole*(1+j%3);cv2.ellipse(im,(int(x),int(y)),(4+j%3,7),j*40,0,360,(92,100,124),-1);cv2.ellipse(im,(int(x),int(y)),(3+j%3,5),j*40,0,360,(246,242,232),-1)
    return im
NP1,NP2,NP3=noise(H,W,22,51),noise(H,W,3,52),noise(H,W,1,53)
def bigdrop(im,x,y,r,pal='123a68 2468a4 48a0d8 8cd0f4 d4f0ff ffffff'):
    k=((X-x)**2+(Y-y)**2<r*r)|((np.abs(X-x)<(Y-y+2.2*r)*.55)&(Y<y)&(Y>y-2.2*r));o=dil(k,5);im[o]=(8,20,44);v=.62-.25*((X-x)+(Y-y)*.9)/r;im[k]=ramp(np.clip(v,0,.99),hx(pal),.7)[k];cv2.circle(im,(int(x-r*.35),int(y-r*.2)),max(1,int(r*.2)),(255,255,255),-1)
# ---------------- the jar: what he has left
JX0,JX1,JY0,JY1=66,234,196,420
_jm=np.zeros((H,W),np.uint8);cv2.rectangle(_jm,(JX0+16,JY0),(JX1-16,JY1),1,-1);cv2.rectangle(_jm,(JX0,JY0),(JX1,JY1-16),1,-1)
for _x in(JX0+16,JX1-16):cv2.circle(_jm,(_x,JY1-16),16,1,-1)
_jm=_jm>0
JBG=bgd('0c0a22 16143a 242258 383680 5454a4',7,(150,250,110)).astype(np.uint8);JBG[424:]=ramp(np.clip(.55-.004*(Y-424)+.10*np.sin(X*.05+1.2*noise(H,W,20,3))+.05*noise(H,W,2,4),0,.99),hx('1e0810 4e1a24 863a3c ba6a5c e2aa94'),.8)[424:];JBG[422:425]=(240,204,186)
def jar(t,q,pour=1.):
    """blood in a glass jar, salt water pouring in, the mix running out of a tap"""
    im=JBG.copy();o=dil(_jm,9);im[np.roll(np.roll(o,8,0),8,1)&~o]//=2;im[o]=(8,10,26);im[dil(_jm,7)]=(150,190,220);lv=JY0+34+2.2*np.sin(X*.10+t*6)+1.5*np.sin(X*.21-t*8);k=_jm&(Y>lv);im[_jm]=np.clip(JBG[_jm]*.8+np.array([30,40,54]),0,255).astype(np.uint8)
    mx=np.clip(q*1.5-(Y-JY0-34)/190.*.5+.10*np.sin(X*.05+t*2)+.10*_big[:, :W],0,1);v=np.clip(.70+.30*_big[:,:W]-.0012*(Y-JY0)-.25*np.abs((X-150)/84.)**4,0,.99);i=np.clip((mx*5+RIM*.9-.4),0,5).astype(int);PA=np.stack([mixp(JR,JP,1-z/5) for z in range(6)]);c=PA[i,np.clip(np.floor(v*6+(RIM-.5)*.9),0,5).astype(int)];im[k]=c[k];im[_jm&(np.abs(Y-lv)<1.5)]=(255,214,214)
    for j in range(int(lp(60,14,cl(q)))):u,y0,s_,s,ph=VC[j];x=150+u*72+5*math.sin(t*1.2+ph);y=JY0+52+(y0*.31+7*math.sin(t*1.6+ph))%156;M.spr(im,RB[0][int(s_+t*1.5+ph)%8],x,y)
    if pour>0:
        w=10+1.5*math.sin(t*17);k=(np.abs(X-150-1.5*np.sin(Y*.09-t*16))<w)&(Y<JY0+36)&(Y>60);im[dil(k)]=(8,24,52);im[k]=ramp(np.clip(.6+.3*np.sin(Y*.16-t*24+X*.3)-.03*(X-150),0,.99),hx('2468a4 48a0d8 8cd0f4 d4f0ff ffffff'),.8)[k]
        for j in range(12):u=(t*2.4+j/12)%1;s=1 if j%2 else -1;cv2.circle(im,(int(150+s*(10+36*u)),int(JY0+34-34*math.sin(u*3.1))),2,(206,238,255),-1)
    for x,w,c in((JX0+10,5,(236,246,255)),(JX0+19,2,(200,224,240)),(JX1-12,3,(170,200,226))):k=(np.abs(X-x)<w/2)&(Y>JY0+12)&(Y<JY1-26);im[k]=(im[k]*.45+np.array(c)*.55).astype(np.uint8)
    cv2.rectangle(im,(JX0-7,JY0-8),(JX1+7,JY0+2),(8,10,26),-1);cv2.rectangle(im,(JX0-5,JY0-6),(JX1+5,JY0),(196,220,238),-1);im[JY0-6:JY0-4,JX0-5:JX1+5]=(255,255,255)
    if pour>0:k=(np.abs(X-150-1.5*np.sin(Y*.09-t*16))<10)&(Y<JY0+3)&(Y>JY0-9);im[k]=(140,208,244)
    return im
if __name__=='__main__':
    import time;T=time.time();o=[ves(1.,0,leak=1),ves(1.,0,leak=.25,net=(.5,0,0,0,1.)),ves(1.2,0,.9,330,leak=.5,net=(.5,20,4,10,1.1),rush=1.),ves(1.4,1.,leak=1.,fib=1),ves(1.,.7,leak=.8,acid=1.,cold=1.),ves(1.,.0,leak=0,net=(1.,0,0,0,1.),fib=1)];print((time.time()-T)/6)
    o+=[paper(1,.6,0),paper(1,1,.8),jar(1,.0),jar(1,.9)];cv2.imwrite(HERE+'t/v.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)],0)[...,::-1])
