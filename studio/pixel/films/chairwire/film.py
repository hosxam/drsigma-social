import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/chairwire']
from draw import *
C,DUR=cues('chairwire',dict(why=('so why',0,-.06),touch=('he can',0,-.10),hand=('but the',0,-.06),flag=('like a',0,-.06),follow=('follow the',0,-.08),armpit=('one nerve',0,-.05),winds=('winds around',0,-.10),just=('just nerve',0,-.06),last=('last night',0,-.10),hung=('that arm',0,-.06),edge=('the edge',0,-.10),press=('pressed in',0,-.04),hours=('for hours',0,-.05),slept=('he slept',0,-.10),wire=('so the wire',0,-.08),bruised=('its bruised',0,-.06),order=('the order',0,-.10),reach=('reaches that',0,-.10),stops=('stops',0,-.05),
  sure=('hes sure',0,-.10),face=('but his',0,-.08),speech=('and his',0,-.06),numb=('and theres',0,-.10),back=('on the back',0,-.04),one=('thats one',0,-.12),radial=('the radial',0,-.05),notsure=('not sure',0,-.10),call=('call an',0,-.05),off=('keep the',0,-.10),move=('keep the',1,-.08),check=('check him',0,-.08),usually=('a bruised',0,-.10),weeks=('in six',0,-.08),torn=('a torn',0,-.10),needs=('that needs',0,-.06),woke=('he woke',0,-.10),his=('his hand',1,-.06)),tail=1.0)
c=C
def hangq(t,t0=0.):
    """he tries: a small twitch upward, then it falls back"""
    p=((t-t0)%1.15)/1.15;tr_=math.sin(math.pi*cl(p/.42))**2;return 1.-.13*tr_-.03*math.sin(t*9)*tr_
def swing(t,a):q=t-a;return .5*math.sin(q*9)*math.exp(-q*1.2)
def frame(t):
    if t<c['touch']:                                     # ---- he wakes, lifts both arms, one hand falls
        if t<.72:o=ROOM['wake'][int(round(cl((t-.02)/.62)*12))];im=rm(o,t)
        else:o=ROOM['hang'][int(round(1.5+1.5*math.sin(t*7)*(1 if (t%1.1)<.6 else .3)))] if t<c['why']+.5 or t>9 else ROOM['look'][min(2,int((t-c['why']-.5)*6))];im=rm(o,t)
        hx_,hy_=o['pt']['hand'];s_=shake(t-.60,5);z=keys(t,[(0,(150,262,1.12)),(.32,(122,250,1.12)),(1.1,(122,254,1.13)),(c['why'],(130,254,1.15)),(c['why']+.55,(208,236,1.95)),(c['touch'],(214,236,2.1))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2])
        if .60<t<.86:
            x,y=p(*ROOM['hang'][0]['pt']['hand']);r=int(12+120*(t-.60));cv2.circle(v,(x,y),r+2,(20,8,16),4);cv2.circle(v,(x,y),r+2,(255,240,200),2)
        signal(v,t,0)
        LB(v,t,.06,c['why']-.04,'HE FELL ASLEEP','IN A CHAIR',None,AMB);LB(v,t,c['why'],c['touch']-.04,"WHY WON'T",'HIS HAND LIFT?',None,RED)
    elif t<c['hand']:                                    # ---- thumb meets little finger
        q=ss(t,c['touch']+.25,c['touch']+1.25);i=int(round(8*q-(.9*abs(math.sin((t-c['touch']-1.3)*8)) if t>c['touch']+1.3 else 0)));h=OP[max(0,min(8,i))];im=HBG.copy();dust(im,t,20);h.draw(im)
        v,p=view(im,*keys(t,[(c['touch'],(150,250,1.12)),(c['touch']+1.1,(156,220,1.25)),(c['hand'],(186,196,1.5))]))
        if t>c['touch']+1.28:
            x,y=p(*(np.array(OP[8].jp[1][3])*.5+np.array(OP[8].jp[5][3])*.5));r=int(26+7*math.sin(t*9));cv2.circle(v,(x,y),r,(14,40,40),4);cv2.circle(v,(x,y),r,(120,250,214),2);tick(v,236,50,t-c['touch']-1.32)
        LB(v,t,c['touch']+.04,c['hand']-.04,'THUMB TO LITTLE','FINGER: FINE',None,TEAL)
    elif t<c['follow']:                                  # ---- the hand hangs
        a=c['hand'];q=lp(.12,1.,cl((t-a-.10)/.22)**2) if t<c['flag'] else 1.;q=q+.09*swing(t,a+.32) if t<c['flag'] else hangq(t,c['flag'])+.05*math.sin(t*5)
        im=side(t,q);sk_=shake(t-a-.33,5);z=keys(t,[(a,(160,250,1.10)),(a+.5,(156,262,1.16)),(c['flag'],(150,276,1.35)),(c['follow'],(146,286,1.75))]);v,p=view(im,z[0]+sk_[0],z[1]+sk_[1],z[2]);signal(v,t,0)
        LB(v,t,a+.02,c['flag']-.04,'BUT THE HAND','JUST HANGS',None,RED);LB(v,t,c['flag'],c['follow']-.04,'LIKE A WET FLAG','',None,VIO)
    elif t<c['last']:                                    # ---- the wire, on its true course
        a=c['follow'];th=lp(20,0,ss(t,a,a+.9)) if t<c['winds']-.25 else lp(0,180,ss(t,c['winds']-.25,c['just']+.30));gr=lp(1.10,1.40,ss(t,a+.05,c['armpit']+.3)) if t<c['armpit']+.3 else lp(1.40,1.80,ss(t,c['armpit']+.3,c['winds']-.2)) if t<c['winds']-.2 else lp(1.80,4.4,ss(t,c['winds']-.2,c['just']+.25))
        im,P,tip=arm(t,'hum',th,0,gr if gr<4.3 else 99,0,1. if gr>4.3 else 0);tx=tip or P
        z=keys(t,[(a,(120,110,1.6)),(c['armpit'],(130,130,1.35)),(c['winds'],(150,200,1.18)),(c['just'],(150,250,1.14)),(c['just']+.7,(150,262,1.9)),(c['last'],(150,262,2.25))]);v,p=view(im,*z)
        LB(v,t,a,c['armpit']-.04,'FOLLOW THE WIRE','',None,GOLD);LB(v,t,c['armpit'],c['winds']-.04,'ONE NERVE LEAVES','THE ARMPIT',None,GOLD);LB(v,t,c['winds'],c['just']-.04,'IT WINDS AROUND','THE ARM BONE',None,GOLD);LB(v,t,c['just'],c['last']-.04,'JUST NERVE','ON BONE',p(*P) if t<c['last']-.2 else None,RED)
    elif t<c['edge']:                                    # ---- last night
        o=ROOM['wide'][int(round(1.5-1.5*math.cos(t*2.2)))];im=rm(o,t,'n',lp(11.2,14.0,ss(t,c['last'],c['edge'])))
        v,p=view(im,*keys(t,[(c['last'],(138,240,1.12)),(c['hung'],(150,250,1.18)),(c['edge']-.35,(196,300,1.85)),(c['edge'],(186,300,2.5))]));zs(v,*p(118,214),t)
        LB(v,t,c['last'],c['hung']-.04,'LAST NIGHT','',None,VIO);LB(v,t,c['hung'],c['edge']-.05,'ARM OVER','THE CHAIR BACK',p(181,299) if t>c['hung']+.3 else None,AMB)
    elif t<c['slept']:                                   # ---- the edge presses in
        k=lp(.0,.50,ss(t,c['edge'],c['press']+.05))+.5*ss(t,c['press']+.05,c['hours']+.35);k=round(k*14)/14;im,N,wt=squeeze(t,k,1.);s_=shake(t-c['press']-.1,3)
        v,p=view(im,*keys(t,[(c['edge'],(150,270,1.11)),(c['press'],(150,262,1.18)),(c['hours'],(150,244,1.55)),(c['slept'],(150,238,1.75))]))
        signal(v,t,1-k)
        if k>.3:
            x,y=p(150,int(wt)+26);gy=int(5*math.sin(t*10))
            for dx in(-40,0,40):
                for w_,cc in((9,(16,8,20)),(5,(255,96,70))):cv2.arrowedLine(v,(x+dx,y+40+gy),(x+dx,y+8+gy),cc,w_,tipLength=.5)
        if t>c['hours']-.1:                               # the night runs past
            q=t-c['hours'];cx_,cy_=226,92;hh=lp(14,18,cl(q/.8));cv2.circle(v,(cx_+2,cy_+3),29,(6,6,12),-1);cv2.circle(v,(cx_,cy_),29,(110,60,34),-1);cv2.circle(v,(cx_,cy_),24,(240,232,212),-1)
            for i in range(12):a=i*math.pi/6;v[int(cy_-20*math.cos(a)),int(cx_+20*math.sin(a))]=(40,30,40)
            for a,L_,w_ in((hh/12*2*math.pi,12,3),((hh%1)*2*math.pi,19,2)):cv2.line(v,(cx_,cy_),(int(cx_+L_*math.sin(a)),int(cy_-L_*math.cos(a))),(30,20,36),w_)
        if t>c['press']:edge(v,(200,40,60)) if int(t*6)%2 else 0
        x,y=p(66,112);txt(v,(max(34,x),max(76,y)),'BONE',VT(32),(255,246,226),'mm',(60,34,24))
        LB(v,t,c['edge'],c['hours']-.04,'THE EDGE','PRESSED IN',None,RED);LB(v,t,c['hours'],c['slept']-.04,'FOR HOURS','',None,RED)
    elif t<c['wire']:                                    # ---- too deep to feel it
        o=ROOM['sleep'][int(round(1.5-1.5*math.cos(t*2.6)))];im=rm(o,t,'n',2.5+.2*(t-c['slept']));v,p=view(im,*keys(t,[(c['slept'],(150,250,1.5)),(c['wire'],(146,238,1.85))]));zs(v,*p(150,212),t);signal(v,t,0)
        LB(v,t,c['slept'],c['wire']-.04,'TOO DEEP ASLEEP','TO FEEL IT',None,VIO)
    elif t<c['order']:                                   # ---- not cut, bruised
        b=ss(t,c['bruised']-.05,c['bruised']+.3);im,P=cable(t,1.,.35+.65*b,0,0.,1.);v,p=view(im,*keys(t,[(c['wire'],(150,250,1.12)),(c['bruised'],(150,250,1.25)),(c['order'],(150,250,1.6))]));signal(v,t,0)
        LB(v,t,c['wire'],c['bruised']-.04,"THE WIRE ISN'T",'CUT',None,TEAL);LB(v,t,c['bruised'],c['order']-.04,"IT'S BRUISED",'',p(150,250) if t>c['bruised']+.2 else None,VIO)
    elif t<c['reach']:                                   # ---- the order leaves the brain
        im=head(t,t-c['order']);v,p=view(im,*keys(t,[(c['order'],(MOT[0],MOT[1]+50,1.75)),(c['order']+.55,(150,190,1.35)),(c['reach'],(128,330,1.35))]));signal(v,t,0)
        LB(v,t,c['order'],c['reach']-.04,'THE ORDER LEAVES','HIS BRAIN',None,GOLD)
    elif t<c['sure']:                                    # ---- and dies at the bruise
        im,P,_=arm(t,'full',150,1.,99,2,1.,1.,sp=3.6,t0=c['reach']-.15,first=True);v,p=view(im,*keys(t,[(c['reach'],(150,110,1.6)),(c['stops']-.1,(P[0],P[1]-10,1.75)),(c['stops']+.35,(150,250,1.12)),(c['sure'],(150,260,1.12))]));signal(v,t,0)
        LB(v,t,c['reach'],c['stops']-.04,'IT REACHES','THAT SPOT',None,GOLD);LB(v,t,c['stops'],c['sure']-.04,'AND STOPS','',p(*P) if t>c['stops']+.1 else None,RED)
    elif t<c['numb']:                                    # ---- is it a stroke?
        q=t-c['sure'];tk=(.5+.5*math.sin(t*17))*(.4+.6*abs(math.sin(t*5.3))) if c['speech']<t<c['numb']-.2 else 0;im=face(t,tk*.8 if tk else 0,1. if (t%1.9)<.10 else 0,lp(.9,.3,ss(t,c['face'],c['face']+.3)),(2*math.sin(t*1.3),0),.55*(1-ss(t,c['face'],c['face']+.3)))
        v,p=view(im,*keys(t,[(c['sure'],(150,232,1.12)),(c['face'],(150,232,1.2)),(c['speech'],(150,232,1.22)),(c['speech']+.4,(150,262,1.42)),(c['numb'],(150,264,1.45))]))
        if t<c['speech']:
            k=ss(t,c['face']+.05,c['face']+.35)
            if k>0:
                for yy in(786,729):
                    for s_ in(-1,1):x0,y0=p(*FACE.px(0,yy));x1,_=p(*FACE.px(s_*lp(0,46 if yy>800 else 32,k),yy));cv2.line(v,(x0,y0+(0 if yy>800 else 0)),(x1,y0),(12,60,56),3);cv2.line(v,(x0,y0),(x1,y0),(120,250,214),1);cv2.line(v,(x1,y0-6),(x1,y0+6),(120,250,214),2)
                x0,y0=p(*FACE.px(0,846));_,y1=p(*FACE.px(0,690))
                for y in range(y0,y1,8):v[y:y+4,x0:x0+1]=(120,250,214)
                tick(v,238,48,t-c['face']-.35)
        else:
            x0,y0=20,40;panel(v,x0,y0,176,44);X_w=np.arange(168);am=np.array([15*abs(math.sin((t-i*.006)*13)*math.sin((t-i*.006)*4.1+1)) if t-i*.006>c['speech'] else 0 for i in X_w[::-1]]);yy=(y0+22+am*np.where(X_w%4<2,1,-1)).astype(int);cv2.polylines(v,[np.stack([x0+4+X_w,yy],1).astype(np.int32)],False,(110,250,200),1);tick(v,238,62,t-c['speech']-.35)
        if q<c['face']+.42-c['sure']:b=card(v,q-.05,"IT'S A STROKE",'',286) if 0 else card(v,q-.05,'IT MUST BE','A STROKE',300);cross(v,t-c['face']-.02,*b);j=shake(t-c['face']-.08,4);v=np.roll(v,(int(j[1]),int(j[0])),(0,1))
        LB(v,t,c['face']+.44,c['speech']-.03,'FACE: EVEN','',None,TEAL);LB(v,t,c['speech'],c['numb']-.04,'SPEECH: CLEAR','',None,TEAL)
    elif t<c['one']:                                     # ---- one numb patch
        k=ss(t,c['numb']+.25,c['numb']+.75);im=dorsal(t,k);v,p=view(im,*keys(t,[(c['numb'],(150,250,1.12)),(c['back'],(160,250,1.2)),(c['back']+.6,(190,246,1.75)),(c['one'],(196,246,1.9))]))
        LB(v,t,c['numb'],c['back']-.04,'ONE NUMB PATCH','',p(204,246) if t>c['numb']+.5 else None,VIO);LB(v,t,c['back'],c['one']-.04,'BACK OF THE HAND','BY THE THUMB',p(204,246),VIO)
    elif t<c['notsure']:                                 # ---- it all fits one nerve
        th=lp(180,85,ss(t,c['one']+.1,c['radial']+.15));im,P,_=arm(t,'full',th,0.,99,0,1.,0.,sp=5.);_o=AR['full'][th2i('full',th)]['nerve'];_g=_o['m']&np.isin(_o['b'],(2,3));_y,_x=np.nonzero(_g);_q=ss(t,c['one']+.4,c['radial']);_W=(float(np.median(_x)),float(_y.min())+22);glow(im,*_W,26,(170,130,250),.9*_q);cv2.circle(im,(int(_W[0]),int(_W[1])),int(14+4*math.sin(t*8)),(220,200,255),1);v,p=view(im,*keys(t,[(c['one'],(150,170,1.45)),(c['radial'],(150,250,1.14)),(c['notsure'],(150,280,1.2))]))
        LB(v,t,c['one'],c['radial']-.04,"THAT'S ONE NERVE",'',None,GOLD);LB(v,t,c['radial'],c['notsure']-.04,'THE RADIAL','',None,GOLD,40)
    elif t<c['off']:                                     # ---- in doubt
        q=t-c['notsure'];im=ambul(t,q);v,p=view(im,*keys(t,[(c['notsure'],(150,262,1.12)),(c['off'],(156,262,1.22))]))
        LB(v,t,c['notsure'],c['call']-.03,'NOT SURE?','',None,RED);LB(v,t,c['call'],c['off']-.04,'CALL AN','AMBULANCE',None,RED)
    elif t<c['usually']:                                 # ---- care
        if t<c['move']:im=side(t,hangq(t),cush=True);z=keys(t,[(c['off'],(120,270,1.16)),(c['move'],(136,276,1.12))])
        elif t<c['check']:
            u=.5-.5*math.cos((t-c['move'])*2*math.pi/.86);u=round(u*9)/9;q=lp(.70,.16,u);im=side(t,q,cush=True,helper=(lp(288,292,u),lp(292,198,u)));z=keys(t,[(c['move'],(158,276,1.12)),(c['check'],(170,272,1.16))])
        else:q_=t-c['check'];im=side(t,lp(1.,.70,ss(q_,.12,.45))+.03*math.sin(t*31),cush=True);z=keys(t,[(c['check'],(176,272,1.3)),(c['usually'],(196,262,1.5))])
        v,p=view(im,*z);signal(v,t,0 if t<c['check'] else lp(0,.25,ss(t,c['check']+.1,c['check']+.5)))
        LB(v,t,c['off'],c['move']-.04,'KEEP THE','PRESSURE OFF',None,TEAL);LB(v,t,c['move'],c['check']-.04,'KEEP THE HAND','MOVING',None,TEAL);LB(v,t,c['check'],c['usually']-.04,'CHECK HIM AGAIN','',None,AMB)
    elif t<c['torn']:                                    # ---- a bruise comes back
        a=c['usually'];k=ss(t,a+.15,c['weeks']+.35);wk=int(1+7*cl((t-a-.1)/(c['weeks']+.75-a-.1))+.02);wf=(cl((t-a-.1)/(c['weeks']+.75-a-.1))*7)%1
        if t<c['weeks']+.05:im,P=cable(t,1-k,1-k,0,cl(k*1.25-.1),1-k);v,p=view(im,*keys(t,[(a,(150,250,1.5)),(c['weeks'],(150,250,1.14))]))
        else:q=lp(.75,.06,ss(t,c['weeks']+.10,c['weeks']+.62));im=side(t,q);v,p=view(im,*keys(t,[(c['weeks'],(166,270,1.12)),(c['torn'],(170,262,1.18))]))
        signal(v,t,lp(.25,1,ss(t,a+.1,c['weeks']+.6)));calendar(v,146,252,wk,cl(wf*4) if wk<8 else 1,wk>=6)
        LB(v,t,a,c['weeks']-.04,'A BRUISED NERVE','USUALLY RETURNS',None,TEAL);LB(v,t,c['weeks'],c['torn']-.04,'IN 6 TO 8 WEEKS','',None,TEAL)
    elif t<c['woke']:                                    # ---- torn is different
        q=t-c['torn'];cl_=ss(t,c['needs']+.15,c['woke']-.12)
        if t<c['needs']:im,_=cable(t,0,.25,lp(4,46,ss(q,.05,.28)),0.)
        else:
            im,g=torn(t,t-c['needs'],cl_);o_=lp(70,0,ss(t,c['needs'],c['needs']+.25));forceps(im,204+o_,250-g-14,1,.3);forceps(im,96-o_,250+g+14,-1,.3)
        s_=shake(t-c['torn']-.12,5);z=keys(t,[(c['torn'],(150,250,1.12)),(c['needs'],(150,250,1.18)),(c['woke'],(150,250,1.42))]);v,p=view(im,z[0]+s_[0],z[1]+s_[1],z[2])
        LB(v,t,c['torn'],c['needs']-.04,'A TORN NERVE','IS DIFFERENT',None,RED);LB(v,t,c['needs'],c['woke']-.04,'THAT NEEDS','A SURGEON',None,RED)
    else:                                                # ---- loop: he nods off again
        d0=DUR-.80
        if t<d0:o=ROOM['look' if t<c['his'] else 'hang'][min(2,int((t-c['woke'])*5)) if t<c['his'] else int(round(1.5+1.5*math.sin(t*5)*.4))]
        else:o=ROOM['doze'][int(round(9*cl((t-d0)/(DUR-.08-d0))))]
        im=rm(o,t,'a',9.4 if t<d0 else lp(9.4,6.6,ss(t,d0,DUR-.05)));v,p=view(im,*keys(t,[(c['woke'],(150,240,1.12)),(c['his'],(166,246,1.25)),(c['his']+.55,(206,240,1.9)),(d0+.05,(206,240,1.9)),(DUR-.05,(150,262,1.12))]))
        if c['his']<t<d0+.2:zs(v,*p(*ROOM['hang'][0]['pt']['hand']),t,3)
        signal(v,t,0)
        LB(v,t,c['woke'],c['his']-.04,'HE WOKE UP','HOURS AGO',None,AMB);LB(v,t,c['his'],DUR-.15,'HIS HAND IS','STILL ASLEEP',None,VIO)
    return cuts(v,t,C,['touch','hand','follow','last','edge','slept','wire','order','reach','sure','numb','one','notsure','off','usually','weeks','torn','woke'])
if __name__=='__main__':main('chairwire',frame,DUR,sys.argv)
