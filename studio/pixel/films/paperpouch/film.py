"""An inflamed pouch, thin as paper, and a camera that should stay in the cupboard today."""
import sys;sys.path.insert(0,'/home/claude/px/vid/paperpouch')
from scen import *
C,DUR=cues('paperpouch',dict(gut=('gut is',0,-.05),infl=('inflamed',0,-.04),own=('and you own',0,-.06),why=('so why',0,-.08),this=('this is his',0,-.08),low=('low on',0,-.05),wall=('the wall has',0,-.08),pou=('little pouches',0,-.05),weak=('out through',0,-.08),tyre=('like an old',0,-.08),one=('this one is',0,-.08),thin=('its thin',0,-.06),there=('there may',0,-.08),plug=('plugged by',0,-.06),dive=('this is diverticulitis',0,-.06),see=('to see',0,-.08),blow=('blow the',0,-.10),press=('the pressure',0,-.08),finds=('and it finds',0,-.08),pin=('a pinhole',1,-.08),tear=('tear open',0,-.05),today=('so today',0,-.02),look=('look from',0,-.08),ct=('a ct',0,-.06),thick=('thick wall',0,-.06),fat=('angry fat',0,-.06),pus=('any pocket',0,-.06),noth=('and nothing',0,-.08),turn=('the camera gets',0,-.08),settle=('things settle',0,-.10),behind=('if hes',0,-.08),scan=('or if',0,-.06),because=('because a',0,-.08),like=('look just',0,-.05),belly=('his whole',0,-.08),hard=('hard',0,-.08),call=('call the',0,-.06),other=('otherwise',0,-.08),close=('close the',0,-.05),camera=('the camera isnt',0,-.08),early=('its early',0,-.06)),tail=1.35)
c=C;SLAM=.40;SHUT=c['close']+.36;AGAIN=c['early']+.62
ease=lambda k:k*k*(3-2*k)
def hand(im,k,x,y,rot=0.,sc=1.,q=0.):
    if k=='grab':d=HND['grab'][int(round(cl(q)*3))];putl(im,d['im'],d['m'],x+150*sc,y+40*sc,sc,rot)       # x,y = the fingers, arm runs off to the right
    else:d=HND['push'];putl(im,d['im'],d['m'],x-170*sc,y,sc,rot)                                          # palm at x,y, arm from the left
def add(k,s):return [a+b for a,b in zip(k,(*s,0))]
def opening(im_t):
    """door wide open, one hand on the scope; the other slams the door. im_t = seconds from the first frame"""
    q=im_t;a=112*(1-min(1,max(0,(q-.10)/(SLAM-.10)))**1.8) if q<SLAM else 2.2*abs(math.sin((q-SLAM)*24))*math.exp(-(q-SLAM)*9);pl=ss(q,-.35,.12);bk=ss(q,.16,SLAM-.02)
    im=closet(q,a if q>.10 else 112,sx=20*pl*(1-bk),sy=-7*pl*(1-bk),sw=5*pl*(1-bk)+(6*math.exp(-(q-SLAM)*3)*math.sin((q-SLAM)*9) if q>SLAM else 0))
    if q<SLAM+.35:hand(im,'grab',lp(150,322,ss(q,.18,SLAM+.06)),lp(150,140,bk),q=.9 if q<.2 else .2,sc=.95)
    if .02<q<SLAM+.45:
        xe=CX0+DW*max(0,math.cos(math.radians(a)));hand(im,'push',lp(-10,xe-18,ss(q,.04,SLAM)) if q<SLAM else lp(xe-18,-60,ss(q,SLAM+.12,SLAM+.42)),300,sc=.86)
    return im
def frame(t):
    t=float(t);v=None
    if t<c['gut'] or t>=AGAIN:                              # grab, slam / the same hand comes back
        if t>=AGAIN:
            q=t-AGAIN;op=112*ease(cl((q-.02)/.42));im=closet(t,op);x=lp(330,150,ss(q,.12,DUR-AGAIN-.02));hand(im,'grab',x,150,q=.9*ss(q,.55,.72),sc=.95);v,p=view(im,*keys(t,[(AGAIN,(150,206,1.42)),(DUR,(150,250,1.12))]))
        else:
            im=opening(t);v,p=view(im,*add(keys(t,[(0,(150,250,1.12)),(SLAM,(150,250,1.14)),(c['gut'],(150,236,1.24))]),shake(t-SLAM,9)))
            if 0<=t-SLAM<.06:v=np.clip(v.astype(int)+60,0,255).astype(np.uint8)
            LB(v,t,-.35,c['own']-.05,'HIS GUT','IS INFLAMED')
    elif t<c['own']:                                        # his belly, low on his left
        a,b=c['gut'],c['infl'];x=lp(360,292,ss(t,a-.05,a+.32));y=360+1.6*math.sin(t*5);im=torso(t,hot=.95*ss(t,b,b+.35),hand=(x,y));dx,dy=shake(t-b,3);v,p=view(im,*add(keys(t,[(a,(160,300,1.18)),(b,(168,330,1.34)),(c['own'],(174,342,1.48))]),(dx,dy)));LB(v,t,-.35,c['own']-.05,'HIS GUT','IS INFLAMED')
    elif t<c['this']:                                       # you own a camera; why leave it in the cupboard?
        a,w=c['own'],c['why'];op=112*ease(cl((t-a-.02)/.30));k=ss(t,w+.55,w+1.1);im=closet(t,op)
        if t>w+.3:hand(im,'grab',lp(330,176,k)+3*math.sin(t*11)*k,150+2*math.sin(t*8),q=.15+.35*k,sc=.95)
        v,p=view(im,*keys(t,[(a,(150,240,1.14)),(a+.6,(150,196,1.5)),(w,(150,200,1.52)),(c['this'],(152,236,1.22))]));LB(v,t,a+.10,w-.05,'AND YOU OWN','A CAMERA',None,BLU_);LB(v,t,w,c['this']-.05,'SO WHY LEAVE IT','IN THE CUPBOARD?',None,RED)
    elif t<c['wall']:                                       # the real colon in place, down to the sigmoid
        a,l=c['this'],c['low'];im=torso(t,xr=ss(t,a+.05,a+.45),colon=ss(t,a+.15,a+.5),hot=1. if t>l else 0,shirt='shirt2');im=im if t>l else im;v,p=view(im,*keys(t,[(a,(150,290,1.12)),(l,(156,300,1.2)),(l+.7,(172,360,2.0)),(c['wall'],(172,372,2.3))]))
        if t>l:
            x,y=p(*SGX);z=(t*1.4)%1;cv2.circle(v,(x,y),int(40+26*z),(255,226,150),2)
        LB(v,t,a+.05,l-.05,'HIS COLON','THE LARGE BOWEL',None,GRN);LB(v,t,l,c['wall']-.05,'LOW DOWN','ON HIS LEFT',None,GOLD,30)
    elif t<c['weak']:                                       # pouches push out
        a,b=c['wall'],c['pou'];k=ss(t,b-.05,b+.95);f=SIG['grow'][int(round(k*8))];im=SBG.copy();o=grow(f['m'],5)&~f['m'];im[o]=OL;im[f['m']]=f['im'][f['m']];v,p=view(im,*keys(t,[(a,(170,250,1.12)),(b,(160,280,1.2)),(c['weak'],(150,300,1.55))]));LB(v,t,a+.03,b+.05,'THE WALL','',None,GOLD);LB(v,t,b+.1,c['weak']-.04,'LITTLE POUCHES','BULGE OUT',p(192,340) if t>b+.6 else None,GOLD)
    elif t<c['tyre']:                                       # through the gaps in the muscle
        a=c['weak'];im=seqf('infl',0);q=.5+.5*math.sin(t*9);v,p=view(im,*keys(t,[(a,(160,215,1.5)),(c['tyre'],(160,206,1.9))]))
        x0,y0=p(139,197);x1,_=p(181,197)
        for th,co in((7,OL),(3,(255,226,120))):
            cv2.line(v,(x0+4,y0),(x1-4,y0),co,th)
            for x,s in((x0,1),(x1,-1)):cv2.line(v,(x,y0-13),(x,y0+13),co,th);d_=int(4*q);cv2.line(v,(x+s*3,y0),(x+s*(10+d_),y0-8),co,th);cv2.line(v,(x+s*3,y0),(x+s*(10+d_),y0+8),co,th)
        LB(v,t,a,c['tyre']-.04,'WEAK SPOTS','IN THE MUSCLE',None,GOLD)
    elif t<c['one']:                                        # an old tyre does the same
        a=c['tyre'];q=t-a;rot=-1.0*(1-ss(q,-.1,.62));im=tyre(t,rot,ss(q,.38,.92));dx,dy=shake(q-.6,4);v,p=view(im,*add(keys(t,[(a,(150,260,1.14)),(a+.6,(150,230,1.28)),(c['one'],(150,200,1.55))]),(dx,dy)));LB(v,t,a+.05,c['one']-.05,'LIKE AN OLD','BICYCLE TYRE',None,GOLD)
    elif t<c['see']:                                        # one is inflamed, thin, plugged
        a,th,h,pl,d=c['one'],c['thin'],c['there'],c['plug'],c['dive'];im=seqf('infl',ss(t,a+.1,a+.95));px,py=SE.hole(.1,1.);wob=.6*math.sin(t*5)
        if t>pl-.5:
            q=ss(t,pl-.05,pl+.3);
            if t>pl-.05:plug(im,.1,1.1*(1-q),t)
        r=36;cy=SE.geo(.1,1.)[3]
        for i in range(12):                                 # angry sparkle of white cells in the fat, slow
            an=i*.55+.25*math.sin(t*.7+i);rr=58+10*math.sin(t*1.1+i*2);x,y=160+rr*math.cos(an),cy+rr*math.sin(an)
            if y>cy-6 and t>a+.6:M.blob(im,x,y,3.4,3.2,hx('5a5078 a49cc8 e8e4fa ffffff'),(40,20,50))
        v,p=view(im,*keys(t,[(a,(160,220,1.25)),(a+.8,(160,252,1.7)),(th,(162,262,2.0)),(h,(px-6,py-6,2.9)),(pl,(px-2,py,3.1)),(pl+.8,(px,py-4,2.6)),(d,(160,250,1.6)),(c['see'],(160,240,1.4))]))
        if th<t<h:
            w=.5+.5*math.sin(t*10)
            for x,y,s in((160,cy+47,1),(160,cy+31,-1)):x0,y0=p(x,y);y1=y0+int(s*(5+3*w));cv2.line(v,(x0,y1+s*16),(x0,y1),OL,7);cv2.line(v,(x0,y1+s*16),(x0,y1),(255,250,220),3);P=np.array([(x0,y1-s*7),(x0-8,y1+s*2),(x0+8,y1+s*2)],np.int32);cv2.fillPoly(v,[P],(255,250,220));cv2.polylines(v,[P],True,OL,1)
        LB(v,t,a+.03,th-.05,'THIS ONE','IS INFLAMED',None,RED);LB(v,t,th,h-.05,'THIN','AS PAPER',None,RED,40);LB(v,t,h,pl-.05,'MAYBE ALREADY','A PINHOLE',p(px+1,py+1),RED,40);LB(v,t,pl,d-.05,'PLUGGED BY','THE FAT OUTSIDE',p(px+10,py+14) if t>pl+.35 else None,GOLD,40);LB(v,t,d,c['see']-.05,'DIVERTICULITIS','',None,RED)
    elif t<c['today']:                                      # what if we looked today
        a,b,pr,f,pn,te=c['see'],c['blow'],c['press'],c['finds'],c['pin'],c['tear'];P=.05+.23*ss(t,b,pr)+.42*ss(t,pr,f)+.24*ss(t,f,pn+.6)+.06*ss(t,pn+.6,te)
        if t<b-.55:                                         # collapsed: nothing to see
            im=TUN['blow'][int(3*ss(t,a,b))].copy();v,p=view(im,150,250,lp(1.12,1.2,ss(t,a,b)));v=scopeframe(v);v=whatif(v,t);LB(v,t,a+.05,b+.03,'TO SEE ANYTHING','IT NEEDS AIR',None,BLU_)
        elif t<pr:                                          # air opens it
            k=ss(t,b-.05,pr-.15);im=TUN['blow'][int(round(k*21))].copy();r=np.random.default_rng(4)
            for i in range(30):
                q=(t*1.5+i*.37)%1;an=r.uniform(0,6.28);d_=8+230*q**1.5
                if t>b-.05:x,y=150+d_*math.cos(an),262+d_*math.sin(an);cv2.circle(im,(int(x),int(y)),int(1+6*q)+1,(20,50,80),-1);cv2.circle(im,(int(x),int(y)),int(1+6*q),(190,236,255),-1)
            v,p=view(im,*add((150,250,lp(1.2,1.12,k)),shake((t-b)%.2,1.5) if t>b else (0,0)));v=scopeframe(v);v=whatif(v,t);dial(v,t,P,t0=b);LB(v,t,a+.05,b+.03,'TO SEE ANYTHING','IT NEEDS AIR',None,BLU_);LB(v,t,b+.1,pr-.04,'AIR BLOWS','THE COLON OPEN',None,BLU_)
        else:
            k=cl((P-.28)/.67);tr=ss(t,te-.02,te+.18);n=.1+.9*k
            im=seqf('press',k) if tr<=0 else seqf('tear',tr);tip=lp(60,96,ss(t,pr,f));air(im,tip,150-0*k,t,pr-.6,n);scope(im,tip,150+2*k,t,1.,3*math.sin(t*2))
            if te>t:plug(im,n,.10*ss(t,pn,te),t,.2+1.8*ss(t,f,te))
            else:spray(im,1.,t,te);plug(im,1.,1.35*ss(t,te-.02,te+.30)+.5*(t-te),t)
            if t<te:push(im,n,t,k)
            hx0,hy0=SE.hole(n,1.);j=1.6*ss(t,pn,te);v,p=view(im,*add(keys(t,[(pr,(150,200,1.12)),(f,(150,215,1.16)),(f+.5,(160,250,1.45)),(pn,(172,288,1.7)),(te,(hx0-8,hy0-16,2.2)),(c['today'],(hx0,hy0-6,2.0))]),(j*math.sin(t*61),j*math.cos(t*53)) if t<te else shake(t-te,9)));v=whatif(v,t);dial(v,t,P)
            LB(v,t,pr,f-.05,'THE PRESSURE','CLIMBS',None,RED);LB(v,t,f,pn-.05,'IT FINDS THE','WEAKEST SPOT',p(hx0,hy0) if t>f+.5 else None,RED);LB(v,t,pn,te-.03,'A SEALED PINHOLE','COULD...',None,RED);LB(v,t,te,c['today']-.02,'TEAR OPEN','',None,RED)
            if 0<=t-te<.5 and int(t*12)%2:edge(v,(255,60,70))
        if t<a+3 or True:tagw(v)
    elif t<c['look']:                                       # rewind, cross it out
        a=c['today'];q=cl((t-a)/.42);k=1-q
        im=seqf('tear',k*2-1) if k>.5 else seqf('press',k*2);n=.1+.9*min(1,k*2)
        plug(im,n,max(0,k*2-1),t);scope(im,lp(-60,96,k),150,t,k);v,p=view(im,*keys(t,[(a,(172,280,1.9)),(a+.42,(156,230,1.24)),(c['look'],(156,232,1.3))]))
        if q<1:
            v=whatif(v,t)
            for i in range(7):y=int((t*900+i*71)%VH);h=int(3+5*((i*37)%5)/4);v[y:y+h]=np.roll(v[y:y+h],(i%3-1)*14,1)//2+90
            for o in(0,30):P=np.array([(150-o,60),(150-o,100),(118-o,80)],np.int32);cv2.fillPoly(v,[P],(246,241,226));cv2.polylines(v,[P],True,OL,2)
        dial(v,t,k);z=card(v,t-a-.08,'SCOPE HIM','TODAY',300)
        if t>a+.08:cross(v,t-a-.52,*z)
    elif t<c['ct']:                                         # look from the outside
        a=c['look'];u=ss(t,a-.05,c['ct']+.1);im=CTBG.copy();d=CTR[int(round(u*10))];putl(im,d['im'],d['m'],150,268,1.,0,sh=False);v,p=view(im,*keys(t,[(a,(158,262,1.12)),(c['ct'],(150,250,1.24))]));LB(v,t,a+.02,c['ct']-.04,'LOOK FROM','THE OUTSIDE',None,GRN,40)
    elif t<c['noth']:                                       # the slice
        a,w,f,u=c['ct'],c['thick'],c['fat'],c['pus'];I=CTS['info'];s0=.30;K=keys(t,[(a,(478,372,.292)),(w-.35,(500,350,.33)),(w+.12,(648,232,1.05)),(f,(652,232,1.12)),(f+.35,(668,214,1.16)),(u,(660,220,1.16)),(u+.4,(584,268,1.22)),(c['noth'],(580,272,1.30))])
        v,p=ctview(t,*K,scan=cl((t-a+.05)/.42));z=(t*1.3)%1
        if w+.12<t<f:
            q=ss(t,w+.12,w+.35)
            for sg in(0,1):
                an=[-2.25,.55][sg]
                p0=p(I['lum'][0]+17*math.cos(an),I['lum'][1]+17*math.sin(an));p1=p(I['lum'][0]+lp(17,60,q)*math.cos(an),I['lum'][1]+lp(17,60,q)*math.sin(an));cv2.line(v,p0,p1,OL,6);cv2.line(v,p0,p1,(255,196,70),3)
                for e in(p0,p1):n_=np.array([-math.sin(an),math.cos(an)])*9;q0,q1=(np.array(e)-n_).astype(int),(np.array(e)+n_).astype(int);cv2.line(v,tuple(q0),tuple(q1),OL,5);cv2.line(v,tuple(q0),tuple(q1),(255,196,70),2)
        if f<t<u:
            A_=np.float32([[K[2],0,VW/2-K[0]*K[2]],[0,K[2],215-K[1]*K[2]]]);mk=cv2.warpAffine(CTS['strand'],A_,(VW,VH),flags=1);k=(mk>.05)&(RV<ss(t,f,f+.25)*(.72+.28*math.sin(t*9))*np.clip(mk*7,0,1));v[k]=(v[k]*.35+np.array([255,96,40])*.65).astype(np.uint8)
        if t>u+.15:x,y=p(*I['pus']);cv2.ellipse(v,(x,y-8),(int((58+8*z)*K[2]),int((50+8*z)*K[2])),0,0,360,(255,196,70),2)
        LB(v,t,a+.03,w-.05,'A CT SCAN','',None,GRN);LB(v,t,w,f-.05,'THE THICK WALL','',None,GOLD);LB(v,t,f,u-.05,'THE ANGRY FAT','',p(572,196) ,RED);LB(v,t,u,c['noth']-.05,'ANY POCKET','OF PUS',p(I['pus'][0],I['pus'][1]) if t>u+.3 else None,GOLD);txt(v,(VW-14,30),'HIS LEFT',SK,(150,200,200),'rm') if t<w-.3 else None
    elif t<c['turn']:                                       # nothing pushes on it
        a=c['noth'];im=seqf('press',0);plug(im,.1,0,t);v,p=view(im,*keys(t,[(a,(160,220,1.2)),(c['turn'],(162,250,1.62))]));dial(v,t,0.);LB(v,t,a+.02,c['turn']-.04,'NOTHING PUSHES','ON THE POUCH',None,GRN)
    elif t<c['because']:                                    # later, when it is calm
        a,s,b,w=c['turn'],c['settle'],c['behind'],c['scan']
        if t<s:
            u=ss(t,a+.05,s+.1);im=seqf('infl',1-u);v,p=view(im,*keys(t,[(a,(162,250,1.62)),(s,(160,225,1.2))]));calen(v,t,a);LB(v,t,a+.05,s+.0,'THE CAMERA GETS','ITS TURN LATER',None,GRN)
        else:
            u=cl((t-s)/(c['because']-s));im=TUN['calm'][int(round(u*49))].copy();v,p=view(im,150,250,1.12+.03*math.sin(t*2));v=scopeframe(v)
            LB(v,t,s,b-.05,'WHEN THINGS','SETTLE',None,GRN)
            if t>b:ticks(v,t,[(b+.05,'IF SCREENING','IS OVERDUE'),(w+.05,'OR THE SCAN','IS WORRYING')])
    elif t<c['belly']:                                      # because a cancer can look just like this
        a,l=c['because'],c['like'];K=keys(t,[(a,(600,246,.62)),(l,(640,226,1.0)),(c['belly'],(640,224,1.2))]);v,p=ctview(t,*K);x,y=p(*CTS['info']['lum']);r=int(72*K[2]);cv2.circle(v,(x,y),r,OL,5);cv2.circle(v,(x,y),r,(255,196,70),2);sw=int((t-a)/.38)%2
        nm(v,'INFLAMED POUCH?' if sw==0 else 'CANCER?',(60,150,190) if sw==0 else (200,40,56),40);LB(v,t,a+.05,c['belly']-.05,'A CANCER CAN','LOOK LIKE THIS',None,RED)
    elif t<c['call']:                                       # the whole belly turns hard
        a,h=c['belly'],c['hard'];pn=ss(t,a+.2,h);im=trolley(t,pn,ss(t,h-.12,h+.12),t-h-.04);k=ss(t,a-.05,a+.45);dn=.5-.5*math.cos(max(0,t-a-.4)*13);hand(im,'push',lp(-10,176,k),308+(3*dn if t<h else -2),sc=.86-.03*(dn if t<h else 0));v,p=view(im,*add(keys(t,[(a,(150,240,1.12)),(h,(150,262,1.26)),(c['call'],(150,268,1.34))]),shake(t-h-.02,6)));LB(v,t,a+.03,h-.03,'IF HIS BELLY','TURNS...',None,RED);LB(v,t,h,c['call']-.02,'HARD','AS A BOARD',None,RED)
        if t>h and int(t*9)%2:edge(v,(226,34,52))
    elif t<c['other']:                                      # theatre
        a=c['call'];on=cl((t-a+.05)/.42);im=lamp(t,on);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['other'],(150,226,1.26))]));LB(v,t,a+.02,c['other']-.04,'CALL','THE SURGEON',None,RED)
    else:                                                   # close it; it is only early
        a,b,e=c['close'],c['camera'],c['early'];q=cl((t-c['other']-.18)/(SHUT-c['other']-.18));op=112*(1-q**1.7) if t<SHUT else 1.4*abs(math.sin((t-SHUT)*22))*math.exp(-(t-SHUT)*9);im=closet(t,op,lit=1.,sw=3*math.exp(-max(0,t-SHUT)*2)*math.sin(max(0,t-SHUT)*8))
        xe=CX0+DW*max(0,math.cos(math.radians(op)))
        if t<SHUT+.6:hand(im,'push',lp(-60,xe-18,ss(t,c['other']+.02,SHUT)) if t<SHUT else lp(xe-18,-80,ss(t,SHUT+.12,SHUT+.55)),300,sc=.86)
        if t>b:                                             # the little lamp of the scope still glows behind the glass
            g=.5+.5*math.sin(t*4);x,y=176,412;pass
        v,p=view(im,*add(keys(t,[(c['other'],(150,250,1.12)),(SHUT,(150,250,1.14)),(b,(150,220,1.3)),(e,(150,206,1.5)),(AGAIN,(150,206,1.42))]),shake(t-SHUT,6)))
        LB(v,t,c['other']+.03,a-.05,'OTHERWISE','',None,GRN);LB(v,t,a,b-.05,'CLOSE','THE CUPBOARD',None,GRN);LB(v,t,b,e-.04,'THE CAMERA','ISN\'T WRONG',None,GRN);LB(v,t,e,AGAIN-.02,"IT'S EARLY",'',None,GOLD)
        if t>e-.05:wclock(v,t,e)
    return cuts(v,t,C,['gut','own','this','wall','weak','tyre','one','see','press','look','ct','noth','settle','because','belly','call','other'])
BLU_=(60,130,230)
_yy,_xx=np.mgrid[0:VH,0:VW];_rd=np.hypot(_xx-135,_yy-208)
def scopeframe(v):
    """round picture of the camera"""
    v=v.copy();v[_rd>134]=(8,10,16);v[(_rd>131)&(_rd<=134)]=(110,128,144);return v
def tagw(v):v[18:44,16:120]=(16,24,34);v[18:20,16:120]=(120,200,250);txt(v,(68,32),'WHAT IF',VT(32),(200,236,255),'mm')
def nm(v,s,col,y):
    w=16+len(s)*13;x=(VW-w)//2;v[y+3:y+33,x+3:x+w+3]=(6,6,10);v[y-1:y+31,x-1:x+w+1]=OL;v[y:y+30,x:x+w]=col;txt(v,(VW//2,y+16),s,VT(32),(255,250,240),'mm')
def ticks(v,t,rows,y=300):
    """two reasons, stacked, in the lower part"""
    for i,(a,s1,s2) in enumerate(rows):
        if t<a:continue
        yy=y+i*70;h=max(3,int(62*ss(t,a,a+.12)));o=yy+(62-h)//2;x,w=24,222;v[o+3:o+h+3,x+3:x+w+3]=(6,6,10);v[o-2:o+h+2,x-2:x+w+2]=(18,16,24);v[o:o+h,x:x+w]=CREAM[o:o+h,x:x+w]
        if h<62:continue
        txt(v,(x+62,yy+19),s1,VT(32),(22,18,30),'lm');txt(v,(x+62,yy+44),s2,VT(32),(80,60,70),'lm');k=ss(t,a+.12,a+.3);P=[(x+16,yy+32),(x+27,yy+44),(x+48,yy+16)]
        p1=P[0];p2=(int(lp(P[0][0],P[1][0],min(1,k*2.5))),int(lp(P[0][1],P[1][1],min(1,k*2.5))));cv2.line(v,p1,p2,(20,150,138),6)
        if k>.4:q=(k-.4)/.6;cv2.line(v,P[1],(int(lp(P[1][0],P[2][0],q)),int(lp(P[1][1],P[2][1],q))),(20,150,138),6)
def calen(v,t,t0):
    """pages of a wall calendar fly off"""
    x,y,w,h=40,86,190,142;n=int(cl((t-t0-.06)/.24,0,3)) if t>t0 else 0;yy=int(lp(-160,y,ss(t,t0-.08,t0+.10)));
    def pst(a,x,y):
        y0,y1=max(0,y),min(VH,y+a.shape[0]);
        if y1>y0:v[y0:y1,x:x+a.shape[1]]=a[y0-y:y1-y]
    pst(np.full((h,w,3),(8,8,14),np.uint8),x+5,yy+6);pst(calpage(v,0,0,w,h,min(3,n+1),'SETTLED' if n>=2 else 'NOT YET'),x,yy)
    q=((t-t0-.06)/.24)%1 if n<3 and t>t0+.06 else 1
    if q<1 and n<3:
        a=calpage(v,0,0,w,h,n,'TODAY' if n==0 else 'NOT YET');A=cv2.getRotationMatrix2D((w/2,0),-38*q,1-.15*q);A[0,2]+=x+90*q;A[1,2]+=yy-20*q+230*q*q;b=cv2.warpAffine(a,A,(VW,VH),flags=0);m=cv2.warpAffine(np.ones((h,w),np.uint8),A,(VW,VH),flags=0)>0;v[m]=b[m]
    for i in range(6):xx=x+18+i*31;v[max(0,yy-7):max(0,yy+7),xx:xx+5]=(196,206,216);v[max(0,yy-7):max(0,yy+7),xx+5]=OL
def wclock(v,t,t0):
    r=int(34*ss(t,t0-.04,t0+.12));x,y=216,66
    if r<8:return
    cv2.circle(v,(x+3,y+4),r,(6,6,10),-1);cv2.circle(v,(x,y),r,OL,-1);cv2.circle(v,(x,y),r-2,(196,38,54),-1);cv2.circle(v,(x,y),r-6,(246,240,224),-1)
    if r<33:return
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+25*math.cos(a)),int(y+25*math.sin(a))),(int(x+22*math.cos(a)),int(y+22*math.sin(a))),OL,2)
    a=-math.pi/2+(t-t0)*3;cv2.line(v,(x,y),(int(x+20*math.cos(a)),int(y+20*math.sin(a))),OL,2);b=-math.pi/2-1.2+(t-t0)*.25;cv2.line(v,(x,y),(int(x+13*math.cos(b)),int(y+13*math.sin(b))),OL,4);cv2.circle(v,(x,y),3,(196,38,54),-1)
SBG=bgd('100a18 1c1228 2c1c3a 422c50',7,(110,250,120))
def _ctbg():
    n=noise(H,W,14,3);v=.42+.06*n+.18*np.exp(-(np.hypot(X-190,Y-190)/130)**2)-.10*Y/H;im=ramp(np.clip(v,0,.99),hx('140c1c 241832 3a284c 54406a 74608c 9a88ae'),.9).copy();k=Y>372;v=.40-.0007*(Y-372)+.05*n+.10*((X*.6+Y)%64<2);im[k]=ramp(np.clip(v,0,.99),hx('0c0a16 1a1628 2c2640 443c5e 645a82'),.8)[k];im[(Y>370)&(Y<373)]=OL
    for x in(56,):k=(np.abs(X-x)<34)&(np.abs(Y-120)<44);im[k]=ramp(np.clip(.5+.004*(120-Y),0,.99),hx('0c2a34 1c5060 3a8090 78b8bc c4ecdc'),.8)[k];im[grow(k)&~k]=OL;im[k&(np.abs(X-x)<1.5)]=OL
    return im.astype(np.uint8)
CTBG=_ctbg()
if __name__=='__main__':main('paperpouch',frame,DUR,sys.argv)
