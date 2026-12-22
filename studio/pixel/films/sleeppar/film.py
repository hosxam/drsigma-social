import sys;sys.path.insert(0,'/home/claude/px/vid/sleeppar')
from kit import *
from sp_face import Man
import kit,functools
noise=functools.lru_cache(64)(noise);_b=kit._b
AD='/home/claude/px/vid/sleeppar/a/';ld=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
C,DUR=cues('sleeppar',dict(see=('you can',0,-.08),why=('so why',0,-.08),night=('every night',0,-.10),brain=('your brain',0,-.08),sw=('it switches',0,-.04),off=('off',0,-.10),has=('it has',0,-.02),didnt=('if it',0,-.10),act=('and act',0,-.05),brake=('so theres',0,-.10),down=('down here',0,-.08),stem=('brainstem',0,-.08),
    eyes=('only your',0,-.10),musc=('and the muscle',0,-.08),wake=('you wake',0,-.10),comes=('and the',1,-.02),same=('at the',0,-.08),ton=('but tonight',0,-.10),mind=('your mind',0,0),still=('the break',1,-.09),stillon=('still on',0,0),dream=('and the dream',0,-.08),room=('so you see',0,-.10),some=('and you see',0,-.06),someone=('someone',0,-.1),
    chest=('your chest',0,-.09),scr=('you try',0,-.09),noth=('nothing',0,-.03),ghost=('it isnt',0,-.12),g2=('ghost',0,.06),stroke=('it isnt',1,.09),s2=('stroke',0,.14),br=('youre breathing',0,-.10),minute=('and in',0,-.10),lets=('it lets',0,-.03),once=('once in',0,-.10),harm=('thats harmless',0,-.04),
    but=('but if',0,-.10),day=('asleep in',0,-.05),knees=('or your',0,-.10),give=('give way',0,-.06),laugh=('when you laugh',0,0),test=('then get',0,-.10),narc=('for narcolepsy',0,-.03),aw2=('youre awake',1,-.10),give2=('give your',0,-.10),coming=('its coming',0,-.08)),tail=1.05)
c=C
BT=np.tile(B8+.5,(66,38))[:H,:W];BV=np.tile(B8+.5,(66,38))[:VH,:VW]
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
GOL=(255,206,84);CYA=(92,232,240);REDc=(255,84,98);GRc=(90,232,160)
_yy,_xx=np.mgrid[0:VH,0:VW].astype(float)
def hud(v,t,mind,body,tm=-9,tb=-9,t0=-9,y=24):
    """score: two lamps, MIND and BODY. tm,tb = time of the last flip"""
    y=int(lp(-50,y,ss(t,t0,t0+.18)))
    if y<0:return
    for x,nm,val,on,tf,col in((12,'MIND','AWAKE' if mind else 'ASLEEP',mind,tm,(255,214,110) if mind else (132,140,220)),(138,'BODY','FREE' if body else 'LOCKED',body,tb,GRc if body else REDc)):
        w,h=120,44;f=cl(1-(t-tf)/.35) if t>=tf else 0;v[y+3:y+h+3,x+3:x+w+3]=(v[y+3:y+h+3,x+3:x+w+3]*.35).astype(np.uint8);v[y-1:y+h+1,x-1:x+w+1]=(236,226,200) if f>.3 else (150,164,172);v[y:y+h,x:x+w]=np.array([10,16,32])+(np.array(col)*.45*f).astype(int);v[y:y+2,x:x+w]=col
        cx,cy=x+18,y+23
        if nm=='MIND':
            if mind:
                e=((_xx-cx)/13)**2+((_yy-cy)/8)**2<1;v[e]=(240,236,220);cv2.circle(v,(cx+int(2.5*math.sin(t*3)),cy),5,(60,120,170),-1);cv2.circle(v,(cx+int(2.5*math.sin(t*3)),cy),2,(8,8,14),-1);cv2.ellipse(v,(cx,cy),(13,8),0,0,360,col,1)
            else:cv2.ellipse(v,(cx,cy-3),(12,7),0,10,170,col,2);[cv2.line(v,(cx+a,cy+4),(cx+int(a*1.35),cy+8),col,1) for a in(-7,0,7)]
        else:
            o=4 if body else 0;cv2.ellipse(v,(cx+o,cy-4-o//2),(6,8),0,180,360 if not body else 330,col,2);cv2.rectangle(v,(cx-9,cy-3),(cx+9,cy+10),col,-1);cv2.rectangle(v,(cx-9,cy-3),(cx+9,cy+10),(14,14,24),1);v[cy+1:cy+6,cx-1:cx+2]=(14,14,24)
        txt(v,(x+37,y+4),nm,SK,(150,180,210));txt(v,(x+36,y+11),val,VT(32),col)
# ------------------------------------------------ faces, live painted and relit
def groom(d):
    """real hairline, nostrils, lip groove, a day of stubble"""
    im=d['im'];s_=d['view']['s'];h,w=d['m'].shape;y,x=np.mgrid[0:h,0:w];X=((x+.5-w/2)/s_)*1000;Yy=(d['view']['c'][1]-(y+.5-h/2)/s_)*1000;r=np.random.default_rng(7);sk=d['skin'];hr=d['hr'];bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    top=np.array([np.nonzero(hr[:,i]&(Yy[:,i]>800))[0].max() if (hr[:,i]&(Yy[:,i]>800)).any() else -1 for i in range(w)])
    K=s_/1120.;HC=[(14,8,10),(26,16,18),(42,26,28),(64,42,42)]
    for _ in range(int(900*K)):
        i=int(r.integers(w))
        if top[i]<0 or abs((i+.5-w/2)/s_*1000)>74:continue
        a=r.uniform(-.55,.55)+.25*np.sign(i-w/2)*0;L=r.uniform(5,17)*K*(1.25-.5*abs(i-w/2)/(80*K*1.1));y0=top[i]-r.uniform(2,16)*K;cv2.line(im,(i,int(y0)),(int(i+L*np.sin(a)),int(y0+L)),HC[int(r.integers(4))] if r.random()<.8 else (92,64,60),1)
    for sd in(-1,1):
        e=((X-sd*8.6)/4.8)**2+((Yy-757.5+.12*(X*sd-8.6))/2.5)**2;im[sk&(e<1)]=(58,20,20);k=sk&(np.abs(((X-sd*12.5)/6.8)**2+((Yy-761)/7.2)**2-1)<.16)&(X*sd>13)&(Yy>755);im[k]=(im[k]*.66).astype(np.uint8)
    k=sk&(((X)/13)**2+((Yy-753.2)/2.2)**2<1);im[k]=(im[k]*.72).astype(np.uint8);k=sk&(np.abs(np.abs(X)-3.2)<.9)&(Yy>735)&(Yy<751);im[k]=(im[k]*.86).astype(np.uint8);k=sk&(np.abs(X)<2.)&(Yy>735)&(Yy<751)&(bb<0);im[k]=(im[k]*.90).astype(np.uint8)
    jaw=np.clip((.752*1000+250*np.clip(np.abs(X)/1000-.035,0,1)-Yy)/12,0,1)*np.clip((Yy-668)/20,0,1);jaw=np.maximum(jaw,.8*np.exp(-((Yy-743)/5.)**2)*(np.abs(X)<30));jaw*=np.clip(((X/30)**2+((Yy-726.5)/11.5)**2-.8)/.5,0,1)*(np.abs(X)<72)
    q=r.random((h,w));k=sk&(q<.30*jaw);im[k]=(im[k]*.66).astype(np.uint8);return d
FACE=Man(groom(ld('face')[0]));BUST=[Man(groom(d)) for d in ld('bust')]
_fc={}
def facei(m,mode,t=0,extra=None,**k):
    key=(id(m),mode,extra,tuple(sorted((a,tuple(np.round(b,1)) if isinstance(b,tuple) else round(b,1)) for a,b in k.items())))
    if key not in _fc:
        if len(_fc)>60:_fc.clear()
        k={a:(tuple(np.round(b,1)) if isinstance(b,tuple) else round(b,1)) for a,b in k.items()};a=m.face(**k).astype(np.float32);g=m.d[mode].astype(np.float32)
        if mode=='night':
            g=g*np.where(m.d['skin'][...,None],np.array([1.12,1.02,1.02]),1.);o=a*g;sk=m.d['man'];l=a.mean(-1);rim=sk&(l>168)&(BT<.5);o[rim]+=np.array([6,16,34])
        elif mode=='lamp':o=a*(g*np.array([1.75,1.62,1.30])).clip(0,1.15)
        else:o=a*np.minimum(g,1.25)
        _fc[key]=np.clip(o,0,255).astype(np.uint8)
    return _fc[key].copy()
def dust(im,t,n=26,col=(120,140,220),s=1):
    r=np.random.default_rng(s)
    for i in range(n):x,y=(r.uniform(0,W)+t*r.uniform(-8,8))%W,(r.uniform(0,H)-t*r.uniform(3,10))%H;im[int(y),int(x)]=col
def dart(t,k=1.):    # eyes jump, hold, jump
    i=int(t*3.1);r=np.random.default_rng(i+3);return (k*r.uniform(-4.4,4.4),k*r.uniform(-1.6,1.2))
def lids(v,o,col=(5,3,12)):
    """his own eyelids round the picture"""
    if o>=.99:return v
    cx,cy=VW/2,VH/2;u=np.clip(np.abs(_xx-cx)/(VW*.62),0,1);hh=VH*.62*o*(1-u**2.4)**.6;d=np.abs(_yy-cy)-hh;v[d+BV*18>9]=col;e=(np.abs(d+4)<3)&(BV<.5);v[e]=(66,26,40);return v
# ------------------------------------------------ room pictures
LIE,ACT,WAKE,POVs,SHD=[ld(n) for n in('lie','act','wake','pov','shadow')];DESK,BUCK=ld('desk'),ld('buck')
def rgbz(a):return a
def lying(t,mode='night'):return LIE[int(round((.5-.5*math.cos(t*1.7))*4))][mode].copy() if mode=='night' else LIE[0][mode].copy()
PN=noise(H,W,9,7);PN2=noise(H,W,22,8)
_mg=np.exp(-(((X_-222)/78)**2+((Y_-190)/150)**4))[...,None]
PN8=[np.clip(d['night'].astype(float)*(1.18+.75*_mg)+_mg*np.array([16,20,58]),0,255).astype(np.uint8) for d in POVs]
LMP8=[]
for d in POVs:
    a=np.clip(d['lamp'].astype(float)*np.array([1.7,1.5,1.0])*(1+.35*_mg)+_mg*np.array([26,16,0]),0,255).astype(np.uint8);k=d['pid']==list(d['names']).index('f_hole');a[k]=ramp(np.clip(.35+.25*np.sin(X_*.8)+.004*(Y_-120),0,.99),hx('5a3a18 7c5222 9c6c30 b88844'),.9)[k];a[dil(k)&~k]=(60,44,16);LMP8.append(a)
def pov(t,sh=0.,lamp=0.,dis=0.,grow=0.):
    i_=int(round((.5-.5*math.cos(t*1.7))*2));d=POVs[i_];im=PN8[i_].copy()
    if lamp>0:k=BT<lamp;im[k]=LMP8[i_][k]
    if sh>0:
        s=SHD[int(2.5+2.4*math.sin(t*1.3))];m=s['m']&(s['z']>d['z']-.10)&~np.isin(d['pid'],[list(d['names']).index(n) for n in('b_foot','b_duvu') if n in d['names']]);wv=int(2*math.sin(t*2));m=np.roll(m,wv,1)
        q=np.clip(sh+.25*PN*(1-sh),0,1);k=m&(BT<q*1.02)
        if dis>0:k&=(PN*.22+.5>dis*1.15-.05)
        im[k]=(im[k]*.10).astype(np.uint8)+np.array([5,2,12],np.uint8)
        e=cv2.dilate(m.astype(np.uint8),np.ones((13,13),np.uint8))>0;e&=~m&(BT<.5*sh*(1-dis))&(PN+.5*np.sin(Y_*.11+t*5)>.0);im[e]=(im[e]*.6).astype(np.uint8)
        if dis>0:
            r=np.random.default_rng(5);ys,xs=np.nonzero(m)
            for i in range(60):
                j=r.integers(len(ys));p=(t*1.3+r.uniform())%1;x,y=xs[j]+30*p*r.uniform(-1,1),ys[j]-70*p
                if 0<y<H-2 and 0<x<W-2:im[int(y):int(y)+2,int(x):int(x)+2]=(30,18,52) if i%3 else (120,90,190)
    # light in the hall flickers a little
    k=(d['pid']==list(d['names']).index('f_hall'))&(BT<.25+.15*math.sin(t*3));im[k]=np.clip(im[k].astype(int)+30,0,255).astype(np.uint8);dust(im,t,18,(120,120,200));return im
def lampim(im,k):return im
# ------------------------------------------------ dream colours
DR=[noise(H*2,W,14,50+i,1.3) for i in range(3)];DP=hx('5a2ad0 8a30d8 b832c8 d63aa0 ff6f7e ffb45c ffe98a d8fff0 6ff0f0 2ea8f0')
def dreamc(t,k=1.):
    o1,o2=int(t*46)%H,int(t*70+90)%H;n=.55*DR[0][o1:o1+H]+.45*np.roll(DR[1],int(t*20),1)[o2:o2+H];v=np.mod(.45+.32*n+t*.17,1.);return DP[np.clip((v*10+(BT-.5)*.9).astype(int),0,9)].astype(np.uint8)
def storm(im,m,t,src,k=1.):
    dc=dreamc(t);l=((src@np.array([.3,.59,.11]))/170.)[...,None];o=np.clip(dc*np.clip(l,.12,1.25),0,255).astype(np.uint8);z=m&(BT<k);im[z]=o[z]
def leak(im,t,x,y,k,n=46,R=150,up=1.):
    """dream leaking out of the head: stars, sparks, soft puffs"""
    r=np.random.default_rng(12)
    for i in range(n):
        p=(t*r.uniform(.22,.5)+r.uniform())%1;a=r.uniform(-3.1,.0) if up else r.uniform(0,6.28);q=p*R*k;px,py=x+q*math.cos(a+.5*math.sin(t+i))+6*math.sin(t*3+i),y+q*math.sin(a)*1.05;col=[tuple(int(z) for z in DP[j]) for j in(3,4,5,6,8,9)][i%6]
        if not(4<px<W-5 and 4<py<H-5):continue
        s=(1-p)*(4 if i%4 else 7)+1
        if i%4==0:
            s=int(s);cv2.line(im,(int(px-s),int(py)),(int(px+s),int(py)),col,1);cv2.line(im,(int(px),int(py-s)),(int(px),int(py+s)),col,1);im[int(py),int(px)]=(255,255,255)
        else:cv2.circle(im,(int(px),int(py)),int(s*.7),col,-1)
def pal_(im,p,g=1.):l=(im@np.array([.3,.59,.11]))/255.;return ramp(np.clip(l*g,0,.99),hx(p),.9)

# ------------------------------------------------ the map of him, from above, in bed
TP=ld('top');PT=TP['pt']
TSK=pal_(TP['skin']['im'],'060a20 0c1438 142254 1e3474 2e4c98 4470b8 6c9cd4 a0ccec',.92);TWM=pal_(TP['skin']['im'],'1c0a14 3c141c 6a2422 9c3c28 cc6034 ec8c48 fcbc70 ffe8ac',.92)
_tb=(TP['bed']['night']*np.array([.55,.55,.68])).astype(np.uint8);_mc=cv2.morphologyEx(TP['skin']['m'].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))>0;_nw=_mc&~TP['skin']['m'];TSK[_nw]=(20,52,116);TWM[_nw]=(90,40,40);TP['skin']['m']=_mc
TO=dil(TP['skin']['m'])&~TP['skin']['m']
def smooth(p,n=40):
    from scipy.interpolate import splprep,splev
    return np.stack(splev(np.linspace(0,1,n),splprep(np.array(p,float).T,s=0,k=min(3,len(p)-1))[0]),1)
WIR={k:smooth(v) for k,v in PT.items()}
def _near():
    k=np.ones((H,W),np.uint8)
    for n in WIR:
        if n[:3] in('arm','leg','cor'):cv2.polylines(k,[np.round(WIR[n]).astype(np.int32)],False,0,1)
    return cv2.distanceTransform(k,cv2.DIST_L2,5)
NEAR=_near()
def wire(im,p,on,t,col,rate=1.3,w=5,ph=0.,n=3,edge=(8,6,18)):
    P=[np.round(p).astype(np.int32)];cv2.polylines(im,P,False,edge,w+2)
    if on:cv2.polylines(im,P,False,tuple(int(q*.55) for q in col),w);cv2.polylines(im,P,False,col,max(1,w-3))
    else:cv2.polylines(im,P,False,(44,46,72),w);cv2.polylines(im,P,False,(78,80,112),max(1,w-4))
    if on:
        L=len(p)
        for j in range(n):
            i=int(((t*rate+j/n+ph)%1)*(L-1));x,y=p[i];cv2.circle(im,(int(x),int(y)),w//2+3,col,-1);cv2.circle(im,(int(x),int(y)),w//2+1,(255,255,240),-1)
def dome(im,t,br,on=True):
    """diaphragm: one sheet of muscle under the lungs, drops as he breathes in"""
    cx=150;y0=float(PT['phrL'][-1][1])+6*br;u=np.linspace(-1,1,41);x=cx+u*41;y=y0-13*(1-.45*br)*np.sqrt(np.clip(1-u**2,0,1))+3*np.exp(-(u/.2)**2)+7
    q=np.concatenate([np.stack([x,y],1),np.stack([x[::-1],y[::-1]+5+3*(1-u[::-1]**2)],1)]).astype(np.int32);cv2.fillPoly(im,[q],(28,120,140) if on else (40,42,66));cv2.polylines(im,[q],True,(6,8,20),3);cv2.polylines(im,[q],True,CYA if on else (90,92,120),1)
    for i in range(2,40,4):cv2.line(im,(int(x[i]),int(y[i])+1),(int(x[i]),int(y[i])+5),(190,255,255) if on else (70,72,100),1)
def bodymap(t,front=999.,back=None,dream=1.,eyes=True,breathe=True,wake=0.):
    """front: y down to which the body is already switched off (999 = nothing is off yet: pass 0)"""
    im=_tb.copy();m=TP['skin']['m'];im[m]=TSK[m];warm=m&(Y_>front)&(NEAR<26)&(BT<np.clip(1.15-NEAR/26,0,1)*(.75+.25*math.sin(t*9)));im[warm]=TWM[warm];im[TO]=(120,170,250) if front>400 else (240,190,120)
    b=.5-.5*math.cos(t*2.2) if breathe else 0;L=TP['lung'][int(round(b*5))];im[dil(L['m'])]=(10,8,24);k=L['m'];im[k]=np.clip(L['im'][k]*np.array([.80,.72,.95]),0,255).astype(np.uint8);dome(im,t,b)
    for n in('cord','armL','armR','legL','legR'):
        p=WIR[n];off=p[:,1]<front;i=int(off.sum()) if n=='cord' else 0
        if n=='cord':
            if i<len(p)-1:wire(im,p[max(0,i-1):],True,t,GOL,1.6,6)
            if i>1:wire(im,p[:i+1],False,t,GOL,w=6)
        else:
            j=int(np.argmax(p[:,1]>=front)) if (p[:,1]>=front).any() else len(p)
            if front>0:
                if j>1:wire(im,p[:j+1],False,t,GOL,w=5)
                if j<len(p)-2:wire(im,p[j:],True,t,GOL,1.5,5,n=2)
            else:wire(im,p,True,t,GOL,1.5,5,ph=.1*len(n),n=3)
    if breathe:
        for a in 'LR':wire(im,WIR['phr'+a],True,t,CYA,1.0,3,n=2)
    B=TP['brain'];im[dil(B['m'])]=(10,8,24);im[B['m']]=B['im'][B['m']]
    if dream>0:storm(im,B['m'],t,B['im'],dream)
    s=TP['stem'];
    if eyes:
        for i,a in enumerate('LR'):
            wire(im,WIR['eye'+a],True,t,CYA,1.4,3,n=1);x,y=PT['eye'+a][-1];gx=1.6*math.sin(t*9);cv2.circle(im,(int(x),int(y)),4,(8,10,24),-1);cv2.circle(im,(int(x),int(y)),3,(236,250,255),-1);cv2.circle(im,(int(x+gx*.6),int(y)),1,(20,110,140),-1)
    o=np.empty_like(im);o[SHF:]=im[:-SHF];o[:SHF]=HEADB[:SHF];return o
SHF=62
SKS=np.zeros((H,W),bool);SKS[SHF:]=TP['skin']['m'][:-SHF]
HEADB=ramp(np.clip(.34+.05*np.sin(X_*.16)+.10*(np.abs((X_%43)-21)<13)+.05*noise(H,W,2,6,8.)-.004*np.abs(Y_-30),0,.99),hx('0a0818 181230 2a2048 40305e 5c4678 7a6294'),.9);HEADB[SHF-8:SHF]=(14,10,28);HEADB[:, :4]=(8,6,18)
# ------------------------------------------------ his head from the side
SD=ld('side');SSK=pal_(SD['skin']['im'],'060a20 0c1438 142254 1e3474 2e4c98 4470b8 6c9cd4 a0ccec',.80);SO=dil(SD['skin']['m'])&~SD['skin']['m'];SBG=bgd('05040f 0a0820 140f38 221a54 382a74 52409a',4,(150,190,130))
STY,STX=[int(q.mean()) for q in np.nonzero(SD['stem']['m']&(X_>112))]
def headside(t,dream=1.,glow=0.,lk=0.,dim=1.):
    im=SBG.copy();dust(im,t,30,(110,100,200));m=SD['skin']['m'];im[m]=SSK[m];im[SO]=(120,170,250);k=SD['cord']['m'];im[dil(k)]=(10,8,24);im[k]=(SD['cord']['im'][k]*(.45 if glow else .7)).astype(np.uint8)
    cv2.line(im,(STX+2,STY+24),(int(np.nonzero(k)[1][np.nonzero(k)[0]==np.nonzero(k)[0].min()].mean()),int(np.nonzero(k)[0].min())+3),(140,120,60),7)
    B=SD['brain'];im[dil(B['m'])]=(10,6,20);im[B['m']]=B['im'][B['m']]
    if dream>0:storm(im,B['m']&~SD['stem']['m'],t,B['im'],dream)
    s=SD['stem']['m'];im[dil(s)]=(20,6,14);im[s]=SD['stem']['im'][s]
    if glow>0:
        g=np.hypot(X_-STX,Y_-STY);z=(g<46)&(BT<glow*(.55+.2*math.sin(t*12))*(1-g/50));im[z]=np.clip(im[z]*.4+np.array([255,70,80])*.65,0,255).astype(np.uint8)
        for r in(0,.5):q=(t*1.4+r)%1;cv2.circle(im,(STX,STY),int(16+34*q),(255,120,120),1)
    if lk>0:leak(im,t,146,110,lk)
    return im[:, ::-1].copy()
# ------------------------------------------------ the brake
LV=ld('lever');CL_=SD['close'];BX_,BY_=86,350
def _lbg():
    im=bgd('05040f 0a0820 140f38 221a54 382a74 52409a',14,(210,330,130));r=np.random.default_rng(9)
    for i in range(70):
        x,y=r.uniform(-20,W+20),r.uniform(120,H);a=r.uniform(0,6.28);p=bez([(x,y),(x+30*math.cos(a),y+30*math.sin(a)),(x+70*math.cos(a+.7),y+70*math.sin(a+.7))],10).astype(np.int32);cv2.polylines(im,[p],False,(44,34,92) if i%2 else (28,20,62),1+i%2)
    a=np.zeros((H,W,3),np.uint8);m=np.zeros((H,W),bool);s=np.zeros((H,W),bool);M_=CL_['m']&(np.arange(H)[:,None]<232);dx,dy=-26,-42     # medulla ends over the cables
    ys,xs=np.nonzero(M_);k=(xs+dx>=0)&(xs+dx<W)&(ys+dy>=0);ys,xs=ys[k],xs[k];a[ys+dy,xs+dx]=CL_['im'][ys,xs];m[ys+dy,xs+dx]=1;s[ys+dy,xs+dx]=CL_['st'][ys,xs];return im,a,m,s
LBG,LBA,LBM,LBS=_lbg()
CB=[bez([(80+i*2.6,176),(78+i*6,214),(BX_-21+i*7,280),(BX_-21+i*7,BY_)],24) for i in range(7)];CB2=[bez([(BX_-21+i*7,BY_),(BX_-21+i*7,400),(BX_-34+i*11,464),(BX_-52+i*17,540)],24) for i in range(7)]
CB3=[bez([(BX_+(i-3)*4.6,250),(BX_+(i-3)*3.9,290),(BX_+(i-3)*3.9,BY_),(BX_+(i-3)*3.9,350)],10) for i in range(7)]
W1=bez([(78,150),(20,186),(16,250),(18,330),(24,420),(40,530)],50);W2=bez([(96,140),(150,168),(210,150),(262,100),(310,86)],40)
def brakes(t,k,stress=0.,dream=1.,warm=0.,free=True):
    """k 1 = brake on. stress shakes the lever"""
    im=LBG.copy();dust(im,t,26,(110,100,200));kk=cl(k-.05*stress*(.5+.5*math.sin(t*37)));i=int(round(kk*9));d=LV[i];on=k>.5;g=d['gap']/ (400/2.42)
    pin=ss(k,.4,1.)
    if free:wire(im,W1,True,t,CYA,.8,4,n=4);wire(im,W2,True,t,CYA,.9,4,n=3)
    sq=lambda P,y0=BY_:np.stack([BX_+(P[:,0]-BX_)*(1-.36*pin*np.exp(-((P[:,1]-y0)/42)**2)),P[:,1]],1)
    for j in range(7):
        p=sq(CB2[j]);wire(im,p,not on,t,GOL,1.5,4,ph=j*.27,n=2)
    for j in range(7):
        p=sq(CB[j]);wire(im,p,True,t,GOL,1.5,4,ph=j*.31,n=2)
    a=LBA;im[dil(LBM)]=(10,6,20);im[LBM]=a[LBM]
    if dream>0:storm(im,LBM&~LBS,t,a,dream)
    im[LBS]=np.clip(a[LBS]*np.array([1.05,.92,.80]),0,255).astype(np.uint8)
    # what the brake holds back piles up above the jaws
    if on:
        r=np.random.default_rng(int(t*24))
        for j in range(12):x,y=BX_+r.uniform(-22,22),BY_-44+r.uniform(-14,8);cv2.line(im,(int(x),int(y)),(int(x+r.uniform(-9,9)),int(y-r.uniform(2,14))),GOL if j%2 else (255,120,80),1)
    s=.92;x=BX_-(d['cx'][0]-170)*s;y=BY_-(d['cx'][1]-200)*s;sh=stress*1.4*math.sin(t*61);z=dil(d['m']);put(im,np.zeros_like(d['im']),z,x+5,y+7,s,0,.55);put(im,np.zeros_like(d['im'])+np.array([10,6,18],np.uint8),z,x+sh,y,s);put(im,d['im'],d['m'],x+sh,y,s)
    im=im[:, ::-1].copy()
    # lamp plates on the arc
    for tx,ty,nm,col,lit in((W-BX_-42,178,'ON',REDc,on),(W-BX_-150,178,'OFF',GRc,not on)):
        w=34 if nm=='ON' else 46;cv2.rectangle(im,(tx-w//2,ty-13),(tx+w//2,ty+13),(8,8,18),-1);cv2.rectangle(im,(tx-w//2+1,ty-12),(tx+w//2-1,ty+12),tuple(int(q*(.42 if lit else .10)) for q in col),-1);cv2.rectangle(im,(tx-w//2,ty-13),(tx+w//2,ty+13),(160,172,190),1);txt(im,(tx+1,ty),nm,VT(32),(255,250,236) if lit else (96,98,124),'mm')
    tx,ty=W-1-(x+(d['tip'][0]-170)*s+sh),y+(d['tip'][1]-200)*s
    if on and int(t*5)%2==0:
        z=np.hypot(X_-(W-1-BX_),Y_-BY_);q=(z<60)&(BT<.32*(1-z/60));im[q]=np.clip(im[q]*.5+np.array([255,60,70])*.5,0,255).astype(np.uint8)
    if warm>0:im=np.clip(im*(1+np.array([.30,.18,-.05])*warm),0,255).astype(np.uint8)
    return im,(tx,ty)
def split(a,b,ya,yb,h=238):
    o=np.zeros_like(a);o[:h]=a[ya:ya+h];o[h:]=b[yb:yb+VH-h] if yb+VH-h<=VH else np.concatenate([b[yb:],b[-1:].repeat(yb+VH-h-VH,0)]);o[h-2:h+1]=(236,226,200);o[h+1:h+4]=(12,10,20);return o
# ------------------------------------------------ little things
def tick(v,q,x,y,r=26):
    if q<=0:return
    r=int(r*min(1,q/.12)*(1+.25*max(0,1-q/.3)));cv2.circle(v,(x+2,y+3),r,(8,8,16),-1);cv2.circle(v,(x,y),r,(30,150,96),-1);cv2.circle(v,(x,y),r,(240,250,236),2);k=cl((q-.1)/.15);p=np.array([(-.42,.02),(-.1,.34),(.46,-.32)])*r+np.array([x,y]);n=p.astype(int)
    if k>0:cv2.line(v,tuple(n[0]),tuple(n[1]),(255,255,246),5)
    if k>.5:cv2.line(v,tuple(n[1]),tuple(n[2]),(255,255,246),5)
def clock(v,x,y,r,mn):
    cv2.circle(v,(x+3,y+4),r+4,(6,6,14),-1);cv2.circle(v,(x,y),r+4,(18,16,30),-1);cv2.circle(v,(x,y),r+2,(150,164,172),-1);cv2.circle(v,(x,y),r-2,(238,230,210),-1)
    a=(mn%1)*2*math.pi;cv2.ellipse(v,(x,y),(int(r*.66),)*2,-90,0,math.degrees(a) if mn<1 else 360,(250,196,130),-1)
    if mn>1:cv2.ellipse(v,(x,y),(int(r*.66),)*2,-90,0,math.degrees(a),(240,130,100),-1)
    for i in range(12):b=i*math.pi/6;cv2.line(v,(int(x+r*.76*math.sin(b)),int(y-r*.76*math.cos(b))),(int(x+r*.88*math.sin(b)),int(y-r*.88*math.cos(b))),(60,52,66),2 if i%3==0 else 1)
    cv2.line(v,(x,y),(int(x+r*.8*math.sin(a)),int(y-r*.8*math.cos(a))),(224,40,56),3);cv2.circle(v,(x,y),4,(22,18,30),-1)
def wavebox(v,t,amp,col,x0=26,y0=88,w=218,h=54,name=''):
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,12);v[y0-1:y0+h+1,x0-1:x0+w+1]=(150,164,172);v[y0:y0+h,x0:x0+w]=(8,14,28);v[y0:y0+h:9,x0:x0+w]=(16,30,52);v[y0:y0+h,x0:x0+w:12]=(16,30,52)
    p=np.array([(x0+i,int(np.clip(y0+h/2+4-amp(t-(w-i)/90.),y0+3,y0+h-3))) for i in range(w)],np.int32);cv2.polylines(v,[p],False,tuple(int(q*.4) for q in col),4);cv2.polylines(v,[p],False,col,2);txt(v,(x0+6,y0+3),name,SK,(150,190,220))
# dream bubble: he plays football
PIT=ramp(np.clip(.42+.08*((X_//26)%2)+.05*noise(H,W,2,3)-.0007*(Y_-200),0,.99),hx('0c3a1c 145a28 1e7c34 34a044 60c45c a0e488'),.9)
_sk=ramp(np.clip(.25+.7*(Y_-60)/220,0,.99),hx('2a58c0 4a8ce0 7cc0f4 b8e8fc fff4d0'),.9);PIT[Y_<232]=_sk[Y_<232];PIT[230:233]=(240,250,240)
for _x in range(178,300,12):cv2.line(PIT,(_x,140),(_x,250),(220,232,240),1)
for _y in range(142,250,12):cv2.line(PIT,(176,_y),(300,_y),(220,232,240),1)
cv2.rectangle(PIT,(172,136),(177,262),(250,250,250),-1);cv2.rectangle(PIT,(172,132),(300,138),(250,250,250),-1)
def ball(im,x,y,r,a):
    _b(im,x,y,r,hx('4a4a5e 8a8aa0 c0c0cc e8e8ec ffffff'),(14,14,24))
    for i in range(5):b=a+i*1.2566;cv2.circle(im,(int(x+r*.62*math.cos(b)),int(y+r*.62*math.sin(b))),max(1,int(r*.24)),(30,28,46),-1)
    cv2.circle(im,(int(x),int(y)),max(1,int(r*.28)),(30,28,46),-1)
def manof(d):n=list(d['names']);return d['m']&np.isin(d['pid'],[i for i,q in enumerate(n) if q[:2]=='h_'])
AMN=[dil(manof(d))&d['m'] for d in ACT];ABR=[np.clip(d['night'].astype(float)*np.array([1.75,1.65,1.12])+8,0,255).astype(np.uint8) for d in ACT]
def dreamball(t,q):
    """picture inside the bubble; q time since start"""
    im=PIT.copy();p=(q*1.05)%1.3;i=8+int(cl(p/.62)*4) if p<.62 else 12+int(cl((p-.62)/.5)*3)
    kx=150;put(im,np.zeros_like(ABR[i]),dil(AMN[i]),138,268,.68);put(im,ABR[i],AMN[i],138,268,.68);bx,by=(178,276) if p<.40 else (178+(p-.40)*230,276-(p-.40)*260+200*(p-.40)**2);ball(im,bx,by,max(4,10-7*max(0,p-.4)),p*14);return im
def bubble(v,src,x,y,r,t,tail):
    for j,(a,b) in enumerate(((.18,5),(.45,8),(.75,12))):
        px,py=int(lp(tail[0],x,a*.75)),int(lp(tail[1],y+r,a));cv2.circle(v,(px,py),int(b*min(1,r/80))+2,(14,8,30),-1);cv2.circle(v,(px,py),int(b*min(1,r/80)),(236,226,255),-1)
    a=np.arctan2(_yy-y,_xx-x);R=r+3.5*np.sin(a*7+t*2)+2*np.sin(a*4-t*3);d=np.hypot(_xx-x,_yy-y);v[d<R+4]=(14,8,30);k=d<R+2;v[k]=(236,226,255);k=d<R-2;v[k]=src[k]
PILL=None
def pillow():
    im=np.zeros((70,110,3),np.uint8);y,x=np.mgrid[0:70,0:110].astype(float);q=np.abs((x-55)/48)**3+np.abs((y-35)/26)**3;m=q<1;v=.62-.004*(x-55)-.007*(y-35)+.09*np.sin(x*.22+y*.15)+.05*noise(70,110,6,3)-.2*q*.6;im[:]=ramp(np.clip(v,0,.99),hx('1c2050 343c80 5464ac 8094cc b0c2e4 dce6f6 ffffff'),.9);im[(q>.88)&m]=(20,18,48);return im,m
PILL=pillow()
def ecgw(T,k):return 9*math.sin(T*(9+k*4))*math.sin(T*2.3+k)+5*math.sin(T*(23+k*7)+k)
# ------------------------------------------------ frames
def hand(im,t,k,x=150,y=196,sc=1.25):
    d=HND[int(round(cl(k)*8))];m=d['m'];z=dil(m);put(im,np.zeros_like(d['im'])+np.array([12,12,44],np.uint8),z,x+9,y+12,sc,0,.62);put(im,np.zeros_like(d['im'])+np.array([18,8,24],np.uint8),z,x,y,sc);put(im,d['im'],m,x,y,sc)
HND=ld('hand')
def _handbg():
    b=ld('bust')[0];a=np.clip(noise(H,W,30,3)*.12+.52+.13*np.sin(X_*.035+Y_*.05+2*noise(H,W,40,5))+.07*np.sin(X_*.11-Y_*.07+1.5*noise(H,W,24,6))-.0004*(Y_-250)+.03*noise(H,W,1.2,8),0,.99);return ramp(a,hx('101a50 1c2c74 304a9c 4e6cc0 7c98dc b0c4f0 dce6fc'),.9)
HBG=_handbg()
def handim(t,k,mode='night',strain=0.):
    im=HBG.copy() if mode=='night' else np.clip(HBG*np.array([1.5,1.3,.95]),0,255).astype(np.uint8);jx=strain*.8*math.sin(t*70);hand(im,t,k,150+jx,190)
    # pyjama cuff
    g=np.array([(44,-14),(152,-14),(176,76),(140,88),(102,84)],float);p=np.array([150,190])+(g-150)*1.25+np.array([jx,0]);kf=np.zeros((H,W),np.uint8);cv2.fillPoly(kf,[p.astype(np.int32)],1);kf=kf>0;v=.62-.002*(X_-150)+.12*np.sin(Y_*.25+X_*.03)*.5-.25*np.clip((X_-190)/40,0,1);q=ramp(np.clip(v,0,.99),hx('0a2a2a 1e605a 2e8074 449c8c 62b8a4 86d0ba aae2ce'),.9);r=ramp(np.clip(v,0,.99),hx('4c1420 74202c 9a303a bc484c d6686a e88e8c'),.9);im[kf]=q[kf];st=kf&(((X_+Y_*.12)%24)<7);im[st]=r[st];cv2.polylines(im,[p.astype(np.int32)],True,(12,10,30),2)
    if mode=='night':im=np.clip(im*np.array([.70,.70,.98]),0,255).astype(np.uint8)
    dust(im,t,18,(150,160,230));return im
def fwd(t,a,b):return cl((t-a)/(b-a))
def bustn(t,mode='night',br=1.,sh=0.,**k):
    m=BUST[int(round((.5-.5*math.cos(t*2.2))*2*br))];im=facei(m,mode,**k);return im
def fogweight(im,t,k):
    """the heavy feeling: a slab of leftover dream on his chest"""
    y0=lp(-120,302,ss(k,0,1)**.7);e=((np.abs(X_-150)/(104+5*np.sin(Y_*.09+t*3)))**4+(np.abs(Y_-y0-6*0)/(62+5*np.sin(X_*.07-t*2.4)))**4);m=e<1;l=.34+.22*PN+.16*np.sin(X_*.05+Y_*.07+t*2)-.0022*(Y_-y0)-.0012*(X_-150);q=ramp(np.clip(l,0,.99),hx('08040f 150a28 281548 45246e 6c3c9c 9a62c4'),.9);sd=((np.abs(X_-158)/112)**4+(np.abs(Y_-y0-20)/66)**4<1)&(BT<.6);im[sd]=(im[sd]*.4).astype(np.uint8);im[m]=q[m];im[(e>.86)&m]=(150,110,220);im[(e>.93)&m]=(14,6,26)
    r=np.random.default_rng(3)
    for i in range(16):
        x=r.uniform(56,244);p=(t*r.uniform(.4,.9)+r.uniform())%1;y=y0+56+26*p;cv2.circle(im,(int(x),int(y)),int(5*(1-p))+1,(69,36,110),-1)
    for i in range(3):    # arrows down
        x=100+i*50;y=int(y0-12+7*math.sin(t*6));p=np.array([(x-6,y-16),(x+6,y-16),(x+6,y+2),(x+14,y+2),(x,y+18),(x-14,y+2),(x-6,y+2)],np.int32);cv2.fillPoly(im,[p],(236,214,255));cv2.polylines(im,[p],True,(20,8,34),1)
def leads(v,p,t):
    pts=[(-30,872,(224,60,70)),(28,874,(60,150,230)),(-62,836,(240,180,50)),(62,836,(70,200,130)),(-52,800,(180,110,230)),(52,800,(240,130,60)),(-10,700,(80,210,220)),(14,698,(230,230,230))]
    for i,(x,y,col) in enumerate(pts):
        X,Y=FACE.px(x,y);a=p(X,Y);s=-1 if x<0 else 1;q=bez([a,(a[0]+s*26,a[1]-24),(135+s*(100+i*3),a[1]-70),(135+s*(80+i*7),-10)],20).astype(np.int32);cv2.polylines(v,[q],False,(12,10,20),4);cv2.polylines(v,[q],False,col,2)
        cv2.circle(v,a,8,(14,12,22),-1);cv2.circle(v,a,7,(236,232,220),-1);cv2.circle(v,a,4,col,-1);cv2.circle(v,(a[0]-1,a[1]-2),1,(255,255,255),-1)
def psg(v,t,y0=300,h=112):
    x0,w=12,VW-24;v[y0+3:y0+h+3,x0+3:x0+w+3]=(8,8,16);v[y0-2:y0+h+2,x0-2:x0+w+2]=(170,182,196);v[y0:y0+h,x0:x0+w]=(8,18,30);v[y0:y0+h,x0:x0+w:14]=(16,38,56);v[y0:y0+h:14,x0:x0+w]=(16,38,56)
    for k,(nm,col) in enumerate((('BRAIN',(255,214,110)),('EYES',CYA),('CHIN MUSCLE',(255,120,130)))):
        y=y0+22+k*36;q=[]
        for i in range(w-4):
            T=t-(w-4-i)/80;z=ecgw(T,k) if k==0 else (12*math.tanh(3*math.sin(T*5))*(math.sin(T*1.7)>-.2) if k==1 else 1.2*math.sin(T*60));q.append((x0+2+i,int(np.clip(y-z*.75,y0+2,y0+h-3))))
        cv2.polylines(v,[np.array(q,np.int32)],False,col,1);txt(v,(x0+4,y-19),nm,SK,(170,200,220))
def lbl(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,c[a]+.04 if isinstance(a,str) else a,(c[b]-.05 if isinstance(b,str) else b),s1,s2,ptr,acc,y)
def frame(t):
    if t<c['night']:
        if t<c['see']:
            o=0 if t<.13 else 1.35*ss(t,.13,.20);dx,dy=shake(t-.14,5);g=(0,0) if t<.3 else dart(t+1.);im=facei(FACE,'night',open=(o,o),pup=(3.0,3.0),gaze=g,brow=.9*(o>0),mouth=0.);dust(im,t,18);v,p=view(im,150+dx,lp(236,226,ss(t,0,.8))+dy,lp(1.34,1.42,ss(t,.1,.9)));flash(v,t-.13) if t<.22 else None
            LB(v,t,.06,c['see']-.05,"YOU'RE AWAKE",'',None,GOLD)
        elif t<c['why']:
            q=t-c['see'];im=pov(t);v,p=view(im,*keys(t,[(c['see'],(140,250,1.13)),(c['see']+.3,(122,240,1.18)),(c['see']+.75,(172,236,1.22)),(c['why'],(150,240,1.18))]));lids(v,.62+.38*ss(q,0,.25)-(.8*math.exp(-((q-.62)/.05)**2)));lbl(v,t,'see','why','YOU CAN SEE','YOUR ROOM',None,BLU)
        else:
            a=c['why'];m=a+.62
            if t<m:im=handim(t,0,strain=1);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(m,(150,274,1.24))]))
            else:im=facei(FACE,'night',open=(1.35,1.35),pup=(3.0,3.0),gaze=dart(t+1),brow=1.,pain=.4);dust(im,t,18);v,p=view(im,150+.7*math.sin(t*50),lp(232,226,fwd(t,m,c['night'])),lp(1.12,1.24,fwd(t,m,c['night'])))
            lbl(v,t,'why','night',"SO WHY CAN'T",'YOU MOVE?')
    elif t<c['brain']:
        a=c['night'];im=lying(t);dust(im,t,18);v,p=view(im,*keys(t,[(a,(130,262,1.12)),(c['brain'],(126,258,1.2))]));k=ss(t,a+.10,a+.42);h=p(84,236);src=dreamball(t,t-a);S_,_=view(src,160,210,1.12)
        if k>0:
            o=np.zeros_like(v);A=np.float32([[.92,0,132-135*.92],[0,.92,136-240*.92]]);S2=cv2.warpAffine(S_,A,(VW,VH),flags=0);bubble(v,S2,134,126,int(98*k),t,h)
        lbl(v,t,'night','brain','EVERY NIGHT','YOU DREAM',None,GOLD)
    elif t<c['didnt']:
        a=c['brain'];fr=0 if t<c['sw']+.35 else lp(90,500,fwd(t,c['sw']+.35,c['off']+.30));im=bodymap(t,fr,eyes=True);
        if 90<fr<505:
            z=(np.abs(Y_-fr-SHF)<4)&SKS;im[z]=(255,90,100);z=(np.abs(Y_-fr-SHF)<16)&SKS&(BT<.4);im[z]=(255,150,140)
        v,p=view(im,*keys(t,[(a,(150,196,1.75)),(a+.55,(150,204,1.62)),(c['sw']+.2,(150,250,1.12)),(c['didnt'],(150,256,1.12))]));lbl(v,t,'brain','sw','YOUR BRAIN DOES','A STRANGE THING',None,GOLD);lbl(v,t,'sw','has','IT SWITCHES','YOUR BODY OFF');lbl(v,t,'has','didnt','IT HAS TO','',None,RED)
        hud(v,t,0,fr<300,tb=c['sw']+.35+.5*(c['off']-.05-c['sw']),t0=c['brain']+.35)
    elif t<c['brake']:
        a=c['didnt'];k0=c['act']+.04;q=t-a
        if t<k0-.10:i=int(cl(fwd(t,a+.08,k0-.12),0,.999)*8)
        else:i=8+int(cl(fwd(t,k0-.10,k0+.52),0,.999)*8)
        d=ACT[i];im=d['night'].copy();hit=k0+.16;u=t-hit;dust(im,t,18)
        if u<0:
            if t>k0-.35:put(im,PILL[0],PILL[1],196,296,.42,-10)
        else:
            s=.42+1.9*u;x=196+150*u*0-90*u;y=296-330*u+190*u*u;put(im,np.zeros_like(PILL[0]),PILL[1],x+5,y+7,s,u*420,.5);put(im,PILL[0],PILL[1],x,y,s,u*420)
            r=np.random.default_rng(6)
            for j in range(26):
                an=r.uniform(-2.6,.2);sp=r.uniform(40,190);X,Y=196+sp*math.cos(an)*u,290+sp*math.sin(an)*u+60*u*u;rr=t*6+j;cv2.line(im,(int(X),int(Y)),(int(X+5*math.cos(rr)),int(Y+3*math.sin(rr))),(230,238,255),2)
        dx,dy=shake(u,7);v,p=view(im,*[z+(dx,dy,0)[j] for j,z in enumerate(keys(t,[(a,(124,300,1.3)),(k0-.5,(150,240,1.14)),(k0,(162,226,1.22)),(c['brake'],(160,220,1.3))]))]);lbl(v,t,'didnt','act','IF IT DIDN\'T',"YOU'D GET UP",None,GOLD);lbl(v,t,'act','brake','AND ACT OUT','THE DREAM')
    elif t<c['eyes']:
        a=c['brake'];b=c['down'];hit=b+.28
        if t<b:im=headside(t,1,glow=ss(t,a+.2,a+.5));z=fwd(t,a,b);v,p=view(im,lp(150,W-STX-4,z**2),lp(230,STY+4,z**2),lp(1.12,2.6,z**2.2));lbl(v,t,'brake','down','THERE IS','A BRAKE',p(W-1-STX,STY))
        else:
            k=0 if t<hit-.1 else fwd(t,hit-.1,hit) if t<hit else 1-.06*math.exp(-(t-hit)*9)*abs(math.cos((t-hit)*40));im,tp=brakes(t,k);dx,dy=shake(t-hit,7);kv=keys(t,[(b,(170,196,1.5)),(hit,(150,254,1.14)),(c['eyes'],(152,258,1.18))]);v,p=view(im,kv[0]+dx,kv[1]+dy,kv[2]);lbl(v,t,'down','eyes','DOWN HERE IN','THE BRAINSTEM',None,RED,384)
        hud(v,t,0,0,t0=c['brake']+.1)
    elif t<c['wake']:
        a=c['eyes'];b=c['musc']
        if t<b:
            gx=4.2*math.tanh(2.5*math.sin(t*8.5));im=facei(FACE,'night',open=(0.,0.),brow=.1);
            for sd in(-1,1):    # the eye rolling under the shut lid
                X,Y=FACE.px(36.5*sd+gx,807);d=np.hypot((X_-X)/8.6,(Y_-Y)/6.4);z=(d<1)&(BT<.75*(1-d)+.15);im[z]=np.clip(im[z].astype(int)+np.array([44,52,60]),0,255).astype(np.uint8);z=(np.abs(d-1.05)<.09)&(BT<.7);im[z]=(im[z]*.62).astype(np.uint8)
                x0,y0=FACE.px(36.5*sd,808);[cv2.ellipse(im,(int(x0),int(y0)),(28,19),0,g_-24,g_+24,cc,w_) for w_,cc in((5,(8,14,30)),(2,CYA)) for g_ in(40,140,220,320)]
                yy=int(y0+33);xx=int(x0+gx*3.2);[cv2.line(im,(xx-s*9,yy),(xx-s*2,yy-5*e),CYA,2) for s in(-1,1) for e in(-1,1)] if False else None
            v,p=view(im,150,226,lp(1.45,1.62,fwd(t,a,b)));lbl(v,t,'eyes','musc','ONLY YOUR EYES','ARE FREE',None,CY,340)
        else:
            im=bodymap(t,999);v,p=view(im,150,lp(226,216,fwd(t,b,b+.6)),lp(1.4,1.62,ss(t,b,b+.5)));lbl(v,t,'musc','wake','AND THE MUSCLE','THAT BREATHES',p(122,PT['phrL'][-1][1]+SHF+5),CY)
        hud(v,t,0,0)
    elif t<c['ton']:
        a=c['wake'];f=a+.42;s=c['same']
        if t<s:
            o=0 if t<f else 1.1*ss(t,f,f+.12);k=1-ss(t,f,f+.22);im=facei(FACE,'day',open=(o,o),smile=.4*(t>f+.2),brow=.3);A_,_=view(im,150,214,1.30);im,tp=brakes(t,k,dream=1-ss(t,f,f+.2),warm=1.);B_,p=view(im,152,252,1.12);v=split(A_,B_,112,148);q=t-f
            if 0<=q<.3:r=int(20+300*q);cv2.circle(v,(135,239),r,(255,244,190),3)
            lbl(v,t,'wake','comes','NORMALLY','YOU WAKE UP',None,GOLD,400);lbl(v,t,'comes','same','AND THE BRAKE','COMES OFF',None,GRN,400);hud(v,t,t>=f,t>=f,f,f)
        else:
            i=int(cl(fwd(t,s,s+.62),0,.999)*8);im=WAKE[i]['day'].copy();dust(im,t,24,(255,240,190));v,p=view(im,*keys(t,[(s,(126,262,1.2)),(c['ton'],(134,254,1.3))]));lbl(v,t,'same','ton','AT THE','SAME MOMENT',None,GRN);hud(v,t,1,1)
    elif t<c['room']:
        a=c['ton'];m=c['mind']+.42
        if t<c['still']:
            o=0 if t<m else 1.35*ss(t,m,m+.08);im=facei(FACE,'night',open=(o,o),pup=(3.,3.),gaze=(0,0) if t<m+.25 else dart(t),brow=.8*(t>m));A_,_=view(im,150,214,1.30);im,tp=brakes(t,1.,stress=1. if t>m else 0);B_,p=view(im,152,252,1.12);v=split(A_,B_,112,148);
            if 0<=t-m<.10:v[:236]=np.clip(v[:236].astype(int)+90,0,255).astype(np.uint8)
            lbl(v,t,'ton','mind','BUT TONIGHT...','',None,BLU,400);lbl(v,t,'mind','still','YOUR MIND','WOKE UP FIRST',None,GOLD,400);hud(v,t,t>=m,0,tm=m)
        elif t<c['dream']:
            im,tp=brakes(t,1.,stress=1.6);dx,dy=1.2*math.sin(t*50),math.cos(t*43);v,p=view(im,*[z+(dx,dy,0)[j] for j,z in enumerate(keys(t,[(c['still'],(152,256,1.14)),(c['dream'],(164,262,1.26))]))]);lbl(v,t,'still','dream','THE BRAKE IS','STILL ON',None,RED,384);hud(v,t,1,0,tb=c['stillon']);edge(v,(200,30,50)) if int(t*6)%2 else None
        else:
            im=headside(t,1,lk=lp(.5,1.3,fwd(t,c['dream'],c['room'])));v,p=view(im,*keys(t,[(c['dream'],(146,200,1.3)),(c['room'],(140,220,1.12))]));lbl(v,t,'dream','room',"THE DREAM",'IS STILL PLAYING',None,GOLD);hud(v,t,1,0)
    elif t<c['chest']:
        a=c['room'];s=c['some'];k=ss(t,s+.05,c['someone']+.45);im=pov(t,k);leak(im,t,232,300,ss(t,a+.2,s)*.9,30,130) if t<s+.6 else None
        v,p=view(im,*keys(t,[(a,(122,240,1.13)),(s,(140,232,1.16)),(c['someone']+.5,(196,200,1.5)),(c['chest'],(200,196,1.62))]));lids(v,.9 if t<s else 1.);lbl(v,t,'room','some','SO YOU SEE','THE ROOM',None,BLU);lbl(v,t,'some','chest','AND SOMEONE','IS STANDING IN IT');hud(v,t,1,0)
    elif t<c['ghost']:
        if t<c['scr']:
            a=c['chest'];im=bustn(t,open=(1.3,1.3),pup=(3.,3.),gaze=(0,-2.5),brow=1.,pain=.5);fogweight(im,t,fwd(t,a-.05,a+.32));dx,dy=shake(t-a-.30,6);v,p=view(im,150+dx,248+dy,1.14);lbl(v,t,'chest','scr','YOUR CHEST','FEELS HEAVY',None,RED)
        else:
            a=c['scr'];im=facei(FACE,'night',open=(1.4,1.4),pup=(3.2,3.2),gaze=(.6*math.sin(t*20),0),brow=1.,pain=.9,mouth=.0);im=np.roll(im,int(round(math.sin(t*66))),1);v,p=view(im,150,lp(250,262,fwd(t,a,c['ghost'])),lp(1.16,1.34,fwd(t,a,c['ghost'])));wavebox(v,t,lambda T:.6*math.sin(T*40),REDc,y0=290,name='YOUR VOICE');lbl(v,t,'scr','noth','YOU TRY','TO SCREAM');lbl(v,t,'noth','ghost','NOTHING','')
        hud(v,t,1,0)
    elif t<c['stroke']:
        a=c['ghost'];g=c['g2'];im=pov(t,1.,ss(t,g+.10,g+.22),ss(t,g+.10,c['stroke']-.16)*1.45);v,p=view(im,200,196,lp(1.62,1.5,fwd(t,a,c['stroke'])));b=card(v,t-a-.04,"IT'S A","GHOST",330);cross(v,t-g,*b);hud(v,t,1,0)
    elif t<c['minute']:
        if t<c['br']:
            a=c['stroke'];im=facei(FACE,'night',open=(1.2,1.2),pup=(2.6,2.6),gaze=dart(t,.7),brow=.6);dust(im,t,18);v,p=view(im,150,214,1.22);b=card(v,t-a-.04,"IT'S A","STROKE",330);cross(v,t-c['s2'],*b);hud(v,t,1,0)
        else:
            a=c['br'];im=bodymap(t,999,dream=.35);v,p=view(im,150,lp(230,222,ss(t,a,a+.5)),lp(1.4,1.56,ss(t,a,a+.5)));wavebox(v,t,lambda T:17*math.sin(T*2.2-1.57),GRc,y0=296,name='BREATHING');lbl(v,t,'br','minute','YOU ARE','BREATHING',None,GRN);hud(v,t,1,0)
    elif t<c['once']:
        a=c['minute'];f=c['lets']+.12;k=1 if t<f else 1-ss(t,f,f+.22);im,tp=brakes(t,k,stress=.8 if t<f else 0,dream=1-ss(t,a,f));dx,dy=shake(t-f-.16,6);v,p=view(im,152+dx,256+dy,1.14);clock(v,103,103,26,lp(.05,1.9,fwd(t,a,f)));lbl(v,t,'minute','lets','IN A MINUTE','OR TWO',None,GOLD,384);lbl(v,t,'lets','once','IT LETS GO','',None,GRN,384);hud(v,t,1,t>=f+.1,tb=f+.1)
    elif t<c['but']:
        a=c['once'];h=c['harm']+.05
        if t<c['harm']:im=handim(t,abs(math.sin((t-a-.05)*8)));v,p=view(im,*keys(t,[(a,(150,268,1.2)),(c['harm'],(150,276,1.28))]))
        else:im=bustn(t,'lamp',open=(1.,1.) if not .12<(t-h)<.26 else (.1,.1),smile=.55,brow=.2);dust(im,t,18,(255,230,180));v,p=view(im,150,lp(214,206,fwd(t,h,c['but'])),1.18)
        lbl(v,t,'once','harm','NOW AND THEN','',None,GRN);lbl(v,t,'harm','but',"IT'S HARMLESS",'',None,GRN);tick(v,t-h,214,250) if t>c['harm'] else None;hud(v,t,1,1)
    elif t<c['knees']:
        a=c['but'];n=a+.42;i=0 if t<n else 1 if t<n+.12 else 2+int(round(1-math.cos((t-n)*2.4)));im=DESK[i]['day'].copy();dust(im,t,22,(255,244,200));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(n+.2,(132,236,1.4)),(c['knees'],(130,232,1.55))]))
        if t>n+.3:
            for j in range(3):q=((t-n)*.8+j/3)%1;txt(v,(p(140,200)[0]+int(36*q+8*math.sin(q*9)),p(140,200)[1]-int(100*q)),'Z',VT(48 if q>.5 else 32),(255,255,240),'mm',(30,40,60))
        lbl(v,t,'but','day','BUT IF YOU ALSO','FALL ASLEEP',None,GOLD);lbl(v,t,'day','knees','IN THE','DAYTIME',None,GOLD)
    elif t<c['test']:
        a=c['knees'];g=c['give'];
        if t<g:i=(0,1,2,1)[int((t-a)*11)%4]
        else:i=3+int(cl(fwd(t,g,g+.62),0,.999)*8)
        im=BUCK[i]['day'].copy();dust(im,t,22,(255,244,200));dx,dy=shake(t-g-.55,6);v,p=view(im,*[z+(dx,dy,0)[j] for j,z in enumerate(keys(t,[(a,(130,210,1.3)),(g,(134,230,1.2)),(g+.6,(136,300,1.24)),(c['test'],(136,296,1.4))]))])
        for j in range(5):
            q=(t-a-.02-j*.12)/.7
            if 0<q<1 and t<g+.45:x,y=p(118,86);txt(v,(int(x+(-62,58,-30,70,10)[j]*(.5+q)),int(y-24-46*q+(0,18,-16,-6,8)[j])),'HA',VT(48 if j%2 else 32),(255,236,130),'mm',(60,24,20))
        lbl(v,t,'knees','laugh','OR YOUR KNEES','GIVE WAY');lbl(v,t,'laugh','test','WHEN YOU','LAUGH',None,GOLD)
    elif t<c['aw2']:
        a=c['test'];im=facei(FACE,'lamp',open=(0.,0.));v,p=view(im,150,lp(236,228,fwd(t,a,c['aw2'])),1.16);leads(v,p,t);psg(v,t,232,112);lbl(v,t,'test','narc','GET TESTED','',None,GRN);lbl(v,t,'narc','aw2','FOR','NARCOLEPSY',None,GRN)
    else:
        a=c['aw2'];b=c['give2'];d=c['coming'];f=d+.16;e=d+.72
        if t<b:im=facei(FACE,'night',open=(1.25,1.25),pup=(2.8,2.8),gaze=dart(t),brow=.7);dust(im,t,18);v,p=view(im,150,226,lp(1.2,1.3,fwd(t,a,b)));lbl(v,t,'aw2','give2',"YOU'RE AWAKE",'',None,GOLD);hud(v,t,1,0)
        elif t<e:
            k=0 if t<f else abs(math.sin((t-f)*7.5));im=handim(t,k,strain=.6*(t<f));v,p=view(im,*keys(t,[(b,(150,264,1.12)),(d,(150,274,1.24)),(e,(150,280,1.32))]))
            if t>f:
                X,Y=HND[int(round(k*8))]['tip'];x,y=p(150+(X-150)*1.25,190+(Y-150)*1.25);[cv2.line(v,(int(x+15*math.cos(w)),int(y+15*math.sin(w))),(int(x+(22+5*k)*math.cos(w)),int(y+(22+5*k)*math.sin(w))),(255,244,170),2) for w in np.linspace(.3,2.84,5)]
            lbl(v,t,'give2','coming','GIVE YOUR BODY','A MINUTE',None,GOLD);lbl(v,t,'coming',e-.03,"IT'S COMING",'',None,GRN);hud(v,t,1,t>=f,tb=f)
        else:
            q=fwd(t,e+.12,DUR-.10);o=lp(1.,0,ss(q,0,.8));im=facei(FACE,'night',open=(o,o),pup=(2.4,2.4),smile=.3*(1-q));dust(im,t-DUR,18);v,p=view(im,150,lp(226,236,q),lp(1.26,1.34,q));hud(v,t,o>.1,1)
    return cuts(v,t,c,['see','why','night','brain','didnt','brake','down','eyes','musc','wake','same','ton','still','dream','room','chest','scr','ghost','stroke','br','minute','once','harm','but','knees','test','aw2','give2',c['coming']+.72])
if __name__=='__main__':main('sleeppar',frame,DUR,sys.argv)
