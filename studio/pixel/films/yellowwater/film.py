"""Sixteen hours ago her headache hit. The scan is clean. The water is not."""
import sys;sys.path[:0]=['/home/claude/px/vid/yellowwater','/home/claude/px']
from scen import *
C,DUR=cues('yellowwater',dict(hit=('it hit',0,-.06),ago=('hours ago',0,0),scan=('now her',0,-.10),clean=('clean',0,-.04),why=('so why',0,-.08),home=('home',0,-.02),bec=('because',0,-.10),hide=('hide',0,-.05),go=('go back',0,-.10),started=('it started',0,-.02),art=('on an',0,-.10),brain=('her brain',0,0),there=('theres',0,-.05),bulge=('bulge',0,-.03),burst=('bursts',0,.06),it=('it bursts',0,-.10),shoot=('blood shoots',0,-.10),around=('around the',0,-.05),onscan=('on a scan',0,-.12),fresh=('fresh',0,-.04),white=('white',0,-.05),first=('in the first',0,-.10),best=('best',0,-.12),water=('but the water',0,-.10),wash=('it washes',0,-.08),hour=('and hour',0,-.10),fades=('the white fades',0,-.04),grey=('to gray',0,-.05),came=('she came',0,-.12),gone=('the white may',0,-.10),stain=('but the blood',0,-.10),red=('as the red',0,-.05),turn=('they turn',0,-.05),yel=('yellow',0,-.05),time=('that takes',0,-.08),hosp=('so in',0,-.10),wait=('you wait',0,-.05),twelve=('12',0,-.05),head=('from the',0,-.04),take=('then take',0,-.10),lower=('from her',0,-.05),yq=('yellow',1,-.10),bled=('she has',0,-.05),find=('find that',0,-.10),before=('before it',0,-.05),drow=('if shes',0,-.10),no=('no needle',0,-.06),call=('call the',0,-.10),ask=('ask when',0,-.10),read=('then read',0,-.08)),tail=1.05)
c=C;LOOP=DUR-.78;T0=4.
RD_=(255,74,66)
def dusk(h):                                             # how dark it is, h on a 24 h clock
    h=h%24;return ss(h,17.5,20.5) if h>12 else 1-ss(h,5,7.5)
def sect_v(t,red,dens,yel,cam,flow=9.,spurt=0.,bur=True):
    im=section(t,red,dens,yel,flow,0,640);berry(im,t) if bur else 0
    v,p=camS(im,*cam);x,y=p(SRC[0]-1,SRC[1]+2)
    if spurt>0:puff(v,t,x,y,(1.75,1.2),spurt,28,26*cam[2],.40*cam[2])
    return v,p
def frame(t):
    t=float(t)
    if t<c['hit']:                                           # the plate goes
        q=t-.05;dx,dy=shake(t-.37,8);im=dining(t,max(q,-.01) if t>.05 else -.01,T0,0,ss(t,.4,.7));v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(140,268,1.13)),(.37,(140,280,1.13)),(c['hit'],(132,262,1.24))]),(dx,dy,0))]);LB(v,t,.38,c['hit']-.04,'WORST HEADACHE','OF HER LIFE',None,RED,310)
    elif t<c['scan']:                                        # sixteen hours race past on the wall clock
        a=c['hit'];k=ss(t,a+.10,c['ago']+.12);h=T0+16*k;im=dining(t,2+t-a,h,dusk(12+h),0,her=False);v,p=view(im,*keys(t,[(a,(196,150,1.16)),(a+.5,(CKX-16,CKY+60,1.52)),(c['scan'],(CKX-14,CKY+60,1.62))]));LB(v,t,a+.05,c['scan']-.05,'16 HOURS AGO','',None,GOLD);ruler(v,t,16*k,a+.05,y=236)
    elif t<c['why']:                                         # the scan builds, clean
        a=c['scan'];d=(t-a-.02)/.62;v,p=view(scan(t,.13,d),*keys(t,[(a,(140,258,1.12)),(c['why'],(134,250,1.24))]));LB(v,t,a+.05,c['why']-.04,'HER SCAN','IS CLEAN',None,GRN)
        if t>c['clean']:
            q=ss(t,c['clean'],c['clean']+.16);P=np.array([(196,96),(210,112),(242,72)],np.int32)
            for w,cc in((13,(8,30,22)),(8,(60,214,140))):cv2.polylines(v,[P[:1+int(1+q*1.01)]],False,cc,w)
        ruler(v,t,16)
    elif t<c['bec']:
        a=c['why'];v,p=view(bigface(t,MNT,.95,.75,gaze=(.0,.04)),*keys(t,[(a,(150,232,1.14)),(c['bec'],(150,226,1.24))]));LB(v,t,a+.02,c['bec']-.04,"SO WHY CAN'T",'SHE GO HOME?',None,RED,366);z=card(v,t-a-.05,'CLEAN SCAN,','GO HOME',276);cross(v,t-c['home']-.02,*z)
    elif t<c['go']:                                          # something is in there
        a=c['bec'];im=scan(t,.13);k=ss(t,a+.25,a+.7)*(.62+.12*math.sin(t*5));z=cv2.warpAffine(CT['bl'].astype(np.uint8),np.float32([[SCS,0,SCX-150*SCS],[0,SCS,SCY-262*SCS]]),(W,H),flags=0)>0;z&=(np.hypot(X-STX,Y-STY-8)<78)&(BB<k);im[z]=(214,44,50);v,p=view(im,*keys(t,[(a,(134,250,1.24)),(c['go'],(STX+4,STY+34,1.95))]));LB(v,t,a+.03,c['go']-.05,'BLOOD','CAN HIDE');ruler(v,t,16)
    elif t<c['art']:                                         # time runs back, the plate mends itself
        a=c['go'];k=ss(t,a+.10,c['started']+.10);q=lp(1.35,-.02,cl((t-a-.05)/(c['started']+.10-a-.05)));h=T0+16*(1-k);im=dining(t,q,h,dusk(12+h)*.7,0);z=ss(t,c['started']+.10,c['art']);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['started']+.1,(144,240,1.14)),(c['art'],(116,150,2.5))]))
        if k<.98:
            for i in range(5):y=int((i*103-t*700)%VH);v[y:y+2]=np.minimum(255,v[y:y+2].astype(int)+44)
        LB(v,t,a+.04,c['art']-.10,'BACK TO WHEN','IT STARTED',None,GOLD);ruler(v,t,16*(1-k))
    elif t<c['there']-.10:                                   # head to glass, then under the brain
        a=c['art'];b=c['there']-.10;k=ss(t,a+.20,b-.12);v,p=view(tilt(t,k),*keys(t,[(a,(150,236,1.14)),(b-.25,(150,240,1.12)),(b,(160,232,1.7))]));LB(v,t,a+.03,b-.02,'AN ARTERY','UNDER HER BRAIN',None,RED);ruler(v,t,0)
    elif t<c['it']:                                          # the bulge
        a=c['there']-.10;m=a+.36
        if t<m:v,p=view(BASE['bg'],*keys(t,[(a,(160,232,1.7)),(m,(176,216,3.1))]))
        else:
            im,_,d=sac(t);x,y=d['cen'];v,p=view(im,*keys(t,[(m,(150,262,1.12)),(c['it'],(x-14,y+34,1.42))]));q=(t*1.2)%1;X0,Y0=p(x,y);cv2.circle(v,(X0+5,Y0+8),int(54+20*q),(255,226,150),2)
        LB(v,t,a+.05,c['it']-.04,'A SMALL BULGE','',None,GOLD);ruler(v,t,0)
    elif t<c['shoot']:                                       # it bursts
        a=c['it'];b=c['burst'];im,(x,y),d=sac(t,t-b,.0012+.018*ss(t,b,c['shoot']+.1));dx,dy=shake(t-b,10);v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(x-20,y+20,1.42)),(b,(x-10,y+20,1.6)),(c['shoot'],(x-24,y+10,1.2))]),(dx,dy,0))]);LB(v,t,a+.03,c['shoot']-.03,'IT BURSTS','');ruler(v,t,0)
    elif t<c['onscan']:                                      # into the clear water round the brain
        a=c['shoot'];r=440*ss(t,a+.10,c['onscan']+.35)**1.35+8;v,p=sect_v(t,r,1.,0,keys(t,[(a,(SRC[0]-4,SRC[1]+20,3.3)),(a+.42,(SRC[0]-6,SRC[1]+22,2.9)),(a+1.15,(322,152,1.08)),(c['onscan'],(318,150,1.10))]),9,1);LB(v,t,a+.04,c['around']-.02,'INTO THE','CLEAR WATER',None,SKYB);LB(v,t,c['around'],c['onscan']-.05,'AROUND','THE BRAIN',None,RED);ruler(v,t,0)
    elif t<c['first']:                                       # fresh blood is white
        a=c['onscan'];d=(t-a-.02)/.55;v,p=view(scan(t,1.,d),*keys(t,[(a,(140,258,1.12)),(c['fresh'],(140,256,1.14)),(c['white'],(140,STY+44,1.46)),(c['first'],(142,STY+44,1.5))]));LB(v,t,a+.05,c['fresh']-.04,'ON A SCAN','',None,CY);LB(v,t,c['fresh'],c['first']-.05,'FRESH BLOOD','IS BRIGHT WHITE',None,RED);wedge(v,t,1,c['fresh']);ruler(v,t,.5)
    elif t<c['water']:                                       # the first six hours
        a=c['first'];h=lp(.5,6,ss(t,a+.15,c['best']-.05));v,p=view(scan(t,1-.12*ss(h,0,6)),*keys(t,[(a,(142,STY+44,1.4)),(c['water'],(138,254,1.14))]));LB(v,t,a+.03,c['best']-.55,'THE FIRST','6 HOURS',None,GOLD);LB(v,t,c['best']-.52,c['water']-.05,'THE SCAN','AT ITS BEST',None,GRN);wedge(v,t,1-.12*ss(h,0,6));ruler(v,t,h,six=1)
    elif t<c['hour']:                                        # the water keeps moving, and thins it
        a=c['water'];w=c['wash'];d=lp(.98,.50,ss(t,w-.2,c['hour']+.1));h=lp(6,8.5,ss(t,a+.1,c['hour']));v,p=sect_v(t,900,d,0,keys(t,[(a,(236,150,1.7)),(w,(262,150,1.5)),(c['hour'],(318,150,1.10))]),34)
        for i in range(7):                                   # the current, drawn as slow arrows of light
            u=(t*.32+i/7)%1;an=math.radians(lp(200,-20,u));x,y=p(322+124*math.cos(an),146-108*math.sin(an));tx,ty=math.sin(an),math.cos(an);
            if 0<x<VW and 70<y<360:q=np.array([(x+9*tx,y+9*ty),(x-6*tx+6*ty,y-6*ty-6*tx),(x-3*tx,y-3*ty),(x-6*tx-6*ty,y-6*ty+6*tx)],np.int32);cv2.fillPoly(v,[q],(236,250,255));cv2.polylines(v,[q],True,(10,30,70),1)
        LB(v,t,a+.04,w-.04,'BUT THE WATER','KEEPS MOVING',None,SKYB);LB(v,t,w,c['hour']-.05,'IT WASHES','THE BLOOD THIN',None,SKYB);ruler(v,t,h,six=1)
    elif t<c['came']:                                        # white to grey
        a=c['hour'];k=cl((t-a-.1)/(c['came']-a-.35));h=lp(8.5,16,k);v,p=view(scan(t,lp(.80,.13,k**.8)),*keys(t,[(a,(140,STY+40,1.30)),(c['came'],(142,STY+40,1.44))]));LB(v,t,a+.03,c['fades']-.04,'HOUR BY HOUR','',None,GOLD);LB(v,t,c['fades'],c['came']-.05,'WHITE FADES','TO GREY',None,(150,160,180));wedge(v,t,lp(.80,.10,k**.8));ruler(v,t,h,six=1)
    elif t<c['gone']:                                        # she came late
        a=c['came'];v,p=view(ward(t,'up',T0+4+(16),0.),*keys(t,[(a,(146,196,1.16)),(c['gone'],(146,212,1.42))]));LB(v,t,a+.03,c['gone']-.05,'SHE CAME','IN LATE',None,GOLD);ruler(v,t,16,six=1)
    elif t<c['stain']:
        a=c['gone'];v,p=view(scan(t,.13),*keys(t,[(a,(140,STY+40,1.5)),(c['stain'],(138,STY+40,1.34))]));LB(v,t,a+.03,c['stain']-.05,'THE WHITE MAY','ALREADY BE GONE');wedge(v,t,.10);ruler(v,t,16,six=1)
    elif t<c['hosp']:                                        # in the water: cells break, yellow
        a=c['stain'];b=c['red'];tm=c['time'];q=lp(-1.6,-.5,ss(t,a,b)) if t<b else -.5+(t-b)*1.42;v,p=view(water(t,q),*keys(t,[(a,(150,236,1.7)),(b,(150,232,1.45)),(c['yel'],(150,250,1.14)),(c['hosp'],(150,250,1.20))]));LB(v,t,a+.04,b-.04,'BLOOD LEAVES','A STAIN');LB(v,t,b,c['turn']-.04,'RED CELLS','BREAK OPEN');LB(v,t,c['turn'],tm-.04,'THE WATER','TURNS YELLOW',None,YE);LB(v,t,tm,c['hosp']-.05,'THAT TAKES','TIME',None,GOLD)
        if t>tm-.1:ruler(v,t,lp(0,8,ss(t,tm,c['hosp'])),tm-.1)
    elif t<c['take']:                                        # wait, in hospital, until twelve
        a=c['hosp'];h=lp(8,12,ss(t,a+.1,c['twelve']+.2));v,p=view(ward(t,'up',(T0+h)%12,1.),*keys(t,[(a,(146,214,1.13)),(c['take'],(146,196,1.24))]));LB(v,t,a+.04,c['wait']-.03,'IN HOSPITAL','',None,GRN);LB(v,t,c['wait'],c['head']-.04,'WAIT UNTIL','12 HOURS',None,GOLD);LB(v,t,c['head'],c['take']-.05,'FROM THE','HEADACHE',None,RED);ruler(v,t,h,six=0,twelve=1 if t>c['twelve']-.05 else 0)
    elif t<c['yq']:                                          # a few drops from her lower back
        a=c['take'];im=section(t,None,1.,.94,14,0,1200);i=lp(-.42,1,ss(t,a+.05,a+.58));LP.needle(im[TOP:],t,i,ss(t,a+.64,a+.78),ss(t,a+.74,a+1.1));z=LP.NP[1];v,p=camS(im,*keys(t,[(a,(180,z+4,1.02)),(a+.6,(188,z+20,1.20)),(c['yq'],(180,z+34,1.26))]));LB(v,t,a+.04,c['lower']-.03,'TAKE','A FEW DROPS',None,YE);LB(v,t,c['lower'],c['yq']-.05,'FROM HER','LOWER BACK',None,CY);ruler(v,t,16,twelve=1)
    elif t<c['find']:
        a=c['yq'];b=c['bled'];v,p=view(tubes(t,ss(t,a-.05,a+.30)),*keys(t,[(a,(150,250,1.12)),(b,(152,246,1.13)),(c['find'],(152,240,1.15))]));LB(v,t,a+.02,b-.02,'YELLOW?','',None,YE);LB(v,t,b,c['find']-.05,'SHE HAS BLED','')
    elif t<c['drow']:                                        # find the bulge
        a=c['find'];b=c['before'];im=angio(t,ss(t,a+.02,a+.60));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(ASC[0]-16,ASC[1]+46,1.75)),(c['drow'],(ASC[0]-8,ASC[1]+40,2.1))]))
        if t>a+.45:
            q=(t*1.2)%1;x,y=p(*ASC);cv2.circle(v,(x,y),24,(20,12,10),4);cv2.circle(v,(x,y),24,(255,206,80),2);cv2.circle(v,(x,y),int(24+20*q),(255,120,80) if t>b else (255,206,80),1)
        LB(v,t,a+.03,b-.03,'FIND','THAT BULGE',None,GOLD);LB(v,t,b,c['drow']-.05,'BEFORE IT','BURSTS AGAIN')
    elif t<c['call']:                                        # drowsy: no needle
        a=c['drow'];n=c['no'];k=ss(t,a+.15,n+.1)
        if t<n-.02:v,p=view(bigface(t,NGT,lp(.85,.0,k)+.12*math.sin(t*9)*(1-k),.25,0,(.05,-.12*k),0,False,16*k,-7*k,.10),*keys(t,[(a,(150,232,1.14)),(n,(150,240,1.24))]))
        else:v,p=view(ward(t,'dz',3,1.,2),*keys(t,[(n-.02,(146,222,1.36)),(c['call'],(146,232,1.52))]))
        LB(v,t,a+.03,n-.04,'GETTING DROWSY?','',None,GOLD);LB(v,t,n,c['call']-.05,'NO NEEDLE YET','')
        if t>n-.14:
            x,y=203,92;q=ss(t,n-.14,n);y=int(lp(-60,y,q));R_=46
            if y>0:
                cv2.circle(v,(x+3,y+4),R_+3,(6,8,14),-1);cv2.circle(v,(x,y),R_+3,(18,16,24),-1);cv2.circle(v,(x,y),R_,(246,241,226),-1)
                cv2.line(v,(x-40,y),(x+6,y),(18,20,34),3);cv2.line(v,(x-39,y),(x+6,y),(150,166,184),1);cv2.rectangle(v,(x+4,y-7),(x+22,y+7),(18,20,34),-1);cv2.rectangle(v,(x+6,y-5),(x+20,y+5),(70,170,230),-1);cv2.rectangle(v,(x+22,y-11),(x+28,y+11),(18,20,34),-1);cv2.rectangle(v,(x+24,y-9),(x+26,y+9),(190,226,240),-1);cross(v,t-n-.05,x-25,y-23,50,46)
    elif t<c['ask']:
        a=c['call'];v,p=view(ward(t,'call',3),*keys(t,[(a,(184,208,1.40)),(c['ask'],(200,206,1.52))]));LB(v,t,a+.03,c['ask']-.05,'CALL THE','SPECIALISTS',None,GRN)
    elif t<c['read']:
        a=c['ask'];h=T0+16*(1-ss(t,a+.05,c['read']-.1));im=dining(t,9,h,dusk(12+h)*.8,0,her=False);v,p=view(im,*keys(t,[(a,(CKX-10,CKY+60,1.55)),(c['read'],(CKX-10,CKY+66,1.7))]));LB(v,t,a+.03,c['read']-.04,'ASK WHEN','IT STARTED',None,GOLD)
    elif t<LOOP:
        a=c['read'];v,p=view(scan(t,.13,(t-a)/.22),*keys(t,[(a,(138,256,1.13)),(LOOP,(136,252,1.22))]));LB(v,t,a+.02,LOOP-.04,'THEN READ','THE SCAN',None,GRN);ruler(v,t,16,six=1)
    else:                                                    # the plate is back in her hands
        im=dining(t-DUR,-1,T0,0,0);v,p=view(im,*keys(t,[(LOOP,(136,250,1.26)),(DUR,(140,268,1.13))]))
    return cuts(v,t,C,['hit','scan','why','bec','go','art',c['there']+.26,'shoot','onscan','water','hour','came','gone','stain','hosp','take','yq','find','drow',c['no']-.02,'call','ask','read',LOOP])
if __name__=='__main__':main('yellowwater',frame,DUR,sys.argv)
