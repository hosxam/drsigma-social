import sys;sys.path.insert(0,'/home/claude/px/vid/loststreams')
from scen import *
import kit
C,DUR=cues('loststreams',dict(scr=('she scratches',0,-.05),there=('there isnt',0,-.06),why=('so why',0,-.08),go=('go in',0,-.08),makes=('the liver makes',0,-.08),thou=('thousands of',0,-.10),carry=('carry it',0,-.06),but=('but her own',0,-.08),turned=('turned on',0,-.08),one=('one by one',0,-.10),quiet=('quietly for',0,-.08),now=('now the bile',0,-.10),some=('and something',0,-.08),stays=('stays in her',0,-.08),wakes=('wakes the',0,-.08),still=('were still',0,-.08),dry=('so it isnt',0,-.08),cream=('and cream',0,-.08),cant=('cant open',0,-.06),test=('test her',0,-.10),alp=('an enzyme',0,-.08),alp2=('alp is',0,-.06),high=('is high',0,0),scan=('the scan',0,-.08),small=('these streams are',0,-.10),anti=('and theres an',0,-.08),ama=('ama it',0,-.05),isnt=('it isnt the killer',0,-.06),wit=('its the witness',0,-.08),name=('and it gives',0,-.08),pbc=('primary biliary',0,-.08),tab=('a bile acid',0,-.10),slow=('slows it',0,-.05),life=('shell usually',0,-.08),own=('the itch needs',0,-.10),rash=('no rash',0,-.08),just=('just an',0,-.08),ask=('somebody should',0,-.08),liv=('about the liver',0,-.05)),tail=1.0)
c=C;LOFF=DUR-.62;LAMP=c['there']+.14
vw=lambda im,cx,cy,z:view(im,cx,cy,max(1.11,z))
TCL=[c['one']+.10+(c['now']-c['one']-.35)*(i/(NS-2))**.85 for i in range(NS-1)]
KEEP=set(ORD[-14:].tolist())       # some small streams stay open
def fopen(t):
    o=np.ones(NS)
    for j,i in enumerate(ORD):
        if i not in KEEP:o[i]=1-float(ss(t,TCL[j],TCL[j]+.42))
        else:o[i]=1-.35*float(ss(t,c['one'],c['now']))
    o[0]=1-.42*float(ss(t,c['one'],c['now']));return o
def score(t):
    a=1-.67*float(ss(t,c['one']+.05,c['now']-.05));a-=.08*float(ss(t,c['now'],c['some']))
    if t>c['test']:a=.25-.045*float(ss(t,c['test'],c['slow']))      # still sinking until the tablet
    return a
def frame(t):
    t=float(t)
    if t<c['why']:
        lamp=0. if t<LAMP else (1. if t>LAMP+.07 else .5);aw=float(ss(t,LAMP+.10,LAMP+.62));im=arm(t,lamp,1. if t<LAMP+.10 else 0.,aw);v,p=vw(im,*keys(t,[(0,(140,262,1.16)),(c['scr'],(136,264,1.26)),(LAMP,(136,266,1.40)),(LAMP+.5,(130,270,1.24)),(c['why'],(130,276,1.36))]))
        if t>LAMP+.45:
            q=cl((t-LAMP-.45)/(c['why']-LAMP-.45));x,y=p(lp(74,176,q),lp(252,304,q));glass_(v,x,y,34,t);r=30;yy,xx=np.mgrid[0:VH,0:VW];m=np.hypot(xx-x,yy-y)<33;src=cv2.warpAffine(v,np.float32([[1.45,0,x-1.45*x],[0,1.45,y-1.45*y]]),(VW,VH),flags=0);v[m]=src[m];k=m&(np.hypot(xx-x+12,yy-y+13)<7);v[k]=np.minimum(255,v[k].astype(int)+40)
        LB(v,t,.10,LAMP-.02,"SHE'S 52",'SCRATCHING AGAIN' if 0 else 'ITCHY ALL NIGHT',None,VIO);LB(v,t,LAMP+.02,c['why']-.04,'NOT ONE MARK','ON HER SKIN',None,AMB)
        flash(v,t-LAMP) if 0<=t-LAMP<.05 else None
    elif t<c['go']:
        a=c['why'];im=face(t,0,1,float(ss(t,a+.45,a+.85)));v,p=vw(im,*keys(t,[(a,(150,262,1.12)),(a+.4,(148,274,1.14)),(c['go'],(134,324,1.36))]));LB(v,t,a+.02,c['go']-.04,'SO WHY LOOK','AT HER LIVER?',None,AMB,)
    elif t<c['makes']:
        a=c['go'];im=face(t,0,0,1.);x,y=RM['livf']['c'];k=cl((t-a)/(c['makes']-a))**1.7;v,p=vw(im,lp(136,x,k**.5),lp(324,y,k**.5),lp(1.36,6.2,k));LB(v,t,a+.02,c['makes']-.04,'GO IN','CLOSE',None,AMB)
    elif t<c['thou']:
        a=c['makes'];im=liver(t,float(ss(t,a+.15,a+.85)));v,p=vw(im,*keys(t,[(a,(150,250,1.42)),(a+.4,(150,262,1.14)),(c['thou'],(150,262,1.20))]));LB(v,t,a+.02,c['thou']-.03,'THE LIVER','MAKES BILE',None,AMB)
    elif t<c['but']:
        a,b=c['thou'],c['carry'];im,y0=far(t,lp(300,740,ss(t,a-.4,c['but']+.4)),np.ones(NS),0.);v,p=vw(im,*keys(t,[(a,(150,260,1.85)),(a+.8,(150,260,1.13)),(c['but'],(150,260,1.13))]));LB(v,t,a+.02,b-.03,'THOUSANDS OF','TINY STREAMS',None,AMB);LB(v,t,b,c['but']-.04,'CARRY IT','AWAY',None,AMB)
    elif t<c['one']:
        a,b=c['but'],c['turned'];q=float(cl((t-a)/1.25));k=.55*float(ss(t,b+.12,c['one']));im=near(t,k,1-.75*k,.28*k,0.);rubble(im,t,b+.05);tcells(im,t,q)
        dx,dy=shake(t-b-.05,4);v,p=vw(im,*(lambda s:(s[0]+dx,s[1]+dy,s[2]))(keys(t,[(a,(150,250,1.13)),(b,(148,262,1.32)),(c['one'],(148,264,1.52))])));LB(v,t,a+.02,b-.03,'HER OWN','IMMUNE CELLS',None,CYA);LB(v,t,b,c['one']-.04,'TURN ON','THE STREAMS',None,RED)
    elif t<c['now']:
        a,b=c['one'],c['quiet'];o=fopen(t);im,y0=far(t,lp(700,330,(t-a)/(c['now']-a)),o,.75*float(ss(t,a+.3,c['now'])),np.where(o<.35,1-o,0),sp=.9)
        if t>b:   # nights and days go over the hill
            g=.5+.5*math.cos((t-b)*2*math.pi*2.1);im=np.clip(im*(np.array([.62,.68,.98])*(1-g)+np.array([1.04,1.,.94])*g),0,255).astype(np.uint8)
        v,p=vw(im,*keys(t,[(a,(150,260,1.40)),(b,(150,260,1.20)),(c['now'],(150,260,1.14))]))
        if t>b-.1:pages(v,196,92,56,54,((t-b)/.24)%1)
        LB(v,t,a+.02,b-.03,'ONE BY ONE','THEY CLOSE',None,RED);LB(v,t,b,c['now']-.04,'QUIETLY','FOR YEARS',None,VIO)
    elif t<c['some']:
        a=c['now'];k=float(ss(t,a-.1,c['some']-.3));im=near(t,.6+.4*k,.30*(1-k),.35+.65*k,.35+.65*k,sp=.25);tcells(im,t,1,6);v,p=vw(im,*keys(t,[(a,(150,262,1.55)),(c['some'],(150,256,1.14))]));LB(v,t,a+.02,c['some']-.04,'NOW THE BILE','BACKS UP',None,AMB)
    elif t<c['still']:
        a,b,w=c['some'],c['stays'],c['wakes'];cy=lp(724,256,ss(t,w-.95,w+.10));im=skin(t,cy,cl((t-a)/.7),cl((t-w+1.05)/1.05),cl((t-w-.02)/.7));y0=int(cl(round(cy-H/2),0,SKN.shape[0]-H));v,p=vw(im,*keys(t,[(a,(150,754-y0 if t<w-1. else 260,1.75)),(a+.7,(150,260,1.22)),(w,(150,256,1.13)),(c['still'],(150,232,1.26))]) if t>a+.7 else (150,lp(754-y0,260,ss(t,a+.2,a+.7)),lp(1.7,1.22,ss(t,a+.1,a+.7))))
        LB(v,t,a+.02,b-.03,'SOMETHING THAT','SHOULD HAVE LEFT',None,VIO);LB(v,t,b,w-.03,'STAYS IN','HER BLOOD',None,RED);LB(v,t,w,c['still']-.04,'IT WAKES THE','ITCH NERVES',None,AMB)
    elif t<c['dry']:
        a=c['still'];im=suspects(t,t-a);v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['dry'],(150,236,1.25))]));LB(v,t,a+.02,c['dry']-.04,'STILL ARGUING','ABOUT WHAT',None,VIO)
    elif t<c['cream']:
        a=c['dry'];im=arm(t,1.,0,0.,cream=0.);v,p=vw(im,*keys(t,[(a,(140,250,1.13)),(c['cream'],(140,254,1.24))]));B=card(v,t-a-.02,"IT'S",'DRY SKIN',92);cross(v,t-c['dry']-.72,*B);LB(v,t,a+.75,c['cream']-.04,'NO','IT ISN\'T',None,RED)
    elif t<c['test']:
        a,b=c['cream'],c['cant'];q=float(ss(t,a+.10,a+.55));im=arm(t,1.,0,1.,cream=cl((t-a-.12)/.62),raw=True);cream(im,t,float(ss(t,a-.08,a+.14)),cl((t-a-.12)/.62));im=light(im,1.);v,p=vw(im,*keys(t,[(a,(146,250,1.13)),(b-.1,(146,256,1.15)),(b+.2,(146,312,1.18)),(c['test'],(146,314,1.24))]));s=float(ss(t,b-.15,b+.15))
        if s>0:   # below the skin nothing changes
            n_=near(t,1.,0.,1.,1.);w_,_=vw(n_,150,256,1.2);y=int(lp(VH,262,s));v[y:]=w_[110:110+VH-y];v[max(0,y-3):y+1]=(250,214,120) if y<VH else v[max(0,y-3):y+1]
        LB(v,t,a+.02,b-.03,'AND CREAM','',None,PNK);LB(v,t,b,c['test']-.04,"CAN'T OPEN",'A STREAM',None,RED)
    elif t<c['scan']:
        a,b,h=c['test'],c['alp'],c['high'];im=blood(t,float(ss(t,a,a+.6)),float(ss(t,h-.45,h+.25)) if t>b else -1);v,p=vw(im,*keys(t,[(a,(100,240,1.5)),(b,(122,240,1.22)),(b+.4,(146,238,1.13)),(h,(150,232,1.16)),(c['scan'],(164,222,1.30))]))
        LB(v,t,a+.02,b-.03,'TEST','HER BLOOD',None,RED);LB(v,t,b+.02,h-.05,'AN ENZYME FROM','THE BILE DUCTS',None,AMB);LB(v,t,h-.03,c['scan']-.04,'ALP IS HIGH','',None,RED)
    elif t<c['anti']:
        a,b=c['scan'],c['small']
        if t<b:v,p=vw(scan(t,cl((t-a+.05)/.25)),*keys(t,[(a,(150,250,1.12)),(b,(150,256,1.26))]));LB(v,t,a+.02,b-.04,'THE SCAN','LOOKS CLEAN',None,GRN)
        else:
            z=cl((t-b)/.35);v,p=vw(tiny(t,cl((t-b-.15)/1.0)),150,250,lp(2.6,1.16,1-(1-z)**3)+.10*(t-b));LB(v,t,b+.02,c['anti']-.04,'THESE STREAMS','ARE TOO SMALL',None,AMB)
    elif t<c['tab']:
        a,m,i,w,n,pb=[c[k] for k in('anti','ama','isnt','wit','name','pbc')];im=near(t,.6,.45,.4,.25,sp=.35)
        if t<i:
            tcells(im,t,1,9,away=(214,188,1.05));antibody(im,t,lp(330,214,ss(t,a,a+.55)),lp(120,188,ss(t,a,a+.55)),1.05);v,p=vw(im,*keys(t,[(a,(150,250,1.12)),(m,(196,200,1.55)),(i,(190,204,1.6))]));LB(v,t,a+.02,m-.03,'THERE IS','AN ANTIBODY',None,(240,130,60));LB(v,t,m,i-.03,'IT IS CALLED','AMA',None,(240,130,60))
        elif t<w:
            tcells(im,t,1,11,away=(208,136,.72));antibody(im,t,208,136,.72);v,p=vw(im,*keys(t,[(i,(158,236,1.18)),(w,(150,244,1.28))]));LB(v,t,i+.02,w-.03,"IT ISN'T",'THE KILLER',None,RED)
            for u,o in((.49,-.52),(.55,.50),(.60,-.50)):
                x,y=p(*npix(u,0,-o));rr=26+int(3*math.sin(t*9));cv2.circle(v,(int(x),int(y)),rr,(255,70,70),2)
        else:
            tcells(im,t,1,11,away=(186,224,1.12));S=float(ss(t,w+.02,w+.24));fl=t>n+.55;antibody(im,t,186,234,1.12,S if t<n+.45 else abs(cl((t-n-.45)/.1)*2-1),'WITNESS' if not fl else 'PBC');v,p=vw(im,*keys(t,[(w,(180,206,1.2)),(n,(180,200,1.42)),(pb,(180,196,1.36)),(c['tab'],(180,200,1.30))]))
            LB(v,t,w+.02,n-.03,"IT'S",'THE WITNESS',None,(240,130,60));LB(v,t,n,pb-.03,'IT GIVES YOU','THE NAME',None,(240,130,60));LB(v,t,pb,c['tab']-.04,'PRIMARY BILIARY','CHOLANGITIS',None,RED)
    elif t<c['life']:
        a,s=c['tab'],c['slow'];o=fopen(c['now']);o=o*(1-.2*(1-0))
        g=float(ss(t,s-.25,s+.3));im,y0=far(t,470,np.where(o>.05,o+.18*0,0),.70,np.where(o<.35,.55,0),glow=.12*g,sp=.6+.5*g);tx,ty=TE.pix(FAR.o,(FAR.o['S'][0][0][66][0],0,FAR.o['S'][0][0][66][1]));tx=float(tx)-10;ty=float(ty)-y0
        q=cl((t-a-.05)/(s-a-.25))
        if q<1:
            A=PRP['tab'][int(t*9)%8];y=lp(20,ty,q**1.25);z=lp(1.7,.55,q);shadow(im,A['m'],tx+20*(1-q),ty,z*.8,0,4,.55);put(im,A['im'],A['m'],tx,y,z)
        else:
            q=(t-s+.25)
            for j in range(3):
                r=int(120*(q-j*.12))
                if 0<r<200:cv2.ellipse(im,(int(tx),int(ty)),(r,int(r*.75)),0,0,360,(200,255,214) if j%2==0 else (255,240,170),2)
        v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(s,(tx,ty,1.42)),(c['life'],(150,260,1.2))]));LB(v,t,a+.02,s-.03,'A BILE ACID','TABLET',None,GRN);LB(v,t,s,c['life']-.04,'SLOWS IT','DOWN',None,GRN)
    elif t<c['own']:
        a=c['life'];im=days(t,cl((t-a)/(c['own']-a)));v,p=vw(im,*keys(t,[(a,(150,250,1.24)),(c['own'],(150,250,1.12))]));LB(v,t,a+.02,c['own']-.04,'USUALLY NEEDED','FOR LIFE',None,GRN)
    elif t<c['rash']:
        a=c['own'];im=bottles(t,t-a);v,p=vw(im,*keys(t,[(a,(150,240,1.13)),(c['rash'],(150,250,1.19))]));LB(v,t,a+.02,c['rash']-.04,'THE ITCH NEEDS','ITS OWN MEDICINE',None,VIO)
    elif t<c['just']:
        a=c['rash'];im=arm(t,1.,0,1.);v,p=vw(im,*keys(t,[(a,(118,262,1.5)),(c['just'],(140,284,1.4))]));LB(v,t,a+.02,c['just']-.04,'NO RASH','',None,AMB)
    elif t<c['ask']:
        a=c['just'];R=ROOM['l'];s=int(round(1+math.sin((t-a)*2*math.pi*2.1)));im=(ROOM['lb'] if blinkq(t,2.6,1.2) else R[s]).copy();v,p=vw(im,*keys(t,[(a,(150,262,1.13)),(c['ask'],(104,252,1.42))]));LB(v,t,a+.02,c['ask']-.04,'JUST','AN ITCH',None,VIO)
    elif t<LOFF:
        a=c['ask'];im=face(t,0,1,float(ss(t,a+.25,a+.7)));v,p=vw(im,*keys(t,[(a,(146,262,1.14)),(a+.7,(138,304,1.24)),(LOFF,(130,322,1.38))]));LB(v,t,a+.02,c['liv']-.03,'SOMEBODY','SHOULD ASK',None,AMB);LB(v,t,c['liv'],LOFF-.02,'ABOUT','THE LIVER',None,AMB)
    else:
        k=float(ss(t,LOFF,DUR));im=arm(t,0.,1. if t>LOFF+.22 else 0.,1-float(ss(t,LOFF+.02,LOFF+.24)),ph=-DUR);v,p=vw(im,*keys(t,[(LOFF,(138,264,1.26)),(DUR,(140,262,1.16))]))
    s1=c['one']
    if s1-.15<t<c['some']-.02:hud(v,t,score(t),float(ss(t,s1-.1,s1+.15)))
    elif c['isnt']<t<c['pbc'] and 0:pass
    elif c['tab']<t<c['life']:hud(v,t,score(t),1.,1. if t>c['slow'] and int((t-c['slow'])*6)%2==0 or t>c['slow']+.6 else 0.)
    return cuts(v,t,C,['why','makes','thou','but','one','now','some','still','dry','cream','test','scan','small','anti','isnt','wit','tab','life','own','rash','just','ask'])
if __name__=='__main__':main('loststreams',frame,DUR,sys.argv)
