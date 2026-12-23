"""A 19-year-old labelled with the wrong type of diabetes: the tablet asks the body to listen, but the workshop that makes insulin is being switched off."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/wronglabel']
from scen import *
C,DUR=cues('wronglabel',dict(takes=('she takes',0,-.05),every=('every single',0,-.04),why=('so why',0,-.06),saw=('they saw',0,-.06),kilo=('and a few',0,-.05),wrote=('so they wrote',0,-.05),typ=('type 2',0,-.02),means=('that means',0,-.08),but=('but the body',0,-.06),met=('and metformin',0,-.08),look=('now look',0,-.08),inside=('inside her',0,.10),cells=('these cells',0,-.08),imm=('and thats her',0,-.05),taking=('taking them',0,-.05),soon=('soon',0,-.10),noth=('theres nothing',0,-.06),sug=('so the sugar',0,-.08),cant=('and her cells',0,-.05),starv=('theyre starving',0,-.08),burnc=('they burn',0,-.06),acid=('and that fills',0,-.05),weight=('the weight',0,-.02),vom=('she vomits',0,-.06),brea=('she breathes',0,-.06),t1=('thats type',0,-.08),any=('you can get',0,-.06),heavy=('and being heavy',0,-.06),prot=('doesnt protect',0,.0),when=('so when',0,-.08),wl=('weight loss',0,-.05),keto=('ketones',0,-.10),trust=('dont trust',0,-.05),needs=('she needs',0,-.08),ins=('and insulin',0,.02),send=('then send',0,-.08),no=('no tablet',0,-.08),never=('she never',0,-.08),some=('somebody',0,-.08)),tail=1.0)
c=C;LOOP=round(DUR-.34,3);G=lambda n:c[n] if isinstance(n,str) else n
def L_(v,t,a,b,s1,s2='',ptr=None,acc=ROSE,y=366,d=.04):LB(v,t,G(a)+.03,G(b)-d,s1,s2,ptr,acc,y)
SW=(150,262,1.12);SLIP=(.36,.46,.56)
def slip(t):return sum(22*(1-(1-cl((t-a)/.06))**2) for a in SLIP)
def slot(at):return at(118,196)
def slap(im,at,d,q,ang=-4):
    """q seconds since it left the hand; lands at .15"""
    x,y=slot(at)
    if q<.15:k=q/.15;s=lp(1.75,1.,k**1.6);hh=(1-k)*70;stick(im,d,x+hh*.3,y-hh,s,ang-14*(1-k),sh=3+hh*.5)
    else:
        s=1+.05*math.exp(-(q-.15)*18)*math.cos((q-.15)*60);stick(im,d,x,y,s,ang)
        if q<.40:
            for i in range(16):a=i*.3927+.2;r=(70 if abs(math.cos(a))>.5 else 44)+(q-.15)*190;cv2.circle(im,(int(x+math.cos(a)*r*1.15),int(y+math.sin(a)*r*.75)),2 if q<.28 else 1,(250,236,210),-1)
def rot_(t):return 4*t
ORG=pk('org')
def frame(t):
    t=float(t)
    if t<c['takes'] or t>=LOOP:
        im=desk(t);at=fold(im,t);x,y=slot(at)
        if t>=LOOP:
            k=ss(t,LOOP,DUR);yy=y-70-150*(1-k);xx=x+21+60*(1-k);stick(im,ST2,xx,yy,1.75,-18,sh=30);hand(im,xx+214,yy-30,1.1);v,p=view(im,*SW)
        else:
            slap(im,at,ST2,t+.012);dx,dy=shake(t-.14,7);z=keys(t,[(0,SW),(.16,SW),(.34,(150,306,1.18)),(c['takes'],(150,308,1.22))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
            q=ss(t,.17,.31)
            if q>0:                                          # the belt, below
                wv,_=view(waist(t,slip(t)),150+.5*math.sin(t*50)*(.36<t<.66),323,lp(1.10,1.16,ss(t,.3,1.3)));top=int(lp(486,300,q));b=np.arange(VW);yl=(top+(135-b)*.07).astype(int);yy=np.arange(VH)[:,None];m=yy>=yl[None];v[m]=np.roll(wv,112,0)[m];e=np.abs(yy-yl[None])<=2;v[e]=(250,240,222);e=(yy-yl[None]==-3)|(yy-yl[None]==3);v[e]=(20,12,34)
            L_(v,t,.10,'takes',"SHE'S 19",'',None,ROSE,26)
    elif t<c['why']:
        a,b=c['takes'],c['every']-.02
        if t<b:
            k=(t-a)/(b-a);seq=[0,1,2,3,4,4,3,5];i=int(np.interp(k,[0,.10,.22,.36,.50,.80,.90,1.],[0,1,2,3,4,4,3,5]));d=TABP[i];im=kitch('m',d,t);tx,ty=d['tip']
            if i in(1,2,3) and k<.52:spr(im,PR['stab'][1],tx-9,ty-8,.85,sh=2)
            v,p=view(im,*keys(t,[(a,(150,216,1.18)),(a+.45,(148,176,1.62)),(b,(150,168,1.80))]));L_(v,t,a,'every','TAKES HER','DIABETES TABLET',None,MINT)
        else:
            n=1+(t-b)/(c['why']-b-.12)*9;im,cc=strip(t,int(cl(n,0,10)));f=n%1
            if n<10 and f<.8:x,y=cc[min(9,int(n)-1)];spr(im,PR['tab'][int(t*20)%8],x+30*f,y-110*f+150*f*f*.6,.9,1.,sh=int(4+30*f))
            v,p=view(im,*keys(t,[(b,(150,240,1.12)),(c['why'],(150,262,1.22))]));L_(v,t,b,'why','EVERY','SINGLE DAY',None,MINT)
    elif t<c['saw']:
        a=c['why'];k=ss(t,a+.05,a+.8);im=face(t,eye=lp(.95,.62,k),worry=lp(.3,1.,k),tired=k,pale=.75*k);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['saw'],(150,226,1.36))]));v=edge(v,(150,40,70)) if k>.5 and int(t*6)%2 else v;L_(v,t,'why','saw','SO WHY IS SHE','GETTING WORSE?',None,ROSE)
    elif t<c['means']:
        a,b,e=c['saw'],c['kilo'],c['wrote']
        if t<b:
            im=desk(t);fold(im,t,ticks=(('HIGH SUGAR',cl((t-a-.12)/.5)),));v,p=view(im,*keys(t,[(a,(150,236,1.14)),(b,(136,252,1.42))]));L_(v,t,'saw','kilo','THEY SAW','HIGH SUGAR',None,AMBR)
        elif t<e:
            im=stand(t,lp(.75,1.,ss(t,b,b+.35))+.0);v,p=view(im,*keys(t,[(b,(150,250,1.12)),(e,(166,224,1.40))]));L_(v,t,'kilo','wrote','AND A FEW','EXTRA KILOS',None,AMBR)
        else:
            s=c['typ']-.02;im=desk(t);at=fold(im,t,ticks=(('HIGH SUGAR',1),('EXTRA KILOS',cl((t-e)/.3))));x,y=slot(at);x,y=x,y+46
            q=t-s
            if q<0:k=ss(t,e,s);xx,yy=lp(x+96,x+12,k),lp(y+90,y-20,k);stick(im,ST2,xx,yy,1.12,-10,sh=9);hand(im,xx+164,yy-12,.95)
            else:
                stick(im,ST2,x,y,1+.05*math.exp(-q*18)*math.cos(q*60));k=ss(q,.12,.5);hand(im,x+152+170*k,y+8+130*k,.95)
            dx,dy=shake(q,5);z=keys(t,[(e,(156,276,1.12)),(s,(154,288,1.20)),(c['means'],(146,296,1.32))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,'wrote','means','SO THEY WROTE','TYPE 2',None,ROSE)
    elif t<c['look']:
        a,b,m_=c['means'],c['but'],c['met']
        if t<m_:
            im=door(t,op=.08+.05*math.sin(t*20)*(t>b),keys=.9,jam=1.,pile=.10,want=1 if t>b else None);v,p=view(im,*keys(t,[(a,(170,236,1.62)),(b-.05,(176,236,1.42)),(b+.2,(150,250,1.18)),(m_,(150,252,1.24))]))
            L_(v,t,'means','but','THE INSULIN','IS THERE',p(LX,LY-10) if t<b-.3 else None,MINT,382);L_(v,t,'but','met',"BUT THE BODY","ISN'T LISTENING",None,ROSE,382)
        else:
            h=m_+.42;k=cl((t-m_)/(h-m_));o=ss(t,h+.05,h+.55);x,y=lp(330,LX-4,k),lp(20,LY+70,k**1.7);y+=(-14*math.exp(-(t-h)*8)*abs(math.sin((t-h)*18)) if t>h else 0);im=door(t,op=lp(.08,.86,o),keys=.9,jam=1-o,lit=o,pile=.10*(1-.4*o),enter=o,lamp=t>h,tab=(x,y,(t-m_)*14 if t<h else 0,.62));dx,dy=shake(t-h,4);z=keys(t,[(m_,(158,250,1.14)),(h+.2,(160,250,1.24)),(c['look'],(146,246,1.34))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,'met','look','METFORMIN','HELPS IT LISTEN',None,MINT,382)
    elif t<c['cells']:
        a,b=c['look'],c['look']+.72;px,py=162,318
        if t<b:
            im=chest(t,.3+.3*math.sin(t*2));o=ORG['panc'];k=ss(t,a,a+.35);glow(im,px,py,70,.9*k,(255,190,90),.5);yy,xx=np.nonzero(o['m']);d=dict(im=o['im'][yy.min():yy.max()+1,xx.min():xx.max()+1],m=o['m'][yy.min():yy.max()+1,xx.min():xx.max()+1]);spr(im,d,px,py,.80,max(.3,k),sh=3);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.2,(150,276,1.3)),(b,(px,py,3.0))]))
        else:
            im=u8(BGC*.9);o=ORG['big'];w=ORG['bigp'];spr(im,o,150,250,1.0,sh=7);bx,by=172,250;ys,xs=np.nonzero(w);bx,by=150-210+xs.mean(),250-190+ys.mean();q=(t*1.4)%1;cv2.circle(im,(int(bx),int(by)),int(10+26*q),(255,236,170),2 if q<.5 else 1);v,p=view(im,*keys(t,[(b,(150,256,1.12)),(c['cells']-.34,(lp(150,bx,.5),lp(256,by,.6),1.4)),(c['cells'],(bx,by,3.8))]))
        L_(v,t,'look','cells','LOOK INSIDE','HER PANCREAS',None,AMBR)
    elif t<c['noth']:
        a,b,g,s=c['cells'],c['imm'],c['taking'],c['soon'];nd=0 if t<g else lp(0,NB*.62,((t-g)/(s-g))**1.25) if t<s else lp(NB*.62,NB,ss(t,s,c['noth']-.10));tc=cl((t-b)/1.3) if t>b else 0
        im=islet(t,nd,cl(1-nd/NB),tc);v,p=view(im,*keys(t,[(a,(150,236,2.0)),(a+.35,(150,250,1.30)),(b,(150,250,1.14)),(g,(140,252,1.16)),(s,(150,254,1.34)),(c['noth'],(150,252,1.14))]));hud(v,t,a+.1,[('INSULIN',.94*(1-nd/NB)+.012*math.sin(t*6)*(nd<NB-1),(48,200,150))])
        L_(v,t,'cells','imm','THESE CELLS','MAKE HER INSULIN',None,AMBR);L_(v,t,'imm','taking','HER OWN','IMMUNE SYSTEM',None,(110,96,220));L_(v,t,'taking','soon','TAKES THEM OUT','ONE BY ONE',None,(110,96,220));L_(v,t,'soon','noth','SOON','',None,ROSE)
    elif t<c['starv']:
        a,b,e=c['noth'],c['sug'],c['cant']
        if t<b:
            q=t-a;x=lp(330,226,ss(q,0,.28));kn=abs(math.sin(max(0,q-.28)*9))*(q>.28);im=door(t,op=0,keys=0,pile=.12,tab=(x-22*kn,300-10*kn,q*14 if q<.28 else 0,.62),flow=.8);dx,dy=shake((q-.28)%.35,1.6) if q>.28 else (0,0);v,p=view(im,*keys(t,[(a,(160,256,1.16)),(b,(160,254,1.30))]));L_(v,t,'noth','sug','NOTHING LEFT','TO LISTEN TO',None,ROSE,382);sg=.42
        else:
            k=ss(t,b,c['starv']);im=door(t,op=0,keys=0,pile=lp(.14,1.,k),want=1 if t>e else None,flow=1.);v,p=view(im,*keys(t,[(b,(150,290,1.34)),(e,(150,262,1.12)),(c['starv'],(142,256,1.30))]));sg=lp(.42,1.,k);L_(v,t,'sug','cant','SUGAR PILES UP','IN HER BLOOD',None,AMBR,382);L_(v,t,'cant','starv','HER CELLS',"CAN'T TAKE IT IN",None,ROSE,382)
        hud(v,t,a,[('INSULIN',.0,(48,200,150)),('SUGAR',sg+.01*math.sin(t*7),(250,196,90))])
    elif t<c['burnc']:
        a=c['starv'];d=HUNG[1 if (t-a)%1.1>1.0 else 0 if t<a+.6 else 2];g=(d['im']@np.array([.3,.59,.11]))[...,None]*np.array([.92,.94,1.1]);k=ss(t,a+.1,a+.9)*.55;im=kitch('h',dict(im=u8(d['im']*(1-k)+g*k),m=d['m']),t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['burnc'],(150,236,1.44))]));L_(v,t,'starv','burnc','STARVING IN','A FULL KITCHEN',None,AMBR)
    elif t<c['weight']:
        a,b=c['burnc'],c['acid'];k=ss(t,a+.05,c['weight']+.4);ac=ss(t,b+.05,c['weight']-.1);im=burn(t,max(.04,k),ac);v,p=view(im,*keys(t,[(a,(150,130,1.42)),(b-.1,(150,200,1.24)),(b+.5,(150,300,1.20)),(c['weight'],(150,330,1.40))]));hud(v,t,a,[('SUGAR',.97,(250,196,90)),('ACID',ac*.96,(206,220,60))]);L_(v,t,'burnc','acid','THEY BURN FAT','INSTEAD',None,AMBR);L_(v,t,'acid','weight','IT FILLS HER','BLOOD WITH ACID',None,(176,190,40),382)
    elif t<c['vom']:
        a=c['weight'];im=stand(t,1-ss(t,a+.12,a+1.0));v,p=view(im,*keys(t,[(a,(160,236,1.24)),(c['vom'],(166,226,1.42))]));L_(v,t,'weight','vom','THE WEIGHT','DROPS OFF',None,ROSE)
    elif t<c['brea']:
        a=c['vom'];q=t-a;i=int(cl((math.sin(q*9-1)*.5+.5)*2.99,0,2));im=kitch('s',SINK[i],t,.86);v,p=view(im,*keys(t,[(a,(150,250,1.16)),(c['brea'],(150,230,1.50))]));L_(v,t,'vom','brea','SHE VOMITS','',None,ROSE)
    elif t<c['t1']:
        a=c['brea'];w=(t-a)*.95;ph=.5-.5*math.cos(w*2*math.pi);up=(w%1)<.5;im=chest(t,ph);air(im,t,ph,up);v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['t1'],(150,214,1.34))]));L_(v,t,'brea','t1','BREATHING DEEP','AND FAST',None,ROSE,382)
    elif t<c['any']:
        a=c['t1'];q=t-a-.02;im=islet(t,NB,0,0);im=u8(im*.72);k=min(1,q/.15);s=lp(2.2,1.36,k**1.6) if q<.15 else 1.36*(1+.05*math.exp(-(q-.15)*18)*math.cos((q-.15)*60))
        stick(im,ST1,150,250-60*(1-k),s,-4,sh=6+40*(1-k));dx,dy=shake(q-.15,6);z=keys(t,[(a,(150,250,1.14)),(c['any'],(150,250,1.24))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);L_(v,t,'t1','any',"THAT'S",'TYPE 1',None,MINT)
    elif t<c['when']:
        a,b=c['any'],c['heavy']
        if t<b:im=ages(t,t-a);v,p=view(im,*keys(t,[(a,(150,270,1.12)),(b,(150,268,1.22))]));L_(v,t,'any','heavy','AT ANY AGE','',None,MINT,40)
        else:
            im=stand(t,1.);v,p=view(im,*keys(t,[(b,(150,214,1.16)),(c['when'],(150,214,1.24))]));x=card(v,t-b,'YOUNG AND HEAVY,','SO TYPE 2',26);cross(v,t-c['prot'],*x);L_(v,t,'heavy','when',"HEAVY DOESN'T",'PROTECT YOU',None,ROSE)
    elif t<c['needs']:
        a,b=c['when'],c['trust'];im=desk(t);at=fold(im,t,photo='ill',ticks=(('WEIGHT LOSS',cl((t-c['wl'])/.35)),('KETONES',cl((t-c['keto'])/.3))));x,y=slot(at);y+=46;k=.05*ss(t,a,b)+(.44*ss(t,b+.05,b+.5)+.03*math.sin(t*12) if t>b else 0);peel(im,ST2,x,y,k);v,p=view(im,*keys(t,[(a,(150,276,1.14)),(b-.1,(142,288,1.26)),(c['needs'],(144,296,1.34))]))
        L_(v,t,'when','trust','WEIGHT LOSS','AND KETONES?',None,AMBR);L_(v,t,'trust','needs',"DON'T TRUST",'THE LABEL',None,ROSE)
    elif t<c['send']:
        a,b=c['needs'],c['ins']
        if t<b:im=ward(t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,250,1.36))]));L_(v,t,'needs','ins','SHE NEEDS','HOSPITAL',None,MINT)
        else:
            o=ss(t,b+.08,b+.42);im=door(t,op=o,keys=.25+.75*o,lit=o,pile=lp(.8,.18,ss(t,b+.2,c['send'])),enter=o,lamp=t>b+.08);v,p=view(im,*keys(t,[(b,(160,250,1.14)),(c['send'],(144,244,1.36))]));hud(v,t,b-.1,[('INSULIN',.9*o,(48,200,150)),('SUGAR',lp(1.,.62,ss(t,b+.2,c['send'])),(250,196,90))]);L_(v,t,'ins','send','AND INSULIN,','TODAY',None,MINT,382)
    elif t<c['no']:
        a=c['send'];im=tubes(t,(t-a)/.62);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['no'],(150,250,1.26))]));L_(v,t,'send','no','THEN SEND','THE ANTIBODIES',None,MINT)
    elif t<c['never']:
        a=c['no'];q=t-a;im=islet(t,NB,0,0);h=[(0,340,60),(.42,176,262),(.72,120,186),(1.02,84,300),(1.5,20,430)];xs=float(np.interp(q,[k[0] for k in h],[k[1] for k in h]));ys=float(np.interp(q,[k[0] for k in h],[k[2] for k in h]));spr(im,PR['TAB'][int(q*11)%6],xs,ys,.80,sh=10)
        dx,dy=shake(q-.42,4);z=keys(t,[(a,(150,250,1.14)),(c['never'],(150,254,1.32))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);hud(v,t,a,[('INSULIN',0,(48,200,150))]);L_(v,t,'no','never','NO TABLET CAN','REPLACE THIS',None,ROSE)
    elif t<c['some']:
        a=c['never'];im,cc=strip(t,10);q=(t-a)/(c['some']-a);x=lp(-80,380,q);w=(np.abs(X-Y*.35+60-x)<13)&(DZ<.5);d=np.zeros((H,W),bool);D_=PR['bl'][10];tmp=np.zeros((H,W,3),np.uint8);paste(tmp,np.full(D_['im'].shape,255,np.uint8),D_['m'],150,250);d=tmp[...,0]>0;w&=d;im[w]=u8(im[w]*.5+126);v,p=view(im,*keys(t,[(a,(150,256,1.30)),(c['some'],(150,250,1.14))]));L_(v,t,'never','some','SHE NEVER','MISSED A DOSE',None,MINT)
    else:
        a=c['some'];im=desk(t);at=fold(im,t);x,y=slot(at);k=.1+.95*ss(t,a+.1,a+.85)
        if t<a+.86:peel(im,ST2,x,y,min(1,k))
        else:
            q=t-a-.86;stick(im,ST2,x-20-210*q,y+30+480*q*q,1.,-4-90*q,sh=10);cv2.rectangle(im,(0,0),(0,0),(0,0,0),1)
        v,p=view(im,*keys(t,[(a,(150,276,1.36)),(LOOP,SW)]));L_(v,t,'some',LOOP,'SOMEBODY MISSED','THE DIAGNOSIS',None,ROSE)
    CU=['takes',c['every']-.02,'why','saw','kilo','wrote','means','met','look',c['look']+.72,'cells','noth','sug','starv','burnc','weight','vom','brea','t1','any','heavy','when','needs','ins','send','no','never','some'];return cuts(v,t,C,CU)
if __name__=='__main__':main('wronglabel',frame,DUR,sys.argv)
