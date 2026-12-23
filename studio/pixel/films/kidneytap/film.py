import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
HERE='/home/claude/px/vid/kidneytap/'
C,DUR=cues('kidneytap',dict(by=('by thursday',0,-.10),lie=('lie flat',0,.0),what=('what did it',0,-.10),noth=('nothing',0,-.12),went=('it went for',0,-.06),weak=('his heart is',0,-.10),but=('but hes been',0,-.10),bec=('because his',0,-.12),let=('letting salt',0,-.10),wat=('water follows',0,-.08),hold=('to hold that',0,-.10),small=('small messengers',0,-.10),pro=('prostaglandins',0,-.10),sore=('but his sore',0,-.10),tab=('the tablet cant',0,-.10),sw=('it switches',0,-.04),kq=('the knee goes',0,-.10),shut=('and the tap',0,-.10),stay=('so salt',0,-.10),ws=('water stays',0,-.10),ank=('his ankles',0,-.08),back=('blood backs',0,-.28),seep=('and water seeps',0,-.12),only=('only a',0,-.12),b1=('diclofenac',0,-.06),b2=('ibuprofen',0,-.06),b3=('naproxen',0,-.06),b4=('celacoxib',0,-.06),hf=('in heart failure',0,-.06),each=('each one',0,-.04),swap=('so swapping',0,-.10),para=('is the safer',0,-.60),wei=('and weigh',0,-.10),sca=('the scales',0,-.10),cant=('cant breathe',0,-.10),hosp=('thats hospital',0,-.12),great=('his knee feels',0,-.10),ask=('ask what',0,-.10)),tail=.75)
c=C;pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
WIDE,MK=pk('wide');
_b=(slice(252,270),slice(98,114));_m=~WIDE[4]['him'][_b]
for _k in('im','Y'):WIDE[4][_k][_b][_m]=WIDE[0][_k][_b][_m]
CU=pk('cu');FI=pk('filt');AIR=pk('air');P_=pk('props');FULL=pk('b_full');TOR=pk('b_torso');CHE=pk('b_chest');KID=pk('b_kidney');KNE=pk('b_knee');FT=pk('feet_top');FL=pk('feet_low')
X,Y=X_,Y_;TILE=np.tile(B8+.5,(100,60));BB=TILE-.5;N0=noise(H,W,9,42);N1=noise(H,W,1.3,43)
WA=hx('04222e 083e50 0e6276 188c9c 38b6bc 7cdcd8 c4f6f0 f4fffc');SLT=(214,232,248)
def dclip(a):return np.clip(a,0,255).astype(np.uint8)
def halo(im,x,y,r,col,k):
    x0,x1,y0,y1=max(0,int(x-r)),min(im.shape[1],int(x+r)+1),max(0,int(y-r)),min(im.shape[0],int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=(d<1)&(TILE[y0:y1,x0:x1]<k*(1-d**1.4));s=im[y0:y1,x0:x1];s[q]=dclip(s[q]*.45+np.array(col)*.62)
def P(im,k,x,y,sc=1.,rot=0,i=0,al=None,tint=None):
    a=P_[k];a,m=a[int(i)%len(a)] if isinstance(a,list) else a;h,w=m.shape;r=int(max(h,w)*sc*.75)+3
    xx,yy=int(round(x)),int(round(y));x0,y0,x1,y1=xx-r,yy-r,xx+r+1,yy+r+1;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(im.shape[1],x1),min(im.shape[0],y1)
    if X1<=X0 or Y1<=Y0:return
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=r+.5-w/2;A[1,2]+=r+.5-h/2;s=(2*r+1,2*r+1);aa=cv2.warpAffine(a,A,s,flags=0)[Y0-y0:Y1-y0,X0-x0:X1-x0];mm=(cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0)[Y0-y0:Y1-y0,X0-x0:X1-x0]
    if al is not None and al<1:mm=mm&(TILE[Y0:Y1,X0:X1]<al)
    if tint is not None:aa=dclip(aa*(1-tint[1])+np.array(tint[0])*tint[1])
    im[Y0:Y1,X0:X1][mm]=aa[mm]
def drop_(im,x,y,r=4.,col=WA):
    x,y=int(round(x)),int(round(y));cv2.circle(im,(x,y),int(r)+1,(4,20,34),-1);cv2.circle(im,(x,y),int(r),tuple(int(v) for v in col[3]),-1);cv2.circle(im,(x,y+1),max(1,int(r)-2),tuple(int(v) for v in col[4]),-1)
    if 1<x<im.shape[1]-2 and 1<y<im.shape[0]-2:im[y-1:y+1,x-1:x+1]=(240,255,252)
def bead(im,x,y):
    x,y=int(round(x)),int(round(y));cv2.circle(im,(x,y),5,(18,14,28),-1);cv2.circle(im,(x,y),4,(112,118,136),-1);cv2.circle(im,(x-1,y-1),2,(190,196,208),-1)
    if 1<x<im.shape[1]-1 and 1<y<im.shape[0]-1:im[y-2,x-2]=(255,255,255)
def along(Q,u):
    u=cl(u)*(len(Q)-1);i=int(u);j=min(len(Q)-1,i+1);return Q[i]*(1-u+i)+Q[j]*(u-i)
# ================================================= his room, and the water in it
def sky(im,k,t,win,flash_=0.):
    y0,y1=win[1][1],win[0][1];v=.10+.55*np.clip((Y-y0)/(y1-y0),0,1)+.05*N0;a=ramp(np.clip(v,0,.99),hx('050a20 0a1434 142450 24407a 3c62a0 6a90c4'),.9);r=np.random.default_rng(4)
    for i in range(34):x,y=int(r.uniform(win[0][0],win[1][0])),int(r.uniform(y0,y1-20));a[y,x]=(255,250,226) if (i+int(t*3))%6 else (110,130,190)
    if flash_>0:q=TILE[:H,:W]<flash_;a[q]=dclip(a[q]*.5+np.array([235,40,50])*.7)
    im[k]=a[k]
def flood(im,Yw,lvl,t,Xs=None,a=.62):
    rip=.010*np.sin(X/13.+t*3.1)+.006*np.sin(X/5.+Y/40.-t*4.3);d=lvl+rip-Yw;k=d>0
    if not k.any():return
    g=(im@np.array([.3,.55,.15]))/255.;dep=np.clip(d/1.0,0,1);v=.16+.62*g+.10*(1-dep)-.10*dep;cs=np.sin(X/9.+1.6*np.sin(Y/11.+t*1.7)+t*1.1)+np.sin(Y/7.-t*1.3+1.4*np.sin(X/14.-t));v=v+.13*(np.abs(cs)<.16);w=WA[np.clip(np.floor(np.clip(v,0,.99)*8+BB[:H,:W]*.8),0,7).astype(int)]
    im[k]=dclip(im[k]*(1-a)+w[k]*a);s=k&(d<.030);im[s]=dclip(im[s]*.35+np.array([170,240,236])*.65);s=k&(d<.012);im[s]=(236,255,252)
def room(t,i,lvl=None,red=0.,dim=0.):
    o=WIDE[i];im=o['im'].copy();sky(im,o['sky'],t,MK['win'],red);lx,ly=MK['lamp'];fl=.10*(1+.4*math.sin(t*9)+.3*math.sin(t*23));q=(TILE[:H,:W]<fl*np.exp(-((X-lx)**2+(Y-ly)**2)/9000.)*4);im[q]=dclip(im[q]*1.1+np.array([24,14,2]))
    if red>0:q=TILE[:H,:W]<red*.5*np.exp(-((X-232)**2+(Y-190)**2)/16000.);im[q]=dclip(im[q]*np.array([1.2,.7,.7])+np.array([50,0,6]))
    if lvl is not None:
        flood(im,o['Y'],lvl,t);r=np.random.default_rng(3)
        for j in range(16):   # bubbles rising in the flood
            u=(t*.35+j*.37)%1;x=r.uniform(10,290);y=lp(500,300,u);yy=int(y)
            if o['Y'][min(H-1,yy),int(x)]<lvl-.08:cv2.circle(im,(int(x+3*math.sin(t*4+j)),yy),1+j%3,(190,246,240),1)
    return im
def cu(t,lvl,red=0.):
    ph=(t*1.15)%1;i=0 if ph<.2 else 1 if ph<.36 else 2 if ph<.74 else 1
    if (t%2.3)>2.18:i=3
    o=CU[i];im=o['im'].copy()
    if red>0:q=TILE[:H,:W]<red*.35;im[q]=dclip(im[q]*np.array([1.15,.75,.75])+np.array([40,0,6]))
    flood(im,o['Y'],lvl,t);return im
# ================================================= the glass
def _gbg():
    a=WIDE[0]['im'][60:320,20:200];a=cv2.GaussianBlur(cv2.resize(a,(450,650),interpolation=cv2.INTER_CUBIC)[40:560,30:330],(0,0),9);g=(a/255.*np.array([.92,.80,.78]));g=np.floor(g*13+BB[:H,:W,None]*.9)/13;im=dclip(g*255);TY=338
    wy=np.clip((Y-TY)/182,0,1);u=(X-150)/(1+.9*wy)+150;pl=np.floor((u+400)/74.);v=.52-.20*wy+.07*np.sin(u*.55+2.2*np.sin(Y*.03+pl*2))+.05*N0+.06*np.sin(pl*5.1);v=v-.22*(np.abs((u+400)/74.-np.round((u+400)/74.))<.014)+.16*np.exp(-((X-70)/90)**2-((Y-370)/50)**2)
    w=ramp(np.clip(v,0,.99),hx('14060a 2a0e10 44191a 642a22 86402c a85c3a c87e50 e2a672 f6d0a0'),.9);k=Y>=TY;im[k]=w[k];im[TY-2:TY]=(20,8,10);im[TY:TY+3]=dclip(im[TY:TY+3]*1.35+14);return im
GBG=_gbg();GX=150;GT,GB=150,372;gr=lambda y:lp(74,60,(y-GT)/(GB-GT))
def glass(t,lev,tab=None,over=0.,spl=None,fizz=0.):
    """lev = y of the water surface; over 0..1 = running over the rim"""
    im=GBG.copy();sd=((X-GX-12)/95)**2+((Y-GB-6)/20)**2<1;im[sd]=(im[sd]*.52).astype(np.uint8)
    if over>0:     # pool on the table
        a=(over**.6)*1.35;d=((X-GX)/(150*a+1))**2+((Y-GB-8-12*a)/(46*a+1))**2+.09*np.sin(np.arctan2(Y-GB-8,X-GX)*7+1)+.03*np.sin(X/7.);k=(d<1)&(Y>340);v=.42+.16*np.sin(X/19.+t*2+N0)+.10*np.sin(Y/5.-t*3+X/30.);im[k]=dclip(im[k]*.3+ramp(np.clip(v,0,.99),WA,.9)[k]*.7);e=k&(d>.90);im[e]=(214,250,246)
    R=60+14*(1-(Y-GT)/(GB-GT));u=(X-GX)/R;in_=(np.abs(u)<1)&(Y>GT-1)&(Y<GB-5+13*np.sqrt(np.clip(1-u*u,0,1)));e_=np.sqrt(np.clip(1-u*u,0,1))
    k=in_;im[k]=dclip(im[k]*.72+np.array([30,48,58]))
    ws=lev+12*e_*0+1.3*np.sin(X/8.+t*7)*(1+3*fizz);wt=k&(Y>ws-0);wv=.36+.26*e_-.10*np.clip((Y-lev)/200,0,1)+.13*np.exp(-((u+.55)/.12)**2)+.09*np.sin(X/12.+1.8*np.sin(Y/17.+t*1.6))*np.sin(Y/13.-t*1.9)+.04*N0;im[wt]=dclip(im[wt]*.18+ramp(np.clip(wv,0,.99),WA,.9)[wt]*.84)
    sr=gr(lev);d=((X-GX)/sr)**2+((Y-lev)/(sr*.19))**2;s=d<1;v=.62+.18*np.sin(np.sqrt(d+1e-6)*11-t*11)*(.35+fizz)+.10*(X-GX)/sr*-1;im[s]=dclip(im[s]*.12+ramp(np.clip(v,0,.99),WA,.9)[s]*.88);im[(d<1)&(d>.90)]=(226,252,250)
    if tab is not None:
        tx,ty,ti,ts=tab;P(im,'tab',tx,ty,ts,0,ti,tint=((40,150,165),.35) if ty>lev+4 else None)
        if fizz>0:
            r=np.random.default_rng(int(t*0)+2)
            for j in range(int(46*fizz)):q=(t*r.uniform(.8,1.6)+r.uniform())%1;y=lp(ty,lev,q);x=tx+(r.uniform(-1,1))*(10+34*q)+3*math.sin(t*8+j);cv2.circle(im,(int(x),int(y)),1+j%3,(226,250,248),1 if j%2 else -1)
    if spl is not None and 0<spl<.6:
        r=np.random.default_rng(9)
        for j in range(26):vx=r.uniform(-150,150);vy=-r.uniform(150,390);x=GX+vx*spl;y=lev+vy*spl+620*spl*spl;drop_(im,x,y,2+3*r.uniform()*(1-spl))
        for a in(.7,1.):cv2.ellipse(im,(GX,int(lev)),(int(sr*min(1,spl*3*a)),int(sr*.19*min(1,spl*3*a))),0,0,360,(240,255,252),2)
    if over>0:     # sheets running down the outside
        for j,(x0,w) in enumerate(((-.97,6),(-.52,4),(-.12,3),(.44,4),(.98,6))):
            L=cl(over*2.2-.12*j);y1=GT+(GB+6-GT)*L;xx=GX+x0*R+2*np.sin(Y/13.+j+t*5);kk=(np.abs(X-xx)<w*(.7+.3*np.sin(Y/21.-t*9+j)))&(Y>GT-2)&(Y<y1);v=.62+.12*np.sin(Y/9.-t*18+j)-.035*(X-xx);im[kk]=ramp(np.clip(v,0,.99),WA,.9)[kk]
    for y,rr,ca in((GT,gr(GT),(236,250,252)),):cv2.ellipse(im,(GX,y),(int(rr),int(rr*.19)),0,0,360,(20,40,52),4);cv2.ellipse(im,(GX,y),(int(rr),int(rr*.19)),0,0,360,ca,2)
    for s in(-1,1):p=[np.array([(GX+s*gr(y),y) for y in range(GT,GB,6)]).round().astype(np.int32)];cv2.polylines(im,p,False,(18,38,50),4);cv2.polylines(im,p,False,(190,226,232),2)
    cv2.ellipse(im,(GX,GB-4),(60,12),0,0,180,(18,38,50),5);cv2.ellipse(im,(GX,GB-4),(60,12),0,0,180,(206,236,240),2)
    q=(np.abs(u+.78)<.045)&(Y>GT+22)&(Y<GB-26);im[q]=dclip(im[q]*.4+150);q=(np.abs(u-.70)<.03)&(Y>GT+40)&(Y<GB-70);im[q]=dclip(im[q]*.5+110);return im
# ================================================= see-through body
GP=hx('050d1c 081a30 0d2a48 134062 1c5a80 2c7aa0 4ca0c0')
def bg_body(t,seed=1):
    im=BGB.copy();r=np.random.default_rng(5)
    for j in range(40):x=(r.uniform(0,300)+t*r.uniform(2,7))%300;y=(r.uniform(0,520)-t*r.uniform(3,10))%520;im[int(y),int(x)]=(60,110,140)
    return im
BGB=bgd('050812 081020 0c1a30 122a44 183a58',3,(150,230,130));BGB[::26]=dclip(BGB[::26]*1.12+4);BGB[:,::26]=dclip(BGB[:,::26]*1.12+4)
def ghost(im,s,k=1.,pal=GP):
    m=s['m'];g=(s['im']@np.array([.3,.55,.15]))/255.;e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;rim=e&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[m]=dclip(im[m]*(1-.62*k)+ramp(np.clip(g*.72,0,.99),pal,.9)[m]*.62*k);im[rim]=dclip(im[rim]*.2+np.array([110,210,230])*.8*k)
def sp(im,s,mul=1.,tint=None,al=1.):
    m=s['m'] if al>=1 else s['m']&(TILE[:H,:W]<al);a=s['im'][m]*mul
    if tint is not None:a=a*(1-tint[1])+np.array(tint[0])*tint[1]
    im[m]=dclip(a)
hb=lambda t,n=8:int(((t*1.05)%1)*n*1.5) if ((t*1.05)%1)*1.5<1 else 0
FY=lambda w:lp(434,112,w)
def body(t,w,kn=0.,ticks=None,col=(70,226,160),heartk=1.,big=1):
    """whole man, water line w 0..1 (ankles .. top of the lungs)"""
    im=bg_body(t);ghost(im,FULL['skin']);sp(im,FULL['org'],.80);sp(im,FULL['heart'],1.+.12*math.sin(t*6.6))
    m=FULL['skin']['m'];y=FY(w);s=y+2.0*np.sin(X/8.+t*4)+1.2*np.sin(X/3.7-t*6);k=m&(Y>s);g=(im@np.array([.3,.55,.15]))/255.;v=.30+.75*g+.09*np.sin(X/10.+1.5*np.sin(Y/12.+t*2))*np.sin(Y/9.-t*2.2)+.05*N0;im[k]=dclip(im[k]*.25+ramp(np.clip(v,0,.99),WA,.9)[k]*.78);q=k&(Y<s+3);im[q]=(232,255,252)
    r=np.random.default_rng(6);ys,xs=np.nonzero(k)
    if len(ys):
        for j in range(5+int(34*w)):
            i=r.integers(len(ys));P(im,'salt',xs[i]+3*math.sin(t*2+j),ys[i]+3*math.cos(t*1.7+j),.62,0,j)
    yy=int(y);cv2.line(im,(12,yy),(288,yy),(6,14,20),4)
    for x in range(12,288,10):cv2.line(im,(x,yy),(x+5,yy),col,2)
    return im
# ================================================= the filter and its tap
def _tis(pal,line,seed,nuc):a,_,_=cells(600,360,34,26,hx(pal),line,seed=seed,nuc=nuc);return a
FBGD=_tis('04141c 07222c 0b323e 114652 185c66 24747a',(2,8,14),5,(7,5,[(8,30,52),(18,56,84),(60,120,140)],.8))
FBGD=dclip(FBGD*np.clip(1.08-.0011*np.hypot(*np.meshgrid(np.arange(360)-190,np.arange(600)-300)),.45,1.1)[...,None])
wp=lambda q:np.stack([180+100*np.asarray(q)[...,0],300-100*np.asarray(q)[...,1]],-1)
AF,EF,TU=wp(FI['aff']),wp(FI['eff']),wp(FI['tub']);TAP=wp(FI['tap']);CUP=wp(FI['cup']);TD=AF[27]-AF[23];TD/=np.linalg.norm(TD);TN=np.array([-TD[1],TD[0]]);TN=TN if TN[1]<0 else -TN;TANG=math.degrees(math.atan2(-TN[0],-TN[1]))
def filt(t,cam,op,run=1.,ms=None,dead=0.,beads=None,jam=0.,dry=0.,wrot=0.,flow=None,tapk=1.,big=None):
    """op 1 open..0 shut; ms = list of messenger arrival 0..1; cam in sprite pixels"""
    i=int(np.argmin([abs(op-o) for o in FI['o']]));s=FI['fr'][i];im=FBGD.copy();m=s['m'];sh_=np.roll(np.roll(m,7,0),5,1)&~m;im[sh_]=(im[sh_]*.45).astype(np.uint8);im[m]=s['im'][m];rd=FI['rads'][i]*100
    fw=op if flow is None else flow
    # pulse of blood in the knot
    pu=.5+.5*math.sin(t*6.6);q=(s['pid']==3)&(TILE[:600,:360]<.30*pu*fw);im[q]=dclip(im[q]*1.18+16)
    r=np.random.default_rng(7);sp_=lp(.05,.36,fw)
    N=34
    for j in range(N):       # blood arriving
        u=(j/N+t*sp_+.02*math.sin(j*3))%1
        if fw<.35 and u>.40 and j%3:continue
        p=along(AF,u*.93);k=min(59,int(u*.93*59));a=r.uniform(-1,1);nn=np.array([-1,1])*0;d=along(AF,min(1,u*.93+.03))-p;d=d/(np.linalg.norm(d)+1e-6);n=np.array([-d[1],d[0]]);p=p+n*a*max(0,rd[k]-7);z=lp(.55,.72,min(1,rd[k]/22));P(im,'rbc',p[0],p[1],z if rd[k]>9 else .42,0,j+int(t*5+j)%3)
    nj=8+int(26*jam)
    for j in range(nj):      # salt and water in the blood: they pile up behind a shut tap
        u=(j/nj*.40+(t*sp_*.8 if fw>.35 else .015*math.sin(t*2+j)))%(.90 if fw>.35 else .42);p=along(AF,u);k=min(59,int(u*59));d=along(AF,min(1,u+.03))-p;d/=np.linalg.norm(d)+1e-6;n=np.array([-d[1],d[0]]);p=p+n*r.uniform(-1,1)*max(0,rd[k]-6)
        if j%3:P(im,'salt',p[0],p[1],.80,0,j)
        else:drop_(im,p[0],p[1],3)
    for j in range(12):      # leaving vessel
        u=(j/12+t*sp_*.9)%1;p=along(EF,.12+u*.88);P(im,'rbc',p[0]+4*math.sin(j*2.4),p[1],.50,0,j)
    no=int(46*run*(1-dry)+.5)
    for j in range(46):      # what is filtered: salt first, water after it
        a=r.uniform(.15,2.99);off=r.uniform(-1,1)
        if j>=no:continue
        u=(j/46+t*.30)%1;st=CUP+np.array([math.cos(a),math.sin(a)*.9])*66;md=CUP+np.array([math.cos(a)*lp(1,.3,.5),1.0])*84
        if u<.28:q=u/.28;p=st*(1-q)**2+2*q*(1-q)*md+q*q*TU[0]
        else:v=(u-.28)/.72;p=along(TU,v);d=along(TU,min(1,v+.02))-p;d/=np.linalg.norm(d)+1e-6;p=p+np.array([-d[1],d[0]])*off*14
        if j%5<2:P(im,'salt',p[0],p[1],.95,0,j+int(t*4))
        else:drop_(im,p[0],p[1],3+j%2)
    if tapk>0:
        b=TAP+TN*(rd[25]+2)*0+TN*18;P(im,'stem',*(b+TN*24),1.02,TANG);P(im,'wheel',*(b+TN*66),.80,TANG*.6,(wrot*12)%12)
    if ms:
        for j,q in enumerate(ms):
            if q<=0:continue
            sd=1 if j%2 else -1;ua=.22+.075*j;p=along(AF,ua);kk=int(ua*59);tg=p+TN*sd*(rd[kk]-6-2*abs(math.sin(t*5+j))) ;sr_=np.array([360+20*j,60+70*(j%4)]);e=1-(1-q)**3;x,y=sr_*(1-e)+tg*e+np.array([0,-50*math.sin(math.pi*e)]);dk=dead>j*.12;f=max(0,(dead-j*.12))*70 if dk else 0
            P(im,'dead' if dk else 'gold',x,y+f*(.6+.1*j),.92,(90 if sd<0 else -90)+TANG+8*math.sin(t*4+j),j,al=None if not dk else cl(1.35-(dead-j*.12)*.9))
            if not dk and q>=1:halo(im,x,y,13,(255,220,110),.35)
    if beads:
        for j in range(beads[0]):
            a=r.uniform(0,6.28);u=(t*.8+j/beads[0])%1;tg=TAP+np.array([math.cos(a),math.sin(a)])*22;so=np.array([beads[1],beads[2]])+np.array([math.cos(j*2.4),math.sin(j*2.4)])*20;x,y=so*(1-u)+tg*u;bead(im,x,y)
    if big is not None:big(im)
    cx,cy,z=cam;ox=int(cl(cx-150,0,60));oy=int(cl(cy-260,0,80));v,p=view(im[oy:oy+H,ox:ox+W],cx-ox,cy-oy,z);return v,lambda q:p(q[0]-ox,q[1]-oy)
# ================================================= the knee
KBG=bgd('10060c 200c16 341422 4c1e2e 682c3a',11,(150,280,90))
def knee(t,hot,ms=None,dead=0.,beads=None):
    im=KBG.copy();s=KNE['skin'];ghost(im,s,1.,hx('180a14 2c1420 44202e 603040 7e4452 a06068 c88888'));sp(im,KNE['bone'],.92);jx,jy=KNE['pt']
    if hot>0:
        pu=.75+.25*math.sin(t*8);d=np.hypot((X-jx)/78,(Y-jy)/48);q=(TILE[:H,:W]<hot*pu*np.clip(1.15-d,0,.85));im[q]=dclip(im[q]*.55+np.array([255,64,30])*.62);q=(d<.55)&(TILE[:H,:W]<hot*.55*pu*(1-d));im[q]=dclip(im[q]*.6+np.array([255,190,70])*.6)
        for j in range(3 if hot>.6 else 0):rr=(t*46+j*32)%96;cv2.ellipse(im,(int(jx),int(jy)),(int(28+rr),int(18+rr*.7)),0,0,360,(255,int(150-rr),70),1)
    if ms is not None:
        for j in range(11):
            a=j*2.39996+t*.5;R_=30+34*((j*.37)%1);dk=dead>(j%7)*.10;f=max(0,dead-(j%7)*.10)*110 if dk else 0;P(im,'dead' if dk else 'gold',jx+R_*1.35*math.cos(a),jy+R_*.8*math.sin(a)+f,.86,j*50+t*30*(0 if dk else 1),j,al=cl(1.4-(dead-(j%7)*.10)*1.1) if dk else None)
    if beads:
        r=np.random.default_rng(5)
        for j in range(beads[0]):a=r.uniform(0,6.28);u=(t*.8+j/beads[0])%1;x=lp(beads[1]+20*math.cos(j*2.4),jx+40*math.cos(a),u);y=lp(beads[2]+20*math.sin(j*2.4),jy+24*math.sin(a),u);bead(im,x,y)
    return im
# ================================================= chest: the blood backs up
def chest(t,fr):
    im=bg_body(t);sp(im,CHE['lung'],.42,((30,40,80),.25));f=CHE['tfat'];n=CHE['tthin'];lim=lp(.02,.20,fr);k=f['m']&(f['d']<lim);sp(im,n,.72);im[k]=dclip(f['im'][k]*1.05);q=k&(f['d']>lim-.0035);im[q]=(255,214,190)
    w=k&(np.sin(f['d']*620+t*13)>.70);im[w]=dclip(im[w]*.7+np.array([255,150,130])*.4);h_=CHE['heart'][hb(t)];sp(im,h_,.86);LA=CHE['LA']
    return im
# ================================================= air sacs
ABG=_tis('100a1c 1c1230 2a1c44 3a2858 4c386c 624c82',(6,3,14),8,(7,5,[(40,14,60),(84,40,110),(150,110,180)],.7))
AX,AY=np.meshgrid(np.arange(360),np.arange(600));SC=[(180+100*x,300-100*y,100*r) for x,y,r in AIR['sac']];SI=np.argmin([np.hypot(AX-x,AY-y)-r for x,y,r in SC],0);SY=np.array([s[1] for s in SC])[SI];SR=np.array([s[2] for s in SC])[SI];SY[SI>=5]=403.;SR[SI>=5]=56.;SI2=np.where(SI>=5,5,SI);AVE=wp(AIR['ves'])
A0=ABG.copy();_m=AIR['m'];_s=np.roll(np.roll(_m,8,0),6,1);A0[_s]=(A0[_s]*.5).astype(np.uint8);A0[_m]=AIR['im'][_m];AIN=(AIR['din']<-.03)&(AIR['pid']!=1);NA=noise(600,360,9,5)
def air(t,fill,cam,seep=1.):
    im=A0.copy();ord_=np.array([.62,.55,.85,.90,.70,1.22,1.22])[SI];f=np.clip(fill*ord_,0,.92);yl=SY+SR-2*SR*f+1.4*np.sin(AX/7.+t*4+SI2)+.8*np.sin(AX/3.3-t*5);r=np.random.default_rng(3)
    for j in range(60):     # air
        s=SC[j%7];a=r.uniform(0,6.28);q=r.uniform(0,.75);x=s[0]+s[2]*q*math.cos(a+t*.5*(1 if j%2 else -1));y=s[1]+s[2]*q*math.sin(a+t*.4);ff=min(.92,fill*[.62,.55,.85,.90,.70,1.25,1.2][j%7])
        if y<s[1]+s[2]-2*s[2]*ff-3:cv2.circle(im,(int(x),int(y)),2,(20,60,110),-1);im[int(y)-1,int(x)-1]=(190,236,255);im[int(y),int(x)]=(120,200,250)
    k=AIN&(AY>yl)&(AY>150);g=(im[k]@np.array([.3,.55,.15]))/255.;v=(.30+.05*NA+.10*np.sin(AX/11.+1.6*np.sin(AY/13.+t*1.8))*np.sin(AY/10.-t*2)-.0009*(AY-yl))[k]+.55*g;im[k]=dclip(im[k]*.16+WA[np.clip(np.floor(np.clip(v,0,.99)*8+BB[:600,:360][k]*.8),0,7).astype(int)]*.86);q=AIN&(np.abs(AY-yl-1)<1.6)&(AY>150);im[q]=(232,255,252)
    for j in range(26):     # packed blood crawling through the small vessel
        u=(j/26+t*.10)%1;p=along(AVE,u);P(im,'rbc',p[0],p[1]+(j%3-1)*10,.72,0,j)
    for j in range(int(22*seep)):
        u=(t*.75+j*.381)%1;q=.16+.68*((j*.618)%1);p=along(AVE,q);tx=180+(p[0]-180)*.62;x,y=lp(p[0],tx,u),lp(p[1]-12,p[1]-88,u);drop_(im,x+2*math.sin(j+t*6),y,2+(j%3))
    cx,cy,z=cam;ox=int(cl(cx-150,0,60));oy=int(cl(cy-260,0,80));return view(im[oy:oy+H,ox:ox+W],cx-ox,cy-oy,z)
# ================================================= the boxes
def mkbox(k,s,sc=.82):
    a,m=P_['box_'+k];h,w=m.shape;W2,H2=int(w*sc),int(h*sc);a=cv2.resize(a,(W2,H2),interpolation=0);m=cv2.resize(m.astype(np.uint8),(W2,H2),interpolation=0)>0;tx=np.zeros((40,W2,3),np.uint8);txt(tx,(int(W2*.47),20),s,VT(32),(255,255,255),'mm');q=tx.max(-1)>110;ys,xs=np.nonzero(q);y0=int(H2*.505);yy=ys-20+y0+((xs-W2*.47)*(14/214.)).round().astype(int);a[yy,xs]=(38,20,34);return a,m
BXS=[mkbox('dic','DICLOFENAC'),mkbox('ibu','IBUPROFEN'),mkbox('nap','NAPROXEN'),mkbox('cel','CELECOXIB')];PAR=mkbox('par','PARACETAMOL',1.0)
def paste(v,s,x,y,mul=1.,g=0.):
    a,m=s;h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(v.shape[1],x0+w),min(v.shape[0],y0+h)
    if X1<=X0 or Y1<=Y0:return
    mm=m[Y0-y0:Y1-y0,X0-x0:X1-x0];aa=a[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(float)
    if g>0:aa=aa*(1-g)+(aa@np.array([.3,.59,.11]))[...,None]*np.array([.62,.66,.78])*g
    sd=np.roll(np.roll(mm,4,0),4,1);t_=v[Y0:Y1,X0:X1];t_[sd&~mm]=(t_[sd&~mm]*.5).astype(np.uint8);t_[mm]=dclip(aa[mm]*mul)
BXB=GBG[:VH,15:15+VW].copy()
# ================================================= small body gauge (WATER)
_f=FULL['skin']['m'];_ys,_xs=np.nonzero(_f);_c=_f[_ys.min():_ys.max()+1,82:218]
def mini(h):w=int(_c.shape[1]*h/_c.shape[0]);return cv2.resize(_c.astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA)>0
MS=mini(74);ML=mini(112)
def gauge(v,t,w,x=222,y=34,big=False,t0=None):
    s=ML if big else MS;h,ww=s.shape;pad=5;x0=x;y0=y
    if t0 is not None:x0=int(lp(VW+4,x,ss(t,t0,t0+.18)))
    bw=ww+2*pad;bh=h+pad*2+(18 if big else 9);x1=min(VW,x0+bw)
    if x1-x0<8:return
    v[y0+3:y0+bh+3,min(VW,x0+3):min(VW,x1+3)]=(6,8,14);v[y0:y0+bh,x0:x1]=(8,22,32);bad=w>.35;co=(255,84,84) if bad else (70,226,160);v[y0:y0+2,x0:x1]=co
    ov=np.zeros((bh,bw),bool);ov[pad+2:pad+2+h,pad:pad+ww]=s;yy,xx=np.mgrid[0:bh,0:bw];yl=pad+2+h*(1-(.05+.72*w))+1.*np.sin(xx/3.+t*6);a=np.zeros((bh,bw,3),np.uint8);k=ov&(yy>yl);a[ov]=(30,62,84);a[k]=WA[np.clip(3+((xx+yy//2+int(t*9))%7<2)[k].astype(int),0,7)];a[ov&(np.abs(yy-yl)<1)]=(236,255,252);qq=ov.copy();cut=x1-x0;v[y0:y0+bh,x0:x1][qq[:,:cut]]=a[:,:cut][qq[:,:cut]]
    if x1==x0+bw:
        if big:txt(v,(x0+bw//2,y0+bh-10),'WATER',SK,co,'mm')
        else:txt(v,(x0+bw//2,y0+bh-6),'WATER',SK,co,'mm')
def day(v,t,s,t0,x=196,y=34):
    q=t-t0
    if q<0:return
    y0=int(lp(-60,y,ss(q,0,.16)));h,w=50,56
    if y0<0:return
    v[y0+3:y0+h+3,x+3:x+w+3]=(8,6,10);v[y0-1:y0+h+1,x-1:x+w+1]=(18,14,22);v[y0:y0+h,x:x+w]=(244,238,222);v[y0:y0+13,x:x+w]=(214,48,58)
    for a in(12,42):v[y0-4:y0+5,x+a:x+a+3]=(210,216,222)
    txt(v,(x+w//2,y0+32),s,VT(32),(24,18,30),'mm')
def tick(v,x,y,q,s=1.):
    a=[(x-16*s,y),(x-4*s,y+13*s),(x+20*s,y-16*s)];n=cl(q/.2)
    for th,col in((13,(6,50,34)),(8,(40,206,130)),(3,(190,255,220))):
        p=[a[0],a[1] if n>.4 else (lp(a[0][0],a[1][0],n/.4),lp(a[0][1],a[1][1],n/.4))]
        if n>.4:p.append((lp(a[1][0],a[2][0],(n-.4)/.6),lp(a[1][1],a[2][1],(n-.4)/.6)))
        cv2.polylines(v,[np.array(p).round().astype(np.int32)],False,col,th)
# ================================================= scale
def scale(t,cam,w,s=0):
    o=FT['fr'][0];im=o['im'].copy();d=FT['dial'];ce=d[0];ux,uy=d[1]-d[0],d[2]-d[0]
    for i in range(41):
        a=math.radians(-130+i*6.5);R0=.96;R1=.70 if i%5==0 else .82;f=lambda R:ce+ux*math.sin(a)*R*1.08-uy*0+(-uy)*math.cos(a)*R*1.08;p,q=f(R0),f(R1);cv2.line(im,tuple(int(v) for v in p.round()),tuple(int(v) for v in q.round()),(200,40,50) if i>28 else (50,44,60),1)
    a=math.radians(-130+260*w+1.2*math.sin(t*9));tip=ce+ux*math.sin(a)*.86-uy*math.cos(a)*.86;tl=ce-ux*math.sin(a)*.25+uy*math.cos(a)*.25;pp=lambda q:(int(round(q[0])),int(round(q[1])))
    cv2.line(im,pp(tl),pp(tip),(70,6,16),5);cv2.line(im,pp(tl),pp(tip),(232,40,56),3);cv2.circle(im,pp(ce),5,(40,20,30),-1);cv2.circle(im,pp(ce),3,(240,196,90),-1);return view(im,*cam)
FLB=ramp(np.clip(.32-.0006*Y+.04*N0,0,.99),hx('04161c 08262e 0e3a42 165058 22686e'),.9)
for s_ in FL['fr']:s_['im'][~s_['m']]=FLB[~s_['m']]
# ================================================= film
def gw(t):   # the water score
    return keys1(t,[(0,.04),(c['shut'],.04),(c['stay'],.06),(c['ws'],.10),(c['ank'],.30),(c['back'],.45),(c['seep'],.62),(c['only'],.80),(99,.80)])
def keys1(t,k):
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<=b:return lp(p,q,ss(t,a,b))
    return k[-1][1]
def fopen(t):return 1.-ss(t,c['shut']+.18,c['shut']+.95)
def frame(t):
    L=c
    if t<L['by']:
        ts=.36;lev=lp(262,238,ss(t,ts,ts+.1));lev=lp(lev,GT+1,ss(t,.7,1.7));ty=lp(66,240,cl(t/ts)**1.6) if t<ts else lp(240,338,ss(t,ts,ts+.55));im=glass(t,lev,(GX+(6*math.sin(t*5) if t>ts else 0),ty,3+(t*14 if t<ts else 5+t*2),.80),ss(t,1.45,2.7),t-ts,ss(t,ts,ts+.3)*.9);sx,sy=shake(t-ts,4)
        v,p=view(im,150+sx,lp(262,268,ss(t,0,2.6))+sy,lp(1.14,1.26,ss(t,.5,2.7)));day(v,t,'MON',.0-.2);LB(v,t,.30,L['by']-.05,'A PAINKILLER','FOR HIS KNEE',None,GOLD)
    elif t<L['what']:
        q=t-L['by'];j=L['lie']+.10;i=0 if t<j else 1 if t<j+.07 else 2 if t<j+.15 else (3 if (t*2.2)%1<.5 else 4);lv=keys1(t,[(L['by'],-.66),(L['lie'],-.02),(L['what'],.16)]);im=room(t,i,lv);sx,sy=shake(t-j,3);v,p=view(im,*keys(t,[(L['by'],(152,250,1.12)),(j,(140,276,1.22)),(L['what'],(134,286,1.42))]));day(v,t,'THU',L['by']+.05);LB(v,t,L['by']+.12,L['what']-.05,"BY THURSDAY HE","CAN'T LIE FLAT",None,RED,378)
    elif t<L['noth']:
        lv=lp(.14,.27,ss(t,L['what'],L['noth']));v,p=view(cu(t,lv),*keys(t,[(L['what'],(146,258,1.12)),(L['noth'],(130,252,1.30))]));day(v,t,'THU',-9);LB(v,t,L['what']+.05,L['noth']-.05,'WHAT DID IT DO','TO HIS LUNGS?',None,BLU,378)
    elif t<L['but']:
        im=bg_body(t);ghost(im,TOR['skin']);lu=ss(t,L['noth'],L['noth']+.1)*(1-ss(t,L['went'],L['went']+.3));kd=ss(t,L['went']+.25,L['went']+.6)*(1-.5*ss(t,L['weak'],L['weak']+.3));hk=ss(t,L['weak'],L['weak']+.25)
        sp(im,TOR['kid'],.62+.42*kd);sp(im,TOR['lung'],.55+.50*lu-.18*hk);sp(im,TOR['air'],.7);sp(im,TOR['heart'][hb(t)],.72+.36*hk)
        if kd>.1 and hk<.5:
            for x,y in((104,300),(195,295)):halo(im,x,y,34+3*math.sin(t*9),(255,150,90),.55*kd);rr=int(18+(t*60)%30);cv2.circle(im,(x,y),rr,(255,196,120),1)
            TK=(t-L['went']-.05)/.5
            if 0<TK<1:P(im,'tab',lp(150,195,TK),lp(150,292,TK**1.3),.45,0,t*20)
        if hk>0:
            rr=(t*1.05%1);cv2.circle(im,(159,187),int(34+22*rr),(255,120,110) if rr<.5 else (120,60,80),1)
        v,p=view(im,*keys(t,[(L['noth'],(150,190,1.40)),(L['went'],(150,196,1.50)),(L['went']+.45,(156,286,1.75)),(L['weak']-.05,(158,290,1.85)),(L['weak']+.3,(156,200,2.05)),(L['but'],(158,198,2.25))]))
        LB(v,t,L['noth']+.04,L['went']+.02,'TO HIS LUNGS?','NOTHING',None,GRN);LB(v,t,L['went']+.10,L['weak']-.03,'IT WENT FOR','HIS KIDNEYS',None,RED);LB(v,t,L['weak']+.05,L['but']-.04,'HIS HEART','IS WEAK',None,RED)
    elif t<L['bec']:
        im=body(t,.04+.012*math.sin(t*3));v,p=view(im,*keys(t,[(L['but'],(150,262,1.10)),(L['bec'],(150,268,1.13))]));n=int(cl((t-L['but']-.1)/1.0)*12)
        v[38:62,18:252]=(8,22,32);v[38:40,18:252]=(70,226,160)
        for j in range(12):x=25+j*19;v[45:57,x:x+14]=(38,196,132) if j<n else (24,48,60);v[45:47,x:x+14]=(150,250,206) if j<n else (34,64,78)
        LB(v,t,L['but']+.10,L['bec']-.04,'STEADY','FOR A YEAR',None,GRN)
    elif t<L['let']:
        im=bg_body(t);sp(im,KID['kidA'],1.);r=np.random.default_rng(2)
        ut=[(170,262),(150,290),(140,330),(136,390),(130,470),(126,525)]
        for j in range(22):
            u=(t*.55+j/22)%1;q=u*(len(ut)-1);a=int(q);x,y=np.array(ut[a])*(1-q+a)+np.array(ut[min(a+1,5)])*(q-a)
            if j%3==0:P(im,'salt',x+4*math.sin(j),y,.7,0,j)
            else:drop_(im,x+4*math.sin(j*2),y,2.5)
        v,p=view(im,*keys(t,[(L['bec'],(170,262,1.16)),(L['let'],(166,258,1.9))]));gauge(v,t,.04);LB(v,t,L['bec']+.04,L['wat']-.04,'HIS KIDNEYS KEEP','LETTING SALT OUT',None,GRN)
    elif t<L['hold']:
        if t<L['wat']:v,p=filt(t,keys(t,[(L['let'],(198,300,1.12)),(L['wat'],(190,330,1.26))]),1.)
        else:v,p=filt(t,keys(t,[(L['wat'],(170,410,1.60)),(L['hold'],(160,440,1.95))]),1.)
        gauge(v,t,.04);LB(v,t,L['bec']+.04,L['wat']-.04,'HIS KIDNEYS KEEP','LETTING SALT OUT',None,GRN);LB(v,t,L['wat']+.03,L['hold']-.03,'WATER FOLLOWS','THE SALT',None,BLU,300 if False else 366)
    elif t<L['sore']:
        ms=[ss(t,L['small']-.55+j*.13,L['small']-.05+j*.13) for j in range(6)]
        v,p=filt(t,keys(t,[(L['hold'],(160,240,1.18)),(L['hold']+.5,(106,172,1.56)),(L['pro'],(106,170,1.66)),(L['sore'],(108,172,1.78))]),1. if t>L['small']+.2 else .82,ms=ms,wrot=-.12*ss(t,L['small'],L['small']+.4))
        if t>L['pro']:P(v,'goldL',214,lp(-60,64,ss(t,L['pro'],L['pro']+.2)),1.0,10*math.sin(t*2),int(t*7))
        LB(v,t,L['hold']+.06,L['small']-.04,'TO HOLD','THAT TAP OPEN',None,GOLD);LB(v,t,L['small']+.02,L['pro']-.03,'SMALL','MESSENGERS',None,GOLD);LB(v,t,L['pro']+.02,L['sore']-.03,'PROSTAGLANDINS','HOLD IT OPEN',None,GOLD)
    elif t<L['tab']:
        im=knee(t,1.,1);v,p=view(im,*keys(t,[(L['sore'],(150,268,1.14)),(L['tab'],(150,276,1.42))]));LB(v,t,L['sore']+.05,L['tab']-.03,'HIS SORE KNEE','USES THEM TOO',None,RED)
    elif t<L['kq']:
        dd=max(0,t-L['sw']-.12);bd=26 if t<L['sw']+.6 else 14;kz=1.30
        a,_=view(knee(t,1.-.5*ss(t,L['sw']+.3,L['kq']),1,dd,(bd,150,430) if t>L['tab']+.45 else None),150,300,kz);b,_=filt(t,(112,186,1.42),1.-.0*dd,ms=[1]*6,dead=dd,beads=(bd,170,20) if t>L['tab']+.45 else None)
        v=np.concatenate([a[95:95+212],b[120:120+268]],0);v[208:216]=(12,8,16);v[210:214]=(236,196,96)
        [(v.__setitem__((slice(y,y+26),slice(8,8+w_)),(14,10,20)),txt(v,(14,y-3),s_,VT(32),c_)) for y,w_,s_,c_ in((26,64,'KNEE',(255,226,190)),(222,90,'KIDNEY',(190,240,240)))];ty=lp(-60,212,ss(t,L['tab']-.05,L['tab']+.28));P(v,'tab',lp(320,135,ss(t,L['tab']-.05,L['tab']+.28)),212+3*math.sin(t*5),.74,0,t*9 if t<L['tab']+.35 else 2+t*1.4)
        LB(v,t,L['tab']+.08,L['sw']-.03,"THE TABLET CAN'T",'TELL THEM APART',None,GOLD,376);LB(v,t,L['sw']+.03,L['kq']-.03,'SWITCHED OFF','IN BOTH PLACES',None,RED,376)
    elif t<L['shut']:
        q=ss(t,L['kq'],L['kq']+.8);im=knee(t,.5*(1-q),None);
        if q>.6:halo(im,*KNE['pt'],40,(70,226,160),.25*q)
        v,p=view(im,*keys(t,[(L['kq'],(150,276,1.42)),(L['shut'],(150,272,1.24))]));LB(v,t,L['kq']+.04,L['shut']-.03,'THE KNEE','GOES QUIET',None,GRN)
    elif t<L['stay']:
        op=fopen(t);v,p=filt(t,keys(t,[(L['shut'],(112,186,1.46)),(L['shut']+.9,(102,172,1.72)),(L['stay'],(102,172,1.78))]),op,run=.35+.65*op,wrot=1.6*ss(t,L['shut']+.1,L['shut']+1.0),jam=1-op);gauge(v,t,gw(t));LB(v,t,L['shut']+.04,L['stay']-.03,'AND THE TAP','TURNS SHUT',None,RED)
        if op<.3:v=edge(v,RED)
    elif t<L['ws']:
        v,p=filt(t,keys(t,[(L['stay'],(140,262,1.16)),(L['ws'],(112,214,1.42))]),0.,run=.12,jam=1.,dry=.0,wrot=1.6);gauge(v,t,gw(t));LB(v,t,L['stay']+.04,L['ws']-.03,'SO SALT STAYS',"IN HIS BODY",None,RED)
    elif t<L['ank']:
        v,p=view(body(t,gw(t),col=(255,190,70)),*keys(t,[(L['ws'],(150,300,1.30)),(L['ank'],(150,290,1.16))]));LB(v,t,L['ws']+.04,L['ank']-.03,'WATER STAYS','WITH IT',None,BLU,40)
    elif t<L['back']:
        q=ss(t,L['ank']+.05,L['ank']+.62);o=FL['fr'][int(round(q*5))];v,p=view(o['im'].copy(),*keys(t,[(L['ank'],(140,250,1.16)),(L['back'],(130,240,1.34))]));gauge(v,t,gw(t));LB(v,t,L['ank']+.03,L['back']-.03,'HIS ANKLES','SWELL',None,RED)
    elif t<L['seep']:
        q=ss(t,L['back']+.15,L['seep']-.1);v,p=view(chest(t,q),*keys(t,[(L['back'],(158,290,1.42)),(L['seep'],(150,272,1.14))]));gauge(v,t,gw(t));LB(v,t,L['back']+.05,L['seep']-.03,'BLOOD BACKS UP','BEHIND THE HEART',None,RED)
    elif t<L['only']:
        v,p=air(t,lp(.10,.60,ss(t,L['seep'],L['only'])),keys(t,[(L['seep'],(180,400,1.62)),(L['only'],(180,322,1.14))]));gauge(v,t,gw(t));LB(v,t,L['seep']+.03,L['only']-.03,'WATER SEEPS','INTO THE LUNGS',None,BLU,378)
    elif t<L['b1']:
        v,p=view(cu(t,.27),*keys(t,[(L['only'],(138,240,1.24)),(L['b1'],(132,246,1.34))]));q=t-L['only']-.05
        if q>0:b=card(v,q,'ONLY A','PAINKILLER?',300)
        if q>.72:cross(v,q-.72,*b)
    elif t<L['wei']:
        v=dclip(BXB*(.62+.36*ss(t,L['para']-.05,L['para']+.3)));T0=[L['b1'],L['b2'],L['b3'],L['b4']];sx=0;sl=[0,1,2,3]
        for j,a in enumerate(T0):sx+=shake(t-a-.10,4)[1]
        q=t-L['swap']-.05;pa=ss(t,L['para']-.05,L['para']+.25);pos=[(100,326-j*84) for j in range(4)]
        if q>0:      # shuffle the pile: swapping changes nothing
            per=.30;n=int(q/per);f=ss((q/per)%1,0,.8);pr=[(0,3),(1,2),(0,1),(2,3),(0,2)]
            for a,b in pr[:min(n,4)]:pos[a],pos[b]=pos[b],pos[a]
            if n<4:a,b=pr[n];A,B=pos[a],pos[b];pos[a]=(lp(A[0],B[0],f)+34*math.sin(math.pi*f),lp(A[1],B[1],f));pos[b]=(lp(B[0],A[0],f)-34*math.sin(math.pi*f),lp(B[1],A[1],f))
        for j,a in enumerate(T0):
            if t<a:continue
            e=cl((t-a)/.12)**2;x,y=pos[j];paste(v,BXS[j],x-pa*260,lp(y-300,y,e)+sx,1.-.0*pa,.0)
            if t>L['each']+j*.11 and pa<.9:
                kx=x-pa*260
                if kx>30:cross(v,t-L['each']-j*.11,int(kx-74),int(y-20+sx),142,46)
        n=sum(t>a+.1 for a in T0);gl=[.10,.30,.48,.64,.80][n] if n<5 else .8;gp=[.10,.10,.30,.48,.64][n];g=lp(gp,gl,ss(t,T0[n-1]+.1,T0[n-1]+.3) if n else 0)
        if pa<1:gauge(v,t,g,199,150,True) if pa<.02 else None
        if pa>0:
            y=lp(620,206,pa);q=TILE[:VH,:VW]<.5*np.exp(-((X[:VH,:VW]-135)**2/9000.+(Y[:VH,:VW]-y)**2/7000.));v[q]=dclip(v[q]*.6+np.array([60,190,130])*.5);paste(v,PAR,137,y)
            if t>L['para']+.75:tick(v,214,136,t-L['para']-.75,1.5)
        LB(v,t,L['b1']+.10,L['hf']-.03,'EACH ONE IS','THAT PAINKILLER',None,GOLD,390) if False else None
        LB(v,t,L['hf']+.02,L['swap']-.03,'IN HEART FAILURE','EACH CAN DO THIS',None,RED,388);LB(v,t,L['swap']+.03,L['para']-.05,"SWAPPING","WON'T SAVE HIM",None,RED,388);LB(v,t,L['para']+.45,L['wei']-.03,'THE SAFER','CHOICE',None,GRN,330)
    elif t<L['cant']:
        w=.30+.03*math.sin(1)+keys1(t,[(L['wei'],-.12),(L['wei']+.5,.0),(L['sca'],.02),(L['cant'],.42)]);w=w-.25*(1-ss(t,L['wei'],L['wei']+.35))
        v,p=scale(t,keys(t,[(L['wei'],(150,250,1.12)),(L['sca'],(148,270,1.24)),(L['sca']+.45,(142,330,1.95)),(L['cant'],(142,336,2.10))]),w);LB(v,t,L['wei']+.05,L['sca']-.03,'WEIGH HIM','EVERY MORNING',None,GRN,384);LB(v,t,L['sca']+.04,L['cant']-.03,'THE SCALE SEES','THE WATER FIRST',None,BLU,384)
    elif t<L['great']:
        fl=0. if t<L['hosp'] else .85*(.5+.5*math.sin((t-L['hosp'])*15))
        if t<L['hosp']:lv=lp(.02,.11,ss(t,L['cant'],L['hosp']));v,p=view(room(t,0,lv),*keys(t,[(L['cant'],(130,290,1.36)),(L['hosp'],(108,296,1.70))]))
        else:v,p=view(room(t,3 if (t*2.2)%1<.5 else 4,.14,fl),*keys(t,[(L['hosp'],(150,250,1.14)),(L['great'],(148,250,1.20))]));v=edge(v,RED) if fl>.45 else v
        LB(v,t,L['cant']+.04,L['hosp']-.03,"CAN'T BREATHE","LYING FLAT?",None,BLU,378);LB(v,t,L['hosp']+.03,L['great']-.03,"THAT'S HOSPITAL",'TODAY',None,RED,378)
    elif t<L['ask']:
        q=.5-.5*math.cos((t-L['great'])*5.2);v,p=view(room(t,5+int(round(q*3)),.05),*keys(t,[(L['great'],(150,300,1.34)),(L['ask'],(146,304,1.52))]));hx_,hy=p(*MK['knee']);halo(v,hx_,hy,20,(70,226,160),.30);LB(v,t,L['great']+.04,L['ask']-.03,'HIS KNEE','FEELS GREAT',None,GRN,384)
    else:
        q=t-L['ask'];im=glass(t,262,(GX,lp(-40,66,ss(q,0,.5))+3*math.sin(t*4)*(1-ss(t,DUR-.4,DUR)),3+lp(4,0,ss(t,L['ask'],DUR)),.80));v,p=view(im,150,262,lp(1.22,1.14,ss(t,L['ask'],DUR)));LB(v,t,L['ask']+.05,DUR-.12,'ASK WHAT HE TOOK','FOR IT',None,RED)
    return cuts(v,t,C,['by','what','noth','but','bec','let','wat','hold','sore','tab','kq','shut','stay','ws','ank','back','seep','only','b1','wei','cant','hosp','great','ask'])
if __name__=='__main__':main('kidneytap',frame,DUR,sys.argv)
