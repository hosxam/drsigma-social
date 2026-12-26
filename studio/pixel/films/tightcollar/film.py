"""Her thyroid surgery went well. Three hours later a collar that isn't there is closing on her windpipe. The airway bar is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/tightcollar']
from scen import *
C,DUR=cues('tightcollar',dict(three=('three hours',0,-.08),tight=('her collar',0,-.04),isnt=('she isnt',0,-.06),go=('go in',0,-.10),one=('one small',0,-.12),bleed=('to bleed',0,-.02),arm=('on your',0,-.10),but=('but here',0,-.10),sewn=('sewn',0,-.10),so=('so the',0,-.10),wind=('it pushes',0,-.10),veins=('and it',0,-.08),fluid=('now fluid',0,-.10),lining=('the lining',0,-.06),pipe=('the pipe',0,-.10),outs=('outside',0,-.10),ins=('inside',1,-.12),noise=('so now',0,-.10),ct=('somebody',0,-.10),grow=('but a',0,-.08),noisy=('and a',0,-.06),sure=('that is',0,-.06),scan=('and a',1,-.10),lose=('lose',0,-.06),call=('call the',0,-.10),ana=('and the',1,.10),oxy=('give oxygen',0,-.10),open=('and open',0,-.10),here=('right here',0,-.06),skin=('skin first',0,-.12),mus=('then the',0,-.12),let=('let the',0,-.10),vess=('the bleeding',0,-.10),wait=('can',0,-.04),next=('her next',0,-.10),takes=('she takes',0,-.10),quiet=('a quiet',0,-.06),off=('the collar',0,-.10)),tail=1.05)
c=C
KF=[(0,1.),(c['three'],.96),(c['tight'],.90),(c['go'],.84),(c['bleed'],.82),(c['but'],.80),(c['so'],.74),(c['wind'],.66),(c['veins'],.52),(c['fluid'],.48),(c['lining'],.44),(c['pipe'],.30),(c['noise'],.26),(c['call'],.20),(c['open'],.17),(c['mus'],.15),(c['let']+.15,.14),(c['let']+.85,.74),(c['next'],.78),(c['quiet'],.88),(DUR,.92)]
LV=lambda t:float(np.interp(t,[a for a,_ in KF],[b for _,b in KF]))
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
def tick(v,t,t0,x,y,s):
    u=ss(t,t0,t0+.15)
    if u<=0:return
    w=236;x=int(lp(-240,x,u));a,b=max(0,x),min(VW,x+w);v[y+4:y+40,max(0,x+4):min(VW,b+4)]=(8,6,20);v[y-2:y+38,max(0,a-2):b+2]=INK;v[y:y+36,a:b]=(18,40,60)
    if u<1:return
    v[y+6:y+30,x+6:x+30]=(240,240,250);v[y+8:y+28,x+8:x+28]=(18,40,60);k=ss(t,t0+.18,t0+.34);txt(v,(x+40,y+19),s,VT(32),(255,240,214),'lm')
    if k>0:
        p=np.array([(x+10,y+18),(x+16,y+26),(x+30,y+5)],float);q=[p[0],p[0]*(1-min(1,k*2))+p[1]*min(1,k*2)]
        if k>.5:q.append(p[1]*(2-2*k)+p[2]*(2*k-1))
        cv2.polylines(v,[np.array(q).astype(np.int32)],False,(255,96,90),4)
def frame(t):
    t=float(t);nb=True
    if t<c['go']:                                            # the collar snaps shut
        q=ss(t,.16,.36);k=ss(t,0,.34);T2=c['tight'];sq=.80*q+.20*ss(t,T2+.12,T2+.34)+.02*math.sin(t*9)*(t>T2+.3);I=c['isnt'];gone=ss(t,I+.35,I+.75)
        im=person(t,worry=.45+.55*ss(t,.3,.5),gaze=(0,-.05) if t<c['three'] else (.10*math.sin(t*2.2),.02),pale=.05)
        if gone<1:collar(im,t,sq,al=1-gone)
        if gone>.15:collar(im,t,sq,dash=True)
        rings(im,CX,CY+10,t,.36);rings(im,CX,CY+10,t,T2+.32)
        away=ss(t,I+.05,I+.45);hand(im,k*(1-.7*away),lp(120,20,k)+30*away+1.0*math.sin(t*23)*(1-away),lp(120,24,k)+40*away,lp(-22,0,k)-10*away)
        dx,dy=shake(t-.36,4) if t<T2 else shake(t-T2-.32,3);z=keys(t,[(0,(150,262,1.12)),(.5,(150,268,1.22)),(c['three'],(150,262,1.14)),(T2,(150,250,1.25)),(T2+.5,(148,262,1.5)),(I,(148,258,1.42)),(c['go'],(148,268,1.55))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        L_(v,t,.06,'three','HER SURGERY','WENT WELL',None,TEALC);L_(v,t,'three','tight','THREE HOURS','LATER',None,GOLD);L_(v,t,'tight','isnt','MY COLLAR IS','TOO TIGHT',None,RED);L_(v,t,'isnt','go','SHE ISN\'T','WEARING ONE',None,RED)
    elif t<c['one']:                                         # inset: the front of the neck, then in
        a=c['go'];b=c['one'];im=person(t,worry=.8);im=_dim(im,.5);r=lp(20,118,ss(t,a,a+.28));lens(im,neckskin(.1,t=t),150,250,r,150,162,.86);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.7,(150,250,1.3)),(b-.12,(150,250,1.6)),(b+.02,(150,252,5.2))]));L_(v,t,'go','one','GO IN UNDER','THE STITCHES',None,TEALC,.1 and 366,.15)
    elif t<c['arm']:                                         # thyroid gone, one vessel bleeds
        a=c['one'];b=c['bleed'];li=ss(t,a+.25,a+1.0)**1.4;f=.0 if t<b else .14*ss(t,b+.1,c['arm']);im=neck(t,f,ghost=1-li*.6 if li<1 else 0,lift=li,drip=1. if t>a+1.05 else 0);tx,ty=NK['tip'];v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.9,(156,248,1.2)),(b,(tx-14,ty+14,2.1)),(c['arm'],(tx-14,ty+16,2.4))]));L_(v,t,a+.05,'arm','A SMALL VESSEL','STARTS TO BLEED',None,RED)
    elif t<c['but']:
        a=c['arm'];q=ss(t,a+.15,a+1.2);v,p=view(arm(t,q),*keys(t,[(a,(150,250,1.14)),(c['but'],(176,268,1.42))]));L_(v,t,'arm','but','ON YOUR ARM','A BRUISE',None,GOLD)
    elif t<c['wind']:                                        # the sealed space
        a=c['but'];s=c['sewn'];b=c['so'];f=lp(.11,.24,ss(t,a,b)) if t<b else lp(.24,.62,cl((t-b)/(c['wind']-b)));im=fillim(f)
        if s+.05<t<b:
            u=.5+.5*math.sin((t-s)*7-1.5)
            if u>.1:im=np.where((DZ<u)[...,None],AX['seam'],im)
            for yy in(88,116):cv2.ellipse(im,(150,yy+8),(int(24+4*u),int(17+3*u)),0,0,360,(255,226,120),2)
        g=max(.12,f);bx=lp(203,150,ss(f,.15,.75));cellsin(im,t,bx,lp(206,190,ss(f,.1,.6)),86*g**.8*.8,62*g**.8*.72,int(2+26*g*(g>.2)))
        if t>b:
            for x,y,dx,dy in((150,128,0,-1),(92,196,-1,-.1),(210,196,1,-.1)):
                k=.5+.5*math.sin((t-b)*9);arrow(im,x+dx*8*k,y+dy*8*k,dx,dy,24,(255,206,80),7)
        dx,dy=shake(t-s-.05,2.5);z=keys(t,[(a,(150,220,1.14)),(s-.1,(150,150,1.5)),(b-.1,(150,142,1.75)),(b+.4,(150,200,1.35)),(c['wind'],(150,206,1.28))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,'but','sewn','BUT HERE','THE LAYERS ARE',None,GOLD);L_(v,t,'sewn','so','SEWN SHUT','',None,GOLD);L_(v,t,'so','wind','NOWHERE','TO GO',None,RED)
    elif t<c['fluid']:                                       # it squeezes: the real windpipe, then the vein
        a=c['wind'];b=c['veins'];q=lp(.36,.80,ss(t,a+.05,b)) if t<b else lp(.80,1.,ss(t,b,c['fluid']-.2));pu=.5+.5*math.sin(t*8);im=neck(t,q)
        if t<b:
            for s in(-1,1):arrow(im,150+s*(40-6*pu),352,-s,0,34,(255,206,80),9)
        else:
            im=fillim(lp(.45,1.,ss(t,b+.1,c['fluid']-.5)))
            for s in(-1,1):arrow(im,150+s*(94+5*pu),238+4*pu,s*.75,.65,26,(255,206,80),7)
            for j in range(9):q_=(t*.7+j/9)%1;x_=262+(1 if j%2 else -1)*(4+13*q_);y_=262+(j%3-1)*4;w_=1-ss(t,b+.4,c['fluid']-.5);cv2.circle(im,(int(x_),int(y_)),2,(170,190,255),-1) if w_>.3 else None
        for j in range(26 if t<b else 0):                                   # blue blood heaps up above the pinch
            a_,b_,c_,d_,e_=RR[200+j];s=-1 if j%2 else 1;p_=(t*.5+a_)%1;yy=10+190*(1-(1-p_)**(1+1.6*(t>b)));xx=150+s*(140+(b_-.5)*14);cv2.circle(im,(int(xx),int(yy)),2,(16,20,70),-1);im[int(yy)-1,int(xx)]=(200,216,255)
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b-.02,(150,318,1.55)),(b,(222,240,1.5)),(c['fluid'],(228,250,2.0))]));L_(v,t,'wind','veins','IT PUSHES ON','THE WINDPIPE',None,RED);L_(v,t,'veins','fluid','AND ON THE VEINS','OF HER THROAT',None,(70,110,214))
    elif t<c['pipe']:                                        # close up: the lining
        a=c['fluid'];b=c['lining'];q=.18*ss(t,a,b)+.82*ss(t,b+.1,c['pipe']-.1);im=pick(AX['z'],q).copy();n=int(22*ss(t,a,c['pipe']-.2))
        for j in range(26):
            if j>n:break
            a_,b_,c_,d_,e_=RR[260+j];an=a_*6.283;r1=lp(.90,.62,b_*(.3+.7*q));u=ss(t,a+.06*j*1.2,a+.06*j*1.2+.4);w=2*math.sin(t*3+j);x=148+math.cos(an)*(lp(150,69*r1,u))+w*.5;y=274+math.sin(an)*(lp(150,66*r1,u))*(1 if math.sin(an)<.5 else .78)+w*.4;cv2.circle(im,(int(x),int(y)),4,(20,50,96),-1);cv2.circle(im,(int(x),int(y)),3,(120,200,240),-1);im[int(cl(y,1,518))-1,int(cl(x,1,298))-1]=(240,252,255)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(149,262,1.2)),(c['pipe'],(149,264,1.36))]));L_(v,t,'fluid','lining','FLUID','GETS STUCK',None,(70,150,214));L_(v,t,'lining','pipe','THE LINING','SWELLS',None,RED)
    elif t<c['noise']:                                       # both at once
        a=c['pipe'];o=c['outs'];i_=c['ins'];im=AX['z'][-1].copy();pu=.5+.5*math.sin(t*9)
        if t>o:
            for dx,dy in((1,0),(-1,0),(0,1)):k=ss(t,o,o+.15);R_=(90,90,100)[0 if dx else 2]+40*(1-k)-6*pu;arrow(im,148-dx*R_,268-dy*R_,dx,dy,34,(255,206,80),10)
        if t>i_:
            for an in(-2.36,-.78,2.36,.78):k=ss(t,i_,i_+.15);r=lp(62,42,k)-3*pu;x,y=148+r*math.cos(an),272+r*math.sin(an);arrow(im,x,y,-math.cos(an),-math.sin(an),28,(255,96,90),7)
        v,p=view(im,*keys(t,[(a,(149,264,1.36)),(o,(149,262,1.10)),(c['noise']-.12,(149,264,1.12)),(c['noise'],(149,270,2.0))]));L_(v,t,'pipe','outs','SQUEEZED','',None,RED);L_(v,t,o,i_,'FROM OUTSIDE','',None,GOLD);L_(v,t,i_,'noise','AND FROM','INSIDE',None,RED)
    elif t<c['ct']:                                          # the noise
        a=c['noise'];im=person(t,worry=1.,breath=2.4,pale=.25,gaze=(0,-.1));collar(im,t,1.,al=.55);x,y=147,206;noisy(im,t,x,y+4,ss(t,a+.1,a+.5),d0=26);hand(im,1.,22+math.sin(t*21),26)
        v,p=view(im,*keys(t,[(a,(150,240,1.16)),(c['ct'],(150,222,1.45))]));L_(v,t,'noise','ct','EVERY BREATH IN','MAKES A NOISE',None,RED)
    elif t<c['grow']:
        a=c['ct'];v,p=view(scanroom(t,.45*ss(t,a,c['grow'])),*keys(t,[(a,(150,250,1.12)),(c['grow'],(156,240,1.24))]));card(v,t-a-.25,'GET A C.T.','TO BE SURE',326)
    elif t<c['scan']:                                        # two signs are enough
        a=c['grow'];b=c['noisy'];s=c['sure'];im=person(t,worry=1.,breath=2.4,pale=.3);im=_dim(im,.28);q=lp(.1,1.,ss(t,a+.05,b));
        if t<b+.05:lens(im,neckskin(q,t=t),150,250,112*ss(t,a,a+.2),150,158,.80);
        if t<b:
            for j in range(2):u=((t*1.3+j*.5)%1);cv2.ellipse(im,(150,256),(int(56+26*u),int(26+16*u)),0,0,360,(255,150,120),2)
        else:noisy(im,t,147,210,1.)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(b,(150,252,1.24)),(b+.02,(150,216,1.3)),(c['scan'],(150,222,1.45))]));tick(v,t,a+.1,17,318,'A GROWING NECK');tick(v,t,b+.02,17,362,'A NOISY BREATH')
        if t>s:LB(v,t,s+.02,c['scan']-.04,'THAT IS SURE','',None,RED,66)
    elif t<c['call']:                                        # do not send her there
        a=c['scan'];l=c['lose'];u=.45+.55*ss(t,a,l);im=scanroom(t,u);im=_dim(im,.30*ss(t,l-.3,l+.2),(60,0,20));v,p=view(im,*keys(t,[(a,(156,240,1.2)),(c['call'],(150,262,1.5))]));x=card(v,9 if t>a+.1 else t-a,'GET A C.T.','',96) if False else None;L_(v,t,'scan','lose','A SCANNER IS','A BAD PLACE',None,RED);L_(v,t,'lose','call','TO LOSE','AN AIRWAY',None,RED);B_=(26,70,218,56);q=t-a
        v[B_[1]+4:B_[1]+B_[3]+4,B_[0]+4:B_[0]+B_[2]+4]=(8,6,20);v[B_[1]-2:B_[1]+B_[3]+2,B_[0]-2:B_[0]+B_[2]+2]=INK;v[B_[1]:B_[1]+B_[3],B_[0]:B_[0]+B_[2]]=CREAM[B_[1]:B_[1]+B_[3],B_[0]:B_[0]+B_[2]];txt(v,(135,98),'GET A C.T.',VT(48),(22,18,30),'mm');cross(v,q-.45,*B_)
    elif t<c['oxy']:
        a=c['call'];im=BGL.copy();dust(im,t);v,p=view(im,150,260,1.12+.05*(t-a));call(v,t,0,22,78,'SURGEON',a+.08);call(v,t,1,22,250,'ANAESTHETIST',c['ana'])
        LB(v,t,a+.05,c['oxy']-.04,'CALL THEM NOW','',None,TEALC,396) if False else None
    elif t<c['open']:
        a=c['oxy'];k=ss(t,a+.05,a+.3);im=person(t,worry=.9,breath=2.,pale=.2,mask=k>=1,tube=k>=1)
        if k<1:
            z=person(t,worry=.9,breath=2.,pale=.2,mask=True,tube=True);dy=int((1-k)*150);m=np.zeros((H,W),bool);m[150:252,96:200]=True;m&=(np.hypot((X-147)/44,(Y-200)/46)<1);w=np.roll(m,dy,0);im[w]=np.roll(z,dy,0)[w]
        for j in range(12):
            q=(t*1.2+j/12)%1;x=lp(312,150,q);y=lp(330,232,q**.8)
            if k>=1:cv2.circle(im,(int(x),int(y)),2,(230,255,250),-1)
        v,p=view(im,*keys(t,[(a,(150,232,1.16)),(c['open'],(150,216,1.42))]));L_(v,t,'oxy','open','GIVE OXYGEN','',None,TEALC)
    elif t<c['skin']:                                        # at the bedside
        a=c['open'];h=c['here'];im=person(t,worry=.8,mask=True,tube=True);im=_dim(im,.42);n=int(np.clip((t-h+.12)/.13,0,6));r=118*ss(t,a,a+.22);lens(im,neckskin(1.,cut=n,t=t),150,262,r,150,166,.88)
        X_c=[80+i*20 for i in range(8)];jx=min(n,7);sx=150+(X_c[jx]-150)*.88;yy=262+(_w(X_c[jx])+6-166)*.88;ph=((t-h+.12)/.13)%1 if t>h-.12 else 0.;u=ss(t,a+.15,a+.5)
        if u>0:glove(im,'gp',lp(330,sx+44,u),lp(420,yy+16,u),.62,8,False,'sc',ph)
        if u>0:glove(im,'gf',lp(-40,52,u),lp(430,330,u),.60,-14,True)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['skin']-.12,(150,264,1.36)),(c['skin'],(150,262,2.6))]));L_(v,t,'open','here','OPEN THE WOUND','',None,RED,66);L_(v,t,'here','skin','RIGHT HERE','',None,RED,66)
    elif t<c['vess']:                                        # skin, muscle, clot
        a=c['skin'];b=c['mus'];l=c['let'];pu=.5+.5*math.sin(t*9)
        if t<b:
            q=ss(t,a+.18,a+.62);im=(AX['lin'][-1] if q<=.05 else pick(AX['sk'],q)).copy()
            if q>.05:
                fl=(t-a-.25)*150
                if fl<150:cv2.polylines(im,[np.array([(136,82-fl*.6),(146,70-fl),(158,78-fl*1.1),(166,66-fl)]).astype(np.int32)],False,INK,6);cv2.polylines(im,[np.array([(136,82-fl*.6),(146,70-fl),(158,78-fl*1.1),(166,66-fl)]).astype(np.int32)],False,(90,150,246),3)
                for s in(-1,1):arrow(im,150+s*(62+6*pu),66,s,0,24,(120,236,216),7)
        elif t<l:
            q=ss(t,b+.2,b+.75);im=(AX['sk'][-1] if q<=.05 else pick(AX['mu'],q)).copy()
            if q>.05:
                for s in(-1,1):arrow(im,150+s*(62+6*pu),102,s,0,24,(120,236,216),7)
        else:
            q=ss(t,l+.10,l+.80);im=pick(AX['ev'],q).copy();yy=lp(128,-70,ss(t,l+.05,l+.95)**1.25);ne=math.exp(-((yy-92)/38)**2);clotout(im,150+3*math.sin(t*7),yy,lp(1.02,.50,ne),lp(.86,1.12,ne),12*math.sin(t*3)) if yy>-60 else None
            if t>l+.55:rings(im,g_x,g_y,t,l+.6,(150,250,226))
        z=keys(t,[(a,(150,176,1.6)),(a+.35,(150,186,1.34)),(b,(150,188,1.32)),(l,(150,190,1.30)),(l+.6,(150,206,1.18)),(c['vess'],(150,232,1.45))]);dx,dy=shake(t-l-.62,3);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        L_(v,t,'skin','mus','SKIN FIRST','',None,TEALC);L_(v,t,'mus','let','THEN THE','MUSCLE LAYER',None,TEALC);L_(v,t,'let','vess','LET THE','CLOT OUT',None,TEALC)
    elif t<c['next']:                                        # theatre comes after
        a=c['vess'];im=doors(t);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['next'],(150,206,1.17))]));r=lp(0,64,ss(t,a+.06,a+.26));tx,ty=NK['tip'];lens(v,neck(t,.06,drip=1.),135,268,r,int(tx)-6,int(ty)+14,1.5);L_(v,t,'vess','wait','THE VESSEL','',None,GOLD);L_(v,t,'wait','next','THE VESSEL','CAN WAIT',None,GOLD)
    else:                                                    # her next breath
        a=c['next'];b=c['takes'];q=c['quiet'];o=c['off'];im=person(t,worry=lp(.6,0,ss(t,b,q)),smile=.55*ss(t,q,o),pale=.15*(1-ss(t,b,q)),breath=2.2 if t<q else 1.6,gaze=(0,-.02),mask=True,tube=True);fall=max(0,t-o-.25);op=ss(t,o,o+.25)
        if t<o:collar(im,t,lp(1.,.86,ss(t,b,q)),al=lp(.55,.40,ss(t,b,q)))
        elif fall<.75:collar(im,t,.86-.25*op,0,520*fall*fall*1.1,.55*fall*2.2,op,al=.75)
        if t>b:noisy(im,t,147,210,ss(t,b,b+.25)*(1-ss(t,DUR-.5,DUR-.2)),True,.62,44)
        k=ss(t,DUR-.30,DUR-.02)
        if k>0:hand(im,0,lp(210,120,k),lp(200,120,k),-22)
        v,p=view(im,*keys(t,[(a,(150,224,1.42)),(b,(150,224,1.36)),(o,(150,244,1.24)),(DUR-.05,(150,262,1.12))]));L_(v,t,'next','takes','HER NEXT BREATH','CAN\'T',None,RED);L_(v,t,'takes','quiet','SHE TAKES ONE','',None,TEALC);L_(v,t,'quiet','off','A QUIET ONE','',None,TEALC);L_(v,t,'off',DUR-.12,'THE COLLAR','IS OFF',None,TEALC)
    v=cuts(v,t,C,['go','one','arm','but','wind','veins','fluid','noise','ct','grow','scan','call','oxy','open','skin','vess','next']);bar(v,t,LV(t));return v
g_x,g_y=150,250
from scen import _dim,_w
if __name__=='__main__':main('tightcollar',frame,DUR,sys.argv)
