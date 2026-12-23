"""Pyloric stenosis: the stuck gate. A five-week-old who vomits across the room and wants more."""
import sys;sys.path[:0]=['/home/claude/px/vid/stuckgate','/home/claude/px']
from scen import *
C,DUR=cues('stuckgate',dict(throws=('he throws',0,-.06),across=('right across',0,-.06),why=('so why',0,-.08),scream=('screaming',0,-.05),bug=('it isnt',0,-.06),starv=('hes starving',0,-.08),sto=('heres his',0,-.10),gate=('and heres',0,-.06),ring=('its a',0,-.08),him=('and in',0,-.06),thick=('so thick',0,-.05),almost=('almost nothing',0,-.08),sqz=('the stomach',0,-.10),wont=('the gate',1,-.06),so=('so the',0,-.08),only=('the only',0,-.10),look=('look at',0,-.10),milk=('its milk',0,-.05),never=('never green',0,-.06),bile=('bile joins',0,-.10),past=('past the',0,-.06),green=('green would',0,-.08),reflux=('reflux',0,-.08),spill=('a baby',0,-.08),fires=('this one',0,-.08),us=('do an',0,-.10),meas=('measure',0,-.08),wait=('and then',0,-.08),every=('every time',0,-.10),acid=('acid',0,-.05),blood=('his blood',0,-.10),drift=('drifted',0,-.08),oper=('operate',0,-.10),forget=('forget',0,-.06),fluids=('fluids first',0,-.10),right=('when the',0,-.06),surg=('a surgeon',0,-.10),split=('splits',0,-.02),open=('and the',0,-.08),falls=('falls',0,-.05),day=('within a',0,-.10),drink=('drinking',0,-.10),soon=('and soon',0,-.10),stays=('stays',0,-.05)),tail=1.05)
c=C
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
MO_=(127,334)                                   # the mouth, in the room
J1=(-.07,.52,MO_,WALL,34);J2=(c['throws']+.12,.75,MO_,(WALL[0]+4,WALL[1]-22),40);J3=(c['across']+.02,.62,MO_,(WALL[0]-2,WALL[1]+14),44)
MB_=(116,240)                                    # the mouth, close
def redge(v,t,k=1.):
    if int(t*5)%2==0 and k>.5:edge(v,(224,40,40))
def heave(t,j,pre=.18):return ss(t,j[0]-pre,j[0])*(1-ss(t,j[0]+j[1],j[0]+j[1]+.25))
def wv(L,t,r=.95):return L[int(((t*r)%1)*len(L))]
def closejet(t,t0,dur,tgt=(-60,258),hp=15,sz=2.2,fl=.20):
    im=LAP.copy();h=ss(t,t0-.12,t0)*(1-ss(t,t0+dur,t0+dur+.2));baby(im,'sideB',1 if h>.5 else 0 if h>.1 else 3,t,48+2*math.sin(t*40)*h,0,.004,rot=3*h);jet(im,t,t0,dur,MB_,tgt,hp,fl,110,sz);return im
def thru(t):return keys(t,[(0,(.95,)),(c['almost']-.1,(.95,)),(c['almost']+.45,(.05,)),(c['falls']-.05,(.05,)),(c['falls']+.7,(1.,)),(99,(1.,))])[0]
def ph(t):return keys(t,[(0,(.5,)),(c['drift'],(.5,)),(c['oper']-.1,(.93,)),(c['fluids']+.25,(.93,)),(c['right']+.42,(.5,)),(99,(.5,))])[0]
def frame(t):
    t=float(t)
    if t<c['why']:                                          # ------------ across the room
        st_=.35*ss(t,.10,.5)+.35*ss(t,J2[0]+.24,J2[0]+.9)+.3*ss(t,J3[0]+.24,J3[0]+.8);pk_=max(heave(t,j) for j in(J1,J2,J3));im=scene(t,pk_,1 if pk_>.05 else 0,st_,1.,.9,0,(-.5,-.05),jets=(J1,J2,J3))
        hit=max([0]+[math.exp(-(t-j[0]-.26)*6) for j in(J1,J2,J3) if t>j[0]+.26]);dx,dy=2.5*hit*math.sin(t*70),2*hit*math.cos(t*61)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(129,322,1.20)),(.9,(129,320,1.22)),(c['throws'],(130,326,1.30)),(c['across'],(120,318,1.22)),(c['across']+.4,(108,316,1.40)),(c['why'],(84,308,1.72))]),(dx,dy,0))])
        lb(v,t,.03,c['throws'],'5 WEEKS OLD','',None,GOLD);lb(v,t,c['throws'],c['across'],'HE THROWS UP','EVERY FEED');lb(v,t,c['across'],c['why'],'RIGHT ACROSS','THE ROOM')
    elif t<c['bug']+.0:                                     # ------------ so why is he screaming for more
        a=c['why'];im=LAP.copy();s=t>c['scream']-.05;k='cry' if s else 'want';i=int(t*10)%8 if s else int(t*4)%4;w=2*math.sin(t*34) if s else 0;baby(im,k,i,t,w,0);tears(im,t,152,150) if s else None;bottle(im,t,.92,lp(120,26,ss(t,a+.1,a+.5)),lp(80,-28,ss(t,a+.1,a+.5))+3*math.sin(t*5));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['scream'],(156,240,1.22)),(c['bug'],(154,206,1.62))]));lb(v,t,a+.02,c['bug'],'SO WHY IS HE','SCREAMING FOR MORE',None,GOLD)
    elif t<c['sto']:                                        # ------------ not a bug, starving
        a=c['bug'];b=c['starv']
        if t<b:im=LAP.copy();baby(im,'cry',int(t*10)%8,t,0,0);tears(im,t,152,150);v,p=view(im,*keys(t,[(a,(152,200,1.40)),(b,(152,204,1.5))]));B=card(v,t-a+.02,'A STOMACH','BUG?',276);cross(v,t-a-.30,*B)
        else:su=math.sin(t*15);im=LAP.copy();baby(im,'face',0,t,0,1.6*max(0,su));bottle(im,t,lp(.92,.55,cl((t-b)/.8)),-5+.6*su,-13+2*max(0,su));v,p=view(im,*keys(t,[(b,(156,262,1.18)),(c['sto'],(156,272,1.34))]));lb(v,t,b+.02,c['sto'],"HE'S STARVING",'',None,GOLD)
    elif t<c['ring']:                                       # ------------ his stomach, the gate
        a=c['sto'];b=a+.62;g=c['gate']
        if t<b:im=LAP.copy();baby(im,'wide',int(t*3)%4*2,t);windowed(im,1.*ss(t,a+.04,a+.32),t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.2,(150,274,1.2)),(b,(152,296,2.6))]));lb(v,t,a+.02,b,"HERE'S",'HIS STOMACH')
        else:
            st=SE['grow'][0];im=sect(t,st,lp(236,112,ss(t,b-.1,g-.05)),thr=2.);r=np.random.default_rng(3)
            if t<g:im2=im
            k=(st['lum']&(st['reg']==3)) if t<g-.1 else None
            if k is not None:q=k|(st['lum']&(st['reg']==0)&(np.abs(X-203)<7)&(Y<236));im[q]=np.roll(MT,int(t*260)%H,0)[q]
            v,p=view(im,*keys(t,[(b,(196,190,1.35)),(g-.1,(196,200,1.24)),(g+.55,(142,262,2.1)),(c['ring'],(136,268,2.5))]));lb(v,t,b,g,'FULL OF MILK','',None,BLU);lb(v,t,g+.02,c['ring'],'THE GATE','AT THE BOTTOM',p(*GP) if t>g+.45 else None,GOLD)
    elif t<c['almost']:                                     # ------------ the ring, end on, then it grows
        a=c['ring'];h=c['him'];th=ss(t,h+.35,c['almost']-.12);im=ring(t,th,.7 if th<.1 else 0);v,p=view(im,*keys(t,[(a,(150,232,1.75)),(a+.3,(150,240,1.45)),(h,(150,244,1.35)),(c['thick'],(150,246,1.22)),(c['almost'],(150,246,1.36))]));lb(v,t,a+.02,h,'A RING','OF MUSCLE',None,GOLD);lb(v,t,h,c['almost'],'IN HIM IT GREW','SO THICK' if t>c['thick']-.35 else '');
        if t>c['thick']:redge(v,t)
    elif t<c['sqz']:                                        # ------------ almost nothing
        a=c['almost'];im=sect(t,SE['grow'][7],114,thr=1.,glow=.8);v,p=view(im,*keys(t,[(a,(140,258,1.5)),(c['sqz'],(128,264,2.35))]));meter(v,t,a-.02,thru(t));lb(v,t,a+.02,c['sqz'],'ALMOST NOTHING','GETS THROUGH')
    elif t<c['only']:                                       # ------------ squeeze, shut, back up
        a=c['sqz'];w=c['wont'];s=c['so'];q=((t-a-.1)*1.25)
        if t<s:i=q%1 if q>0 else 0;st=SE['wave'][min(11,int(i*12))];im=sect(t,st,112+3*math.sin(t*9),thr=.8,sl=2.0,glow=.9 if i>.72 or t>w else 0.)
        else:u=ss(t,s+.08,s+.42);st=SE['ret'][min(2,int(u*3))];im=sect(t,st,lp(114,150,ss(t,s+.2,c['only'])),thr=.5,up=u,sl=3.)
        bump=math.exp(-((q%1-.86)/.05)**2) if t<s and q>0 else 0;v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(176,206,1.18)),(w-.1,(164,216,1.3)),(w+.35,(134,266,2.2)),(s,(136,264,2.3)),(s+.42,(186,140,1.55)),(c['only'],(190,110,1.8))]),(-2.5*bump,1*bump,0))]);meter(v,t,a-1,thru(t));lb(v,t,a+.02,w,'THE STOMACH','SQUEEZES',None,GOLD);lb(v,t,w,s,"THE GATE WON'T",'OPEN',p(*GP) if t>w+.35 else None);lb(v,t,s,c['only'],'SO THE MILK','GOES BACK UP',None,BLU)
        if w+.1<t<s:redge(v,t)
    elif t<c['look']:                                       # ------------ the only way left
        a=c['only'];im=closejet(t,a+.10,.92);dx,dy=shake(t-a-.1,4);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,232,1.12)),(c['look'],(140,230,1.22))]),(dx,dy,0))]);lb(v,t,a+.02,c['look'],'THE ONLY WAY','THAT IS LEFT')
    elif t<c['bile']:                                       # ------------ the colour
        a=c['look'];n=c['never'];s=ss(t,n-.12,n+.18);im=WOOD.copy();cx=lp(150,88,s);puddle(im,cx,230,lp(.62,1.05,ss(t,a+.18,a+.6))*lp(1,.88,s),t,MILKP);dropin(im,cx,230,t-a-.22,MILKP);dropin(im,cx,230,t-c['milk']-.25,MILKP)
        if s>0:puddle(im,lp(400,216,s),230,.88,t,GRP,2)
        v,p=view(im,*keys(t,[(a,(150,232,1.5)),(n-.12,(150,232,1.75)),(n+.2,(150,240,1.11)),(c['bile'],(150,240,1.13))]));lb(v,t,a+.02,c['milk'],'LOOK AT','THE COLOUR',None,BLU);lb(v,t,c['milk'],n,"IT'S MILK",'',None,BLU);lb(v,t,n,c['bile'],'NEVER GREEN','')
        if s>.5:x0,y0=p(162,186);x1,y1=p(268,274);cross(v,t-n-.24,x0,y0,x1-x0,y1-y0)
        if t>n+.35:x,y=p(88,230);P=np.array([(x-18,y),(x-5,y+13),(x+20,y-17)],np.int32);cv2.polylines(v,[P],False,(6,40,30),10);cv2.polylines(v,[P],False,(40,190,120),6)
    elif t<c['reflux']:                                     # ------------ bile joins past the gate
        a=c['bile'];b=c['past'];g=c['green']
        if t<g:im=sect(t,SE['wave'][min(11,int((t*.7%1)*12))],116,thr=.8,glow=.8 if t>b else 0);v,p=view(im,*keys(t,[(a,(104,380,1.9)),(b-.1,(96,384,2.0)),(b+.4,(112,320,1.62)),(g,(112,318,1.66))]));lb(v,t,a+.02,b,'BILE JOINS','FURTHER DOWN',p(70,397),LIME);lb(v,t,b,g,'PAST THE GATE','',p(*GP),GOLD)
        else:im=WOOD.copy();puddle(im,150,226,1.15,t,GRP,2);dropin(im,150,226,t-g-.30,GRP);v,p=view(im,*keys(t,[(g,(150,232,1.4)),(c['reflux'],(150,232,1.7))]));lb(v,t,g+.02,c['reflux'],'GREEN = ANOTHER','EMERGENCY');redge(v,t);x0,y0=p(92,176);x1,y1=p(208,276);cross(v,t-g-.72,x0,y0,x1-x0,y1-y0)
    elif t<c['fires']:                                      # ------------ reflux
        a=c['reflux'];s=c['spill']
        if t<s:im=LAP.copy();baby(im,'wide',bl(t)//2,t);v,p=view(im,*keys(t,[(a,(150,214,1.3)),(s,(150,210,1.42))]));card(v,t-a,"HE'S GOT",'REFLUX',276)
        else:im=np.roll(LAP,60,1)[...,[0,2,1]].copy();baby(im,'other',0 if bl(t)==0 else 1,t);dribble(im,t-c['spill']-.45);v,p=view(im,*keys(t,[(s,(150,240,1.2)),(c['fires'],(156,274,1.55))]));lb(v,t,s+.02,c['fires'],'A BABY WITH','REFLUX SPILLS',None,BLU)
    elif t<c['us']:                                         # ------------ this one fires
        a=c['fires'];im=closejet(t,a+.14,.8);dx,dy=shake(t-a-.14,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(148,232,1.14)),(c['us'],(138,230,1.24))]),(dx,dy,0))]);B=card(v,t-a+.4,"HE'S GOT",'REFLUX',296) if t<c['us'] else None;cross(v,t-a-.18,*B);lb(v,t,a+.02,c['us'],'THIS ONE FIRES','',None,RED,40)
    elif t<c['wait']:                                       # ------------ ultrasound
        a=c['us'];b=c['meas'];im=scan(t,ss(t,b,b+.3));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.4,(150,250,1.14)),(b+.3,(136,246,1.9)),(c['wait'],(134,246,2.1))]));lb(v,t,a+.02,b,'DO AN','ULTRASOUND',None,BLU);lb(v,t,b,c['wait'],'MEASURE','THAT MUSCLE',None,GOLD)
        if t>b+.05:calip(v,p,t-b-.05)
    elif t<c['every']:                                      # ------------ wait
        a=c['wait'];im=OPB.copy();k=ss(t,a,a+.18);blade(im,lp(190,122,k),lp(130,238,k)+1.5*math.sin(t*6));v,p=view(im,*keys(t,[(a,(140,250,1.35)),(c['every'],(140,250,1.5))]));x0,y0=p(98,190);x1,y1=p(206,282);cross(v,t-a-.32,x0,y0,x1-x0,y1-y0);lb(v,t,a+.02,c['every'],'AND THEN','WAIT',None,GOLD);redge(v,t)
    elif t<c['blood']:                                      # ------------ acid thrown away
        a=c['every'];ta=(t-a)%1.1;u=ss(ta,.05,.32)*(1-ss(ta,.86,1.05));im=sect(t,SE['ret'][min(2,int(u*3))],lp(122,150,u),thr=.5,up=u,sl=3.,acid=1.*ss(t,a+.05,a+.5));v,p=view(im,*keys(t,[(a,(186,170,1.25)),(c['acid'],(192,130,1.6)),(c['blood'],(192,120,1.75))]));lb(v,t,a+.02,c['acid']-.45,'EVERY TIME','HE VOMITS',None,BLU);lb(v,t,c['acid']-.45,c['blood'],'HE THROWS AWAY','ACID',None,GOLD)
    elif t<c['oper']:                                       # ------------ the blood drifts
        a=c['blood'];im=vessel(t,ss(t,c['drift'],c['oper']));v,p=view(im,*keys(t,[(a,(150,250,1.5)),(c['oper'],(150,270,1.2))]));gauge(v,t,a,ph(t));lb(v,t,a+.02,c['oper'],'HIS BLOOD DRIFTS','THE OTHER WAY',None,BLU)
    elif t<c['fluids']:                                     # ------------ he may forget to breathe
        a=c['oper'];f=c['forget'];im=theatre(t,0);k=1-ss(t,f-.2,f+.2);baby(im,'face',2,t,0,20,.010*k);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['fluids'],(150,250,1.42))]));breathp(v,t,a+.05,f+.25);lb(v,t,a+.02,f-.4,'OPERATE NOW?','',None,GOLD);lb(v,t,f-.4,c['fluids'],'HE MAY FORGET','TO BREATHE');
        if t>f+.2:redge(v,t)
    elif t<c['surg']:                                       # ------------ fluids first
        a=c['fluids'];b=c['right'];im=vessel(t,1-ss(t,a+.2,b+.45),150,1.) ;v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['surg'],(150,260,1.34))]));drip(v,t,t-a);gauge(v,t,a-1,ph(t));lb(v,t,a+.02,b,'FLUIDS FIRST','',None,BLU);lb(v,t,b,c['surg'],'WHEN THE BLOOD','IS RIGHT',None,GRN)
        if t>b+.38:g=(80,240,150);v[:, :5]=g;v[:,-5:]=g;v[:5]=g;v[-5:]=g
    elif t<c['open']:                                       # ------------ the operation
        a=c['surg'];s=c['split'];im=op(t,ss(t,a+.12,s+.12),ss(t,s+.18,s+.62),ss(t,a,a+.2));v,p=view(im,*keys(t,[(a,(146,250,1.18)),(s,(124,262,1.7)),(c['open'],(116,264,2.05))]));lb(v,t,a+.02,s,'A SURGEON','',None,GRN);lb(v,t,s,c['open'],'SPLITS','THE MUSCLE',None,GRN)
    elif t<c['day']:                                        # ------------ the gate falls open
        a=c['open'];f=c['falls'];k=ss(t,f-.05,f+.25);st=SE['grow'][7] if k<=0 else SE['op'][min(5,int(k*6))] if t<f+.3 else SE['owave'][min(8,int(((t-f-.3)*1.3%1)*9))];im=sect(t,st,lp(112,150,ss(t,f,c['day'])),thr=.8 if k<.4 else 2.,flow=ss(t,f+.1,f+.8) if t>f+.1 else 0.);v,p=view(im,*keys(t,[(a,(130,264,2.0)),(f+.2,(126,268,1.8)),(c['day'],(130,286,1.22))]));meter(v,t,a-.02,thru(t));lb(v,t,a+.02,c['day'],'THE GATE','FALLS OPEN',None,GRN)
        flash(v,t-f-.02) if 0<=t-f-.02<.07 else None
    elif t<c['soon']:                                       # ------------ drinking
        a=c['day'];su=math.sin(t*13);im=LAP.copy();baby(im,'face',0 if bl(t+.8)==0 else 2,t,0,1.6*max(0,su));bottle(im,t,lp(.85,.35,cl((t-a)/1.5)),-5+.6*su,-13+2*max(0,su));v,p=view(im,*keys(t,[(a,(156,256,1.14)),(c['soon'],(156,270,1.36))]));lb(v,t,a+.02,c['drink']-.12,'WITHIN A DAY','OR SO',None,BLU);lb(v,t,c['drink']-.12,c['soon'],"HE'S DRINKING",'',None,GRN)
    else:                                                   # ------------ it stays down ; back in the room
        a=c['soon'];im=scene(t,0.,1 if t>c['stays']+.5 else 0,0.,.85,.0,1.,(-.5,-.3),happy=True);v,p=view(im,*keys(t,[(a,(196,330,1.75)),(c['stays'],(180,322,1.55)),(DUR-.25,(129,322,1.20)),(DUR,(129,322,1.20))]));lb(v,t,a+.02,DUR-.10,'SOON IT','STAYS DOWN',None,GRN)
    return cuts(v,t,C,['why','starv','sto',c['sto']+.62,'ring','almost','sqz','only','look','bile','green','reflux','spill','fires','us','wait','every','blood','oper','fluids','surg','open','day','soon'])
if __name__=='__main__':main('stuckgate',frame,DUR,sys.argv)
