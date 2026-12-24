"""Mastitis: 'empty' is an order for more. The swelling bar is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptysignal']
from scen import *
C,DUR=cues('emptysignal',dict(why=('so why',0,-.06),baby=('her baby',0,-.08),every=('everyone says',0,-.08),out=('get the milk',0,-.04),allof=('all of it',0,-.05),milk=('milk is made',0,-.10),pipes=('and runs',0,-.05),now=('right now',0,-.08),nar=('squeezed narrow',0,-.06),pumps=('she pumps',0,-.10),but=('but the breast',0,-.10),order=('an order',0,-.05),empty=('empty means',0,-.04),wants=('wants more',0,-.05),so=('so it makes',0,-.08),mm=('more milk',0,-.06),behind=('behind the',0,-.06),swell=('more swelling',0,-.06),reach=('and she reaches',0,-.08),brk=('break the',0,-.02),feed=('feed the',0,-.14),chase=('and dont chase',0,-.08),last=('last drop',0,-.05),mass=('no hard',0,-.10),cold=('something cold',0,-.10),anti=('an anti',0,-.10),fors=('for the swelling',0,-.05),abx=('antibiotics on',0,-.10),most=('for most',0,-.06),no=('no it usually',0,-.03),starts=('it usually',0,-.10),notinf=('not infection',0,-.06),fever=('but if fever',0,-.10),red=('the redness',0,-.04),lump=('or a soft',0,-.02),seen=('she needs',0,-.10),same=('the same if',0,-.10),full=('full doesnt',0,-.12),em=('empty me',0,-.04),calm=('it means calm',0,-.06)),tail=1.05)
c=C;LOOP=round(DUR-.40,3);RING=round(c['reach']+.82,3)
SW=[(0,.70),(1.35,.70),(1.55,.92),(c['now'],.38),(c['nar']+.3,.62),(c['pumps'],.62),(c['mm'],.64),(c['swell'],.70),(c['swell']+.3,.86),(c['brk'],.94),(c['feed'],.90),(c['mass'],.80),(c['mass']+.25,.80),(c['mass']+.35,.98),(c['cold'],.98),(c['cold']+.4,.96),(c['anti'],.74),(c['fors'],.74),(c['abx']-.1,.28),(c['abx'],.62),(c['starts'],.62),(c['fever'],.74),(c['same'],.80),(c['full'],.86),(c['calm'],.86),(c['calm']+.95,.24),(DUR+1,.24)]
S_=lambda t:kf(SW,t)
def L_(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
def shot(im,t,K,sh=(0,0)):z=keys(t,K);return view(im,z[0]+sh[0],z[1]+sh[1],z[2])
def frame(t):
    t=float(t)
    if t>=LOOP:t=0.
    if t<c['baby']:                                          # the switch: empty, then the needle jumps past full
        g=1. if t<.25 else lp(1.,0.,ss(t,.25,1.20)) if t<1.38 else lp(0,1.30,ss(t,1.38,1.56));r=1-ss(t,.40,1.0);h=math.exp(-max(0,t-1.56)*3) if t>1.5 else 0;on=t>.20
        im=room(t,r,on,g,.62*ss(t,.35,1.35)+.10*ss(t,2,4),(1. if t<1.5 else .5)*on,2 if t>1.5 else int(on),h,0,ss(t,c['why'],c['why']+.6));k=shake(t-.20,3) if t<.9 else shake(t-1.50,5)
        v,p=shot(im,t,[(0,(165,270,1.42)),(.5,(165,270,1.40)),(1.3,(158,267,1.30)),(c['why'],(150,263,1.20)),(c['why']+.7,(166,318,1.70)),(c['baby'],(170,322,1.86))],k);hud(v,t,S_(t),1.,h*(1.4<t<2.4))
        if .20<t<.62:x,y=p(SWX,SWY);cv2.ellipse(v,(x,y),(int(20+150*(t-.2)),int(10+70*(t-.2))),0,0,360,(255,200,200),2)
        LB(v,t,.05,c['why']-.04,'HOT, RED AND','PAINFULLY FULL',None,RED);L_(v,t,'why','baby','WHY IS PUMPING IT','EMPTY A MISTAKE?',None,GOLD)
    elif t<c['every']:
        im=BAB['im'][0 if (t*.45)%1>.06 else 1].copy();dust(im,t);v,p=shot(im,t,[(c['baby'],(128,300,1.75)),(c['baby']+.7,(148,250,1.34)),(c['every'],(150,240,1.26))]);L_(v,t,'baby','every','HER BABY IS','3 WEEKS OLD',None,GR)
    elif t<c['milk']:                                        # everybody has advice
        a=c['every'];o=c['out'];z=c['allof'];gz=(-.16,.05) if t<o else (.16,.08) if t<z-.1 else (0,-.14);im=her(t,.95,1.,gz);v,p=shot(im,t,[(a,(150,186,1.12)),(c['milk'],(150,192,1.26))])
        bubble(v,t-a-.12,8,30,'GET IT OUT');bubble(v,t-o,VW-8,78,'GET IT OUT!',False);x=card(v,t-z,'EMPTY IT','COMPLETELY',330);L_(v,t,'every',z,'EVERYONE SAYS','GET THE MILK OUT',None,GOLD)
    elif t<c['pumps']:                                       # inside
        a,b,n=c['milk'],c['pipes'],c['now'];s=S_(t) if t>n else .10;s=lp(.08,.92,ss(t,n+.35,c['nar']+.35));f=lp(.30,.95,ss(t,a,b+.4))
        z=keys(t,[(a,(158,86,2.7)),(b-.3,(152,112,1.9)),(b+.5,(150,250,1.30)),(n-.1,(150,520,1.42)),(n+.5,(150,560,1.50)),(c['nar'],(150,590,1.75)),(c['pumps'],(150,600,2.0))]);v,p=gview(t,s,*z,fill=f,flow=lp(.72,.42,ss(t,n+.3,c['nar'])),jam=ss(t,n+.3,c['nar']),glo=1-ss(t,b,b+.5))
        L_(v,t,'milk','pipes','MILK IS MADE','IN TINY SACS',None,GOLD);L_(v,t,'pipes','now','DOWN THIN PIPES','',None,GOLD);hud(v,t,.22+.55*s,ss(t,n,n+.2));L_(v,t,'now','nar','THE TISSUE','IS SWOLLEN',None,RED);L_(v,t,'nar','pumps','PIPES SQUEEZED','NARROW',None,RED)
        if t>c['nar']-.05:
            k=5*abs(math.sin(t*7))
            for y in(500,596):
                if abs(y-z[1])<130:
                    x0,yy=p(150,y-int(np.clip(z[1]-260,0,TH-H)));[arrow(v,x0+e*(28+k),yy,-e,0,.9) for e in(-1,1) if 80<yy<350]
    elif t<c['but']:                                         # to the last drop
        a=c['pumps'];q=ss(t,a+.1,c['but']-.35);im=room(t,0,True,lp(.95,0.,q),lp(.15,.86,q),1.,1,0.,0.,ss(t,a+.3,a+.8));v,p=shot(im,t,[(a,(150,263,1.22)),(a+.3,(150,264,1.24)),(a+1.0,(142,322,1.66)),(c['but'],(140,326,1.78))],(math.sin(t*70)*.5,0));hud(v,t,S_(t));L_(v,t,'pumps','but','SHE PUMPS UNTIL','NOTHING IS LEFT',None,GOLD)
    elif t<c['so']:                                          # the order book
        a=c['but'];e=c['empty'];w=c['wants'];k=shake(t-e-.02,5);im=book(t,t-e-.02,ss(t,w,w+.45));v,p=shot(im,t,[(a,(150,262,1.22)),(a+.3,(150,262,1.12)),(e-.1,(150,262,1.12)),(e+.1,(140,266,1.17)),(w-.1,(142,266,1.17)),(w+.3,(160,268,1.17)),(c['so'],(158,268,1.20))],k);hud(v,t,S_(t))
        L_(v,t,a,'empty','THE BREAST KEEPS','AN ORDER BOOK',None,GOLD);L_(v,t,'empty','wants','EMPTY MEANS','',None,RED);L_(v,t,'wants','so','THE BABY','WANTS MORE',None,RED)
    elif t<c['reach']:                                       # more milk, same pipes
        a,m,b,w=c['so'],c['mm'],c['behind'],c['swell'];s=lp(.72,.80,ss(t,a,w))+.20*ss(t,w,w+.25);z=keys(t,[(a,(150,130,1.55)),(m,(150,170,1.32)),(b,(150,330,1.36)),(b+.6,(150,480,1.6)),(w,(150,500,1.66)),(w+.25,(150,440,1.16)),(c['reach'],(150,430,1.2))])
        v,p=gview(t,s,*z,fill=lp(.45,1.05,ss(t,a,m+.5)),flow=.45,jam=1.,glo=1.);        oy=int(np.clip(z[1]-260,0,TH-H))
        for i in range(int(20*ss(t,a,m))):                   # pearls press down and pile up at the narrow place
            r=RR[60+i];u=(t*.55+r[0])%1;y=lp(300,488,min(1,u*1.3));x,yy=p(150+(-6 if y<400 else 4)+(r[1]-.5)*18,y-oy)
            if 0<yy<VH:pearl(v,x,yy,(4.0,5.2)[i%2])
        hud(v,t,S_(t),1.,1. if w<t<w+.4 else 0)
        L_(v,t,'so','mm','SO IT MAKES MORE','',None,RED);L_(v,t,'mm','behind','MORE MILK','',None,RED);L_(v,t,'behind','swell','BEHIND THE SAME','NARROW PIPES',None,RED);L_(v,t,'swell','reach','MORE SWELLING','',None,RED)
    elif t<c['feed']:
        if t<RING:
            a=c['reach'];im=room(t,ss(t,a,a+.55),False,1.15,.20,0,2,.4);v,p=shot(im,t,[(a,(156,264,1.26)),(RING,(172,272,1.46))]);hud(v,t,S_(t));L_(v,t,'reach',RING,'SHE REACHES FOR','THE PUMP AGAIN',None,RED)
        else:                                                # round and round, then it snaps
            b=c['brk']+.16;v,_=gview(t,.98,150,430,1.12,fill=1.05,flow=.4,jam=1.);v=u8(v*np.array([.42,.36,.46]));ring(v,t,1. if t>RING+.2 else t-RING+.03,(t-RING)*2.6,t-b if t>b else -1.);hud(v,t,S_(t));L_(v,t,c['brk'],'feed','BREAK','THE CIRCLE',None,GR)
    elif t<c['chase']:
        a=c['feed'];im=BAB['im'][0 if (t*.6)%1>.06 else 1].copy();dust(im,t);v,p=shot(im,t,[(a,(150,236,1.22)),(c['chase'],(132,290,1.62))]);L_(v,t,'feed','chase','FEED THE BABY','AS USUAL',None,GR)
    elif t<c['mass']:
        a=c['chase'];im=room(t,0,True,.02,.86,.35,1,0.,0.,1.);v,p=shot(im,t,[(a,(118,318,1.60)),(c['mass'],(106,320,1.84))]);x=card(v,t-a+.02,'EMPTY IT','COMPLETELY',62);cross(v,t-c['last'],*x);L_(v,t,'chase','mass',"DON'T CHASE",'THE LAST DROP',None,GR)
    elif t<c['cold']:                                        # pressing makes it worse
        a=c['mass'];h=a+.30;k=ss(t,a,h);s=lp(.72,1.,ss(t,h,h+.10));sh=shake(t-h,6);v,p=gview(t,s,150+sh[0],560+sh[1],1.30,fill=1.,flow=.4,jam=1.,throb=0);d=lp(120,34,k)+(4*math.sin((t-h)*22) if t>h else 0)
        for y in(150,226,302):arrow(v,135-d,y,1,0,1.5);arrow(v,135+d,y,-1,0,1.5)
        hud(v,t,S_(t),1.,1. if h<t<h+.5 else 0);cross(v,t-h-.22,58,120,154,210);L_(v,t,'mass','cold','NO HARD MASSAGE','',None,RED)
    elif t<c['anti']:
        a=c['cold'];im=cold(t,t-a);v,p=shot(im,t,[(a,(150,256,1.12)),(c['anti'],(150,262,1.2))],shake(t-a-.22,2));hud(v,t,S_(t));L_(v,t,'cold','anti','SOMETHING COLD','ON IT',None,ICEC)
    elif t<c['abx']:
        a=c['anti'];b=a+.92
        if t<b:im=tablet(t,t-a);v,p=shot(im,t,[(a,(150,258,1.14)),(b,(150,268,1.3))],shake(t-a-.24,3))
        else:
            q=ss(t,b,b+.85);v,p=gview(t,lp(.80,.12,q),150,*keys(t,[(b,(560,1.62,0)),(c['abx'],(500,1.34,0))])[:2],fill=lp(1.,.7,q),flow=lp(.42,.72,q),jam=1-q)
            if q<1:
                for i in range(16):r=RR[20+i];x=int(r[0]*VW);y=int((r[1]*VH+t*60)%VH);v[y-2:y+3,x-1:x+1]=(170,240,224);v[y:y+1,x-2:x+3]=(170,240,224)
        hud(v,t,S_(t));L_(v,t,'anti','abx','ANTI-INFLAMMATORY','FOR THE SWELLING',None,GR)
    elif t<c['starts']:
        a=c['abx'];m=c['most'];im=abx(t);v,p=shot(im,t,[(a,(150,262,1.12)),(c['starts'],(148,262,1.18))]);leafc(v,164,96,'DAY','1',t-a-.18);L_(v,t,'abx','most','ANTIBIOTICS ON','THE FIRST DAY?',None,GOLD);L_(v,t,'most','starts','FOR MOST WOMEN','NO',None,RED);cross(v,t-c['no']+.06,164,96,84,88)
    elif t<c['fever']:
        a=c['starts'];b=c['notinf'];v,p=gview(t,.62+.08*math.sin((t-a)*5),*keys(t,[(a,(150,600,1.7)),(b,(150,520,1.2)),(c['fever'],(150,510,1.16))]),fill=.9,flow=.5,jam=.6);hud(v,t,S_(t));lens(v,t,120,196,t-b);L_(v,t,'starts','notinf','IT USUALLY STARTS','AS INFLAMMATION',None,RED);L_(v,t,'notinf','fever','NOT INFECTION','',None,GR)
    elif t<c['seen']:
        v=tiles(t,(t-c['fever']-.12,t-c['red'],t-c['lump']))
    elif t<c['same']:
        a=c['seen'];im=CLI[0 if t<a+.22 else 2 if int(t*7)%3 else 1].copy();dust(im,t,12);v,p=shot(im,t,[(a,(150,236,1.12)),(c['same'],(150,232,1.26))]);L_(v,t,'seen','same','SHE NEEDS','TO BE SEEN',None,GR)
    elif t<c['full']:
        a=c['same'];v,p=gview(t,.80+.06*math.sin(t*5),*keys(t,[(a,(150,470,1.3)),(c['full'],(150,520,1.42))]),fill=1.,flow=.4,jam=.8);hud(v,t,S_(t));q=(t-a-.05)/.27;i=int(np.clip(q,0,4));D=('MON','TUE','WED','THU','FRI');leafc(v,93,118,'STILL RED',D[i],q-i if i==0 else .2,84,88) if 0 else None
        for j in range(i+1):leafc(v,40+j*26,96+j*20,'',D[j],(t-a-.05-.27*j),84,88)
        L_(v,t,'same','full','OR IF IT','NEVER SETTLES',None,RED)
    else:                                                    # not an order. a call for calm
        a=c['full'];m=c['calm'];r=lp(.0,.68,ss(t,a,a+.45))*(1-ss(t,c['em']+.30,c['em']+.75));q=ss(t,m,m+.8);im=room(t,r,False,lp(1.15,.72,q),0.,0,1 if q>.4 else 2,.4*(1-q),ss(t,m-.25,m+.1));v,p=shot(im,t,[(a,(156,264,1.24)),(c['em'],(166,269,1.40)),(m,(150,264,1.22)),(LOOP,(150,263,1.19))]);hud(v,t,S_(t))
        L_(v,t,'full','calm',"FULL DOESN'T MEAN",'EMPTY ME',None,RED);L_(v,t,'calm',LOOP,'IT MEANS','CALM ME DOWN',None,GR)
    return cuts(v,t,C,['baby','every','milk','pumps','but','so','reach',RING,'feed','chase','mass','cold','anti',c['anti']+.92,'abx','starts','fever','seen','same','full'])if abs(t-LOOP)>.13 else mosaic(v,1-abs(t-LOOP)/.13)
if __name__=='__main__':main('emptysignal',frame,DUR,sys.argv)
