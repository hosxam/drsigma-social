"""Agranulocytosis on carbimazole: the night factory in the bone goes quiet, the streets empty, and it shows in the throat."""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyfactory')
from scen import *
C,DUR=cues('emptyfactory',dict(suck=('and hes sucking',0,-.07),why=('so why',0,-.07),today=('in today',0,-.02),look=('look at',0,-.08),else_=('else he',0,-.05),carb=('carbimazole',0,-.08),over=('for an overactive',0,-.05),tells=('it tells',0,-.08),less=('less hormone',0,-.05),but=('but in',0,-.08),one=('one in a',0,-.04),hit=('these drugs',0,-.08),smth=('something else',0,-.05),neut=('neutrophils',0,-.12),eat=('that eat',0,-.10),fac=('the factory',0,-.10),bone=('in the bone',0,0),quiet=('goes quiet',0,-.05),soon=('and soon',0,-.10),empt=('are empty',0,-.05),mouth=('and your mouth',0,-.10),now=('now there',0,-.14),guards=('no guards',0,-.04),shows=('so the throat',0,-.10),
    para=('take paracetamol',0,0),hide=('that can',0,-.10),warn=('the warning',0,-.05),spr=('while the',0,-.08),stop=('stop the',0,-.16),fbc=('get a full',0,-.09),tod2=('count today',0,.24),gone=('if the neutrophils',0,-.12),hosp=('he needs',0,-.08),abx=('and antibiotics',0,-.05),norest=('and he doesnt',0,-.12),that=('restart that',0,-.05),other=('there are other',0,-.12),day=('so tell',0,-.12),bef=('before he',0,-.05),fever=('fever or',0,-.10),sore=('a sore throat',1,-.05),down=('put down',0,-.10),pick=('pick up',0,-.07)),tail=1.15)
L_=LB;HIT=.34;END=DUR-.34;c=C
def V(im,k,s=(0,0)):return view(im,k[0]+s[0],k[1]+s[1],k[2])
def off(j):return C['quiet']+.02+.17*j
def level(t):
    """how many guards are left"""
    c=C
    if t<c['quiet']:return 1.
    if t<c['norest']:return lp(1.,.52,ss(t,c['quiet'],c['soon']))-.44*ss(t,c['soon']+.15,c['empt']+.35)-.06*ss(t,c['guards'],c['shows'])
    return lp(.02,1.,ss(t,c['that']+.1,c['other']-.1))
def loop_open(t0):
    """first and last picture: the lozenge above the tongue"""
    im=throat(t0,.05*ss(t0,0,.2));return im
def split(top,bot,k1,k2,col=(255,226,150)):
    a,p=view(top,*k1);b,q=view(bot,*k2);v=a.copy();v[:236]=a[122:358];v[244:480]=b[122:358];v[236:244]=INK;v[238:242]=col;return v
def ghostpar(v,t,a):
    r=np.random.default_rng(3)
    for j in range(9):
        q=t-a-.10-j*.07
        if q>0:
            x=32+j*26;yf=326+r.uniform(-12,8);y=min(yf,-20+950*q*q);P=(int(x),int(y));an=20*j;cv2.ellipse(v,P,(14,9),an,0,360,INK,-1);cv2.ellipse(v,P,(12,7),an,0,360,(206,212,226),-1);cv2.ellipse(v,(P[0]-1,P[1]-1),(10,5),an,0,360,(250,250,252),-1);b=math.radians(an+90);ln(v,(P[0]-4*math.cos(b),P[1]-4*math.sin(b)),(P[0]+4*math.cos(b),P[1]+4*math.sin(b)),(150,158,180),1)
def frame(t):
    t=float(t);c=C
    if t<c['suck']:                                        # the lozenge lands, the throat burns
        q=t-HIT;im=throat(t,ss(t,HIT+.02,HIT+.22),lx=0)
        if t<HIT:u=(t+.10)/(HIT+.10);y=lp(60,TNG_Y-14,u*u);x=lp(226,150,min(1,u*1.05));wetsh(im,150,TNG_Y+22,20+34*u,5+9*u);lozenge(im,x,y,int(t*26)%8,lp(.80,.70,u))
        else:
            wetsh(im,152,TNG_Y+5,50,20);lozenge(im,150,TNG_Y-10-16*abs(math.sin(min(q,.36)/.36*math.pi))*(q<.36)-4*abs(math.sin(q*8))*math.exp(-q*4),8,.70,max(0,1-q*9))
            if q<.3:
                for i in range(12):a=-math.pi*(i+.5)/12;r=56+190*q;x_,y_=150+math.cos(a)*r*1.1,TNG_Y+math.sin(a)*r*.7+260*q*q;cv2.circle(im,(int(x_),int(y_)),3,(120,30,40),-1);cv2.circle(im,(int(x_),int(y_)),2,(255,220,214),-1)
        v,p=V(im,keys(t,[(0,(150,306,1.14)),(HIT,(150,308,1.14)),(HIT+.25,(150,312,1.20)),(c['suck'],(150,322,1.34))]),shake(q,8));L_(v,t,-.5,c['suck']-.05,'JUST A','SORE THROAT',None,RED,34)
        if 0<q<.5:edge(v,(236,40,40))
    elif t<c['why']:
        a=c['suck'];b=math.sin((t-a)*5.2);b=1.15*np.sign(b)*min(1,abs(b)*2.4);im=him(t,.0,bulge=b,dy=1.3*math.sin(t*2.6),gaze=(-1.4*b,-1),worry=.35);v,p=V(im,keys(t,[(a,(150,240,1.12)),(c['why'],(150,250,1.30))]));L_(v,t,a+.02,c['why']-.05,"HE'S SUCKING",'A LOZENGE',None,GOLD)
    elif t<c['look']:                                      # the message
        a=c['why'];im=him(t,.05,dy=1.3*math.sin(t*2.6),gaze=(0,-3.2),worry=.7,brow=(.15,.15),dark=.45*ss(t,a+.05,a+.3));k=ss(t,a+.04,a+.34);bz=2.*math.sin(t*80)*(((t-a)%.9)<.42)*(t>a+.34);phone_big(im,150+bz,lp(620,212,k),t,rot=lp(-24,3,k));v,p=V(im,keys(t,[(a,(150,250,1.12)),(c['today'],(150,238,1.16)),(c['look'],(150,226,1.34))]));L_(v,t,a+.10,c['look']-.05,'WHY MUST HE','COME IN TODAY?',None,RED)
    elif t<c['over']:                                      # what else he swallows
        a,e,b=c['look'],c['else_'],c['carb']
        if t<b:k=ss(t,e-.05,e+.40);im=desk(t,lp(2.6,.52,k) if t>e-.08 else None);v,p=V(im,keys(t,[(a,(118,232,1.62)),(e-.05,(120,236,1.56)),(b,(164,300,1.46))]),shake(t-e-.40,3));L_(v,t,a+.02,b-.05,'LOOK WHAT ELSE','HE SWALLOWS',None,GOLD)
        else:
            im=desk(t,None,tin=False);op=ss(t,b+.10,b+.35);carton(im,148,lp(250,236,ss(t,b,b+.2)),op,.98)
            for i in range(5):
                q=t-b-.22-i*.05
                if q>0:x=258+22*q*3+i*3;y=236+(-60-20*i)*q*2.2+330*q*q;y=min(y,318+i*7);stamp(im,PR_['pill'][4+int(q*14+i)%4 if y<318+i*7 else 4],min(x,262+i*6),y,.62)
            v,p=V(im,keys(t,[(b,(150,250,1.12)),(c['over'],(152,250,1.17))]),shake(t-b,4));L_(v,t,b+.02,c['over']-.03,'CARBIMAZOLE','')
    elif t<c['but']:                                       # good: the tap goes down
        a,b,l=c['over'],c['tells'],c['less'];k=ss(t,b+.45,l+.45);im=neck(t,1-.85*k,7.9*k*2 if k<1 else 0,1-.72*k);beads(im,t,22*(1-.8*k));g=lp(1.,.5,k)
        if b<t<b+.55:q=ss(t,b,b+.45);stamp(im,PR_['pill'][4+int(t*16)%4],lp(60,214,q),lp(420,288,q)-70*math.sin(q*math.pi),.9)
        if b+.45<t<b+.7:ring(im,214,288,8+150*(t-b-.45),(255,226,150))
        v,p=V(im,keys(t,[(a,(150,262,1.30)),(b-.1,(166,290,1.14)),(b+.5,(206,336,1.52)),(c['but'],(190,318,1.26))]));hud2(v,t,g);L_(v,t,a+.02,b-.05,'AN OVERACTIVE','THYROID',p(*GP),GOLD);L_(v,t,b+.02,l-.05,'THE TABLET','TURNS IT DOWN',None,GRN);L_(v,t,l,c['but']-.05,'LESS HORMONE','',None,GRN)
    elif t<c['hit']:                                       # one lit figure among a thousand
        a,o=c['but'],c['one'];v,(x,y)=crowd(t,ss(t,a+.12,o+.45));q=t-o-.45
        if q>0:r=16+4*math.sin(t*9);ring(v,x,y,r if q>.2 else lp(90,16,q/.2),(255,206,74))
        L_(v,t,a+.02,c['hit']-.05,'IN ABOUT','1 IN 1,000 PEOPLE',None,GOLD)
    elif t<c['neut']:                                      # down to the hip bone
        a,s=c['hit'],c['smth'];q=ss(t,a-.05,s+.25);im=glass(t,lp(150,400,ss(t,a,s+.2)),q);y0=lp(150,400,ss(t,a,s+.2));u=t-s-.22
        if u>0:
            x,y=path(1.);y-=y0
            for j in range(2):ring(im,x,y,6+120*max(0,u-.12*j),(255,92,80))
        v,p=V(im,keys(t,[(a,(150,230,1.16)),(s,(168,262,1.3)),(c['neut'],(192,300,1.75))]),shake(u,5));L_(v,t,a+.02,s-.04,'THE SAME DRUG','CAN HIT',None,RED,40);L_(v,t,s,c['neut']-.04,'SOMETHING ELSE','',None,RED,40)
    elif t<c['fac']:                                       # who they are
        a,e=c['neut'],c['eat'];im=hero(t,(t-e+.15)/(c['fac']-e+.1) if t>e-.15 else 0);v,p=V(im,keys(t,[(a,(150,250,2.1)),(a+.3,(150,250,1.6)),(e,(150,250,1.5)),(c['fac'],(150,250,1.18))]));hud(v,t,1.);L_(v,t,a+.10,e-.05,'NEUTROPHILS','WHITE CELLS',None,BLU);L_(v,t,e,c['fac']-.05,'THEY EAT','BACTERIA',None,GRN)
    elif t<c['soon']:                                      # the night shift
        a,b,q=c['fac'],c['bone']+.05,c['quiet']
        if t<b:v,p=V(bone(t),keys(t,[(a,(150,240,1.12)),(b,(158,196,3.2))]));L_(v,t,a,b+.0,'THE FACTORY','IN THE MARROW',None,GOLD)
        else:
            on=[1-ss(t,off(j),off(j)+.09) for j in range(4)];bt=[min(t,off(j)+.10) for j in range(4)];ds=[1-.75*ss(t,off(j)+.05,off(j)+.5) for j in range(4)];im=factory(t,on,bt,ds);v,p=V(im,keys(t,[(b,(130,240,1.9)),(q-.1,(146,250,1.34)),(c['soon'],(150,258,1.12))]));L_(v,t,b+.02,q-.04,'THE FACTORY','IN THE MARROW',None,GOLD);L_(v,t,q,c['soon']-.04,'GOES QUIET','')
        hud(v,t,level(t))
    elif t<c['mouth']:
        a,e=c['soon'],c['empt'];k=ss(t,a+.15,e+.45);im=street(t,1-.72*k,1.05*(1-k));v,p=V(im,keys(t,[(a,(150,210,1.55)),(e,(150,232,1.28)),(c['mouth'],(150,248,1.12))]));hud(v,t,level(t));L_(v,t,a+.02,e-.04,'SOON THE STREETS','',None,GOLD);L_(v,t,e,c['mouth']-.05,'ARE EMPTY','')
    elif t<c['now']:
        a=c['mouth'];im=throat(t,.12,ss(t,a-.1,a+1.0),amb=.36);v,p=V(im,keys(t,[(a,(150,250,1.12)),(a+.9,(150,300,1.32)),(c['now'],(150,270,1.40))]));hud(v,t,level(t));L_(v,t,a+.02,c['now']-.05,'A MOUTH IS FULL','OF BACTERIA',None,GRN)
    elif t<c['para']:                                      # the gate with nobody on it
        a,g,s=c['now'],c['guards'],c['shows']
        if t<s+.62:
            im=gate(t,max(.001,1-ss(t,a+.10,g+.12)),ss(t,g+.05,s+.75),1-.45*ss(t,g,g+.4));v,p=V(im,keys(t,[(a,(150,252,1.14)),(s,(150,253,1.16)),(s+.62,(150,250,1.9))]));L_(v,t,a+.02,s-.05,'NOW THERE ARE','NO GUARDS',None,RED,34)
        else:im=throat(t,1.,.8,amb=.34);v,p=V(im,keys(t,[(s+.62,(150,220,1.7)),(c['para'],(150,226,1.2))]))
        L_(v,t,s,c['para']-.05,'SO IT OFTEN SHOWS','IN THE THROAT',None,RED,34)
    elif t<c['hide']:                                      # the tempting answer
        a=c['para'];im=him(t,.08,dy=1.4*math.sin(t*2.4),worry=.8,flush=.8,brow=(.15,.15),gaze=(0,-1.5 if t<a+1. else 0));v,p=V(im,keys(t,[(a,(150,240,1.12)),(c['hide'],(150,252,1.24))]));ghostpar(v,t,a);b=card(v,t-a-.12,'TAKE PARACETAMOL','AND WAIT?',352);cross(v,t-c['hide']+.34,*b)
    elif t<c['stop']:
        a,w,s=c['hide'],c['warn'],c['spr'];cov=ss(t,a+.22,w+.12)
        if t<s:im=beacon(t,cov);v,p=V(im,keys(t,[(a,(150,240,1.14)),(s,(150,236,1.28))]),shake(t-w+.02,4));L_(v,t,a+.02,s-.05,'IT CAN HIDE','THE WARNING')
        else:
            k=(t-s)/(c['stop']-s);v=split(beacon(t,1.),street(t,.30,0,4+34*k,.9*ss(t,s,s+.6)),(150,232,1.12),(150,226,1.24),(255,96,84));L_(v,t,s+.02,c['stop']-.05,'WHILE THE','INFECTION SPREADS',None,RED,208)
    elif t<c['fbc']:                                       # stop
        a=c['stop'];im=desk(t,None,tin=False);k=ss(t,a+.02,a+.20);carton(im,150,240,1-k,.98);v,p=V(im,keys(t,[(a,(150,246,1.12)),(c['fbc'],(150,244,1.17))]),shake(t-a-.20,8))
        if t>a+.18:q=t-a-.18;r=lp(210,112,min(1,q/.10));ring(v,135,216,r,(230,36,50),8);z=int(r*.707);ln(v,(135-z,216-z),(135+z,216+z),INK,12);ln(v,(135-z,216-z),(135+z,216+z),(230,36,50),8)
        L_(v,t,a+.04,c['fbc']-.04,'STOP THE TABLET','')
    elif t<c['gone']:                                      # one tube, today
        a,d=c['fbc'],c['tod2'];im,y=tube(t,(t-a+.05)/.55)
        if t>d:q=ss(t,d,d+.12);tag(im,150,284,'TODAY',rot=lp(-30,-7,q)) if q>.2 else None
        v,p=V(im,keys(t,[(a,(150,250,1.12)),(a+.4,(150,262,1.22)),(c['gone'],(150,274,1.42))]),tuple(np.add(shake(t-a-.26,6),shake(t-d-.08,4))));L_(v,t,a+.02,c['gone']-.05,'FULL BLOOD COUNT','TODAY' if t>d else '',None,GRN,34)
    elif t<c['hosp']:
        a=c['gone'];im=micro(t,ss(t,a+.25,a+.65));v,p=V(im,keys(t,[(a,(150,250,1.5)),(c['hosp'],(150,254,1.14))]));hud(v,t,level(t));L_(v,t,a+.02,c['hosp']-.05,'NEUTROPHILS','GONE?')
    elif t<c['norest']:
        a,b=c['hosp'],c['abx'];im=ward(t,ss(t,b-.1,b+.3));v,p=V(im,keys(t,[(a,(150,262,1.12)),(b,(130,300,1.42)),(b+.5,(110,270,1.56)),(c['norest'],(112,280,1.62))]));L_(v,t,a+.02,b-.04,'HE NEEDS','HOSPITAL',None,BLU);L_(v,t,b,c['norest']-.05,'AND ANTIBIOTICS','',None,BLU)
    elif t<c['other']:                                     # never that drug again; the lights come back
        a,b=c['norest'],c['that']+.06
        if t<b:im=desk(t,None,tin=False);carton(im,150,226,0,.98);v,p=V(im,(150,246,1.12+.06*ss(t,a,b)));cross(v,t-a-.12,24,122,222,170)
        else:
            on=[ss(t,b+.10+.13*j,b+.18+.13*j) for j in(3,2,1,0)];im=factory(t,on,None,[min(1,.25+o) for o in on]);v,p=V(im,keys(t,[(b,(146,262,1.12)),(c['other'],(146,250,1.24))]));hud(v,t,level(t))
        L_(v,t,a+.02,c['other']-.05,'NEVER RESTART','THAT DRUG')
    elif t<c['day']:
        a=c['other'];im=neck(t,.25);v,p=V(im,keys(t,[(a,(150,280,1.6)),(a+.5,(150,268,1.34)),(c['day'],(150,268,1.24))]))
        for i,(s,col) in enumerate((('RADIOIODINE',(255,206,74)),('SURGERY',(110,214,250)))):
            q=ss(t,a+.50+.32*i,a+.66+.32*i)
            if q>0:w=158 if i==0 else 112;x=int(lp(-170,14,q)) if i==0 else int(lp(280,144,q));yy=34+i*50;v[yy+4:yy+44,max(0,x+4):max(0,x+w+4)]=(8,8,20);v[yy:yy+40,max(0,x):max(0,x+w)]=(18,22,56);v[yy:yy+3,max(0,x):max(0,x+w)]=col;txt(v,(x+w//2,yy+22),s,VT(32),col,'mm')
        L_(v,t,a+.02,c['day']-.05,'OTHER WAYS TO','TREAT A THYROID',None,GRN)
    elif t<c['fever']:                                     # day one
        a,b=c['day'],c['bef'];im,d=dayone(t,ss(t,a+.1,a+.9));bx=d['box'];v,p=V(im,keys(t,[(a,(150,232,1.12)),(b,(152,226,1.24)),(c['fever'],(150,236,1.36))]))
        L_(v,t,a+.02,b-.04,'TELL HIM','ON THE FIRST DAY',None,GRN);L_(v,t,b,c['fever']-.05,'BEFORE','HE NEEDS IT',None,GRN)
    elif t<c['down']:
        a,b=c['fever'],c['sore'];im=him(t,.10,dy=1.6*math.sin(t*3),worry=1.,flush=1.4*ss(t,a-.1,a+.4),brow=(.2,.2),gaze=(0,0))
        for i in range(9):   # heat
            u=(t*.7+i/9)%1;x=40+i*27;y=lp(250,40,u);[im.__setitem__((slice(int(y+j),int(y+j)+2),slice(int(x+5*math.sin(j*.35+t*6)),int(x+5*math.sin(j*.35+t*6))+2)),(255,150,90)) for j in range(0,int(34*math.sin(u*math.pi)),2) if 0<=y+j<H-3 and 6<x<W-10]
        if t<b:v,p=V(im,keys(t,[(a,(150,220,1.12)),(b,(150,224,1.30))]))
        else:v=split(im,throat(t,1.,amb=.36),(150,216,1.34),(150,238,1.18+.1*ss(t,b,c['down'])),(255,110,90))
        L_(v,t,a+.02,b-.03,'FEVER?','');L_(v,t,b,c['down']-.05,'SORE THROAT?','')
    elif t<c['pick']:                                      # the lozenge goes back
        a=c['down'];im=desk(t);q=t-a-.06;x0,y0=208,322
        if q>0:
            u=min(1,q/.34);x=lp(250,x0,u);y=lp(-20,y0,u*u);i=int(t*22)%8
            if u>=1:w=q-.34;x=x0-34*(1-math.exp(-w*4));y=y0+14*(1-math.exp(-w*4))-22*abs(math.sin(w*11))*math.exp(-w*7);i=int(5*math.exp(-w*4))
            s=PR_['lozd'][i%8];shd(im,s,x0 if u<1 else x,y0+6 if u<1 else y,5,5);stamp(im,s,x,y,1.05)
        v,p=V(im,keys(t,[(a,(160,268,1.26)),(c['pick'],(168,296,1.52))]),shake(q-.34,4));L_(v,t,a+.02,c['pick']-.05,'PUT DOWN','THE LOZENGE',None,GOLD,34)
    elif t<END:
        a=c['pick'];im=phoneup(t,ss(t,a+.05,a+.62))
        v,p=V(im,keys(t,[(a,(140,262,1.14)),(a+.6,(140,226,1.46)),(END,(140,214,1.62))]))
        if t>a+.62:
            u=((t-a)*1.6)%1;x,y=p(118,184)
            for j in range(3):ring(v,x,y,10+34*((u+j/3)%1),(255,226,130),1)
        L_(v,t,a+.02,DUR+.5,'PICK UP','THE PHONE',None,GRN)
    else:                                                  # and the lozenge is back above the tongue
        u=ss(t,END,DUR-.02);im=throat(t,.0);lozenge(im,lp(150,226,u),lp(TNG_Y-14,60,u),int((1-u)*8)%8,.80);v,p=V(im,(150,306,1.14))
    return cuts(v,t,C,['suck','why','look','carb','over','but','hit','neut','fac',C['bone']+.05,'soon','mouth','now',C['shows']+.62,'para','hide','spr','stop','fbc','gone','hosp','norest',C['that']+.06,'other','day','fever','down','pick',END])
if __name__=='__main__':main('emptyfactory',frame,DUR,sys.argv)
