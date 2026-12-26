"""A date stone in his shoe and he can't feel it: numb feet, a silent sore, and why no pain is no proof."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/datestone']
from scen import *
C,DUR=cues('datestone',dict(since=('hes been',0,-.10),why=('why hasnt',0,-.08),nobody=('because nobody',0,-.08),years=('years of',0,-.10),longest=('the longest',0,-.10),reach=('the ones that',0,-.05),so=('so the stone',0,-.08),same=('on the same',0,-.05),stop=('youd stop',0,-.08),work=('he goes',0,-.08),eve=('by evening',0,-.08),opened=('the skin has',0,-.04),still=('still no',0,-.08),art=('and if his',0,-.10),rep=('it cant',0,-.05),hole=('the hole',0,-.10),germs=('germs move',0,-.05),cost=('thats how',0,-.08),foot=('cost a man',0,-.05),say=('hell say',0,-.10),fine=('my feet',0,-.05),never=('they never',0,-.05),proof=('that isnt',0,-.08),dmg=('it can be',0,-.10),dont=('so dont',0,.12),test=('test it',0,-.06),press=('press a',0,-.12),feel=('can you',0,-.08),year=('every year',0,-.06),both=('both feet',0,-.05),home=('at home',0,-.10),sore=('and a sore',0,-.08),walk=('dont walk',0,-.05),seen=('get it seen',0,-.08),now=('now',0,-.03),tip=('he tips',0,-.10),falls=('something falls',0,-.02),hurt=('and it never',0,-.08)),tail=1.0)
c=C;LOOP=round(DUR-.50,3);SX=172.;BX0=395
def L_(v,t,a,b,s1,s2,ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
WD_=[(0,0),(c['so'],0),(c['stop'],2),(c['eve'],3),(c['opened'],3.2),(c['opened']+.7,5),(c['art'],5),(c['rep'],5.4),(c['hole'],5.8),(c['germs'],8),(c['cost'],9),(c['foot']+.5,10)]
WL=lambda t:float(np.interp(t,[a for a,_ in WD_],[b for _,b in WD_]))
def frame(t):
    t=float(t)
    if t<c['since'] or t>=c['hurt']:
        im=closebg(BX0)
        if t<c['since']:
            hit=.26;u=cl(t/hit);l=112*(1-u*u);q=t-hit;a=lp(-13,0,ss(u,0,1));sq=max(0,q)
            ty=cutshoe(im,SX,l+(3*math.exp(-sq*9)*math.sin(sq*40) if q>0 else 0),a,ringk=cl(1-q/.4) if q>0 else 0,t=t)
            if q>.4:p=((q-.4)*1.4)%1;ring(im,SX,ty,12+44*p,(255,236,170) if p<.5 else (230,150,90),2 if p<.5 else 1)
            puff(im,SX,q);dx,dy=shake(q,5) if q>0 else (0,0)
            v,p_=view(im,*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(0,(150,262,1.11)),(hit,(150,270,1.14)),(.7,(152,276,1.16)),(c['since'],(160,300,1.38))])));LB(v,t,.05,c['since']-.04,'A DATE STONE','IN HIS SHOE',None,RED,40)
        else:
            a=c['hurt'];q=t-a;e=cl((t-LOOP)/(DUR-LOOP-.03));r=max(0,q);ye=G0-(CH_-1-CA[1])-112
            if e>0:cutshoe(im,SX,lp(330,112,ss(e,0,.9)),-13,bare=e<1)
            x=lp(100,SX,e);y=lp(G0-3,ye,e)-22*math.sin(math.pi*e)
            if e<1:
                k=(((X-x)/16)**2+((Y-G0-2)/4)**2<1)&(DZ<.7);im[k]=u8(im[k]*.5);stone(im,x,y,(e*360)%180 if e>0 else 4*abs(math.sin(r*3))*math.exp(-r),lp(.86,.6,e))
            if e<=0:p=(q*.9)%1;ring(im,x,y,16+30*p,(255,236,170) if p<.5 else (230,150,90),2 if p<.5 else 1)
            v,p_=view(im,*keys(t,[(a,(118,376,2.0)),(LOOP-.05,(124,372,1.85)),(DUR,(150,262,1.11))]));L_(v,t,'hurt',LOOP,'AND IT NEVER','HURT AT ALL',None,GOLD,384)
    elif t<c['why']:
        a=c['since'];q=t-a;v,p=view(street(t,40+q*232,.1+q*.90),*keys(t,[(a,(150,250,1.11)),(c['why'],(150,240,1.16))]));L_(v,t,'since','why','SINCE BREAKFAST','',None,GOLD,24)
    elif t<c['nobody']:
        a=c['why'];v,p=view(bigshoe(t),*keys(t,[(a,(156,290,1.12)),(c['nobody'],(152,318,1.5))]));L_(v,t,'why','nobody',"WHY HASN'T HE","TAKEN IT OUT?",None,RED,40)
    elif t<c['years']:
        a=c['nobody'];im=np.roll(BGS,int(-(t-a)*60),1);v,p=view(face(t,im,0,brow=(.15,.15),gaze=(1.5*math.sin(t*2),0)),*keys(t,[(a,(150,250,1.12)),(c['years'],(150,236,1.24))]));L_(v,t,'nobody','years','NOBODY','TOLD HIM',None,RED)
    elif t<c['longest']:
        a=c['years'];q=t-a;v,p=view(nerve(t,q,ss(t,a+.3,c['longest']-.1)*.80),*keys(t,[(a,(170,236,1.35)),(c['longest'],(150,250,1.12))]));L_(v,t,'years',a+1.02,'YEARS OF','HIGH SUGAR',None,TEAL);L_(v,t,a+1.02,'longest','WORE OUT','HIS NERVES',None,RED)
    elif t<c['so']:
        a=c['longest'];b=c['reach'];s=ss(t,a+.35,b+.6)
        if t<b:im=legs(t,'wide',lp(1.03,.72,s),lp(20,142,s));z=keys(t,[(a,(150,250,1.10)),(b,(150,300,1.25))])
        else:im=legs(t,'feet',lp(.95,.66,ss(t,b,b+.8)),lp(110,232,ss(t,b,b+.9)));z=keys(t,[(b,(150,290,1.12)),(c['so'],(150,306,1.16))])
        v,p=view(im,*z);L_(v,t,'longest','reach','THE LONGEST','WENT FIRST',None,GOLD,40);L_(v,t,'reach','so','THE ONES THAT','REACH HIS FEET',None,GOLD,40)
    elif t<c['stop']:
        a=c['so'];q=t-a;x,l,an,sc=gait(q+.10);im=closebg(60+q*200);cutshoe(im,150+x,l,an,ringk=cl(1-sc/.34) if sc<.4 else 0,t=t);puff(im,150+x,sc,14);dx,dy=shake(sc,3) if q>.2 else (0,0);v,p=view(im,*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(a,(140,290,1.12)),(c['same'],(146,300,1.16)),(c['same']+.4,(150,320,1.34)),(c['stop'],(150,326,1.4))])));hud(v,t,WL(t),q)
        L_(v,t,'so','same','THE STONE PRESSES','STEP AFTER STEP',None,GOLD,82);L_(v,t,'same','stop','ON THE','SAME SPOT',None,RED,82)
    elif t<c['work']:
        a=c['stop'];q=t-a;u=1-ss(t,a+.08,a+.5);im=legs(t,'side',2.,0,(u,1.));v,p=view(im,*keys(t,[(a,(160,300,1.16)),(c['work'],(150,270,1.10))]));L_(v,t,'stop','work',"YOU'D STOP",'',None,TEAL,40)
    elif t<c['eve']:
        a=c['work'];q=t-a;v,p=view(street(t,470+q*232,.3+q*.90,mx=230),*keys(t,[(a,(150,250,1.11)),(c['eve'],(150,246,1.14))]));hud(v,t,WL(t));L_(v,t,'work','eve','HE GOES','TO WORK',None,GOLD,384)
    elif t<c['opened']:
        a=c['eve'];q=t-a;v,p=view(street(t,680+q*200,.5+q*.78,True,230),*keys(t,[(a,(150,250,1.11)),(c['opened'],(156,256,1.16))]));hud(v,t,WL(t));L_(v,t,'eve','opened','BY EVENING','',None,RED,400)
    elif t<c['art']:
        a=c['opened'];b=c['still'];pr=.72+.28*max(0,math.sin((t-a)*7));o=.38*ss(t,a+.10,a+.75);im=section(t,pr,o,q=t-a,fail=(t-b-.05)%.95 if t>b+.05 else None);v,p=view(im,*keys(t,[(a,(150,340,1.42)),(b,(150,326,1.30)),(b+.3,(138,318,1.30)),(c['art'],(130,318,1.32))]));hud(v,t,WL(t));L_(v,t,'opened','still','THE SKIN','HAS OPENED',None,RED,384);L_(v,t,'still','art','STILL','NO MESSAGE',None,GOLD,384)
    elif t<c['hole']:
        a=c['art'];b=c['rep']
        if t<b:v,p=view(artery(t),*keys(t,[(a,(150,180,1.12)),(a+.5,(150,224,1.30)),(b,(150,250,1.22))]))
        else:v,p=view(section(t,.72,.42+.03*math.sin(t*3)),*keys(t,[(b,(150,322,1.30)),(c['hole'],(150,326,1.36))]))
        hud(v,t,WL(t));L_(v,t,'art','rep','IF ARTERIES ARE','NARROW TOO',None,RED,384);L_(v,t,'rep','hole',"IT CAN'T",'REPAIR ITSELF',None,RED,384)
    elif t<c['cost']:
        a=c['hole'];b=c['germs'];o=lp(.42,1.,ss(t,a+.1,b));im=section(t,.8,o,germ=max(0,(t-b)*1.25+.12) if t>b-.1 else 0,bone=ss(t,b+.45,b+.8));v,p=view(im,*keys(t,[(a,(150,326,1.36)),(b,(150,306,1.18)),(c['cost'],(150,296,1.14))]));hud(v,t,WL(t));L_(v,t,'hole','germs','THE HOLE','GETS DEEPER',None,RED,384);L_(v,t,'germs','cost','GERMS','MOVE IN',None,TEAL,384)
    elif t<c['say']:
        a=c['cost'];b=c['foot'];im=legs(t,'feet',.62,220,gone=ss(t,b+.15,b+.9));q=t-a;y=lp(60,382,cl(q/.28)**2);y-=16*abs(math.sin((q-.28)*9))*math.exp(-(q-.28)*6) if q>.28 else 0;glow(im,150,y,34,.5,(255,210,120),.3);stone(im,150,y,q*300 if q<.28 else 15,1.15);v,p=view(im,*keys(t,[(a,(150,310,1.12)),(b,(152,312,1.15)),(c['say'],(176,330,1.32))]));hud(v,t,WL(t));L_(v,t,'cost','foot','A SMALL STONE','',None,GOLD,82);L_(v,t,'foot','say','CAN COST A MAN','HIS FOOT',None,RED,82)
    elif t<c['fine']:
        a=c['say'];v,p=view(clinic(t,1 if t>a+.25 else 0),*keys(t,[(a,(150,250,1.11)),(c['fine'],(140,250,1.20))]));L_(v,t,'say','fine',"HE'LL SAY",'',None,GOLD,40)
    elif t<c['dmg']:
        a=c['fine'];b=c['proof'];talk=(.25+.55*abs(math.sin(t*11))*(.6+.4*math.sin(t*4.3))) if t<c['proof']-.12 and not(c['never']-.22<t<c['never']) else 0
        v,p=view(face(t,BGN,round(talk*6)/6,brow=(.3,.3) if t<b else (0,0),smile=.3),*keys(t,[(a,(150,250,1.12)),(b,(150,244,1.2)),(c['dmg'],(150,240,1.24))]));L_(v,t,'fine','never','"MY FEET ARE FINE','DOCTOR"',None,GOLD);L_(v,t,'never','proof','"THEY NEVER','HURT"',None,GOLD)
        if t>b:x=card(v,t-b,'NO PAIN,','NO PROBLEM',300);cross(v,t-b-.42,*x)
    elif t<c['dont']:
        a=c['dmg'];v,p=view(legs(t,'wide',.70,142),*keys(t,[(a,(150,290,1.16)),(c['dont'],(150,350,1.42))]));L_(v,t,'dmg','dont','IT CAN BE','THE DAMAGE',None,RED,40)
    elif t<c['press']:
        a=c['dont'];b=c['test'];im=SOI.copy();
        if t>b:
            for x,y in SP:p=((t-b)*1.6)%1;ring(im,x,y,8+26*p,(255,250,220),2);glow(im,x,y,18,.6,(255,240,170),.4)
        v,p=view(im,*keys(t,[(a,(150,240,1.11)),(b,(150,238,1.16)),(c['press'],(160,230,1.26))]));L_(v,t,'dont','test',"DON'T ASK",'THE FOOT',None,RED);L_(v,t,'test','press','TEST IT','',None,TEAL)
    elif t<c['feel']:
        a=c['press'];q=t-a;x,y=SP[0];v,p=view(testfoot(t,q),*keys(t,[(a,(165,250,1.22)),(a+.5,(202,240,1.62)),(c['feel'],(206,234,1.74))]));L_(v,t,'press','feel','PRESS A THIN','NYLON THREAD',None,TEAL)
    elif t<c['year']:
        a=c['feel'];v,p=view(face(t,BGN,0,open=(.04,.04),brow=(.25,.25)),*keys(t,[(a,(150,222,1.32)),(c['year'],(150,218,1.4))]));L_(v,t,'feel','year','CAN YOU','FEEL THAT?',None,GOLD)
    elif t<c['home']:
        a=c['year'];b=c['both'];im=SOI.copy()
        for i,(x,y) in enumerate(SP[::-1]):tick(im,x+(-22 if i==0 else 22),y+70,20,t-b-i*.17)
        v,p=view(im,*keys(t,[(a,(150,226,1.10)),(c['home'],(150,240,1.14))]));q=t-a-.12;leaf(v,93,26,q%.42 if 0<q<.84 else 0,0);L_(v,t,'both','home','BOTH FEET','',None,TEAL,384)
    elif t<c['sore']:
        a=c['home'];v,p=view(homefeet(t,t-a),*keys(t,[(a,(150,270,1.11)),(c['sore'],(150,310,1.26))]));week(v,t,a+.55,.13);L_(v,t,'home','sore','LOOK AT THEM','EVERY DAY',None,TEAL,384)
    elif t<c['seen']:
        a=c['sore'];b=c['walk'];im=SOI.copy();x,y=SP[0];sore(im,x,y,1.);p=((t-a)*1.3)%1;ring(im,x,y,18+18*p,(255,246,210),2 if p<.6 else 1)
        v,p_=view(im,*keys(t,[(a,(172,226,1.5)),(b,(178,222,1.9)),(c['seen'],(172,226,1.7))]));L_(v,t,'sore','walk','AND A SORE?','',None,RED);L_(v,t,'walk','seen',"DON'T WALK",'ON IT',None,RED)
        if t>b:
            u=ss(t,b,b+.14);bx=(24,int(lp(-110,28,u)),144,int(lp(-20,118,u)))
            if bx[1]>0:
                v[bx[1]+4:bx[3]+4,28:148]=(14,10,24);v[bx[1]-2:bx[3]+2,22:146]=(24,14,30);v[bx[1]:bx[3],24:144]=CREAM[100:190,100:220];I,m=SH['tip'][0];paste(v,I[70:260,60:290],m[70:260,60:290],84,bx[1]+46,1.) if False else paste(v,*[cv2.resize(z,None,fx=.55,fy=.55,interpolation=0) if z.ndim==3 else cv2.resize(z.astype(np.uint8),None,fx=.55,fy=.55,interpolation=0)>0 for z in(I,m)],84,bx[1]+38);cross(v,t-b-.18,*bx)
    elif t<c['tip']:
        a=c['seen'];b=c['now'];im=clinic(t,0);x,y=CL_['foot'];ring(im,x,y,14+24*(((t-a)*1.5)%1),(255,246,190),2);v,p=view(im,*keys(t,[(a,(160,270,1.14)),(b,(190,300,1.36)),(c['tip'],(196,306,1.5))]));L_(v,t,'seen','now','GET IT SEEN','',None,TEAL,40);L_(v,t,'now','tip','NOW','',None,RED,40)
    else:
        a=c['tip'];f=c['falls'];im=closebg(BX0);k=keys(t,[(a,(0,0,1)),(a+.25,(0,0,1)),(f-.15,(6.4,0,1)),(f,(7,0,1)),(c['hurt'],(7,0,1))])[0];jig=4*math.sin(t*34)*ss(t,f-.45,f-.3)*(1-ss(t,f-.05,f+.05));y=lp(330,240,ss(t,a+.05,f-.3))
        q=t-f;tipshoe(im,t,k,0,1.,150,y+jig)
        if q>0:
            g=1250.;h=G0-3-308;t1=math.sqrt(2*h/g);sy=q
            if q<t1:yy=308+.5*g*q*q;x=118-q*20
            else:z=q-t1;T2=.30;e=.52**int(z/T2) if z<T2*3 else 0;w=(z%T2)/T2;yy=G0-3-46*e*4*w*(1-w)*.5;x=max(100,112-z*26)
            kk=(((X-x)/14)**2+((Y-G0-2)/4)**2<1)&(DZ<.6);im[kk]=u8(im[kk]*.5);stone(im,x,yy,(q*620)%360 if q<t1+.55 else 0,.86)
            if 0<q-t1<.22:ring(im,x,G0-2,8+(q-t1)*200,(255,240,190),2)
        v,p=view(im,*keys(t,[(a,(150,280,1.12)),(f,(150,290,1.18)),(f+.25,(138,330,1.30)),(c['hurt'],(118,370,1.75))]));L_(v,t,'tip','falls','HE TIPS UP','HIS SHOE',None,GOLD,384);L_(v,t,'falls','hurt','SOMETHING','FALLS OUT',None,RED,394)
    return cuts(v,t,C,['since','why','nobody','years','longest','so','stop','work','opened','art','rep','cost','say','fine','dmg','dont','press','feel','year','home','sore','seen','tip'])
if __name__=='__main__':main('datestone',frame,DUR,sys.argv)
