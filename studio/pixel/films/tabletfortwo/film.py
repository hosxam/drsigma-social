"""Five weeks pregnant, underactive thyroid: two are drinking from one glass. The glass is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/tabletfortwo']
from scen import *
C,DUR=cues('tabletfortwo',dict(fine=('and she',0,-.08),why=('so why',0,-.08),up=('go up',0,-.06),seed=('the baby is',0,-.08),brain=('and its already',0,-.08),build=('build a brain',0,-.04),need=('for that',0,-.08),but=('but it has',0,-.06),month=('not for about',0,-.06),borrow=('so it borrows',0,-.08),every=('every drop',0,-.06),most=('most mothers',0,-.10),own=('their own',0,-.08),turns=('turns itself',0,-.06),hers=('hers cant',0,-.08),under=('its underactive',0,-.04),all=('all she has',0,-.10),meas=('measured for',0,-.05),two=('and now two',0,-.08),same=('from the same',0,-.05),sink=('so the level',0,-.08),quiet=('quietly',0,-.08),wait=('wait for the',0,-.08),slow=('this hormone',0,-.08),wait2=('wait and',0,-.08),low=('stays too low',0,-.04),doc=('so her doctor',0,-.10),day=('on the day',0,-.06),pos=('turns positive',0,-.02),quart=('about a quarter',0,-.10),check=('then check',0,-.10),four=('every four',0,-.05),half=('until halfway',0,-.05),birth=('after the birth',0,-.10),back=('goes back',0,-.05),lines=('two lines',0,-.10),one=('one tablet',1,-.10),big=('big enough',0,-.05)),tail=1.0)
c=C;LOOP=round(DUR-.62,3)
HK=[(0,.86),(c['most'],.86),(c['most']+.05,.86),(c['own'],.62),(c['turns'],.60),(c['hers']-.1,.96),(c['hers'],.72),(c['all'],.60),(c['all']+.6,.60),(c['all']+1.5,.72),(c['two']+.4,.72),(c['sink'],.60),(c['wait']-.05,.34),(c['doc'],.24),(c['day'],.24),(c['quart']+.3,.26),(c['check'],.72),(c['half'],.90),(DUR+1,.92)]
LV=lambda t:lv_(HK,t)
def L_(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
WINX,WINY=np.array(TOP['win']).mean(0);PX,PY=TOP['pill']
def frame(t):
    t=float(t);D=DUR
    if t<c['seed'] or t>=LOOP:
        T=t if t<LOOP else 0.
        if c['fine']<=T<c['why']:
            a=c['fine'];v,q=view(face('A',T,1.,lp(.25,.75,ss(T,a+.05,a+.5)),(.05*math.sin(T*3),0)),*keys(T,[(a,(150,196,1.12)),(c['why'],(150,186,1.24))]));L_(v,T,'fine','why','SHE FEELS FINE','',None,GR)
        else:
            l1,l2=(ss(T,.08,.20),ss(T,.28,.44)) if T<c['fine'] else (1,1);g=max(ss(T,c['up']-.55,c['up']-.35)*.5,0)+ss(T,c['up']+.02,c['up']+.22)*.5 if T>c['fine'] else 0;pop=2.2*max(0,math.sin((T-c['up'])*22))*math.exp(-max(0,T-c['up']-.2)*6) if T>c['up']+.2 else 0
            im=table(T,l1,l2,g,ss(T,c['up']-.6,c['up']-.2) if T>c['fine'] else 0,pop);dx,dy=shake(T-.30,3)
            z=keys(T,[(0,(148,WINY+44,1.36)),(.30,(148,WINY+42,1.42)),(c['fine'],(146,WINY+36,1.54)),(c['why'],(150,214,1.36)),(c['up']-.6,(PX-34,PY+22,1.62)),(c['seed'],(PX-22,PY+26,1.95))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2])
            if .28<T<.62:x,y=q(WINX,WINY+8);r=int(12+150*(T-.28));[cv2.circle(v,(x,y),r+k,cc,2) for k,cc in((1,(120,20,60)),(0,(255,236,220)))]
            if T<c['fine']:LB(v,T,.05,c['fine']-.04,'FIVE WEEKS','PREGNANT',None,RED)
            else:L_(v,T,'why','seed',"WHY DOES HER PILL",'GO UP TODAY?',None,GOLD)
    elif t<c['need']:                                        # sesame seed, then what is in it
        a=c['seed'];b=c['brain']
        if t<b:
            f=PP['f'][0];im=BGK.copy();dy=int(round(1.4*math.sin(t*2.6)));o=cv2.dilate(f['m'].astype(np.uint8),np.ones((3,3)))>0
            x,y=TIPX,TIPY;paste(im,np.zeros((H,W,3),np.uint8)+np.array([40,14,20],np.uint8),o,0,dy);paste(im,f['im'],f['m'],0,dy);k=(((X-x-2)/15)**2+((Y-y-5-dy)/12)**2<1)&(DZ<.6);im[k]=u8(im[k]*.6);sa,sm=SEEDS;paste(im,sa,sm,x-sm.shape[1]/2,y-sm.shape[0]/2+dy)
            v,q=view(im,*keys(t,[(a,(150,250,1.10)),(a+.5,(x,y+50,1.3)),(b-.35,(x,y+34,2.0)),(b,(x,y,5.5))]));L_(v,t,a,b,'THE BABY IS','SESAME-SEED SIZE',q(x+8,y+dy+6) if t>a+.5 else None,GOLD,366,.18)
        else:
            k=ss(t,c['build']-.25,c['build']+.25);v,q=view(embryo(t,k),*keys(t,[(b,(150,232,1.12)),(c['build'],(158,196,1.4)),(c['need'],(166,186,1.75))]));L_(v,t,'brain','need','ALREADY STARTING','A BRAIN',q(172,160+int(1.5*math.sin(t*1.7))),GOLD)
    elif t<c['borrow']:
        a=c['need'];b=c['but'];m=c['month'];v,q=view(embryo(t,1.,1.,1.,ss(t,a,a+.4)*(1-ss(t,b,b+.5))),*keys(t,[(a,(150,236,1.12)),(b,(152,226,1.24)),(b+.4,(196,226,1.30)),(c['borrow'],(198,222,1.38))]));hud(v,t,a+.15,LV(t))
        L_(v,t,'need','but','FOR THAT IT NEEDS','THYROID HORMONE',None,GOLD)
        if t>b:
            ghostgland(v,216,196,t,ss(t,b+.05,b+.55));L_(v,t,'but','month','ITS OWN THYROID',"ISN'T WORKING YET",None,BLU)
            if t>m:
                for i in range(3):leaf(v,26+i*76,286,str(i+1),'MONTH',t-m-.10-.22*i)
            L_(v,t,'month','borrow','NOT FOR ABOUT','THREE MONTHS',None,BLU)
    elif t<c['most']:
        a=c['borrow'];b=c['every'];v,q=view(border(t),*keys(t,[(a,(130,150,1.6)),(b-.1,(136,190,1.3)),(b+.35,(150,300,1.24)),(c['most'],(146,238,1.12))]));hud(v,t,0,LV(t));L_(v,t,'borrow','every','SO IT BORROWS','',None,GOLD);L_(v,t,'every','most','EVERY DROP','COMES FROM HER',None,GOLD)
    elif t<c['hers']:                                        # other mothers
        a=c['most'];b=c['own']
        if t<b:
            v,q=view(face('B',t,1.,.6,(.06*math.sin(t*2),0),0.,-6,None,BGE),*keys(t,[(a,(150,226,1.10)),(b-.18,(150,238,1.16)),(b,(150,318,2.4))]));lens(v,*q(150,322),66*ss(t,a+.15,a+.45),neck(t,False,.35),q);L_(v,t,a+.03,b,"MOST MOTHERS","DON'T NOTICE",None,GR,20)
        else:
            k=.35+.65*ss(t,c['turns']-.1,c['turns']+.6);v,q=view(neck(t,False,k),*keys(t,[(b,(150,276,1.5)),(c['turns'],(150,262,1.22)),(c['hers'],(150,266,1.30))]));dial(v,226,322,.25+.6*ss(t,c['turns'],c['turns']+.55),t,True);L_(v,t,'own','hers','THEIR OWN GLAND','TURNS ITSELF UP',q(150,322),GR)
        hud(v,t,0,LV(t))
    elif t<c['all']:
        a=c['hers'];j=math.sin((t-a)*34)*math.exp(-((t-a)%.62)*7);v,q=view(neck(t,True),*keys(t,[(a,(150,268,1.22)),(c['all'],(150,276,1.42))]));dial(v,226,322,.12+.05*max(0,j),t,False);hud(v,t,0,LV(t));L_(v,t,'hers','under',"HERS CAN'T",'',None,RED);L_(v,t,'under','all',"IT'S UNDERACTIVE",'',q(150,322),RED)
    elif t<c['wait']:                                        # one glass
        a=c['all'];b=c['two'];s=c['sink'];s2=ss(t,b+.05,b+.5);im=glass(t,LV(t),s2,t-a-.55 if t>a+.55 else None,1.,ss(t,c['meas'],c['meas']+.4)*(1-ss(t,b-.1,b)),lp(1,.35,ss(t,s,c['wait'])),1.,1.,.35)
        z=keys(t,[(a,(160,232,1.12)),(a+.75,(166,270,1.36)),(c['meas'],(143,290,1.38)),(b-.08,(143,296,1.42)),(b+.4,(146,250,1.10)),(s,(140,262,1.14)),(s+.5,(120,290,1.28)),(c['wait'],(121,296,1.34))]);v,q=view(im,*z);Yy=24
        L_(v,t,'all','meas','ALL SHE HAS IS','ONE TABLET A DAY',None,GOLD,Yy);L_(v,t,'meas','two','MEASURED','FOR ONE PERSON',None,GOLD,Yy);L_(v,t,'two','sink','NOW TWO DRINK','FROM ONE GLASS',None,RED,Yy);L_(v,t,'sink','wait','THE LEVEL SINKS','QUIETLY',None,RED,Yy)
    elif t<c['slow']:
        a=c['wait'];v,q=view(bench(t,t-a),*keys(t,[(a,(150,250,1.12)),(c['slow'],(150,246,1.2))]));hud(v,t,0,LV(t));card(v,t-a-.05,'WAIT FOR THE','BLOOD RESULT?',300)
    elif t<c['wait2']:
        a=c['slow'];v,q=view(slow(t),*keys(t,[(a,(150,214,1.10)),(c['wait2'],(154,176,1.5))]));hud(v,t,0,LV(t));L_(v,t,'slow','wait2','THIS HORMONE','MOVES SLOWLY',None,GOLD)
    elif t<c['doc']:
        a=c['wait2'];n=(t-a)*1.9%1;im=KIT['her'][2 if (t*.6)%1>.06 else 3].copy();dust(im,t);im=u8(im*(lp(np.array([1,1,1.]),np.array([.42,.46,.80]),.5-.5*math.cos(n*2*math.pi))));v,q=view(im,*keys(t,[(a,(146,208,1.7)),(c['doc'],(146,202,1.95))]));weeks(v,t,a,c['doc']+.1);hud(v,t,0,LV(t));x=card(v,t-a-.03,'WAIT FOR THE','BLOOD RESULT?',284);cross(v,t-c['low']+.10,*x);L_(v,t,'low','doc','THE DOSE STAYS','TOO LOW FOR WEEKS',None,RED)
        if int(t*5)%2==0 and t>c['low']:edge(v,(224,30,50))
    elif t<c['quart']:                                       # the doctor, today
        a=c['doc'];b=c['day']
        if t<b:
            i=0 if t<a+.22 else 2 if int(t*7)%3 else 1;im=clinic(i);dust(im,t,12);v,q=view(im,*keys(t,[(a,(150,214,1.12)),(b,(150,206,1.24))]));L_(v,t,'doc','day','HER DOCTOR','RAISES THE DOSE',None,GR)
        else:
            im=table(t,1,1,0.);v,q=view(im,*keys(t,[(b,(WINX+40,WINY+60,1.5)),(c['pos'],(WINX+22,WINY+30,2.3)),(c['quart'],(WINX+20,WINY+28,2.5))]));k=t-b-.12;stamp(v,150,150,k);L_(v,t,'day','quart','THE DAY THE TEST','TURNS POSITIVE',None,GR)
            for i in(0,1):
                u=(t-c['pos']-.12*i)
                if 0<u<.4:x,y=q(WINX,WINY+8);cv2.circle(v,(x,y),int(20+170*u),(255,236,220),2)
        hud(v,t,0,LV(t))
    elif t<c['check']:                                       # four quarters and one more
        a=c['quart'];im=QBG.copy();s=a+.28;u=ss(t,s,s+.26);dy=int(round(2*math.exp(-max(0,t-s-.26)*9)*math.sin((t-s-.26)*50))) if t>s+.26 else 0;g=TAB['big'];cx,cy=134,214
        k=(((X-cx-8)/76)**2+((Y-cy-18)/70)**2<1)&(DZ<.7);im[k]=u8(im[k]*.45);paste(im,g['im'],g['m'],cx-100,cy-95+dy)
        qx,qy=lp(330,cx-2,u),lp(400,cy+100,u);q_=TAB['q'];k=(((X-qx-6)/50)**2+((Y-qy-10)/30)**2<1)&(DZ<.6);im[k]=u8(im[k]*.55);paste(im,q_['im'],q_['m'],qx-70,qy-65)
        if u>=1:glow(im,qx,qy,70,.35*math.exp(-(t-s-.26)*2)+.12)
        v,q=view(im,*keys(t,[(a,(150,256,1.12)),(c['check'],(146,262,1.18))]));hud(v,t,0,LV(t));L_(v,t,'quart','check','ABOUT A QUARTER','MORE',None,GOLD)
    elif t<c['birth']:
        a=c['check'];tk=[ss(t,a+.25+i*.42,a+.40+i*.42) for i in range(4)];im=cal(t,ss(t,a,a+.3),tk,ss(t,c['half'],c['half']+.4),5+ss(t,a+.2,c['half']+.3)*16);z=keys(t,[(a,(112,214,1.5)),(a+.8,(122,226,1.36)),(c['half'],(138,246,1.18)),(c['birth'],(148,254,1.11))]);v,q=view(im,*z);hud(v,t,0,LV(t));L_(v,t,'check','half','CHECK HER BLOOD','EVERY 4 WEEKS',None,GR);L_(v,t,'half','birth','UNTIL HALFWAY','',None,GR)
    elif t<c['lines']:
        a=c['birth'];b=c['back'];im=BAB['im'][0 if (t*.45)%1>.05 else 1].copy();dust(im,t);v,q=view(im,*keys(t,[(a,(140,260,1.8)),(a+.8,(150,232,1.36)),(c['lines'],(152,226,1.24))]));L_(v,t,'birth','back','AFTER THE BIRTH','',None,GR);L_(v,t,'back','lines','BACK TO','THE OLD DOSE',None,GOLD)
        if t>b-.3:
            u=ss(t,b-.3,b-.15);x0,y0=VW-84,int(lp(-90,24,u));k=1-ss(t,b+.1,b+.45);
            v[max(0,y0-2):y0+74,x0-2:x0+74]=(24,14,30);v[max(0,y0):y0+72,x0:x0+72]=(74,140,130)
            if y0>0:s=TAB['t'][int(round(k*5))];paste(v,s['im'],s['m'],x0-4,y0-6);[cv2.ellipse(v,(x0+36,y0+32),(31,28),0,i*30,i*30+14,(255,226,150),1) for i in range(12)] if k<1 else None
    elif t<c['one']:
        a=c['lines'];v,q=view(table(t,1,1,1.),*keys(t,[(a,(WINX+36,WINY+20,2.1)),(c['one'],(WINX+54,WINY+30,1.6))]));L_(v,t,'lines','one','TWO LINES','ON A TEST',None,RED)
    else:
        a=c['one'];im=glass(t,lp(.62,.97,ss(t,a+.35,a+.95)),1.,t-a-.05,1.,0.,1.,2.,1.,.7);v,q=view(im,*keys(t,[(a,(150,250,1.3)),(LOOP,(146,250,1.12))]));L_(v,t,'one','big','ONE TABLET','',None,GOLD,24);L_(v,t,'big',LOOP,'NOW BIG ENOUGH','FOR TWO',None,GR,24)
    return cuts(v,t,C,['fine','why','seed','brain','borrow','most','own','hers','all','wait','slow','wait2','doc','day','quart','check','birth','lines','one'])if abs(t-LOOP)>.13 else mosaic(v,1-abs(t-LOOP)/.13)
def lens(v,x,y,r,im,q):
    if r<4:return
    z=im[150:400,40:262];s=2*r/170;g=cv2.resize(z,None,fx=s,fy=s,interpolation=0);h,w=g.shape[:2];d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);xx=np.clip(X[:VH,:VW]-x+w/2,0,w-1).astype(int);yy=np.clip(Y[:VH,:VW]-y+h/2,0,h-1).astype(int);v[d<r+4]=(24,10,30);v[d<r+3]=(250,236,206);k=d<r;v[k]=g[yy,xx][k]
def clinic(i):
    if i not in _CL:
        im=CLN['im'][i].copy();p=np.zeros((96,88,3),np.uint8);p[:]=(246,238,220);p[:22]=(206,74,66);txt(p,(44,11),'TODAY',VT(32),(255,240,214),'mm');p[40:46,22:66]=(214,40,92);p[62:68,22:66]=(214,40,92);q=np.array(CLN['cal'],np.float32);A=cv2.getPerspectiveTransform(np.array([(0,0),(88,0),(88,96),(0,96)],np.float32),q);a=cv2.warpPerspective(p,A,(W,H),flags=0);m=cv2.warpPerspective(np.ones((96,88),np.uint8),A,(W,H),flags=0)>0;im[m]=u8(a[m]*.95);_CL[i]=im
    return _CL[i].copy()
_CL={}
def stamp(v,x,y,q):
    if q<=0:return
    s=1+.6*max(0,1-q/.12);w,h=int(112*s),int(40*s);x0,y0=int(x+20-w/2),int(y-h/2+40);v[y0-2:y0+h+2,x0-2:x0+w+2]=(24,14,30);v[y0:y0+h,x0:x0+w]=(206,60,66);v[y0+3:y0+h-3,x0+3:x0+w-3]=(246,238,220);txt(v,(x0+w//2+1,y0+h//2),'TODAY',VT(48),(206,50,60),'mm')
QBG=bgd('0c2628 143a3a 1e5250 2e6c68 468a82 6cac9e',4,(140,210,100))
_f=PP['f'][0]['m'];_yy,_xx=np.nonzero(_f);_top=_yy.min();TIPY=int(_top+62);TIPX=int(np.mean(_xx[_yy==TIPY]));SEEDS=resz(SD['s']['im'],SD['s']['m'],.26)
if __name__=='__main__':main('tabletfortwo',frame,DUR,sys.argv)
