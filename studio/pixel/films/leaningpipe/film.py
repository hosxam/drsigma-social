import sys;sys.path.insert(0,'/home/claude/px/vid/leaningpipe')
from scen import *
import kit
C,DUR=cues('leaningpipe',dict(gone=('his eyes',0,0),noth=('nothing hurts',0,-.08),wife=('so his',0,-.06),why=('why isnt',0,-.08),start=('start in',0,-.08),sends=('it sends',0,-.08),one=('down one',0,-.10),stone=('if a stone',0,-.08),drops=('drops into',0,-.05),hurts=('it usually',0,-.10),but=('but nothing',0,-.08),down=('further down',0,-.08),runs=('the pipe runs',0,-.06),head=('head of',0,-.10),some=('and something',0,-.08),grow=('growing there',0,-.04),leans=('it leans',0,-.08),little=('a little',0,-.08),no=('no warning',0,-.08),so=('so the bile',0,-.08),blood=('into his blood',0,-.05),turns=('and he turns',0,-.08),urine=('his urine',0,-.08),dark=('goes dark',0,-.02),stools=('his stools',0,-.08),pale=('go pale',0,0),because=('because the',0,-.08),itch=('he itches',0,.12),belt=('and his belt',0,-.08),hole=('new hole',0,0),isit=('is it a',0,-.08),dont=('dont settle',0,-.04),painless=('painless yellow',0,-.08),losing=('and losing',0,-.06),us=('ultrasound',0,-.08),ct=('a ct',0,-.10),made=('made for',0,-.08),scan=('and scanned',0,-.08),any=('anyone puts',0,0),stent=('a stent can',0,-.08),blur=('blur the',0,-.02),clear=('and that picture',0,-.10),can=('if it can',0,-.08),pain=('pain would',0,-.08),weeks=('weeks ago',0,-.05),silence=('thats why',0,-.08)),tail=1.0)
c=C;LOOP=DUR-.42;TK=c['drops']+.02;JAM=c['hurts']+.02
def pain(T):
    """flat all through ; only the stone hurts, and the 'if' line near the end"""
    if JAM<=T<c['but']:return .95*min(1,(T-JAM)/.10)*(.8+.2*math.sin(T*9))
    if c['pain']+.12<=T<c['weeks']+.55:return .9*min(1,(T-c['pain']-.12)/.12)
    return 0.
def growthf(t):
    if t<c['some']:return 0.
    if t<c['leans']:return .46*float(ss(t,c['some']+.05,c['leans']-.05))
    if t<c['little']:return .55
    a=c['little'];return min(1.,.50+sum(.17*float(ss(t,a+.10+i*.55,a+.42+i*.55)) for i in range(3)))
def bileph(t):
    """travelled bile : slows as the pipe closes"""
    a=c['some'];b=c['so'];r=.30
    if t<a:return t*r
    if t<b:q=(t-a)/(b-a);return a*r+(t-a)*r*(1-.42*q)
    return a*r+(b-a)*r*.58+(t-b)*r*.12
def flow(t):return 1-.97*float(ss(growthf(t),.10,1.0)) if t>c['some'] else 1.
vw=lambda im,cx,cy,z:view(im,cx,cy,max(1.11,z))
def PG(v,t,q,x=196,y=76,seed=0):return pages(v,x,y,58,52,q,seed)
def frame(t):
    t=float(t);v=None
    if t<c['noth']:
        lag=2.7*float(ss(t,.10,.34));yel=float(ss(t,.12,.44));hd=1. if t>.14 else float(ss(t,-.20,.12));im=eye(t,yel,lag,max(hd,.55));dx,dy=shake(t-.16,2.5);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(0,(146,250,1.12)),(.5,(142,246,1.22)),(c['noth'],(136,244,1.34))])))
        if .14<t<.62:
            x,y=p(121,222);q=(t-.14)/.48;r=int(30+190*q);cv2.circle(v,(x,y),r,(255,232,120),3 if q<.5 else 1)
        LB(v,t,.10,c['noth']-.04,'HIS EYES HAVE','GONE YELLOW',None,AMB)
    elif t<c['why']:
        a,w=c['noth'],c['wife'];im=mirror(t,1.,float(1-(1-ss(t,a+.05,a+.55))**2),.3+1.2*float(ss(t,w-.05,w+.3)),look=.9*float(ss(t,w,w+.3)),his=.35*float(ss(t,a+.1,a+.4)))
        v,p=vw(im,*keys(t,[(a,(140,256,1.12)),(w-.05,(138,254,1.20)),(w+.35,(196,250,1.62)),(c['why'],(198,250,1.78))]));LB(v,t,a+.02,w-.04,'NOTHING HURTS','',None,GRN);LB(v,t,w,c['why']-.04,'HIS WIFE','IS RELIEVED',None,(220,100,100))
    elif t<c['start']:
        a=c['why'];im=CLIN.copy();M_=MP['head','K'];b=M_.draw(open=(blink(t,9.,3.)*.92,)*2,brow=(-.25,-.25),worry=.45,smile=0.);bust(im,M_,b,150,262,.92);v,p=vw(im,*keys(t,[(a,(150,246,1.14)),(c['start'],(150,232,1.52))]));LB(v,t,a+.02,c['start']-.04,"WHY ISN'T",'THE DOCTOR?',None,RED)
    elif t<c['sends']:
        a=c['start'];im=torso(t,float(ss(t,a+.02,a+.48)),1. if t>a+.5 else 0.);v,p=vw(im,*keys(t,[(a,(150,250,1.12)),(a+.45,(146,290,1.16)),(c['sends'],(118,372,2.5))]));LB(v,t,a+.03,c['sends']-.04,'START IN','THE LIVER',None,AMB,40)
    elif t<c['stone']:
        a,o=c['sends'],c['one']
        if t<o:
            im=organs(t,'far',float(ss(t,a+.12,a+.62)),drops=t>a+.3);v,p=vw(im,*keys(t,[(a,(132,232,1.14)),(a+.6,(136,240,1.20)),(o,(152,262,1.55))]));LB(v,t,a+.02,o-.04,'IT SENDS BILE','TO THE GUT',None,AMB)
        else:
            im=organs(t,'near',1.);v,p=vw(im,*keys(t,[(o,(156,150,1.22)),(c['stone'],(160,250,1.55))]));LB(v,t,o+.02,c['stone']-.04,'DOWN ONE','NARROW PIPE',p(*ORG['near']['p']['cb'][3]),AMB)
    elif t<c['but']:
        a=c['stone'];hot=t>JAM;q=cl((t-TK)/(JAM-TK));z=.55+2.05*q**.85;S=168./z;im=(TUN['hot'] if (t-JAM)%.55<.22 else TUN['sq'][3]) if hot else TUN['g'][0];im=im.copy()
        for i in range(26):   # drops of bile streaming past, away from us
            u=(t*.55+i*.137)%1;zz=.45+5*u;r_=.78*((i*.37)%1)**.5;an=i*2.4;x=150+168*(r_*math.cos(an)+.10*math.sin(zz*.55))/zz;y=236+168*(r_*math.sin(an))/zz;rr=int(max(1,7/zz))
            if 0<x<W and 0<y<H and not(hot and zz>2.4):cv2.circle(im,(int(x),int(y)),rr+1,(110,54,8),-1);cv2.circle(im,(int(x),int(y)),rr,(255,226,130),-1)
        if t>TK-.25:
            st=TUN['stone'][int((min(t,JAM)-TK)*11)%16];sc=S/88*.72;yo=lp(-330,0,cl((t-TK+.25)/.25)) if t<TK else 0;jit=(2.2*math.sin(t*47) if hot else 0);x=150+16.8*math.sin(z*.55)/z*1.;y=236+yo;shadow(im,st[1],x,y,sc,0,int(12*sc)+4,.45);put(im,st[0],st[1],x+jit,y,sc)
        dx,dy=shake(t-JAM,9);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(a,(150,244,1.12)),(JAM,(150,240,1.24)),(JAM+.1,(150,238,1.55)),(c['but'],(150,238,1.72))])))
        if hot:
            for i in range(3):k=((t-JAM)*1.5+i/3)%1;x,y=p(150,236);cv2.circle(v,(x,y),int(60+120*k),(255,70,64),max(1,int(4*(1-k))))
            if (t-JAM)%.55<.28:edge(v,(230,40,50))
        LB(v,t,a+.02,JAM-.03,'A STONE DROPS','INTO THE PIPE?',None,AMB);LB(v,t,JAM,c['but']-.04,'IT USUALLY','HURTS',None,RED)
    elif t<c['some']:
        a,d,r,h=c['but'],c['down'],c['runs'],c['head'];cy=keys(t,[(a,(0,190,0)),(d,(0,215,0)),(r+.2,(0,430,0)),(c['some'],(0,560,0))])[1];im,y0=section(t,cy,0.,bileph(t));cz=keys(t,[(a,(150,cy-y0,1.22)),(d,(150,cy-y0,1.3)),(h,(158,cy-y0,1.13)),(c['some'],(160,cy-y0,1.24))]);cz=(cz[0],cy-y0,cz[2]);v,p=vw(im,*cz)
        LB(v,t,a+.02,d-.04,'HIS PIPE:','NO STONE',None,GRN);LB(v,t,d+.02,h-.04,'FURTHER DOWN','IT RUNS THROUGH',None,AMB);LB(v,t,h,c['some']-.04,'THE HEAD OF','THE PANCREAS',None,(200,130,60))
    elif t<c['leans']:
        a=c['some'];g=growthf(t);im,y0=section(t,548,g,bileph(t));v,p=vw(im,*keys(t,[(a,(166,556-y0,1.24)),(c['leans'],(204,545-y0,1.85))]));LB(v,t,a+.02,c['leans']-.04,'SOMETHING IS','GROWING THERE',None,(140,130,150))
    elif t<c['little']:
        a=c['leans'];k=float(ss(t,a+.05,c['little']-.15));im=TUN['g'][int(round(k*12))].copy()
        for i in range(22):
            u=(t*.45+i*.137)%1;zz=.45+5*u;r_=.74*((i*.37)%1)**.5;an=1.5+3.2*((i*.61)%1);x=150+168*(r_*math.cos(an))/zz;y=236+168*(r_*math.sin(an))/zz;rr=int(max(1,7/zz))
            if 0<x<W and 0<y<H:cv2.circle(im,(int(x),int(y)),rr+1,(110,54,8),-1);cv2.circle(im,(int(x),int(y)),rr,(255,226,130),-1)
        v,p=vw(im,*keys(t,[(a,(158,246,1.13)),(c['little'],(182,240,1.40))]));LB(v,t,a+.02,c['little']-.04,'IT LEANS IN','FROM OUTSIDE',None,(200,110,130))
    elif t<c['so']:
        a,n=c['little'],c['no'];g=growthf(t);im,y0=section(t,540,g,bileph(t));dx=1.5*math.sin(t*3);v,p=vw(im,*keys(t,[(a,(176,540-y0,1.42)),(n,(178,536-y0,1.6)),(c['so'],(176,528-y0,1.36))]))
        q=(t-a-.05)/.55;pages(v,198,82,58,52,q%1 if 0<q<3.4 else 0);LB(v,t,a+.02,n-.04,'A LITTLE MORE','EACH WEEK',None,(200,110,130));LB(v,t,n,c['so']-.04,'NO WARNING','',None,GRN)
    elif t<c['turns']:
        a,b=c['so'],c['blood']
        if t<b:
            k=float(ss(t,a+.05,b-.10));im=organs(t,'far',1.,k,1.,flow=.35*(1-k));v,p=vw(im,*keys(t,[(a,(152,280,1.55)),(b,(132,232,1.14))]));LB(v,t,a+.02,b-.03,'SO THE BILE','BACKS UP',None,AMB)
            for i in range(4):
                P=ORG['far']['p']['cb'];u=(t*1.4+i/4)%1;j=5-u*5;y=np.interp(j,range(7),[q[1] for q in P]);x=np.interp(j,range(7),[q[0] for q in P]);x,y=p(x+17,y);cv2.polylines(v,[np.array([(x-6,y+5),(x,y-3),(x+6,y+5)],np.int32)],False,INK,5);cv2.polylines(v,[np.array([(x-6,y+5),(x,y-3),(x+6,y+5)],np.int32)],False,(255,240,170),2)
        else:v,p=vw(blood(t,float(ss(t,b-.05,c['turns']))),150,258,lp(1.12,1.22,ss(t,b,c['turns'])));LB(v,t,b+.02,c['turns']-.03,'INTO HIS','BLOOD',None,AMB)
    elif t<c['urine']:
        a=c['turns'];M_=MP['head','P'];k=float(ss(t,a+.05,a+.62));im=SOFT.copy();A0=M_.draw(yel=0.,open=(blink(t),)*2);A1=M_.draw(yel=1.,open=(blink(t),)*2,worry=.3).copy();yy=lp(520,0,k)+8*np.sin(M_.xx*.06+t*6);A=np.where((M_.yy>yy)[...,None],A1,A0);e=M_.m&(np.abs(M_.yy-yy)<2);A=A.copy();A[e]=(255,240,140);bust(im,M_,A,150,262,.92);v,p=vw(im,*keys(t,[(a,(150,250,1.14)),(c['urine'],(150,240,1.38))]));LB(v,t,a+.02,c['urine']-.04,'HE TURNS','YELLOW',None,AMB)
    elif t<c['because']:
        a,s=c['urine'],c['stools'];im=cards(t,float(ss(t,c['dark']-.15,c['dark']+.40)),float(ss(t,c['pale']-.10,c['pale']+.32)),float(ss(t,s-.08,s+.14)));v,p=vw(im,*keys(t,[(a,(112,258,1.40)),(s-.08,(108,262,1.44)),(s+.16,(150,240,1.13)),(c['because'],(156,238,1.17))]));LB(v,t,a+.02,s-.04,'URINE','GOES DARK',None,(150,80,20));LB(v,t,s+.02,c['because']-.04,'STOOLS','GO PALE',None,(170,160,140))
    elif t<c['itch']:
        a=c['because'];im,y0=section(t,660,1.,bileph(t));v,p=vw(im,*keys(t,[(a,(150,600-y0,1.30)),(c['itch'],(108,690-y0,1.66))]));LB(v,t,a+.02,c['itch']-.04,'THE COLOUR','NEVER ARRIVES',None,(170,160,140))
    elif t<c['belt']:
        a=c['itch'];v,p=vw(itch(t,a),*keys(t,[(a,(150,250,1.14)),(c['belt'],(152,250,1.32))]));LB(v,t,a+.02,c['belt']-.04,'HE ITCHES','',None,RED)
    elif t<c['isit']:
        a=c['belt'];h=c['hole']-.05;im,(hx_,hy)=belt(t,float(ss(t,h+.10,h+.34)),cl((t-h)/.06));q=(t-h+.20)/.42
        if 0<q<1:awl(im,238-44*float(ss(t,h+.10,h+.34)),hy,q)
        dx,dy=shake(t-h,5);v,p=vw(im,*(lambda k:(k[0]+dx,k[1]+dy,k[2]))(keys(t,[(a,(150,254,1.13)),(h,(200,270,1.5)),(c['isit'],(176,272,1.42))])));LB(v,t,a+.02,c['isit']-.04,'HIS BELT NEEDS','A NEW HOLE',None,AMB)
    elif t<c['painless']:
        a,d=c['isit'],c['dont'];im,y0=section(t,540,1.,bileph(t));v,p=vw(im,*keys(t,[(a,(172,530-y0,1.30)),(c['painless'],(186,540-y0,1.62))]));B=card(v,t-a-.03,"IT'S",'A STONE',150)
        if t>d+.02:cross(v,t-d-.02,*B)
        LB(v,t,d+.05,c['painless']-.04,"DON'T SETTLE",'FOR THAT',None,RED)
    elif t<c['us']:
        a,l=c['painless'],c['losing'];M_=MP['bust','P'] if t>=l else MP['head','P'];im=SOFT.copy();A=M_.draw(yel=1.,open=(blink(t,2.3)*.92,)*2,worry=.5,brow=(.1,.1))
        if t<l:bust(im,M_,A,150,262,.92);v,p=vw(im,*keys(t,[(a,(150,226,1.36)),(l,(150,222,1.50))]))
        else:
            q=float(ss(t,l+.05,l+.45));A_=cv2.resize(A,(int(M_.w*lp(1.,.90,q)),M_.h),interpolation=0);m=cv2.resize(M_.m.astype(np.uint8),(A_.shape[1],M_.h),interpolation=0)>0;shadow(im,m,150,300,.86,0,8);put(im,A_,m,150,300,.86);v,p=vw(im,*keys(t,[(l,(150,256,1.14)),(c['us'],(150,256,1.20))]))
            for s in(-1,1):x,y=p(150+s*lp(122,102,q),312);cv2.polylines(v,[np.array([(x+s*9,y-8),(x-s*2,y),(x+s*9,y+8)],np.int32)],False,INK,7);cv2.polylines(v,[np.array([(x+s*9,y-8),(x-s*2,y),(x+s*9,y+8)],np.int32)],False,(255,214,90),3)
        LB(v,t,a+.02,l-.04,'PAINLESS','YELLOW',None,AMB);LB(v,t,l,c['us']-.04,'+ LOSING WEIGHT','',None,AMB)
    elif t<c['ct']:
        a=c['us'];im=usview(t,cl((t-a+.08)/.16));v,p=vw(im,*keys(t,[(a,(150,240,1.12)),(c['ct'],(146,268,1.42))]));LB(v,t,a+.02,c['ct']-.03,'1. ULTRASOUND','',None,GRN)
    elif t<c['scan']:
        a,m=c['ct'],c['made']
        if t<m:v,p=vw(scanner(t,float(ss(t,a-.05,m+.1))),*keys(t,[(a,(142,266,1.16)),(m,(158,254,1.36))]));LB(v,t,a+.02,m-.03,'2. THEN A CT','',None,BLU)
        else:
            u=float(ss(t,m,c['scan']));mx,my=CTD['info']['mass'];v,p=ctview(t,lp(450,mx+20,u),lp(372,my+6,u),lp(.31,1.25,u**1.6),scan=cl((t-m+.05)/.28));ring(v,*p(mx,my),int(50*lp(.31,1.25,u**1.6)),t-m-.52);LB(v,t,m+.02,c['scan']-.04,'MADE FOR','THE PANCREAS',None,BLU)
    elif t<c['stent']:
        a,n=c['scan'],c['any'];im=orders(t,t-a-.02,t-a-.20,t-n-.02)
        if t>n:
            s=PRP['stent'];q=float(ss(t,n+.1,n+.5));x=lp(380,186,q);y=335+2*math.sin(t*3);shadow(im,s['m'],x,y,.40,84,9);put(im,s['im'],s['m'],x,y,.40,84)
        v,p=vw(im,*keys(t,[(a,(150,236,1.13)),(n,(150,244,1.13)),(c['stent'],(150,256,1.17))]));LB(v,t,a+.02,c['stent']-.04,'SCAN BEFORE','ANY STENT',None,BLU)
    elif t<c['clear']:
        a,b=c['stent'],c['blur'];q=cl((t-b+.06)/.10);px_,py=CTD['info']['cbd'];s=lp(1.15,1.5,ss(t,a,c['clear']));v,p=ctview(t,px_+24,py-18,s,'sick','stent',q);
        if t<b+.05:
            y=lp(-90,205+18*s,float(ss(t,a+.05,b)));S_=PRP['stent'];x=VW//2-24*s;c0=np.zeros((H,W,3),np.uint8);c0[:VH,:VW]=v;put(c0,S_['im'],S_['m'],x,y,lp(.62,.14,ss(t,b-.15,b+.05)));v=c0[:VH,:VW].copy()
        flash(v,t-b+.02);LB(v,t,a+.02,c['clear']-.04,'A STENT CAN','BLUR THE PICTURE',None,RED)
    elif t<c['pain']:
        a,b=c['clear'],c['can'];q=1-cl((t-a)/.12);mx,my=CTD['info']['mass'];s=lp(1.5,2.15,float(ss(t,a+.1,b+.5)));v,p=ctview(t,mx+lp(30,24,ss(t,a,b)),my+8,s,'sick','stent',q);x0,y0=p(mx,my)
        for i in range(26):   # dashed outline of the growth, vessel ringed
            if i/26<cl((t-a-.25)/.5):an=2*math.pi*i/26+t*.4;r=39*s;x,y=int(x0+r*1.02*math.cos(an)),int(y0+r*.92*math.sin(an));cv2.circle(v,(x,y),3,INK,-1);cv2.circle(v,(x,y),2,(255,206,80),-1)
        x1,y1=p(*CTD['info']['smv']);ring(v,x1,y1,int(17*s),t-b,(96,226,255))
        if t>b+.35 and int((t-b)*5)%2==0:txt(v,(x1,y1-int(17*s)-24),'?',VT(48),(255,255,255),'mm',(20,10,30))
        LB(v,t,a+.02,b-.04,'IT TELLS','THE SURGEON',None,BLU);LB(v,t,b,c['pain']-.04,'IF IT CAN','COME OUT',None,BLU)
    elif t<c['silence']:
        a,w=c['pain'],c['weeks'];im=mirror(t,1. if t<w else 1-float(ss(t,w,w+.45)),0.,0.);v,p=vw(im,*keys(t,[(a,(130,262,1.14)),(w,(116,256,1.36)),(c['silence'],(116,254,1.44))]));q=(t-w+.02)/.13 if t>w-.02 else 0
        pages(v,196,82,58,52,1-(q%1) if 0<q<4.5 else 0);LB(v,t,a+.02,c['silence']-.04,"WITH PAIN HE'D","HAVE COME SOONER",None,RED)
    else:
        a=c['silence'];k=1-float(ss(t,LOOP,DUR-.06));im=eye(t,k,2.7*k,.55+.45*k);v,p=vw(im,*keys(t,[(a,(138,246,1.52)),(LOOP,(140,246,1.40)),(DUR,(146,250,1.12))]));LB(v,t,a+.02,LOOP-.02,"THAT'S WHY",'SILENCE IS WORSE',None,AMB)
    # gauges : the line of pain runs from the stone onwards ; the pipe gauge joins when the growth starts
    s1=c['stone']+.1
    if s1<t<c['urine']-.05 or c['painless']<t<c['us']-.05 or c['isit']<t<c['painless']:
        w=3 if t>=c['some'] or t<0 else 2;hud(v,t,flow(t),pain,float(ss(t,s1,s1+.2)) if t<s1+.3 else 1.,w)
    elif t>=c['pain']:hud(v,t,.03,pain,float(ss(t,c['pain'],c['pain']+.15))*(1-float(ss(t,LOOP-.1,LOOP+.1))),2)
    return cuts(v,t,C,['noth','why','start','sends','one','stone','but','some','leans','little','so','blood','turns','urine','because','itch','belt','isit','painless','us','ct','made','scan','stent','clear','pain','silence'])
if __name__=='__main__':main('leaningpipe',frame,DUR,sys.argv)
