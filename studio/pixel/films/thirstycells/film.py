"""Thirsty cells: a baby with too much salt in his blood, and why the water goes back slowly."""
import sys;sys.path[:0]=['/home/claude/px/vid/thirstycells','/home/claude/px']
from scen import *
C,DUR=cues('thirstycells',dict(dry=('hes bone',0,-.05),why=('so why',0,-.06),slow=('so slowly',0,-.05),days=('after days',0,-.10),lost=('hes lost',0,-.05),salty=('so his',0,-.10),pulls=('and salt',0,-.10),drag=('it drags',0,-.05),even=('even out',0,-.10),shr=('the cells shrink',0,-.10),adapt=('but brain',0,-.10),make=('they make',0,-.05),hold=('to hold',0,-.05),pour=('then someone',0,-.10),fast=('fast',0,-.10),thin=('the blood turns',0,-.10),packed=('but the cells',0,-.10),pull=('so now',0,-.10),rush=('water rushes',0,-.05),swell=('they swell',0,-.05),seiz=('and he has',0,-.08),didnt=('the salt',0,-.10),resc=('the rescue',0,-.10),shock=('if hes',0,-.10),sal=('he gets',0,-.08),near=('its nearly',0,-.10),stay=('so it stays',0,-.10),after=('after that',0,-.10),spread=('spread',0,-.08),hours=('48',0,-.05),check=('and check',0,-.08),every=('every few',0,-.05),skin=('his skin',0,-.10),jit=('hes jittery',0,-.08),drier=('he may',0,-.10),thirst=('hes thirsty',0,-.10),give=('give it',0,-.05),just=('just not',0,-.05)),tail=1.0)
c=C
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
def bl(t):return 1 if (t+.9)%2.6<.12 else 0
def redge(v,t):edge(v,(200,36,44))
# the score: sodium
def NA(t):
    if t<c['shock']-.15:return keys(t,[(0,(.36,)),(c['salty']+.1,(.40,)),(c['salty']+1.1,(.86,)),(c['pour']+.35,(.90,)),(c['fast']+.1,(.86,)),(c['thin']+.55,(.33,)),(99,(.33,))])[0]
    if t<c['after']:return .90
    return keys(t,[(c['after'],(.90,)),(c['spread'],(.87,)),(c['check']-.1,(.62,)),(c['check'],(.62,)),(c['skin']-.1,(.40,)),(99,(.40,))])[0]
D1=[.98,1.72,2.46,3.20,3.94,4.68];D2=[c['after']+.72+i*.74 for i in range(4)];D3=[c['thirst']+.40+i*.74 for i in range(6)]
FLD=(166,250)
def fcam(t,ks):return keys(t,ks)
def frame(t):
    t=float(t)
    if t<c['days']:                                          # ---- hook: the wheel is rolled down, the stream breaks into drops
        q=ss(t,.12,.50);fl=1-ss(t,.18,.52);im=hero(t,fl,D1,.10+.62*q,.35+.35*q,lid=bl(t));v,p=view(im,*keys(t,[(0,(166,268,1.22)),(.6,(164,262,1.16)),(c['why'],(150,238,1.24)),(c['slow'],(176,212,1.62)),(c['days'],(186,206,1.80))]))
        lb(v,t,.02,c['dry'],"HE'S 7","MONTHS OLD",None,BLU);lb(v,t,c['dry'],c['why'],"HE'S BONE DRY",'');lb(v,t,c['why'],c['days'],'WHY GIVE WATER','SO SLOWLY?',None,BLU)
    elif t<c['salty']:                                       # ---- more water than salt leaves
        a=c['days'];k=ss(t,a,a+.8);im=bowel(t,k);v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['lost'],(150,236,1.26)),(c['salty'],(150,262,1.40))]));lb(v,t,a+.02,c['lost'],'DAYS OF','DIARRHOEA',None,GOLD);lb(v,t,c['lost'],c['salty'],'LOST MORE WATER','THAN SALT')
        f=ss(t,c['lost']-.3,c['salty']-.35);bars(v,t-c['lost']+.35,[('WATER LOST',.88*f,(70,170,240)),('SALT LOST',.26*f,(226,236,250))]) if t>c['lost']-.35 else None
    elif t<c['pulls']:                                       # ---- blood too salty
        a=c['salty'];k=ss(t,a,a+1.0);im=blood(t,.22+.70*k,.62*(1-k)+.06);v,p=view(im,*keys(t,[(a,(150,230,1.12)),(c['pulls'],(150,240,1.34))]));lb(v,t,a+.02,c['pulls'],'HIS BLOOD IS','TOO SALTY');hud(v,t,a+.02,NA(t))
    elif t<c['even']:                                        # ---- salt pulls: body cells
        a=c['pulls'];k=ss(t,a+.35,a+.9);s=lp(1.0,.78,ss(t,c['drag'],c['even']+.3));im=scene_c('body',t,s,.95,.25+.4*k,k*.8,ins=.75-.4*ss(t,c['drag'],c['even']));v,p=view(im,*keys(t,[(a,(100,240,1.62)),(c['drag'],(124,244,1.40)),(c['even'],(140,250,1.24))]));lb(v,t,a+.02,c['drag'],'SALT PULLS','',p(36,262) if t>a+.2 else None);lb(v,t,c['drag'],c['even'],'IT DRAGS WATER','OUT OF HIS CELLS',None,BLU);hud(v,t,0,NA(t))
    elif t<c['shr']:                                         # ---- even the brain
        a=c['even'];im=brainv(t,ss(t,a,a+.3),1-.05*ss(t,a+.2,c['shr']));v,p=view(im,*keys(t,[(a,(150,214,1.14)),(c['shr'],(150,196,1.42))]));lb(v,t,a+.02,c['shr'],'EVEN OUT OF','HIS BRAIN',None,BLU);hud(v,t,0,NA(t))
    elif t<c['adapt']:                                       # ---- brain cells shrink
        a=c['shr'];s=lp(1.0,.75,ss(t,a+.05,c['adapt']-.1));im=scene_c('field',t,s,.95,.55,.9,ins=.6);v,p=view(im,*keys(t,[(a,(140,240,1.18)),(c['adapt'],(146,240,1.34))]));lb(v,t,a+.02,c['adapt'],'THE CELLS','SHRINK',None,BLU);hud(v,t,0,NA(t))
    elif t<c['pour']:                                        # ---- they adapt: particles of their own
        a=c['adapt'];g=ss(t,c['make']-.05,c['hold']+.5);im=bigcell(t,lp(.76,.95,ss(t,c['make']+.3,c['hold']+1.)),g,.62+.4*ss(t,c['hold']-.1,c['hold']+.9),.8*ss(t,c['make']-.1,c['make']+.3)*(1-ss(t,c['hold'],c['hold']+.6)));beadsout(im,t,.8*(1-ss(t,c['make'],c['hold'])),.8)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['make'],(152,250,1.42)),(c['hold'],(150,250,1.60)),(c['pour'],(150,250,1.18))]));lb(v,t,a+.02,c['make'],'BRAIN CELLS','ADAPT',None,GRN);lb(v,t,c['make'],c['hold'],'THEY MAKE','TINY PARTICLES',None,GOLD);lb(v,t,c['hold'],c['pour'],'TO HOLD ON','TO THEIR WATER',None,BLU);hud(v,t,0,NA(t))
    elif t<c['thin']:                                        # ---- water, fast
        a=c['pour'];q=ss(t,a+.25,a+.75);im=hero(t,q,[a-.2,a+.45],.72-.66*q,.70-.35*q,lid=bl(t));v,p=view(im,*keys(t,[(a,(150,256,1.14)),(a+.8,(176,220,1.45)),(c['thin'],(186,206,1.75))]))
        lb(v,t,a+.02,c['fast']-.12,'SOMEONE POURS','WATER IN',None,BLU)
        if t>c['fast']-.12:card(v,t-c['fast']+.12,'FIX IT','FAST',330)
        hud(v,t,0,NA(t))
    elif t<c['packed']:                                      # ---- blood thins
        a=c['thin'];k=ss(t,a,a+.65);im=blood(t,.92-.78*k,.08+.9*k,.75*k,90);v,p=view(im,*keys(t,[(a,(150,240,1.34)),(c['packed'],(150,240,1.12))]));lb(v,t,a+.02,c['packed'],'THE BLOOD','TURNS THIN',None,BLU);hud(v,t,0,NA(t))
    elif t<c['pull']:                                        # ---- cells still packed
        a=c['packed'];im=bigcell(t,.95,1.,1.,.55);v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['pull'],(152,250,1.44))]));lb(v,t,a+.02,c['pull'],'THE CELLS ARE','STILL PACKED',None,GOLD);hud(v,t,0,NA(t))
    elif t<c['seiz']:                                        # ---- now they pull
        a=c['pull'];k=ss(t,a+.05,c['rush']+.1);s=keys(t,[(a,(.95,)),(c['rush'],(1.05,)),(c['swell'],(1.34,)),(c['seiz']-.1,(1.50,))])[0];im=scene_c('field',t,s,.14,.95,-(.35+.65*ss(t,c['rush']-.2,c['rush']+.2))*k,1.,.55,100,ins=.8);v,p=view(im,*keys(t,[(a,(120,244,1.40)),(c['rush'],(138,244,1.26)),(c['swell'],(172,250,1.18)),(c['seiz'],(196,250,1.32))]))
        lb(v,t,a+.02,c['rush'],'NOW','THEY PULL',None,GOLD);lb(v,t,c['rush'],c['swell'],'WATER','RUSHES IN',None,BLU);lb(v,t,c['swell'],c['seiz'],'THEY SWELL','');hud(v,t,0,NA(t))
        if t>c['swell']+.05:redge(v,t)
    elif t<c['didnt']:                                       # ---- the cot rattles
        a=c['seiz'];q=t-a-.05;im=COTW.copy();sx=2.4*math.sin(q*46)*math.exp(-q*1.6)*(q>0);baby(im,'limp',0,t,0,20+.5*sx,cold=.12,sc=.80);blanket(im,292);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,262,1.14)),(c['didnt'],(150,250,1.24))]),(sx*1.6,sx*.5,0))])
        lb(v,t,a+.02,c['didnt'],'HE HAS','A SEIZURE');eeg(v,t,300);hud(v,t,0,NA(t));redge(v,t)
    elif t<c['resc']:                                        # ---- not the salt
        a=c['didnt'];im=RKB.copy();
        for i in range(16):sp(im,CUB[i%3][i%5],(i*61+t*8*(1+i%3))%300,(i*97+t*16)%520)
        A=cv2.getRotationMatrix2D((CBIG[1].shape[1]/2,)*2,4*math.sin(t*2.),1.);z=cv2.warpAffine(CBIG[0],A,CBIG[1].shape[::-1],flags=0),cv2.warpAffine(CBIG[1].astype(np.uint8),A,CBIG[1].shape[::-1],flags=0)>0;S_=np.zeros((H,W),bool);sp(im,(np.full_like(z[0],14),z[1]),160,240);sp(im,z,150,226+4*math.sin(t*3));v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['resc'],(150,236,1.32))]));lb(v,t,a+.02,c['resc'],"THE SALT","DIDN'T DO THAT",None,BLU);hud(v,t,0,NA(t))
    elif t<c['shock']-.12:                                   # ---- the rescue did
        a=c['resc'];im=hero(t,1.,[],.06,.35,lid=1);v,p=view(im,*keys(t,[(a,(176,214,1.5)),(c['shock'],(182,206,1.66))]));b=card(v,1.,'FIX IT','FAST',258);cross(v,t-a-.18,*b);lb(v,t,a+.02,c['shock']-.12,'THE RESCUE DID','');hud(v,t,0,NA(t))
    elif t<c['sal']:                                         # ---- shock
        a=c['shock']-.12;im=shockset(t,a,0.);v,p=view(im,*keys(t,[(a,(110,214,1.30)),(c['sal'],(104,190,1.46))]));lb(v,t,a+.02,c['sal'],"IF HE'S",'IN SHOCK');hud(v,t,0,NA(t));rew(v,t-a) if t<a+.42 else None
    elif t<c['near']:                                        # ---- saline, fast
        a=c['sal'];im=shockset(t,a,ss(t,a+.1,c['near']+.4));v,p=view(im,*keys(t,[(a,(150,206,1.14)),(a+.5,(170,190,1.26)),(c['near'],(176,206,1.40))]));lb(v,t,a+.02,c['near'],'HE GETS','SALINE, FAST',None,BLU);hud(v,t,0,NA(t))
    elif t<c['stay']:                                        # ---- as salty as blood
        a=c['near'];im=blood(t,.80,.55,0.,130);v,p=view(im,*keys(t,[(a,(150,250,1.30)),(c['stay'],(150,240,1.14))]));lb(v,t,a+.02,c['stay'],'NEARLY AS SALTY','AS BLOOD',None,BLU);hud(v,t,0,NA(t))
    elif t<c['after']:                                       # ---- stays outside
        a=c['stay'];im=scene_c('field',t,.95,.95,.95,0.,.9,0.,130,ins=.7);v,p=view(im,*keys(t,[(a,(110,240,1.40)),(c['after'],(140,246,1.20))]));lb(v,t,a+.02,c['after'],'IT STAYS OUTSIDE','THE CELLS',None,GRN);hud(v,t,0,NA(t))
    elif t<c['hours']+.12:                                   # ---- slow down
        a=c['after'];q=ss(t,a+.15,c['spread']-.35);im=hero(t,.85*(1-ss(t,a+.2,a+.62)),D2,.12+.60*q,.35+.35*q,lid=bl(t));v,p=view(im,*keys(t,[(a,(170,290,1.40)),(c['spread'],(158,250,1.24)),(c['hours'],(150,236,1.14))]))
        lb(v,t,a+.02,c['spread'],'AFTER THAT','SLOW DOWN',None,GRN);lb(v,t,c['spread'],c['check'],'SPREAD THE REST','OVER 48 HOURS',None,GRN)
        if t>c['spread']:dial(v,.5*ss(t,c['spread']+.05,c['hours']+.12)*1.,int(lp(-60,74,ss(t,c['spread'],c['spread']+.2))),290)
        hud(v,t,0,NA(t))
    elif t<c['check']:                                       # ---- the particles fade while the days pass
        a=c['hours']+.12;k=ss(t,a-.1,c['check']);im=scene_c('field',t,lp(.95,1.0,k),.95-.45*k,.6+.2*k,-.10,.9*(1-k),0.,50,ins=.75);v,p=view(im,*keys(t,[(a,(140,250,1.20)),(c['check'],(146,250,1.28))]));dial(v,.5+.5*k,74,290);lb(v,t,c['spread'],c['check'],'SPREAD THE REST','OVER 48 HOURS',None,GRN);hud(v,t,0,NA(t))
    elif t<c['skin']:                                        # ---- check his blood
        a=c['check'];im=tubes(t,ss(t,a-.05,c['skin']-.45)*.99+.01,(.9,.72,.56,.40));v,p=view(im,*keys(t,[(a,(120,250,1.24)),(c['skin'],(156,250,1.14))]));lb(v,t,a+.02,c['skin'],'CHECK HIS BLOOD','EVERY FEW HOURS',None,GRN);hud(v,t,0,NA(t))
    elif t<c['jit']:                                         # ---- dough
        a=c['skin'];k=ss(t,a+.25,a+.65)*(1-.25*(.5+.5*math.sin(t*7))*(t>a+.7));im=COT.copy();m0=ARM[int(k*5+.5)];m0=tuple(np.roll(q,-24,0) for q in m0);sh(im,m0[1],12,8,.6);im[m0[1]]=m0[0][m0[1]]
        pinch(im,k,ss(t,a-.1,a+.25));v,p=view(im,*keys(t,[(a,(168,206,1.14)),(c['jit'],(176,204,1.42))]));lb(v,t,a+.02,c['jit'],'HIS SKIN FEELS','LIKE DOUGH',None,GOLD);hud(v,t,0,NA(t))
    elif t<c['drier']:                                       # ---- jittery
        a=c['jit'];im=COT.copy();j=1.3*math.sin(t*52);baby(im,'jit',(int(t*11)%4)*2,t,-12+j,14,rot=.5*math.sin(t*41));v,p=view(im,*keys(t,[(a,(138,214,1.30)),(c['drier'],(138,220,1.44))]));lb(v,t,a+.02,c['drier'],"HE'S JITTERY",'');hud(v,t,0,NA(t))
    elif t<c['thirst']:                                      # ---- drier than he looks
        a=c['drier'];im=COT.copy();baby(im,'face',2 if bl(t) else 0,t,-8,6);v,p=view(im,*keys(t,[(a,(142,228,1.16)),(c['thirst'],(142,236,1.34))]));f=ss(t,a+.1,a+.7);bars(v,t-a+.1,[('LOOKS DRY',.40*f,(240,176,50)),('IS DRY',.40*f+.50*ss(t,a+.45,a+1.0),(232,60,60))]);lb(v,t,a+.02,c['thirst'],'HE MAY BE DRIER','THAN HE LOOKS')
    else:                                                    # ---- slowly
        a=c['thirst'];im=hero(t,0.,D3,.72,.70,lid=bl(t));v,p=view(im,*keys(t,[(a,(130,226,1.40)),(c['give'],(158,226,1.30)),(c['just'],(168,250,1.24)),(DUR,(166,268,1.22))]));lb(v,t,a+.02,c['give'],"HE'S THIRSTY",'',None,BLU);lb(v,t,c['give'],c['just'],'GIVE IT BACK','',None,GRN);lb(v,t,c['just'],DUR+.2,'JUST NOT','ALL AT ONCE',None,GRN);hud(v,t,0,NA(t)) if t<DUR-.25 else None
    return cuts(v,t,C,['days','salty','pulls','even','shr','adapt','pour','thin','packed','pull','seiz','didnt','resc',c['shock']-.12,'sal','near','stay','after',c['hours']+.12,'check','skin','jit','drier','thirst'])
def pinch(im,k,ent):
    """gloved finger and thumb from above lift a fold of skin"""
    d=HD[int(1+2.6*k)];a=d['im'][::-1,::-1];m=d['m'][::-1,::-1];h,w=m.shape;tx,ty=w-1-(d['tt'][0]+d['it'][0])/2,h-1-(d['tt'][1]+d['it'][1])/2;x0=int(181-tx);y0=int(lp(60,208-14*k,ent)-ty)
    A_,B_=max(0,y0),min(H,y0+h);c_,e=max(0,x0),min(W,x0+w);q=np.zeros((H,W),bool);q[A_:B_,c_:e]=m[A_-y0:B_-y0,c_-x0:e-x0];sh(im,q,8,8,.7);im[A_:B_,c_:e][q[A_:B_,c_:e]]=a[A_-y0:B_-y0,c_-x0:e-x0][q[A_:B_,c_:e]]
if __name__=='__main__':main('thirstycells',frame,DUR,sys.argv)
