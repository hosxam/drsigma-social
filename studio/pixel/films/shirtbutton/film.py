"""Her mole is as wide as a shirt button. What matters is how deep it goes."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/shirtbutton']
from scen import *
import kit
C,DUR=cues('shirtbutton',dict(width=('is no',0,-.05),why=('so why',0,-.10),deep=('how deep',0,-.05),cut=('cut through',0,-.08),look=('and look',0,-.08),roof=('on top',0,-.10),nob=('with no',0,-.05),floor=('underneath',0,-.12),full=('thats full',0,-.05),bord=('right at',0,-.10),make=('that make',0,-.05),day=('one day',0,-.10),stop=('stop obeying',0,-.05),first=('at first',0,-.08),side=('creep',0,-.05),edge=('the edge',0,-.10),second=('a second',0,-.08),then=('then it',0,-.10),down=('grows down',0,-.05),roads=('and there',0,-.10),blood=('blood and',0,-.08),rest=('to the',0,-.05),says=('she says',0,-.10),been=('its been',0,-.05),but=('but it',0,-.10),lasty=('last year',0,-.05),change=('change is',0,-.10),freeze=('so dont',0,-.08),shave=('dont shave',0,-.10),pho=('and dont',0,-.10),wait=('and wait',0,-.02),whole=('cut it',0,-.10),rim=('with a',0,-.05),lab=('then the',0,-.10),mm=('in millimeters',0,-.05),thin=('thin is',0,-.12),any=('any button',0,-.12),matters=('it matters',0,-.10),sewn=('its sewn',0,-.05)),1.15)
LOOP=DUR-.50;GOLD_=(236,170,40);TEA=(20,150,138);VIO=(130,84,200)
def bspr(px):return BT['mid'] if px<74 else BT['tum']
def btn(v,x,y,px,ph):
    """tumbling button, ph in turns"""
    L=bspr(px);d=L[int(round(ph*16))%16];base=56. if L is BT['mid'] else 120.;P_(v,d,x,y,px/base)
def shadow(v,x,y,rx,ry,k):
    yy,xx=np.mgrid[0:VH,0:VW];q=(((xx-x)/rx)**2+((yy-y)/ry)**2<1)&(DZ<k);v[q]=u8(v[q]*.42+np.array([20,4,14]))
def hook(T,t,lab=True):
    c=C;w=ss(T,c['width'],c['width']+.45);cam=keys(T,[(0,(LM[0]-20,LM[1]+42,.98)),(.30,(LM[0]-6,LM[1]+38,1.16)),(1.1,(LM[0],LM[1]+40,1.42)),(2.25,(LM[0],LM[1]+36,1.62)),(c['why'],(LM[0],LM[1],5.2))]);dx,dy=shake(T-.27,6)
    v,p=legshot(cam[0]+dx,cam[1]+dy,cam[2]);z=cam[2];mx,my=p(*LM);D=42*z
    if T<.27:u=(T/.27)**1.7;y=lp(52,my,u);s=lp(2.2,1.,u);shadow(v,mx+30*(1-u),my+26*(1-u)+4,D*.5*(.7+.3*u),D*.45*(.7+.3*u),.3+.5*u);btn(v,mx+40*(1-u),y,D*s,.62+T*3.0)
    else:                                                   # it covers the mole exactly, hops off, lies beside it
        q=cl((T-.42)/.42);bx,by=mx,my+q*D*1.32;h=math.sin(math.pi*q)*70 if q<1 else 9*max(0,math.sin((T-.84)*13))*math.exp(-(T-.84)*7);shadow(v,bx+4+h*.2,by+5,D*.52,D*.50,.75-.004*h)
        if T<.42:P_(v,BT['rest'],bx,by-4*math.sin(math.pi*cl((T-.27)/.15)),D/56.)
        elif q<1:btn(v,bx,by-h,D*(1+h*.004),1+round(q*16)/16.)
        else:P_(v,BT['rest'],bx,by-h,D/56.)
        if .27<=T<.52:
            r=(T-.27)*260
            for rr,cc in((r,(255,246,220)),(r*.7,(240,170,130))):cv2.circle(v,(mx,my),int(D*.5+rr),cc,2)
        k=ss(T,1.12,1.4)*(1-ss(T,2.40,2.55))
        if k>0:                                             # same width
            for sx in(-1,1):
                x=int(mx+sx*D*.5);y0,y1=int(my-D*.62),int(my+D*1.95)
                for yy in range(y0,int(lp(y0,y1,k)),8):v[yy:yy+5,x-1:x+2]=(20,8,24);v[yy:yy+4,x:x+1]=(255,250,230)
    if lab:LB(v,t,.06,c['width']-.03,'THE MOLE','ON HER LEG');LB(v,t,c['width'],2.52,'NO WIDER THAN','A SHIRT BUTTON',None,GOLD_)
    return v
# ---------------------------------------------------------------- the lab
def bench():
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.30+.06*noise(H,W,30,4)+.55*np.exp(-((X_-150)**2+(Y_-240)**2)/22000),0,.99),hx('0a1a3a 143060 20508c 3a7cb8 70b0dc b4def4 f0fcff'),.9);x0,x1,y0,y1=92,208,60,440;im[y0+7:y1+9,x0+7:x1+9]=u8(im[y0+7:y1+9,x0+7:x1+9]*.55);g=im[y0:y1,x0:x1];g[:]=u8(g*.35+np.array([232,246,250])*.65);cv2.rectangle(im,(x0,y0),(x1,y1),(60,96,130),2);cv2.line(im,(x0+3,y0+3),(x0+3,y1-4),(255,255,255),2);im[y0+3:y0+70,x0+3:x1-2]=ramp(np.clip(.6+.1*noise(67,x1-x0-5,2,1),0,.99),hx('8aa0b4 b4c4d2 d8e2ea f4f8fa'),.9)
    for j,wd in enumerate((70,52,62)):cv2.rectangle(im,(x0+14,y0+16+j*15),(x0+14+wd,y0+20+j*15),(70,84,120),-1)
    a=np.zeros((H,W),np.uint8);cv2.ellipse(a,(150,270),(40,74),0,0,360,1,-1);a=a>0;s=cv2.resize(HS[118:560,MX_-130:MX_+130],(88,150),interpolation=cv2.INTER_AREA);k=np.zeros((H,W,3),np.uint8);k[195:345,106:194]=s;im[a]=k[a];e=cv2.dilate(a.astype(np.uint8),np.ones((3,3)))>0;im[e&~a]=(150,60,110);return im
MX_=int(MX);BEN=bench()
def lab1(t):
    a=C['why'];b=a+.62
    if t<b:
        z=keys(t,[(a,(1.15,)),(b-.25,(1.3,)),(b,(3.3,))])[0];im=BEN;v,p=view(im,150,lp(250,262,ss(t,a,b)),z);
        for i in range(10):q=RR[i];x,y=int(q[0]*VW),int((q[1]*VH-t*20)%VH);v[y,x]=(255,255,255)
    else:
        z=lp(.66,.60,ss(t,b,b+.6));v,p=scope(t,HS,MX+10,306,z);y0=p(0,126)[1];q=ss(t,C['deep']-.1,C['deep']+.55);ruler(v,196,y0,316,p(0,146)[1]-y0,ss(t,b+.05,b+.35));yy=lp(y0,p(0,YTIP)[1],q)
        if t>C['deep']-.1:measure(v,150,196,y0,p(0,YTIP)[1],q)
    LB(v,t,a+.03,C['deep']-.04,'SO WHY IS THE LAB','MEASURING',None,VIO);LB(v,t,C['deep'],C['cut']-.05,'HOW DEEP','IT GOES?')
    return v
def cutscene(t):
    a=C['cut'];b=C['roof'];l=C['look'];ln=ss(t,a+.05,a+.38);k=ss(t,a+.36,a+1.10)
    cam=[lp(p,q,1) for p,q in zip((0,)*5,keys(t,[(a,(MX,150,.80,84,0)),(a+.36,(MX,160,.86,72,0)),(l+.2,(MX,360,.60,33,-20)),(b-.18,(MX,392,.63,8,-6)),(b,(MX,330,.86,0,0))]))]
    v,p=block(cam,k,None,front=k<1,bg=(30,16,54),line=ln if t<a+.6 else 0,tex=SECT0,topt=TOPB)
    if t<a+.42:x,y=p((SW*ln,Y0,0));blade(v,x+30,y-6,92,24)
    LB(v,t,a+.03,l-.03,'CUT THROUGH','THE SKIN');LB(v,t,l,b-.05,'LOOK FROM','THE SIDE',None,TEA);return v
SECT0=section(0.,0,0,0,0)
SECT0[:126]=(30,16,54)
def ring(v,x,y,r,t,c=(255,236,150)):
    r=int(r+2.5*math.sin(t*9))
    for w,cc in((5,(24,8,24)),(2,c)):cv2.circle(v,(int(x),int(y)),r,cc,w)
def wash(im,m,k,c):q=m&(SD<k);im[q]=u8(im[q]*.6+np.array(c)*.4)
def anat(t):
    c=C;cam=keys(t,[(c['roof'],(MX,330,.86)),(c['roof']+.5,(150,168,1.55)),(c['floor'],(262,172,1.62)),(c['floor']+.55,(230,410,1.05)),(c['bord'],(200,430,1.16)),(c['bord']+.5,(MX-8,214,2.0)),(c['day'],(MX+4,208,2.25))])
    im=section(t,0,0,0,ss(t,c['make'],c['make']+.3))
    if c['nob']<=t<c['floor']:x=lp(-20,SW,(t-c['nob'])/.9);q=EPI&(np.abs(SX-x)<16)&(SD<.55);im[q]=u8(im[q]*.6+np.array([255,244,200])*.42)
    v,p=viewL(im,*cam)
    if c['bord']+.45<t:
        x,y=p(MX,dej(MX)-9);ring(v,x,y,40,t)
    LB(v,t,c['roof']+.03,c['nob']-.03,'ON TOP','A THIN ROOF',p(150,176) if t>c['roof']+.4 else None,GOLD_);LB(v,t,c['nob'],c['floor']-.05,'NO BLOOD VESSELS','',None,GOLD_);LB(v,t,c['floor']+.02,c['full']-.03,'UNDERNEATH','A FLOOR',None,TEA);LB(v,t,c['full'],c['bord']-.05,'FULL OF VESSELS','');LB(v,t,c['bord']+.02,c['make']-.04,'AT THE BORDER','',None,GOLD_);LB(v,t,c['make'],c['day']-.05,'CELLS THAT MAKE','YOUR COLOUR',None,GOLD_);return v
def inset(v,k,x=196,y=70,r=46):
    """the same mole from above, in a round window"""
    im,_=molek(k);s=im[int(mc[1])-100:int(mc[1])+100,int(mc[0])-100:int(mc[0])+100];s=cv2.resize(s,(2*r,2*r),interpolation=0);yy,xx=np.mgrid[-r:r,-r:r];d=np.hypot(xx,yy);cv2.circle(v,(x+3,y+4),r+4,(6,4,16),-1);cv2.circle(v,(x,y),r+4,(246,240,226),-1);q=v[y-r:y+r,x-r:x+r];m=d<r;q[m]=s[m];cv2.circle(v,(x,y),r,(20,10,28),2);cv2.circle(v,(x,y),r+4,(20,10,28),1)
def grow(t):
    c=C
    if t<c['first']:
        a=c['day'];bad=ss(t,a+.45,c['stop']+.35);dx,dy=shake(t-c['stop'],4);v,p=viewL(section(t,0,0,bad,1-bad),*[q+w for q,w in zip(keys(t,[(a,(MX+4,208,2.25)),(c['stop'],(MX,204,2.9)),(c['first'],(MX,204,2.5))]),(dx,dy,0))]);
        if t>c['stop']:ring(v,*p(MX,dej(MX)-10),62,t,(255,96,96))
        LB(v,t,a+.02,c['stop']-.04,'ONE DAY','',None,GOLD_);LB(v,t,c['stop'],c['first']-.05,'A FEW STOP','OBEYING');return v
    if t<c['edge']:
        a=c['first'];s=.10+.90*ss(t,a+.05,c['edge']-.15);v,p=viewL(section(t,s,0,0,0),*keys(t,[(a,(MX,196,2.4)),(c['side']+.5,(MX,232,1.34)),(c['edge'],(MX,240,1.28))]))
        if t<a+.9:pass
        for sx in(-1,1):
            x,y=p(MX+sx*(30+84*s),176);o=int(5*math.sin(t*10));cv2.arrowedLine(v,(x+sx*o,y),(x+sx*(24+o),y),(24,6,20),8,tipLength=.5);cv2.arrowedLine(v,(x+sx*o,y),(x+sx*(24+o),y),(255,226,110),4,tipLength=.5)
        inset(v,.15*s);gauge(v,.04,t);LB(v,t,a+.02,c['side']-.04,'AT FIRST','THEY OFTEN',None,GOLD_);LB(v,t,c['side'],c['edge']-.05,'CREEP SIDEWAYS','UNDER THE ROOF',None,GOLD_);return v
    a=c['edge'];b=c['second'];k=.15+.40*ss(t,a+.05,a+.8)+.45*ss(t,b,b+.75)
    v,p=viewL(molek(k)[0],*keys(t,[(a,(180,280,1.0)),(b,(180,280,1.32)),(c['then'],(190,276,1.56))]))
    if t<b:                                                 # the round outline it used to have
        x,y=p(*mc);z=p(280,0)[0]-p(180,0)[0];r=int(62*z/100.)
        for i in range(0,360,20):cv2.ellipse(v,(x,y),(r,r),0,i+t*30,i+11+t*30,(255,250,230),2)
    elif t<c['then']-.12:ring(v,*p(204,266),58,t)
    LB(v,t,a+.02,b-.04,'THE EDGE','GOES CROOKED');LB(v,t,b,c['then']-.05,'A SECOND COLOUR','SHOWS UP',None,VIO);return v
def deepf(d):return 0 if d<=0 else lp(206,YTIP,cl(d))
def dive(t):
    c=C;a=c['then'];b=c['roads'];d=.06+.72*ss(t,a+.25,b-.1)+.24*ss(t,b,b+.4)
    if t<c['rest']:
        im=section(t,1.,d);
        if t>b+.25:
            k=ss(t,c['blood'],c['blood']+.35);light(im,VEN[int(.5*len(VEN)):],t,max(.06,k),(170,196,255),11)
            if k>.02:light(im,ART[int(.5*len(ART)):],t,k,(255,150,130),8)
            kl=ss(t,c['blood']+.45,c['blood']+.85)
            if kl>.02:light(im,LYM,t,kl,(226,255,140),9)
            for i in range(9):                                 # cells ride away
                u=(t-c['blood']+.35)*.62-i*.085
                if 0<u<1:
                    P=VEN if i%3 else LYM;q=P[int(lp(.52 if i%3 else .15,1,u)*(len(P)-1))];P_(im,BADS[i%2][2],q[0],q[1]+3*math.sin(i*4+t*6))
        v,p=viewL(im,*keys(t,[(a,(MX,190,1.7)),(c['down']+.1,(MX,290,1.12)),(b,(MX+10,330,.98)),(c['blood']-.1,(MX+34,430,1.5)),(c['rest'],(MX+70,440,1.7))]));gauge(v,min(1,.04+.9*d),t)
        if t<b+.3:mmrule(v,p,p(0,deepf(d))[1],t)
        LB(v,t,a+.02,c['down']-.04,'THEN IT TURNS','');LB(v,t,c['down'],b-.05,'GROWS DOWN','INTO THE FLOOR');LB(v,t,b+.02,c['blood']-.05,'THERE ARE','THE ROADS',None,GOLD_);LB(v,t,c['blood'],c['rest']-.04,'BLOOD','AND LYMPH',None,BLU)
        if t>b+.2 and int(t*6)%2:edge(v,(224,30,50))
        return v
    a=c['rest'];e=c['says'];v,p=bodyshot(t,ss(t,a-.05,e-.12),*keys(t,[(a,(440,1240,.70)),(a+.35,(410,960,.46)),(e,(385,790,.345))]));LB(v,t,a+.02,e-.05,'TO THE REST','OF THE BODY');return v
def says(t):
    c=C;a=c['says'];b=c['but'];ph=[0,1,2,1,2,0,1,2,2,1];i=ph[int((t-a)*8.5)%10] if t>a+.15 and t<b-.05 else 0
    if (t-a)>.02 and (t-a)<.09:i=3
    im=SHOP['med'][i].copy()
    for j in range(16):q=RR[60+j];x,y=int((q[0]*W+t*5*q[2])%W),int((q[1]*H-t*9*(.4+q[3]))%H);im[y,x]=(255,240,210)
    v,p=view(im,*keys(t,[(a,(150,232,1.18)),(b,(142,232,1.62))]));z=card(v,t-c['been']+.05,"IT'S BEEN THERE",'FOR YEARS',342) if t>c['been']-.05 else None
    if z and t>b-.32:cross(v,t-b+.30,*z)
    if t<c['been']:LB(v,t,a+.02,c['been']-.04,'SHE SAYS','',None,GOLD_)
    return v
def photos(t):
    c=C;a=c['but'];l=c['lasty'];ch=c['change'];e=c['freeze'];im=WAL.copy();sw=2.2*math.sin(t*3.2);al=1+.05*max(0,math.sin((t-ch)*14)) if t>ch else 1
    z=keys(t,[(a,(150,250,1.12)),(ch,(150,250,1.16)),(e,(150,262,1.30))])[0:3];v,p=view(im,*z)
    for yy,ph in((30,0),(232,2)):cv2.polylines(v,[np.array([(x,int(yy+10*math.sin(x/270*math.pi)+1.2*math.sin(t*4+x*.05+ph))) for x in range(-4,VW+8,8)],np.int32)],False,(20,8,34),4);cv2.polylines(v,[np.array([(x,int(yy+10*math.sin(x/270*math.pi)+1.2*math.sin(t*4+x*.05+ph))) for x in range(-4,VW+8,8)],np.int32)],False,(246,214,120),2)
    d1=ss(t,l-.55,l-.35);d0=ss(t,a-.05,a+.15)
    photo(v,196,int(lp(620,316,d0)),1.,122,120,sw*.8+2,peg=(40,170,150))
    photo(v,76,int(lp(-160,114,d1)),0.,122,120,sw-2,peg=(236,170,50))
    if d0>.9:txt(v,(140,400),'TODAY',VT(32),(255,244,214),'la',(20,8,34))
    if d1>.9:txt(v,(150,64),'LAST',VT(32),(255,244,214),'la',(20,8,34));txt(v,(150,92),'YEAR',VT(32),(255,244,214),'la',(20,8,34))
    if ch>t>l+.05:ring(v,196,306,58,t,(255,96,96))
    if t>ch:
        if int(t*8)%2:edge(v,(236,40,60))
        for r in range(3):
            q=((t-ch)*1.7+r/3)%1;cv2.circle(v,(196,306),int(56+70*q),(255,96,96) if q<.6 else (150,50,90),2)
        LB(v,t,ch+.02,e-.05,'CHANGE IS','THE ALARM',None,RED,194)
    return v
def wrong(t):
    c=C;f,s,p_,e=c['freeze'],c['shave'],c['pho'],c['whole'];VC=(MX,330,.80)
    if t<s:
        k=ss(t,f+.02,f+.45);v,p=viewL(section(t,1,1),*VC);frost(v,p,k,t);nozzle(v,135,int(lp(-20,72,ss(t,f-.05,f+.12))));q=t-f-.36;bx=(108,8,54,66);nm=("DON'T FREEZE IT",'')
        if t>f+.45:glow(v,*p(MX,380),60,.6+.3*math.sin(t*12),(255,70,90))
        a,b=f,s
    elif t<p_:
        k=cl((t-s-.05)/.38);im=section(t,1,1);yc=196;cut=(SY<yc+(MX-SX)*.05)&(SY>TOPc[None,:]-1)&(SX<lp(40,390,k))&(SX>86)&(SX<340);pc=im.copy();im[cut]=SEC[(SY*.6).astype(int),SX.astype(int)][cut];
        im2=np.where((SY<TOPc[None,:]+0)[...,None],im,im);e_=cv2.dilate(cut.astype(np.uint8),np.ones((3,3)))>0;im2[e_&~cut]=(90,14,30);v,p=viewL(im2,*VC);up=int(10+54*ss(t,s+.2,s+.6));m,_=viewL(np.repeat(cut[...,None].astype(np.uint8)*255,3,2),*VC);w,_=viewL(pc,*VC);m=m[...,0]>0;m=np.roll(m,-up,0);w=np.roll(w,-up,0);m[-up:]=False;v[m]=w[m];x,y=p(lp(30,400,k),yc);blade(v,x,y,110,22)
        if k>=1:glow(v,*p(MX,380),60,.6+.3*math.sin(t*12),(255,70,90))
        q=t-s-.42;bx=(60,30,150,70);nm=("DON'T SHAVE",'THE TOP');a,b=s,p_
    else:
        u=cl((t-p_-.25)/.8);v,p=viewL(section(t,1,lp(.55,1,u)),*VC);phone(v,88,120,1.,max(0,1-abs(t-p_-.32)/.09));calpage(v,196,86,(u*2.99)%1);mmrule(v,p,p(0,deepf(lp(.55,1,u)))[1],t);q=t-c['wait']-.02;bx=(46,52,84,136);nm=("DON'T TAKE A",'PHOTO AND WAIT');a,b=p_,e
    cross(v,q,*bx);gauge(v,1 if t<p_ else lp(.6,1,u),t,150 if t<s else 12) if t>=p_ and 0 else None;LB(v,t,a+.02,b-.05,*nm);return v
def whole(t):
    c=C;a=c['whole'];r=c['rim'];e=c['lab'];lf=ss(t,a+.42,e-.05)
    rm=ss(t,a+.0,a+.36);cam=keys(t,[(a,(MX,175,.72,66,0)),(a+.34,(MX,200,.70,54,-6)),(r+.1,(MX,330,.555,25,-19)),(e,(MX,298,.53,21,-24))]);v,p=block(cam,1,185*lf if t>a+.36 else 0.,front=False,bg=(18,40,66),rim=rm if t<a+.5 else 0)
    if t<a+.40:an=2*math.pi*(rm-.5);x,y=p((MX+EA*math.cos(an),Y0,EB*math.sin(an)));cv2.line(v,(x,y),(x+34,y-54),(12,14,30),9);cv2.line(v,(x,y),(x+34,y-54),(196,210,230),5);cv2.line(v,(x,y),(x+9,y-14),(255,255,255),3)
    if t>r:
        ya=Y0-185*lf
        for sx in(-1,1):
            x0,y0=p((MX+sx*EA,ya,0));x1,_=p((MX+sx*104,ya,0))
            for w,cc in((6,(20,6,20)),(3,(255,230,110))):cv2.line(v,(x0,y0-9),(x1,y0-9),cc,w);cv2.line(v,(x0,y0-15),(x0,y0-3),cc,w);cv2.line(v,(x1,y0-15),(x1,y0-3),cc,w)
    LB(v,t,a+.02,r-.03,'CUT IT OUT','WHOLE',None,GRN);LB(v,t,r,e-.05,'WITH A','NARROW RIM',None,GRN);return v
def lab2(t):
    c=C;a=c['lab'];m=c['mm'];b=c['thin'];v,p=scope(t,HS,MX+10,306,lp(1.3,.60,ss(t,a,a+.4)));
    if t>a+.4:
        y0=p(0,126)[1];ruler(v,196,y0,316,p(0,146)[1]-y0,ss(t,a+.4,a+.65));yb=p(0,YTIP)[1];q=ss(t,a+.65,m+.1);measure(v,150,196,y0,yb,q)
        if t>m:
            k=ss(t,m,m+.12);w=int(62*k);v[178:216,48:48+w]=(12,26,32);v[178:180,48:48+w]=(255,206,90)
            if k>.95:txt(v,(79,198),'MM',VT(32),(255,226,150),'mm')
    LB(v,t,a+.02,m-.04,'THEN THE LAB','CAN MEASURE IT',None,VIO);LB(v,t,m,b-.05,'IN MILLIMETRES','',None,VIO);return v
def thin(t):
    c=C;a=c['thin'];b=c['any'];s=ss(t,a-.05,a+.25);v=np.zeros((VH,VW,3),np.uint8);v[:]=ramp(np.clip(.3+.0*DZ+.3*np.exp(-((np.mgrid[0:VH,0:VW][1]-70)**2+(np.mgrid[0:VH,0:VW][0]-180)**2)/16000.),0,.99),hx('05060e 0b0e1c 141a30 202a4a 324066'),.9)
    for im,x,yt,on in((HTN,10,YTHIN,1),(HS,140,YTIP,0)):
        w,h=120,276;y=int(lp(500 if on else -300,48,s));q,p=viewL(im,MX,320,.50);q=q[70:70+h,75:75+w];q=q if on else u8(q*.50+np.array([10,8,24]));ya,yb=max(0,y),min(VH,y+h)
        if yb>ya:
            cv2.rectangle(v,(x-3,y-3),(x+w+2,y+h+2),(150,176,200) if on else (60,70,96),-1);v[ya:yb,x:x+w]=q[ya-y:yb-y]
            if s>.95:y0=p(0,126)[1]-70+y;ruler(v,x+w-24,y0,y+h-6,10*1.,1.);measure(v,x+46,x+w-24,y0,p(0,yt)[1]-70+y,ss(t,a+.2,a+.42),(40,190,130) if on else (230,60,80))
    tick(v,48,268,(t-a-.38)/.14)
    if t>a+.38 and int(t*7)%2:cv2.rectangle(v,(5,43),(134,328),(90,236,170),2)
    LB(v,t,a+.02,b-.05,'THIN IS','THE GOOD NEWS',None,GRN);return v
def sewn(t):
    c=C;a=c['any'];m=c['matters'];e=LOOP
    if t<m:
        im=CLV;z=keys(t,[(a,(150,240,1.12)),(m,(150,236,1.5))]);v,p=view(im,*z);x,y=p(150,232);s=.62*z[2]*lp(1.7,1,ss(t,a-.05,a+.18));shadow(v,x+8,y+12,100*s*1.04,100*s,.8);P_(v,BT['big'],x,y,s);h=25*s
        k=ss(t,a+.2,a+.75)                                    # two stitches pull tight
        for i,(p0,p1) in enumerate((((-1,-1),(1,1)),((1,-1),(-1,1)))):
            q=cl(k*2-i)
            if q>0:A=np.array([x+p0[0]*h*.93,y+p0[1]*h*.93]);B=np.array([x+p1[0]*h*.93,y+p1[1]*h*.93]);thread(v,[A,A+(B-A)*q],max(3,int(9*s)))
        LB(v,t,a+.02,m-.05,'ANY BUTTON','LOOKS SMALL',None,GOLD_);return v
    im=CLO.copy();k=ss(t,m-.05,c['sewn']+.25);yb=lp(186,540,k);BX_=210;P=[]
    lo=[(-15,-15,0.),(15,17,.35)]
    for j,(x0,x1,ph) in enumerate(lo):
        yy=np.arange(168,max(170,yb-j*16),4.);xs=BX_+x0+3*np.sin(yy*.03+j);thread(im,np.stack([xs,yy],1),5)
    if k<1:                                                   # the needle leads
        x,y=BX_-15+3*math.sin(yb*.03),yb;cv2.line(im,(int(x),int(y-4)),(int(x),int(y+62)),(14,14,34),9);cv2.line(im,(int(x),int(y-3)),(int(x),int(y+58)),(196,210,232),5);cv2.line(im,(int(x)-1,int(y)),(int(x)-1,int(y+52)),(255,255,255),1)
    else:thread(im,bez([(BX_-15,532),(BX_-8,556),(BX_+10,548),(BX_+14,520)],14),5);cv2.circle(im,(BX_,546),9,(60,6,24),-1);cv2.circle(im,(BX_,546),7,(226,48,84),-1)
    P_(im,BT['side'],BX_,172);thread(im,bez([(BX_-20,158),(BX_-8,150),(BX_+8,150),(BX_+20,158)],10),6)
    v,p=viewL(im,*keys(t,[(m,(BX_,190,1.7)),(c['sewn'],(BX_,350,.95)),(e-.12,(BX_,372,.80)),(e,(BX_,340,1.0))]))
    y1=p(0,yb)[1];mmrule(v,p,y1,t)
    LB(v,t,m+.02,c['sewn']-.03,'IT MATTERS','',None,RED);LB(v,t,c['sewn'],e-.10,"HOW DEEP","IT'S SEWN",None,RED);return v
def frame(t):
    c=C;t=float(t)
    if t<c['why']:v=hook(t,t)
    elif t>=LOOP:v=hook(0.,t,False)
    elif t<c['cut']:v=lab1(t)
    elif t<c['roof']:v=cutscene(t)
    elif t<c['day']:v=anat(t)
    elif t<c['then']:v=grow(t)
    elif t<c['says']:v=dive(t)
    elif t<c['but']:v=says(t)
    elif t<c['freeze']:v=photos(t)
    elif t<c['whole']:v=wrong(t)
    elif t<c['lab']:v=whole(t)
    elif t<c['thin']:v=lab2(t)
    elif t<c['any']:v=thin(t)
    else:v=sewn(t)
    return cuts(v,t,C,['why',c['why']+.62,'cut','roof','edge','then','rest','says','but','freeze','shave','pho','whole','lab','thin','any','matters',LOOP])
if __name__=='__main__':main('shirtbutton',frame,DUR,sys.argv)
