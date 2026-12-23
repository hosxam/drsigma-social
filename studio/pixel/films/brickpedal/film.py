"""Graves disease: a brick on the accelerator. The brain's blue foot presses softly; one antibody never lifts off."""
import sys;sys.path.insert(0,'/home/claude/px/vid/brickpedal')
from pset import *
C,DUR=cues('brickpedal',dict(hrt=('and her heart',0,-.08),doing=('is doing',0,-.04),who=('who is',0,-.06),come=('come to',0,-.08),small=('this small',0,-.08),speed=('the speed',0,-.12),norm=('and normally',0,-.08),brain=('the brain has',0,0),foot=('foot on',0,-.05),more=('a little more',0,-.03),less=('a little less',0,-.03),imm=('but her immune',0,-.08),strange=('a strange',0,-.03),most=('most of them',0,-.08),dam=('or damage',0,-.04),this=('this one',0,-.08),land=('lands on',0,.10),press=('and presses',0,0),never=('and it never',0,-.04),pour=('hormone pours',0,-.08),hands=('her hands',0,-.08),sweat=('she sweats',0,-.08),weight=('she loses',0,-.08),sees=('the brain sees',0,-.08),takes=('and takes',0,0),nod=('it makes no',0,-.06),brk=('theres a brick',0,-.06),stress=('just stressed',0,-.08),str2=('stress doesnt',0,.10),blood=('this to a blood',0,-.05),sig=('the brains signal',0,-.06),low=('low',0,-.05),thy=('and the thyroid',0,-.05),high=('high',0,-.05),one=('one more question',0,-.08),make=('is the gland',0,-.05),infl=('or is it',0,-.05),leak=('a leak',0,-.08),drugs=('the drugs',0,-.05),that=('that antibody',0,-.08),means=('means',0,-.05),slow=('slow the heart',0,-.08),lift=('then lift',0,-.08)),tail=1.3)
c=C;LOOP=round(DUR-.50,3);BKR=(206,72,40);SBL=(60,140,236)
def kf(t,K):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
HK=[(0,.30),(c['more'],.30),(c['more']+.35,.44),(c['less'],.44),(c['less']+.35,.20),(c['imm'],.24),(c['this'],.30),(c['land'],.30),(c['press'],.46),(c['press']+.4,.58),(c['pour'],.70),(c['hands'],.80),(c['slow']+.3,.80),(c['lift'],.42),(c['lift']+.8,.30),(DUR,.30)]
hp=lambda t:kf(t,HK)
sig=lambda t:kf(t,[(0,.5),(c['more'],.5),(c['more']+.25,.84),(c['less'],.84),(c['less']+.25,.2),(c['imm'],.3),(c['this'],.45),(c['sees']+.3,.45),(c['takes']+.6,0.),(DUR,0)])
def H_(v,t,t0=0.):
    p=hp(t);n=p>.77;w,co=('120',(255,96,84) if int(t*6)%3 else (255,220,200)) if n else ('FASTER',(255,200,90)) if p>.36 else ('SLOWER',(120,190,255)) if p<.235 else ('STEADY',(90,230,170))
    if t>c['slow'] and p<.77:w,co=('CALMER',(90,230,170))
    hud(v,t,t0,p,sig(t),w,co,.02*math.sin(t*37)*(p>.6))
PH=lambda t:t*2.0 if t<LOOP else 0           # two beats a second = 120
# ================================================================ her room
PX,PY,PSC=204,326,.70
def toC(x,y):return (PX+(x-165)*PSC,PY+(y-165)*PSC)
def cable(im,ped,t,buzz):
    i=int(round(ped*9));tx,ty=SCU['pt'][i]['tip'];x0,y0=toC(tx-4,ty+4);x1,y1=HMS[0]+30,HMS[1]+4;P=np.array(bez([(x1,y1),(x1+44,y1-6),(x0+34,y0-70),(x0,y0)],40),float);u=np.linspace(0,1,40);P[:,0]+=np.sin(u*np.pi)*np.sin(u*9+t*46)*2.2*buzz
    q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(24,8,16),7);cv2.polylines(im,q,False,(150,24,40),5);cv2.polylines(im,q,False,(232,70,70),2)
    for k in range(5):
        j=int((1-((t*2.0+k/5)%1))*39);x,y=P[j]
        if buzz>0:bead(im,x,y,4.,('7a1404 c43408 f4701a ffac3c ffe48c ffffff',(80,14,4)))
def room(t,ped,shake_,hot,ph,smoke=-1,r=27,fr=None):
    f=fr if fr is not None else (4 if (3.0<t%4.1<3.12) else 0);fr_=WD[1+int(t*17)%3] if shake_ else WD[f];im=fr_['im'].copy()
    if shake_:
        r_=np.random.default_rng(int(t*30));x,y=int(MK['cup'][0]),int(MK['cup'][1])
        for i in range(7):q=(t*2.6+i/7)%1;a=(BR[i,0]-.5)*2.2;bead(im,x+30*q*a,y-26*q*(.6+BR[i,1])+44*q*q,1.9*(1-.5*q),('5a2a0c a85c1c dc9438 f8d080 fff4d0',(50,22,8)))
    chestheart(im,HMS[0],HMS[1],r,ph,hot=hot);cable(im,ped,t,1. if ped>.5 else 0.);a,m=SCU['ped'][int(round(cl(ped)*9))];spr(im,a,m,PX,PY,PSC,shade=.55);mist(im,PX-10,PY+34,smoke,14,6);return im
def hook(t):
    s=.20;ped=ss(t,s,s+.09);h=t-s-.09;j=(0,0) if h<0 else shake(h,8);on=h>0
    im=room(t,ped,on,.5+.5*math.sin(t*12.6) if on else 0.,PH(t) if on else 0.,h)
    v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,214,1.14)),(.9,(150,214,1.14)),(c['hrt']+1.0,(142,214,1.20)),(c['who']-.02,(142,216,1.24)),(c['who']+.30,(188,300,1.74)),(c['come'],(188,298,1.90))]),(j[0]*.6,j[1]*.6,0))]);return v,p,h
def frame(t):
    t=float(t)
    if t>=LOOP:
        im=room(t,0.,False,0.,0.,fr=0);v,p=view(im,150,214,1.14);rgauge(v,222,138,42,.30,t,'')
    elif t<c['come']:
        v,p,h=hook(t);w=c['who'];g=ss(t,.29,1.35);n=int(lp(74,120,g));k=lp(0,150,ss(t,w-.05,w+.2))
        if k<140:rgauge(v,int(222+k),138,42,lp(.30,.80,g),t,str(n) if h>0 else '',.02*math.sin(t*41)*(h>0))
        if 0<h<.12:v=flash(v,h+.05)
        if h>.8:v=edge(v,(150,20,34)) if int(t*4)%2 and t<w else v
        LB(v,t,.05,c['hrt']-.05,"SHE'S SITTING",'ON THE SOFA',None,BLU,24);LB(v,t,c['hrt'],w-.05,'HER HEART','IS DOING 120',None,RED,24);LB(v,t,w,c['come']-.04,"WHO'S PRESSING",'THE GAS?',None,RED,24)
        if t>w+.25:x,y=p(196,268);y+=int(4*math.sin(t*8));q=int(20*ss(t,w+.25,w+.4));cv2.circle(v,(x,y),q+2,(18,16,24),-1);cv2.circle(v,(x,y),q,(246,240,224),-1);q>17 and txt(v,(x+1,y+1),'?',VT(48),(206,44,58),'mm')
    elif t<c['small']:                    # her face, then through the scarf
        a=c['come'];im=face(t,.55,(0,.0));k=ss(t,a+.15,a+.6);r=int(70*k);x,y=150,372
        if r>2:
            R=np.hypot(X-x,Y-y);z=R<r;G=cv2.warpAffine(NBG,np.float32([[.62,0,x-150*.62],[0,.62,y-262*.62]]),(W,H),flags=0);im[z]=G[z];im[np.abs(R-r)<1.6]=(200,255,236);im[np.abs(R-r-3)<1.2]=(14,50,60)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(a+.35,(150,300,1.35)),(c['small'],(150,366,2.5))]));LB(v,t,a+.03,c['small']-.05,'COME TO','HER NECK',None,GRN)
    elif t<c['speed']:
        a=c['small'];im=NBG.copy();k=NTH&(TL[:H,:W]<.22+.22*math.sin(t*9));tint(im,k,(255,214,150),.35);neckbeads(im,t,lp(6,26,ss(t,a+.2,a+.8)));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['speed'],(150,262,1.42))]));LB(v,t,a+.03,c['speed']-.05,'THIS SMALL GLAND','IS THE THYROID',p(168,250),GRN)
    elif t<c['norm']:
        a=c['speed'];im=xbody(t,ss(t,a,a+.5));v,p=view(im,*keys(t,[(a,(124,200,2.0)),(a+.4,(150,250,1.14)),(c['norm'],(146,246,1.22))]));LB(v,t,a+.03,c['norm']-.05,'SETS THE SPEED','OF THE WHOLE BODY',None,GOLD)
    elif t<c['imm']:                      # brain, long blue leg, soft foot
        a,b,f,m,l=[c[k] for k in('norm','brain','foot','more','less')]
        ped=.28+.02*math.sin(t*5)+.34*(ss(t,m,m+.22)-ss(t,l,l+.22))-.20*ss(t,l,l+.22);v,p=tall(t,ped,True,0,None,0,lp(12,40,ss(t,m,m+.4))-34*ss(t,l,l+.3),keys(t,[(a,(130,206,1.16)),(b,(136,216,1.42)),(b+.75,(150,OY+118,1.14)),(m-.1,(146,OY+130,1.22)),(c['imm'],(146,OY+128,1.42))]));H_(v,t,a+.1)
        LB(v,t,a+.05,b-.02,'NORMALLY','',None,SBL);LB(v,t,b+.02,m-.05,"THE BRAIN'S FOOT",'IS ON THE PEDAL',None,SBL);LB(v,t,m,l-.04,'A LITTLE MORE','',None,GOLD);LB(v,t,l,c['imm']-.04,'A LITTLE LESS','',None,SBL)
    elif t<c['most']:                     # the odd antibody
        a,s=c['imm'],c['strange'];im=TALL[330:850].copy();cells_(im,t,26,-20,540,30)
        for i in range(5):aa,mm=SCU['abv'][int(t*5+i*3)%8 if int(t*5+i*3)%16<8 else 7-int(t*5+i*3)%8];spr(im,aa,mm,40+i*58+8*math.sin(t+i),(90+i*83+t*18)%560-20,.34,i*70+t*30)
        k=ss(t,a+.05,s+.1);q=(math.sin(t*1.7)*.5+.5)*11;aa,mm=SCU['ab'][int(q)];spr(im,aa,mm,lp(210,150,k),lp(60,236,k),lp(.8,1.62,k),lp(150,8,k)+5*math.sin(t*2),shade=.5)
        v,p=view(im,*keys(t,[(a,(150,240,1.14)),(s,(150,240,1.14)),(c['most'],(150,238,1.32))]));H_(v,t);LB(v,t,a+.04,s-.05,'HER IMMUNE SYSTEM','MADE THIS',None,BKR);LB(v,t,s,c['most']-.05,'A STRANGE','ANTIBODY',None,BKR)
    elif t<c['this']:v=mostly(t)
    elif t<c['pour']:                     # it lands
        a,l,pr,n=[c[k] for k in('this','land','press','never')];h=t-l;imp=h>0;ped=.28 if not imp else lp(.28,.78,ss(h,0,.07))+.22*ss(t,pr,pr+.16);sh=shake(h,9) if h>0 else (0,0);s2=shake(t-pr-.14,5) if t>pr+.14 else (0,0);try_=.05*max(0,math.sin((t-n)*13))*(t>n) 
        v,p=tall(t,ped-try_,True,0,'flat' if imp else None,0,lp(14,70,ss(t,l+.1,c['pour'])),[i+j for i,j in zip(keys(t,[(a,(140,OY+70,1.14)),(l,(140,OY+118,1.18)),(pr,(140,OY+128,1.34)),(n,(142,OY+140,1.5)),(c['pour'],(142,OY+140,1.66))]),(sh[0]+s2[0],sh[1]+s2[1],0))],y=(ss(t,a,l)**2 if not imp else None),mh=h)
        if 0<h<.1:v=flash(v,h+.05)
        H_(v,t);LB(v,t,a+.03,l-.02,'BUT THIS ONE','');LB(v,t,l+.02,pr-.04,'LANDS ON','THE PEDAL',None,BKR);LB(v,t,pr,n-.04,'AND PRESSES','',None,BKR);LB(v,t,n,c['pour']-.04,'IT NEVER','LIFTS OFF',None,BKR)
    elif t<c['hands']:
        a=c['pour'];im=NBG.copy();k=NTH&(TL[:H,:W]<.35+.3*math.sin(t*15));tint(im,k,(255,190,70),.5);neckbeads(im,t,lp(50,230,ss(t,a,a+.6)),1.0);dx=1.5*math.sin(t*40);v,p=view(im,*keys(t,[(a,(150+dx,262,1.5)),(c['hands'],(150+dx,258,1.16))]));H_(v,t);LB(v,t,a+.03,c['hands']-.05,'HORMONE','POURS OUT',None,GOLD)
    elif t<c['sweat']:
        a=c['hands'];f=CU[1+int(t*19)%4];im=f['im'].copy();x,y=146,214
        for i in range(12):q=(t*2.2+i/12)%1;an=(BR[i,0]-.5)*2.6;bead(im,x+80*q*an,y-70*q*(.5+BR[i,1])+130*q*q,3.6*(1-.4*q),('5a2a0c a85c1c dc9438 f8d080 fff4d0',(50,22,8)))
        v,p=view(im,150+3*math.sin(t*83),262+2.4*math.sin(t*71),lp(1.18,1.34,ss(t,a,c['sweat'])));H_(v,t);LB(v,t,a+.03,c['sweat']-.05,'HER HANDS','SHAKE',None,RED)
    elif t<c['weight']:
        a=c['sweat'];im=face(t,.9,(.05*math.sin(t*3),.02),flush=.7);sweat(im,t,a);v,p=view(im,150,232,lp(1.24,1.42,ss(t,a,c['weight'])));H_(v,t);LB(v,t,a+.03,c['weight']-.05,'SHE SWEATS','',None,SBL)
    elif t<c['sees']:
        a=c['weight'];v,p=view(scale(t,ss(t,a+.12,a+.75)),150,lp(262,240,ss(t,a,c['sees'])),lp(1.16,1.34,ss(t,a,c['sees'])));H_(v,t);LB(v,t,a+.03,c['sees']-.05,'SHE LOSES','WEIGHT',None,GOLD)
    elif t<c['stress']:                   # the brain lets go, nothing changes
        a,k,n,b=[c[q] for q in('sees','takes','nod','brk')];lf=ss(t,k+.22,k+.75);sh=shake(t-b,7) if t>b else (0,0);tr=.05*max(0,math.sin((t-n)*12))*(n<t<b)
        v,p=tall(t,1.-tr,lf<.995 or t<n+.2,lf,'flat',0,75,[i+j for i,j in zip(keys(t,[(a,(134,216,1.18)),(k-.14,(136,220,1.34)),(k+.22,(150,OY+110,1.16)),(n,(146,OY+120,1.18)),(b-.08,(142,OY+130,1.34)),(b+.14,(138,OY+168,2.05)),(c['stress'],(138,OY+168,2.25))]),(sh[0],sh[1],0))],eye=ss(t,a+.2,a+.5)*(1-ss(t,k,k+.3)));H_(v,t)
        LB(v,t,a+.04,k-.04,'THE BRAIN','SEES IT',None,SBL);LB(v,t,k,n-.04,'IT TAKES ITS','FOOT RIGHT OFF',None,SBL);LB(v,t,n,b-.04,'IT MAKES','NO DIFFERENCE',None,RED);LB(v,t,b,c['stress']-.05,"THERE'S A BRICK",'ON THE PEDAL',None,BKR)
    elif t<c['blood']:
        a,s=c['stress'],c['str2'];im=face(t,.95,(.0,-.05 if t>s else .06),flush=.35);sweat(im,t,a-1);v,p=view(im,150,lp(196,206,ss(t,a,a+1)),lp(1.14,1.22,ss(t,a,c['blood'])));H_(v,t);bx=card(v,t-a-.05,"SHE'S JUST",'STRESSED',78);cross(v,t-s,*bx)
        LB(v,t,s+.05,c['blood']-.04,"STRESS DOESN'T",'',None,RED)
    elif t<c['one']:v=results(t)
    elif t<c['leak']:v=twoglands(t)
    elif t<c['that']:                     # a leak needs no brake on the gland
        a,d=c['leak'],c['drugs'];im=LEAKBG.copy();q=im;g=TWO[1];w=1.0+.01*math.sin(t*5);spr(im,g['im'],g['m'],150,196,1.34*w);leakbeads(im,t,40,150,196,1.34)
        k=ss(t,d-.25,d+.02);u=t-d-.34
        for i,(x,y,r) in enumerate(((104,296,28),(196,292,28),(150,312,30))):yy=lp(620,y,ss(t,d-.3+i*.06,d+.02+i*.06))+300*ss(u-.75,0,.3);tablet(im,x,yy,r,.62,.25*(i-1),'6a4a10 9a7020 c89a3c e8c468 f8e09c fff4cc ffffff',(44,24,8))
        v,p=view(im,*keys(t,[(a,(150,205,1.5)),(d-.2,(150,236,1.16)),(c['that'],(150,240,1.2))]));tag(v,135,32,'LEAKING',(196,40,40));cross(v,t-d-.36,*[int(z) for z in(58,276,154,80)]) if t<d+1.08 else None
        LB(v,t,a+.04,c['that']-.05,"A LEAK DOESN'T",'NEED THESE DRUGS',None,GRN)
    elif t<c['slow']:                     # the antibody in her blood
        a,m=c['that'],c['means'];im=BENCH.copy();v,p=view(im,150,250,1.14);k=ss(t,a,a+.22);hs=t-a;al=.5+.5*math.sin(t*7);dd=np.hypot(X_[:VH,:VW]-135,Y_[:VH,:VW]-214);z=(dd<150)&(TL[:VH,:VW]<(.35+.25*al)*(1-dd/150)*(t>m));tint(v,z,(255,170,70),.7)
        def ys(aa,km):
            for i in range(16):
                q,mm=SCU['ab'][int(t*6+i*5)%12];x_,y_=22+BR[i,0]*86,120+(BR[i,1]*250+t*16*(.5+BR[i,2]))%255;tmp=aa.copy();s=spr(tmp,q,mm,x_,y_,.36,i*50+t*50);w=s&km;aa[w]=tmp[w]
        tubev(v,135,lp(700,240,k),'TRAb',lp(.9,1.02,ss(t,a,c['slow'])),3*math.sin(t*2),t,BKR,ys)
        if t>m-.02:tag(v,135,lp(-40,24,ss(t,m-.02,m+.12)),'POSITIVE',BKR)
        LB(v,t,a+.04,m-.04,'THAT ANTIBODY','IN HER BLOOD',None,BKR);LB(v,t,m,c['slow']-.05,'MEANS','GRAVES DISEASE',None,RED)
        if m<t<m+.1:v=flash(v,t-m+.04)
    elif t<c['lift']:                     # heart first
        a=c['slow'];k=ss(t,a+.42,a+.85);ph=2.0*(t-a)-.55*max(0,t-a-.42)**1.2;im=room(t,1.,t<a+.6,.6*(1-k),ph,r=36);q=t-a-.40;x=lp(330,HMS[0]+4,ss(t,a+.05,a+.42));y=lp(120,HMS[1]-2,ss(t,a+.05,a+.42))-46*math.sin(math.pi*ss(t,a+.05,a+.42))
        if q<.02:tablet(im,x,y,17,.8,t*7)
        elif q<.5:
            for r in(int(36+220*q),int(36+140*q)):cv2.circle(im,HMS,r,(160,240,220),2)
        v,p=view(im,*keys(t,[(a,(146,200,1.22)),(c['lift'],(132,200,1.44))]));H_(v,t);tag(v,135,76,'BETA-BLOCKER',GRN);LB(v,t,a+.03,c['lift']-.05,'SLOW THE HEART','TODAY',None,GRN)
    else:                                 # then the brick
        a=c['lift'];g=a+.30;u=ss(t,g,g+1.05);by=int(170*u);ped=1-ss(t,g+.30,g+.72)+(.07*math.sin((t-g-.7)*30)*math.exp(-(t-g-.7)*7) if t>g+.7 else 0)
        v,p=tall(t,ped,False,0,'flat',by,lp(70,8,ss(t,g,g+.8)),keys(t,[(a,(140,OY+130,1.5)),(g+.1,(140,OY+130,1.4)),(LOOP,(144,OY+86,1.18))]),hook_=t-a);H_(v,t);LB(v,t,a+.03,LOOP-.05,'THEN LIFT','THE BRICK',None,GRN)
    return cuts(v,t,C,['come','small','speed','norm','imm','most','this','pour','hands','sweat','weight','sees','stress','blood','one','leak','that','slow','lift',LOOP])
# ================================================================ scenes
def face(t,worry,gaze,flush=0.):
    bl=.06 if (t*.43)%1>.955 else 1.05;im=paint(FC['im'],FC['A'],FC['face'],bl,worry,gaze,flush=flush).copy();return im
_ys,_xs=np.nonzero(FC['face']);_r2=np.random.default_rng(7)
_K=[];_A=FC['A']
for _x,_y in((-.050,.795),(.032,.803),(-.012,.810),(.046,.788),(-.060,.742),(.048,.742),(-.034,.716),(.022,.716),(-.063,.768),(.053,.768),(-.030,.800),(.012,.798),(-.052,.722),(.040,.722)):
    _d=np.hypot(_A[...,0]-_x,_A[...,1]-_y)+(~FC['face'])*9;_j=np.unravel_index(_d.argmin(),_d.shape);_K.append((int(_j[1]),int(_j[0])))
_K0=[(int(x),int(y)) for x,y in((112,150),(131,140),(150,138),(172,142),(190,152),(104,176),(198,178),(112,232),(186,236),(122,158),(160,148),(180,160),(104,206),(196,210),(140,150)) if 0<=y<H and FC['face'][y,x]]
def sweat(im,t,t0):
    for i,(x,y) in enumerate(_K):
        g=ss(t,t0+i*.03,t0+.2+i*.03);q=((t*.55+BR[i,0])%1);d=0 if i%3 else 70*q*q;r=(1.7+1.5*BR[i,1])*g
        if d>4:cv2.line(im,(x,y),(x,int(y+d)),(200,232,246),1)
        bead(im,x,y+d,r,SWP)
def _xb():
    v=.24+.10*noise(H,W,26,61)+.34*np.exp(-((X-124)**2+(Y-230)**2)/22000);im=ramp(np.clip(v,0,.99),hx('050a1e 0a1434 102252 183674 285296'),.9).astype(np.uint8);k=((Y.astype(int)%26==0)|(X.astype(int)%26==0))&(TL[:H,:W]<.35);im[k]=(44,92,150);d=WD[0];m=d['her']&~d['cup'];g=glass(d['im'],m,.72);im[m]=g[m];return im
XB=cache('xb',_xb)
BP=dict((k,np.array(bez(P,50),float)) for k,P in dict(up=[(124,192),(128,176),(122,158),(126,132)],hl=[(136,204),(152,212),(166,250),(126,292)],hr=[(114,206),(96,212),(78,250),(96,292)],ht=[(124,196),(126,206),(122,216),(124,230)],ll=[(124,232),(130,300),(166,330),(160,470)],lr=[(124,232),(118,300),(84,330),(82,470)]).items())
_g=TWO[0];_tm=np.array(_g['names']+[''])[_g['pid']]=='thy';_yy,_xx=np.nonzero(_tm);TG=(_g['im'][_yy.min():_yy.max()+1,_xx.min():_xx.max()+1],_tm[_yy.min():_yy.max()+1,_xx.min():_xx.max()+1])
def xbody(t,k):
    im=XB.copy()
    for P in BP.values():cv2.polylines(im,[np.round(P).astype(np.int32)],False,(30,90,150),5);cv2.polylines(im,[np.round(P).astype(np.int32)],False,(220,70,80),2)
    a,m,cc=MH[int((((t*1.3)%1-.15)%1)*24)];paste(im,a,m,HMS[0]-cc[0],HMS[1]-cc[1])
    for i,P in enumerate(BP.values()):
        for j in range(9):
            u=(t*.95+j/9+i*.07)%1;q=P[int(u*49)]
            if u<k*1.05:(i>0 or u>.1) and bead(im,q[0]+2*math.sin(j*3),q[1],(2.5,3.,3.5)[j%3])
    d=np.hypot(X-124,Y-196);z=(d<34)&(TL[:H,:W]<.75*(1-d/34)*(.7+.3*math.sin(t*9)));tint(im,z,(255,200,90),.45);o=cv2.dilate(TG[1].astype(np.uint8),np.ones((5,5)))>0;spr(im,TG[0]*0+np.array([24,8,16],np.uint8),o,124,194,.36);spr(im,TG[0],TG[1],124,194,.34);cv2.circle(im,(124,194),int(31+2*math.sin(t*7)),(255,226,150),1);return im
def tall(t,ped,foot,lift,brick,by,n,cam,y=None,mh=-1,eye=0.,hook_=None):
    im=TALL.copy();cells_(im,t,24);hormone(im,t,n*.6);p_=.5+.5*math.sin(t*6);s=sig(t)
    x,yy=PIT;S_=np.s_[yy-40:yy+44,x-44:x+44];q=im[S_];gy,gx=np.mgrid[-40:44,-44:44];d=np.hypot(gx,gy);z=(d<42)&(dz(84,88)<(.25+.75*s)*(.6+.4*p_)*(1-d/42)*(s>.02));q[z]=TW(q[z]*.35+np.array([90,170,255])*.65);M.blob(im[yy-60:yy+60] if 0 else im,x,yy,9,7,hx('10285c 1e4e9c 3c86d8 7cbcf4 d0ecff') if s>.02 else hx('241c2c 463c50 6c6278 9890a2 c8c2cc'),(8,14,40)) if 0 else pit(im,x,yy,s)
    rig(im,t,ped,foot,lift,None)
    if brick:
        rig2(im,ped,by)
        if hook_ is not None:crane(im,ped,by,hook_)
    if y is not None:                      # the antibody, arms down, falling
        q=int(6+4*math.sin(t*9))%12;a,m=SCU['ab'][q];spr(im,a,m,OX+lp(150,122,y),lp(OY-190,OY+66,y),.80,180+lp(40,-6,y),shade=0)
    if mh>=0:mist(im,OX+140,OY+190,mh)
    if eye>0:ringpit(im,x,yy,t,eye)
    return viewT(im,*cam)
def pit(im,x,y,s):
    p=('10285c 1e4e9c 3c86d8 7cbcf4 d0ecff ffffff',(8,14,40)) if s>.02 else ('241c2c 463c50 6c6278 9890a2 c8c2cc e8e4ea',(16,12,24));cv2.line(im,(x,y-16),(x,y-4),(20,12,30),6);cv2.line(im,(x,y-16),(x,y-4),(120,160,220) if s>.02 else (110,102,122),3);bead(im,x+3,y,8,p);bead(im,x-5,y+1,6,p)
def ringpit(im,x,y,t,k):
    for r in(26,38):cv2.circle(im,(x,y),int(r+3*math.sin(t*8)),(255,232,160),1 if r>30 else 2)
def rig2(im,ped,by):a,m=SCU['brick'][int(round(cl(ped)*9))] if by<2 else SCU['brick'][9];paste(im,a,m,OX,OY-by-(0 if by<2 else 0))
def crane(im,ped,by,q):
    x,y=SCU['pt'][9]['btop'];x,y=int(OX+x+4),int(OY+y-by);d=int(lp(-190,0,ss(q,.0,.24)));y0=y+d-26
    cv2.line(im,(x,max(0,y0-400)),(x,y0-14),(16,14,24),5);cv2.line(im,(x,max(0,y0-400)),(x,y0-14),(150,170,186),2);cv2.rectangle(im,(x-9,y0-16),(x+9,y0-4),(16,14,24),-1);cv2.rectangle(im,(x-7,y0-14),(x+7,y0-6),(236,176,50),-1);cv2.rectangle(im,(x-7,y0-14),(x+7,y0-12),(255,232,150),-1)
    for dx in(-34,30):
        for w,cc in((5,(16,14,24)),(2,(206,220,230))):cv2.line(im,(x,y0-4),(x+dx,y0+27),cc,w)
def cutv(top,bot,y=240):
    v=top.copy();v[y:]=bot[y:];v[y-3:y+3]=(18,12,22);v[y-1:y+1]=(246,236,214);return v
def mostly(t):
    """other antibodies: one jams the pedal, others hurt the cell"""
    a,d=c['most'],c['dam'];im=TALL.copy();cells_(im,t,20);hormone(im,t,4);k=ss(t,a+.05,a+.32);pu=.03*max(0,math.sin(t*14))*(t>a+.35);rig(im,t,.05+pu,True)
    aa,mm=SCU['abv'][4];spr(im,aa,mm,OX+lp(330,206,k),OY+lp(80,186,k),.66,lp(120,14,k));v1,p=viewT(im,146,OY+168,1.0);K_=ss(t,d-.14,d+.04);v1=np.roll(v1,int((222-int(OY+262-(WH-480)))*K_),0)
    y1=BASE+10;im=TALL.copy();cells_(im,t,14)
    if t>d:                                # cracks and spill
        g=ss(t,d+.1,d+.5);r=np.random.default_rng(3)
        for i in range(9):
            x,y=(66,150,236)[i%3]+r.uniform(-8,8),y1-8;P=[(x,y)];dr=(i//3-1)*9
            for j in range(int(4+r.integers(5))):x+=dr+r.uniform(-9,9);y+=r.uniform(7,18)*g;P.append((x,y))
            q=[np.array(P,np.int32)];cv2.polylines(im,q,False,(40,4,24),5);cv2.polylines(im,q,False,(255,150,90),1)
        k=(np.hypot(X_[:1,:]-150,(np.arange(WH)[:,None]-y1-20)*1.0)<110*g)&(dz(WH,W)<.35);tint(im,k,(120,20,40),.6)
        for i in range(16):u=(t*1.3+i/16)%1;an=math.pi*(1.05+.9*BR[i,0]);bead(im,150+u*130*math.cos(an),y1+90*u*math.sin(an)+60*u*u,(3+3*BR[i,1])*g,('4a1028 8c2440 d05a68 f4a090 ffe0cc',(40,4,20)))
    for i,x in enumerate((70,150,232)):
        k=ss(t,d-.05+i*.05,d+.18+i*.05);aa,mm=SCU['abv'][(2,5,3)[i]];spr(im,aa,mm,x,lp(y1-300,y1-52+3*math.sin(t*20+i)*(k>.9),k),.60,180+(8,-4,-12)[i])
    v2,p=viewT(im,150,y1-108,1.14);y_=int(480-240*K_);v=v1.copy()
    if y_<476:v[y_:]=v2[240:240+480-y_];v[y_-3:y_+3]=(18,12,22);v[y_-1:y_+1]=(246,236,214)
    H_(v,t);tag(v,82,80,'MOST BLOCK',(110,72,196));t>d and tag(v,190,252,'OR DAMAGE',(196,52,72));return v
def _bench():
    im=ramp(np.clip(.36+.09*noise(H,W,24,81)+.03*noise(H,W,2,82)+.36*np.exp(-((X-150)**2+(Y-190)**2)/20000),0,.99),hx('1a0a26 2e1440 48225c 64347a 84509a a878ba'),.9).astype(np.uint8)
    r=np.random.default_rng(5)
    for x,w,h,p in((10,44,120,(60,30,90)),(60,30,80,(74,40,104)),(222,34,150,(60,30,90)),(262,40,96,(74,40,104))):im[405-h:405,x:x+w]=(im[405-h:405,x:x+w]*.55+np.array(p)*.5).astype(np.uint8);im[405-h:408-h,x:x+w]=(150,110,180)
    k=Y>404;im[k]=ramp(np.clip(.74-.0035*(Y-404)+.03*noise(H,W,2,83)+.05*np.sin(X/13.+2*noise(H,W,20,84)),0,.99),hx('241628 3c2840 5a4260 7e6484 a68cac d0bcd2 f0e6f0'),.8)[k];im[403:405]=(250,236,250);return im
BENCH=cache('bench',_bench)
def arrow(v,x,y,s,col,up):
    q=np.array([(0,-22),(17,0),(7,0),(7,22),(-7,22),(-7,0),(-17,0)],float)*s*(1 if up else -1)+[x,y];q=[q.astype(np.int32)];cv2.polylines(v,q,True,(18,12,22),6);cv2.fillPoly(v,q,col);cv2.polylines(v,q,True,(255,250,240),1)
def results(t):
    a,s,l,h,g=[c[k] for k in('blood','sig','low','thy','high')];im=BENCH.copy();cam=keys(t,[(a,(150,250,1.14)),(s,(150,250,1.14)),(s+.3,(145,250,1.17)),(h,(145,250,1.18)),(h+.3,(155,250,1.17)),(c['one'],(155,250,1.19))]);v,p=view(im,*cam);z=cam[2]/1.14
    for x,nm,t0,on,co in((92,'TSH',a,s<t<h,SBL),(208,'T4',a+.12,t>h,(232,70,50))):
        X0,Y0=p(x,272);y=lp(760,Y0,ss(t,t0,t0+.22));j=4*math.exp(-6*max(0,t-t0-.2))*math.sin(t*40) if t>t0+.2 else 0;dim=(t>s) and not on
        tubev(v,X0+j,y,nm,.74*z,(-3 if x<150 else 3)+1.2*math.sin(t*2.3+x),t,co)
    for x,w,t0,co,up in((92,'LOW',l,(44,104,206),0),(208,'HIGH',g,(206,44,48),1)):
        if t>t0-.02:X0,_=p(x,0);k=ss(t,t0-.02,t0+.12);tag(v,X0+12,lp(-40,82,k),w,co);arrow(v,X0-12-len(w)*6-10,int(lp(-40,98,k))+3*math.sin(t*9),.72,co,up)
    H_(v,t);LB(v,t,a+.04,s-.05,'DO THIS TO','A BLOOD TEST',None,RED);LB(v,t,s,h-.04,"THE BRAIN'S",'SIGNAL IS LOW',None,SBL);LB(v,t,h,c['one']-.05,'THYROID HORMONE','IS HIGH',None,RED);return v
def _gbg(p,s):
    im=ramp(np.clip(.30+.10*noise(H,W,24,s)+.03*noise(H,W,2,s+1)+.28*np.exp(-((X-150)**2+(Y-220)**2)/16000),0,.99),hx(p),.9).astype(np.uint8);r=np.random.default_rng(s)
    for i in range(34):x=r.uniform(-10,310);q=np.array(bez([(x,-10),(x+r.uniform(-20,20),160),(x+r.uniform(-20,20),340),(x,540)],30),np.int32);im2=im[q[:,1].clip(0,H-1),q[:,0].clip(0,W-1)];cv2.polylines(im,[q],False,tuple(int(z) for z in im2.mean(0)*.7),2)
    return im
MAKEBG=cache('makebg',lambda:_gbg('241004 422008 6a380e 965618 c07c2a e0a850',91));LEAKBG=cache('leakbg',lambda:_gbg('10081e 1e1034 321c50 4a2c70 684492 8c66b4',95))
_g1=TWO[1];_gn=np.array(_g1['names']+[''])[_g1['pid']]=='thy';_v=(_g1['im']@np.array([.3,.59,.11]));_cr=_gn&(_v<72);_cy,_cx=np.nonzero(_cr&(np.arange(330)[:,None]<222));_ci=np.random.default_rng(4).permutation(len(_cy))[:60]
_g0=TWO[0];_g0n=np.isin(np.array(_g0['names']+[''])[_g0['pid']],['thy','tar','tve']);_oy,_ox=np.nonzero(_g0n);_oi=np.random.default_rng(5).permutation(len(_oy))[:90]
def leakbeads(im,t,n,x,y,sc):
    for i in range(n):
        j=_ci[i%60];u=(t*.55*(.7+.6*BR[i,1])+BR[i,0])%1;X0,Y0=x+(_cx[j]-75)*sc,y+(_cy[j]-165)*sc;an=1 if X0>x else -1;bead(im,X0+an*u*22*sc*(.4+BR[i,2]),Y0+(190*u*u+8*u),(3,3.6,4.4)[i%3]*min(1,u*8)*(1-.4*u))
def makebeads(im,t,n,x,y,sc):
    for i in range(n):
        j=_oi[i%90];u=(t*1.15*(.7+.6*BR[i,1])+BR[i,0])%1;X0,Y0=x+(_ox[j]-75)*sc,y+(_oy[j]-165)*sc;bead(im,X0+(X0-x)*.9*u+3*math.sin(u*8+i),Y0-210*u,(3,3.8,4.6)[i%3]*min(1,u*8))
def twoglands(t):
    a,m,l=c['one'],c['make'],c['infl'];L=MAKEBG.copy();R_=LEAKBG.copy();fo=ss(t,m,m+.2)-ss(t,l,l+.2);w=1+.02*math.sin(t*12)
    spr(L,_g0['im'],_g0['m'],82,232,.80*w);k=spr.__defaults__ and None
    q=np.zeros((H,W),bool);makebeads(L,t,int(lp(16,80,ss(t,m,m+.4))),82,232,.80);aa,mm=SCU['brick'][9];spr(L,aa,mm,82+9,238+int(2*math.sin(t*14)),.50,8)
    g=TWO[1];pl=1+.012*math.sin(t*5);z=(_v[...,None]*0+1);spr(R_,g['im'],g['m'],82,232,.80*pl);leakbeads(R_,t,int(lp(8,54,ss(t,l,l+.4))),82,232,.80)
    x=int(135+34*(ss(t,m,m+.25)-2*ss(t,l,l+.25)));VL,_=view(L,118.5,250,1.14);VR,_=view(R_,118.5,250,1.14);v=VL.copy()
    xs=np.arange(VW)
    lx=int((x-135)/2);A=np.roll(VL,lx,1) if lx else VL;B_=np.roll(VR,lx,1) if lx else VR;v=np.where((xs<x)[None,:,None],np.roll(VL,lx-6,1),np.roll(VR,135+lx-6,1)).astype(np.uint8)
    d=(TL[:VH,:VW]<.45);
    if t>m:kk=d&((xs>=x)[None] if t<l else (xs<x)[None]);tint(v,kk,(14,8,20),.55)
    v[:,max(0,x-3):x+3]=(18,12,22);v[:,x-1:x+1]=(246,236,214);tag(v,x/2,34,'MAKING',(190,110,20));tag(v,(x+VW)/2,34,'LEAKING',(196,40,60))
    LB(v,t,a+.04,m-.05,'ONE MORE','QUESTION',None,GOLD);LB(v,t,m,l-.04,'IS IT MAKING','TOO MUCH?',None,GOLD);LB(v,t,l,c['leak']-.05,'OR INFLAMED','AND LEAKING?',None,RED);return v
if __name__=='__main__':main('brickpedal',frame,DUR,sys.argv)
