"""Salt water raises the number and pushes the clot off: bleeding man, two litres, a torn artery."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/pinkwater']
from props import *
from kit import cues
C,DUR=cues('pinkwater',dict(two=('they run',0,.02),press=('his pressure',0,-.06),why=('why is',0,-.06),torn=('heres the',0,-.08),clot=('a clot',0,-.06),soft=('its soft',0,-.06),paper=('like wet',0,-.05),sal=('then the',0,-.08),jump=('the pressure',0,-.05),off=('and the',0,-.02),push=('pushed off',0,.0),again=('hes bleeding',0,-.07),look=('and look',0,-.08),pink=('its pink',0,-.07),thin=('its thin',0,-.06),cant=('salt water cant',0,-.08),bag=('every bag',0,-.08),cool=('it cools',0,-.08),acid=('his blood',0,-.08),cold=('cold acid',0,-.08),more=('so he',0,-.08),hang=('so they hang',0,-.06),num=('the number',0,-.08),pat=('the patient',0,-.06),stop=('so stop',0,-.08),hard=('press hard',0,-.10),still=('still bleeding',0,-.08),tq=('a tourniquet',0,-.06),oper=('or the',0,-.05),give=('then give',0,-.08),red=('red cells',0,-.06),pls=('plasma together',0,-.10),txa=('tranexamic acid',0,-.08),early=('early',0,-.05),warm=('and keep',0,-.08),until=('until its',0,-.08),dont=('dont chase',0,-.06),head=('a head',0,-.08),needs=('that needs',0,-.05),isnt=('he isnt',0,-.08),fill=('so dont',0,-.08)),1.0)
c=C;LOOP=DUR-.40
fk=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def redge(v,t,k=6):
    if int(t*k)%2==0:edge(v,(224,30,50))
CUTN=c['two']-.02
def sq(T):return fk(T,[(0,0),(.10,0),(.34,1),(.70,1),(.95,.55),(1.2,1),(2,1)])
def lens(im,t,q):
    """what the medicine meets: the young clot holds"""
    s=ves(t,.1,leak=.3*(1-q),net=(.45+.5*q,0,0,1.5*math.sin(t*3),1.),fib=1.,tr=t*80);cx,cy,r=150,118,72;D=np.hypot(X-cx,Y-cy);im[(np.hypot(X-cx-4,Y-cy-7)<r+4)]=(8,24,30);im[D<r+4]=(255,236,190);im[D<r+1]=(8,10,20);k=D<r-1;w=np.roll(np.roll(s,cy-GY,0),cx-150,1);im[k]=w[k]
def frame(t):
    t=float(t)
    if t<c['two'] or t>=LOOP:                               # the fist on the bag; the number leaps
        T=t if t<LOOP else 0.;q=sq(T) if t<LOOP else 0.;dx,dy=shake(T-.32,6) if t<LOOP else (0,0);z=keys(T,[(0,(150,236,1.12)),(.34,(150,226,1.24)),(c['two'],(150,232,1.30))]);v,p=view(bag(T,q),z[0]+dx,z[1]+dy,z[2]);gauge(v,t,[('PRESSURE',fk(T,[(0,.18),(.24,.2),(.50,.84),(2,.9)]),1)])
        if t<LOOP:LB(v,t,.04,c['two']-.02,"HE'S BLEEDING",'',None,RED)
    elif t<c['press']:
        a=c['two'];u=t-a;i=1 if (u*1.6)%1>.45 else 0;v,p=view(bay(WIDE[i],t,.62,True,.25),*keys(t,[(a,(118,196,1.7)),(a+.55,(140,240,1.14)),(c['press'],(146,244,1.12))]));LB(v,t,a+.02,c['press']-.03,'2 LITRES OF','SALT WATER',None,BLU);gauge(v,t,[('PRESSURE',.88,1)],24)
    elif t<c['why']:                                       # the monitor looks fine
        a=c['press'];x,y=WIDE[1]['lcd'].mean(0);v,p=view(bay(WIDE[4],t,.8,True,.3),*keys(t,[(a,(x-20,y+70,1.5)),(a+.4,(x-6,y+34,2.2)),(c['why'],(x-6,y+30,2.35))]));LB(v,t,a+.02,c['why']-.03,'HIS PRESSURE','LOOKS BETTER',None,GRN)
    elif t<c['torn']:                                      # colour leaves his face
        a=c['why'];f=FACE[0] if t<a+.45 else FACE[2];v,p=view(bay(f,t,pale=fk(t,[(a,.05),(a+1.0,.58)])),*keys(t,[(a,(150,250,1.14)),(c['torn'],(124,214,1.62))]));LB(v,t,a+.02,c['torn']-.03,'WHY IS HE','GETTING WORSE?');redge(v,t)
    elif t<c['soft']:                                      # through the dressing, into the torn vessel
        a=c['torn'];b=a+.42
        if t<b:x,y=THIGH[7]['th'];v,p=view(bay(THIGH[7],t),*keys(t,[(a,(150,270,1.2)),(b,(x,y+20,3.6))]))
        else:
            k=c['clot'];lv=fk(t,[(k,0),(k+1.15,.5),(9e9,.5)]);n=(lv,0,0,2*math.sin(t*2),1.) if t>k else None;im=ves(t,0,leak=fk(t,[(k,1),(k+1.1,.22)]),net=n,fib=1.,tr=150*a+fk(t,[(b,0),(k,150),(c['soft'],220)]));v,p=view(im,*keys(t,[(b,(150,262,2.0)),(k-.1,(150,262,1.14)),(c['soft'],(160,264,1.7))]))
        LB(v,t,a+.05,c['clot']-.04,'THE TORN VESSEL','',p(148,232) if t>b+.3 else None);LB(v,t,c['clot'],c['soft']-.04,'A CLOT HAS JUST','BEGUN TO FORM',None,GOLD)
    elif t<c['sal']:
        a=c['soft'];b=c['paper']
        if t<b:im=ves(t,0,leak=.2,net=(.5,1.5*math.sin(t*9),0,4*math.sin(t*7),1+.05*math.sin(t*9)),fib=1.,tr=t*70);v,p=view(im,*keys(t,[(a,(162,264,1.9)),(b,(162,264,2.3))]));LB(v,t,a+.02,b-.03,"IT'S SOFT",'',None,GOLD)
        else:
            h=b+.50;im=paper(t,fk(t,[(b,.35),(h,1)]),ss(t,h,h+.16)*fk(t,[(h,.6),(c['sal'],1.)]))
            if t<h+.04:bigdrop(im,150,fk(t,[(b,-10),(b+.2,60),(h,238)]),17)
            dx,dy=shake(t-h,6);z=keys(t,[(b,(150,250,1.12)),(c['sal'],(150,252,1.36))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);LB(v,t,b+.02,c['sal']-.03,'LIKE WET PAPER','',None,GOLD)
    elif t<c['look']:                                      # the wave comes; the clot lifts
        a,j,o=c['sal'],c['jump'],c['push'];fr=fk(t,[(a+.25,-40),(j,120),(j+.55,300),(o,600)]);kq=max(0,t-o);wob=ss(t,j,j+.3)*(1-ss(t,o,o+.1));x=5*wob*math.sin(t*31)+8*ss(t,j,o)+fk(kq,[(0,0),(.25,38),(1.2,230)]);y=4*wob*math.sin(t*27)+fk(kq,[(0,0),(.25,10),(1.2,120)]);r=9*wob*math.sin(t*23)+kq*170
        n=(.5,x,y,r,1+.12*wob) if kq<1.25 else None;q2=.55;im=ves(t,.0,q2,fr,leak=fk(t,[(j,.2),(o-.1,.36),(o+.2,1.)]),net=n,rush=ss(t,a+.2,a+.6),fib=.9,tr=t*230);dx,dy=shake(t-o,11)
        if j<t<o:dx+=2*math.sin(t*60)
        z=keys(t,[(a,(140,190,1.14)),(j-.1,(140,220,1.2)),(j+.5,(160,258,1.75)),(o,(164,262,1.9)),(o+.5,(176,280,1.3)),(c['look'],(160,270,1.14))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);gauge(v,t,[('PRESSURE',fk(t,[(a,.3),(j,.36),(j+.35,.92),(99,.92)]),1 if t>j else 0)])
        LB(v,t,a+.02,j-.03,'THEN THE SALINE','ARRIVES',None,BLU);LB(v,t,j,c['off']-.03,'PRESSURE JUMPS','',None,GRN);LB(v,t,c['off'],c['again']-.03,'THE CLOT IS','PUSHED OFF');LB(v,t,c['again'],c['look']-.03,"HE'S BLEEDING",'AGAIN')
        if t>o:redge(v,t)
        if 0<=t-o<.07:v[:]=np.clip(v.astype(int)+90,0,255)
    elif t<c['bag']:                                       # pink, thin, no threads left
        a=c['look'];q=fk(t,[(a,.5),(c['pink'],.72),(c['thin'],.86),(c['cant'],.95)]);im=ves(t,q,leak=1.,fib=1.,rush=.12,tr=t*190);z=keys(t,[(a,(200,276,1.3)),(c['pink'],(226,296,2.2)),(c['thin'],(226,292,2.4)),(c['cant'],(180,266,1.5)),(c['bag'],(150,262,1.14))]);v,p=view(im,*z);LB(v,t,a+.02,c['pink']-.03,"LOOK WHAT'S",'RUNNING OUT');LB(v,t,c['pink'],c['thin']-.03,"IT'S PINK",'',None,RED);LB(v,t,c['thin'],c['cant']-.03,"IT'S THIN",'',None,RED);LB(v,t,c['cant'],c['bag']-.03,"SALT WATER",'CAN\'T CLOT',None,BLU)
        if t>c['cant']:gauge(v,t,[('CLOTTING',fk(t,[(c['cant'],.7),(c['cant']+.9,.32)]),-1),('PRESSURE',.92,1)])
    elif t<c['cool']:                                      # the jar
        a=c['bag'];v,p=view(jar(t,fk(t,[(a,.0),(c['cool']-.2,.95)])),*keys(t,[(a,(150,262,1.12)),(c['cool'],(150,286,1.34))]));gauge(v,t,[('CLOTTING',fk(t,[(a,.5),(c['cool'],.26)]),-1),('PRESSURE',.92,1)]);LB(v,t,a+.02,c['cool']-.03,'EVERY BAG WATERS',"DOWN WHAT'S LEFT",None,BLU,384)
    elif t<c['acid']:                                      # heat camera
        a=c['cool'];v,p=view(heat(WIDE[4],t,ss(t,a+.15,a+1.15)),*keys(t,[(a,(126,372,1.12)),(c['acid'],(124,362,1.24))]));gauge(v,t,[('CLOTTING',.26,-1),('WARMTH',fk(t,[(a,.85),(a+1.1,.3)]),-1),('PRESSURE',.92,1)]);LB(v,t,a+.02,c['acid']-.03,'IT COOLS HIM TOO','',None,BLU)
    elif t<c['more']:                                      # acid, cold, threads cannot hold
        a,k=c['acid'],c['cold'];ac=ss(t,a+.1,a+.9);im=ves(t,.62,leak=.8,acid=ac,cold=ss(t,k,k+.4),fib=.5,tr=t*110)
        if t>k+.55:                                       # a net tries and falls apart
            u=(t-k-.55);w=u%1.0;
            if u<1.95:clot(im,.18 if w<.5 else .3,fk(w,[(0,0),(.55,0),(1,90)]),fk(w,[(0,0),(.55,0),(1,44)]),w*60,.9,1. if w<.6 else 1-(w-.6)*2)
        z=keys(t,[(a,(120,262,1.5)),(k,(130,262,1.14)),(k+.5,(158,262,1.6)),(c['more'],(166,264,1.8))]);v,p=view(im,*z);gauge(v,t,[('CLOTTING',fk(t,[(a,.26),(k+1,.12)]),-1),('WARMTH',.22,-1),('PRESSURE',.92,1)]);LB(v,t,a+.02,k-.03,'HIS BLOOD','TURNS ACID',None,GOLD);LB(v,t,k,c['more']-.03,'COLD, ACID BLOOD','CLOTS BADLY',None,BLU)
    elif t<c['num']:                                       # the loop
        a=c['more'];im=loop(t,a,fk(t,[(a,1.5),(c['num'],2.4)]));v,p=view(im,*keys(t,[(a,(150,240,1.10)),(c['num'],(150,240,1.18))]));LB(v,t,a+.02,c['hang']-.03,'SO HE BLEEDS MORE','');LB(v,t,c['hang'],c['num']-.03,'SO THEY HANG','ANOTHER BAG',None,BLU);gauge(v,t,[('CLOTTING',.12,-1),('WARMTH',.18,-1),('PRESSURE',.92,1)])
    elif t<c['stop']:                                      # number up, patient down
        a,b=c['num'],c['pat']
        if t<b:v,p=view(bay(WIDE[1],t,.95,True,.7),*keys(t,[(a,(176,150,1.6)),(b,(184,130,1.8))]));LB(v,t,a+.02,b-.03,'THE NUMBER','WENT UP',None,GRN)
        else:v,p=view(bay(FACE[2] if t<b+.35 else FACE[1],t,pale=.62),*keys(t,[(b,(130,220,1.4)),(c['stop'],(130,236,1.24))]));LB(v,t,b+.02,c['stop']-.03,'THE PATIENT','WENT DOWN');redge(v,t)
        gauge(v,t,[('CLOTTING',.12,-1),('WARMTH',.18,-1),('PRESSURE',.95,1)])
    elif t<c['hard']:
        a=c['stop'];v,p=view(bag(t,.0,.7,hands_=False,run=0,name=False),*keys(t,[(a,(150,230,1.14)),(c['hard'],(150,236,1.24))]));v[:]=(v*.72).astype(np.uint8);r=card(v,t-a,'TWO LITRES','OF SALINE',150);cross(v,t-a-.42,*r);LB(v,t,a+.10,c['hard']-.03,'STOP THE LEAK','FIRST',None,GRN)
    elif t<c['tq']:                                        # hands
        a,b=c['hard'],c['still'];h=a+.16
        if t<b:i=0 if t<h else 1;dx,dy=shake(t-h,6);z=keys(t,[(a,(160,240,1.12)),(b,(164,256,1.42))]);v,p=view(bay(THIGH[i],t),z[0]+dx,z[1]+dy,z[2]);LB(v,t,a+.02,b-.03,'PRESS. HARD.','',None,GRN)
        else:v,p=view(bay(WIDE[2],t,.35,False,.5),*keys(t,[(b,(196,250,1.7)),(c['tq'],(180,256,1.5))]));LB(v,t,b+.02,c['tq']-.03,'STILL BLEEDING?','',None,GOLD,402)
    elif t<c['give']:
        a,b=c['tq'],c['oper']
        if t<b+.02:i=2+min(4,int(cl((t-a)/(b-a-.08))*5));v,p=view(bay(THIGH[i],t),*keys(t,[(a,(110,250,1.5)),(b,(96,238,2.0))]));LB(v,t,a+.02,b+.0,'A TOURNIQUET','',None,GRN)
        else:v,p=view(SURG[min(2,int((t-b)*3))],*keys(t,[(b,(150,220,1.12)),(c['give'],(150,226,1.44))]));LB(v,t,b+.04,c['give']-.03,'OR THE','OPERATING ROOM',None,GRN)
    elif t<c['txa']:                                       # the pair
        a=c['give'];q1=cl((t-c['red']+.12)/.45);q2=cl((t-c['pls']+.12)/.45)
        if t<c['red']-.10:v,p=view(jar(t,.95-.1*(t-a),0.),*keys(t,[(a,(150,300,1.4)),(c['red'],(150,290,1.2))]));LB(v,t,a+.02,c['red']-.12,'THEN GIVE BACK','WHAT HE LOST',None,GRN,384)
        else:v,p=view(pair(t,q1,q2),*keys(t,[(c['red']-.1,(140,226,1.12)),(c['txa'],(150,216,1.2))]));LB(v,t,c['red'],c['pls']+.25,'RED CELLS','+ PLASMA',None,RED);LB(v,t,c['pls']+.27,c['txa']-.03,'TOGETHER','',None,GOLD)
    elif t<c['warm']:                                      # into the line, then into the clot
        a=c['txa'];im=PBG.copy();x=108+40*(1-ss(t,a,a+.2));q=ss(t,a+.25,c['early']+.35);y=232
        for w,k in((13,(8,10,20)),(9,(196,226,236)),(5,(255,214,130) if q>.05 else (120,170,190))):cv2.polylines(im,[np.array([(-10,y+70),(24,y+40),(46,y),(62,y)],np.int32)],False,k,w)
        cv2.rectangle(im,(40,y-9),(66,y+9),(8,10,20),-1);cv2.rectangle(im,(42,y-7),(64,y+7),(240,170,60),-1);syringe(im,int(x),y,q);d=HND[2];g=230+x-108-30*q;put(im,d['im']*0+np.array([6,8,24],np.uint8),dil(d['m'],5),g+58,y+24,.60,6);put(im,d['im'],d['m'],g+58,y+24,.60,6);lens(im,t,ss(t,a+.45,c['warm']-.2))
        v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['warm'],(142,226,1.26))]));LB(v,t,a+.02,c['early']-.03,'TRANEXAMIC ACID','',None,GRN);LB(v,t,c['early'],c['warm']-.03,'EARLY','',None,GOLD)
    elif t<c['until']:                                     # blanket
        a=c['warm'];v,p=view(bay(WIDE[3],t,.35,False,.3,warm=.9),*keys(t,[(a,(92,300,1.6)),(c['until'],(124,270,1.13))]));LB(v,t,a+.02,c['until']-.03,'KEEP HIM WARM','',None,GOLD);gauge(v,t,[('WARMTH',fk(t,[(a,.2),(c['until'],.8)]),1)])
    elif t<c['head']:                                      # sealed, gently
        a,b=c['until'],c['dont'];lv=fk(t,[(a,.45),(b-.1,1.)]);im=ves(t,.05,leak=fk(t,[(a,.3),(b-.2,0)]),net=(lv,0,0,1.5*math.sin(t*3),1.+.02*math.sin(t*5)),fib=1.,tr=t*80);v,p=view(im,*keys(t,[(a,(164,262,1.9)),(b,(150,256,1.3)),(c['head'],(146,256,1.14))]));LB(v,t,a+.02,b-.03,"UNTIL IT'S",'SEALED',None,GRN)
        if t>b:r=card(v,t-b,'CHASE A NORMAL','PRESSURE',330);cross(v,t-b-.40,*r)
        gauge(v,t,[('PRESSURE',.40,0)])
    elif t<c['isnt']:
        a,b=c['head'],c['needs'];v,p=view(brain(t,ss(t,a+.2,a+.5)),*keys(t,[(a,(160,190,1.6)),(c['isnt'],(152,236,1.12))]));LB(v,t,a+.02,b-.03,'HEAD OR SPINE','IS DIFFERENT',None,GOLD);LB(v,t,b,c['isnt']-.03,'IT NEEDS MORE','PRESSURE',None,GRN);gauge(v,t,[('PRESSURE',fk(t,[(a,.40),(b,.40),(b+.45,.72)]),1 if t>b else 0)])
    elif t<c['fill']:                                      # what he is losing is red
        a=c['isnt'];im=ves(t,0,leak=1.,fib=1.,tr=t*170);v,p=view(im,*keys(t,[(a,(200,280,1.7)),(c['fill'],(156,264,1.16))]));LB(v,t,a+.02,c['fill']-.03,"HE ISN'T LOSING",'SALT WATER')
    else:
        a=c['fill'];e=ss(t,a,a+.3);v,p=view(bag(t-LOOP,0,.75),*keys(t,[(a,(150,262,1.4)),(LOOP,(150,236,1.12))]));LB(v,t,a+.02,LOOP-.04,"DON'T FILL HIM",'WITH SALT WATER',None,BLU)
    return cuts(v,t,c,['two','press','why',c['torn']+.42,'soft','paper','sal','look','bag','cool','acid','more','num','pat','stop','hard','still','tq',c['oper']+.02,'give',c['red']-.10,'txa','warm','until','head','isnt','fill'])
if __name__=='__main__':
    if sys.argv[1]=='z':
        import time;T=time.time()
        for x in sys.argv[2:]:frame(float(x));print(x,round(time.time()-T,3));T=time.time()
    else:main('pinkwater',frame,DUR,sys.argv)
