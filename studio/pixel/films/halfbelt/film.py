"""Shingles: a virus asleep in one nerve root since chickenpox. It wakes and runs out along one stripe, on one side, and stops at the midline."""
import sys;sys.path[:0]=['/home/claude/px/vid/halfbelt','/home/claude/px']
from scen import *
C,DUR=cues('halfbelt',dict(mid=('and at the',0,-.05),stop=('they stop',0,-.02),asif=('as if',0,-.06),who=('who drew',0,-.06),when=('when she',0,-.08),pox=('she had',0,-.02),spots=('the spots',0,-.02),virus=('the virus',0,-.10),crept=('it crept',0,-.10),beside=('beside her',0,-.04),asleep=('and fell',0,-.12),skin=('skin is',0,-.10),each=('each root',0,-.04),one=('one stripe',0,-.02),side=('on one',0,-.02),inmid=('in the middle',0,-.06),takes=('the other',0,-.03),sixty=('sixty years',0,-.10),wakes=('the virus',1,-.02),root=('in one',0,-.10),travels=('it travels',0,-.04),pain=('so the',0,-.10),days=('two or',0,-.10),then=('the blisters',0,-.02),thats=('thats',0,-.08),every=('everyone',0,-.10),soap=('the new',0,-.03),but=('but an',0,-.08),doesnt=('doesnt',0,-.02),needs=('she needs',0,-.10),early=('as early',0,-.10),five=('day five',0,-.10),new=('and new',0,-.03),treat=('treat her',0,-.05),nose=('blisters on',0,-.10),eye=('her eye',0,-.05),doc=('eye doctor',0,-.05),weak=('very weak',0,-.10),hosp=('hospital',0,-.10),nobody=('nobody',0,-.10),born=('she was',1,-.06)),1.25)
c=C
def L_(v,t,a,b,s1,s2='',p=None,acc=RED,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.05,s1,s2,p,acc,y)
IA=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
TURN=MP['turn'];NT_=len(TURN)
def hookg(t):                                                # blisters start at the side and run to the middle
    fr=lp(.9,3.2,ss(t,-.65,1.65));return lambda th:cl((fr-th)*3.2)
def hookv(t,line,g,k,s=(0,0)):
    q=MP['hook'];im=bmap(q,None,.62 if g else 0.,9.,line)
    if g:blist(im,q,g)
    dust(im,t);return view(im,k[0]+s[0],k[1]+s[1],k[2])
K0=(150,262,1.12)
def frame(t):
    t=float(t)
    if t<c['mid']:                                           # blisters race round her left side and hit a line
        v,p=hookv(t,1.,hookg(t),keys(t,[(0,K0),(.45,(156,252,1.24)),(1.7,(150,240,1.50)),(c['mid'],(118,238,1.95))]),shake(t-1.45,4));L_(v,t,-.6,c['mid'],'ALL ALONG','HER LEFT RIBS')
    elif t<c['asif']:                                        # close up: they stop dead at the line
        a=c['mid'];n=len(PB);g=lambda i:cl((t-a+.25)*3.4-i/n*3.1) if i<n else 0
        v,p=view(patch(t,g,1.,hit=ss(t,c['stop']-.1,c['stop']+.1)),*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(a,(182,250,1.35)),(c['stop'],(140,250,1.14)),(c['asif'],(136,250,1.18))]),shake(t-c['stop'],5)));L_(v,t,'mid','asif','AT THE MIDDLE','THEY STOP')
    elif t<c['when']:                                        # who drew it?
        a=c['asif'];w=c['who'];im,d=her(t,int(ss(t,w-.1,w+.4)*3.01),0.,ss(t,a+.1,w-.1));x,y=d['mid'][1]
        v,p=view(im,*keys(t,[(a,(150,300,1.12)),(w-.1,(150,300,1.16)),(w+.5,(146,238,1.40)),(c['when'],(146,236,1.46))]));L_(v,t,'asif','when','WHO DREW','THAT LINE?')
    elif t<c['crept']:                                       # six years old
        s=ss(t,c['spots']+.10,c['spots']+.75);vi=ss(t,c['virus'],c['virus']+.35);v,p=view(girl(t,1-s,vi),*keys(t,[(c['when'],(150,250,1.12)),(c['spots'],(150,190,1.45)),(c['virus'],(150,186,1.55)),(c['crept'],(150,170,1.95))]))
        if vi<.5:v=perf(u8(v*np.array([1.02,.96,.80])),t)
        L_(v,t,'when','spots','WHEN SHE WAS SIX','CHICKENPOX',None,AMB);L_(v,t,'spots','virus','THE SPOTS','WENT AWAY',None,TEAL);L_(v,t,'virus','crept','THE VIRUS',"DIDN'T",None,VIO)
    elif t<c['asleep']:                                      # up the wire to the root beside the spine
        a=c['crept'];b=c['beside'];im,pp,bd=ghost(MP['gF'],t,rest=.8,bead=ss(t,b-.4,b))
        for i in range(6):
            u=1-cl((t-a-.02-i*.13)/(1.25));q=onp(pp[3:75] if len(pp)>80 else pp,u);virus(im,q[0]+(i-2.5)*1.6*(u<.02),q[1]+2*math.sin(t*9+i),5,t*7+i)
        v,p=view(im,*keys(t,[(a,(196,262,1.5)),(b,(176,236,1.75)),(c['asleep'],(bd[0],bd[1],3.4))]))
        if t>b:ring(v,*p(*bd),t,(255,190,110),18)
        L_(v,t,'crept','beside','IT CREPT INTO','A NERVE ROOT',None,VIO);L_(v,t,'beside','asleep','BESIDE HER','SPINE',None,VIO)
    elif t<c['skin']:                                        # asleep
        a=c['asleep'];v,p=view(gang(t,lp(.62,1.,ss(t,a-.1,a+.42)) if t<a+.42 else 1.),*keys(t,[(a,(156,250,1.5)),(c['skin'],(150,246,1.8))]));zzz(v,150,150,t,ss(t,a+.25,a+.5));L_(v,t,'asleep','skin','AND FELL','ASLEEP',None,VIO)
    elif t<c['sixty']:                                       # the stripes, round the body
        a,e,o,i_,tk=[c[k] for k in('skin','each','one','inmid','takes')];yw=IA(t,[(a,.0),(e-.1,.06),(o,.28),(c['side']+.1,.62),(i_-.05,.98),(i_+.1,1.),(99,1.)]);q=TURN[int(round(yw*(NT_-1)))];hi=lp(-2,24,ss(t,a-.1,a+1.0))
        def act(lev,left,q):
            b=np.where(lev<hi,1.,0.)
            if t>e:
                k=ss(t,e,e+.25)*(1-ss(t,i_-.1,i_+.2));own=(lev==T5)&left;b=b*np.where(own,1.,1-.92*k)
            return b
        im=bmap(q,act,.9*ss(t,e,e+.2)*(1-ss(t,i_,i_+.2)),9.,ss(t,i_,i_+.5)*1.);prep(q)
        if t<o+.35 and t>e-.05:
            P=q['P'].astype(float);k=q['m']&(np.abs(P[...,0]-.03)<.02)&(np.abs(P[...,1]-.533)<.02)
            if k.any():yy,xx=np.nonzero(k);bx,by=xx.mean(),yy.mean();ball(im,bx,by,6+1.2*math.sin(t*8),hx('784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa'),(50,20,10))
        dust(im,t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(e-.1,(150,240,1.2)),(e+.3,(138,214,1.75)),(o+.2,(150,230,1.5)),(i_,(150,250,1.25)),(tk,(150,240,1.9)),(c['sixty'],(150,236,2.1))]))
        if t>tk:
            for s in(-1,1):x,y=p(150+s*(12+7*abs(math.sin(t*5))),212);P_=np.array([(x+s*18,y),(x+s*4,y-9),(x+s*4,y+9)],np.int32);cv2.polylines(v,[P_],True,(40,16,40),5);cv2.fillPoly(v,[P_],(255,250,220))
        L_(v,t,'skin','each','SKIN IS WIRED','IN STRIPES',None,TEAL);L_(v,t,'each','side','EACH ROOT','ONE STRIPE',None,AMB);L_(v,t,'side','inmid','ON ONE SIDE','',None,AMB);L_(v,t,'inmid','takes','IN THE MIDDLE','',None,TEAL);L_(v,t,'takes','sixty','THE OTHER SIDE','TAKES OVER',None,TEAL)
    elif t<c['root']:                                        # sixty years later it wakes
        a,w=c['sixty'],c['wakes'];n=int(round(lp(6,66,ss(t,a+.05,w-.02))));k=ss(t,w,w+.45);v,p=view(gang(t,1.,k),*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(a,(150,246,1.30)),(w,(150,246,1.5)),(w+.3,(152,246,2.0)),(c['root'],(156,250,2.1))]),shake(t-w-.15,3)));zzz(v,150,150,t,1-ss(t,w-.3,w-.05));agechip(v,n);L_(v,t,'sixty','wakes','60 YEARS LATER','',None,AMB);L_(v,t,'wakes','root','THE VIRUS','WAKES UP')
    elif t<c['pain']:                                        # out along one wire
        a,b=c['root'],c['travels'];q=MP['gS'];hd=ss(t,b-.05,c['pain']-.12);im,pp,bd=ghost(q,t,rest=.62,bead=1.)
        n=len(pp);h=int(hd*(n-1));P=pp[:h+1,:2].astype(int);
        if h>1:cv2.polylines(im,[P],False,(255,90,60),7);cv2.polylines(im,[P],False,(255,214,130),3)
        for i in range(7):
            u=hd-i*.045
            if u>0:x=onp(pp,u);virus(im,x[0],x[1]+2*math.sin(t*12+i),5 if i else 7,t*9+i)
        if h>1:
            x=pp[h];r=np.random.default_rng(int(t*24))
            for _ in range(7):z=r.normal(0,8,2);cv2.line(im,(int(x[0]),int(x[1])),(int(x[0]+z[0]),int(x[1]+z[1])),(255,250,200),1)
        hx_,hy_=pp[h][:2];v,p=view(im,*keys(t,[(a,(bd[0]+16,bd[1]+20,2.2)),(b,(bd[0]+24,bd[1]+26,1.7)),(c['pain'],(172,262,1.42))]))
        if t<b:ring(v,*p(*bd),t)
        L_(v,t,'root','travels','IN ONE ROOT','');L_(v,t,'travels','pain','IT TRAVELS OUT','ALONG THAT WIRE')
    elif t<c['days']:                                        # pain first
        a=c['pain'];k=ss(t,a+.05,a+.5);im,d=her(t,int(ss(t,a-.05,a+.35)*3.01),k);x,y=d['rib'];v,p=view(im,*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(a,(150,250,1.25)),(a+.45,(152,212,1.40)),(c['days'],(154,214,1.46))]),shake(t-a-.3,3)));ring(v,*p(x,y),t);painbar(v,t,lp(.1,.95,k));L_(v,t,'pain','days','SO THE PAIN','COMES FIRST')
    elif t<c['every']:                                       # days 1, 2, 3 and the blisters
        a,b,s_=c['days'],c['then'],c['thats'];st=[a,a+.32,a+.62];d=sum(t>=x for x in st);d=max(1,d)
        if t<s_:
            q=MP['flank'];im=bmap(q,None,.42+.14*math.sin(t*9));g=lambda th:cl((t-b)*2.6-(th-.5)*.42);blist(im,q,g);dust(im,t);v,p=view(im,*keys(t,[(a,(150,250,1.2)),(b,(150,240,1.5)),(s_,(146,236,1.75))]))
        else:q=MP['front'];im=bmap(q,None,.6);blist(im,q,lambda th:1.);midline(im,q,1.);dust(im,t);v,p=view(im,*keys(t,[(s_,(176,232,1.75)),(c['every'],(160,240,1.3))]))
        painbar(v,t,.95);daychip(v,d,t-st[d-1]);L_(v,t,'days','then','2 OR 3 DAYS LATER','',None,AMB);L_(v,t,'then','thats','THE BLISTERS','');L_(v,t,'thats','every',"THAT'S SHINGLES",'')
    elif t<c['but']:                                         # the soap gets the blame
        a=c['every'];v,p=view(soap(t,a+.02),*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(a,(150,240,1.12)),(c['soap'],(150,270,1.3)),(c['but'],(150,280,1.42))]),shake(t-a-.34,4)));b=card(v,t-c['soap']+.45,"IT'S",'AN ALLERGY',44);L_(v,t,'every','but','EVERYONE BLAMES','THE NEW SOAP',None,AMB)
    elif t<c['needs']:                                       # an allergy would not keep to one stripe
        a,d_=c['but'],c['doesnt'];q=MP['front'];k=ss(t,a,a+.2)*(1-ss(t,d_+.35,d_+.75));im=bmap(q,None,.6*ss(t,d_+.3,d_+.7))
        if k>0:
            if 'al' not in q:n=noise(H,W,15,31)+.4*noise(H,W,5,3);q['al']=q['m']&(q['lev']>=2)&(n>.55)
            z=q['al']&(BB<k);im[z]=u8(im[z]*.25+.75*np.array([240,92,92])*(q['lum'][z][:,None]*.8+.38))
        blist(im,q,lambda th:cl((t-d_-.35)*3-(th-.5)*.35))
        if t>d_+.5:midline(im,q,ss(t,d_+.5,d_+.9))
        dust(im,t);v,p=view(im,*keys(t,[(a,(150,240,1.15)),(d_+.3,(150,240,1.2)),(c['needs'],(172,236,1.5))]));b=card(v,9,"IT'S",'AN ALLERGY',44);cross(v,t-d_-.05,*b);L_(v,t,'but','needs',"ALLERGY DOESN'T",'FOLLOW ONE NERVE')
    elif t<c['early']:v,p=view(tablet(t,c['needs']),*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(c['needs'],(150,250,1.12)),(c['early'],(150,276,1.45))]),shake(t-c['needs']-.34,4)));L_(v,t,'needs','early','SHE NEEDS AN','ANTIVIRAL TABLET',None,TEAL)
    elif t<c['five']:                                        # medicine reaches the root
        a=c['early'];k=ss(t,a+.25,a+.95);im=gang(t,1.,1.,0.,k)
        for i in range(16):
            an=i*2.399;u=ss(t,a-.1+.02*i,a+.45+.02*i);r=lp(230,40+14*math.sin(i*3.),u);put(im,*SMP,GC[0]+r*math.cos(an+t*.25),GC[1]+r*math.sin(an+t*.25),1.,i*40)
        v,p=view(im,*keys(t,[(a,(150,246,1.12)),(c['five'],(150,246,1.6))]));L_(v,t,'early','five','AS EARLY','AS POSSIBLE',None,TEAL)
    elif t<c['nose']:                                        # day five
        a,n_,tr=c['five'],c['new'],c['treat'];N=len(PB);old=lambda i:(i*7)%5<2
        g=lambda i:1. if old(i) else cl((t-n_+.05)*2.2-((i*5)%N)/N*1.9);v,p=view(patch(t,g,1.,lambda i:1.01 if old(i) else 0.),*keys(t,[(a,(170,240,1.7)),(n_+.3,(190,262,1.5)),(tr,(166,256,1.2)),(c['nose'],(160,256,1.14))]));daychip(v,5,t-a,92)
        if t>tr:
            q=t-tr-.06;y=lp(-60,196,cl(q/.22)**2) if q<.22 else 196-10*abs(math.sin((q-.22)*11))*math.exp(-(q-.22)*6);X0=(X[:VH,:VW]-139)/64;Y0=(Y[:VH,:VW]-y-12)/33;e=(np.abs(X0)**2.5+np.abs(Y0)**2.5)<1;v[e]=u8(v[e]*.55);vput(v,PILL,135,y,-10)
        L_(v,t,'five','new','DAY FIVE...','',None,AMB);L_(v,t,'new','treat','NEW BLISTERS','STILL COMING?',None,AMB);L_(v,t,'treat','nose','TREAT HER','ANYWAY',None,TEAL)
    elif t<c['weak']:                                        # the nose-tip warning
        a,e,d_=c['nose'],c['eye'],c['doc'];g=lambda i:cl((t-a-.05-i*.13)*5);gz=(.0,0) if t<e else (.10*math.sin(t*5),-.02);im=face(t,g,.3 if t<e else .9,.8,gz)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.5,(TIP[0]+4,TIP[1]-10,2.1)),(e-.05,(TIP[0]+6,TIP[1]-14,2.2)),(e+.35,(EYE[0]-10,EYE[1]+30,2.0)),(d_,(EYE[0]-10,EYE[1]+30,2.1)),(c['weak'],(EYE[0]-6,EYE[1]+26,2.35))]))
        if t<e:ring(v,*p(TIP[0]+3,TIP[1]-2),t,r0=26)
        else:ring(v,*p(*EYE),t,r0=44)
        L_(v,t,'nose','eye','BLISTERS ON THE','TIP OF HER NOSE?');L_(v,t,'eye','doc','HER EYE','IS AT RISK');L_(v,t,'doc','weak','EYE DOCTOR','TODAY')
    elif t<c['hosp']:v,p=view(ward(t),*keys(t,[(c['weak'],(92,310,1.62)),(c['hosp'],(96,250,1.42))]));L_(v,t,'weak','hosp','VERY WEAK','IMMUNE SYSTEM?',None,AMB)
    elif t<c['nobody']:v,p=view(drip(t),*keys(t,[(c['hosp'],(150,216,1.4)),(c['nobody'],(150,262,1.2))]));L_(v,t,'hosp','nobody','HOSPITAL','FOR A DRIP')
    else:                                                    # nobody drew it
        a,b=c['nobody'],c['born'];z=DUR-.62
        if t<z:
            q=MP['front'];k=ss(t,b-.05,b+.7);im=bmap(q,lambda lev,left,q:np.where(np.abs(lev-T5)<=k*17,k*1.,0.),.6*(1-k),9.);midline(im,q,1.)
            if k<1:blist(im,q,lambda th:1-k)
            dust(im,t);v,p=view(im,*keys(t,[(a,(160,228,1.9)),(b,(150,240,1.45)),(z,(150,246,1.14))]))
        else:v,p=hookv(t,1.,None,K0)
        L_(v,t,'nobody','born','NOBODY DREW','THAT LINE',None,TEAL);L_(v,t,'born',DUR-.05,'SHE WAS BORN','WITH IT',None,TEAL)
    return cuts(v,t,C,['mid','asif','when','crept','asleep','skin','sixty','root','pain','days','thats','every','but','needs','early','five','nose','weak','hosp','nobody',DUR-.62])
def vput(v,s,x,y,rot):
    h,w=s[1].shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,1.);A[0,2]+=x-w/2;A[1,2]+=y-h/2;a=cv2.warpAffine(s[0],A,(VW,VH),flags=0);m=cv2.warpAffine(s[1].astype(np.uint8),A,(VW,VH),flags=0)>0;v[m]=a[m]
if __name__=='__main__':main('halfbelt',frame,DUR,sys.argv)
