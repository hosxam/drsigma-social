"""She slept on the beach. Sun breaks skin cells, her own antibodies attack the pieces. The alarm is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sunpieces']
from scen import *
C,DUR=cues('sunpieces',dict(days=('days later',0,-.08),fing=('and her fingers',0,-.05),how=('how did',0,-.08),start=('start in',0,-.10),light=('strong light',0,-.08),some=('and some',0,-.06),die=('of them die',0,-.05),pieces=('pieces from',0,-.10),outside=('on the outside',0,-.05),most=('in most',0,-.10),crew=('a clean up',0,-.05),but=('but she',0,-.08),anti=('antibodies',0,-.05),so=('so they',0,-.08),clump=('they clump',0,-.06),fire=('and the skin',0,-.06),spread=('in some',0,-.10),joints=('joints',1,-.10),kid=('kidneys',0,-.10),lung=('the lining',0,-.10),lupus=('this is',0,-.10),only=('so is',0,-.10),look=('look beside',0,-.10),red=('the red',0,-.06),fly=('like a',0,-.05),creases=('but the creases',0,-.08),sore=('add sore',0,-.10),mouth=('or mouth',0,-.10),stop=('and stop',0,-.10),test=('test her',0,-.10),neg=('negative',0,-.06),pos=('positive',0,-.10),urine=('and check',0,-.08),sun=('then sunscreen',0,-.10),hcq=('and hydroxychloroquine',0,-.10),almost=('for almost',0,-.05),fewer=('it means',0,-.10),longer=('and longer',0,-.10),lit=('the sun only',0,-.10),match=('lit the',0,0),own=('her own',0,-.10),fuel=('were the',0,-.04)),tail=1.3)
c=C;TIP=.26;END=c['fuel']+.85
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.05):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
I=lambda t,ks:float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
AL=[(0,.05),(c['anti'],.06),(c['so'],.16),(c['clump'],.34),(c['fire'],.50),(c['spread'],.68),(c['joints'],.76),(c['kid'],.86),(c['lung'],.93),(c['lupus'],1.),(c['sun'],1.),(c['sun']+.7,.80),(c['almost'],.72),(c['fewer'],.55),(c['longer'],.22),(c['lit'],.08)]
val=lambda t:I(t,AL)
FB={n:p2s('big',CXF+x,y) for n,(x,y) in dict(cl=(.0265,.7155),cr=(-.0265,.7155),ckl=(.042,.737),ckr=(-.042,.737),nose=(0,.7475),mouth=(0,.6985)).items()}
def frame(t):
    t=float(t);m=False
    if t<c['days'] or t>=END:                                # the umbrella tips; at the end it goes up again, wobbles
        if t<c['days']:q=(lambda u:u*u*(3-2*u) if u<1 else 1+.03*math.sin((u-1)*9)*math.exp(-(u-1)*3))(cl((t-TIP)/.42,0,9));wob=.5*math.sin(t*20)*(t<TIP)*min(1,t/.1);v,p=view(beachtop(t,q,wob),*keys(t,[(0,(150,250,1.10)),(TIP,(150,250,1.10)),(TIP+.5,(150,240,1.20)),(c['days'],(150,222,1.42))]));L_(v,t,.62,'days','SHE FELL ASLEEP','ON THE BEACH',None,OR)
        else:e=t-END;q=1-ss(e,.06,.62);wob=.9*math.sin(e*13)*math.exp(-max(0,e-.6)*2.4)*(e>.55);w=1-ss(t,DUR-.12,DUR);v,p=view(beachtop(t,q,wob*w),150,250,lp(1.16,1.10,ss(e,0,.8)))
    elif t<c['start']:
        a=c['days'];f=c['fing'];h=c['how'];r=ss(t,a+.15,c['fing']-.5)
        if t<h:
            im=portrait(t,'near','room',rash=r,worry=.35,gaze=(0,-.05 if t<f else -.34),eye=.95 if t<f else .8);J=[]
            if t>f-.1:J=hands(im,t,lp(530,292,ss(t,f-.1,f+.28)),1 if t<f+.5 else 2);ache(im,J,t,ss(t,f+.35,f+.6),7)
            v,p=view(im,*keys(t,[(a,(150,178,1.55)),(f-.1,(150,190,1.42)),(f+.25,(150,232,1.10)),(h,(150,236,1.12))]));L_(v,t,'days','fing','DAYS LATER','HER CHEEKS ARE RED',None,RED);L_(v,t,'fing','how','AND HER FINGERS','ACHE',None,RED,24)
        else:
            im,P=bighand(t,1);g=ss(t,h+.1,h+.9);glow(im,150,-10,330,.5*g,(255,220,120),.5);ache(im,P,t,g,13);v,p=view(im,*keys(t,[(h,(150,280,1.12)),(c['start'],(140,226,1.42))]));L_(v,t,'how','start','HOW DID THE SUN','GET IN HER JOINTS?',None,OR)
    elif t<c['some']:                                        # through her cheek into the skin
        a=c['start'];i=a+.42;l=c['light'];im2=section(t,ss(t,l-.1,l+.25),.30*ss(t,l+.55,c['some']));kk=keys(t,[(i,(150,250,1.9)),(l,(150,262,1.12)),(l+.5,(150,250,1.14)),(c['some'],(150,230,1.42))]);v2,p=view(im2,*kk)
        if t<i+.45:
            x,y=FB['ckr'];v,p1=view(portrait(t,'big','room',rash=1.,worry=.2),*keys(t,[(a,(150,250,1.12)),(i+.3,(x+8,y,2.6))]));
            if t>i:iris(v,p1(x,y),340*ss(t,i,i+.45),v2)
        else:v=v2
        L_(v,t,'start','light','START IN THE SKIN','',None,BLU);L_(v,t,'light','some','STRONG LIGHT','DAMAGES CELLS',p(150,186) if t>l+.35 else None,OR)
    elif t<c['most']:
        a=c['some'];pc=c['pieces'];q=I(t,[(a,.10),(c['die'],.24),(c['die']+.55,.50),(pc,.60),(c['outside'],.92),(c['most'],1.)]);v,p=view(onecell(t,q,1-ss(t,a+.3,pc)),*keys(t,[(a,(150,250,1.2)),(c['die'],(150,250,1.5)),(pc,(150,250,1.24)),(c['most'],(150,252,1.42))]));L_(v,t,'some','pieces','SOME OF THEM','DIE',None,RED);L_(v,t,'pieces','outside','PIECES FROM','THE INSIDE',p(150,252),VI);L_(v,t,'outside','most','END UP ON','THE OUTSIDE',p(150,252),VI)
    elif t<c['so']:
        a=c['most'];b=c['but'];an=c['anti'];e=c['so'];v,p=view(crew(t,cl((t-a-.05)/(b+.1-a-.05)),ss(t,b-.75,b-.05)),*keys(t,[(a,(150,262,1.12)),(b,(150,250,1.2))]))
        if t>b-.05:                                          # her panel pushes in from below, then takes the frame
            u=ss(t,b-.05,b+.22);z=ss(t,an+.45,an+.8);y=int(lp(lp(VH,VH//2,u),0,z));h2,_=view(attack(t,ss(t,b+.2,an+.4)),150,260,lp(1.2,1.12,z));v[y:]=h2[y:] if z>0 else h2[y-VH//2 if u>=1 else 0:][:VH-y] if u>=1 else h2[:VH-y]
            if y>0:v[max(0,y-3):y+3]=(20,8,28);v[max(0,y-1):y+1]=(255,214,110)
            if u>.9 and z<.05:
                for yy,s_,cc in((30,'MOST PEOPLE',(134,230,190)),(VH//2+14,'HER SKIN',(255,206,110))):w_=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s_,font=VT(32)))+14;v[yy:yy+30,14:14+w_]=(20,10,34);v[yy:yy+30,14:17]=cc;txt(v,(23,yy+15),s_,VT(32),cc,'lm')
        L_(v,t,'most','crew','IN MOST PEOPLE','',None,GR);L_(v,t,'crew','but','A CLEAN UP CREW','SWEEPS THEM UP',None,GR);L_(v,t,'anti','so','SHE HAS ANTIBODIES','AGAINST THEM',None,GOLD);m=t>an+.8 and .06
    elif t<c['fire']:
        a=c['so'];k=c['clump'];v,p=view(attack(t,1.,ss(t,a-.05,k-.1),ss(t,k-.05,c['fire']),.55*ss(t,k,c['fire']+.1)),*keys(t,[(a,(150,262,1.12)),(k-.2,(110,170,1.75)),(k+.1,(150,260,1.2)),(c['fire'],(150,262,1.12))]));L_(v,t,'so','clump','THEY GRAB ON','',None,GOLD);L_(v,t,'clump','fire','THEY CLUMP','',None,GOLD);m=1
    elif t<c['spread']:
        a=c['fire'];v,p=view(section(t,0,1.,I(t,[(a,.15),(a+.55,.8),(c['spread'],1.)])),*keys(t,[(a,(150,250,1.42)),(c['spread'],(150,220,1.12))]));L_(v,t,'fire','spread','THE SKIN','CATCHES FIRE',None,RED);m=1
    elif t<c['joints']:
        a=c['spread'];v,p=viewL(ghost(t,cl((t-a-.15)/(c['joints']-a+.3))),*keys(t,[(a,(180,150,1.9)),(a+.5,(180,170,1.6)),(c['joints']-.2,(180,286,.80)),(c['joints'],(180,286,.80))]));L_(v,t,'spread','joints','IN SOME PEOPLE','THE ALARM SPREADS',None,RED);m=1
    elif t<c['kid']:
        a=c['joints'];im,P=bighand(t,1);ache(im,P,t,ss(t,a,a+.2),14);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(c['kid'],(146,220,1.36))]));L_(v,t,'joints','kid','JOINTS','',None,RED);m=1
    elif t<c['lung']:
        a=c['kid'];v,p=view(kidneys(t,ss(t,a-.1,a+.5)),*keys(t,[(a,(150,270,1.14)),(c['lung'],(150,270,1.24))]));L_(v,t,'kid','lung','KIDNEYS','',None,RED);m=1
    elif t<c['lupus']:
        a=c['lung'];v,p=view(lungs(t,ss(t,a,a+.7)),*keys(t,[(a,(150,266,1.12)),(c['lupus'],(150,262,1.16))]));L_(v,t,'lung','lupus','THE LINING','OF THE LUNGS',None,RED);m=1
    elif t<c['only']:
        a=c['lupus'];v,p=viewL(ghost(t,1.,1.),*keys(t,[(a,(180,286,.80)),(c['only'],(180,280,.92))]));L_(v,t,'lupus','only','THIS IS LUPUS','',None,RED);m=1
    elif t<c['sore']:
        a=c['only'];l=c['look'];r=c['red'];f=c['fly'];k=c['creases']
        im=portrait(t,'big' if t>=l else 'near','room',rash=1.,worry=.3,crease=ss(t,k,k+.3),gaze=(0,-.03),dy=-6,blink=False)
        mx=(FB['cl'][0]+FB['cr'][0])/2;v,p=view(im,*keys(t,[(a,(150,236,1.14)),(l-.02,(150,226,1.22)),(l,(150,250,1.12)),(l+.5,(mx+34,FB['cl'][1]-10,1.9)),(r-.05,(mx+34,FB['cl'][1]-10,1.9)),(r+.3,(150,226,1.14)),(k,(150,222,1.2)),(k+.35,(mx,FB['cl'][1]-6,1.75)),(c['sore'],(mx,FB['cl'][1]-6,1.8))]))
        if t<l:card(v,t-a-.35,"IT'S ONLY",'SUNBURN?',306) if t>a+.35 else None
        elif t<r:
            x,y=p(FB['cl'][0],FB['cl'][1]-6);ring(v,x,y,30+3*math.sin(t*5),(150,255,236),2)
        elif t<k:                                            # trace the butterfly
            q=(FC['big']['rash']>.5).astype(np.uint8);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((7,7)));cs,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);by=-6+int(round(1.2*math.sin(t*2)));o=ss(t,f-.05,f+.5)
            DOT=[]
            for cn in cs:
                if len(cn)<60:continue
                cn=cn[:,0];n=int(len(cn)*o)
                for i in range(0,n,4):
                    if ((i//4+int(t*7))%4)<3:x,y=p(cn[i][0],cn[i][1]+by);cv2.circle(v,(x,y),3,(90,20,34),-1);DOT.append((x,y)) #max(0,y-1):y+2,max(0,x-1):x+2]=(255,244,170)
            for d_ in DOT:cv2.circle(v,d_,1,(255,248,180),-1);v[max(0,d_[1]-1):d_[1]+1,max(0,d_[0]-1):max(0,d_[0]+1)]=(255,252,220)
        else:
            by=-6+1.2*math.sin(t*2);o=ss(t,k+.15,k+.6)
            for s in(-1,1):
                pts=[p(x_,y_+by) for x_,y_ in bez([p2s_(s,j) for j in range(4)],20)];n=max(2,int(20*o));cv2.polylines(v,[np.int32(pts[:n])],False,(20,60,70),5);cv2.polylines(v,[np.int32(pts[:n])],False,(150,255,236),2)
        L_(v,t,'look','red','LOOK BESIDE','HER NOSE',None,GR);L_(v,t,'red','fly','THE RED CROSSES','BOTH CHEEKS',None,RED);L_(v,t,'fly','creases','LIKE A BUTTERFLY','',None,RED);L_(v,t,'creases','sore','BUT THE CREASES','ARE CLEAN',p(FB['cl'][0],FB['cl'][1]-4) if t>k+.5 else None,GR)
    elif t<c['mouth']:
        a=c['sore'];im=portrait(t,'near','room',rash=1.,worry=.5,gaze=(0,-.3),eye=.8);J=hands(im,t,lp(330,286,ss(t,a,a+.25)),2);ache(im,J,t,1,8);v,p=view(im,*keys(t,[(a,(150,232,1.10)),(c['mouth'],(150,240,1.14))]));L_(v,t,'sore','mouth','ADD SORE JOINTS','',None,RED,24)
    elif t<c['stop']:
        a=c['mouth'];v,p=view(palate(t,1),*keys(t,[(a,(150,270,1.12)),(c['stop'],(150,296,1.4))]));L_(v,t,'mouth','stop','OR MOUTH ULCERS','',p(ULC[0][0],ULC[0][1]) if t>a+.25 else None,RED)
    elif t<c['test']:
        a=c['stop'];v,p=view(portrait(t,'turn','room',rash=1.,worry=.15,gaze=(.05,0)),*keys(t,[(a,(150,226,1.14)),(c['test'],(150,220,1.2))]));x=card(v,t-a+.3,"IT'S ONLY",'SUNBURN',290);cross(v,t-a-.42,*x);L_(v,t,'stop','test','STOP BLAMING','THE BEACH',None,RED,34)
    elif t<c['urine']:
        a=c['test'];n=c['neg'];o=c['pos'];im=lab(t);q=cl((t-a-.1)/.9);i=int(round(q*8));prop(im,PR['tube'][i],64,452);
        if 0<q<1:drops(im,64,120,250,t,(196,40,48))
        v,p=view(im,*keys(t,[(a,(84,300,1.6)),(n-.25,(90,300,1.5)),(n+.05,(150,262,1.12)),(c['urine'],(150,262,1.14))]));slip(v,t,n,76,'NEGATIVE','',(16,128,110));slip(v,t,o,190,'POSITIVE','',(196,110,16));L_(v,t,'test','neg','TEST HER BLOOD','FOR ANA',None,RED);L_(v,t,'neg','pos','ANA NEGATIVE?','LUPUS IS UNLIKELY',None,GR);L_(v,t,'pos','urine','ANA POSITIVE?',"THAT ISN'T PROOF",None,OR)
    elif t<c['sun']:
        a=c['urine'];im=lab(t);q=cl((t-a)/.8);k=q>=1;prop(im,PR['potl'][int(cl((t-a-.8)/.2)*2)] if k else PR['pot'][int(q*6)],190,470);z=BO['kidc'];u=ss(t,a+.75,a+1.05)
        if u>0:
            kk=kidneys(t,0.);w_=np.zeros_like(im);w_[:]=kk;w_=cv2.warpAffine(kk,np.float32([[.80,0,30],[0,.80,140-.80*282]]),(W,H),flags=0);iris2(im,(150,140),84*u,w_)
        if 0<q<1:drops(im,190,150,320,t,(250,200,70))
        v,p=view(im,*keys(t,[(a,(190,330,1.5)),(a+.7,(180,300,1.3)),(a+1.05,(150,262,1.12)),(c['sun'],(150,262,1.14))]));L_(v,t,'urine','sun','CHECK HER URINE','FOR HER KIDNEYS',None,GOLD)
    elif t<c['hcq']:
        a=c['sun'];q=cl((t-a+.02)/.30);im=sunscreen(t,q);dx,dy=shake(t-a-.29,3);waves(im,t) if 0 else None;v,p=view(im,152+dx,300+dy,1.14);L_(v,t,'sun','hcq','SUNSCREEN','',None,OR);m=1
    elif t<c['fewer']:
        a=c['hcq'];b=c['almost'];im=bgd_h(t);aa,mm=PR['tabB'];y=lp(-240,92,ss(t,a,a+.32))+2*math.sin(t*2.4)
        for i in range(16):
            u=(t*.34+RR[i,2])%1;f=PR['tab'][int(t*9+i*3)%12];s=.34+.22*RR[i,3];z=np.dstack([f[0],(f[1]*255).astype(np.uint8)]);z=cv2.resize(z,None,fx=s,fy=s,interpolation=0);spr(im,z,RR[i,0]*W,u*(H+60)-30,ss(t,b-.1,b+.3))
        shadow(im,mm,25+10,y+14,.6);paste(im,aa,mm,25,y);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['fewer'],(150,246,1.22))]));long(v,t,c['hcq']+.05,b-.04);L_(v,t,'almost','fewer','ALMOST EVERYONE','WITH LUPUS',None,BLU);m=1
    elif t<c['longer']:
        a=c['fewer'];q=cl((t-a)/(c['longer']-a));im=attack(t,1.,1.,1.,.8*(1-ss(q,.0,.75)),ss(q,.15,.95));specks(im,t,ss(q,0,.4));v,p=view(im,*keys(t,[(a,(150,250,1.3)),(c['longer'],(150,262,1.12))]));L_(v,t,'fewer','longer','FEWER FLARES','',None,GR);m=1
    elif t<c['lit']:
        a=c['longer'];v,p=view(walk(t),*keys(t,[(a,(140,250,1.12)),(c['lit'],(136,214,1.3))]));L_(v,t,'longer','lit','LONGER LIVES','',None,GR);m=1
    elif t<c['own']:
        a=c['lit'];k=c['match'];v,p=view(matchhead(t,ss(t,a+.05,k),ss(t,k,k+.42)),*keys(t,[(a,(150,262,1.12)),(c['own'],(160,240,1.3))]));L_(v,t,'lit','own','THE SUN ONLY','LIT THE MATCH',None,OR)
    else:
        a=c['own'];v,p=view(campfire(t,I(t,[(a,.35),(c['fuel'],.8),(END,1.)])),*keys(t,[(a,(150,330,1.5)),(c['fuel'],(150,290,1.18)),(END,(150,280,1.12))]));L_(v,t,'own',END,'HER ANTIBODIES','WERE THE FUEL',None,RED,34)
    if m is not False and m:alarm(v,t,val(t),c['anti']+.8)
    return cuts(v,t,C,['days','how','some','most','so','fire','spread','joints','kid','lung','lupus','only','look','sore','mouth','stop','test','urine','sun','hcq','fewer','longer','lit','own'])[:]if t<END-.10 else mosaic(v,1-abs(t-END)/(.10 if t<END else .13)) if t<END+.13 else v
def iris2(im,c,r,b):
    d=np.hypot(X-c[0],Y-c[1]);im[d<r+4]=(14,20,40);im[d<r+3]=(255,214,110);k=d<r;im[k]=b[k]
p2s_=lambda s,j:PF[s][j]
PF={s:[p2s('big',*q) for q in FOLD(s)] for s in(-1,1)}
_BH=bgd('0a2a4a 10406a 185a88 2878a4 4a9cc0',9,(130,200,110))
def bgd_h(t):im=_BH.copy();dust(im,t,24,(200,236,250));return im
def long(v,t,a,b):
    """the drug name is one letter too long for a normal label, so its label runs edge to edge"""
    if not a<=t<=b:return
    s='HYDROXYCHLOROQUINE';u=ss(t,a,a+.13)*(1-ss(t,b-.1,b));h=max(3,int(36*u));w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)));x=(VW-w)//2-6;y0=374+(36-h)//2;v[y0+3:y0+h+3,x+3:x+w+15]=(14,12,20);v[y0-1:y0+h+1,x-1:x+w+13]=(18,16,24);v[y0:y0+h,x:x+w+12]=(242,236,218)
    if u>.95:n=int((t-a-.1)*52);txt(v,(x+6,y0+2),s[:n],VT(32),(22,18,30));k=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s[:n],font=VT(32)));v[y0+30:y0+32,x+6:x+6+k]=BLU
if __name__=='__main__':main('sunpieces',frame,DUR,sys.argv)
