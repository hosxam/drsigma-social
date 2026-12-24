"""Her scan is normal, her leg won't move: the wire is whole, the launch fails, Hoover's sign shows the power."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/unsentorder']
from scen import *
C,DUR=cues('unsentorder',dict(leg=('her leg wont',0,-.08),which=('which one is',0,-.06),follow=('follow the',0,-.10),brn=('brain spine',0,-.06),spi=('spine nerve',0,-.06),ner=('nerve muscle',0,-.06),mus=('muscle nothing',0,-.06),cut=('nothing is cut',0,-.08),but=('but a wire',0,-.08),move=('to move a',0,-.08),launch=('has to launch',0,-.04),go=('launch the order',0,.05),her=('and in her',0,-.06),fail=('launch keeps failing',0,0),tri=('she really',0,-.08),noth=('and nothing sets',0,-.06),watch=('now watch',0,-.10),lies=('she lies',0,-.04),hand=('my hand goes',0,-.10),push=('push down i',0,-.06),try2=('i say nothing',0,-.08),no=('nothing then i',0,-.10),then=('then i ask',0,-.08),lift=('lift the other',0,-.02),ag=('against my other',0,-.04),weak=('and the weak',0,-.05),press=('presses down',0,-.02),when=('when one leg',0,-.06),other=('the other pushes',0,-.04),ask=('without being',0,-.04),so=('so shes',0,-.08),no2=('no she isnt',0,0),she=('she isnt doing',0,-.05),called=('its called',0,-.10),fun=('functional neurological',0,-.04),neu=('neurological disorder',0,-.04),dis=('disorder after',0,-.04),after=('after a',0,-.08),sign=('this sign',0,-.08),scan=('not the scan',0,-.06),show=('so show',0,-.10),gen=('gently that',0,-.05),power=('that leg still',0,-.08),tell=('tell her',0,-.08),name=('and that it',0,-.05),phys=('then physiotherapy',0,-.08),talk=('and for some',0,-.02),tt=('talking therapy',0,-.05),told=('the scan told',0,-.08),did=('so did she',0,-.08)),tail=1.0)
c=C;LOOP=round(DUR-.50,3)
def L_(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
K1=lambda t,P:keys(t,[(a,(b,0,1)) for a,b in P])[0]
ip=lambda q:(int(q[0]),int(q[1]))
DP=(230,44)
def dialhud(v,t,p,pad,val,on,hot=False):
    q=p(*pad)
    if on>.95:tube(v,q,(DP[0],DP[1]+30),t,20)
    dial(v,DP[0],DP[1],30,val,t,on,hot)
def frame(t):
    t=float(t)
    if t<c['follow'] or t>=LOOP:
        lb=1.
        if t>=LOOP:u=ss(t,LOOP+.05,DUR);y=lp(0,-.62,u);i=0;st=0. if u>.02 else 1.;z=(150,168,1.12)
        else:
            y=K1(t,[(0,-.62),(.24,.05),(.34,-.02),(.44,0),(99,0)]);st=ss(t,.60,.74);pull=max(0,math.sin((t-c['leg'])*5.2))*(t>c['leg']) if t<c['which'] else 0;i=min(2,int(pull*2.99))
            if t<.45:i=0
            z=keys(t,[(0,(150,168,1.12)),(.24,(150,172,1.16)),(c['leg']-.1,(158,150,1.32)),(c['leg']+.25,(130,372,1.64)),(c['which']-.05,(128,376,1.76)),(c['which']+.35,(150,240,1.10)),(c['follow'],(151,241,1.115))])
        o=SIT_['L'][i];im=room(o,t,y,st);dx,dy=shake(t-.24,5) if t<LOOP else (0,0)
        if c['which']<t<LOOP:
            q=t-c['which']-.45;bx=np.mean(SIT_['box'],0);kx,ky=SIT_['knee']
            for j,(x,yy,r) in enumerate(((bx[0],bx[1]+16,62),(kx-10,ky+62,44))):
                g=.5+.5*math.sin((t*1.1+j*.5)*2*math.pi)
                if q>j*.12:cv2.ellipse(im,(int(x),int(yy)),(int(r+3*g),int((r+3*g)*(1.05 if j==0 else 1.25))),0,0,int(360*ss(q,j*.12,j*.12+.3)),(40,10,30),5);cv2.ellipse(im,(int(x),int(yy)),(int(r+3*g),int((r+3*g)*(1.05 if j==0 else 1.25))),0,0,int(360*ss(q,j*.12,j*.12+.3)),(70,232,160) if j==0 else (255,90,100),2)
        v,p=view(im,z[0]+dx,z[1]+dy,z[2]);
        if t<LOOP:
            LB(v,t,.10,c['leg']-.02,'HER SCAN','IS NORMAL',None,TEAL);L_(v,t,'leg','which',"HER LEG",'WON\'T MOVE',None,RED,40);L_(v,t,'which','follow','WHICH ONE TELLS','THE TRUTH?',None,GOLD,236)
    elif t<c['cut']:
        a=c['follow'];e=c['cut'];u=K1(t,[(a,.0),(c['brn']+.1,.02),(c['spi'],.10),(c['spi']+.45,.34),(c['ner'],.62),(c['ner']+.38,.86),(c['mus']+.10,.985),(e,1.)]);im,(px,py)=ride(t,u,ss(t,c['mus']+.05,c['mus']+.25));zm=K1(t,[(a,1.12),(c['brn'],1.45),(c['spi'],1.30),(c['ner'],1.16),(c['mus']+.1,1.30),(e,1.42)]);v,p=view(im,150+(px-150)*.55,250+(py-250)*.55,zm)
        L_(v,t,'follow','brn','FOLLOW','THE WIRE',None,GOLD);L_(v,t,'brn','spi','BRAIN','',None,GOLD);L_(v,t,'spi','ner','SPINE','',None,GOLD);L_(v,t,'ner','mus','NERVE','',None,GOLD);L_(v,t,'mus','cut','MUSCLE','',None,RED)
    elif t<c['move']:
        a=c['cut'];b=c['but'];im=whole(t,1.,1. if t<b else 0.);
        if t>b:orb(im,*WHO_['p1'][0],3+1.2*math.sin(t*9),t,(232,150,70),.4)
        v,p=view(im,*keys(t,[(a,(150,262,1.10)),(b,(150,258,1.12)),(b+.7,(152,120,1.9)),(c['move'],(152,96,2.3))]));tick(v,206,150,cl((t-a-.25)/.12) if t<b else 0,16);L_(v,t,'cut','but','NOTHING','IS CUT',None,TEAL);L_(v,t,'but','move',"A WIRE",'ISN\'T ENOUGH',None,RED)
    elif t<c['her']:
        a=c['move'];g=c['go'];im,(x,y)=brain(t,'top',1.,ss(t,g,g+.28)*(1-ss(t,g+.5,g+.7)));r=K1(t,[(a,2),(c['launch'],7),(g-.05,13),(g+.05,8),(99,8)])
        if t<g:orb(im,x+math.sin(t*40)*.6,y-8*ss(t,a+.3,g),r,t)
        else:
            runner(im,BRN['top']['w'],(t-g)*1.25,t,GO,8,.22);q=(t-g)*70
            for w in(0,14):
                if 4<q-w<60:cv2.ellipse(im,(int(x),int(y)),(int(q-w),int((q-w)*.6)),0,0,360,(255,226,140),2)
        dx,dy=shake(t-g,3);v,p=view(im,*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(a,(165,190,1.55)),(c['launch'],(158,215,1.25)),(c['her'],(150,250,1.12))])));L_(v,t,'move',c['go']-.05,'TO MOVE A LEG','',None,GOLD);L_(v,t,c['go']-.02,'her','THE BRAIN','LAUNCHES IT',None,GOLD)
    elif t<c['tri'] or c['noth']<=t<c['watch']:
        n=t>=c['noth'];a=c['noth'] if n else c['her'];e=c['watch'] if n else c['tri'];im,(x,y)=brain(t,'side',1.);T0=[a-.05,a+.62] if n else [c['her']+.05,c['fail']+.02]
        for q in T0:fail(im,x,y,t-q,t)
        v,p=view(im,*(keys(t,[(a,(176,196,1.62)),(e,(178,190,1.95))]) if n else keys(t,[(a,(160,240,1.14)),(c['fail'],(166,214,1.38)),(e,(172,200,1.62))])));chipw(v,'HER',14,28,(255,90,100))
        if n:L_(v,t,'noth','watch','NOTHING','SETS OFF',None,RED)
        else:L_(v,t,'her','tri','THE LAUNCH','KEEPS FAILING',None,RED)
    elif t<c['noth']:
        a=c['tri'];k=ss(t,a+.05,a+.3);v,p=view(face(t,1-.42*k,.7+.35*k,0.,(0,-.1*k),.8*math.sin(t*47)*k),*keys(t,[(a,(150,196,1.14)),(c['noth'],(150,190,1.30))]));L_(v,t,'tri','noth','SHE REALLY','TRIES',None,GOLD)
    elif t<c['hand']:
        a=c['watch'];v,p=view(wide(0,t,-1),*keys(t,[(a,(150,262,1.10)),(c['lies'],(124,276,1.18)),(c['hand'],(118,286,1.42))]));L_(v,t,'watch','lies','NOW WATCH','THIS',None,GOLD);L_(v,t,'lies','hand','SHE LIES','ON HER BACK',None,TEAL)
    elif t<c['push']:
        a=c['hand'];i=int(round(2*ss(t,a+.15,a+1.0)));o=CLO[i];v,p=view(close(i,t),*keys(t,[(a,(150,262,1.10)),(c['push'],(138,284,1.30))]));L_(v,t,'hand','push','MY HAND UNDER','THE WEAK HEEL',ip(p(*o['heel'])),GOLD);dialhud(v,t,p,CLO[2]['pad'],0.,ss(t,a+1.05,a+1.25))
    elif t<c['try2']:
        a=c['push'];o=CLO[2];v,p=view(close(2,t),*keys(t,[(a,(138,284,1.30)),(c['try2'],(134,288,1.36))]));dialhud(v,t,p,o['pad'],0.,1.);L_(v,t,'push','try2','PUSH DOWN','',None,GOLD);x,y=p(*o['heel']);y0=int(y-66+5*math.sin(t*12));P=np.array([(x-9,y0),(x+3,y0),(x+3,y0+18),(x+10,y0+18),(x-3,y0+32),(x-16,y0+18),(x-9,y0+18)],np.int32)
        cv2.fillPoly(v,[P+2],(16,8,26));cv2.fillPoly(v,[P],(255,226,110));cv2.polylines(v,[P],True,(40,18,30),1)
    elif t<c['no']:
        a=c['try2'];v,p=view(face(t,.5,1.05,0.,(0,-.1),.8*math.sin(t*47)),*keys(t,[(a,(150,192,1.24)),(c['no'],(150,190,1.32))]));L_(v,t,'try2','no','SHE TRIES','',None,GOLD,366,.02)
    elif t<c['then']:
        a=c['no'];v,p=view(bigdial(t,0.),*keys(t,[(a,(150,244,1.14)),(c['then'],(150,242,1.26))]));L_(v,t,'no','then','NOTHING','',None,RED,392,.02)
    elif t<c['when']:
        a=c['then'];w=c['weak'];pr=c['press'];f=K1(t,[(a,2),(a+.15,2),(a+.7,4),(c['lift']+.05,4),(c['ag']+.3,6),(pr-.25,6.4),(pr+.12,8),(99,8)]);i=int(round(f));o=CLO[i];val=K1(t,[(pr-.18,0.),(pr+.12,.92),(pr+.24,.74),(pr+.36,.82),(99,.80)]);im=close(i,t)
        if t>pr:
            hx_,hy=o['heel'];glow(im,hx_,hy,34,.7,AQ,.45)
        z=keys(t,[(a,(140,280,1.20)),(c['lift']+.2,(142,262,1.12)),(w,(142,262,1.14)),(pr+.1,(138,288,1.36)),(c['when'],(138,289,1.42))]);dx,dy=shake(t-pr-.05,4);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);dialhud(v,t,p,o['pad'],val,1.,t>pr)
        L_(v,t,'then','ag','LIFT THE OTHER','LEG',ip(p(*o['shin'])),TEAL);L_(v,t,'ag','weak','AGAINST','MY HAND',None,TEAL);L_(v,t,'weak','when','THE WEAK HEEL','PRESSES DOWN',ip(p(o['heel'][0]-6,o['heel'][1]+3)),RED)
    elif t<c['so']:
        a=c['when'];b=c['other'];g=max(.001,ss(t,a+.10,a+.40));i=int(round(K1(t,[(a,0),(a+.35,0),(a+1.0,3),(99,3)])));o=GLS[i];im=wide(i,t,g,ss(t,a+.45,a+.75),ss(t,b+.40,b+.6),(t-b+.05)/.60 if t>b-.03 else 0)
        runner(im,o['w3'],(t-a-.15)/.62,t,GO,5,.14)
        for q in(b-.05,b+.72,b+1.35):runner(im,o['w2'],(t-q)/.60,t,AQ,5,.14)
        v,p=view(im,*keys(t,[(a,(130,262,1.12)),(a+.7,(160,262,1.16)),(b-.1,(140,264,1.18)),(b+.5,(176,268,1.36)),(c['so'],(182,270,1.46))]));val=K1(t,[(b+.38,0),(b+.62,.92),(b+.75,.76),(99,.80)]);dialhud(v,t,p,o['pad'],val,1.,t>b+.5);L_(v,t,'when','other','ONE LEG LIFTS','',None,GOLD);L_(v,t,'other','ask','THE OTHER','PUSHES',None,(40,190,204));L_(v,t,'ask','so','WITHOUT','BEING ASKED',None,(40,190,204))
    elif t<c['called']:
        a=c['so'];x_=c['no2'];k=ss(t,x_,x_+.3);v,p=view(face(t,1.,.75-.25*k,.10*k),*keys(t,[(a,(150,186,1.18)),(c['she'],(150,190,1.14)),(c['called'],(150,186,1.26))]))
        if t<c['she']+.0:bx=card(v,t-a-.05,"SO SHE'S",'FAKING?',300);cross(v,t-x_-.02,*bx)
        L_(v,t,'she','called','IT\'S NOT','ON PURPOSE',None,TEAL)
    elif t<c['after']:
        a=c['called'];im=whole(t,1.,1.);orb(im,*WHO_['p1'][0],3.5+1.2*math.sin(t*7),t,(240,170,90),.5);v,p=view(im,*keys(t,[(a,(150,190,1.12)),(c['after'],(150,176,1.22))]))
        for s,k,y,cc in(('FUNCTIONAL','fun',268,GOLD),('NEUROLOGICAL','neu',320,(40,190,204)),('DISORDER','dis',372,RED)):plate(v,t-c[k],s,y,cc)
    elif t<c['sign']:
        a=c['after'];v,p=view(workup(t,t-a-.02),*keys(t,[(a,(150,250,1.12)),(c['sign'],(150,246,1.17))]));L_(v,t,'after','sign','AFTER A PROPER','WORK-UP',None,TEAL,384)
    elif t<c['scan']:
        a=c['sign'];val=K1(t,[(a+.12,0),(a+.40,.95),(a+.55,.76),(a+.66,.84),(99,.80)]);v,p=view(bigdial(t,val,t>a+.35),*keys(t,[(a,(150,236,1.32)),(a+.4,(150,244,1.14)),(c['scan'],(150,242,1.20))]));L_(v,t,'sign','scan','THIS SIGN','POINTS TO IT',None,TEAL,384)
    elif t<c['show']:
        a=c['scan'];v,p=view(lightbox(t,0,.5*math.sin(t*2.4),1.,.45*ss(t,a+.25,a+.75)),*keys(t,[(a,(150,232,1.16)),(c['show'],(150,250,1.10))]));L_(v,t,'scan','show','NOT THE SCAN','ALONE',None,RED,384)
    elif t<c['power']:
        a=c['show'];j=a+.62;val=K1(t,[(j,0),(j+.24,.94),(j+.38,.76),(99,.82)]);k=ss(t,j+.1,j+.4);f=face(t,.80,.7-.35*k,.35*k,(0,-.13));A_,p=view(f,150,lp(196,192,ss(t,a,c['power'])),1.20);im=bigdial(t,val,t>j+.2,0,76);B_,p=view(im,150,240,1.14);s=int(lp(VH,218,ss(t,a+.02,a+.26)));v=A_.copy()
        if s<VH:h=VH-s;v[s:]=B_[150:150+h] if h<=VH-150 else np.concatenate([B_[150:],np.repeat(B_[-1:],h-(VH-150),0)]);v[s-2:s+3]=(18,14,28);v[s-1:s+1]=(255,206,96)
        L_(v,t,'show','power','SHOW HER','GENTLY',None,TEAL,384)
    elif t<c['tell']:
        a=c['power'];i=int(round(K1(t,[(a,4),(a+.12,4),(a+.75,8),(99,8)])));o=CLO[i];im=close(i,t);val=K1(t,[(a+.5,0),(a+.8,.92),(a+.92,.76),(99,.82)]);k=ss(t,a+.45,a+.75)
        if k>0:
            nm=np.array(o['names']+[''])[o['p']];L=np.isin(nm,['trou','sock'])&(Y>o['heel'][1]-62+(X-o['heel'][0])*.0)&(X<o['heel'][0]+16);w=L&(DZ<k*.5*(.8+.2*math.sin(t*8)));im[w]=u8(im[w]*.6+np.array(AQ)*.4);glow(im,*o['heel'],36,.7*k,AQ,.45)
        v,p=view(im,*keys(t,[(a,(142,276,1.14)),(c['tell'],(138,284,1.26))]));dialhud(v,t,p,o['pad'],val,1.,k>.5);L_(v,t,'power','tell','THAT LEG STILL','HAS POWER',ip(p(o['heel'][0]-6,o['heel'][1]+3)),TEAL)
    elif t<c['phys']:
        a=c['tell'];w=t-a;i=(0,1,1,0,1,2,1,1,0)[int(w*4.6)%9];im=room(TEL['L'][i] if isinstance(TEL,dict) else TEL[i],t,0.,1.,TBOX);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(c['name'],(150,214,1.30)),(c['phys'],(148,208,1.40))]));L_(v,t,'tell','name','TELL HER','IT\'S REAL',None,TEAL);L_(v,t,'name','phys','AND IT HAS','A NAME',None,GOLD)
    elif t<c['talk']:
        a=c['phys'];im=interp(BAR,ss(t,a+.12,c['talk']-.05))['im'].copy();dust(im,t,16);v,p=view(im,*keys(t,[(a,(144,262,1.10)),(c['talk'],(140,280,1.24))]));L_(v,t,'phys','talk','PHYSIOTHERAPY','',None,TEAL,400)
    elif t<c['told']:
        a=c['talk'];i=int((t-a)*4.2)%5 in(1,2,4);im=TLK[int(i)]['im'].copy();dust(im,t,16);v,p=view(im,*keys(t,[(a,(150,236,1.10)),(c['told'],(151,228,1.15))]));L_(v,t,'talk','tt','AND FOR SOME','',None,GOLD,384);L_(v,t,'tt','told','TALKING THERAPY','',None,TEAL,384)
    elif t<c['did']:
        a=c['told'];v,p=view(lightbox(t,0,.5*math.sin(t*2.4),1.),*keys(t,[(a,(150,226,1.26)),(c['did'],(150,232,1.12))]));L_(v,t,'told','did','THE SCAN TOLD','THE TRUTH',None,TEAL,384)
    else:
        a=c['did'];i=int(round(2*ss(t,a+.1,a+.6)));im=room(OK_[i],t,0.);hx_,hy=HEADP;q=ss(t,a+.02,a+.2);glow(im,hx_,hy,34,.6*q*(1-ss(t,a+.5,a+.8)),GO,.4);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(LOOP,(148,250,1.18))]))
        if t>a+.05:
            P=np.array([p(hx_,hy),p(150,200),p(146,290),p(132,340),p(126,420)],float);runner(v,P,(t-a-.05)/.55,t,GO,5,.3)
        L_(v,t,'did',LOOP,'SO DID SHE','',None,TEAL,400)
    return cuts(v,t,C,['follow','cut','move','her','tri','noth','watch','hand','try2','no','then','when','so','called','after','sign','scan','show','power','tell','phys','talk','told','did',LOOP])
import trimesh
def _box(yaw,pitch,ppm,cen):
    y,p=np.radians([yaw,pitch]);R=np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]);return lambda X:(lambda q:(q[0]*ppm+W/2,H/2-q[1]*ppm))(R@(np.array(X,float)-np.array(cen)))
_f=_box(-14,9,236,(.16,.33,0));TBOX=[_f((x,y,-1.04)) for x,y in((-.44,1.46),(.44,1.46),(.44,.62),(-.44,.62))]
_n=np.array(OK_[0]['names']+[''])[OK_[0]['p']];_ys,_xs=np.nonzero(_n=='hijab');HEADP=(float(np.median(_xs)),float(_ys.min()+10))
if __name__=='__main__':main('unsentorder',frame,DUR,sys.argv)
