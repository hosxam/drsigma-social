"""Same weak vaccine virus, two children: a practice fight with guards on duty, and one with the posts empty."""
import sys;sys.path.insert(0,'/home/claude/px/vid/sparring');sys.path.insert(0,'/home/claude/px')
from scen import *
import kit
C,DUR=cues('sparring',dict(year=('last year',0,-.10),fine=('she was fine',0,-.06),why=('so why',0,-.08),back=('his back',0,-.10),pieces=('some vaccines',0,-.08),grow=('they cant',0,-.06),this=('but this one',0,-.08),alive=('is alive',0,-.05),weak=('just weakened',0,-.08),sis=('in his sister',0,-.08),few=('it made',0,-.06),guards=('her guards',0,-.08),clear=('cleared it',0,-.06),rem=('and remembered',0,-.06),fight=('it was a practice',0,-.08),
 now=('now go',0,-.08),chemo=('hes on',0,-.08),posts=('and the guard',0,-.08),same=('the same weak',0,-.08),copy=('it makes',0,-.05),more=('then another',0,-.05),nob=('and nobody',0,-.05),him=('in him the',0,-.08),real=('the real thing',0,-.05),so=('so live',0,-.08),wait=('wait while',0,-.04),down=('while the',0,-.06),
 ch2=('chemotherapy high',0,-.08),ster=('high dose',0,-.08),weeks=('for weeks',0,-.05),hiv=('hiv when',0,-.08),low=('when the immune',0,-.06),check=('check the',0,-.08),notl=('not the label',0,-.06),dont=('but dont',0,-.06),still=('he can still',0,-.08),know=('and if you',0,-.06),first=('give the live',0,-.08),least=('at least',0,-.06),end=('its the same',0,-.08),needs=('it just needs',0,-.06)),tail=1.05)
c=C;LOOP=DUR-.50
CK=lambda t,ks,sh=(0,0):(lambda q:Cam(q[0]+sh[0]*.01,q[1]+sh[1]*.01,*q[2:]))(keys(t,ks))
# ------------------------------------------------ her fight
SV=[np.array(p) for p in((.02,-.05,2.0),(-.36,.24,2.25),(.38,.30,2.15),(.16,-.50,1.85))]
SB=[-9,c['few']+.30,c['few']+.58,c['few']+.84]
WK=[c['guards']+.14+.11*i for i in range(16)]          # lamp i lights, sleeper i wakes
GO=[(1,0),(0,1),(3,2),(2,3)]                             # niche -> virus
GT=[c['clear']-.30+.07*i for i in range(4)];EAT=[g+.34 for g in GT]
def nv_s(t):return sum(b<=t for b in SB)-sum(e+.12<=t for e in EAT)
def bornfrom(p,u):f=np.array([p[0]*1.5,-1.12,p[2]+.1]);return f+(p-f)*ss(u,0,1)
def sister(t):
    a=c['few'];on=[.10+.95*ss(t,w,w+.10)-.35*math.exp(-max(0,t-w-.1)*6)*(math.sin((t-w)*60)>.3)*(t>w+.1) for w in WK];IT=reds(t,26,cam_s(t).o[2])
    for i in range(16):
        g=[k for k,(n,_) in enumerate(GO) if n==i];p=npos(i);j=.05*math.exp(-max(0,t-WK[i])*7)*math.sin((t-WK[i])*40) if t>WK[i] else 0
        if g and t>GT[g[0]]:
            k=g[0];u=ss(t,GT[k],EAT[k]);b=1-ss(t,c['rem']-.1,c['rem']+.1);q=p+(SV[GO[k][1]]+np.array([0,.06,-.05])-p)*u*b;IT.append((q,2 if u>.7 and b>.5 else 1,.25,i,1.));continue
        IT.append((p+np.array([0,j,0]),1 if t>WK[i] else 0,.24,i*3,1.))
        if IT[-1][0][2]<cam_s(t).o[2]+.3:IT.append((p+np.array([0,0,ZP]),1 if t>WK[i] else 0,.24,i*3,1.))
    for i,p in enumerate(SV):
        if t<SB[i]:
            continue
        u=cl((t-SB[i])/.30) if i else 1.;e=[EAT[k] for k in range(4) if GO[k][1]==i][0];r=.17*(1-ss(t,e,e+.14))
        if r>.02:
            q=bornfrom(p,u)+np.array([.03*math.sin(t*2+i),.03*math.cos(t*1.7+i),0]);IT.append((q,'v',r*(.35+.65*u),i*2,1.))
            if i and t<SB[i]+.45:IT.append((np.array([p[0]*1.5,-1.20,p[2]+.1]),'glow',.34,0,.85*(1-ss(t,SB[i]+.2,SB[i]+.45))))
    return on,IT
def cam_s(t):return CK(t,[(c['few']-.1,(0,.25,-1.6,0,-2,1.)),(c['few']+.35,(0,0,-.1,0,0,1.06)),(c['guards']-.1,(0,.02,.12,0,-2,1.10)),(c['guards']+.40,(-.12,.05,.0,20,2,1.12)),(c['clear']-.32,(.10,.05,.05,-16,2,1.10)),(c['clear']+.05,(0,0,.20,0,0,1.18)),(c['rem']-.05,(0,0,.30,0,0,1.2)),(c['rem']+.42,(-.50,.02,1.30,60,1,1.12)),(c['fight'],(-.42,.02,1.42,64,1,1.30)),(c['now'],(0,.1,.3,0,-14,1.2))])
def portrait(im,cam,t,t0):
    u=(t-t0)/.24
    if u<=0:return
    y=.10+(1.2*(1-u)**2 if u<1 else .05*math.exp(-(u-1)*2.2)*abs(math.sin((u-1)*9)));z,wd,hh,x=1.95,.27,.70/2,.93;s=.05*math.exp(-max(0,u-1)*1.5)*math.sin(u*9)
    quad(im,cam,PORT,[(x,y+hh+s,z+wd),(x,y+hh-s,z-wd),(x,y-hh-s,z-wd),(x,y-hh+s,z+wd)])
def ring(t,a,pal=HER_,palb=HERB,on=None,solo=0.,pit=-14):
    """the ropes come up out of the floor; guard and virus spar"""
    cam=CK(t,[(a,(0,.05,.10,0,-12,1.12)),(a+.9,(0,.12,.32,0,pit-1,1.24)),(a+2.,(0,.12,.40,0,pit-1,1.30))]);on=on or [1.]*16;im=hall(cam,on,pal,palb,.32);lampdraw(im,cam,on,pal);q=ss(t,a+.04,a+.26);p=(t-a)*2.6;j=max(0,math.sin(p*math.pi))**3;alt=int(p)%2
    IT=reds(t,12,cam.o[2])+[(npos(i),1,.24,i*3,on[i]) for i in range(2,12)];back=[z for z in IT if z[0][2]>2.6];putall(im,cam,t,back);ropes(im,cam,1.35,2.55,'b',q)
    gx=-.27+.15*j*(alt==0);vx=.29-.10*j*(alt==1)+.10*max(0,math.sin((p-.35)*math.pi))**2*(alt==0);h=.05*abs(math.sin(t*9))
    putall(im,cam,t,[z for z in IT if z[0][2]<=2.6]+[(np.array([gx,-.56+h-1.2*(1-ss(t,a-.05,a+.25))*0,1.92]),2 if j>.4 and alt==0 else 1,.27,0,1.),(np.array([vx,-.62+.05*abs(math.sin(t*9+1)),1.84]),'v',.17,0,1.)])
    if j>.8:x,y,s,d=cam((.05,-.52,1.8));[cv2.line(im,(int(x+math.cos(k)*7),int(y+math.sin(k)*7)),(int(x+math.cos(k)*15),int(y+math.sin(k)*15)),(255,244,190),2) for k in np.arange(6)*1.047+.3]
    ropes(im,cam,1.35,2.55,'f',q);return im
# ------------------------------------------------ his fight: nobody comes
def _hp():
    P=[np.array([0,-.05,1.9]),np.array([-.34,.22,2.1]),np.array([.36,.02,1.8])];r=np.random.default_rng(12)
    while len(P)<64:
        a=r.uniform(0,6.283);w=min(1,len(P)/14);q=np.array([math.cos(a)*r.uniform(.2,.5+.36*w),math.sin(a)*r.uniform(.2,.55+.60*w),r.uniform(1.5-.55*w,2.4+1.4*w)])
        if min(np.linalg.norm((q-p)*np.array([1,1,.6])) for p in P)>.30-.0022*len(P):P.append(q)
    return P
HP=_hp()
HB_=[-9,c['copy']+.36,c['more']+.16]+[0]*61;_n=3
for tt,m in((c['nob']+.62,6),(c['him']+.10,12),(c['him']+.70,24),(c['him']+1.25,48),(c['real']+.10,64)):
    for i in range(_n,m):HB_[i]=tt+.16*((i*37)%11)/11.
    _n=m
def nv_h(t):return sum(b<=t for b in HB_)
def cam_h(t,sh=(0,0)):
    return CK(t,[(c['posts'],(-.15,.05,-.2,30,1,1.10)),(c['posts']+.75,(-.10,.05,.25,34,1,1.16)),(c['same']-.12,(.12,.05,.5,-32,1,1.16)),(c['same']+.42,(0,.05,.0,0,0,1.10)),(c['copy'],(0,0,.15,0,-1,1.22)),(c['nob']-.02,(0,0,.20,0,-2,1.22)),(c['nob']+.42,(-.18,.02,.10,24,1,1.12)),(c['him']-.10,(.18,.02,.10,-24,1,1.12)),(c['him']+.35,(0,0,.10,0,0,1.12)),(c['real'],(0,0,.12,0,0,1.10)),(c['so'],(0,0,.30,0,0,1.16))],sh)
def his(t):
    cam=cam_h(t,shake(t-c['real'],6));red=.85*ss(t,c['him'],c['real']+.2)
    fl=.10 if int(t*13)%17==0 else 0.;on=[fl if i in(2,5) else 0. for i in range(16)];im=hall(cam,on,HIS_,HISB,.86,red);lampdraw(im,cam,on,0);IT=reds(t,14,cam.o[2],.35,True)
    if t>c['same']-.3:
        w=1-ss(t,c['same']-.1,c['copy']-.25)
        for i in range(64):
            if t<HB_[i]:break_=1;continue
            u=cl((t-HB_[i])/.28) if i else 1.;p=HP[i];s=HP[i//2] if i>2 else HP[0];q=s+(p-s)*ss(u,0,1) if i else p+np.array([.25*math.sin(t*3)*w,.10*abs(math.sin(t*5))*w,5.2*w]);q=q+np.array([.03*math.sin(t*1.9+i),.03*math.cos(t*1.6+i*2),0]);IT.append((q,'v',.17*(.4+.6*u),i,1.))
            if i and u<1:IT.append((s-np.array([0,.0,.02]),'glow',.32,0,.7*(1-u)))
    putall(im,cam,t,IT,True);return im,cam
def frame(t):
    t=float(t);LBL=lambda k,e,*a,**kw:LB(v,t,(c[k] if isinstance(k,str) else k)+.03,(c[e] if isinstance(e,str) else e)-.04,*a,**kw)
    if t>=LOOP:
        q=ss(t,LOOP,DUR);im=fridge(t-DUR,0.,None,lp(.35,1,q));v,_=view(im,150,lp(236,262,q),lp(1.22,1.12,q));return cuts(v,t,C,[LOOP])
    if t<.72:                                   # HOOK the vial is put back and the door slams
        d=ss(t,.10,.34)**1.6;im=fridge(t,d,None if t<.05 else 0,1. if t<.05 else 1-ss(t,.05,.20),t<.05);sx,sy=shake(t-.34,6);v,_=view(im,150+sx,262+sy,lp(1.12,1.2,ss(t,.34,.72)));LB(v,t,-.6,.68,'HIS VACCINE','GOES BACK. WHY?',None,RED,40)
    elif t<c['why']:                            # his sister, a year ago
        im=sisb(t);x,y=PPL['splas'];v,p=view(im,*keys(t,[(.72,(x-30,y-6,1.75)),(1.25,(x-34,y-20,1.62)),(c['fine'],(150,232,1.18)),(c['why'],(150,200,1.42))]));LB(v,t,.76,c['fine']-.04,'HIS SISTER HAD IT','LAST YEAR',p(x,y) if t<1.35 else None,GOLD);LBL('fine','why','SHE WAS FINE','',None,GRN);tick(v,214,44,cl((t-c['fine']-.22)/.2),1.2) if t<c['why']-.1 else 0
    elif t<c['back']:                           # nurse walks off with it
        a=c['why'];im,q=wide(t,1. if t>a+.12 else 0.,.42*ss(t,a+.22,c['back']+.35));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['back'],(146,254,1.20))]));LB(v,t,a+.03,c['back']+.9,'SO WHY DOES HIS','GO IN THE FRIDGE?',None,RED)
    elif t<c['pieces']:
        a=c['back'];b=a+.30;s=c['pieces']-.34;d=ss(t,b+.12,s)**1.5;im=fridge(t,d,None if t<b else 0,ss(t,a-.2,a+.24) if t<b else 1-ss(t,b,b+.2),t<b);sx,sy=shake(t-s,6);v,_=view(im,150+sx,262+sy,lp(1.12,1.3,ss(t,a,c['pieces'])));LB(v,t,c['why']+.03,c['pieces']-.04,'SO WHY DOES HIS','GO IN THE FRIDGE?',None,RED,40)
    elif t<c['weak']:                           # two vials: scraps, and something that moves
        a=c['pieces'];b=c['this'];ox=lp(0,300,ss(t,b,b+.62));im=giants(t,ox);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['grow'],(146,330,1.62)),(b,(150,326,1.70)),(b+.6,(150,268,1.14)),(c['alive'],(150,290,1.30)),(c['weak'],(150,300,1.95))]))
        LBL('pieces','grow','SOME VACCINES ARE','ONLY GERM PIECES',None,(120,150,170),y=40);LBL('grow','this',"THEY CAN'T GROW",'',None,(120,150,170),y=40);LBL('this','alive','BUT THIS ONE,','AGAINST MEASLES',None,LIL,y=40);LBL('alive','weak','IS ALIVE','',None,RED,y=40)
    elif t<c['sis']:
        a=c['weak'];im=bigvirus(t,ss(t,a+.05,a+.65));v,p=view(im,*keys(t,[(a,(150,214,1.62)),(c['sis'],(150,232,1.20))]));LBL('weak','sis','JUST WEAKENED','',None,LIL)
    elif t<c['few']:                            # into her arm
        a=c['sis'];x,y=PPL['splas'];im=sisb(t);v,p=view(im,*keys(t,[(a,(168,240,1.25)),(c['few'],(x,y,4.6))]));LBL('sis','few','IN HIS SISTER','',None,GOLD)
    elif t<c['fight']:
        cam=cam_s(t);on,IT=sister(t);v=hall(cam,on,HER_,HERB,.52);portrait(v,cam,t,c['rem']+.28);lampdraw(v,cam,on,0);putall(v,cam,t,IT)
        if t<c['rem']+.1:hud(v,t,c['few']-.02,nv_s(t),sum(w<=t for w in WK[:6]),max([0]+[1-(t-b)/.2 for b in SB[1:] if 0<=t-b<.2]),True)
        LBL('few','guards','IT MADE','A FEW COPIES',None,LIL);LBL('guards','clear','HER GUARDS','WOKE UP',None,GOLD);LBL('clear','rem','CLEARED IT','',None,GRN);LBL('rem','fight','AND REMEMBERED','ITS FACE',None,GOLD)
    elif t<c['now']:
        v=ring(t,c['fight']);LBL('fight','now','A PRACTICE FIGHT','',None,RED,y=40)
    elif t<c['chemo']:                          # into him
        a=c['now'];im=boyb(t);v,p=view(im,*keys(t,[(a,(150,214,1.18)),(a+.45,(150,222,1.34)),(c['chemo'],(150,330,3.6))]));LBL('now','chemo','NOW GO INTO HIM','',None,(80,120,190))
    elif t<c['posts']:
        a=c['chemo'];im=driproom(t);v,p=view(im,*keys(t,[(a,(110,120,1.62)),(c['posts'],(150,262,1.16))]));LBL('chemo','posts',"HE'S ON",'CHEMOTHERAPY',None,AMB)
    elif t<c['so']:
        v,cam=his(t);n=nv_h(t) if t>c['same']+.3 else 0;hud(v,t,c['posts']+.05,n,0,max([0]+[1-(t-b)/.2 for b in HB_[1:] if 0<=t-b<.2]))
        LBL('posts','same','THE GUARD POSTS','ARE EMPTY',None,(80,120,190));LBL('same','copy','THE SAME','WEAK VIRUS',None,LIL);LBL('copy','more','IT MAKES A COPY','',None,LIL);LBL('more','nob','THEN ANOTHER','',None,LIL);LBL('nob','him','AND NOBODY','COMES',None,RED);LBL('him','so','IT CAN TURN INTO','THE REAL THING',None,RED)
        if t>c['real'] and int(t*7)%2:edge(v,(214,34,56))
    elif t<c['down']:                           # the tempting mistake
        a=c['so'];im=giants(t,300);v,p=view(im,*keys(t,[(a,(150,262,1.3)),(c['down'],(150,268,1.16))]));v=(v*.80).astype(np.uint8);bx=card(v,t-a-.02,'SAFE FOR','EVERYONE',170);cross(v,t-c['wait']+.12,*bx) if t>c['wait']-.12 else 0;LBL('so','down','LIVE VACCINES','WAIT',None,RED)
    elif t<c['ch2']:
        a=c['down'];cam=CK(t,[(a,(0,.05,1.4,-28,0,1.12)),(c['ch2'],(0,.05,.1,24,0,1.12))]);on=[0.]*16;v=hall(cam,on,HIS_,HISB,.86);lampdraw(v,cam,on,0);putall(v,cam,t,reds(t,14,cam.o[2],.35,True),True);gauge(v,t,a,lp(.86,.07,ss(t,a+.1,a+.95)),'DEFENCES');LBL('down','ch2','WHILE DEFENCES','ARE BADLY DOWN',None,RED)
    elif t<c['ster']:
        a=c['ch2'];im=driproom(t);v,p=view(im,*keys(t,[(a,(60,100,1.9)),(c['ster'],(66,120,1.62))]));LBL('ch2','ster','CHEMOTHERAPY','',None,AMB)
    elif t<c['hiv']:
        a=c['ster'];im=tabs(t,cl((t-a)/(c['hiv']-a-.1)));v,p=view(im,*keys(t,[(a,(150,250,1.34)),(c['weeks'],(150,236,1.16)),(c['hiv'],(150,226,1.13))]));LBL('ster','weeks','HIGH DOSE','STEROIDS',None,(180,90,130));LBL('weeks','hiv','FOR WEEKS','',None,(180,90,130))
    elif t<c['low']:
        im=tube(t);v,p=view(im,*keys(t,[(c['hiv'],(150,250,1.3)),(c['low'],(150,276,1.5))]))
    elif t<c['dont']:
        a=c['low'];b=c['notl'];n=lp(9.,1.,ss(t,a+.15,a+1.15))
        if t<b:
            im=cells_(t,n);scope(im,150,214,lp(134,118,ss(t,c['check'],c['check']+.3)));v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['check'],(150,226,1.12)),(b,(150,222,1.28))]));gauge(v,t,a,lp(.86,.09,ss(t,a+.15,a+1.15)));LBL('low','check','IMMUNE CELLS','VERY LOW',None,RED);LBL('check','notl','CHECK THE CELLS','',None,GRN)
        else:im=tube(t,0.);v,p=view(im,*keys(t,[(b,(150,276,1.36)),(c['dont'],(150,282,1.46))]));q=p(89,229);w=p(211,339);cross(v,t-b-.12,q[0]+4,q[1]+4,w[0]-q[0]-8,w[1]-q[1]-8);LBL('notl','dont','NOT THE LABEL','',None,RED)
    elif t<c['still']:                          # live waits, killed goes
        a=c['dont'];ox=lp(300,0,ss(t,a+.12,a+.72));im=giants(t,ox);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['still'],(150,262,1.12))]))
        for x0,s,cc in((0,'KILLED',GRN),(300,'LIVE',RED)):
            x=p(150+x0-ox,0)[0]
            if -30<x<300:w=88 if x0==0 else 62;q=v.copy() if 0 else v;xx=int(x-w//2);(tag(v,xx,262,s,cc) if 2<xx<VW-w-6 else 0)
        LBL('dont','still',"BUT DON'T CANCEL",'EVERYTHING',None,GRN)
    elif t<c['know']:                           # the killed one goes to him
        a=c['still'];im=boyb(t,'ok',True)
        if t<a+.62:h=HND['killb'];q=ss(t,a+.18,a+.62);rotp(im,h,lp(232,420,q),lp(262,240,q),8*q,.9,h['v'],(6,8,.6))
        x,y=PPL['splas'];v,p=view(im,*keys(t,[(a,(176,262,1.36)),(a+.7,(150,240,1.24)),(c['know'],(150,226,1.36))]));LBL('still','know','HE CAN STILL HAVE','THE KILLED ONES',None,GRN);tick(v,214,54,cl((t-a-.55)/.2),1.3)
    elif t<c['end']:                            # plan backwards from the treatment
        a=c['know'];v=np.zeros((VH,VW,3),np.uint8);nw=4*cl((t-c['least']-.08)/.82);calendar(v,t,nw,cl((t-c['first']-.02)/.32),cl((t-a-.42)/.34));u=v;z=keys(t,[(a,(150,340,1.5)),(a+.8,(135,250,1.0)),(c['first'],(135,244,1.03)),(c['first']+.5,(110,200,1.25)),(c['least'],(135,240,1.02)),(c['end'],(135,240,1.06))]);w_,h_=VW/z[2],VH/z[2];cx,cy=cl(z[0],w_/2,VW-w_/2),cl(z[1],h_/2,VH-h_/2);v=cv2.warpAffine(u,np.float32([[1/z[2],0,cx-w_/2],[0,1/z[2],cy-h_/2]]),(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP) if z[2]>1.004 else u
        LBL('know','first','CHEMOTHERAPY','IS COMING?',None,AMB);LBL('first','least','GIVE THE LIVE','ONES FIRST',None,GRN);LBL('least','end','AT LEAST 4 WEEKS','BEFORE',None,GRN)
    elif t<c['needs']:                          # the fridge opens again
        a=c['end'];g=a+.42;d=1-ss(t,a+.02,a+.34);im=fridge(t,d,None if t>g else 0,ss(t,a+.18,g) if t<g else 1-.9*ss(t,g+.06,c['needs']+.05),t>=g);v,_=view(im,150,262,lp(1.2,1.12,ss(t,a,a+.4)));LBL('end','needs',"IT'S THE SAME",'VACCINE',None,GOLD,y=40)
    else:                                       # his posts are manned again
        a=c['needs'];on=[ss(t,a+.05+.05*i,a+.15+.05*i) for i in range(16)];k=ss(t,a,a+.45);v=ring(t,a,HER_ if k>.5 else HIS_,HERB if k>.5 else HISB,on);LB(v,t,a+.03,LOOP-.05,'IT JUST NEEDS','SOMEBODY TO FIGHT',None,GOLD,40)
    return cuts(v,t,C,[.72,'why','back','pieces','weak','sis','few','fight','now','chemo','posts','so','down','ch2','ster','hiv','low','notl','dont','still','know','end','needs'])
if __name__=='__main__':main('sparring',frame,DUR,sys.argv)
