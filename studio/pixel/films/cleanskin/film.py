import sys;sys.path[:0]=['/home/claude/px/vid/cleanskin','/home/claude/px']
from cs_scen import *
import cs_scen as S
C,DUR=cues('cleanskin',dict(rash=('theres no rash',0,-.06),so=('so what is',0,-.10),look=('look closely',0,-.10),lines=('straight lines',0,-.08),reach=('wherever his',0,-.10),made=('he made',0,-.10),stop=('so stop',0,-.10),itch=('an itch',0,-.08),some=('and something',0,-.08),ring=('is ringing',0,-.10),fol=('follow it',0,-.12),emp=('it empties',0,-.12),pipe=('small pipe',0,-.10),blk=('block that',0,-.12),back=('and the waste',0,-.10),into=('into the blood',0,-.05),drift=('it drifts',0,-.10),all=('all over',0,-.10),bef=('that can happen',0,-.06),dry=('skin is common',0,-.60),fair=('so a cream',0,-.06),no=('but no cream',0,-.10),only=('and it isnt',0,-.12),kid=('failing',0,-.10),thy=('thyroid',0,-.42),iron=('low iron',0,-.12),dis=('a blood disease',0,-.12),tab=('or a new',0,-.06),noras=('with no rash',0,-.46),take=('take blood',0,-.08),lose=('losing',0,-.10),sweat=('or sweating',0,-.08),week=('go this',0,-.06),preg=('pregnant',0,-.10),yel=('or turning',0,-.04),today=('go today',0,-.05),he=('he can stop',0,-.12),never=('the itch was',0,-.12)),tail=1.0)
c=C;LOOP=DUR-.42
def LV(t):
    """how many bells ring : none while the bile runs, five once the waste is in the blood"""
    return float(np.interp(t,[0,.12,.5,c['emp']-.02,c['emp'],c['drift'],c['drift']+1.5],[2,2.6,5,5,0,0,5]))
rake=lambda t,f=2.5:.5-.5*math.cos(t*2*math.pi*f)
vw=lambda im,k:view(im,k[0],k[1],max(1.11,k[2]))
def slide(a,b,q):
    """push from one niche to the next"""
    d=int(round(W*ss(q,0,1)));return np.concatenate([a[:,d:],b[:,:d]],1) if d<W else b
def tag(v,q,s,y,col):banner(v,q,s,y,col,False)
def frame(t):
    t=float(t)
    if t<c['rash'] or t>=LOOP:
        if t>=LOOP:u=1-ss(t,LOOP,DUR-.04);im=fore(t,1.,.0,.9*u,0);im=im;v,p=vw(im,(156,262,1.30));LVv=5
        else:
            g=ss(t,.05,.26);u=g if t<.3 else rake(t-.3+.2);im=fore(t,g,u,0,0 if t<.7 else (1 if t<1.1 else 2));v,p=vw(im,keys(t,[(0,(156,262,1.30)),(.3,(160,264,1.36)),(c['rash'],(166,268,1.52))]))
        LB(v,t,.04,c['rash']-.04,'SIX WEEKS','OF SCRATCHING',None,PNK)
    elif t<c['so']:
        a=c['rash'];aw=ss(t,a-.05,a+.35);im=fore(t,1.,.9,aw,2);v,p=vw(im,keys(t,[(a,(166,268,1.52)),(c['so'],(156,256,1.40))]));q=ss(t,a+.05,a+.35);x,y=lp(300,132,q),lp(420,204,q);lens(v,x,y,66,S.SKN_,1.15,140+20*math.sin(t*1.3),200+14*t);LB(v,t,a+.02,c['so']-.04,'NO RASH','',None,GRN)
    elif t<c['look']:
        a=c['so'];v,p=vw(person(t),keys(t,[(a,(150,262,1.14)),(c['look'],(158,226,1.36))]));LB(v,t,a+.02,c['look']-.04,'SO WHAT IS HE','SCRATCHING?',None,AMB)
    elif t<c['lines']:
        a=c['look'];im=fore(t,1.,None,1,3);v,p=vw(im,keys(t,[(a,(150,232,1.4)),(c['lines'],(164,250,1.6))]));MC=(tip(1,.3)+tip(2,.3))/2;b=p(*MC);q=ss(t,a+.05,a+.4);lens(v,lp(-60,b[0],q),lp(330,b[1],q),70,im,2.8,*MC);LB(v,t,a+.02,c['lines']-.04,'LOOK AT','THE MARKS',None,PNK)
    elif t<c['reach']:
        a=c['lines'];im=shoulder(t,ss(t,a+.02,a+.6));v,p=vw(im,keys(t,[(a,(150,300,1.2)),(c['reach'],(160,352,1.6))]));LB(v,t,a+.02,c['reach']-.04,'STRAIGHT','LINES',None,PNK)
    elif t<c['made']:
        a=c['reach'];im=back(t,ss(t,a+.05,a+.9));v,p=vw(im,keys(t,[(a,(150,240,1.12)),(c['made'],(150,262,1.22))]));LB(v,t,a+.02,c['made']-.04,'ONLY WHERE HIS','NAILS CAN REACH',None,PNK)
    elif t<c['stop']:
        a=c['made'];im=fore(t,1.,rake(t-a,2.0),0,3);v,p=vw(im,keys(t,[(a,(180,284,2.1)),(c['stop'],(172,280,1.8))]));LB(v,t,a+.02,c['stop']-.04,'HE MADE THOSE','HIMSELF',None,PNK)
    elif t<c['itch']:
        a=c['stop'];im,y0=section(t,lp(250,330,ss(t,a+.45,c['itch'])),1.,.0);v,p=vw(im,keys(t,[(a,(150,90,2.2)),(a+.5,(150,150,1.5)),(c['itch'],(150,250,1.14))]));LB(v,t,a+.02,c['itch']-.04,'STOP LOOKING','AT THE SKIN',None,AMB)
    elif t<c['some']:
        a=c['itch'];im,y0=section(t,lp(330,400,ss(t,a,c['some'])),1.,.3);v,p=vw(im,keys(t,[(a,(150,250,1.14)),(c['some'],(150,234,1.5))]));LB(v,t,a+.02,c['some']-.04,'AN ITCH IS','ONLY A SIGNAL',None,AMB)
    elif t<c['ring']:
        a=c['some'];im,y0=section(t,lp(420,530,ss(t,a,a+.5)),1.,1.,ss(t,a+.2,c['ring']));v,p=vw(im,keys(t,[(a,(150,270,1.5)),(c['ring'],(150,340,1.25))]));LB(v,t,a+.02,c['ring']-.04,'SOMETHING IN','HIS BLOOD',None,RED)
    elif t<c['fol']:
        a=c['ring'];v,p=vw(bigbell(t,1.),keys(t,[(a,(150,230,1.3)),(c['fol'],(150,240,1.12))]));LB(v,t,a+.02,c['fol']-.04,'IS RINGING','THE BELL',None,AMB)
    elif t<c['emp']:
        a=c['fol'];im,L=torso(t,ss(t,a+.05,a+.8),ss(t,a+.45,a+.85));v,p=vw(im,keys(t,[(a,(196,236,1.4)),(a+.6,(150,250,1.2)),(c['emp'],(L[0]+8,L[1]+16,2.1))]));LB(v,t,a+.02,c['emp']-.04,'FOLLOW IT DOWN','TO THE LIVER',None,RED)
    elif t<c['blk']:
        a,b=c['emp'],c['pipe'];im=organs(t,ss(t,a+.15,a+.55),ss(t,a+.2,b+.2));v,p=vw(im,keys(t,[(a,(130,200,1.14)),(b,(150,210,1.3)),(c['blk'],(152,274,1.9))]));LB(v,t,a+.02,b-.04,'IT EMPTIES','ITS WASTE',None,AMB);LB(v,t,b,c['blk']-.04,'DOWN A SMALL PIPE','AS BILE',None,AMB)
    elif t<c['back']:
        a=c['blk'];im=organs(t,1.,1.,ss(t,a+.05,a+.40));d=shake(t-a-.32,7);v,p=vw(im,(156+d[0],290+d[1],lp(1.7,1.95,ss(t,a,c['back']))));LB(v,t,a+.02,c['back']-.04,'BLOCK','THAT PIPE',None,RED)
    elif t<c['drift']:
        a,b=c['back'],c['into'];lev=lp(440,150,cl((t-a+.05)/(b-a+.15)));im=overflow(t,lev,ss(t,b-.05,b+.35));v,p=vw(im,keys(t,[(a,(150,380,1.4)),(b,(150,190,1.35)),(c['drift'],(150,160,1.22))]));LB(v,t,a+.02,b-.04,'THE WASTE','BACKS UP',None,AMB);LB(v,t,b,c['drift']-.04,'INTO THE','BLOOD',None,RED)
    elif t<c['all']:
        a=c['drift'];im,y0=section(t,lp(540,440,ss(t,a,c['all'])),ss(t,a+.3,a+.9),1.,cl((t-a)*1.4));v,p=vw(im,keys(t,[(a,(150,330,1.3)),(c['all'],(150,210,1.42))]));LB(v,t,a+.02,c['all']-.04,'PAST THE','ITCH NERVES',None,AMB)
    elif t<c['bef']:
        a=c['all'];v,p=vw(allover(t,ss(t,a-.2,a+.75)),keys(t,[(a,(150,190,1.5)),(c['bef'],(150,258,1.13))]));LB(v,t,a+.02,c['bef']-.04,'ALL OVER','HIS BODY',None,AMB)
    elif t<c['dry']:
        a=c['bef'];v,p=vw(eye(t,0.),keys(t,[(a,(140,226,1.3)),(c['dry'],(126,214,1.66))]));LB(v,t,a+.02,c['dry']-.04,'CAN HAPPEN BEFORE','YELLOW EYES',None,GRN)
    elif t<c['no']:
        a,b=c['dry'],c['fair'];im=fore(t,1.,None,1,3,ss(t,a+.35,c['no']-.45),1-ss(t,a+.05,a+.38));v,p=vw(im,keys(t,[(a,(190,220,1.14)),(b,(172,232,1.28)),(c['no'],(176,260,1.5))]));LB(v,t,a+.02,b-.04,'DRY SKIN','IS COMMON',None,BLU);LB(v,t,b,c['no']-.04,'A CREAM IS A','FAIR FIRST TRY',None,GRN)
    elif t<c['only']:
        a=c['no'];im,y0=section(t,lp(255,300,ss(t,a+.2,c['only'])),1.,.0,.0,1.);v,p=vw(im,keys(t,[(a,(150,150,1.3)),(c['only'],(150,262,1.13))]));B=card(v,t-a-.02,'CREAM WILL','FIX THIS ITCH',84);cross(v,t-a-.42,*B);LB(v,t,a+.1,c['only']-.04,'NO CREAM','REACHES A LIVER',None,RED)
    elif t<c['noras']:
        K=[c['only'],c['kid'],c['thy'],c['iron'],c['dis'],c['tab'],c['noras']];i=max(j for j in range(6) if t>=K[j]);q=t-K[i]
        if i==0:
            im=board(t,lambda j:j==0 or t>c['only']+.45+j*.10);v,p=vw(im,keys(t,[(K[0],(150,262,1.12)),(K[1],(168,240,1.3))]));LB(v,t,K[0]+.02,K[1]-.04,"IT ISN'T ONLY",'THE LIVER',None,AMB)
        else:
            im=cell(i,t,ss(q,.05,.2));im=slide(cell(i-1,t,1.),im,q/.20) if q<.20 else im;v,p=vw(im,(150,lp(242,244,q),1.12+.03*ss(q,.1,1.)))
    elif t<c['lose']:
        a,b=c['noras'],c['take'];v,p=vw(tube(t,ss(t,b-.05,b+.45),0),keys(t,[(a,(150,262,1.12)),(c['lose'],(150,262,1.14))]));n=0 if t<b+.05 else (t-b-.05)/.105;ticks(v,p,t,n);LB(v,t,a+.02,b-.04,'ITCH, BUT','NO RASH?',None,PNK);LB(v,t,b,c['lose']+.0,'TAKE BLOOD','',None,RED)
    elif t<c['sweat']:
        a=c['lose'];v,p=vw(belt(t,ss(t,a+.1,a+.55)),keys(t,[(a,(150,250,1.14)),(c['sweat'],(140,266,1.45))]));LB(v,t,a+.02,c['sweat']-.04,'LOSING','WEIGHT?',None,AMB)
    elif t<c['preg']:
        a,b=c['sweat'],c['week'];v,p=vw(pillow(t),keys(t,[(a,(150,262,1.14)),(c['preg'],(150,262,1.36))]));LB(v,t,a+.02,b-.04,'SWEATING','AT NIGHT?',None,BLU);banner(v,t-b,'GO THIS WEEK',340,(222,130,20))
    elif t<c['he']:
        a,b,d=c['preg'],c['yel'],c['today'];v=np.zeros((VH,VW,3),np.uint8);A,_=vw(her(t),(150,lp(258,264,ss(t,a,c['he'])),1.12));q=ss(t,b,b+.22);v[:]=A
        if q>0:
            E,_=vw(eye(t,ss(t,b+.10,b+.45)),(118,214,1.5));y=int(lp(VH,300,q));v[y:]=E[(np.arange(y,VH)-300+168).clip(0,VH-1)] if y<VH else v[y:];v[max(0,y-5):y]=INK;v[max(0,y-4):y-1]=(255,236,170)
        banner(v,t-a-.02,'PREGNANT?',150,(150,50,150),False,10);
        if q>.9:tag(v,t-b-.2,'TURNING YELLOW?',306,(176,120,10))
        banner(v,t-d,'GO TODAY',394,(214,36,48))
    elif t<c['never']:
        a=c['he'];m='scr' if t<a+.28 else 'still';v,p=vw(person(t,m),keys(t,[(a,(158,232,1.34)),(c['never'],(150,250,1.15))]));LB(v,t,a+.02,c['never']-.04,'HE CAN STOP','SCRATCHING',None,GRN)
    else:
        a=c['never'];im=fore(t,1.,None,1,2);v,p=vw(im,keys(t,[(a,(166,268,1.52)),(LOOP,(156,262,1.30))]));q=ss(t,a+.02,a+.3);z=ss(t,a+.45,a+1.0);o=1-ss(t,LOOP-.28,LOOP);src=S.SKN_
        if z>0:se=section(t,390,1.,1.,1.)[0];src=np.where((S.BB<z*1.02)[...,None],se,S.SKN_)
        lens(v,lp(330,136,q)+240*(1-o),lp(330,198,q),lp(60,92,z),src,1.05,150,220);LB(v,t,a+.02,LOOP-.06,'THE ITCH WAS','NEVER IN IT',None,AMB)
    hud(v,t,LV(t))
    return cuts(v,t,C,['so','look','lines','reach','made','stop','ring','fol','emp','back','drift','all','bef','dry','no','only','noras','lose','sweat','preg','he','never'])
if __name__=='__main__':main('cleanskin',frame,DUR,sys.argv)
