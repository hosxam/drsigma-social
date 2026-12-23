"""Honey-coloured crusts under her nose: treat the outside from the outside."""
import sys;sys.path[:0]=['/home/claude/px/vid/honeycrust','/home/claude/px']
from scen import *
import kit;os.chdir('/home/claude/px')
def cues(name,spec,tail):
    import cues as K                                          # local voice copy (vo_honeycrust.* in this folder)
    W=K.words(D_+'vo_honeycrust.json');c_={k:round(K.find(W,ph,n)+o,3) for k,(ph,n,o) in spec.items()};c_['five']=30.38;d=round(W[-1][2]+tail,3);json.dump(dict(c=c_,dur=d),open('/home/claude/px/q_honeycrust.json','w'));return c_,d
C,DUR=cues('honeycrust',dict(honey=('the color',0,-.05),so=('so why',0,-.08),four=('shes four',0,-.08),fever=('she has',0,-.05),busy=('and shes',0,-.05),get=('get close',0,-.08),bac=('bacteria',0,-.10),top=('the top',0,-.08),thin=('its thinner',0,-.08),lift=('they lift',0,-.08),burst=('it bursts',0,.08),dry=('and the fluid',0,-.02),enemy=('so wheres',0,-.08),right=('right there',0,-.06),follow=('now follow',0,-.08),sto=('through',0,-.06),blood=('into the blood',0,-.08),toes=('down to',0,-.08),past=('and past',0,-.06),only=('and only',0,-.08),nose=('her nose',1,-.05),oint=('an antibiotic',1,-.08),lands=('lands on',0,-.08),both=('and dont',0,-.06),when=('when does',0,-.08),lots=('if there',0,-.08),unwell=('if shes',0,-.08),weak=('or her',0,-.08),name=('its called',0,-.08),catch=('its catching',0,-.08),wash=('so wash',0,-.06),three=('three small',0,-.08),treat=('treat them',0,-.06)),tail=1.35)
c=C;AMB=(222,140,20);GR=(24,158,96);BLU=(44,112,214);PUR=(136,70,200)
def LB(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):label(v,t,a,b,s1,s2,26,(366 if s2 else 390) if y is None else y,ptr,acc)
def blink(t,a,b,per=2.3):return b if (t%per)<.11 else a
LOOP=DUR-.62;XC=[(1,1)]*3
def score(t):return .10*ss(t,c['nose']-.1,c['nose']+.15)+.90*ss(t,c['lands']+.10,c['lands']+.55)
def frame(t):
    t=float(t)
    if t<c['so'] or t>=LOOP:                                  # she spins round with the crayon in her fist
        q=t if t<c['so'] else t-DUR
        if q<0:                                               # turns back to the wall and draws on: first frame again
            k=cl((q+.62)/.42);i=int(round(7*(1-k)));im,_=hookim(t,i,lp(50,64,ss(q,-.24,0)),cr=0,jit=True) if i==0 else hookim(t,i,50,cr=0);v,p=vw(im,lp(196,228,k),lp(230,250,k),lp(1.42,1.12,ss(q,-.62,-.12)))
        else:
            if q<.26:im,_=hookim(t,0,lp(64,76,q/.26))
            elif q<.80:im,_=hookim(t,1+int(cl((q-.26)/.54)*6.99),76)
            else:im,_=hookim(t,0,76,face='b' if 1.62<q<1.72 else 'a' if q<c['honey'] else 'c')
            z=keys(t,[(0,(228,250,1.12)),(.26,(226,250,1.14)),(.85,(188,196,1.75)),(c['honey'],(184,186,2.0)),(c['so'],(184,184,2.7))]);v,p=vw(im,*z)
            if q>.9:
                for j,(x,y) in enumerate(((176,176),(184,177),(193,174))):g=max(0,math.sin((t-.9)*5-j*1.1));X0,Y0=p(x,y-1);spark(v,X0,Y0,int(9*g)) if g>.55 else None
            LB(v,t,.06,c['honey']-.02,'THREE CRUSTS','UNDER HER NOSE',AMB);LB(v,t,c['honey'],c['so']-.04,'THE COLOUR','OF HONEY',AMB)
    elif t<c['four']:                                         # the tempting capsule
        a=c['so'];im=ROOM.copy();girl(im,FC[blink(t,'l','lb')],1,-44,10+1.5*math.sin(t*3));x=lp(360,238,ss(t,a+.05,a+.45));y=296+6*math.sin(t*4);halo(im,x,y,60,(255,255,255),.5);st(im,CAP[1],x,y,.74,rot=8*math.sin(t*2.5),line=INK);v,p=vw(im,*keys(t,[(a,(150,250,1.14)),(c['four'],(154,246,1.26))]));LB(v,t,a+.04,c['four']-.04,'WHY NOT GIVE HER','AN ANTIBIOTIC?',BLU)
    elif t<c['get']:
        a,b=c['four'],c['busy'];n=lp(100,259,cl((t-a)/(c['get']-a)));im,tip=wideim(t,n);v,p=vw(im,*keys(t,[(a,(150,262,1.12)),(b-.05,(152,250,1.18)),(b+.5,(196,190,1.75)),(c['get'],(200,176,1.95))]));LB(v,t,a+.03,c['fever']-.03,"SHE'S FOUR",'',PUR);LB(v,t,c['fever'],b-.03,'NO FEVER','',GR);LB(v,t,b+.02,c['get']-.03,'BUSY DRAWING','ON THE WALL',PUR)
        if c['fever']-.05<=t<b:therm(v,14,30,t-c['fever']+.05)
    elif t<c['bac']:                                          # dive to one crust
        a=c['get'];u=ss(t,a,c['bac'])
        if t<a+.55:im=ROOM.copy();girl(im,NR['n'],1);v,p=vw(im,*keys(t,[(a,(150,250,1.10)),(a+.55,(170,306,2.3))]))
        else:im=ROOM.copy();girl(im,NR['x'],1);v,p=vw(im,*keys(t,[(a+.55,(140,262,1.10)),(c['bac'],(XB[0]+24,XB[1],1.8))]))
        LB(v,t,a+.04,c['bac']-.04,'GET CLOSE','TO ONE CRUST',AMB)
    elif t<c['follow']:                                       # the top layer of skin
        en=ss(t,c['bac']+.15,c['top']+.75);lf=ss(t,c['lift']+.10,c['burst']-.02);bu=ss(t,c['burst'],c['burst']+.35);dr=ss(t,c['dry']-.05,c['enemy']-.05);gl=ss(t,c['right']-.05,c['right']+.2)*(.55+.35*math.sin(t*7));im=skin(t,en,lf,bu,dr,glow=max(0,gl));q=t-c['burst'];spray(im,q)
        if c['thin']<=t<c['lift']+.3:paper(im,lp(-10,162,ss(t,c['thin']+.02,c['thin']+.35))-140*ss(t,c['lift']-.02,c['lift']+.28),118,86,t)
        sx,sy=shake(q,4);v,p=vw(im,*[a_+b_ for a_,b_ in zip(keys(t,[(c['bac'],(150,206,1.18)),(c['top'],(150,232,1.55)),(c['thin'],(150,232,1.55)),(c['thin']+.35,(142,200,1.14)),(c['lift'],(142,204,1.14)),(c['burst'],(150,180,1.42)),(c['dry']+.2,(150,196,1.55)),(c['enemy'],(150,250,1.12)),(c['right'],(150,250,1.12)),(c['right']+.4,(150,204,1.62)),(c['follow'],(150,204,1.72))]),(sx,sy,0))])
        if c['thin']+.3<t<c['lift']-.02:x,y0=p(56,118);_,y1=p(56,204);bracket(v,x,y0,y1,(255,214,90),'');x,y0=p(246,int(S0[246]));_,y1=p(246,int(S0[246]+PEG[240,246]));bracket(v,x,y0,y1,(120,240,190),'')
        LB(v,t,c['bac']+.03,c['top']-.03,'BACTERIA','USUALLY STAPH',AMB);LB(v,t,c['top'],c['thin']-.03,'IN THE TOP LAYER','OF HER SKIN',RED,366,p(150,int(S0[150]+30)));LB(v,t,c['thin']+.02,c['lift']-.03,'THINNER','THAN PAPER',GR);LB(v,t,c['lift']+.02,c['burst']-.04,'THEY LIFT IT','INTO A BLISTER');LB(v,t,c['burst'],c['dry']-.04,'IT BURSTS','');LB(v,t,c['dry'],c['enemy']-.04,'THE FLUID DRIES','',AMB);LB(v,t,c['enemy']+.03,c['right']-.03,'WHERE IS','THE ENEMY?');LB(v,t,c['right'],c['follow']-.04,'RIGHT THERE','ON THE SURFACE',AMB)
        if c['enemy']<=t:                                     # depth ruler: gold on top, quiet below
            k=ss(t,c['enemy'],c['enemy']+.3);x=24;y0,y1=60,350;v[y0-2:y1+2,x-7:x+7]=INK;yy=np.arange(y0,y1);v[y0:y1,x-5:x+5]=np.where((np.arange(y1-y0)%24<2)[:,None,None],np.array([240,246,255]),np.array([70,96,150]))
            cv=p(0,int(S0[150]+8))[1];h1=p(0,int(S0[150])-28)[1];v[max(y0,h1):cv,x-5:x+5]=(255,204,60);yy=lp(330,(cv+h1)/2,ss(t,c['enemy']+.1,c['right']+.1));P=np.array([(x+10,yy),(x+26,yy-9),(x+26,yy+9)],np.int32);cv2.fillPoly(v,[P],(255,226,96));cv2.polylines(v,[P],True,INK,2)
    elif t<c['oint']:                                         # the long way round
        if t<c['blood']:
            a,b=c['follow'],c['sto'];u=.10*ss(t,a,a+.25)+.52*ss(t,a+.25,b+.05)+.38*ss(t,b,b+.45);im,(x,y)=swallow(t,u,ss(t,b+.48,c['blood']-.02));cy=lp(200,y+20,ss(t,a+.1,a+.6));v,p=vw(im,lp(170,176,u),cy,lp(1.15,1.75,ss(t,a+.1,b+.4)));LB(v,t,a+.04,b-.03,'FOLLOW THE DRUG','SHE SWALLOWS',BLU);LB(v,t,b,c['blood']-.03,'THROUGH','THE STOMACH',BLU)
        elif t<c['toes']:a=c['blood'];im=blood(t,ss(t,a-.2,a+.3));v,p=vw(im,*keys(t,[(a,(130,250,1.16)),(c['toes'],(170,250,1.3))]));LB(v,t,a+.03,c['toes']-.03,'INTO THE BLOOD','')
        elif t<c['past']:a=c['toes'];im=foot(t,ss(t,a-.05,c['past']-.05)*1.0);v,p=vw(im,*keys(t,[(a,(150,170,1.4)),(c['past'],(156,372,1.6))]));LB(v,t,a+.03,c['past']-.03,'DOWN TO','HER TOES',BLU,72)
        elif t<c['only']:a=c['past'];im=gut(t,a,34);v,p=vw(im,*keys(t,[(a,(140,200,1.32)),(c['only'],(140,206,1.18))]));LB(v,t,a+.03,c['only']-.03,'PAST EVERY','FRIENDLY GUT GERM',GR)
        else:
            a=c['only'];im=skin(t,1,1,1,1,flow=1.,meds=12,climb=ss(t,a+.25,c['nose']+.05));v,p=vw(im,*keys(t,[(a,(150,300,1.18)),(a+.4,(150,290,1.3)),(c['nose'],(150,226,1.5)),(c['oint'],(150,222,1.55))]))
            LB(v,t,a+.03,c['oint']-.03,'ONLY A LITTLE','REACHES HER NOSE',RED)
            if t>c['nose']-.75:bx=card(v,t-c['nose']+.75,'ORAL ANTIBIOTICS','FOR ALL',72);cross(v,t-c['nose']+.08,*bx)
        hud(v,t,score(t))
    elif t<c['both']:
        if t<c['lands']:
            a=c['oint'];im=ROOM.copy();girl(im,NR['x'],1);k=ss(t,a-.02,a+.30)
            for j,(x,y) in enumerate(XX):
                g=ss(t,a+.32+j*.16,a+.55+j*.16)
                if g>0:
                    r=30*g;yy,xx=np.mgrid[0:H,0:W][0],X;d=np.hypot((X-x)/1.25,Y-y+3)+1.1*N3;kk=d<r;im[(d<r+2)&~kk]=(30,76,84);z=.74-.0055*((X-x)+(Y-y))+.3*np.exp(-(((X-x+10)/9)**2+((Y-y+10)/5)**2));im[kk]=rp(z,hx('5a8c94 8cbcc0 b8dcdc dcf2ee f4fdfa ffffff'))[kk]
            j=cl((t-a-.32)/.16);tx=float(np.interp(j,[0,1,2],[q[0] for q in XX]));ty=float(np.interp(j,[0,1,2],[q[1] for q in XX]));tubep(im,tx+2,lp(-160,ty-124,k),.86,0,1);v,p=vw(im,*keys(t,[(a,(150,232,1.12)),(c['lands'],(150,240,1.2))]));LB(v,t,a+.04,c['lands']-.03,'ANTIBIOTIC','OINTMENT',GR)
        elif t<c['five']:
            a=c['lands'];o=ss(t,a-.05,a+.6);im=skin(t,1,1,1,1,kill=ss(t,a+.35,c['five']+.15),oint=o);sx,sy=shake(t-a-.12,5);v,p=vw(im,150+sx,216+sy,lp(1.35,1.6,ss(t,a,c['five'])));LB(v,t,a+.02,c['five']-.03,'LANDS','ON THE TARGET',GR);tick(v,226,96,t-a-.55,1.6)
        else:
            a=c['five'];u=ss(t,a+.05,a+.85);im=ROOM.copy();girl(im,NR['n'],1-.95*u);v,p=vw(im,*keys(t,[(a,(166,290,1.5)),(c['both'],(160,268,1.3))]));days(v,int(1+9.2*u),y=28);LB(v,t,a+.02,c['both']-.03,'USE IT FOR','7 TO 10 DAYS',GR)
        if t<c['five']:hud(v,t,score(t))
    elif t<c['when']:                                         # never the two together
        a=c['both'];im=NAVY.copy();k=ss(t,a-.02,a+.25);halo(im,150,250,130,(120,110,230),.5);st(im,CAP[1],lp(-60,72,k),268+4*math.sin(t*5),.78,line=INK);tubep(im,lp(380,204,k),268+4*math.cos(t*5),.78);cv2.line(im,(144,250),(144,282),INK,12);cv2.line(im,(128,266),(160,266),INK,12);cv2.line(im,(144,250),(144,282),(255,226,96),6);cv2.line(im,(128,266),(160,266),(255,226,96),6);v,p=vw(im,150,256,1.13);bx=card(v,t-a-.02,'TABLET +','OINTMENT?',46);cross(v,t-a-.52,*bx);LB(v,t,a+.03,c['when']-.03,"DON'T GIVE",'BOTH')
    elif t<c['lots']:
        a=c['when'];im=ROOM.copy();girl(im,FC[blink(t,'l','lb',1.9)],1,-44,10+1.5*math.sin(t*3));y=lp(-80,296,ss(t,a,a+.3))+6*math.sin(t*4);halo(im,238,y,60,(255,255,255),.5);st(im,CAP[int(cl((t-a)/.3)*3.9)%5 if t<a+.3 else 1],238,y,.74,rot=8*math.sin(t*2.5),line=INK);v,p=vw(im,*keys(t,[(a,(152,250,1.14)),(c['lots'],(156,246,1.24))]));txt(v,(236,120),'?',VT(48),(255,246,200),'mm') if t>a+.3 else None;LB(v,t,a+.03,c['lots']-.03,'WHEN DOES SHE','NEED TO SWALLOW?',BLU)
    elif t<c['name']:                                         # the list that is not crossed out
        a,u,w=c['lots'],c['unwell'],c['weak']
        if t<u:im=ROOM.copy();girl(im,FC[blink(t,'m','mb',2.2)],1,0,70+1.5*math.sin(t*3));v,p=vw(im,*keys(t,[(a,(150,290,1.25)),(u,(150,304,1.5))]))
        elif t<w:im=ROOM.copy();im=dclip(im*np.array([.62,.58,.86]));paste(im,FC[blink(t,'u','ub',.9)],0,70+2*math.sin(t*2),key='ci',tint=(.90,.84,.96));v,p=vw(im,*keys(t,[(u,(150,300,1.22)),(w,(150,310,1.36))]))
        else:im=weak(t,ss(t,w,c['name']-.1));v,p=vw(im,150,262,lp(1.12,1.24,ss(t,w,c['name'])))
        checklist(v,t,[(a+.10,'MANY PATCHES'),(u+.04,'UNWELL'),(w+.04,'WEAK DEFENCES')])
    elif t<c['catch']:
        a=c['name'];im=ROOM.copy();girl(im,NR[blink(t,'n','nb',1.7)],1);v,p=vw(im,*keys(t,[(a,(160,262,1.35)),(c['catch'],(160,256,1.18))]));k=ss(t,a+.22,a+.36)
        LB(v,t,a+.03,c['catch']-.03,"IT'S CALLED",'IMPETIGO',AMB)
    elif t<c['three']:
        a,w=c['catch'],c['wash']
        if t<w:
            im,_=hookim(t,0,140,face='a');v,p=vw(im,*keys(t,[(a,(172,196,1.6)),(w,(150,220,1.4))]));r=np.random.default_rng(4)
            for i in range(26):
                q=cl((t-a-.05-i*.017)/.42);tx,ty=((126+r.uniform(-10,10),238+r.uniform(-12,10)) if i%3 else (HK['s'][7]['tip'][0]+r.uniform(-26,12),HK['s'][7]['tip'][1]+r.uniform(-14,40)));sx,sy=184+r.uniform(-9,9),176
                if q>0:x,y=lp(sx,tx,q),lp(sy,ty,q)-46*math.sin(math.pi*q);X0,Y0=p(x,y);staph(v,X0,Y0,(5,6,7)[i%3])
            LB(v,t,a+.03,w-.03,"IT'S CATCHING",'')
        else:im=wash(t,w-.1);v,p=vw(im,*keys(t,[(w,(150,262,1.12)),(c['three'],(150,266,1.3))]));LB(v,t,w+.02,c['three']-.03,'WASH','THOSE HANDS',BLU,300 if 0 else 366)
    else:                                                     # outside problem, outside treatment
        a,b=c['three'],c['treat'];g0=b+1.02
        if t<g0:
            im=ROOM.copy();girl(im,NR[blink(t,'n','nb',2.1)],1-ss(t,b+.45,g0-.05));v,p=vw(im,*keys(t,[(a,(152,250,1.12)),(b,(154,256,1.4)),(g0,(154,240,1.25))]))
            k=ss(t,b-.02,b+.22)*(1-ss(t,b+.62,b+.9))
            for j,(x,y) in enumerate(XN):
                X0,Y0=p(x,y);g=ss(t,a+.10+j*.2,a+.32+j*.2);o=ss(t,b+.22+j*.09,b+.36+j*.09)*(1-ss(t,b+.6,b+.95))
                if g>0 and t<b+.2:rr=int(lp(60,19,g));cv2.circle(v,(X0,Y0),rr,INK,5);cv2.circle(v,(X0,Y0),rr,(255,255,255),2)
                rr=int(19*o)
                if rr>1:cv2.ellipse(v,(X0,Y0),(rr+2,int(rr*.8)+2),0,0,360,(30,76,84),-1);cv2.ellipse(v,(X0,Y0),(rr,int(rr*.8)),0,0,360,(226,246,242),-1);cv2.ellipse(v,(X0-4,Y0-5),(max(1,rr//3),max(1,rr//5)),0,0,360,(255,255,255),-1)
            if k>0:X0,Y0=p(*XN[1]);sw=lp(-40,40,ss(t,b+.2,b+.55));tubep(v,X0+sw,lp(-160,Y0-112,k),.78,0,1)
        else:im,_=hookim(t,0,50,face='a',cr=0);v,p=vw(im,*keys(t,[(g0,(184,190,1.9)),(LOOP,(196,230,1.42))]))
        LB(v,t,a+.03,b-.03,'THREE SMALL SPOTS','ON THE OUTSIDE',AMB);LB(v,t,b+.02,LOOP-.04,'TREAT THEM','FROM THE OUTSIDE',GR)
        tick(v,212,70,t-b-1.12,1.5)
    return cuts(v,t,C,[c['treat']+1.02,'so','four','get',c['get']+.55,'bac','follow','blood','toes','past','only','oint','lands','five','both','when','lots','unwell','weak','name','catch','wash','three'])
def _cc(q,lim=300):
    n,l,s,cc=cv2.connectedComponentsWithStats((q['cm']==2).astype(np.uint8));L=[(cc[i][0]+q['o'][0],cc[i][1]+q['o'][1]) for i in range(1,n) if s[i][4]>lim];return sorted(L)
XX=_cc(NR['x']);XB=XX[0];XN=_cc(NR['n'],100)
if __name__=='__main__':main('honeycrust',frame,DUR,sys.argv)
