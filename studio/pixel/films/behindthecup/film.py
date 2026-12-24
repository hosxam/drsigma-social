"""Coffee drinkers get more lung cancer. The cup was only standing next to the smoke: confounding."""
import sys;sys.path[:0]=['/home/claude/px/vid/behindthecup','/home/claude/px']
from scen import *
sys.path.insert(0,'/home/claude/px/vid/behindthecup')
sys.path.append('/home/claude/px/vid/fiveheads')
import importlib.util as _iu
_s=_iu.spec_from_file_location('coin320','/home/claude/px/vid/behindthecup/coin.py');CN=_iu.module_from_spec(_s);_s.loader.exec_module(CN)
C,DUR=cues('behindthecup',dict(real=('thats really',0,-.10),so=('so should',0,-.07),down=('the cup',0,0),put=('put all',0,-.12),square=('big square',0,-.05),look=('now look',0,-.08),other=('other hand',0,0),lot=('a lot of them',0,-.08),cigr=('a cigarette',0,-.05),tend=('smokers tend',0,-.10),drink=('drink more',0,-.05),more=('more coffee',0,0),smoke=('and its',0,-.10),goes=('goes down',0,0),lung=('the lung',0,.02),cup=('the cup was',0,-.10),next=('next to it',0,-.05),split=('so split',0,-.10),line=('split the',0,0),this=('on this',0,-.35),that=('people who',1,-.10),never=('never smoked',0,-.05),comp=('now compare',0,-.10),among=('among those',0,-.08),nodiff=('makes no',0,-.12),clear=('clear difference',0,0),link=('the link',0,-.10),reason=('the reason',0,-.08),wrong=('wrong',0,0),some=('something was',0,-.08),pull=('pulling the',0,-.05),conf=('thats called',0,-.05),name=('confounder',0,-.03),big=('and dont',0,-.10),fix=('fix it',0,-.05),sure=('youll only',0,-.08),wans=('wrong answer',0,0),have=('you have to',0,-.10),coin=('or better',0,-.10),flip=('coin decide',0,0),who=('who gets',0,-.05),two=('so when',0,-.10),trav=('travel together',0,-.05),ask=('ask whos',0,-.08),drv=('driving',0,0),fin=('finish your',0,-.10),bad=('it was only',0,-.08)),tail=.95)
c=C;HIT=.40
def rx(t,s=0.):return .7*math.sin(t*1.1+s)
def frame(t):
    if t<c['real']:                                                 # ---- the stamp hits the cup
        q=t-HIT;j=shake(q,9);im,p0,r=hero(t,j[0]*.8,lp(26,0,ss(t,-.2,.34))+j[1]+2.5*math.sin(t*1.9),j[0]*.5+1.2*math.sin(t*1.5),4*t)
        if 0<=q<.7:                                                 # coffee jumps out of the cup
            for i in range(14):
                a=-math.pi/2+(i-6.5)*.17;s=80+34*math.sin(i*2.7);x=p0[0]+math.cos(a)*(34+s*q*2.6);y=p0[1]+math.sin(a)*s*q*4.2+560*q*q;cv2.circle(im,(int(x),int(y)),4 if i%3 else 5,INK,-1);cv2.circle(im,(int(x),int(y)),3,(132,70,30),-1);im[int(y)-2:int(y),int(x)-2:int(x)]=(236,184,120)
        k=lp(2.,1.,cl((t-.17)/(HIT-.17))**2)
        if t>.17:stamp(im,p0[0]-2,p0[1]+72,k)
        z=keys(t,[(0,(150,262,1.12)),(HIT,(150,262,1.12)),(HIT+.12,(150,268,1.26)),(c['real'],(150,262,1.17))]);v,p=viewL(im,z[0]+j[0]*.6,z[1]+j[1]*.6,z[2])
        LB(v,t,.03,c['cancer_'] if 'cancer_' in c else c['real']-.03,'MORE COFFEE,','MORE LUNG CANCER',None,RED,374)
    elif t<c['so']:                                                 # ---- it is really in the studies
        a=c['real'];im=TABLE.copy();v,p=viewL(im,150+rx(t),300,lp(1.12,1.2,ss(t,a,c['so'])));v[:]=(v*.72).astype(np.uint8)
        for i,(dx,dy,ro) in enumerate(((-14,12,-6),(12,6,5),(0,0,0))):
            u=cl((t-a-.02-i*.13)/.14)
            if u>0 and i<2:
                q=cv2.boxPoints(((135+dx,128+dy+(1-u)*-260),(236,190),ro)).astype(np.int32);cv2.fillPoly(v,[q+4],(20,8,26));cv2.fillPoly(v,[q],(230,216,210));cv2.polylines(v,[q],True,INK,2)
        k=ss(t,a+.52,a+.95);bars(v,t,BM_*k+.0,BF_*k,34,paper=True,pop=cl((t-a-.24)/.16));LB(v,t,a+.05,c['so']-.03,"IT'S REALLY",'IN THE STUDIES',None,RED,374)
    elif t<c['put']:                                                # ---- so put the cup down?
        a=c['so'];k=ss(t,a+.25,c['down']+.45);im,p0,r=hero(t,0,lp(0,112,k)+2*math.sin(t*2),0+2*math.sin(t*2),10);v,p=viewL(im,150,lp(258,286,k),1.14);LB(v,t,a+.02,c['put']-.03,'SHOULD YOU PUT','THE CUP DOWN?',None,AMB,40)
    elif t<c['look']+.62:                                           # ---- the square fills with coffee drinkers
        a=c['put'];d=c['look']+.10;z=keys(t,[(a,(150,250,1.0)),(c['square'],(150,270,1.12)),(d,(150,282,1.18)),(c['look']+.62,(lp(150,MIX[21][0],.8),MIX[21][1]-10,2.3))]);z=cam(*z);v=ground(*z);fl=.6*ss(t,d-.25,d+.1);v=np.clip(v*(1-fl)+np.array([150,112,124])*fl,0,255).astype(np.uint8);p=P_(*z);folk(v,p,z[2],t,people(t,MIX,enter=a-.12,cig=np.zeros(N) if t<c['look']-.1 else None,cups=np.maximum(CUPS,1)),1.)
        LB(v,t,a+.02,d-.10,'PUT ALL OF THEM','IN ONE SQUARE',None,AMB)
    elif t<c['lot']:                                                # ---- look at the other hand
        a=c['look']+.62;im,cu,ha=him(t,'A',220,1.,.3+.7*ss(t,a,a+.5));v,p=viewL(im,*keys(t,[(a,(224,214,1.30)),(a+.06,(224,216,1.31)),(c['lot']-.08,(ha[0]-2,ha[1]-26,2.0)),(c['lot'],(ha[0]-2,ha[1]-26,2.02))]));LB(v,t,c['look']+.1,c['lot']-.03,'NOW LOOK AT THE','OTHER HAND',None,RED)
    elif t<c['cigr']+.36:                                           # ---- a cigarette
        a=c['lot'];im,tp=cighand(t,lp(-130,-64,ss(t,a-.05,a+.30)),lp(60,30,ss(t,a-.05,a+.30)));v,p=viewL(im,*keys(t,[(a,(150,262,1.12)),(c['cigr']+.36,(160,232,1.34))]));LB(v,t,a+.02,c['tend']-.03,'A LOT HOLD','A CIGARETTE',None,RED)
    elif t<c['tend']:                                               # ---- and so do many others
        a=c['cigr']+.36;z=cam(*keys(t,[(a,(110,250,2.7)),(c['tend'],(150,280,1.35))]));v=ground(*z);p=P_(*z);folk(v,p,z[2],t,people(t,MIX));LB(v,t,c['lot']+.02,c['tend']-.03,'A LOT HOLD','A CIGARETTE',None,RED)
    elif t<c['smoke']:                                              # ---- smokers drink more coffee
        a=c['tend'];im=TABLE.copy();T=[a-1,c['drink']+.02,c['more']-.02,c['more']+.26,c['more']+.50];S_=[(136,296,.52),(192,298,.52),(248,300,.52),(170,362,.62),(236,366,.62)];hit=min([abs(t-x-.12) if t>x+.12 else 9 for x in T[1:]]);sh=shake(hit,3) if hit<.3 else (0,0)
        tray(im,86,374,t,.53,1.,230)
        for i,((x,y,s),t0) in enumerate(zip(S_,T)):
            u=cl((t-t0)/.12)
            if u>0:tcup(im,x,y-150*(1-u)**1.5,s,t,1. if u>=1 else 0,i*1.3)
        v,p=viewL(im,150+sh[0],lp(296,306,ss(t,a,c['smoke']))+sh[1],lp(1.12,1.22,ss(t,a,c['smoke'])));LB(v,t,a+.02,c['smoke']-.03,'SMOKERS TEND TO','DRINK MORE COFFEE',None,AMB,34)
    elif t<c['cup']:                                                # ---- the smoke goes into the lung
        a=c['smoke'];u=keys(t,[(a+.05,(.0,)),(c['goes'],(.42,)),(c['lung']-.05,(1.0,)),(c['cup'],(1.6,))])[0];uc=keys(t,[(a+.3,(.0,)),(c['lung']-.1,(.95,)),(c['cup'],(1.6,))])[0];im=chest(t,u,uc);q=AIRP[0]
        v,p=viewL(im,*keys(t,[(a,(262,205,1.75)),(c['goes'],(250,290,1.55)),(c['lung'],(240,420,1.18)),(c['cup'],(238,440,1.02))]))
        if t>c['goes']+.30:x,y=p(*CHEST['p']['sto'][30]);k=ss(t,c['goes']+.30,c['goes']+.45);chip(v,min(214,x+20),lp(VH+30,min(y+6,346),k),'COFFEE',(255,206,130),(58,26,20))
        LB(v,t,a+.02,c['cup']-.03,'THE SMOKE GOES','INTO THE LUNG',p(*along(q,.86)) if t>c['lung']-.1 else None,VIO,374)
    elif t<c['split']:                                              # ---- the cup just stood there
        a=c['cup'];im=TABLE.copy();tray(im,88,362,t,.68,1.,240);tcup(im,222,322,.92,t,1.,2.);v,p=viewL(im,*keys(t,[(a,(196,300,1.45)),(c['next']-.1,(178,304,1.3)),(c['split'],(150,300,1.13))]));LB(v,t,a+.02,c['split']-.03,'THE CUP JUST','STOOD NEXT TO IT',None,AMB,34)
    elif t<c['comp']:                                               # ---- split the square
        a=c['split'];kl=ss(t,c['line']-.02,c['line']+.72);u=cl((t-c['line']-.28)/.95);z=cam(*keys(t,[(a,(150,284,1.12)),(c['this'],(150,284,1.12)),(c['this']+.55,(118,286,1.32)),(c['that']+.05,(118,286,1.32)),(c['that']+.6,(184,286,1.32)),(c['comp'],(192,290,1.4))]));v=ground(*z);p=P_(*z)
        if t>c['this']:
            s=0 if t<c['that'] else 1;x0,_=p(150,0);k=BTs<.30;k[:,:max(0,min(VW,x0))]&=s==1;k[:,max(0,min(VW,x0)):]&=s==0;v[k]=(v[k]*.35+np.array([20,8,44])*.5).astype(np.uint8)
        chalk(v,p,z[2],kl,t);folk(v,p,z[2],t,people(t,MIX,HALF,u))
        if c['this']<t<c['that']+.35:x,_=p(85,0);chip(v,x,lp(-20,40,ss(t,c['this'],c['this']+.15)),'SMOKERS',(255,150,140))
        if t>c['that']:x,_=p(214,0);chip(v,min(x,190),lp(-20,40,ss(t,c['never']-.2,c['never']-.05)),'NEVER SMOKED',(130,255,214))
        LB(v,t,a+.02,c['this']-.03,'SO SPLIT','THE SQUARE',None,AMB);LB(v,t,c['this'],c['that']-.03,'SMOKERS','ON THIS SIDE',None,RED);LB(v,t,c['that'],c['comp']-.03,'NEVER SMOKED','ON THAT SIDE',None,MINT)
    elif t<c['link']:                                               # ---- compare again, never smokers only
        a=c['comp'];z=cam(*keys(t,[(a,(192,290,1.4)),(a+.6,(216,312,2.0)),(c['link'],(216,316,2.1))]));v=ground(*z);p=P_(*z);chalk(v,p,z[2],1.,t);L=[q for i,q in enumerate(people(t,HALF,SORT,cl((t-a-.05)/.95))) if i>=32];folk(v,p,z[2],t,L)
        k=ss(t,c['among']+.35,c['nodiff']+.15);bars(v,t,.44*k,.44*k,30,'NEVER SMOKED',line=ss(t,c['nodiff']+.1,c['clear']+.05),pop=ss(t,c['among']-.12,c['among']+.10),H_=84)
        LB(v,t,a+.02,c['nodiff']-.03,'NOW COMPARE','AGAIN',None,AMB);LB(v,t,c['nodiff'],c['link']-.03,'COFFEE MAKES NO','CLEAR DIFFERENCE',None,MINT)
    elif t<c['big']:                                                # ---- the puppeteer
        a=c['link'];hk=ss(t,c['some']-.05,c['some']+1.0);br=cl((t-c['wrong']-.12)/.55);im,cu,lu,hd=puppets(t,hk,1. if t>c['some']+.5 else .25,1. if t<c['some']+.1 else 0,br);v,p=viewL(im,*keys(t,[(a,(150,330,1.34)),(c['reason'],(150,318,1.24)),(c['some'],(150,306,1.2)),(c['some']+1.1,(150,246,1.10)),(c['big'],(150,240,1.12))]))
        if c['reason']-.02<t<c['some']:b=card(v,t-c['reason'],'COFFEE CAUSES','LUNG CANCER',56);cross(v,t-c['wrong'],*b)
        if t>c['name']-.25:
            chip(v,p(cu[0],0)[0],min(346,p(0,cu[1]+4)[1]),'CUP',(255,206,110));chip(v,p(lu[0],0)[0],min(346,p(0,lu[1]+16)[1]),'LUNG',(255,168,160))
        if t>c['pull']-.1:chip(v,p(hd[0],0)[0]-2,lp(-20,60,ss(t,c['pull']-.1,c['pull']+.08)),'SMOKING',(226,206,255),(58,30,96))
        LB(v,t,a+.02,c['reason']-.03,'THE LINK','WAS REAL',None,MINT);LB(v,t,c['reason'],c['some']-.03,'THE REASON','WAS WRONG',None,RED);LB(v,t,c['some'],c['pull']-.03,'SOMETHING HID','BEHIND BOTH',None,VIO);LB(v,t,c['pull'],c['conf']-.03,'PULLING','THE STRINGS',None,VIO);LB(v,t,c['conf'],c['big']-.03,"THAT'S CALLED A",'CONFOUNDER',None,AMB)
    elif t<c['have']:                                               # ---- a bigger study keeps the same gap
        a=c['big'];lv=0 if t<a+.40 else 1 if t<a+.80 else 2;z=cam(150,284+3*math.sin(t),1.12);v=ground(*z);p=P_(*z)
        if lv==0:L=people(t,MIX)
        else:
            nx,ny,h=((14,16,15.),(24,30,9.5))[lv-1];t0=a+(.40,.80)[lv-1];L=[]
            for i in range(nx*ny):
                gx,gy=i%nx,i//nx;k=cl((t-t0-abs(gx-nx/2)*.012)/.16);j=(i*37+i//7)%64;x=36+(gx+.5+.25*math.sin(i*3.3))*228/nx;y=150+(gy+.25*math.cos(i*5.1))*(282/ny)
                if k>0:L.append((x,y-10*(1-k),LKS[j],h,idle(t,j),int(CUPS[j]),int(SMO[j]),float(PH[j])))
        folk(v,p,z[2],t,L,1. if lv<2 else 0.)
        w=keys(t,[(a+.5,(15,)),(c['sure'],(13,)),(c['wans'],(5,))])[0];bars(v,t,BM_,BF_,30,'SAME GAP' if t>c['fix']-.05 else 'LUNG CANCER',whisk=w,pop=ss(t,a+.05,a+.25),H_=84)
        LB(v,t,a+.02,c['sure']-.03,'A BIGGER STUDY',"WON'T FIX IT",None,RED);LB(v,t,c['sure'],c['have']-.03,'MORE SURE OF','THE WRONG ANSWER',None,RED)
    elif t<c['coin']:                                               # ---- split the groups
        a=c['have'];z=cam(150,284,lp(1.12,1.18,ss(t,a,c['coin'])));v=ground(*z);p=P_(*z);chalk(v,p,z[2],ss(t,a+.05,a+.45),t);folk(v,p,z[2],t,people(t,MIX,HALF,cl((t-a-.12)/.70)));
        if t>a+.55:chip(v,p(85,0)[0],40,'SMOKERS',(255,150,140));chip(v,p(218,0)[0]-2,40,'NEVER',(130,255,214))
        LB(v,t,a+.02,c['coin']-.03,'YOU HAVE TO','SPLIT THE GROUPS',None,AMB)
    elif t<c['two']:                                                # ---- the coin decides
        a=c['coin'];z=cam(150,284,1.14);v=ground(*z);p=P_(*z);u=cl((t-c['flip']-.05)/.80);chalk(v,p,z[2],1.,t);cu=np.where(_c_==0,np.maximum(CUPS,1),0) if u>.35 else CUPS;folk(v,p,z[2],t,people(t,HALF,COIN,u,cups=cu))
        q=cl((t-a-.05)/(c['who']-a+.02));an=q*math.pi*7;y=200-(150*math.sin(math.pi*q)*.55)+60*(1-q)-14;R_=int(lp(30,54,math.sin(math.pi*q)))
        if t<c['who']+.30:
            sp=CN.coin(R_,(0,math.sin(an),math.cos(an)),0,.1,CN.GOLDP);k=1-ss(t,c['who']+.1,c['who']+.3);h_,w_=sp.shape[:2];x0,y0=135-w_//2,int(lp(-90,y,k))-h_//2;yy=max(0,y0)
            if y0+h_>0:s=v[yy:y0+h_,x0:x0+w_];g=sp[yy-y0:];m=g[...,3]>0;s[m]=g[...,:3][m]
        else:pass
        if t>c['who']:k=ss(t,c['who'],c['who']+.15);chip(v,66,lp(-20,40,k),'COFFEE',(255,206,110));chip(v,200,lp(-20,40,k),'NO COFFEE',(180,206,255))
        LB(v,t,a+.02,c['who']-.03,'OR BETTER, LET','A COIN DECIDE',None,AMB);LB(v,t,c['who'],c['two']-.03,'WHO GETS WHAT','',None,AMB)
    elif t<c['fin']:                                                # ---- who is driving
        a=c['two'];im,cc,ll,ff=car(t,lp(150,236,ss(t,a-.3,a+.6)),390,1.6*math.sin(t*17)*(.5+.5*math.sin(t*3)));v,p=viewL(im,*keys(t,[(a,(cc[0]+20,350,1.45)),(c['trav'],(cc[0]+22,342,1.75)),(c['ask'],(cc[0]+30,342,1.75)),(c['ask']+.40,(ff[0]+22,336,1.8)),(c['fin'],(ff[0]+6,336,1.35))]));LB(v,t,a+.02,c['ask']-.03,'WHEN TWO THINGS','TRAVEL TOGETHER',None,AMB);LB(v,t,c['ask'],c['fin']-.03,"ASK WHO'S",'DRIVING',None,RED)
    else:                                                           # ---- finish your coffee
        a=c['fin'];out=ss(t,c['bad']+.10,DUR-.15);im,p0,r=hero(t,0,lp(lp(40,-14,ss(t,a,a+.7)),26,ss(t,DUR-.55,DUR-.03))+1.5*math.sin(t*2),1.2*math.sin(t*1.5),lp(10,0,ss(t,a,DUR)))
        d=HAND['cig'];x=lp(36,-150,out);A=paste_(im,d,x-22,404+30*out,.62);tp=at(A,d['tip']);plume(im,tp[0],tp[1]-3,t,120,16,2,15,20,.8*(1-out*.6),.45,SMK,-30-40*out,.4)
        v,p=viewL(im,*keys(t,[(a,(150,280,1.12)),(a+.8,(150,262,1.2)),(DUR-.05,(150,262,1.12))]));LB(v,t,a+.02,c['bad']-.03,'FINISH','YOUR COFFEE',None,MINT,374);LB(v,t,c['bad'],DUR-.12,'IT WAS ONLY IN','BAD COMPANY',None,VIO,374)
    return cuts(v,t,C,['real','so','put',c['look']+.62,'lot',c['cigr']+.36,'tend','smoke','cup','split','link','big','have','two','fin'])
import scen as _S
_c_=_S._c
if __name__=='__main__':main('behindthecup',frame,DUR,sys.argv)
