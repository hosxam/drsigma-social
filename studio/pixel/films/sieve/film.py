import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sieve']
from props import *
import kit
C,DUR=cues('sieve',dict(arm=('his arm',0,-.62),why=('so why',0,-.08),burned=('he was',0,-.08),chest=('chest',0,-.08),legs=('both legs',0,-.06),go=('go into',0,-.08),small=('smallest',0,-.02),wall=('the wall',0,-.08),flat=('flat cells',0,-.05),tiles=('fitted',0,-.06),alarm=('the burn',0,-.08),sends=('an alarm',0,-.12),apart=('and the',0,-.06),pull=('pull apart',0,-.10),now=('now the',0,-.08),out=('slips out',0,-.05),tissue=('into the',0,-.05),swell=('he swells',0,-.08),run=('and his',0,-.08),pour=('youre pouring',0,-.10),sieve=('a sieve',0,-.02),faster=('so do',0,-.08),care=('careful',0,-.08),little=('too little',0,-.08),organs=('organs',0,-.06),much=('too much',0,-.08),floods=('it floods',0,-.05),lungs=('and his lungs',0,-.10),steer=('so what',0,-.08),notbp=('not the',0,-.08),late=('that falls',0,-.05),look=('look under',0,-.08),bag=('urine bag',0,-.12),kid=('kidneys',0,-.10),when=('when blood',0,-.08),adult=('in an',0,-.08),half=('half a',0,-.06),kilo=('for every',0,-.06),hour=('every hour',0,-.06),less=('less than',0,-.10),up=('turn the',0,-.06),more=('a lot',0,-.10),down=('turn it',0,-.06),stare=('dont stare',0,-.10),watch=('watch what',0,-.10)),tail=1.0)
c=C
cam=lambda im,t,ks,sh=(0,0):(lambda K:view(im,K[0]+sh[0],K[1]+sh[1],K[2]))(keys(t,ks))
FC=dict(open=(.82,.82),pup=(2.2,2.2),brow=.5,pain=.45,mouth=.18,pale=.25)
def fc(t,**k):
    p=t%2.6;b=1-.95*max(0,1-abs(p-.55)/.13);d=dict(FC);d.update(k);o=round(d['open'][0]*b*12)/12;d['open']=(o,o);d['gaze']=(round(1.6*math.sin(t*1.1)*2)/2,-1.);d['mouth']=round((d['mouth']+.05*math.sin(t*2.4))*20)/20;return d
# ---------------------------------------------------------------- score: drip against vessels
def vess(t):return float(np.interp(t,[0,c['pull'],c['now'],c['tissue'],c['run'],c['pour']-.1],[1,1,.93,.74,.52,.24]))
def bars(v,t,t0,ves):
    y=int(lp(-60,24,ss(t,t0,t0+.18)));h=42
    if y<-h:return
    for x,w,n,l,col in((8,96,'DRIP',1.,(96,190,240)),(110,152,'IN VESSELS',ves,(96,226,150) if ves>.7 else (244,180,60) if ves>.45 else (244,84,70))):
        a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(5,8,12);v[max(0,y-1):y+h+1,x-1:x+w+1]=(120,146,152) if n!='IN VESSELS' or ves>.45 or int(t*7)%2 else (255,210,190);v[a:y+h,x:x+w]=(8,22,28)
        if y>0:
            txt(v,(x+7,y+1),n,VT(32),(226,240,240));L=w-14;v[y+28:y+37,x+7:x+7+L]=(28,44,52);e=int(L*l);v[y+28:y+37,x+7:x+7+e]=col;v[y+28:y+30,x+7:x+7+e]=tuple(min(255,q+60) for q in col)
            if n=='DRIP':
                for i in range(0,L,14):q=x+7+int((i+t*70)%L);v[y+31:y+35,q:q+4]=(230,248,255)
def chip(v,x,y,s,on=1.,col=(70,230,150),w=None):
    w=w or len(s)*13+14;x,y=int(x),int(y);v[y+3:y+33,x+3:x+w+3]=(5,8,12);v[y-1:y+31,x-1:x+w+1]=col if on>.5 else (90,110,116);v[y:y+30,x:x+w]=(8,26,28) if on<=.5 else tuple(int(q*.24) for q in col);txt(v,(x+w//2+1,y+15),s,VT(32),(240,255,246) if on>.5 else (120,140,144),'mm');return w
def arrow(v,x,y,dx,dy,col,s=1.):
    a=math.atan2(dy,dx);L=math.hypot(dx,dy);R=np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]);P=np.array([(0,-4),(L-11,-4),(L-11,-10),(L,0),(L-11,10),(L-11,4),(0,4)])@R+[x,y];cv2.fillPoly(v,[np.round((P)).astype(np.int32)],col);cv2.polylines(v,[np.round(P).astype(np.int32)],True,OL,2)
# ---------------------------------------------------------------- bed scenes
def glow_(im,x,y,rx,ry,t,k,ph=0.):
    """orange pulse on the clean dressings only"""
    l=im.max(-1).astype(int);s=l-im.min(-1);w=(l>118)&(s<78)&(im[...,0]>=im[...,2]);d=np.hypot((X_-x)/rx,(Y_-y)/ry)
    m=w&(d<1)&(BT<k*(.50+.45*np.sin(d*7-t*9+ph)));im[m]=np.clip(im[m]*np.array([1.,.62,.34])+np.array([40,14,0]),0,255).astype(np.uint8)
def bed(n,t,y0=None):
    f=BED[n]['F'];i=[0,1,2,1][int(t*2.2)%4];im=f[i%len(f)]
    return im.copy() if y0 is None else im[int(y0):int(y0)+H].copy()
PW=BED['wide']['pt'];PL=BED['low']['pt']
def wide(t,chest=0,legs=0):
    im=bed('wide',t)
    if chest:glow_(im,*PW['chest'],48,44,t,chest)
    if legs:glow_(im,PW['legL'][0]-12,PW['legL'][1]-14,66,56,t,legs,1.);glow_(im,PW['legR'][0]-6,PW['legR'][1]-4,56,44,t,legs,1.)
    x,y=PW['cham'];p=(t*3)%1;im[int(y-4+9*p):int(y-1+9*p),int(x)-1:int(x)+1]=(240,250,255);return im
# ---------------------------------------------------------------- organs
OR=ld('org');HX,HY=OR['heart']
def bodybg():
    a,m=OR['body'];im=np.zeros((H,W,3),np.uint8);im[:]=(NIGHT*.55).astype(np.uint8);l=lum(a);c_=ramp(np.clip(.10+.62*l,0,.99),hx('061420 0a2030 103044 18445c 245c74 3a7c90'),.9);im[m]=c_[m];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(120,214,230);return im
BGO=bodybg();_hs=[]
for a,m in HB[::3]:
    s=.36;_hs.append((cv2.resize(a,None,fx=s,fy=s,interpolation=0),cv2.resize(m.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0))
def orgfr(t,dim=0.,water=0.):
    im=BGO.copy();z=im.copy()
    for n in('gut','lung','liv'):a,m=OR[n];z[m]=a[m]
    if water>0:
        lm=OR['lung'][1];y0,y1=226,92;top=lp(y0,y1,water)+2*np.sin(X_*.16+t*6);w=lm&(Y_>top);c_=ramp(np.clip(.52+.05*noise(H,W,4,3)-(Y_-top)*.0022+.10*np.sin(X_*.35),0,.99),WAT,.9);k=w&(BT<.86);z[k]=(z[k]*.22+c_[k]*.78).astype(np.uint8);z[lm&(np.abs(Y_-top)<1.3)]=(236,250,255);r=np.random.default_rng(2)
        for i in range(26):
            x,y=r.uniform(68,238),y0-((t*r.uniform(26,60)+r.uniform(0,130))%(y0-y1));xi,yi=int(x),int(y)
            if lm[yi,xi] and y>top[yi,xi]+3:cv2.circle(z,(xi,yi),1+i%3,(226,246,255),1)
    a,m=_hs[int((t*(1.6+.9*dim)%1)*len(_hs))%len(_hs)];ys,xs=np.nonzero(m);put(z,a,m,HX+4-(xs.mean()-m.shape[1]/2),HY+12-(ys.mean()-m.shape[0]/2))
    k=(z!=im).any(-1)
    if dim>0:
        fl=dim*(1 if dim>.9 or int(t*16)%3 else .6);g=lum(z)[...,None]*255*np.array([.40,.46,.56])+np.array([6,10,18]);z=np.where((BT<fl)[...,None],g,z*(1-.25*dim)).astype(np.uint8)
    im[k]=z[k]
    return im
# ---------------------------------------------------------------- pressure and urine traces
def monfr(t,t0):
    im=(NIGHT*.8).astype(np.uint8);x0,y0,x1,y1=44,118,256,392;rr_(im,x0-10,y0-12,x1+10,y1+30,10,hx('20242e 363c48 525a66 707a86 909aa4 aeb6be c8ced4 eef0f2'),.62-.0009*(Y_-y0)+.02*noise(H,W,2,3));im[y0:y1,x0:x1]=(5,20,24);im[y0:y1:14,x0:x1]=(10,40,42);im[y0:y1,x0:x1:14]=(10,40,42)
    n=x1-x0;q=cl((t-t0)/(c['look']-t0-.12));e=max(4,int(n*q));u=np.arange(e)/n
    pr=y0+84+66*np.clip((u-.74)/.24,0,1)**1.4+3.5*np.sin(np.arange(e)*.55);ur=y0+176+70*np.clip((u-.10)/.34,0,1)**.8+1.*np.sin(np.arange(e)*.2)
    for yy,col in((pr,(240,96,96)),(ur,(250,200,70))):
        P=[np.stack([x0+np.arange(e),yy],1).astype(np.int32)];cv2.polylines(im,P,False,tuple(int(k*.35) for k in col),7);cv2.polylines(im,P,False,col,3);cv2.circle(im,tuple(int(k) for k in P[0][-1]),5,(255,255,240),-1)
    txt(im,(x0+8,y0+34),'PRESSURE',VT(32),(250,130,124));txt(im,(x0+8,y0+142),'URINE',VT(32),(250,206,90));return im
# ---------------------------------------------------------------- kidney
_kg=None
def kidfr(t,bl):
    a,m,m2=KD[0];im=a.copy();m2=m2|((X_<60)&(Y_>248)&(Y_<268)&(a[...,0]>120)&(a[...,1]<110));k=m2&~((BT<bl));g=lum(a)[...,None]*255*np.array([.62,.58,.66])+np.array([10,10,18]);im[k]=g[k].astype(np.uint8)
    A=np.array([(-10,258),(20,258),(50,258),(74,257),(96,246)],float);r=np.random.default_rng(3)
    if bl>.05:
        for i in range(12):
            u=((i/12+t*.85)%1);q=u*3.999;j=int(q);x,y=A[j]*(1-q%1)+A[min(4,j+1)]*(q%1);cell(im,x,y,5.5,i*50+t*80,.7)
        for i in range(30):                               # fanning out into the cortex
            an=r.uniform(-1.9,1.25);p=(t*.75+r.random())%1;x=112+p*112*math.cos(an);y=254+p*150*math.sin(an)
            if m2[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))] and r.random()<bl and not m[int(y),int(x)]:cell(im,x,y,4.,i*30,.75)
    U=np.array([(150,232),(120,262),(96,285),(66,306),(52,350),(51,430),(51,530)],float)
    if bl>.3:
        for i in range(9):
            u=(t*.55+i/9)%1;q=u*5.999;j=int(q);x,y=U[j]*(1-q%1)+U[j+1]*(q%1);drop(im,x,y,5,URI,1.)
    return im
# ---------------------------------------------------------------- split screen: in / out
def split(t,f,wh,l,rate,hand=1.,ok=None):
    a,_=view(drip(t,f,wh,hand),166,262,1.16);b,_=view(meter(t,l,rate,1.,ok),150,300,1.16);v=a.copy();a2=a[:,28:160] if 0 else a[:,40:172];b2=b[:,50:186];v[:,:132]=a2[:, :132];v[:,134:]=b2[:, :136];v[:,130:136]=OL;v[:,132:134]=(226,236,232);return v
def lev(t):return float(np.interp(t,[c['adult'],c['half'],c['less'],c['less']+.25,c['up']+.15,c['more']-.05,c['more']+.38,c['down']+.1,c['stare']-.18,DUR],[.06,.50,.50,.17,.17,.50,.80,.80,.50,.50]))
def whl(t):return float(np.interp(t,[c['less'],c['up'],c['up']+.42,c['more']+.3,c['down'],c['down']+.42],[.40,.40,.92,.92,.92,.42]))
def inout(v,t,a,k):
    y=int(lp(-40,24,ss(t,a,a+.15)))
    if y>0:chip(v,40,y,'IN',k==0,(90,190,240),52);chip(v,178,y,'OUT',k!=0,(250,200,70),52)
# ================================================================ film
def f0(t):
    if t<c['arm']:                                        # the wheel opens: a solid stream
        q=(t-.16)/.10;f=0 if q<0 else 1.;im=drip(t,f,None,None,ph=.42);dx,dy=shake(t-.17,7);v,p=cam(im,t,[(0,(150,172,1.86)),(.17,(150,172,1.86)),(.24,(150,176,1.70)),(c['arm'],(150,214,1.50))],(dx,dy))
        LB(v,t,.06,c['why']-.05,'LITRES RUNNING','INTO HIS ARM',None,BLU);return v
    if t<c['why']:                                        # into his arm; the vein lies down flat
        a=c['arm'];im=handfr(t,1-ss(t,a+.22,a+.75));v,p=cam(im,t,[(a,(168,200,1.52)),(c['why'],(152,232,1.84))]);LB(v,t,.06,c['why']-.05,'LITRES RUNNING','INTO HIS ARM',None,BLU);return v
    if t<c['burned']:
        a=c['why'];im=faceim(t,**fc(t+.2));v,p=cam(im,t,[(a,(150,240,1.28)),(a+.55,(150,262,1.5)),(c['burned'],(150,284,2.05))]);LB(v,t,a+.02,c['burned']-.05,'SO WHY IS HE','DRYING OUT?',None,RED,366);return v
    if t<c['go']:
        a=c['burned'];k1=ss(t,c['chest'],c['chest']+.12);k2=ss(t,c['legs'],c['legs']+.12);im=wide(t,k1,k2);v,p=cam(im,t,[(a,(150,250,1.11)),(c['chest']-.05,(150,262,1.16)),(c['chest']+.22,(140,274,1.72)),(c['legs']-.02,(150,284,1.66)),(c['legs']+.25,(196,340,1.66)),(c['go'],(200,342,1.72))])
        LB(v,t,a+.03,c['chest']-.06,'BURNED','AN HOUR AGO',None,(236,110,40));LB(v,t,c['chest'],c['legs']-.03,'CHEST','',None,(236,110,40));LB(v,t,c['legs'],c['go']-.04,'AND BOTH LEGS','',None,(236,110,40));return v
    if t<c['wall']:                                       # dive in
        a=c['go'];b=a+.42
        if t<b:im=handfr(t,.12);v,p=cam(im,t,[(a,(151,300,1.7)),(b,(151,318,5.2))])
        else:im=netfr(t);v,p=cam(im,t,[(b,(160,150,1.12)),(b+.5,(168,236,1.5)),(c['wall'],(163,356,4.6))])
        LB(v,t,a+.03,c['wall']-.05,'HIS SMALLEST','VESSELS',None,(230,90,80));return v
    if t<c['alarm']:                                      # the wall
        a=c['wall'];im,R=cap(t,0);v,p=cam(im,t,[(a,(150,250,1.12)),(c['flat'],(96,250,1.9)),(c['tiles'],(100,240,1.95)),(c['tiles']+.5,(150,250,1.32)),(c['alarm'],(150,250,1.22))])
        LB(v,t,a+.03,c['tiles']-.05,'THE WALL IS A ROW','OF FLAT CELLS',p(87,215) if t>c['flat']+.1 else None,(236,120,96));LB(v,t,c['tiles'],c['alarm']-.05,'FITTED TOGETHER','LIKE TILES',None,(236,120,96));return v
    if t<c['swell']:
        a=c['alarm'];b=c['sends']-.12
        if t<b:                                           # the burn under the dressing calls
            im=wide(t,1,.6);x,y=PW['chest']
            for i in range(3):
                q=((t-a)*1.9+i/3)%1;cv2.ellipse(im,(int(x),int(y)),(int(12+90*q),int(10+74*q)),0,0,360,OL,4);cv2.ellipse(im,(int(x),int(y)),(int(12+90*q),int(10+74*q)),0,0,360,(255,150,50),2)
            v,p=cam(im,t,[(a,(140,268,1.6)),(b,(136,268,2.1))]);LB(v,t,a+.02,b-.02,'THE BURN','',None,(236,110,40));return v
        g=6*ss(t,c['pull']-.12,c['pull']+.62);g=math.floor(g*1.001);s=g if t<c['now'] else 6+5*ss(t,c['out'],c['swell']+.2);lk=ss(t,c['pull']+.35,c['out'])
        im,R=cap(t,s,lk,b-.12 if t<c['now']+1. else None);j=1.6*math.sin(t*60)*(c['pull']-.12<t<c['pull']+.6)
        v,p=cam(im,t,[(b,(136,250,1.14)),(c['apart'],(128,250,1.36)),(c['pull'],(118,246,1.62)),(c['now'],(114,246,1.66)),(c['out'],(92,250,1.62)),(c['tissue']+.1,(120,250,1.24)),(c['swell'],(150,250,1.14))],(j,0));bars(v,t,c['now']-.35,vess(t))
        LB(v,t,b+.03,c['apart']-.04,'SENDS OUT','AN ALARM',None,(236,110,40));LB(v,t,c['apart'],c['now']-.06,'THE TILES','PULL APART');LB(v,t,c['now'],c['out']-.04,'THE WATERY PART','OF HIS BLOOD',None,GOLD);LB(v,t,c['out'],c['swell']-.05,'SLIPS OUT','INTO THE TISSUE',None,GOLD);return v
    if t<c['run']:                                        # he swells
        a=c['swell'];k=ss(t,a+.05,a+.72);k=round(k*10)/10;im=faceim(t,k,**fc(t+1.4,open=(lp(.82,.34,k),)*2));v,p=cam(im,t,[(a,(150,262,1.34)),(c['run'],(150,262,1.44))]);bars(v,t,a-1,vess(t));LB(v,t,a+.02,c['run']-.03,'HE SWELLS UP','',None,GOLD);return v
    if t<c['pour']:
        a=c['run'];s=lp(10,14,ss(t,a,a+.75));im,R=cap(t,s,.55,None,ss(t,a,a+.8));v,p=cam(im,t,[(a,(150,250,1.14)),(c['pour'],(150,250,1.42))]);bars(v,t,a-1,vess(t));LB(v,t,a+.02,c['pour']-.03,'HIS VESSELS','RUN EMPTY')
        if int(t*5)%2==0:edge(v,(224,50,50))
        return v
    if t<c['faster']:                                     # the sieve
        a=c['pour'];im=sievefr(t,t-a+.12);v,p=cam(im,t,[(a,(140,190,1.55)),(c['sieve']-.1,(140,262,1.14)),(c['faster'],(140,268,1.20))]);LB(v,t,a+.02,c['faster']-.05,'POURING WATER','INTO A SIEVE',None,BLU,384);return v
    if t<c['little']:                                     # faster? careful
        a=c['faster'];b=c['care'];w=lp(.40,1.,ss(t,a+.25,b-.25)) if t<b else lp(1.,.66,ss(t,b+.05,b+.4));f=lp(.35,1.,ss(t,a+.25,b-.3)) if t<b else lp(1,.6,ss(t,b+.05,b+.4));dx,dy=shake(t-b,5);v,p=cam(drip(t,f,w,1.),t,[(a,(166,262,1.12)),(b,(166,268,1.26)),(c['little'],(166,266,1.22))],(dx,dy))
        LB(v,t,a+.02,b-.05,'JUST POUR FASTER?','',None,BLU,384);LB(v,t,b,c['little']-.03,'CAREFUL','',None,RED,384);return v
    if t<c['steer']:
        a=c['little'];b=c['much'];g=c['lungs']-.25
        if t<b:
            d=round(ss(t,a+.25,c['organs']+.45)*.92*12)/12;v,p=cam(orgfr(t,d),t,[(a,(150,210,1.12)),(b,(152,226,1.36))]);LB(v,t,a+.02,b-.05,'TOO LITTLE','HIS ORGANS STARVE');return v
        if t<g:im,R=cap(t,15,.9,None,0);v,p=cam(im,t,[(b,(200,250,1.2)),(g,(236,262,1.75))]);LB(v,t,b+.02,g-.04,'TOO MUCH','FLOODS TISSUE',None,BLU);return v
        v,p=cam(orgfr(t,0,.12+.72*ss(t,g,c['lungs']+.75)),t,[(g,(152,180,1.5)),(c['steer'],(152,170,1.72))]);LB(v,t,g+.02,c['steer']-.03,'AND HIS LUNGS','',None,BLU)
        return v
    if t<c['look']:                                       # not the pressure
        a=c['steer'];b=c['notbp'];l=c['late']
        if t<l-.0:
            v,p=cam(wide(t),t,[(a,(150,236,1.12)),(b,(130,240,1.30)),(l,(126,240,1.34))]);LB(v,t,a+.02,b-.05,'WHAT DO YOU','STEER BY?',None,GRN,384)
            if t>b-.42:z=card(v,t-b+.42,'WAIT FOR','LOW PRESSURE',300 if t>=b else 290 if 0 else 250);cross(v,t-b-.06,*z)
            return v
        v,p=cam(monfr(t,l-.55),t,[(l,(150,262,1.12)),(c['look'],(150,262,1.12))]);LB(v,t,l+.02,c['look']-.03,'THAT FALLS LATE','',None,RED,384);return v
    if t<c['kid']:                                        # down, under the bed
        a=c['look'];b=c['bag']
        y0=lp(0,360,ss(t,a+.05,b));im=bed('low',t,y0);v,p=cam(im,t,[(a,(150,250,1.12)),(b-.1,(150,260,1.14)),(b+.25,(PL['bag'][0],PL['bag'][1]-372,1.95)),(c['kid'],(PL['bag'][0],PL['bag'][1]-366,2.15))]);LB(v,t,a+.02,b-.05,'LOOK UNDER','THE BED',None,GOLD,40);LB(v,t,b,c['kid']-.04,'THE URINE BAG','',None,GOLD);return v
    if t<c['adult']:
        a=c['kid'];b=c['when'];k=round(ss(t,b-.05,b+.38)*10)/10;v,p=cam(kidfr(t,k),t,[(a,(140,262,1.12)),(b,(134,262,1.22)),(c['adult'],(128,268,1.30))]);LB(v,t,a+.02,b-.05,'KIDNEYS ONLY','MAKE URINE',None,GOLD);LB(v,t,b,c['adult']-.05,'WHEN BLOOD','IS REACHING THEM');return v
    if t<c['less']:                                       # the line
        a=c['adult'];l=lev(t);ln=ss(t,c['half']-.12,c['half']+.12);v,p=cam(meter(t,l,2.6 if t<c['half'] else 1.15,ln),t,[(a,(150,300,1.45)),(c['half'],(150,296,1.24)),(c['less'],(150,290,1.18))])
        LB(v,t,a+.02,c['half']-.05,'IN AN ADULT','',None,GRN,40)
        for s,k,x,w in(('0.5 ML','half',12,92),('PER KILO','kilo',108,118),('PER HOUR','hour',108,118)):
            if t>c[k]:
                y=int(lp(-40,28 if k!='hour' else 64,ss(t,c[k],c[k]+.14)))
                if y>1:chip(v,x+(18 if 1 else 0),y,s,1,(70,230,150),w)
        return v
    if t<c['stare']:
        a=c['less'];up=c['up'];m=c['more'];d=c['down'];w=whl(t);f=lp(.10,.98,cl((w-.4)/.5));v=split(t,f,w,lev(t),float(np.interp(t,[a,a+.2,up+.2,m,d+.2,c['stare']],[1.,.35,1.9,2.4,1.2,1.1])));inout(v,t,a-.3,1 if t<up or m<=t<d else 0)
        if up+.02<t<m-.05:arrow(v,30,330,0,-54+6*math.sin(t*12),(90,220,250))
        if d+.02<t:arrow(v,30,270,0,54+6*math.sin(t*12),(90,220,250))
        LB(v,t,a+.02,up-.04,'LESS THAN THAT?','',None,GOLD,384);LB(v,t,up,m-.05,'TURN THE DRIP UP','',None,BLU,384);LB(v,t,m,d-.04,'A LOT MORE?','',None,GOLD,384);LB(v,t,d,c['stare']-.05,'TURN IT DOWN','',None,BLU,384);return v
    if t<c['watch']:
        a=c['stare'];v,p=cam(drip(t,.35,.42,None),t,[(a,(150,220,1.4)),(c['watch'],(150,196,1.62))]);LB(v,t,a+.02,c['watch']-.05,"DON'T STARE AT",'WHAT GOES IN',None,BLU);return v
    e=DUR-.40
    if t<e:
        a=c['watch'];v,p=cam(meter(t,.5,1.15,1.,1),t,[(a,(150,250,1.5)),(a+.5,(150,262,1.34)),(e-.12,(150,240,1.5)),(e,(150,172,1.86))]);LB(v,t,a+.02,e-.02,'WATCH WHAT','COMES OUT',None,GOLD);return v
    q=(t-e)/.40;im=drip(0,0,None,None,ph=.42);v,p=view(im,150,172,1.86);x,y=p(150,CHY0+9)   # gold drop turns clear: the drip again
    k=BM[:VH,:VW]<1-ss(q,.1,.95);b=v[...,2].astype(int)-v[...,0];u=np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y)<26;z=u&k&(b>25)&(np.arange(VH)[:,None]>p(150,CHY0+6)[1]);v[z]=URI[np.clip((v[z].max(-1)//40).astype(int),1,6)];return v
CUT=['arm','why','burned','go','wall','alarm','swell','run','pour','faster','little','much','steer','late','look','kid','adult','less','stare','watch']
def frame(t):
    v=f0(t).copy();return cuts(v,t,C,CUT+[C['go']+.42,C['sends']-.12,C['lungs']-.25,DUR-.40])
if __name__=='__main__':main('sieve',frame,DUR,sys.argv)
