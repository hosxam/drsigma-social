"""She can't lift the kettle, and her eyelids say why. The C.K. gauge is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/heavykettle']
from scen import *
C,DUR=cues('heavykettle',dict(why=('so why',0,-.06),her=('shes 48',0,-.08),stair=('first it was',0,-.08),hair=('then her hair',0,-.10),arms=('because her arms',0,-.02),big=('its the big',0,-.10),shl=('shoulders',0,-.06),hips=('and hips',0,.10),both=('on both',0,-.05),unfit=('youre just',0,-.06),but=('but look',0,-.10),lids=('her lids',0,-.04),purple=('purple',0,-.06),puffy=('and a little',0,-.04),kn=('now her',0,-.10),raised=('raised',0,-.05),right=('right over',0,-.05),paint=('being unfit',0,-.06),go=('go under',0,-.10),immune=('her own',0,-.10),small=('the small',0,-.05),skin=('the ones',0,-.05),mus=('and the ones',0,-.02),dmg=('so the muscle',0,-.10),leak=('and it leaks',0,-.04),ck=('the leak',0,-.05),meas=('you can',0,-.06),tog=('skin and muscle',0,-.10),thats=('thats',0,-.06),stop=('but dont',0,-.08),ask=('ask if',0,-.08),lung=('check her',0,-.08),canc=('and look',0,-.08),some=('because sometimes',0,-.05),ster=('then steroids',0,-.10),sec=('with a second',0,-.06),end=('the kettle',1,-.10),lid2=('her eyelids',1,-.10)),tail=1.05)
GR=(20,150,138);c=C;BACK=c['lid2']+1.30
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.05):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
def fl(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
THUD=.36
def lift(t):
    """she is already holding it 2 cm up when the film starts (and when it ends)"""
    if t<.16:return 13-1.5*t/.16
    if t<THUD:return 11.5*(1-((t-.16)/(THUD-.16))**2)
    a=t-.62
    return max(0.,5*ss(a,0,.30)*(1-ss(a,.42,.55)))
CKG=lambda t:fl(t,[(c['leak'],.10),(c['ck']+.6,.45),(c['meas'],.62),(c['meas']+1.1,.92),(c['ster']+.7,.92),(c['end'],.30)])
def frame(t):
    t=float(t)
    if t<c['why']:                                           # the hook: two centimetres, then down
        l=lift(t);s=t-THUD if t<1.17 else 9;dx,dy=shake(t-THUD,6) if t>THUD else (0,0);sh=1. if t<THUD else .9*ss(l,0,3)
        v,p=view(stove(t,l,sh,1,s),*(np.array(keys(t,[(0,(152,262,1.16)),(THUD,(152,262,1.15)),(c['why'],(152,262,1.12))]))+np.array([dx,dy,0])));L_(v,t,.02,'why',"SHE CAN'T LIFT",'THE KETTLE',None,RED,384)
    elif t<c['her']:                                         # a lens goes over one lid, then the other
        a=c['why'];im=face(t,'B',.74,.5,(0,.02));v,p=view(im,*keys(t,[(a,(142,190,1.14)),(c['her'],(142,170,1.42))]));q=ss(t,a+.15,a+.55);j=ss(t,a+1.15,a+1.6);e0,e1=EP['B'];x,y=p(lp(e0[0],e1[0],j),lp(e0[1],e1[1],j));x+=int(170*(1-q));y+=int(230*(1-q))
        if q>0:
            r=50;f0,f1=EP['E'];v2,_=view(face(t,'E',.74,.5,(0,.02)),lp(f0[0],f1[0],j)+(VW/2-x)/1.05,f0[1]+14+(VH/2-y)/1.05,1.05) if 0 else (None,None)
            E_=face(t,'E',.74,.5,(0,.02));cx,cy=lp(f0[0],f1[0],j),f0[1]+12;gx=np.clip((X[:VH,:VW]-x)/1.12+cx,0,W-1).astype(int);gy=np.clip((Y[:VH,:VW]-y)/1.12+cy,0,H-1).astype(int);big=E_[gy,gx];d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);k=d<r;v[k]=big[k];P0=(int(x+r*.74),int(y+r*.67));P1=(int(x+r*.74+90),int(y+r*.67+110))
            for w,cc in((19,(20,12,26)),(13,(24,60,96)),(4,(110,170,210))):cv2.line(v,P0,P1,cc,w)
            for w,cc in((10,(20,12,26)),(6,(170,186,204)),(2,(244,250,255))):cv2.circle(v,(int(x),int(y)),r+2,cc,w)
        L_(v,t,'why','her','WHY IS THE DOCTOR','AT HER EYELIDS?',None,GOLD) if 0 else None
        L_(v,t,'why',a+1.05,'SO WHY IS','THE DOCTOR...',None,GOLD);L_(v,t,a+1.05,'her','...STARING AT','HER EYELIDS?',None,GOLD)
    elif t<c['stair']:
        a=c['her'];v,p=view(face(t,'B',.70,.55,(.05,-.12)),*keys(t,[(a,(146,216,1.30)),(c['stair'],(146,226,1.16))]));L_(v,t,'her','stair',"SHE'S 48",'',None,GOLD)
    elif t<c['hair']:                                        # one heavy step that sinks back
        a=c['stair'];q=fl(t,[(a,.0),(a+.55,.62),(a+.75,.50),(a+1.05,.95),(c['hair'],.80)]);v,p=view(stairs(q,t),*keys(t,[(a,(140,230,1.14)),(c['hair'],(140,214,1.34))]));L_(v,t,'stair','hair','FIRST IT WAS','THE STAIRS',None,BLU)
    elif t<c['big']:                                         # the brush slips: arms won't stay up
        a=c['hair'];b=c['arms'];f=b+.62;k=1-.18*ss(t,b,b+.2)+.14*ss(t,b+.2,b+.38)-.96*ss(t,f-.18,f+.28);v,p=view(hair(k,t,t-f if t>f else -1),*keys(t,[(a,(150,240,1.30)),(b,(150,238,1.36)),(c['big'],(150,266,1.16))]));L_(v,t,'hair','arms','THEN HER HAIR','',None,BLU);L_(v,t,'arms','big',"HER ARMS WON'T",'STAY UP',None,RED)
    elif t<c['unfit']:
        a=c['big'];s=c['shl'];h=c['hips'];v,p=view(musc(t,ss(t,s-.05,s+.15),ss(t,h-.05,h+.15)),*keys(t,[(a,(150,250,1.12)),(s,(150,200,1.40)),(h,(150,244,1.40)),(c['both'],(150,232,1.20)),(c['unfit'],(150,232,1.26))]))
        if t>c['both']:
            for i,(x,y) in enumerate(((112,146),(188,146),(121,272),(179,272))):halo(v,p(x,y),t,1,24+8*(i>1),(255,214,110)) if t>c['both']+.07*i else None
        L_(v,t,'big','shl','THE BIG MUSCLES','',None,GOLD);L_(v,t,'shl','hips','SHOULDERS','',None,RED);L_(v,t,'hips','both','AND HIPS','',None,RED);L_(v,t,'both','unfit','ON BOTH SIDES','',None,GOLD)
    elif t<c['but']:
        a=c['unfit'];v,p=view(face(t,'B',.58,.9,(-.05,-.30)),*keys(t,[(a,(146,226,1.14)),(c['but'],(146,214,1.24))]));card(v,t-a-.05,"YOU'RE",'JUST UNFIT',300)
    elif t<c['kn']:                                          # both lids, close
        a=c['but'];pf=c['puffy'];E0,E1=EP['E'];v,p=view(face(t,'E',.74-.10*ss(t,pf,pf+.3),.35,(0,-.06),blink=False),*keys(t,[(a,(146,250,1.12)),(c['purple'],(146,E1[1]+36,1.14)),(pf-.05,(146,E1[1]+30,1.17)),(pf+.28,(E1[0]-6,E1[1]+16,1.85)),(pf+.5,(E1[0]-6,E1[1]+16,1.95)),(c['kn'],(150,E1[1]+22,1.14))]))
        L_(v,t,'but','purple','LOOK AT HER LIDS','',None,GOLD);L_(v,t,'purple','puffy','PURPLE','',None,(150,80,160));L_(v,t,'puffy','kn','AND PUFFY','',None,(150,80,160))
    elif t<c['paint']:                                       # bumps on the joints, not between them
        a=c['kn'];r=c['raised'];o=c['right']
        if t<r:v,p=view(hand(t,'B',34),*keys(t,[(a,(150,260,1.12)),(r,(140,220,1.42))]));L_(v,t,'kn','raised','NOW HER KNUCKLES','',None,GOLD)
        else:
            v,p=view(hand(t,'C',14),*keys(t,[(r,(150,326,1.50)),(c['right']-.1,(150,318,1.30)),(c['paint'],(150,306,1.16))]))
            if t>o:
                for n,(x,y,r_) in enumerate(BUMP):
                    if t>o+.06*n:halo(v,p(x,y+14),t+n,1,int(r_*1.2+7),(255,226,130))
            L_(v,t,'raised','right','RAISED','VIOLET BUMPS',None,(150,80,160));L_(v,t,'right','paint','RIGHT OVER','THE JOINTS',None,GOLD)
    elif t<c['go']:
        a=c['paint'];v,p=view(hand(t,'B',44),*keys(t,[(a,(150,262,1.18)),(c['go'],(150,250,1.26))]));z=card(v,t-a-.04,'JUST UNFIT?','',40) if 0 else card(v,t-a-.04,"YOU'RE",'JUST UNFIT',316);cross(v,t-a-.72,*z)
    elif t<c['dmg']:                                         # under the skin: one vessel, two jobs
        a=c['go'];i=a+.42;x,y=BUMP[1][:2];y+=14;im_=c['immune'];sm=c['small'];sk=c['skin'];mu=c['mus'];at=fl(t,[(im_+.1,0),(sm+.5,.72),(sk,1.)]);dm=fl(t,[(sk,0),(sk+.8,.45),(mu,.55),(mu+1.1,1.)])
        cam=keys(t,[(i,(152,250,1.12)),(im_,(150,250,1.14)),(sm,(148,262,1.62)),(sk-.1,(148,258,1.66)),(sk+.35,(152,166,1.62)),(mu,(152,162,1.70)),(mu+.35,(152,350,1.50)),(c['dmg'],(152,352,1.62))])
        if t<i+.45:
            v,p=view(hand(t,'C',14),*keys(t,[(a,(150,262,1.2)),(i+.45,(x,y,3.0))]))
            if t>i:v2,_=view(section(t),*cam);iris(v,(135,240),330*ss(t,i,i+.45),v2)
        else:v,p=view(section(t,at,dm),*cam)
        L_(v,t,'go','immune','GO UNDER','THE SKIN',None,BLU);L_(v,t,'immune','small','HER OWN IMMUNE','SYSTEM ATTACKS',None,RED,30);L_(v,t,'small','skin','THE SMALL','VESSELS',None,RED);L_(v,t,'skin','mus','THEY FEED','THE SKIN',None,(150,80,160));L_(v,t,'mus','dmg','AND FEED','THE MUSCLE',None,RED)
    elif t<c['meas']:
        a=c['dmg'];l=c['leak'];k=c['ck'];v,p=view(fibres(t,ss(t,a+.25,l+.2),0 if t<l else ss(t,l,l+.5),ss(t,k,k+1.)),*keys(t,[(a,(150,250,1.12)),(l,(140,190,1.50)),(k,(140,206,1.44)),(c['meas'],(150,226,1.16))]));gauge(v,t,l,CKG(t));L_(v,t,'dmg','leak','THE MUSCLE','GETS DAMAGED',None,RED);L_(v,t,'leak','ck','AND IT LEAKS','',None,GOLD);L_(v,t,'ck','meas','THE LEAK','IS CALLED C.K.',None,GOLD)
    elif t<c['tog']:
        a=c['meas'];v,p=view(tube(t,(t-a)/1.2),*keys(t,[(a,(150,270,1.30)),(c['tog'],(150,262,1.14))]));gauge(v,t,0,CKG(t));L_(v,t,'meas','tog','YOU CAN MEASURE','IT IN HER BLOOD',None,GOLD)
    elif t<c['stop']:                                        # skin above, muscle below, one disease
        a=c['tog'];b=c['thats'];q=ss(t,a,a+.28);v,_=view(fibres(t,.8,.8,.8),150,372,1.12);v=v.copy();h=int(lp(0,222,q));f,_=view(hand(t,'C',14),160,250+10*q,1.14);y0=62;top=f[y0+30:y0+30+max(0,h)];v[:len(top)]=top;v=np.roll(v,0,0);v[max(0,h-3):h+4]=(20,12,22);v[max(0,h-1):h+2]=(244,204,120);gauge(v,t,0,CKG(t));plate(v,t-b-.12,'DERMATOMYOSITIS',222)
        L_(v,t,a+.05,'thats','SKIN AND MUSCLE','TOGETHER',None,GOLD);L_(v,t,'thats','stop',"THAT'S THE NAME",'',None,(150,80,160)) if 0 else None
    elif t<c['ster']:
        a=c['stop'];k=c['ask'];l=c['lung'];n=c['canc'];T3=(k,l,n)
        if t<k:v,p=view(chest(t),*keys(t,[(a,(150,250,1.2)),(k,(150,240,1.12))]));q=ss(t,a,a+.1);plate(v,1-.0*q,'DERMATOMYOSITIS',int(lp(222,150,ss(t,a,a+.3))));L_(v,t,'stop','ask',"DON'T STOP",'AT THE NAME',None,RED)
        elif t<l:v,p=view(chest(t,(t-k-.15)/1.25),*keys(t,[(k,(150,236,1.25)),(k+.6,(150,214,1.75)),(l,(150,214,1.85))]));L_(v,t,'ask','lung','DOES SHE CHOKE','WHEN SWALLOWING?',None,RED)
        elif t<n:v,p=view(chest(t,None,ss(t,l,l+.3)),*keys(t,[(l,(150,250,1.2)),(n,(150,310,1.45))]));L_(v,t,'lung','canc','CHECK HER LUNGS','',None,GOLD)
        else:
            s=c['some'];im,_=scan(t,fl(t,[(n,0),(s+.5,1)]),max(0,t-s-.35));v,p=view(im,*keys(t,[(n,(150,250,1.12)),(s+.4,(150,262,1.16)),(c['ster'],(176,282,1.55))]));L_(v,t,'canc','some','AND LOOK','FOR A CANCER',None,RED);L_(v,t,'some','ster','SOMETIMES','ONE IS HIDING',None,RED)
        gauge(v,t,0,CKG(t));tabs(v,t,T3)
    elif t<c['end']:
        a=c['ster'];b=c['sec'];v,p=view(meds(t,t-a,t-b),*keys(t,[(a,(118,262,1.30)),(b,(150,256,1.14)),(c['end'],(150,252,1.18))]));gauge(v,t,0,CKG(t));L_(v,t,'ster','sec','THEN STEROIDS','',None,GR);L_(v,t,'sec','end','+ A SECOND','MEDICINE EARLY',None,GR)
    elif t<c['lid2']:
        a=c['end'];l=6*ss(t,a+.25,a+.7)*(1-ss(t,a+.95,a+1.1));v,p=view(stove(t,l,.9*ss(l,0,3),1,t-a-1.1 if t>a+1.1 else 9),*keys(t,[(a,(152,262,1.12)),(c['lid2'],(152,262,1.18))]));L_(v,t,'end','lid2','THE KETTLE SAID','SHE WAS WEAK',None,BLU,384)
    elif t<BACK:
        a=c['lid2'];v,p=view(face(t,'E',.72,.15,(0,0),smile=.10,blink=False),*keys(t,[(a,(146,240,1.12)),(BACK,(146,222,1.26))]));L_(v,t,'lid2',BACK,'HER EYELIDS','TOLD YOU WHY',None,(150,80,160))
    else:                                                    # it comes up again, two centimetres: loop
        a=BACK;v,p=view(stove(t,13*ss(t,a+.05,DUR-.1),1.*ss(t,a+.05,a+.2),1,9),*keys(t,[(a,(152,262,1.12)),(DUR,(152,262,1.16))]))
    return cuts(v,t,{**C,'back':BACK},['why','her','stair','hair','big','unfit','but','kn','raised','paint','dmg','meas','tog','stop','lung','canc','ster','end','lid2','back'])
if __name__=='__main__':main('heavykettle',frame,DUR,sys.argv)
