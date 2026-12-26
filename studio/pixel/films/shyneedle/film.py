import sys;sys.path.insert(0,'/home/claude/px/vid/shyneedle')
from scen import *
C,DUR=cues('shyneedle',dict(home=('at home on',0,-.10),which=('which one',0,-.10),coat=('a white coat',0,-.10),brain=('his brain',0,-.08),small=('as a small',0,0.),adr=('and lets',0,-.06),heart=('the heart',0,-.06),ves=('the small',0,-.07),climb=('and the needle',0,-.06),hm2=('at home the',0,-.08),comes=('comes down',0,-.05),
  so=('so the reading',0,-.08),true=('was true',0,0.),two=('it was just',0,-.05),life=('of his life',0,0.),why=('why give',0,-.08),tab=('and a daily',0,-.06),that=('for that',0,0.),mask=('it can also',0,-.08),other=('the other way',0,-.05),calm=('calm at',0,-.06),high=('high everywhere',0,-.08),easy=('easy to',0,-.08),real=('and just as',0,-.05),
  send=('so send',0,-.07),meas=('one that',0,-.07),night=('and through',0,-.07),own=('or his own',0,-.08),days=('several days',0,-.05),out=('high out',0,-.08),isreal=('its real',0,-.03),treat=('treated',0,-.02),norm=('normal healthy',0,-.07),keep=('and keep',0,-.05),ont=('on tablets',0,-.08),stop=('dont stop',0,-.05),them=('them yourself',0,0.),wait=('but dont',0,-.08),n180=('180',0,-.05),chest=('with chest',0,.1),conf=('confusion',0,-.05),eye=('or bad',0,.1),hosp=('thats hospital',0,-.08),nei=('neither one',0,-.08),only=('only one',0,-.07),day=('whole day',0,0.)),tail=1.0)
c=C;LOOP=DUR-.42
def val(t):
    """where the needle is"""
    K=[(0,.30),(.16,.30),(.40,.90),(.52,.80),(.64,.86),(c['home']+.12,.86),(c['home']+.55,.24),(c['home']+.75,.31),(c['coat'],.30),(c['coat']+.5,.32),(c['brain'],.42),(c['adr'],.48),(c['heart'],.54),(c['ves'],.66),(c['climb'],.72),(c['climb']+.15,.70),(c['climb']+.75,.93),(c['climb']+.95,.88),(c['hm2']+.25,.88),(c['comes']+.35,.26),(c['comes']+.55,.31),(c['mask'],.30),(c['high'],.30),(c['high']+.05,.30),(c['high']+.45,.90),(c['high']+.6,.84),(c['easy'],.84),(c['real'],.88),(c['send']-.01,.88),(c['send'],.3),(c['norm'],.3),(c['wait']+.05,.3),(c['n180']+.18,1.),(c['n180']+.32,.95),(c['n180']+.45,.99),(c['nei'],.99)]
    return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
_T=np.arange(0,DUR+1,.01);_B=np.cumsum(np.interp(_T,[0,c['heart'],c['ves']],[1.2,1.5,2.4]))*.01;PHB=lambda t:float(np.interp(t,_T,_B))
def clin(t,q=None):
    q=t if q is None else q;f=CL['f'];j=int((q+.07)/.50*(len(f)-1));return (f[max(0,j)]['im'] if j<len(f)-1 else idle(CL['i'],t)['im']).copy()
def wipe(a,b,k,col=(250,244,226)):
    x=int(VW*k);v=a.copy();v[:,:x]=b[:,:x]
    if 0<x<VW:v[:,max(0,x-3):x+3]=INK;v[:,max(0,x-1):x+1]=col
    return v
def s_clin(t):im=rig(clin(t),CL,val(t)+.010*math.sin(t*41)*(t>.4),t);motes(im,t);cx,cy,z=keys(t,[(0,(150,200,1.24)),(.40,(178,214,1.13)),(1.2,(174,206,1.15)),(2.3,(150,186,1.28))]);sx,sy=shake(t-.30,4);return view(im,cx+sx,cy+sy,z)
def s_home(t,K=None):im=idle(HO['i'],t)['im'].copy();rig(im,HO,val(t),t);motes(im,t,(255,220,150));cx,cy,z=K or keys(t,[(c['home'],(150,186,1.28)),(c['which'],(140,200,1.16))]);return view(im,cx,cy,z)
def half(t,vert=False):
    a=idle(CL['i'],t)['im'].copy();rig(a,CL,.88+.010*math.sin(t*41),t);b=idle(HO['i'],t+.6)['im'].copy();rig(b,HO,.30,t);q=ss(t,c['nei' if vert else 'which'],c['nei' if vert else 'which']+.18)
    if vert:   # side by side, closer on both faces
        va,_=view(a,112,170,1.45);vb,_=view(b,112,170,1.45);v=va.copy();w=VW//2;v[:,:w]=va[:,68:68+w];v[:,w:]=vb[:,68:68+w];v[:,w-3:w+3]=INK;v[:,w-1:w+1]=(250,244,226)
    else:
        va,_=view(a,150,185,1.12);vb,_=view(b,150,185,1.12);v=va.copy();v[:238]=va[42:280];v[240:]=vb[36:276];v[236:243]=INK;v[238:241]=(250,244,226)
    return v,q
def s_coat(t):
    q=t-c['coat'];d=WK['f'][int(t*13)%len(WK['f'])];im=WK['bg'].copy();s=lp(.60,1.42,ss(q,-.2,1.5));k=(((X-150)/(78*s))**2+((Y-(300+205*s))/(13*s))**2<1)&(TL<.7);im[k]=(im[k]*.55).astype(np.uint8);put(im,d['im'],d['m'],150+3*math.sin(t*20),lp(262,356,ss(q,-.2,1.5))-abs(math.sin(t*20))*3,s);v,p=view(im,150,lp(250,240,cl(q)),1.12);return v,p
def bust(t,w):L=BU['w' if w else 'r'];d=(L[2] if t%2.3>2.2 else L[int(t*2)%2]) if w else (L[1] if t%2.2>2.08 else L[0]);return d['im'].copy()
def sheet_(t,q,hi):
    """the day on paper"""
    v,_=view(bgd_paper,150,250+6*math.sin(t),1.12);chart(v,18,112,234,200,q,hi,t);return v
bgd_paper=bgd('1a1430 281e48 3a2c62 4e3e80 665498',6,(150,220,150))
def stamp(v,q,s,x,y,col):
    if q<=0:return
    k=1+1.2*(1-ss(q,0,.12));w,h=int(206*k),int(46*k);v[y-h//2-3:y+h//2+3,max(0,x-w//2-3):x+w//2+3]=INK;v[y-h//2:y+h//2,max(0,x-w//2):x+w//2]=(250,244,230);cv2.rectangle(v,(x-w//2+4,y-h//2+4),(x+w//2-5,y+h//2-5),col,3)
    if q>.08:txt(v,(x,y),s,VT(48),col,'mm')
BRN=asset('brain_side')
def eyepic(t):
    yy,xx=np.mgrid[0:66,0:74];x,y=xx-37.,yy-34.;b=np.tile(B8+.5,(9,10))[:66,:74];im=ramp(np.clip(.62-.004*(x+y)-.12*np.exp(-((y+17)/5.)**2),0,.99),hx('4a2418 7a4028 a4603e c4825a dca27a f0c49c'),.9);u=np.clip(1-(x/32.)**2,0,1);up,lo=-17*u**.75,13*u**.8;o=(y>up)&(y<lo);im[o]=ramp(np.clip(.95-.5*np.exp(-(y-up)/5.),0,.99),hx('8a7c80 c4b8b8 ece4e0 fffaf4'),.9)[o]
    d=np.hypot(x,y+2);k=o&(d<14);im[k]=ramp(np.clip(.35+.03*(d-4)+.12*np.sin(np.arctan2(y+2,x)*17),0,.99),hx('2a1208 5a2c12 8a4a1e b87434'),.9)[k];im[o&(d<14)&(d>12.4)]=(30,12,8);im[o&(d<6)]=(8,5,10);im[o&(np.hypot(x+4,y+6)<2.6)]=(255,255,250);im[(np.abs(y-up)<1.6)&(np.abs(x)<33)]=(30,12,12);im[(np.abs(y-lo)<.8)&(np.abs(x)<31)]=(110,54,40);k=(np.abs(y+27+.006*x*x*-1.2+3)<2.6)&(np.abs(x)<30)&(b<.8);im[k]=(36,22,22);return im
def tiles(t):
    """three warning signs, one after the other"""
    im=bgd_red.copy();v,_=view(im,150,260,1.12);n=0
    for i,(k,s) in enumerate((('chest','CHEST PAIN'),('conf','CONFUSION'),('eye','BAD EYESIGHT'))):
        q=(t-c[k])/.16
        if q<=0:continue
        x0=int(lp(280 if i%2==0 else -280,14,ss(q,0,1)));y=150+i*82;w,h=242,74;a,b=max(0,x0),min(VW,x0+w)
        if b<=a:continue
        T=np.zeros((h,w,3),np.uint8);T[:]=(30,8,20);T[2:-2,2:-2]=(250,240,226);T[4:-4,4:78]=(24,16,52);pic=np.zeros((66,74,3),np.uint8);pic[:]=(24,16,52)
        if i==0:j=int((PHB(t)%1)*16)%16;u,m=HR['beat'][j][:2];r=cv2.resize(u,(74,115),interpolation=0)[14:80];rm=cv2.resize(m.astype(np.uint8),(74,115),interpolation=0)[14:80]>0
        elif i==1:u,m=BRN['im'],BRN['m'];ys,xs=np.nonzero(m);u,m=u[ys.min():ys.max(),xs.min():xs.max()],m[ys.min():ys.max(),xs.min():xs.max()];r=cv2.resize(u,(70,58),interpolation=0);rm=cv2.resize(m.astype(np.uint8),(70,58),interpolation=0)>0;o=int(2*math.sin(t*9));r,rm=[np.pad(z,((4,4),(2,2))+((0,0),)*(z.ndim-2)) for z in(r,rm)];r,rm=np.roll(r,o,1),np.roll(rm,o,1)
        else:r,rm=eyepic(t),np.ones((66,74),bool)
        pic[rm[:66,:74]]=r[:66,:74][rm[:66,:74]]
        if i==2:pic=cv2.blur(pic,(1+2*int(1.5+1.5*math.sin(t*4)),1))
        T[4:70,4:78]=pic;I=Image.fromarray(T);ImageDraw.Draw(I).fontmode='1';T=np.array(I);txt(T,(162,37),s,VT(32),(150,14,36),'mm');v[y:y+h,a:b]=T[:,a-x0:b-x0]
    return v
bgd_red=bgd('1c0410 340818 520e22 78162e 9c2438',4,(150,120,140))
def calendar_(v,t,t0,y=40):
    x0=18;w=32
    for i in range(7):
        x=x0+i*(w+2);v[y-2:y+42,x-2:x+w]=INK;v[y:y+40,x:x+w-2]=(250,244,230);v[y:y+10,x:x+w-2]=(200,44,60);txt(v,(x+15,y+5),'MTWTFSS'[i],SK,(255,240,236),'mm');q=(t-t0-i*.15)/.12
        if q>0:C2(v,x+15,y+25,lp(13,8,cl(q)),(30,150,100));ln(v,(x+10,y+25),(x+14,y+29),(255,255,255),2);ln(v,(x+14,y+29),(x+21,y+20),(255,255,255),2)
def frame(t):
    if t<c['home']+.22:
        v,p=s_clin(t)
        if t>c['home']-.02:v=wipe(v,s_home(t)[0],ss(t,c['home']-.02,c['home']+.22))
        LB(v,t,.06,c['home']-.05,'HIGH AT','THE CLINIC',None,RDC)
    elif t<c['which']:v,p=s_home(t);LB(v,t,c['home']+.24,c['which']-.04,'NORMAL','ON THE SOFA',None,GRN)
    elif t<c['coat']:v,q=half(t);label(v,t,c['which']+.04,c['coat']-.04,'WHICH ONE','IS LYING?',134,204,None,AMB)
    elif t<c['brain']:v,p=s_coat(t);hud(v,val(t),t);LB(v,t,c['coat']+.05,c['brain']-.04,'A WHITE COAT','WALKS IN',None,CYN)
    elif t<c['adr']:
        if t<c['small']:v,p=view(bust(t,1),150,lp(196,182,ss(t,c['brain'],c['small'])),lp(1.35,1.9,ss(t,c['brain'],c['small'])))
        else:v,p=view(threat(t,ss(t,c['small'],c['small']+.35)),*keys(t,[(c['small'],(150,230,1.12)),(c['adr'],(156,206,1.42))]))
        hud(v,val(t),t);LB(v,t,c['brain']+.06,c['adr']-.04,'HIS BRAIN FEELS','A SMALL THREAT',None,AMB)
    elif t<c['heart']:
        v,p=view(adren(t,ss(t,c['adr'],c['adr']+.4)),*keys(t,[(c['adr'],(150,250,1.12)),(c['heart'],(140,190,1.55))]));hud(v,val(t),t,x=224 if False else 46);LB(v,t,c['adr']+.06,c['heart']-.04,'OUT COMES','ADRENALINE',None,AMB)
    elif t<c['ves']:v,p=view(hrt(PHB(t),ss(t,c['heart'],c['heart']+.4),t),*keys(t,[(c['heart'],(150,262,1.12)),(c['ves'],(150,276,1.42))]));hud(v,val(t),t);LB(v,t,c['heart']+.05,c['ves']-.04,'THE HEART','BEATS HARDER',None,RDC)
    elif t<c['climb']:v,p=view(vessel(t,ss(t,c['ves']+.25,c['climb']-.25)),*keys(t,[(c['ves'],(160,250,1.12)),(c['climb'],(132,264,1.38))]));hud(v,val(t),t);LB(v,t,c['ves']+.05,c['climb']-.04,'SMALL VESSELS','TIGHTEN',None,RDC)
    elif t<c['hm2']:
        im=CL['i'][0]['im'].copy();im[TL<.62]=(10,14,34);v,_=view(im,150,190,1.5);q=t-c['climb'];sx,sy=shake(q-.72,6);gauge(v,135+sx,190+sy,int(lp(92,112,ss(q,0,.8))),val(t)+.012*math.sin(t*43),t);LB(v,t,c['climb']+.05,c['hm2']-.04,'AND THE NEEDLE','CLIMBS',None,RDC)
    elif t<c['so']:
        im=idle(H2['i'],t)['im'].copy();x,y=H2['tea']
        for i in range(9):u=(t*.5+i/9)%1;C2(im,x+5*math.sin(t*2+i+u*5),y-4-u*46,1,(240,226,214)) if TL[int(y),i*3]<1-u else None
        motes(im,t,(255,220,150));v,p=view(im,*keys(t,[(c['hm2'],(150,276,1.12)),(c['so'],(118,226,1.30))]));hud(v,val(t),t,x=46,y=66,R=35);LB(v,t,c['hm2']+.05,c['so']-.04,'AT HOME','IT COMES DOWN',None,GRN)
    elif t<c['why']:
        k=ss(t,c['two']-.10,c['two']+.75);g=2*math.pi*10/24;R=lp(1500,108,k**.35 if k>0 else 0);m=R*.88;x,y=lp(150,150,k)-math.sin(g)*m*(1-k),lp(330,230,k)+math.cos(g)*m*(1-k);im=ring(t,x,y,R);v,_=view(im,150,250,1.12)
        s=lp(1,.42,ss(t,c['two']-.10,c['two']+.5));w,h=int(150*s),int(150*s);
        if s>.6:src=thumb(idle(CL['i'],t)['im'],150,186,.92 if False else 1.10,150,150);src=cv2.resize(src,(w,h),interpolation=0);polar(v,135,int(lp(150,96,1-s)),w,h,src,cl((t-c['true'])/.35),t)
        else:
            gx,gy=(150+math.sin(g)*108*.95-150+241/2/.9,0);q=(t-c['life'])*1.2;px_,py_=(150+math.sin(g)*95-150)*1.12+135,(230-math.cos(g)*95-250)*1.12+240;rng_(v,px_,py_,(t*1.1)%1,(255,90,110),34)
        LB(v,t,c['so']+.05,c['two']-.10,'THE READING','WAS TRUE',None,GRN);LB(v,t,c['two']+.06,c['why']-.04,'JUST 2 MINUTES','OF HIS LIFE',None,AMB)
    elif t<c['mask']:
        if t<c['tab']:v,p=view(bust(t,0),*keys(t,[(c['why'],(150,210,1.12)),(c['tab'],(150,196,1.3))]))
        else:v,p=view(PR['tab']['im'],*keys(t,[(c['tab'],(150,264,1.15)),(c['mask'],(150,280,1.45))]))
        q=t-c['why']-.12;b=card(v,q,'LABEL HIM','FOR LIFE?',300 if t<c['tab'] else 60) if q>0 else None
        LB(v,t,c['tab']+.05,c['mask']-.04,'AND A TABLET','EVERY DAY?',None,AMB)
        if b and t>c['that']-.1:cross(v,t-c['that']+.1,*b)
    elif t<c['high']:
        im=idle(WC['i'],t)['im'].copy();rig(im,WC,val(t),t,at=(150 if False else 74,84),R=42);v,p=view(im,*keys(t,[(c['mask'],(92,160,1.75)),(c['other']+.3,(140,236,1.13)),(c['calm'],(140,232,1.15)),(c['high'],(122,190,1.38))]));LB(v,t,c['mask']+.05,c['calm']-.05,'IT ALSO RUNS','THE OTHER WAY',None,CYN);LB(v,t,c['calm']+.02,c['high']-.04,'CALM AT','THE CLINIC',None,GRN)
    elif t<c['easy']:
        im=traffic(idle(DE['i'],t)['im'].copy(),DE['pane'],t);rig(im,DE,val(t)+.01*math.sin(t*41),t,at=(66,92),R=40);v,p=view(im,*keys(t,[(c['high'],(150,250,1.12)),(c['easy'],(136,206,1.35))]));LB(v,t,c['high']+.05,c['easy']-.04,'BUT HIGH','EVERYWHERE ELSE',None,RDC)
    elif t<c['send']:
        L=KI['i'];im=L[int(t*7)%len(L)]['im'].copy();x,y=KI['pot']
        for i in range(12):u=(t*.6+i/12)%1;C2(im,x-22+i*4+5*math.sin(t*2+i+u*6),y-6-u*90,2-int(u*2),(255,246,226)) if (i*7%10)/10<1-u else None
        v,p=view(im,*keys(t,[(c['easy'],(126,196,1.30)),(c['send'],(130,226,1.13))]));hud(v,val(t),t,x=46,y=66,R=34);LB(v,t,c['easy']+.05,c['real']-.04,'EASY','TO MISS',None,AMB);LB(v,t,c['real']+.02,c['send']-.04,'AND JUST','AS REAL',None,RDC)
    elif t<c['meas']:v,p=view(PR['kit']['im'],*keys(t,[(c['send'],(130,250,1.7)),(c['send']+.35,(150,262,1.22)),(c['meas'],(150,262,1.32))]));LB(v,t,c['send']+.05,c['meas']-.04,'SO SEND A CUFF','HOME WITH HIM',None,GRN)
    elif t<c['own']:
        q=lp(0,.52,cl((t-c['meas'])/(c['night']-c['meas']))) if t<c['night'] else lp(.52,1,cl((t-c['night'])/(c['own']-.15-c['night'])))
        if t<c['night']:v,p=view(walker(t,'st'),146,260,1.13);LB(v,t,c['meas']+.05,c['night']-.04,'IT MEASURES','ALL DAY',None,AMB)
        else:
            im=SL['i'][int(t*1.2)%len(SL['i'])]['im'].copy();x,y=SL['cuf'];rng_(im,x,y,(t*1.3)%1,(150,210,255),36);v,p=view(im,*keys(t,[(c['night'],(140,266,1.15)),(c['own'],(120,236,1.34))]));LB(v,t,c['night']+.05,c['own']-.04,'AND THROUGH','THE NIGHT',None,CYN)
        chart(v,16,32,238,82,q,0,t)
    elif t<c['out']:
        v,p=view(PR['mon']['im'],*keys(t,[(c['own'],(150,250,1.15)),(c['out'],(176,268,1.42))]));P=[p(*q) for q in PR['mon']['lcd']];C_=np.mean(P,0)
        s=9+3*max(0,math.sin(t*9));yy,xx=VY-C_[1],VX-C_[0];k=((xx/s)**2+((-yy)/s)**2-1)**3-(xx/s)**2*(-yy/s)**3<0;v[k]=(120,255,190)
        calendar_(v,t,c['own']+.35);LB(v,t,c['own']+.05,c['days']-.05,'OR HIS OWN CUFF','AT HOME',None,CYN);LB(v,t,c['days'],c['out']-.04,'OVER','SEVERAL DAYS',None,AMB)
    elif t<c['norm']:
        v=sheet_(t,ss(t,c['out'],c['isreal']+.1),1);stamp(v,t-c['isreal'],"IT'S REAL",135,80,(196,24,48));LB(v,t,c['out']+.05,c['treat']-.06,'HIGH','OUT THERE TOO?',None,RDC);LB(v,t,c['treat']-.02,c['norm']-.04,'THEN','TREAT IT',None,RDC)
    elif t<c['ont']:
        v,p=view(walker(t,'pk',x=140),*keys(t,[(c['norm'],(140,250,1.13)),(c['keep'],(140,250,1.13)),(c['ont'],(140,290,1.40))]))
        if t<c['keep']:chart(v,16,32,238,82,ss(t,c['norm'],c['norm']+.7),0,t)
        else:x,y=p(152,286);rng_(v,x-26,y-26,((t-c['keep'])*1.5)%1,(120,255,190),50);hud(v,.30,t,x=224,y=66,R=33)
        LB(v,t,c['norm']+.05,c['keep']-.04,'NORMAL?','HEALTHY HABITS',None,GRN);LB(v,t,c['keep']+.02,c['ont']-.04,'AND KEEP','CHECKING',None,GRN)
    elif t<c['wait']:
        f=BI['f'];q=ss(t,c['ont']+.1,c['stop']-.1)*.8-ss(t,c['stop']+.1,c['stop']+.4)*.8;j=int(round(cl(q+.03*math.sin(t*9))*(len(f)-1)));v,p=view(f[j]['im'],*keys(t,[(c['ont'],(150,240,1.13)),(c['stop'],(180,216,1.2)),(c['wait'],(186,200,1.3))]));LB(v,t,c['ont']+.05,c['stop']-.05,'ON TABLETS','ALREADY?',None,AMB);LB(v,t,c['stop'],c['wait']-.04,"DON'T STOP THEM",'YOURSELF',None,RDC)
    elif t<c['hosp']:
        if t<c['chest']:
            v,_=view(bgd_red,150,200,1.12);q=t-c['n180'];sx,sy=shake(q-.12,7);gauge(v,135+sx,196+sy,104,val(t)+.012*math.sin(t*43)*(q>.2),t);
            if q>0:LB(v,t,c['n180']+.02,c['chest']-.03,'180','OR MORE',None,RDC)
            else:LB(v,t,c['wait']+.04,c['n180'],"BUT DON'T","WAIT ON",None,RDC)
        else:v=tiles(t);gauge(v,60,80,40,.99+.012*math.sin(t*43),t);txt(v,(182,66),'180+',VT(48),(255,240,226),'mm',(60,4,18));txt(v,(182,100),'WITH ANY OF:',VT(32),(255,206,190),'mm',(60,4,18))
        v=edge(v,(230,30,56))
    elif t<c['nei']:
        q=ss(t,c['hosp'],c['hosp']+.5);v,p=view(doors(t,q),*keys(t,[(c['hosp'],(150,270,1.12)),(c['nei'],(150,284,1.24))]));LB(v,t,c['hosp']+.05,c['nei']-.04,'HOSPITAL','NOW',None,RDC,y=40 if False else 366)
    elif t<c['only']:v,q=half(t,True);LB(v,t,c['nei']+.04,c['only']-.04,'NEITHER','ONE LIED',None,GRN)
    elif t<LOOP:
        v,_=view(ring(t,150,224,lp(96,112,ss(t,c['only'],LOOP)),ss(t,c['only'],c['day']+.35),1.),150,250,1.12);LB(v,t,c['only']+.04,LOOP-.03,'ONLY ONE WAS','THE WHOLE DAY',None,GRN)
    else:im=rig(CL['f'][0]['im'].copy(),CL,.30,t);motes(im,t);v,_=view(im,*keys(t,[(LOOP,(150,214,1.13)),(DUR,(150,200,1.24))]))
    return cuts(v,t,C|{'loop':LOOP},['coat','brain','small','adr','heart','ves','climb','hm2','so','why','tab','mask','high','easy','send','meas','night','own','out','norm','ont','wait','chest','hosp','nei','only','loop'])
if __name__=='__main__':main('shyneedle',frame,DUR,sys.argv)
