"""Cola urine two weeks after a sore throat: the kidney gets the bill."""
import sys;sys.path[:0]=['/home/claude/px/vid/latebill','/home/claude/px']
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('latebill',dict(his=('his sore',0,-.05),healed=('healed',0,-.05),two=('two weeks',0,-.06),why=('so why',0,-.08),cola=('cola',0,-.08),strep=('that was',0,-.08),body=('his body',0,-.10),won=('won',0,-.02),but=('but small',0,-.08),germ=('pieces',0,-.02),stuck=('stuck',0,.12),filt=('kidneys filter',0,-.05),imm=('his immune',0,-.10),att=('it attacked',0,-.08),wall=('wall',0,-.05),lumps=('lumps',0,-.10),swell=('the filter',0,-.10),leak=('it began',0,-.08),red=('now red',0,-.10),thru=('squeeze',0,-.03),urine=('the urine',0,-.10),brown=('brown',0,-.12),less=('meanwhile',0,-.10),out=('gets out',0,0),eyes=('so his eyes',0,-.10),morn=('in the morning',0,-.05),press=('and his blood',0,-.08),climb=('climbs',0,-.05),uti=('a urine',0,-.10),nogerm=('no germ',0,-.30),kill=('kill',0,-.02),anti=('by now',0,-.10),change=('change',0,-.05),look=('look in',0,-.12),blood=('blood',1,-.04),one=('one',0,-.10),low=('is low',0,-.05),used=('its been',0,-.10),fight=('fight',0,-.02),recent=('recent',0,-.08),andlow=('and a low',0,-.05),ans=('you have',0,-.10),salt=('so go',0,-.10),fluid=('fluid',0,-.06),ctrl=('control',0,-.10),watch=('watch',0,-.10),most=('most',0,-.10),heal=('heal',0,-.05),doc=('but cola',0,-.10),today=('today',0,-.05),party=('the throat had',0,-.10),weeks=('two weeks later',0,-.08),kid=('the kidney got',0,-.08),bill=('bill',0,-.08)),tail=1.0)
c=C;AMB=(230,150,40);VIO=(150,70,210);TEAL=(30,160,140);CYA=(50,150,210)
def LB(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):label(v,t,a,b,s1,s2,26,(366 if s2 else 390) if y is None else y,ptr,acc)
def k1(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
def C3(t):return k1(t,[(0,1),(c['att'],1),(c['lumps'],.72),(c['red'],.50),(c['less'],.40),(c['press'],.30),(c['one'],.28),(c['low']+.3,.13),(c['most'],.13),(c['doc'],.92)])
def BP(t):return k1(t,[(0,.22),(c['swell'],.24),(c['less'],.34),(c['press'],.50),(c['climb']+.3,.86),(c['ctrl'],.84),(c['watch'],.42),(c['most'],.38),(c['doc'],.26)])
def blink(t,a,b,per=2.3):return b if (t%per)<.11 else a
LOOP=DUR-.44
def frame(t):
    t=float(t);cutl=['his','two','why','strep','body','but','germ','stuck','imm','swell','red','urine','brown','less','eyes','press','uti','nogerm','anti','look','one','used','recent','salt','ctrl','watch','most','doc','party','weeks','kid']
    if t<c['his'] or t>=LOOP:                                    # the cup turns brown before anyone speaks
        q=t if t<c['his'] else t-DUR
        if q<0:                                                  # a fresh cup is set down: back to the first frame
            drop=lp(-150,0,cl((q+.44)/.20)**1.8);bounce=-9*abs(math.sin(max(0,q+.24)*22))*math.exp(-max(0,q+.24)*14);im=hookroom(0+q,'d0',mix=0.,cups=(150,362+drop+bounce,112));v,p=vw(im,150,240,1.14)
        else:
            m=ss(q,.06,.42);im=hookroom(q,'d0' if q<.55 else 'd1',mix=m);sx,sy=shake(q-.07,3);v,p=vw(im,150+sx,lp(240,250,ss(q,0,.86))+sy,lp(1.14,1.30,ss(q,0,.9)));LB(v,t,.05,c['his']-.02,"HE'S SEVEN",'')
    elif t<c['two']:                                             # the throat: red once, calm now
        a=c['his'];k=ss(t,a+.30,c['healed']+.12);im=TH_['r'+str(int(t*2.4)%3)].copy();b=TH_['c'+str(int(t*2.4)%3)];m=TL[:H,:W]<k;im[m]=b[m];v,p=vw(im,*keys(t,[(a,(150,250,1.75)),(c['two'],(150,250,1.18))]));tick(v,205,96,t-c['healed']-.12,1.7);LB(v,t,a+.04,c['two']-.03,'HIS SORE THROAT','HEALED',GRN)
    elif t<c['why']:
        a=c['two'];im=hookroom(t,blink(t,'s0','sb'),dy=-10,mix=0.,cups=(400,362,112));v,p=vw(im,*keys(t,[(a,(150,230,1.14)),(c['why'],(150,236,1.22))]));calendar(v,int(1+13.9*ss(t,a+.02,a+.85)),y=30);LB(v,t,a+.04,c['why']-.04,'TWO WEEKS AGO','',GRN)
    elif t<c['strep']:
        a,b=c['why'],c['cola'];im=hookroom(t,blink(t,'u0' if t<b else 'd0','ub' if t<b else 'db'),cups=(lp(150,96,ss(t,b-.22,b+.02)),362,112),cola=ss(t,b-.22,b+.05));v,p=vw(im,*keys(t,[(a,(150,236,1.14)),(b-.2,(150,244,1.22)),(b+.15,(162,290,1.14)),(c['strep'],(164,294,1.20))]));LB(v,t,a+.04,c['strep']-.04,'WHY IS HIS URINE','LIKE COLA?')
        if t>b+.02 and int(t*7)%2:edge(v,(224,40,50))
    elif t<c['body']:                                            # rewind: strep in chains on red tonsils
        a=c['strep'];im=throat(t,1);k=ss(t,a,a+.3)
        for i,(x,y,n,r) in enumerate(((66,238,6,.5),(236,232,6,-.6),(104,306,5,.1),(206,318,6,-.2),(150,268,5,.3))):chain(im,x+3*math.sin(t*3+i),y+2*math.cos(t*4+i),n,20,t*1.6,i*1.9,r)
        v,p=vw(im,*keys(t,[(a,(150,246,1.16)),(c['body'],(128,262,1.42))]));calendar(v,int(14-13.5*ss(t,a,a+.42)),y=24);LB(v,t,a+.04,c['body']-.04,'THAT WAS STREP','',VIO)
    elif t<c['but']:
        a,b=c['body'],c['won'];k=ss(t,a+.05,b-.05);im=fight(t,k,max(0,t-b));sx,sy=shake(t-b,7);v,p=vw(im,150+sx,lp(232,244,k)+sy,lp(1.13,1.24,k))
        if b<=t<b+.06:v[:]=255-(255-v)//4
        tick(v,206,70,t-b-.10,1.7);LB(v,t,a+.05,b-.03,'HIS BODY','FOUGHT IT',CYA);LB(v,t,b+.0,c['but']-.03,'AND WON','',GRN)
    elif t<c['germ']:
        a=c['but'];im=stream(t);v,p=vw(im,*keys(t,[(a,(150,250,1.30)),(c['germ'],(160,250,1.14))]));LB(v,t,a+.04,c['germ']+9,'BUT SMALL PIECES','OF THE GERM',VIO)
    elif t<c['stuck']:
        a=c['germ'];k=ss(t,a-.02,c['stuck']-.02);im=ghost(t,.25+.75*k,thr=1-k);v,p=vw(im,*keys(t,[(a,(150,252,1.3)),(c['stuck'],(150,310,2.5))]));LB(v,t,c['but']+.04,c['stuck']-.03,'BUT SMALL PIECES','OF THE GERM',VIO)
    elif t<c['imm']:
        a,b=c['stuck'],c['filt'];im=filt(t,0.,0.,ss(t,a+.05,b+.1));r=np.random.default_rng(4);P=FI['fr'][0]['lp']
        for j in range(len(P)):
            q=cl((t-a-j*.03)/.45)
            if 0<q<1:s_=along(AF,q*.95);w=ss(q,.6,1);germ(im,lp(s_[0],P[j][0],w),lp(s_[1],P[j][1],w),14)
        v,p=vw(im,*keys(t,[(a,(180,255,1.0)),(b,(178,262,1.18)),(c['imm'],(176,264,1.42))]));LB(v,t,a+.04,c['imm']-.04,'STUCK IN HIS',"KIDNEY'S FILTER",VIO)
    elif t<c['swell']:                                           # on the wall itself
        a,b,l=c['imm'],c['att'],c['lumps'];cr=ss(t,a-.4,a+.3);sk=ss(t,a+.1,b-.2);ld=ss(t,b-.05,c['wall']+.35);h=.12*ss(t,b,c['wall'])+.66*ss(t,l-.10,l+.72);im=wall(t,h,0.,0.,sk,ld,0.,1-.45*ld,1.);v,p=vw(im,*keys(t,[(a,(150,190,1.14)),(b-.05,(150,196,1.2)),(b+.35,(146,232,1.62)),(l-.05,(146,238,1.72)),(l+.4,(150,246,1.36)),(c['swell'],(150,246,1.42))]))
        LB(v,t,a+.05,b-.03,'HIS IMMUNE SYSTEM','CAME LOOKING',CYA);LB(v,t,b+.02,l-.03,'IT ATTACKED THEM','ON THE WALL',CYA);LB(v,t,l+.02,c['swell']-.03,'LUMPS','BUILT UP',AMB);hud(v,t,C3(t),BP(t))
    elif t<c['red']:                                             # the whole filter swells and gives
        a,b=c['swell'],c['leak'];k=ss(t,a+.12,b-.15);im=filt(t,k,1.,1.,run=1-.35*k,br=.30*ss(t,b,c['red']),leak=ss(t,b,b+.5));g=.03*math.sin(t*9)*k;v,p=vw(im,*keys(t,[(a,(176,262,1.22)),(b-.05,(176,264,1.42+g)),(b+.35,(172,350,1.42)),(c['red'],(172,360,1.46))]))
        LB(v,t,a+.05,b-.03,'THE FILTER','SWELLED',AMB);LB(v,t,b+.02,c['red']-.03,'IT BEGAN','TO LEAK');hud(v,t,C3(t),BP(t))
    elif t<c['urine']:                                           # red cells squeeze through the gaps
        a=c['red'];u=ss(t,a,c['urine']);im=wall(t,.8,ss(t,a-.05,a+.25),.45*u,0,1.,1.,.45);v,p=vw(im,*keys(t,[(a,(150,214,1.16)),(c['thru'],(146,240,1.5)),(c['urine'],(146,266,1.6))]));LB(v,t,a+.05,c['urine']-.03,'RED CELLS','SQUEEZE THROUGH');hud(v,t,C3(t),BP(t))
    elif t<c['brown']:
        a=c['urine'];im=filt(t,1.,1.,1.,run=.7,br=.30+.75*ss(t,a,c['brown']),leak=1.);v,p=vw(im,*keys(t,[(a,(172,400,1.42)),(c['brown'],(140,470,1.5))]));LB(v,t,a+.05,c['less']-.04,'THE URINE','TURNS BROWN',(150,80,30));hud(v,t,C3(t),BP(t))
    elif t<c['less']:                                            # what he finds afterwards
        a=c['brown'];im=SKY.copy();f=np.array([1.,.95,.86]);k=Y>300;im[k]=rp(.52+.05*N2-.0008*(Y-300)-.10*((np.floor(X/36+Y/90)+np.floor(Y/36))%2),hx('4a5a78 6a7c9c 8c9ebc b0c0d6 d0dcea eaf2f8'))[k];d=PR['wc'];m=d['m'];a_=d['im'].copy();w_=d['pid']==2;q=ss(t,a,a+.30);yy,xx=np.mgrid[0:520,0:300];n=.5+.05*np.sin(xx*.35+t*6)+.05*np.sin(yy*.6-t*5)+.10*np.exp(-((xx-120)**2+(yy-300)**2)/900);co=rp(n,COLA);pa=rp(n+.2,PALE);R=np.hypot(xx-150,(yy-292)*1.4);a_[w_]=np.where((R<130*q)[...,None],co,pa)[w_]
        hl=w_&(np.abs(R-(20+(t*50)%60))<1.6);a_[hl]=(170,100,56) if q>.8 else (255,250,214);shadow(im,160,410,120,60,.7);im[m]=a_[m];v,p=vw(im,*keys(t,[(a,(150,236,1.14)),(c['less'],(150,262,1.45))]));LB(v,t,c['urine']+.05,c['less']-.04,'THE URINE','TURNS BROWN',(150,80,30));hud(v,t,C3(t),BP(t))
    elif t<c['eyes']:                                            # the water stays in
        a=c['less'];k=ss(t,a+.1,c['eyes']+.1);im=ghost(t,0,k);
        for (kx,ky),s in zip(GH_['kc'],(1,-1)):
            for j in range(4):
                u=(t*(1.1-.7*k)+j/4)%1
                if j<4-3*k:x,y=int(kx-s*10-s*4*u),int(ky+24+92*u);cv2.circle(im,(x,y),4,(60,40,10),-1);cv2.circle(im,(x,y),3,(236,190,80),-1);im[y-1,x-1]=(255,250,210)
        v,p=vw(im,*keys(t,[(a,(150,330,1.75)),(a+.5,(150,320,1.6)),(c['eyes'],(150,250,1.3))]));LB(v,t,a+.05,c['eyes']-.04,'LESS WATER','GETS OUT',CYA);hud(v,t,C3(t),BP(t))
    elif t<c['press']:
        a=c['eyes'];k=ss(t,a-.05,a+.75);n='p%d'%int(round(4*k));n='b1' if k>.9 and (t%1.5)<.12 else n;im=MORN.copy();rays(im,t);paste(im,FC[n],0,26+1.5*math.sin(t*2));v,p=vw(im,*keys(t,[(a,(150,236,1.13)),(a+.7,(150,290,1.30)),(c['press'],(150,296,1.42))]));LB(v,t,a+.05,c['press']-.04,'PUFFY EYES','IN THE MORNING')
    elif t<c['uti']:
        a=c['press'];im=CL['bg'].copy();g=blink(t,'g0','gb',1.7);paste(im,CL['w0']);paste(im,CL[g]);v,p=vw(im,*keys(t,[(a,(105,300,1.6)),(c['uti'],(112,330,1.9))]));x,y=p(*CL['cuffp']);P=[np.array([(x+4,y+8),(x+36,y+30),(x+20,y-60),(190,170)],np.int32)]
        q=bez([(x+4,y+6),(x+70,y+70),(250,y-20),(206,150)],20).astype(np.int32);cv2.polylines(v,[q],False,(16,16,30),6);cv2.polylines(v,[q],False,(70,84,120),3);dial(v,190,104,62,BP(t),t);LB(v,t,a+.05,c['uti']-.04,'HIS PRESSURE','CLIMBS')
        if t>c['climb'] and int(t*7)%2:edge(v,(224,40,50))
    elif t<c['anti']:                                            # the tempting answer
        a,b,x_=c['uti'],c['nogerm'],c['kill']
        if t<b:im=hookroom(t,blink(t,'u0','ub'),cups=(150,362,112));v,p=vw(im,*keys(t,[(a,(150,280,1.3)),(b,(150,290,1.42))]));y=60
        else:im=scope(t);v,p=vw(im,150+7*math.sin(t*1.6),238+5*math.cos(t*1.9),1.10);y=26
        bx=card(v,t-a-.03,'A URINE','INFECTION?',60 if t<b else int(lp(60,26,ss(t,b,b+.12))))
        if t>x_-.45:cross(v,t-x_+.45,*bx)
        LB(v,t,b+.05,c['anti']-.03,'NO GERM IN THERE','TO KILL',GRN)
    elif t<c['look']:                                            # the capsule bounces off
        a=c['anti'];im=filt(t,1.,1.,1.,run=.6,br=1.05,leak=.8);v,p=vw(im,178,262,1.22+.02*math.sin(t*2))
        for t0,s,yy in((a+.12,-1,208),(a+1.0,1,236)):
            q=t-t0
            if 0<q<1.05:
                hit=.26;tx=135+s*88
                if q<hit:x,y=lp(135+s*230,tx,q/hit),lp(yy-120,yy,(q/hit)**1.3);st(v,PR['cap'][int(q*18)%5],x,y,.8,line=INK)
                else:w=q-hit;x,y=tx+s*150*w,yy-150*w+420*w*w;st(v,PR['cap'][int(w*14)%5],x,y,.8,line=INK)
                if hit<=q<hit+.16:w=q-hit;cv2.ellipse(v,(int(tx-s*34),yy),(int(12+190*w),int(20+260*w)),0,0,360,(200,244,255),2)
        LB(v,t,a+.05,c['look']-.04,"ANTIBIOTICS DON'T",'CHANGE ITS COURSE',CYA);hud(v,t,C3(t),BP(t))
    elif t<c['one']:
        a=c['look'];im=SKY.copy();y=lp(-230,232,ss(t,a-.22,a+.14));shadow(im,168,y+190,60,16,.5);r=5*math.sin(t*2.4);st(im,PR['tube'],150,y,1.,rot=r,line=INK);b=np.random.default_rng(2)
        for j in range(16):q=(t*.35+j/16)%1;x=150+(j*37%50-25);rbc(im,x+math.sin(math.radians(r))*100*(q-.4),y-40+190*(1-q)*.98,j+int(t*3),18,al=.8) if y>200 else None
        v,p=vw(im,*keys(t,[(a,(150,240,1.14)),(c['one']-.2,(150,256,1.26)),(c['one'],(150,280,2.0))]));LB(v,t,a+.05,c['one']-.04,'LOOK IN THE BLOOD','INSTEAD')
    elif t<c['used']:                                            # C3: big slots running dry
        a,l=c['one'],c['low'];im=VES.copy();q=ss(t,l-.45,l+.30)
        for j in range(12):x=(j*61+t*(120+j*7%40))%380-40;yy=130+(j*83)%240;rbc(im,x,yy,j+int(t*4),38)
        for j in range(30):
            if j>=30-25*q:continue
            x=(j*47+t*(95+j*11%40))%360-30;yy=120+(j*67)%262+5*math.sin(t*4+j);halo(im,x,yy,15,(255,230,120),.35);c3(im,x,yy,j+int(t*4),18)
        v,p=vw(im,*keys(t,[(a,(150,250,1.14)),(c['used'],(150,250,1.24))]))
        x0,y0,w,h=16,30,238,72;v[y0+5:y0+h+5,x0+5:x0+w+5]=(v[y0+5:y0+h+5,x0+5:x0+w+5]*.4).astype(np.uint8);v[y0-2:y0+h+2,x0-2:x0+w+2]=(14,8,20);v[y0:y0+h,x0:x0+w]=(38,16,42);v[y0:y0+2,x0:x0+w]=(230,180,70);txt(v,(x0+10,y0+36),'C3',VT(48),(255,232,140),'lm');n=lp(7,1,q)
        for i in range(7):
            cx=x0+78+i*23;cv2.circle(v,(cx,y0+36),11,(14,6,18),-1);cv2.circle(v,(cx,y0+36),9,(66,40,62),-1)
            if n>i+.05:st(v,PR['c3'][18][(i+int(t*3))%4],cx,y0+36,1.1*min(1,n-i))
        if q>.8 and int(t*7)%2:cv2.rectangle(v,(x0-1,y0-1),(x0+w,y0+h),(255,90,80),3)
        LB(v,t,a+.05,l-.03,'ONE DEFENCE','PROTEIN: C3',AMB);LB(v,t,l+.0,c['used']-.03,'IS LOW','')
    elif t<c['recent']:
        a=c['used'];im=wall(t,.85,.0,.8,0,1.,0.,.25-.2*ss(t,a,a+.8));k=ss(t,a,c['fight'])
        for j in range(9):q=cl((t-a-.05-j*.10)/.30);hxp=HXP[j%4];(c3(im,lp(hxp-60,hxp,q),lp(80,262,q*q),j+int(t*9),18),halo(im,hxp,262,26,(255,230,120),.7*(q>.85))) if 0<q<1 else None
        v,p=vw(im,*keys(t,[(a,(140,216,1.3)),(c['recent'],(140,250,1.72))]));LB(v,t,a+.05,c['recent']-.03,'USED UP','IN THE FIGHT',AMB);hud(v,t,C3(t),BP(t))
    elif t<c['salt']:                                            # two clues, one answer
        a,b,d=c['recent'],c['andlow'],c['ans'];im=filt(t,1.,1.,1.,run=.6,br=1.05,leak=.8);v,p=vw(im,178,280,lp(1.0,1.12,ss(t,a,c['salt'])));v[:]=dclip(v*np.array([.42,.40,.50]));j=ss(t,d-.02,d+.18);y1,y2=int(lp(40,66,j)),int(lp(214,176,j))
        x,y,w,h=cardp(v,t-a-.02,y1)
        if t>a+.12:chain(v,x+118,y+34,7,30,t*.7,0,0,curl=.18);txt(v,(x+w//2,y+80),'RECENT STREP',VT(32),(40,24,60),'mm')
        if t>b-.02:
            x,y,w,h=cardp(v,t-b,y2);
            if t>b+.12:
                for i in range(7):cx=x+34+i*28;cv2.circle(v,(cx,y+34),11,(150,130,140),-1);cv2.circle(v,(cx,y+34),9,(222,208,200),-1)
                st(v,PR['c3'][18][int(t*3)%4],x+34,y+34,1.1);txt(v,(x+w//2,y+80),'LOW C3',VT(32),(150,24,40),'mm')
        if t>b-.02 and j<.5:cv2.rectangle(v,(127,168),(143,196),(24,18,40),-1) if False else (cv2.line(v,(135,166),(135,194),(24,18,40),12),cv2.line(v,(121,180),(149,180),(24,18,40),12),cv2.line(v,(135,166),(135,194),(255,226,96),6),cv2.line(v,(121,180),(149,180),(255,226,96),6))
        if j>0:tick(v,135,326,t-d-.10,2.4)
        LB(v,t,a+.05,b-.03,'RECENT STREP','',VIO) if False else None
        LB(v,t,d+.05,c['salt']-.03,'YOU HAVE','YOUR ANSWER',GRN)
    elif t<c['ctrl']:                                            # less salt, less fluid
        a,b=c['salt'],c['fluid'];im=CTR.copy();q1,q2=ss(t,a+.35,a+.85),ss(t,b,b+.4);s1,s2=lp(1,.58,q1),lp(1,.56,q2);shadow(im,98,366,60*s1,16,.6);st(im,PR['shaker'],92,364-118*s1,s1*.95,rot=3*math.sin(t*5)*(1-q1));shadow(im,220,366,56*s2,15,.6);waterglass(im,214,364,s2*100,t)
        v,p=vw(im,150,278,1.13)
        for x,q in((92,q1),(214,q2)):
            if q>0:X0,Y0=p(x,84+30*q);arrow(v,X0,Y0+4*math.sin(t*10),math.pi/2,1.7,(255,226,96))
        LB(v,t,a+.05,c['ctrl']-.03,'GO EASY ON','SALT AND FLUID',CYA)
    elif t<c['watch']:
        a=c['ctrl'];im=CL['bg'].copy();paste(im,CL['w0' if int(t*3)%2 else 'w1']);paste(im,CL['g1']);v,p=vw(im,*keys(t,[(a,(120,290,1.35)),(c['watch'],(124,296,1.45))]));x,y=p(*CL['cuffp']);q=bez([(x+4,y+6),(x+70,y+60),(236,y-10),(200,136)],20).astype(np.int32);cv2.polylines(v,[q],False,(16,16,30),6);cv2.polylines(v,[q],False,(70,84,120),3);dial(v,190,88,54,BP(t),t);LB(v,t,a+.05,c['watch']-.03,'CONTROL','THE PRESSURE',GRN)
    elif t<c['most']:
        a=c['watch'];im=GB.copy();q=dict(im=KC['im'],m=KC['m'],o=(6,60));shadow(im,160,270,150,190,.5);paste(im,q);v,p=vw(im,*keys(t,[(a,(144,250,1.02)),(c['most'],(146,250,1.10))]));yy=int(60+300*(.5-.5*math.cos((t-a)*5)));k=TL[yy-10:yy+11,20:250]<.35;v[yy-10:yy+11,20:250][k]=(120,255,220);v[yy-1:yy+2,20:250]=(230,255,250);LB(v,t,a+.05,c['most']-.03,'WATCH','THE KIDNEYS',GRN)
    elif t<c['doc']:                                             # lumps fade, the bar fills, urine clears
        a=c['most'];k=ss(t,a+.05,c['doc']-.20);im=filt(t,1-k,1.,1-k,run=.5+.5*k,br=1.05*(1-k),leak=.8*(1-ss(k,0,.5)));v,p=vw(im,*keys(t,[(a,(176,300,1.05)),(c['doc'],(176,290,1.2))]));LB(v,t,a+.05,c['doc']-.03,'MOST CHILDREN','HEAL',GRN);hud(v,t,C3(t),BP(t));tick(v,230,100,t-c['heal']-.05,1.5)
    elif t<c['party']:
        a,b=c['doc'],c['today'];im=CL['bg'].copy();paste(im,CL['w%d'%(int(t*2.4)%2)]);paste(im,CL[blink(t,'g0','gb',1.9)]);cup(im,176,447-6,44,1.,t);v,p=vw(im,*keys(t,[(a,(165,390,1.95)),(a+.55,(150,290,1.18)),(c['party'],(150,280,1.13))]));LB(v,t,a+.05,b-.60,'COLA URINE?','',(150,80,30),36);LB(v,t,b-.57,c['party']-.03,'NEEDS A','DOCTOR TODAY',RED,36)
        if t>b-.55 and int(t*7)%2:edge(v,(224,40,50))
    elif t<c['weeks']:
        a=c['party'];im=throat(t,1);bunting(im,t,ss(t,a-.1,a+.2),104)
        for i,(x,y) in enumerate(((66,250),(234,246),(150,322),(92,346),(212,348))):chain(im,x,y-10*abs(math.sin(t*9+i)),5,20,t*2,i,.0,hat=True)
        confetti(im,t);v,p=vw(im,*keys(t,[(a,(150,240,1.3)),(c['weeks'],(150,244,1.14))]));LB(v,t,a+.05,c['weeks']-.03,'THE THROAT','HAD THE PARTY',AMB)
    elif t<c['kid']:
        a=c['weeks'];im=hookroom(t,blink(t,'s1','sb'),dy=-10,mix=0.,cups=(400,362,112));v,p=vw(im,150,230,1.16);calendar(v,int(1+13.9*ss(t,a,c['kid']-.12)),y=30);LB(v,t,a+.04,c['kid']-.03,'TWO WEEKS LATER','',AMB)
    else:                                                        # the bill arrives
        a,b=c['kid'],c['bill'];h=lp(0,196,ss(t,a+.05,b+.10));im=WINE.copy();sx,sy=shake(t-b,5);w=1+.02*math.sin(t*8);paste(im,dict(KID,o=(0,34)),tint=(1.05,)*3);v,p=vw(im,164+sx,262+sy,1.16);bill(v,135,18,h,t);LB(v,t,a+.05,LOOP-.03,'THE KIDNEY','GOT THE BILL')
        if t>b and int(t*7)%2:edge(v,(224,40,50))
    return cuts(v,t,C,cutl+[LOOP])
def waterglass(im,cx,by,s,t):
    """plain water: the cup drawing with its juice swapped for blue"""
    o=im.copy();cup(o,cx,by,s,0.,t,.80,'glass');ch=(o.astype(int)-im).any(-1)&((o[...,0].astype(int)-o[...,2])>25);g=(o@np.array([.35,.5,.15]))/255.;o[ch]=rp(g*.95,hx('1a5a90 2f86bc 58b0dc 90d2f0 c6ecfa f2fcff'))[ch];im[:]=o
if __name__=='__main__':main('latebill',frame,DUR,sys.argv)
