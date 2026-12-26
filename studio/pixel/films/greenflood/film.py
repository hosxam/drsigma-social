import sys;sys.path.insert(0,'/home/claude/px/vid/greenflood')
from scen import *
import scen as S,kit
from kit import _b
C,DUR=cues('greenflood',dict(shak=('shes shaking',0,-.08),hurt=('and it hurts',0,-.08),why=('why cant',0,-.10),fol=('follow the',0,-.10),one=('and one pipe',0,-.06),gut=('to the gut',0,0),stone=('a stone has',0,-.10),drop=('dropped',0,0),cork=('like a cork',0,-.08),noth=('nothing',0,-.06),back=('the bile backs',0,-.10),yel=('thats the yellow',0,-.10),germ=('and germs climb',0,-.10),still=('into the still',0,-.05),fev=('thats the fever',0,-.10),beh=('behind the',0,-.10),wal=('the wall',0,-.10),seal=('until the seals',0,-.04),leak=('and the germs leak',0,-.05),blood=('into her blood',0,-.04),how=('thats how',0,-.12),crash=('can crash',0,-.05),so=('so antibiotics',0,-.02),half=('thats half',0,-.06),now=('they go in',0,-.12),but=('but no',0,-.10),some=('somebody',0,-.10),scope=('a scope',0,-.10),two=('within two',0,-.12),conf=('and if shes',0,-.10),falls=('or her pressure',0,-.05),soon=('as soon as',0,-.08),name=('its called',0,-.12),later=('the gallbladder',0,-.12),ton=('tonight think',0,-.12)),tail=1.05)
c=C;TK=c['drop']+.30;LOOP=DUR-.40;POP=c['name']+.55
vw=lambda im,k:view(im,k[0],k[1],max(1.11,k[2]))
sk=lambda k,d:(k[0]+d[0],k[1]+d[1],k[2])
def duct(t):return float(np.interp(t,[c['beh'],c['wal'],c['leak'],c['how'],POP,POP+.9,DUR],[.30,.66,.88,1.,1.,.22,.12]))
def blood(t):return float(np.interp(t,[c['beh'],c['blood'],c['crash'],c['crash']+.7,c['now']+.3,c['but'],c['falls'],c['falls']+.5,c['soon'],c['name']-.2,POP+1.2,DUR],[.92,.90,.84,.30,.30,.44,.44,.24,.26,.55,.80,.90]))
def HUD(v,t):hud(v,t,duct(t),blood(t),float(ss(t,c['beh']+.02,c['beh']+.22)))
def crop(t,ks,f):
    """camera over the tall cut: keys give world x,y,zoom"""
    k=keys(t,ks);im,x0,y0,R=f(k[0],k[1]);v,p=vw(im,(k[0]-x0,k[1]-y0,k[2]));return v,(lambda x,y:p(x-x0,y-y0))
def face_(t,z0,z1,a,b,**k):im=her(t,**k);return vw(im,keys(t,[(a,(150,236,z0)),(b,(150,228,z1))]))
def frame(t):
    t=float(t);v=None
    if t<c['shak']:
        e=float(ss(t,.06,.30));v,p=face_(t,1.16,1.42,0,c['shak'],eye=max(.02,.95*e),yel=1.,sweat=1.,flush=.35,shiv=.5*float(ss(t,.35,.5)));chip(v,0,t-.62,'YELLOW',t);LB(v,t,.04,c['shak']-.04,'HER EYES','ARE YELLOW',None,AMB)
    elif t<c['hurt']:
        a=c['shak'];im=ward('b' if (t-a)%1.1>1.0 else 'a',t,1.);v,p=vw(im,keys(t,[(a,(150,264,1.14)),(c['hurt'],(150,262,1.32))]));chip(v,0,9,'YELLOW',t);chip(v,1,t-a-.55,'FEVER',t);LB(v,t,a+.02,c['hurt']-.04,'SHAKING','WITH FEVER',None,RED)
    elif t<c['why']:
        a=c['hurt'];im=ward('g' if .3<(t-a)<1.0 else 'f',t,.45);x,y=154,353;q=float(ss(t,a+.1,a+.35));glow(im,x,y,36+4*math.sin(t*9),q*.95);v,p=vw(im,keys(t,[(a,(150,290,1.12)),(a+.5,(142,318,1.30)),(c['why'],(136,334,1.62))]));X0,Y0=p(x,y)
        if q>.5:ring(v,X0,Y0,22,t,a+.3,(255,120,90))
        chip(v,0,9,'YELLOW',t);chip(v,1,9,'FEVER',t);chip(v,2,t-a-.35,'PAIN',t);LB(v,t,a+.02,c['why']-.04,'PAIN UNDER HER','RIGHT RIBS',None,RED)
    elif t<c['fol']:
        a=c['why'];im=ward('b' if (t-a)%1.3>1.2 else 'a',t,.6,mn=.4*float(ss(t,a,c['fol'])));v,p=vw(im,keys(t,[(a,(160,212,1.14)),(c['fol'],(166,208,1.20))]))
        for i,n in enumerate(('YELLOW','FEVER','PAIN')):chip(v,i,9,n,t)
        LB(v,t,a+.02,c['fol']-.04,"WHY CAN'T IT WAIT",'UNTIL MORNING?',None,AMB)
    elif t<c['stone']:
        a,o=c['fol'],c['one'];g=float(ss(t,a+.55,a+1.25));im,P=organs(t,'far' if t<o+.02 else 'near',g if t<o else 1.,g if t<o else 1.,ph=(t*.42)%1);bp=lambda u:P(cl(u))
        if t<o:
            v,p=vw(im,keys(t,[(a,(118,196,1.14)),(o,(144,226,1.34))]));LB(v,t,a+.02,a+1.0,'FOLLOW','THE BILE',None,GRN)
            LB(v,t,a+1.06,o-.04,'THE LIVER','MAKES IT',None,GRN)
        else:v,p=vw(im,keys(t,[(o,(160,140,1.30)),(c['gut']+.1,(156,292,1.50)),(c['stone'],(154,300,1.56))]));LB(v,t,o+.02,c['stone']-.04,'ONE PIPE CARRIES','IT TO THE GUT',None,GRN)
        if t>=c['gut']-.05:ring(v,*p(*P(1.)),16,t,c['gut']-.05)
    elif t<c['back']:
        a=c['stone'];u=float(np.interp(t,[a,TK],[.10,UST]))if t<TK else UST;u=.10+(UST-.10)*cl((t-a)/(TK-a))**1.6;hit=t-TK;f0=t*.34 if t<TK else TK*.34+.10*(1-math.exp(-hit*3));d=shake(hit,7);y=at(u)[0]
        v,p=crop(t,[(a,(238,100,1.16)),(a+.4,(240,170,1.2)),(TK,(214,470,1.22)),(TK+.12,(206,520,1.50)),(c['back'],(208,530,1.62))],lambda X,Y:sec(t,X+d[0],Y+d[1],0,None,None,f0%1,u,t*16 if t<TK else 7,dry=float(ss(t,TK+.1,TK+.7))))
        LB(v,t,a+.02,TK-.05,'A STONE DROPS','INTO THE PIPE',None,AMB);LB(v,t,max(TK,c['cork']),c['noth']-.04,'LIKE A CORK','',None,AMB);LB(v,t,c['noth'],c['back']-.04,'NOTHING','FLOWS',None,RED)
        if 0<hit<.35:cv2.circle(v,p(*at(UST)[0]),int(30+240*hit),(255,240,190),2)
    elif t<c['yel']:
        a=c['back'];q=float(ss(t,a+.02,c['yel']-.05));v,p=crop(t,[(a,(208,520,1.45)),(c['yel'],(228,270,1.16))],lambda X,Y:sec(t,X,Y,.35*q,None,lp(1.,.05,q),(.02*t)%1,UST,7));LB(v,t,a+.02,c['yel']-.04,'THE BILE','BACKS UP',None,GRN)
        for i in range(4):
            x,y=p(*at(cl(lp(.72,.05,(t*1.1+i/4)%1)))[0])
            for col,w in((INK,6),((214,255,150),3)):cv2.polylines(v,[np.array([(x-8,y+6),(x,y-3),(x+8,y+6)],np.int32)],False,col,w)
    elif t<c['germ']:
        a=c['yel'];k=float(ss(t,a+.05,a+.65));v,p=face_(t,1.50,1.70,a,c['germ'],eye=.95,yel=.15+.85*k,sweat=.6,flush=.2);LB(v,t,a+.02,c['germ']-.04,"THAT'S",'THE YELLOW',None,AMB)
    elif t<c['fev']:
        a,s=c['germ'],c['still'];R=SF['L'][2]['R'];q=t-a
        def f(X,Y):
            im,x0,y0,_=sec(t,X,Y,.35,None,0.,(.02*t)%1,UST,7,dry=1.);L=[climber(min(1.,-1.+q*1.15+.0-.13*i+.35),i,t,R) for i in range(16)];germs(im,x0,y0,t,[l for i,l in enumerate(L) if -1.+q*1.15-.13*i+.35>-1],.60);germs(im,x0,y0,t,crowd(t,20*float(ss(t,s,c['fev'])),R),.60);return im,x0,y0,R
        v,p=crop(t,[(a,(150,600,1.22)),(s-.1,(176,560,1.34)),(c['fev'],(226,420,1.22))],f);LB(v,t,a+.02,s-.04,'GERMS CLIMB UP','FROM THE GUT',None,(200,90,180));LB(v,t,s,c['fev']-.04,'INTO THE','STILL BILE',None,GRN)
    elif t<c['beh']:
        a=c['fev'];v,p=face_(t,1.14,1.28,a,c['beh'],o=.35+.3*math.sin(t*46),eye=.78,yel=1.,sweat=1.,flush=.95,shiv=1.);chip(v,1,t-a-.1,'FEVER',t);LB(v,t,a+.02,c['beh']-.04,"THAT'S",'THE FEVER',None,RED)
    elif t<c['wal']:
        a=c['beh'];q=float(ss(t,a+.3,c['wal']));j=.8*math.sin(t*44)*q;R=SF['L'][int(round((.35+.65*q)*5))]['R']
        def f(X,Y):
            im,x0,y0,_=sec(t,X+j,Y,.35+.65*q,None,0.,(.02*t)%1,UST,7,dry=1.);germs(im,x0,y0,t,crowd(t,40,R),.62);return im,x0,y0,R
        v,p=crop(t,[(a,(224,480,1.42)),(c['wal'],(236,430,1.14))],f);LB(v,t,a+.02,c['wal']-.04,'BEHIND THE CORK','PRESSURE RISES',None,RED)
    elif t<c['how']:
        a,s,l,b=c['wal'],c['seal'],c['leak'],c['blood'];k=.42*float(ss(t,a+.1,s))+.58*float(ss(t,s+.05,l-.05));lk=cl((t-l+.25)/1.9);im=wall(t,k,lk);j=.7*math.sin(t*41)*k
        v,p=vw(im,keys(t,[(a,(140,250,1.12)),(s,(146,238,1.26)),(l,(146,230,1.56)),(b,(172,214,1.40)),(c['how'],(190,206,1.30))]));LB(v,t,a+.02,s-.04,'THE WALL','STRETCHES',None,(230,120,150));LB(v,t,s,l-.04,'THE SEALS','BREAK OPEN',None,AMB);LB(v,t,l,b-.04,'GERMS LEAK','THROUGH',None,(200,90,180));LB(v,t,b,c['how']-.04,'INTO HER','BLOOD',None,RED)
    elif t<c['so']:
        a,b=c['how'],c['crash']
        if t<b:
            R=SF['L'][5]['R']
            def f(X,Y):
                im,x0,y0,_=sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.);germs(im,x0,y0,t,crowd(t,40,R),.62);return im,x0,y0,R
            v,p=crop(t,[(a,(212,470,1.3)),(b,(206,528,1.75))],f);ring(v,*p(*at(UST)[0]),44,t,a+.15);LB(v,t,a+.02,b-.03,'ONE STONE','',None,AMB)
        else:im=ward('d' if t>b+.55 else 'c',t,.35,float(ss(t,b,b+.7)));v,p=vw(im,keys(t,[(b,(150,250,1.14)),(c['so'],(150,262,1.34))]));LB(v,t,b+.02,c['so']-.04,'CAN CRASH HER','BLOOD PRESSURE',None,RED)
    elif t<c['now']:
        a,h=c['so'],c['half'];R=SF['L'][5]['R']
        def f(X,Y):
            im,x0,y0,_=sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.);germs(im,x0,y0,t,crowd(t,40,R),.62);return im,x0,y0,R
        v,p=crop(t,[(a,(216,500,1.24)),(c['now'],(214,520,1.38))],f);B=card(v,t-a-.03,'ANTIBIOTICS NOW,','LEAVE THE STONE',96)
        if t>h:cross(v,t-h-.02,*B)
        LB(v,t,h+.05,c['now']-.04,"THAT'S HALF",'THE JOB',None,RED)
    elif t<c['but']:
        a=c['now'];im=drip(t,(t-a+.05)/.30,(t-c['now']-.55)/.30);v,p=vw(im,keys(t,[(a,(150,232,1.12)),(c['but'],(150,252,1.20))]));LB(v,t,a+.02,c['but']-.04,'THEY GO IN NOW','WITH FLUIDS',None,BLU)
    elif t<c['some']:
        a=c['but'];R=SF['L'][5]['R'];q=float(ss(t,a+.1,c['some']-.5))
        def f(X,Y):
            im,x0,y0,_=sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.);germs(im,x0,y0,t,crowd(t,40-14*q,R),.62);r=np.random.default_rng(4)
            for i in range(24):          # drug drops arrive, bounce about on the cork, nothing moves it
                u=cl((t-a)*1.4-i*.045)
                if u>0:g,_=at(lp(.30,.735,u),r.uniform(-.8,.8),R-6);_b(im,g[0]-x0+2*math.sin(t*7+i),g[1]-y0-7*abs(math.sin(t*8+i))*(u>=1),3.4,hx('0a3a60 1c7cb0 70c8ec e0f8ff'),(4,14,34))
            return im,x0,y0,R
        v,p=crop(t,[(a,(232,440,1.22)),(c['some'],(214,512,1.52))],f);LB(v,t,a+.02,c['some']-.04,'NO ANTIBIOTIC','CAN PULL A CORK',None,RED)
    elif t<c['scope']:
        a=c['some'];v,p=crop(t,[(a,(176,560,1.2)),(c['scope'],(160,606,1.62))],lambda X,Y:sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.));ring(v,*p(*SEC['DOOR']),26,t,a+.2);LB(v,t,a+.02,c['scope']-.04,'SOMEBODY MUST','OPEN THE PIPE',None,GRN)
    elif t<c['two']:
        a=c['scope'];u=float(np.interp(t,[a-.1,a+.35,c['two']-.12],[.05,.24,1.]));im,f=way(t,u);v,p=vw(im,keys(t,[(a,(156,180,1.14)),(a+.4,(152,210,1.2)),(c['two'],(146,404,1.60))]));LB(v,t,a+.02,c['two']-.04,'A SCOPE, DOWN','THROUGH THE MOUTH',None,BLU)
    elif t<c['conf']:
        a=c['two'];dn=float(ss(t,a-.4,a+.28));o=float(ss(t,a+.32,c['conf']+.15))*.42;v,p=crop(t,[(a,(150,560,1.20)),(c['conf'],(160,596,1.42))],lambda X,Y:sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.,tool=scope(dn,o)));LB(v,t,a+.02,c['conf']-.04,'WITHIN 2 DAYS','',None,GRN)
    elif t<c['soon']:
        a,b=c['conf'],c['falls']
        if t<b:v,p=face_(t,1.14,1.26,a,b,o=.15,eye=.52+.12*math.sin(t*2.6),yel=1.,sweat=1.,flush=.2,pale=.5,gaze=(.22*math.sin(t*2.2),.10),worry=.5);LB(v,t,a+.02,b-.04,"BUT IF SHE'S",'CONFUSED',None,RED)
        else:im=ward('d' if (t-b)%.9>.5 else 'c',t,.2,.5);v,p=vw(im,keys(t,[(b,(150,256,1.18)),(c['soon'],(150,262,1.36))]));LB(v,t,b+.02,c['soon']-.04,'OR HER BLOOD','PRESSURE FALLS',None,RED)
    elif t<c['name']:
        a=c['soon'];o=.42+.58*float(ss(t,a+.05,c['name']-.3));bl=float(ss(t,c['name']-.35,c['name']));v,p=crop(t,[(a,(160,590,1.26)),(c['name'],(186,556,1.34))],lambda X,Y:sec(t,X,Y,1.,None,0.,(.02*t)%1,UST,7,dry=1.,tool=scope(1.,o,bl)));LB(v,t,a+.02,c['name']-.04,'AS SOON AS',"SHE'S STEADY",None,GRN)
    elif t<c['later']:
        a=c['name'];q=t-POP;pl=float(ss(t,a+.12,POP+.05));D=SEC['DOOR'];su=lp(UST,.97,pl)
        if q<0:
            v,p=crop(t,[(a,(186,556,1.34)),(POP,(160,590,1.30))],lambda X,Y:sec(t,X+.8*math.sin(t*50),Y,1.,0 if pl>.3 else None,0.,(.02*t)%1,su,7+pl*6,dry=1.,tool=scope(1.,1.,1.,pl)))
        else:
            g=min(1.,q*3.);sx=(D[0]-12-46*min(1,q*1.6),D[1]+8+520*q*q);cr=float(ss(q,.35,1.0));dd=shake(q,5)
            def f(X,Y):
                im,x0,y0,R=sec(t,X+dd[0],Y+dd[1],0,1 if q<.8 else 2,None if cr>.98 else lp(0.,1.22,cr),(POP*.02+q*.75)%1,None,dry=0.,tool=scope(1.,1.,.6,1.) if q<.12 else scope(1.,.10));gush(im,x0,y0,t,g,cr);r=crowd(t,40*(1-cr),R)
                germs(im,x0,y0,t,[(x,y+min(1,q)*60,1.9) for x,y,_ in r],.6)
                if sx[1]<800:a_,m_=STN['big'][int(t*22)%24];put(im,a_,m_,sx[0]-x0,sx[1]-y0,.92)
                return im,x0,y0,R
            v,p=crop(t,[(POP,(160,590,1.30)),(c['later'],(196,520,1.12))],f)
        LB(v,t,a+.02,c['later']-.04,'ACUTE','CHOLANGITIS',None,GRN)
    elif t<c['ton']:
        a=c['later'];im,P=organs(t,'far',1.,1.,0,ph=(t*.42)%1);v,p=vw(im,keys(t,[(a,(104,304,1.27)),(c['ton'],(96,316,1.36))]));ax=ORG['far']['p']['ax'][2];S.tag(v,*[int(z) for z in np.add(p(ax[0],ax[1]),(-4,0))],'LATER',t);LB(v,t,a+.02,c['ton']-.04,'THE GALLBLADDER','CAN COME OUT LATER',None,AMB)
    else:
        a=c['ton'];k=float(ss(t,a+.15,a+.45));e=.95*(1-float(ss(t,LOOP+.05,DUR-.03)));v,p=face_(t,1.24,1.16,a,DUR,eye=max(.02,min(e,.95*blink(t,2.3,.2))),yel=1.,sweat=1.,flush=.35);R=int(3+45*k*(1-float(ss(t,LOOP,LOOP+.25))))
        if R>8:
            x,y=212,296;yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);v[d<R+4]=INK;v[d<R+2]=(250,240,214);m=d<R;im,x0,y0,_=sec(t,206,520,1.,None,0.,(.02*t)%1,UST,7,dry=1.);q=at(UST)[0];w=im[np.clip((yy-y)+int(q[1]-y0),0,H-1),np.clip((xx-x)+int(q[0]-x0),0,W-1)];v[m]=w[m]
        LB(v,t,a+.02,LOOP+.1,'TONIGHT, THINK','ABOUT THE CORK',None,AMB)
    if t>=c['beh'] and t<LOOP+.1:HUD(v,t)
    return cuts(v,t,C,['shak','hurt','why','fol','one','stone','yel','germ','fev','beh','wal','how','crash','so','now','but','some','scope','two','conf','falls','soon','later','ton'])
if __name__=='__main__':main('greenflood',frame,DUR,sys.argv)
