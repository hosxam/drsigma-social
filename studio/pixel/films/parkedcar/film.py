"""Two women lose their cars. One recall is slow, one was never stored. The question is the daily life, not the car."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/parkedcar']
from scen import *
C,DUR=cues('parkedcar',dict(two=('neither',0,-.08),why=('why is only',0,-.06),first=('the first one',0,-.08),ten=('ten minutes',0,-.08),there=('there it is',0,-.07),lvl=('level two',0,-.05),sec=('the second one',0,-.08),bus=('waits for',0,-.05),rem=('she doesnt',0,-.08),drove=('she drove',0,-.05),think=('think of',0,-.08),lib=('as a library',0,-.05),ina=('in the first',0,-.08),slow=('is slow',0,-.05),shelf=('but the book',0,-.06),norm=('thats normal',0,-.08),inb=('in the second',0,-.08),never=('never reached',0,-.05),part=('the part of',0,-.08),files=('files each',0,-.05),lose=('is losing',0,-.08),score=('so trust',0,-.08),low=('low memory',0,-.05),no=('score no',0,.30),night=('that can',0,-.08),ear=('or a bad ear',0,-.06),ask=('ask her',0,-.08),bills=('who pays',0,-.08),cook=('who cooks',0,-.08),run=('when she',0,-.08),dem=('thats dementia',0,-.06),word=('and before',0,-.08),look=('look for',0,-.06),thy=('her thyroid',0,-.08),b12=('vitamin',0,-.10),dep=('depression',0,-.08),tab=('her tablets',0,-.08),losing=('losing the car',0,-.08),can=('can she',0,-.08)),1.1)
c=C;LOOP=DUR-.46;LBL=LB;cyc=lambda t,n:int(t)%n
_q=pk('bcar');BCAR=cv2.resize(LEV['im'][60:150,20:172],(176,104),interpolation=0).copy();BCAR[66:]=BCAR[66:]//3+np.array([70,62,92],np.uint8);shad(BCAR,88,84,74,12);BCAR[_q['m']]=_q['im'][_q['m']]
def tq(x):return np.clip(x,0,255).astype(np.uint8)
def tint(v,col,a):v[:]=tq(v*(1-a)+np.array(col)*a);return v
# ---- the hook: two keys, no answer
PRESS_A=(.26,1.02,2.55,3.55);PRESS_B=(.30,1.72,2.36,3.62)
def hooks(t):
    """deck, both women, arms come up in the first fifth of a second"""
    im=DK.copy();u=t/.22;i=0 if u<.35 else 1 if u<.75 else 2;f=lambda PR:any(0<=t-p<.14 for p in PR)
    a=i if i<2 else (3 if t>1.1 or f(PRESS_A) else 2);b=i if i<2 else (3 if t>1.9 or f(PRESS_B) else 2)
    if (t*.4)%1<.045 and t>.5:a=4
    if (t*.4+.5)%1<.045:b=4
    ja=int(f(PRESS_A));jb=int(f(PRESS_B));A,B=HOOK['A'][a],HOOK['B'][b];person(im,A,0,ja+int(round(.6*math.sin(t*2.2))),50);person(im,B,0,jb+int(round(.6*math.sin(t*2.2+2))),46);dust(im,t);return im,A['pt'][0],B['pt'][0]
def signals(v,q,t,pa,pb,z,both=(1,1)):
    for on,p,PR in((both[0],pa,PRESS_A),(both[1],pb,PRESS_B)):
        x,y=q(*p);k=False
        for s in PR:
            if on and 0<=t-s<.62:rings(v,x,y,t-s,(255,214,120),3,95)
            k|=0<=t-s<.16
        led(v,x,y,k,z)
def qmark(v,x,y,t,s=1.):
    y=int(y+3*math.sin(t*4));
    for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(3,3)):txt(v,(x+dx,y+dy),'?',VT(48),(24,10,30),'mm')
    txt(v,(x,y),'?',VT(48),(255,226,130),'mm')
def frame(t):
    t=float(t)
    if t<c['first'] or t>=LOOP:
        T=t if t<LOOP else 0.;im,pa,pb=hooks(T);dx,dy=shake(T-.27,3)
        z=keys(T,[(0,(282,250,1.20)),(.30,(282,256,1.34)),(1.1,(258,262,1.56)),(c['two'],(260,262,1.60)),(c['two']+.34,(322,274,1.95)),(c['why'],(324,274,2.05)),(c['why']+.36,(284,250,1.24)),(c['first'],(284,256,1.36))])
        v,q=viewL(im,z[0]+dx,z[1]+dy,z[2]);signals(v,q,T,pa,pb,z[2]);LBL(v,T,.05,c['two']-.04,"SHE CAN'T FIND",'HER CAR',None,RED);LBL(v,T,c['two'],c['why']-.04,'NEITHER CAN','THIS WOMAN',None,BLU)
        if T>c['why']:
            LBL(v,T,c['why'],c['first']-.04,'WHY IS ONLY','ONE OF THEM ILL?',None,GOLD)
            for s in('A','B'):h=HOOK[s][2]['pt'][1];x,y=q(h[0],h[1]-46);qmark(v,x,y,T+(s=='B'))
    elif t<c['there']:                                     # up and down, ten minutes
        a=c['first'];n=c['ten'];m=.98
        if t<n:
            k=(t-a);d='r' if k<m else 'l';x=lp(-150,60,k/m) if k<m else lp(60,-190,(k-m)/m)
            im=DK.copy();s=WALK[d][int(t*8)%8];person(im,s,x+30,0,44);dust(im,t);fx=s['pt'][-1][0]+x+30;v,q=viewL(im,lp(fx,300,.30),268,1.50)
            LBL(v,t,a+.03,n-.04,'SHE WALKS','UP AND DOWN',None,GOLD)
        else:
            u=ss(t,n,c['there']);im=DK.copy();b_=viewL
            for g in range(3,-1,-1):                       # time runs: she leaves herself behind
                T=t-g*.07;k=((T-n)*2.1)%2;d='r' if k<1 else 'l';x=lp(-170,190,k) if k<1 else lp(190,-170,k-1);s=WALK[d][int(T*16)%8];person(im,s,x+20,0,44,g==0,1. if g==0 else .42-.1*g,None if g==0 else ((255,190,110),.35))
            v,q=viewL(im,300,262,1.16);tint(v,(120,60,110),.14*u);clock10(v,t,u);LBL(v,t,n+.02,c['there']-.04,'TEN MINUTES','LATER...',None,GOLD)
    elif t<c['sec']:                                       # level two, of course
        a=c['there'];w=c['lvl'];im=LEV['im'].copy();ph=(t-a);on=ph<1.5 and (ph*3.4)%1<.55;k=LEV['lampon']
        if on:im[k]=(255,214,110)
        ys,xs=np.nonzero(k);L_=[(xs[xs<xs.mean()].mean(),ys[xs<xs.mean()].mean()),(xs[xs>xs.mean()].mean(),ys[xs>xs.mean()].mean())]
        if on:
            for p in L_:sheen(im,p[0],p[1],64,t,.85,(255,196,80))
        person(im,LA[1 if t<w+.4 else 2 if (t*.5)%1<.08 else 0],-88,int(round(.6*math.sin(t*2.4))),46);dust(im,t)
        mx,my=(L_[0][0]+L_[1][0])/2,(L_[0][1]+L_[1][1])/2;z=keys(t,[(a,(mx,my-30,2.3)),(a+.42,(mx-14,my-34,1.9)),(w-.08,(mx-20,my-34,1.72)),(w+.18,(304,214,1.12)),(c['sec'],(296,216,1.17))]);v,q=viewL(im,*z)
        if ph<1.4:
            for p in L_:
                x,y=q(*p);r=(ph*3.4)%1
                for i in range(6):an=-2.7+i*.45;r0=20+20*r;cv2.line(v,(int(x+r0*math.cos(an)),int(y+r0*math.sin(an))),(int(x+(r0+12)*math.cos(an)),int(y+(r0+12)*math.sin(an))),(255,236,170),2)
        LBL(v,t,a+.03,w-.04,'THERE IT IS','',None,GR);LBL(v,t,w,c['sec']-.04,'LEVEL 2','OF COURSE',None,GR)
    elif t<c['rem']:                                       # the bus stop
        a=c['sec'];b=c['bus'];im=BUS['im'].copy();i=0 if t<a+.30 else 1 if t<a+.44 else 2
        if t>b+.05:i=4 if t<b+.42 else 5
        s=SIT[i];person(im,s,0,int(round(.5*math.sin(t*2.2))) if i>1 else 0,44,i<2)
        for j in range(7):x=int((j*97+t*(60+9*j))%(WP+40)-20);y=int(396+j*9+5*math.sin(t*4+j));im[y%HP:y%HP+3,max(0,x):max(0,x)+4]=(214,140,60)
        z=keys(t,[(a,(236,240,1.12)),(a+.75,(300,262,1.32)),(b,(326,280,1.56)),(c['rem'],(334,284,1.78))]);v,q=viewL(im,*z);led(v,*q(*s['pt'][0]),False,z[2]);LBL(v,t,a+.03,b-.04,'THE SECOND ONE','SITS DOWN',None,BLU);LBL(v,t,b,c['rem']-.04,'SHE WAITS','FOR A BUS',None,BLU)
    elif t<c['think']:                                     # the drive is gone
        a=c['rem'];g=ss(t,c['drove']-.15,c['think']-.10);im=face('B',t,.92,.75,(.16*math.sin(t*1.6),.10),0.);v,q=view(im,*keys(t,[(a,(150,214,1.12)),(c['think'],(150,212,1.16))]))
        # the memory that isn't there: her blue car in a thought, eaten away
        x0,y0,w,h=68,22,176,104;u=ss(t,a+.04,a+.20);sub=BCAR;yy,xx=np.mgrid[0:h,0:w];el=((xx-w/2)/(w/2*u+.01))**2+((yy-h/2)/(h/2*u+.01))**2;wob=.07*np.sin(np.arctan2(yy-h/2,xx-w/2)*9);m=el<1+wob;o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;s=v[y0:y0+h,x0:x0+w];s[o]=(250,240,220);fade=RT(h,w)<(1-g)*1.05;s[m]=(26,22,48);k=m&fade;s[k]=sub[k]
        for r,x,y in((6,92,132),(4,100,143)):
            if u>.9:cv2.circle(v,(x,y),r+1,(24,10,30),-1);cv2.circle(v,(x,y),r,(250,240,220),-1)
        if g>.75:txt(v,(x0+w//2,y0+h//2),'?',VT(48),(250,226,140),'mm')
        LBL(v,t,a+.03,c['think']-.04,"SHE DOESN'T KNOW",'SHE DROVE HERE',None,RED)
    elif t<c['ina']:                                       # into the brain, into a library
        a=c['think'];b=c['lib'];k=ss(t,b-.10,b+.28);L_=cv2.resize(LIB['warm'][20:420,250:560],(W,H),interpolation=0);bx,by=BC[0],BC[1]+HOFF;ii=np.zeros((H,W,3),np.uint8);sc=.62;ii2=cv2.resize(L_,(int(W*sc),int(H*sc)),interpolation=0);pasteL(ii,ii2,np.ones(ii2.shape[:2],bool),bx-ii2.shape[1]/2,by-ii2.shape[0]/2)
        im=headside('A',t,ii,k);v,q=view(im,*keys(t,[(a,(150,240,1.12)),(b,(140,222,1.5)),(b+.3,(bx+4,by,1.9)),(c['ina'],(bx,by,4.6))]));LBL(v,t,a+.03,b-.04,'THINK OF MEMORY','',None,GOLD);LBL(v,t,b,c['ina']-.06,'AS A LIBRARY','',None,GOLD)
    elif t<c['norm']:                                      # slow, but it is there
        a=c['ina'];s=c['shelf'];w=lp(262,139,cl((t-a+.1)/(s-a+.1)));r=None if t<s else 0 if t<s+.18 else 1 if t<s+.34 else 2;pl=ss(t,s+.42,s+.75);im=libA(t,w,r,True,pl)
        z=keys(t,[(a,(468,268,1.24)),(c['slow'],(446,270,1.45)),(s,(408,262,1.56)),(s+.5,(SX+8,SYY+16,2.2)),(c['norm'],(SX+4,SYY+14,2.5))]);v,q=viewL(im,*z)
        if t>s+.5:u=ss(t,s+.5,s+.72);x,y=q(SX-6,SYY);book(v,lp(x,135,u),lp(y,210,u),lp(40,150,u),-8+4*math.sin(t*3),1.,.9*u)
        LBL(v,t,a+.04,s-.04,'THE LIBRARIAN','IS SLOW',None,GOLD);LBL(v,t,s,c['norm']-.04,'BUT THE BOOK','IS ON THE SHELF',None,GR)
    elif t<c['inb']:
        a=c['norm'];v,q=view(face('A',t,1.,.05,(.0,.02),.60),*keys(t,[(a,(150,250,1.12)),(c['inb'],(150,244,1.24))]));LBL(v,t,a+.02,c['inb']-.04,'NORMAL AGEING','',None,GR)
        u=ss(t,a+.06,a+.2);x,y=226,58;cv2.circle(v,(x,y),int(20*u)+2,(8,30,26),-1);cv2.circle(v,(x,y),int(20*u),(26,166,120),-1)
        if u>.9:cv2.polylines(v,[np.array([(x-9,y),(x-3,y+7),(x+10,y-8)],np.int32)],False,(255,250,236),4)
    elif t<c['part']:                                      # never filed
        a=c['inb'];n=c['never'];f=(t-n+.12)/.62;cx=int(lp(SX+190,SX+6,ss(t,a-.1,n-.12)));im,p=libB(t,cx,f if f>0 else 0);u=cl(f)
        if f>0:
            x=lp(p[0],SX+14,ss(u,0,.75));y=lp(p[1],SYY,ss(u,0,.8))-34*math.sin(math.pi*u);al=1-ss(u,.45,1.)
            if al>.02:book(im,x,y,lp(34,40,u),-220*u*.5,al,.8*al)
            r=np.random.default_rng(9)
            for j in range(80):
                s0=r.uniform(.40,.95);d=(f-s0)
                if 0<d<1.1:
                    x=lp(p[0],SX+14,s0)+r.normal(0,12)+r.normal(0,26)*d;y=lp(p[1],SYY,s0)-34*math.sin(math.pi*s0)+r.normal(0,12)+70*d*d+8*d;X0,Y0=int(x),int(y)
                    if 0<X0<WP-3 and 0<Y0<HP-3 and r.uniform()>d*.8:im[Y0:Y0+2,X0:X0+2]=[(232,70,66),(255,206,110),(255,236,200)][j%3]
        v,q=viewL(im,*keys(t,[(a,(SX+66,SYY+76,1.24)),(n,(SX+34,SYY+48,1.5)),(c['part'],(SX+4,SYY+16,2.3))]));LBL(v,t,a+.04,n-.04,'IN THE SECOND...','',None,BLU);LBL(v,t,n,c['part']-.04,'THE BOOK NEVER','REACHED THE SHELF'[:17],None,RED)
    elif t<c['score']:                                     # the real part
        a=c['part'];L=c['lose']
        if t<L:
            k=ss(t,a+.22,a+.75);h=HL[0];v,q=view(brainfront(t,k),*keys(t,[(a,(150,256,1.14)),(a+.6,(150,268,1.22)),(c['files']+.1,(FC_[0],FC_[1]+FOFF,1.75)),(L-.12,(FC_[0],FC_[1]+FOFF,1.95)),(L,(h[0],h[1]+FOFF,5.))]))
            if t>a+.65 and t<L-.12:
                yy=150;w=11*6+8
                for h_ in HL[:2]:x,y=q(h_[0],h_[1]+FOFF);cv2.line(v,(134,yy+8),(x,y-26),(20,8,16),3);cv2.line(v,(134,yy+8),(x,y-26),(255,226,160),1)
                cv2.rectangle(v,(134-w//2,yy-9),(134+w//2,yy+9),(255,214,130),-1);cv2.rectangle(v,(134-w//2+1,yy-8),(134+w//2-1,yy+8),(24,12,20),-1);txt(v,(134,yy),'HIPPOCAMPUS',SK,(255,214,130),'mm')
            LBL(v,t,a+.04,L-.05,'THIS PART FILES','EACH NEW DAY',None,GOLD)
        else:
            u=ss(t,L+.05,c['score']-.02);v,q=viewL(cellsout(t,.10+.68*u),*keys(t,[(L,(221,256,1.0)),(c['score'],(224,262,1.14))]));LBL(v,t,L+.03,c['score']-.04,"IT'S LOSING",'ITS CELLS',None,RED)
    elif t<c['night']:                                     # one low score
        a=c['score'];n=c['no'];lo=ss(t,c['low'],c['low']+.35);v,q=view(paper(t,ss(t,a-.06,a+.22),lo),*keys(t,[(a,(150,240,1.10)),(c['low']+.3,(150,262,1.26)),(n,(150,266,1.32)),(c['night'],(150,262,1.26))]))
        LBL(v,t,a+.05,n-.52,'TRUST ONE','LOW SCORE?',None,GOLD);r=card(v,t-n+.48,'LOW SCORE MEANS','DEMENTIA?',340) if t>n-.48 else None
        if r:cross(v,t-n,*r)
    elif t<c['ear']:                                       # a bad night
        a=c['night'];n=c['ear'];im=nighty(face('B',t+.2,.42+.10*math.sin(t*5),.5,(0,-.08),0.,bg=nighty(BGB,.4)),.9);v,q=view(im,*keys(t,[(a,(150,262,1.12)),(n,(150,256,1.2))]));x,y=214,62;cv2.circle(v,(x,y),24,(250,236,190),-1);cv2.circle(v,(x+10,y-6),20,(24,24,62),-1)
        for j,(sx,sy) in enumerate(((30,40),(66,26),(110,44),(150,28),(24,92))):
            if (t*1.3+j*.3)%1<.8:v[sy:sy+2,sx:sx+2]=(240,240,255);v[sy-2:sy+4,sx]=(190,200,240)
        LBL(v,t,a+.04,n-.04,'IT CAN COME FROM','A BAD NIGHT',None,BLU)
    elif t<c['ask']:                                       # or a bad ear
        a=c['ear'];im=HBG.copy();dust(im,t,14,(150,190,255));d=HD['B'];m=np.roll(d['m'],HOFF,0);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(14,6,20);im[m]=np.roll(d['im'],HOFF,0)[m];ex,ey=76,226+HOFF-4;v,q=view(im,*keys(t,[(a,(140,250,1.12)),(c['ask'],(118,250,1.30))]));x,y=q(ex,ey)
        for i in range(5):                                 # sound arrives strong, fades at the ear
            u=((t-a)*1.5+i/5)%1;r=int(lp(160,30,u));al=1-ss(u,.35,.92);col=tuple(int(lp(60,p,al)) for p in(255,210,110));n_=9
            for j in range(n_):
                a0=-52+j*104/n_
                if al>.8 or (j+i)%2==0 or al>.5 and j%3:cv2.ellipse(v,(x,y),(r,r),0,a0,a0+8 if al<.5 else a0+11.4,col,3 if al>.6 else 2 if al>.25 else 1)
        rr=int(27+2*math.sin(t*8));cv2.circle(v,(x,y),rr,(24,8,18),4);cv2.circle(v,(x,y),rr,(255,96,96),2);LBL(v,t,a+.03,c['ask']-.04,'OR A BAD EAR','',None,BLU)
    elif t<c['bills']:
        a=c['ask'];o=[0,2,1,3,1,2,0,1][int((t-a)*9)%8] if t<c['bills']-.16 else 0;v,q=view(face('D',t,1.,.35,(0,0),0.,o),*keys(t,[(a,(150,258,1.12)),(c['bills'],(150,250,1.24))]));LBL(v,t,a+.02,c['bills']-.03,'ASK HER','DAUGHTER',None,GOLD)
    elif t<c['run']:                                       # who pays, who cooks
        a=c['bills'];k=c['cook'];i=[0,1,2,1][int(t*8)%4] if (t<k-.2 or k<t<k+.45) else 0;K=KIT[i];im=K['im'].copy();yy,xx=np.nonzero(K['mwin']);wv=np.clip((yy-yy.min())/max(1,np.ptp(yy)),0,1);im[yy,xx]=ramp(np.repeat(wv[None],1,0)*.5+.12,hx('0c1036 1a2058 34327a 5a4a92 8a62a0'),.0)[0];r=np.random.default_rng(4)
        for j in range(12):p=r.integers(len(yy));im[yy[p],xx[p]]=(240,240,255)
        px,py=K['pot'];ex,ey=K['env'];z=keys(t,[(a,(320,236,1.12)),(a+.42,(ex-4,ey-62,1.42)),(k-.1,(ex-2,ey-58,1.5)),(k+.22,(px+46,py+34,1.62)),(c['run'],(px+50,py+36,1.52))]);v,q=viewL(im,*z)
        for (x,y),t0,t1 in(((ex,ey),a+.42,k-.08),((px,py),k+.2,c['run'])):
            if t0<t<t1:x,y=q(x,y);r=int(38+3*math.sin(t*8));cv2.circle(v,(x,y),r,(30,10,10),4);cv2.circle(v,(x,y),r,(255,90,90),2)
        life(v,t,(1-ss(t,a+.45,a+.85),1-ss(t,k+.1,k+.4),1.),a+.02);LBL(v,t,a+.04,k-.04,'WHO PAYS','THE BILLS NOW?',None,GOLD);LBL(v,t,k,c['run']-.04,'WHO COOKS?','',None,GOLD)
    elif t<c['word']:                                      # the two of them, side by side
        a=c['run'];d=c['dem'];u=ss(t,a,a+.16);dr=1-ss(t,a+.25,a+.7);v=np.zeros((VH,VW,3),np.uint8)
        fa,_=view(face('A',.5,1.,.10,(.05*math.sin(t),0),.36),150,236,1.16);fb,_=view(face('B',.0,.9,.8,(.10*math.sin(t*1.7),0),0.),150,236,1.16);h0=int(lp(236,150,ss(t,d-.05,d+.2)));A_f=fa[62:62+h0];v[:h0]=A_f;y1=h0;v[y1:]=fb[34:34+VH-y1]
        if t>d:tint(v[:h0],(12,30,40),.45)
        v[h0-2:h0+3]=(250,236,206);v[h0+3:h0+5]=(20,8,20)
        life(v,t,(1.,1.,1.),a,h0-60);life(v,t,(.0,.0,dr*.9),a+.02,h0+10)
        LBL(v,t,a+.05,d-.04,"SHE CAN'T RUN",'HER OWN DAY',None,RED,372);LBL(v,t,d,c['word']-.04,"THAT'S DEMENTIA",'',None,RED,376)
        if t>d and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['losing']:                                    # what can be fixed
        a=c['word'];K=[c['thy'],c['b12'],c['dep'],c['tab']];on=[.10+.9*ss(t,k,k+.15) for k in K];im=jars(t,on);z=[(a,(150,270,1.10)),(K[0]-.05,(150,270,1.12))]
        for k,(x,y) in zip(K,JP):z.append((k+.22,(lp(150,x,.86),y+34,1.70)))
        for i in range(3):z.insert(3+2*i,(K[i+1]-.03,(lp(150,JP[i][0],.86),JP[i][1]+34,1.76)))
        z.append((c['losing'],(lp(150,218,.86),420,1.76)));v,q=view(im,*keys(t,sorted(z,key=lambda e:e[0])))
        if t<K[0]:
            u=(t-a)/(K[0]-a);x=135+72*math.cos(u*6.2-2.3);y=lp(150,330,.5+.5*math.sin(u*6.2-1.6));lens(v,x,y)
        LBL(v,t,a+.05,c['look']-.04,'BEFORE YOU','SAY THE WORD',None,GOLD,300 if 0 else 366);LBL(v,t,c['look'],K[0]-.04,'LOOK FOR WHAT','YOU CAN FIX',None,GR)
        for i,(s,e) in enumerate(zip(K,K[1:]+[c['losing']])):LBL(v,t,s,e-.03,['HER THYROID','VITAMIN B12','DEPRESSION','HER TABLETS'][i],'',None,GR,366 if i<2 else 30)
    else:                                                  # an arm to hold
        a=c['losing'];b=c['can'];im=DK.copy();s=ARM[int(t*6.2)%8];x=lp(-90,5,(t-a)/(LOOP-a));f=s2(s);shad(im,f['pt'][0][0]+x,f['pt'][0][1]-2,86,11);pasteL(im,s['im'],s['m'],s['o'][0]+x,s['o'][1]);dust(im,t);fx=s['o'][0]+s['m'].shape[1]/2+x
        v,q=viewL(im,*keys(t,[(a,(fx,256,1.24)),(b,(fx,272,1.62)),(b+.5,(fx,272,1.70)),(LOOP,(282,252,1.24))]));LBL(v,t,a+.03,b-.05,"IT ISN'T",'ABOUT THE CAR',None,GOLD);LBL(v,t,b,LOOP-.08,'CAN SHE STILL','GET HOME?',None,GR)
    return cuts(v,t,c,['first','there','sec','rem','think','ina','norm','inb','part','lose','score','night','ear','ask','bills','run','word','losing',LOOP])
if __name__=='__main__':main('parkedcar',frame,DUR,sys.argv)
