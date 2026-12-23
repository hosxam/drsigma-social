"""Quinsy: a sealed pocket of pus pushes the tonsil across and locks the jaw. Let it out."""
import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
from scen import *
C,DUR=cues('lockedjaw',dict(why=('so why',0,-.06),nine=('hes 19',0,-.07),start=('it started',0,-.08),voice=('now his',0,-.07),spoon=('and he can',0,-.07),shine=('shine a',0,-.08),one=('one tonsil',0,-.06),moved=('it has moved',0,-.05),behind=('behind it',0,-.07),pocket=('a pocket',0,-.05),noway=('it has no',0,-.06),push=('so it pushes',0,-.06),slide=('the tonsil',0,-.08),tag=('and the little',0,-.06),shove=('gets shoved',0,-.05),
    door=('right next',0,-.08),inf=('the inflammation',0,-.06),tight=('they tighten',0,-.05),hold=('and they hold',0,-.05),tabs=('stronger tablets',0,-.42),travel=('a tablet',0,-.10),noblood=('and no blood',0,-.06),pool=('pool of',0,0),send=('send him',0,-.08),needle=('a needle',0,-.08),cut=('or a small',0,-.05),empt=('and the pocket',0,-.05),abx=('antibiotics clear',0,-.08),drool=('drooling or',0,-.08),brea=('or struggling',0,-.05),air=('airway first',0,-.08),both=('sore on',0,-.08),wide=('and he opens',0,-.05),plain=('probably a',0,-.06),side=('one side and',0,-.08),lock=('and a locked',0,-.05),out=('let the',0,-.08)),tail=1.25)
c=C;L_=lambda *a,**k:LB(*a,**k);EAT=DUR-.62
BMP=.30;BMP2=1.12
def sh2(t,*ts):return tuple(np.sum([shake(t-a,s) for a,s in ts],0))
def V(im,k,s=(0,0)):return view(im,k[0]+s[0],k[1]+s[1],k[2])
def bite(t,b):
    """0 far, 1 pressed on the lip"""
    return ss(t,b-.24,b)
def kitchen(t):
    """the roll comes up, the jaw stops, the roll bumps his teeth"""
    y=436-114*ss(t,-.02,BMP);q=t-BMP
    if q>0:y=322+15*math.sin(min(1,q/.42)*math.pi)+0
    if t>BMP2-.32:y=322+24*(1-ss(t,BMP2-.24,BMP2))*ss(t,BMP2-.62,BMP2-.30)
    if t>BMP2:y=322+30*ss(t,BMP2+.10,BMP2+.55)
    o=.95*0+lp(.05,.27,ss(t,-.02,.22))+.035*math.sin(t*17)*(.3<t<1.9)+.03*math.sin(t*9);return y,o
def split(top,bot,k1,k2,col=(250,240,214)):
    a,p=view(top,*k1);b,p2=view(bot,*k2);v=a.copy();v[:236]=a[122:358];v[244:480]=b[122:358];v[236:244]=INK;v[238:242]=col;return v,(lambda x,y:(p2(x,y)[0],p2(x,y)[1]+122))
def lens(v,src,cx,cy,r,col):
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-cx,yy-cy);v[d<r+5]=INK;v[d<r+3.5]=col;k=d<r;v[k]=src[k]
def midline(v,p,a):
    x,y0=p(150,176);x,y1=p(150,336);n=int(lp(0,y1-y0,a))
    for y in range(int(y0),int(y0)+n,9):v[y:y+5,int(x)-1:int(x)+1]=(255,250,210)
def frame(t):
    t=float(t);c=C;S=0
    if t<c['nine']:                                        # it will not go in
        w=c['why'];y,o=kitchen(t);im=eat(t,y,o,min(1,.3+ss(t,.25,.5)),gaze=(0,-2.2 if t<w+.3 else 0),sq=ss(t,.22,.42),squash=max(0,1-abs(t-BMP)*9)+max(0,1-abs(t-BMP2)*9),dy=-3*max(0,1-abs(t-BMP-.05)*8));crumbs(im,t,BMP,150,322);crumbs(im,t,BMP2,150,322,2,16)
        v,p=V(im,keys(t,[(0,(150,286,1.16)),(BMP,(150,286,1.18)),(w-.05,(150,280,1.26)),(w,(150,264,1.12)),(c['nine'],(150,272,1.24))]),sh2(t,(BMP,8),(BMP2,5)));hud(v,t,lp(.9,.2,ss(t,.02,.36)) if t<.5 else .2)
        L_(v,t,-.5,w-.05,'HIS THROAT HURTS','ON ONE SIDE');L_(v,t,w,c['nine']-.05,"SO WHY WON'T",'HIS JAW OPEN?')
    elif t<c['start']:
        a=c['nine'];im=KB.copy();dust(im,t);onto(im,t,0,dy=1.5*math.sin(t*2.4),worry=.7,brow=(.1,.1),gaze=(0,0));v,p=V(im,keys(t,[(a,(150,250,1.42)),(c['start'],(150,250,1.18))]));L_(v,t,a,c['start']-.04,"HE'S 19",'',None,BLU)
    elif t<c['voice']:                                     # both sides, ordinary
        a=c['start'];im=throat(t,0,1.,lx=10*math.sin((t-a)*2.6),ly=0,rad=26,red=(1.,1.),amb=.26);v,p=V(im,keys(t,[(a,(150,250,1.9)),(a+.45,(150,254,1.3)),(c['voice'],(150,254,1.14))]));L_(v,t,a+.03,c['voice']-.05,'IT STARTED AS','A SORE THROAT',None,GOLD);hud(v,t,.9)
    elif t<c['shine']:
        a=c['voice'];s=c['spoon'];tb=C['spoon']+1.04
        im=KB.copy();dust(im,t);o=(.10+.10*abs(math.sin(t*11))*(.5+.5*math.sin(t*5))) if t<s else .25+.03*math.sin(t*15);onto(im,t,o,dy=1.4*math.sin(t*2.4)-3*max(0,1-abs(t-tb)*8),worry=1.,brow=(.1,.1),sq=.8,gaze=(0,0) if t<s else (.8,-2.2))
        if t>s:sy=lp(480,300,ss(t,s+.1,tb));q=t-tb;sy+=9*abs(math.sin(q*9))*math.exp(-q*2) if q>0 else 0;spoon(im,153,sy,80)
        v,p=V(im,keys(t,[(a,(150,270,1.2)),(s-.02,(150,276,1.3)),(s,(150,284,1.24)),(c['shine'],(150,276,1.36))]),sh2(t,(tb,5)));hud(v,t,.2)
        if t<s:
            x0,y0,w,h=138,286,121,50;v[y0-2:y0+h+2,x0-2:x0+w+2]=(18,16,24);v[y0:y0+h,x0:x0+w]=(12,26,32);txt(v,(x0+7,y0+7),'VOICE',SK,(190,226,226));xs=np.arange(x0+5,x0+w-5);e=.4+.6*np.abs(np.sin((xs*.05-t*5)));yy=(y0+31+9*e*np.round(np.sin(xs*.17-t*22)*1.5)/1.5).astype(int);P=[np.stack([xs,yy],1).astype(np.int32)];cv2.polylines(v,P,False,(110,70,20),4);cv2.polylines(v,P,False,(255,190,80),2)
        L_(v,t,a+.02,s-.04,'HIS VOICE','IS THICK',None,GOLD);L_(v,t,s+.02,c['shine']-.05,'HE CAN BARELY','FIT A SPOON')
    elif t<c['behind']:                                    # the torch goes in
        a=c['shine'];o=c['one'];m=c['moved']
        if t<o-.12:
            im=(KB*.42).astype(np.uint8);onto(im,t,.27+.02*math.sin(t*13),worry=.8,sq=.7,gaze=(0,1),dy=math.sin(t*2.4),light=1.);hx_,hy=lp(330,238,ss(t,a-.05,a+.38)),lp(480,400,ss(t,a-.05,a+.38));torch(im,152,307,hx_,hy,ss(t,a+.2,a+.42));v,p=V(im,keys(t,[(a,(150,280,1.2)),(a+.45,(150,300,1.45)),(o-.12,(150,307,3.2))]));L_(v,t,a+.02,o-.16,'SHINE A','LIGHT IN',None,GOLD)
        else:
            a=o-.12;lx=float(np.interp(t,[a,o+.25,o+.75,99],[-15,-13,11,11]));im=throat(t,.8,lx=lx,ly=3,rad=19,red=(.15,1.),amb=.13);v,p=V(im,keys(t,[(a,(150,240,2.0)),(a+.3,(150,246,1.22)),(m,(164,238,1.36)),(c['behind'],(176,236,1.52))]))
            tn=TH.px(9,-6,6)
            L_(v,t,o+.02,m-.05,'ONE TONSIL',"ISN'T ONLY RED",p(*tn) if lx>4 else None);L_(v,t,m,c['behind']-.04,'IT HAS','MOVED',p(*tn))
            if t>m:arrow(v,p(178,250)[0],p(178,250)[1]+34,math.pi,1.1+.2*math.sin(t*14))
    elif t<c['slide']:                                     # the sealed pocket
        a,b,n,u=c['behind'],c['pocket'],c['noway'],c['push'];f=.02+.5*ss(t,b-.1,n)+.12*ss(t,n,u)+.24*ss(t,u,c['slide']-.05);im=cut_(t,f);cx,cy=spx(*SE.cur(f))
        if n<t<u:
            for i in range(4):
                g=(t*2.2)%1;an=i*math.pi/2+.6;r=26*(1+.0*i)*f*1.5;arrow(im,cx+math.cos(an)*(r*.4+10*g),cy+math.sin(an)*(r*.6+12*g),an,.62,(255,240,170))
        if t>u:arrow(im,cx-62-10*ss(t,u,u+.5),cy+22,math.pi+.1,1.1)
        v,p=V(im,keys(t,[(a,(140,230,1.12)),(b,(172,226,1.55)),(n,(176,226,2.0)),(u,(172,226,1.9)),(c['slide'],(150,226,1.45))]),(0,0) if not n<t<u else (1.2*math.sin(t*50),0))
        L_(v,t,a+.02,b-.04,'BEHIND IT','',None,GOLD) if b-a>.5 else None;L_(v,t,b,n-.05,'A POCKET FILLS','WITH PUS',p(cx,cy),GOLD);L_(v,t,n,u-.05,'NO WAY OUT','',p(cx,cy));L_(v,t,u,c['slide']-.05,'SO IT PUSHES','')
    elif t<c['door']:                                      # from the front: tonsil in, tag across
        a,g,s=c['slide'],c['tag'],c['shove'];f=.62*ss(t,a+.25,g-.15)+.38*ss(t,s-.1,s+.7);im=throat(t,f,lx=5,ly=3,rad=33,ghost=.9*ss(t,a,a+.3));v,p=V(im,keys(t,[(a,(150,250,1.14)),(g-.1,(176,236,1.42)),(g+.3,(146,226,1.5)),(c['door'],(144,226,1.6))]))
        if t<g:arrow(v,*[z+o for z,o in zip(p(*TH.px(15-8*f,-6,6)),(0,0))],math.pi,1.+.15*math.sin(t*12))
        tp=TH.px(-12.5*f,5,3)
        if t>s-.1:arrow(v,p(*tp)[0]+4,p(*tp)[1]+26,math.pi,1.+.15*math.sin(t*12))
        midline(v,p,ss(t,a+.1,a+.5));L_(v,t,a+.02,g-.05,'THE TONSIL','SLIDES INWARD',None);L_(v,t,g,s-.04,'THE LITTLE TAG','AT THE BACK',p(*tp),GOLD);L_(v,t,s,c['door']-.05,'IS SHOVED','ACROSS',p(*tp),GOLD)
    elif t<c['tabs']:                                      # next door: the jaw muscle
        a,i,g,h=c['door'],c['inf'],c['tight'],c['hold'];cl_=ss(t,g,g+.75);im=cut_(t,1.,cl_)
        if t>i:heat(im,t,ss(t,i,g+.1))
        mx,my=spx(39,34)
        if t>g:
            z=1+.12*math.sin(t*16);arrow(im,mx+1,my-72+16*cl_,math.pi/2,z);arrow(im,mx-2,my+100-16*cl_,-math.pi/2,z)
        v,p=V(im,keys(t,[(a,(160,230,1.3)),(a+.6,(218,200,1.62)),(i,(218,204,1.66)),(g,(214,206,1.45)),(c['tabs'],(186,214,1.22))]),(1.0*math.sin(t*55)*(cl_>.9),0));hud(v,t,.9-.7*cl_)
        if t>i+.15:
            f=KB.copy();onto(f,t,.95-.70*cl_,worry=.2+.8*cl_,sq=cl_*.7,gaze=(0,0),light=.4);q=view(f,150,lp(296,300,cl_),1.18)[0];r=int(41*ss(t,i+.15,i+.35));q=np.roll(q,(0+(-0)),0);src=np.roll(np.roll(q,56-135,1),150-int(240-(260-(310)*0)*0),0)
            if r>8:lens(v,src,56,150,r,(255,186,70) if cl_<.7 else (255,74,88))
        L_(v,t,a+.02,i-.05,'NEXT DOOR:','THE JAW MUSCLE',p(mx,my));L_(v,t,i,g-.05,'INFLAMMATION','REACHES IT',None,GOLD);L_(v,t,g,h-.04,'IT TIGHTENS','');L_(v,t,h,c['tabs']-.05,'AND HOLDS ON','')
    elif t<c['travel']:                                    # the tempting answer
        a=c['tabs'];im=KB.copy();dust(im,t);onto(im,t,.22,dy=1.4*math.sin(t*2.4),worry=.9,sq=.7,gaze=(-1,-1));v,p=V(im,keys(t,[(a,(150,262,1.12)),(c['travel'],(150,270,1.24))]));hud(v,t,.2)
        r=np.random.default_rng(3)
        for j in range(9):
            q=t-a-.35-j*.07
            if q>0:
                x=30+j*27;yf=330+r.uniform(-14,10);y=min(yf,-20+900*q*q);sq_=max(0,1-abs(y-yf)/3)*0;P=(int(x),int(y));cv2.ellipse(v,P,(13,9),20*j,0,360,INK,-1);cv2.ellipse(v,P,(11,7),20*j,0,360,(40,176,204),-1);cv2.ellipse(v,(P[0]-2,P[1]-2),(7,3),20*j,0,360,(150,238,244),-1);ln(v,(P[0]-4,P[1]+3),(P[0]+4,P[1]-3),(12,96,124),1)
        card(v,t-a-.05,'STRONGER TABLETS','AND HOME?',352)
    elif t<c['send']:                                      # no blood flows through pus
        a,n,k=c['travel'],c['noblood'],c['pool'];im=blood(t,t-a+.4,ss(t,n-.3,n+.9));v,p=V(im,keys(t,[(a,(206,150,1.7)),(n-.1,(226,190,1.5)),(n+.4,(212,210,1.3)),(k,(170,250,1.2)),(c['send'],(160,256,1.12))]))
        L_(v,t,a+.02,n-.05,'TABLETS TRAVEL','IN THE BLOOD',None,BLU);L_(v,t,n,k+.12,'NO BLOOD FLOWS','THROUGH PUS',p(140,250),RED)
        if t>k+.12:b=card(v,t-k-.12+.1,'STRONGER TABLETS','AND HOME',340);cross(v,t-k-.28,*b)
    elif t<c['needle']:
        a=c['send'];im=ent(t,ss(t,a+.1,a+.6));v,p=V(im,keys(t,[(a,(162,222,1.22)),(c['needle'],(164,232,1.10))]));L_(v,t,a+.02,c['needle']-.05,'SEND HIM','TO HOSPITAL',None,GRN)
    elif t<c['abx']:                                       # let it out
        a,k,e=c['needle'],c['cut'],c['empt'];f=1-ss(t,e+.05,e+.85);im=throat(t,f,lx=6,ly=4,rad=34,ghost=.9);q=ss(t,a-.05,a+.36);b=ss(t,k,k+.3)*(1-ss(t,e-.14,e+.02));q=q*(1-.5*b);needle(im,q,ss(t,e+.02,e+.85))
        if b>0:blade(im,b)
        if a+.33<t<a+.6:x,y=BUL;cv2.circle(im,(int(x)-2,int(y)+4),int(6+90*(t-a-.33)),(255,250,200),2)
        v,p=V(im,keys(t,[(a,(150,262,1.12)),(a+.4,(182,240,1.4)),(k,(182,240,1.4)),(e,(172,246,1.3)),(c['abx'],(152,250,1.14))]),sh2(t,(a+.34,3)))
        L_(v,t,a+.02,k-.04,'A NEEDLE','',None,GRN);L_(v,t,k,e-.04,'OR A SMALL CUT','',None,GRN);L_(v,t,e,c['abx']-.05,'THE POCKET','EMPTIES',None,GRN);hud(v,t,.2+.35*ss(t,e+.3,c['abx']))
    elif t<c['drool']:
        a=c['abx'];q=(t-a)/(c['drool']-a);f=.30*(1-ss(q,.0,.75));im=cut_(t,f,0,'d');rim(im,t,q*1.15,f);v,p=V(im,keys(t,[(a,(168,212,1.7)),(c['drool'],(176,218,1.25))]));L_(v,t,a+.02,c['drool']-.05,'ANTIBIOTICS','CLEAR THE REST',None,GRN);hud(v,t,.55+.4*q)
    elif t<c['both']:
        a,b,r=c['drool'],c['brea'],c['air']
        if t<r:
            im=CLB.copy();dust(im,t);hv=math.sin(t*(4 if t<b else 9));onto(im,t,.24+.05*max(0,hv)*(t>b),dy=(2 if t<b else 4)*hv,worry=1.,brow=(.2,.2),sq=.8,gaze=(0,1.),blink=False);x,y=pt(17,713);y+=(2 if t<b else 4)*hv;l=lp(6,34,ss(t,a,a+.8));ln(im,(x,y),(x+1,y+l),(120,150,170),3);ln(im,(x,y),(x+1,y+l),(226,244,250),1);cv2.circle(im,(int(x)+1,int(y+l)),3,(214,240,250),-1)
            if t>b:
                for j in(-1,1):
                    for i in range(3):u=(t*1.6+i/3)%1;cv2.ellipse(im,(150+j*int(56+34*u),318),(6,int(10+12*u)),0,-70 if j>0 else 110,70 if j>0 else 250,(220,244,250),2)
            v,p=V(im,keys(t,[(a,(156,292,1.5)),(b-.02,(156,300,1.66)),(b,(150,270,1.14)),(r,(150,276,1.24))]));L_(v,t,a+.02,b-.04,'DROOLING?','');L_(v,t,b,r-.05,'STRUGGLING','TO BREATHE?')
            if int(t*6)%2==0:edge(v,(224,30,50))
        else:im=airway(t,1.);v,p=V(im,keys(t,[(r,(150,190,1.9)),(r+.35,(150,250,1.3)),(c['both'],(150,256,1.16))]));L_(v,t,r+.02,c['both']-.05,'AIRWAY','FIRST',None,BLU,340)
    elif t<c['out']:                                       # tell them apart
        A=t<c['side'];a=c['both'] if A else c['side'];w=c['wide'] if A else c['lock'];f=KB.copy();dust(f,t)
        if A:o=lp(.12,1.,ss(t,w,w+.45));onto(f,t,o,dy=math.sin(t*2.4),worry=.3,gaze=(0,1),light=1.,red=1.);th=throat(t,0,1.,lx=9*math.sin(t*3),ly=0,rad=30,red=(1,1))
        else:o=.10+.13*ss(t,w-.3,w)+.03*math.sin(t*16)*(t>w);onto(f,t,o,dy=math.sin(t*2.4)-0,worry=1.,sq=.9,brow=(.1,.1),gaze=(0,-1));th=throat(t,1.,lx=6,ly=3,rad=32,ghost=.55+.25*math.sin(t*5))
        z=1.18+.10*ss(t,a,a+2);v,p=split(f,th,(150,262,z),(150,254,z+.05),(120,240,190) if A else (255,110,110));hud(v,t,o if A else .2)
        pr=c['plain']
        if A:L_(v,t,a+.02,w-.04,'SORE ON','BOTH SIDES',None,GOLD);L_(v,t,w,pr-.05,'OPENS WIDE','',None,GRN);L_(v,t,pr,c['side']-.05,'PROBABLY A PLAIN','SORE THROAT',None,GRN)
        else:L_(v,t,a+.02,w-.04,'ONE SIDE','');L_(v,t,w,c['out']-.05,'AND A','LOCKED JAW')
    else:                                                  # out it comes, and he can eat
        a=c['out'];e=a+1.0
        if t<e:f=1-ss(t,a+.12,a+.85);im=throat(t,f,lx=5,ly=3,rad=34,ghost=.9);needle(im,1.,ss(t,a+.1,a+.85));v,p=V(im,keys(t,[(a,(182,240,1.45)),(e,(154,250,1.16))]));hud(v,t,.2+.5*ss(t,a+.3,e))
        else:
            o=lp(.10,.85,ss(t,e,e+.32))*(1-ss(t,EAT+.02,DUR-.05))+.05*ss(t,EAT,DUR);im=eat(t,lp(500,436,ss(t,e+.05,DUR-.03)),o,.3*ss(t,EAT,DUR),gaze=(0,-2.2*ss(t,e+.2,e+.4)),smile=.4,eye=.98);v,p=V(im,keys(t,[(e,(150,276,1.14)),(DUR,(150,286,1.16))]));hud(v,t,.95)
        L_(v,t,a+.02,DUR-.14,'LET THE','PUS OUT',None,GRN)
    return cuts(v,t,C,['why','nine','start','voice','spoon','shine',C['one']-.12,'behind','slide','door','tabs','travel','send','needle','abx','drool','brea','air','both','side','out',C['out']+1.0])
if __name__=='__main__':main('lockedjaw',frame,DUR,sys.argv)
