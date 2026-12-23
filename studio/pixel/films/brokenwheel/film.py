"""A newborn whose liver wheel is missing a tooth: milk is fine, the ammonia is not."""
import sys;sys.path[:0]=['/home/claude/px/vid/brokenwheel','/home/claude/px']
from scen import *
C,DUR=cues('brokenwheel',dict(days=('three days',0,-.08),feed=('he wont',0,-.06),milk=('could it',0,-.08),fine=('the milk',1,-.06),prot=('its full',0,-.10),needs=('and he',0,-.04),but=('but when',0,-.08),waste=('theres waste',0,-.06),amm=('its called',0,-.05),poi=('and its',0,-.10),most=('in most',0,-.08),onto=('ammonia goes',0,-.10),comes=('and comes',0,-.05),leaves=('and leaves',0,-.10),his=('his wheel',0,-.10),miss=('missing a',0,-.05),turn=('it doesnt',0,-.05),every=('so with',0,-.08),climb=('the ammonia',0,-.04),vom=('he vomits',0,-.10),sleep=('he gets',0,-.08),hosp=('he needs',1,-.10),inf=('it looks',0,.10),treat=('so treat',0,-.08),send=('but send',0,-.10),tube=('one more',0,-.06),amt=('for ammonia',0,-.05),high=('if its',0,-.10),wait=('dont wait',0,-.10),inh=('in hospital',0,-.10),stop=('stop the',0,-.06),run=('they run',0,-.10),vein=('into his',0,-.04),musc=('so he',0,-.08),call=('and they',0,-.10),spec=('specialist',0,-.05),right=('right away',0,-.05),never=('the milk',2,-.10),stuck=('the wheel',0,-.10)),tail=1.05)
c=C;LOOP=c['stuck']+.98
VI=(150,80,230)
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
def val(t):return float(np.interp(t,[0,c['every'],c['every']+.35,c['every']+.70,c['climb']+.25,c['vom'],c['sleep'],c['hosp'],c['send'],c['high'],c['high']+.5,c['inh'],c['stop']+.6,c['run'],c['musc'],c['call'],c['right'],c['never']],[.10,.12,.24,.36,.55,.60,.66,.72,.80,.84,.97,.97,.95,.93,.86,.78,.66,.60]))
def feeds(t):return sum(t>c['every']+q for q in(.15,.60,1.15))
def G(v,t):gauge(v,t,c['every'],val(t),feeds(t) if t<c['hosp'] else 0)
def redge(v,t,f=5):
    if int(t*f)%2==0:edge(v,(224,40,60))
def q0(t):                                               # hook hand: holds, lets go just after the first beat
    return cl((t-.16)/.40)
def frame(t):
    t=float(t)
    if t>=LOOP:                                          # ---- the hand closes round her finger again
        k=ss(t,LOOP+.12,DUR-.06);im=hook(t-DUR,1-k,.10*(1-k));v,p=view(im,*keys(t,[(LOOP,(150,284,1.13)),(DUR,(138,296,1.24))]));return cuts(v,t,C,[LOOP])
    if t<c['days']:                                      # ---- hook
        im=hook(t,q0(t));v,p=view(im,*keys(t,[(0,(138,296,1.24)),(.55,(150,284,1.13)),(c['days'],(150,270,1.12))]));lb(v,t,-.4,1.20,'PERFECT','AT BIRTH',None,GOLD);lb(v,t,1.22,c['days'],'WHY DID HE','LET GO?',None,RED)
    elif t<c['feed']:                                    # ---- three days later, night
        a=c['days'];im=nursery(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['feed'],(146,262,1.24))]));lb(v,t,a+.02,c['feed'],'3 DAYS LATER','',None,GOLD,26)
    elif t<c['milk']:                                    # ---- the bottle touches his lips, nothing
        a=c['feed'];n=abs(math.sin((t-a)*5.2))*math.exp(-(t-a)*.5);im,mo,_=face(t,1.,.08,dx=-26,dy=0,rot=.8*n);bottle(im,mo[0]+101-7*n,mo[1]+103-7*n,.92,44.5);v,p=view(im,*keys(t,[(a,(140,240,1.40)),(c['milk'],(150,248,1.18))]));lb(v,t,a+.02,c['milk'],"HE WON'T WAKE",'FOR A FEED')
    elif t<c['prot']:                                    # ---- is it the milk? no
        a=c['milk'];b=c['fine'];g=ss(t,b,b+.2);im=milkhero(t,150,228,1.18,0,1-g,g);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(b,(150,238,1.26)),(c['prot']-.16,(150,250,1.3)),(c['prot'],(150,280,3.2))]));lb(v,t,a+.02,b,'COULD IT BE','THE MILK?',None,VI);lb(v,t,b,c['prot'],'THE MILK','IS FINE',None,GRN)
        if t>b+.12:tick(v,196,120,cl((t-b-.12)/.22),1.4)
    elif t<c['but']:                                     # ---- inside the milk
        a=c['prot'];im=inmilk(t);v,p=view(im,*keys(t,[(a,(150,240,2.0)),(a+.5,(150,236,1.22)),(c['but'],(156,250,1.42))]));lb(v,t,a+.02,c['needs'],"IT'S FULL",'OF PROTEIN',None,BLU);lb(v,t,c['needs'],c['but'],'AND HE','NEEDS THAT',None,GRN)
    elif t<c['poi']:                                     # ---- broken down: waste
        a=c['but'];im=split(t,cl((t-a-.35)/(c['poi']-a-.2)));v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['waste'],(166,240,1.32)),(c['poi'],(158,216,1.6))]));lb(v,t,a+.02,c['waste'],'THE BODY','BREAKS IT DOWN',None,GOLD);lb(v,t,c['waste'],c['amm'],"THERE'S WASTE",'',None,VI);lb(v,t,c['amm'],c['poi'],'AMMONIA','',None,VI)
    elif t<c['most']:                                    # ---- brain
        a=c['poi'];im=brain(t,.75*ss(t,a+.45,c['most']-.1),cl((t-a)/.8+.35));v,p=view(im,*keys(t,[(a,(150,220,1.12)),(c['most'],(150,216,1.38))]));lb(v,t,a+.02,c['most'],'POISON','TO THE BRAIN',None,VI);redge(v,t) if t>a+.7 else None
    elif t<c['onto']:                                    # ---- liver
        a=c['most'];im=liver(t,ss(t,c['onto']-.5,c['onto']));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['onto']-.3,(150,226,1.36)),(c['onto'],(150,214,3.0))]));lb(v,t,a+.02,c['onto'],'THE LIVER','DEALS WITH IT',None,GRN)
    elif t<c['leaves']:                                  # ---- the wheel that works
        a=c['onto'];im=wheel(t);v,p=view(im,*keys(t,[(a,(118,190,1.5)),(a+.7,(140,226,1.14)),(c['comes'],(150,238,1.14)),(c['leaves'],(186,270,1.36))]));lb(v,t,a+.02,c['comes'],'AMMONIA','GOES ON',None,VI);lb(v,t,c['comes'],c['leaves'],'COMES OFF','AS UREA',None,GOLD)
    elif t<c['his']:                                     # ---- out
        a=c['leaves'];im=kidney(t,cl((t-a+.1)/.7));v,p=view(im,*keys(t,[(a,(140,230,1.12)),(c['his'],(150,270,1.32))]));lb(v,t,a+.02,c['his'],'OUT','IN THE URINE',None,GOLD,300 if False else 366)
    elif t<c['every']:                                   # ---- his wheel
        a=c['his'];im=broken(t,t-a-.35);s=0 if t<a+.80 else 3*math.exp(-((t-a-.85)%.62)*14);v,p=view(im,*keys(t,[(a,(142,226,1.14)),(c['miss'],(150,234,1.2)),(c['miss']+.35,(206,268,1.9)),(c['turn'],(204,266,1.95)),(c['turn']+.4,(146,238,1.2)),(c['every'],(146,240,1.24))]));v=np.roll(v,int(s*math.sin(t*70)),1);lb(v,t,a+.02,c['miss'],'HIS WHEEL','');lb(v,t,c['miss'],c['turn'],'A TOOTH','IS MISSING');lb(v,t,c['turn'],c['every'],"IT DOESN'T TURN",'')
    elif t<c['vom']:                                     # ---- every feed
        a=c['every'];im=broken(t,t-c['his'],.05+.80*ss(t,a,c['vom']+.3));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['vom'],(150,262,1.22))]));lb(v,t,a+.02,c['climb'],'EVERY FEED','',None,BLU,26);lb(v,t,c['climb'],c['vom'],'IT CLIMBS','',None,VI,26);G(v,t);redge(v,t) if t>c['climb']+.3 else None
    elif t<c['sleep']:                                   # ---- vomits
        a=c['vom'];q=t-a-.08;h=math.exp(-((q-.12)/.12)**2);im,mo,co=face(t,1.,.14,dx=-22,dy=-2-5*h,rot=-1.6*h,sw=0<q<.5);dribble(im,q,co[0]-2,co[1]+2);v,p=view(im,*keys(t,[(a,(146,250,1.18)),(c['sleep'],(150,262,1.3))]));lb(v,t,a+.02,c['sleep'],'HE VOMITS','');G(v,t)
    elif t<c['hosp']:                                    # ---- sleepier
        a=c['sleep'];l=max(.6,ss(t,a+.05,c['hosp']-.30)) if not a+.30<t<a+.42 else 1;im,mo,_=face(t,l,.20,dx=-22,dy=3*ss(t,a,c['hosp']));mix(im,BM<.42*ss(t,a+.2,c['hosp']),(20,8,40),.5);v,p=view(im,*keys(t,[(a,(134,206,1.34)),(c['hosp'],(134,200,1.5))]));lb(v,t,a+.02,c['hosp'],'HE GETS','SLEEPIER',None,VI);G(v,t)
    elif t<c['inf']+.02:                                 # ---- hospital, now
        a=c['hosp'];im=ward(t,(t-a)*620+40);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['inf'],(150,246,1.22))]));lb(v,t,a+.02,c['inf'],'HE NEEDS','HOSPITAL NOW');G(v,t);edge(v,(60,120,255) if int(t*7)%2 else (240,40,60))
    elif t<c['send']:                                    # ---- looks like infection: treat it
        a=c['inf'];b=c['treat'];im=ward(t,0,ss(t,b+.12,b+.5) if t>b+.12 else 0);k=ss(t,b-.05,b+.2);hang(im,BAGA,lp(420,246,k),44,t,.86) if k>0 else None;v,p=view(im,*keys(t,[(a,(150,200,1.2)),(b,(150,196,1.42)),(b+.3,(176,206,1.13)),(c['send'],(176,206,1.16))]));lb(v,t,a+.02,b,'IT LOOKS LIKE','AN INFECTION',None,GOLD);lb(v,t,b,c['send'],'SO TREAT IT','',None,GRN)
        if t>b+.35:tick(v,190,374,cl((t-b-.35)/.2),1.1)
        if t<b:G(v,t)
    elif t<c['high']:                                    # ---- one more tube
        a=c['send'];im=rack(t,.80*ss(t,c['tube']+.42,c['amt']+.1),1-(1-ss(t,c['tube']-.02,c['tube']+.30))**1);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['tube']+.2,(152,250,1.14)),(c['high'],(176,258,1.34))]))
        if t<c['tube']+.42:B=card(v,t-a-.0,'INFECTION,','NOTHING ELSE?',330);cross(v,t-a-.32,*B)
        lb(v,t,c['tube']+.44,c['amt'],'ONE MORE TUBE','',None,VI);lb(v,t,c['amt'],c['high'],'FOR AMMONIA','',None,VI)
    elif t<c['wait']:                                    # ---- very high
        a=c['high'];im=brain(t,.55+.3*ss(t,a,c['wait']),1.,140,220);v,p=view(im,*keys(t,[(a,(150,226,1.14)),(c['wait'],(146,222,1.3))]));G(v,t);lb(v,t,a+.02,c['wait'],"IF IT'S",'VERY HIGH',None,VI);redge(v,t,7)
    elif t<c['inh']:                                     # ---- do not wait for the name
        a=c['wait'];im=paper(t,(t-a)*.35);v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['inh'],(150,232,1.22))]));B=card(v,t-a-.02,'WAIT FOR','ITS NAME?',340);cross(v,t-a-.42,*B)
    elif t<c['run']:                                     # ---- protein stops
        a=c['inh'];b=c['stop'];im=stopp(t,cl((t-b)/.3) if t>b else 0);v,p=view(im,*keys(t,[(a,(142,220,1.14)),(b,(150,236,1.2)),(c['run'],(156,250,1.32))]));lb(v,t,a+.02,b,'IN HOSPITAL','',None,BLU);lb(v,t,b,c['run'],'THEY STOP','THE PROTEIN');G(v,t)
    elif t<c['musc']:                                    # ---- sugar in
        a=c['run'];im=drip(t,cl((t-a+.05)/1.1));v,p=view(im,*keys(t,[(a,(130,170,1.3)),(c['vein'],(150,232,1.12)),(c['musc'],(154,240,1.16))]));lb(v,t,a+.02,c['vein'],'SUGAR','',None,BLU);lb(v,t,c['vein'],c['musc'],'INTO HIS VEIN','',None,BLU);G(v,t)
    elif t<c['call']:                                    # ---- muscle is spared
        a=c['musc'];im=muscle(t,ss(t,a+.35,c['call']-.4));v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['call'],(156,236,1.36))]));lb(v,t,a+.02,c['call'],'SO HE KEEPS','HIS OWN MUSCLE',None,GRN);G(v,t)
    elif t<c['never']:                                   # ---- the call
        a=c['call'];im=phone(t,ss(t,a+.05,a+.45));v,p=view(im,*keys(t,[(a,(150,260,1.12)),(c['never'],(140,250,1.24))]));lb(v,t,a+.02,c['spec'],'THEY CALL','');lb(v,t,c['spec'],c['right'],'THE SPECIALIST','CENTRE',None,BLU);lb(v,t,c['right'],c['never'],'RIGHT AWAY','',None,GRN);G(v,t)
    elif t<c['stuck']:                                   # ---- never the milk
        a=c['never'];im=milkhero(t,150,228,1.18,0,0,1.);v,p=view(im,*keys(t,[(a,(150,238,1.3)),(c['stuck'],(150,236,1.14))]));lb(v,t,a+.02,c['stuck'],'THE MILK WAS','NEVER THE POISON',None,GRN);tick(v,196,120,cl((t-a-.1)/.22),1.4)
    else:                                                # ---- the wheel was stuck
        a=c['stuck'];im=broken(t,1.+(t-a),.25);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(LOOP,(186,262,1.55))]));lb(v,t,a+.02,LOOP,'THE WHEEL','WAS STUCK')
    return cuts(v,t,C,['days','feed','milk','prot','but','poi','most','onto','leaves','his','every','vom','sleep','hosp','inf','send','high','wait','inh','run','musc','call','never','stuck'])
if __name__=='__main__':main('brokenwheel',frame,DUR,sys.argv)
