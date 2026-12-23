"""re-expansion pulmonary oedema: the drained chest that floods"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/wetsponge']
from scen import *
C,DUR=cues('wetsponge',dict(breathe=('and he could',0,-.06),ten=('ten minutes',0,-.08),cough=('hes coughing',0,-.06),what=('what went',0,-.05),fast=('it went too',0,-.08),weeks=('for weeks',0,-.08),fluid=('fluid had',0,-.06),pressed=('and the lung was',0,-.06),like=('like a',0,-.08),out=('then the fluid',0,-.08),two=('nearly two',0,-.05),book=('the book is',0,-.08),springs=('the lung springs',0,-.08),open=('springs',0,-.02),vessels=('but the tiny',0,-.08),squash=('have been squashed',0,-.05),stretch=('stretch them',0,-.08),leak=('and they start',0,-.08),so=('so water',0,-.08),inside=('this time',0,-.06),rare=('its rare',0,-.08),kill=('but it can',0,-.08),cant=('and you cant',0,-.05),dont=('so dont',0,.02),just=('just to',0,-.05),go=('go slowly',0,-.08),syr=('by syringe',0,-.10),grav=('or by gravity',0,-.05),no=('no wall',0,-.08),rule=('as a rule',0,-.08),stop=('stop at',0,-.04),listen=('and listen',0,-.08),coughs=('if he coughs',0,-.06),chest=('if his chest',0,-.06),tight=('or feels',0,-.04),clamp=('stop there',0,-.10),rest=('the rest',0,-.08),other=('another day',0,-.06),let=('let the sponge',0,-.08),slow=('slowly',1,-.02)),1.0)
WB=(40,120,210);AM=(214,140,20)
def LBR(v,t,a,b,s1,s2,dx,acc):
    w=np.roll(v,-dx,1).copy();LB(w,t,a,b,s1,s2,None,acc);v[:]=np.roll(w,dx,1)
CB=lambda t,T=2.6:.5-.5*math.cos(2*math.pi*t/T)
def cg(t,a,seq):
    """cough envelope: hits at times seq"""
    return max([0]+[ss(t,x,x+.07)*(1-ss(t,x+.12,x+.34)) for x in seq])
def coughclose(t,hits,cam,L=None):
    k=cg(t,0,hits);i=int(round(.35+2.65*k));im=ward('Cco',i,t,flow=0);m=WARD['Cco'][i]['mouth'];r=np.random.default_rng(4)
    for x in hits:                                # white froth on the tissue
        q=t-x-.08
        if 0<q<.6:
            for j in range(16):a=r.uniform(-2.6,-.4);s=r.uniform(20,70);bub(im,m[0]+math.cos(a)*s*q+r.uniform(-16,16),m[1]+math.sin(a)*s*q+70*q*q+r.uniform(-4,12),int(r.integers(1,4)),(150,176,204))
    n=sum(t>x+.1 for x in hits)
    for j in range(5*n):bub(im,m[0]-20+(j*17)%40+.6*math.sin(t*3+j),m[1]+4+(j*7)%13,1+j%3,(150,176,204))
    return im,m,k
def frame(t):
    t=float(t);c=C
    if t<c['ten']:
        a=c['breathe'];L=.35+1.45*ss(t,-.25,a+.1);b=CB(t+.2,1.9)
        if t<a:im=ward('Wsm',int(b>.5),t,L,3.4);v,q=view(im,*keys(t,[(0,(150,246,1.12)),(a,(150,250,1.17))]));LBR(v,t,.04,a-.04,'THEY DRAINED','THE FLUID',84,AM);hud(v,t,L)
        else:
            i=2 if t<a+.42 else int(b>.5);im=ward('Csm',i,t,flow=1.2);v,q=view(im,*keys(t,[(a,(150,240,1.12)),(c['ten'],(160,190,1.55))]));LB(v,t,a+.03,c['ten']-.03,'HE CAN','BREATHE AGAIN',None,WB);hud(v,t,1.8,.80+.15*ss(t,a,a+.6))
    elif t<c['fast']:
        h=[c['ten']+.42,c['cough']+.06,c['cough']+.36,c['cough']+.85,c['what']+.15,c['what']+.52];ox=.95-.22*ss(t,c['ten']+.4,c['cough'])-.33*ss(t,c['cough'],c['fast'])
        if t<c['cough']:im=ward('Wco',0 if cg(t,0,h)<.4 else 1,t,1.8,0);v,q=view(im,*keys(t,[(c['ten'],(168,190,1.12)),(c['cough'],(170,170,1.32))]));LB(v,t,c['ten']+.03,c['cough']-.03,'10 MINUTES','LATER',None,RED)
        else:
            im,m,k=coughclose(t,h,None);sx,sy=shake(min([t-x for x in h if t>=x]+[9]),5);v,q=view(im,*(np.array(keys(t,[(c['cough'],(170,215,1.25)),(c['what'],(176,215,1.45)),(c['fast'],(180,212,1.8))]))+[sx,sy,0]));LB(v,t,c['cough']+.03,c['what']-.03,"HE'S COUGHING",'UP FROTH',None,RED);LB(v,t,c['what'],c['fast']-.03,'WHAT','WENT WRONG?',None,RED)
            if k>.3:edge(v,(224,30,50))
        hud(v,t,1.8,ox)
    elif t<c['weeks']:
        u=t-c['fast'];L=1.85*cl(u/.95)**.9;im=bagshot(t,min(1.8,L),2.);sx,sy=shake((u*2.4)%.42,3);v,q=view(im,150+sx,300+sy,1.12+.10*u);hud(v,t,min(1.8,L),None,red=True);LB(v,t,c['fast']+.03,c['weeks']-.03,'IT WENT','TOO FAST',None,RED);edge(v,(224,30,50)) if int(u*8)%2 else 0
    elif t<c['like']:                                    # travel in through the shirt; fluid climbs, lung goes flat
        a=c['weeks'];w=.2+.8*ss(t,a+.06,a+.50);F=.04+.93*ss(t,a+.45,c['pressed']+.55);k=cl(F/.97)**1.7;im=chest(t,F,k,.5*k,CB(t,1.6)*(1-.5*k),drain=0,win=w);v,q=view(im,*keys(t,[(a,(150,240,1.10)),(a+.7,(146,286,1.12)),(c['pressed'],(110,268,1.45)),(c['like'],(106,240,1.75))]))
        LB(v,t,c['fluid'],c['pressed']-.03,'FLUID AROUND','HIS LUNG',q(42,308),AM);LB(v,t,c['pressed'],c['like']-.03,'THE LUNG IS','PRESSED FLAT',q(118,250))
        n=int((t-a)/.42);cal=int(np.clip(n,0,6)) if t<c['pressed'] else 6
        if a+.1<t<c['pressed']:                          # little week strip, no numbers
            v[26:62,150:260]=(26,20,48);v[26:28,150:260]=(255,206,80);txt(v,(158,33),'WEEKS',SK,(196,190,226))
            v[46:56,158:252]=(60,50,92);v[46:56,158:158+int(94*cl((t-a)/(c['pressed']-a)))]=(255,206,80)
    elif t<c['out']:
        a=c['like'];d=130*(1-ss(t,a,a+.24));im=sponge(0,d);sx,sy=shake(t-a-.24,6);v,q=view(im,150+sx,300+sy,lp(1.12,1.24,ss(t,a+.2,c['out'])));LB(v,t,a+.03,c['out']-.03,'LIKE A SPONGE','UNDER A BOOK',q(150,336))
    elif t<c['book']:
        a=c['out'];p=ss(t,a+.10,c['book']-.12);im=chest(t,.97*(1-p)+.0,1-.22*p,.5*(1-p),.0,drain=ss(t,a,a+.2),flow=3.2 if p<.98 else 0);sx,sy=shake((t*2.5)%.4,1.6);v,q=view(im,*(np.array(keys(t,[(a,(100,286,1.30)),(c['book'],(104,296,1.48))]))+[sx,sy,0]));hud(v,t,1.8*p,None,red=p>.8);LB(v,t,a+.03,c['two']-.03,'THEN THE FLUID','CAME OUT',q(48,280),AM);LB(v,t,c['two'],c['book']-.03,'NEARLY 2 LITRES','IN ONE GO',None,RED)
    elif t<c['springs']:
        a=c['book'];im=sponge(.10*ss(t,a+.2,a+.6),4+620*ss(t,a+.05,a+.50)**1.6);v,q=view(im,150,290,1.16);LB(v,t,a+.03,c['springs']-.03,'THE BOOK','IS GONE',None,AM)
    elif t<c['vessels']:
        a=c['open'];p=ss(t,a,a+.22);o=.10*math.exp(-max(0,t-a-.2)*6)*math.sin(max(0,t-a-.2)*24);im=chest(t,0,.78*(1-p)+max(0,-o),0,cl(p*.9+o*2) if p>.9 else 0,drain=1-ss(p,0,.5));sx,sy=shake(t-a-.1,8);v,q=view(im,106+sx,266+sy,lp(1.42,1.60,ss(t,a,a+.4))+o);hud(v,t,1.8);LB(v,t,c['springs']+.03,c['vessels']-.03,'THE LUNG','SPRINGS OPEN',None,RED)
    elif t<c['stretch']:
        im=sacs(t,.0,speed=.5);v,q=view(im,*keys(t,[(c['vessels'],(150,250,1.10)),(c['squash'],(150,235,1.5)),(c['stretch'],(156,226,2.5))]))
        if t>c['squash']:im=vessel(t,0,.6);v,q=view(im,*keys(t,[(c['squash'],(150,242,1.35)),(c['stretch'],(150,242,1.62))]))
        LB(v,t,c['vessels']+.03,c['squash']-.03,'THE TINY','BLOOD VESSELS',q(*[lp(_VR_[0][i],_VR_[1][i],.5) for i in(0,1)]) if t<c['squash'] else None);LB(v,t,c['squash']+.03,c['stretch']-.03,'SQUASHED','FOR WEEKS',q(150,250))
    elif t<c['so']:
        a=c['stretch'];
        if t<a+.62:o=ss(t,a+.06,a+.30);im=sacs(t,o,speed=1+o);sx,sy=shake(t-a-.16,7);v,q=view(im,150+sx,250+sy,lp(1.5,1.12,o));LB(v,t,a+.03,c['leak']-.03,'STRETCHED','ALL AT ONCE',None,RED)
        else:g=.40*ss(t,a+.60,a+.75)+.60*ss(t,c['leak']-.02,c['leak']+.40);im=vessel(t,max(.25,g),1.3);v,q=view(im,*keys(t,[(a+.6,(150,260,1.35)),(c['leak'],(150,262,1.4)),(c['so'],(150,300,1.18))]));LB(v,t,a+.03,c['leak']-.03,'STRETCHED','ALL AT ONCE',None,RED);LB(v,t,c['leak'],c['so']-.03,'THEY START','TO LEAK',q(110,322) if t>c['leak']+.15 else None,WB,40)
    elif t<c['rare']:
        a=c['so'];i0=c['inside']
        if t<i0:im=sacs(t,1.,1.,ss(t,a,i0+.2)*1.05);v,q=view(im,*keys(t,[(a,(150,262,1.7)),(i0,(150,262,1.14))]));LB(v,t,a+.03,i0-.03,'WATER','POURS IN',None,WB)
        else:im=chest(t,0,0,0,.4+.2*CB(t,.7),drain=0,water=.12+.75*ss(t,i0,c['rare']-.1));v,q=view(im,*keys(t,[(i0,(108,262,1.75)),(c['rare'],(120,272,1.40))]));LB(v,t,i0+.03,c['rare']-.03,'THIS TIME','INSIDE THE LUNG',q(78,300),WB)
        hud(v,t,None,.40-.18*ss(t,a,c['rare']))
    elif t<c['dont']-.10:
        if t<c['kill']:im=crowd(t,t-c['rare']);v,q=view(im,150,262,1.16);LB(v,t,c['rare']+.03,c['kill']-.03,"IT'S RARE",'',None,AM)
        elif t<c['cant']:h=[c['kill']+.12,c['kill']+.5];im,m,k=coughclose(t,h,None);v,q=view(im,176,216,1.42+.1*(t-c['kill']));hud(v,t,None,.20);LB(v,t,c['kill']+.02,c['cant']-.03,'BUT IT','CAN KILL',None,RED);edge(v,(224,30,50))
        else:im=crowd(t,t-c['rare']);v,q=view(im,150,262,1.16+.12*(t-c['cant']));LB(v,t,c['cant']+.02,c['dont']-.13,"YOU CAN'T",'PREDICT IT',None,RED)
    elif t<c['go']:
        a=c['dont']-.10;im=bagshot(t,1.8,1.2);im=(im*np.array([.66,.62,.74])).astype(np.uint8);v,q=view(im,150,290,1.12+.04*(t-a));B=card(v,t-a-.02,'TAKE IT','ALL OUT',118);cross(v,t-c['dont']-.42,*B)
        if t>c['just']-.1:                             # one needle, and the ghost of a second one
            for j in range(2):
                u=ss(t,c['just']+.45*j,c['just']+.2+.45*j);z=np.zeros((60,300,3),np.uint8);z[:]=(255,0,255);syringe(z,64,28,.25);m=(z!=(255,0,255)).any(-1);z=z[:,:290];m=m[:,:290];s=.62;z=cv2.resize(z,None,fx=s,fy=s,interpolation=0);m=cv2.resize(m.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0;y0=232+j*46;x0=int(lp(VW,46,u));w=min(z.shape[1],VW-x0)
                if w>0:
                    k=m[:,:w]
                    if j:k=k&(BM[y0:y0+z.shape[0],x0:x0+w]<.45+.25*math.sin(t*9))
                    v[y0:y0+z.shape[0],x0:x0+w][k]=z[:,:w][k]
        LB(v,t,c['just'],c['go']-.03,'JUST TO SAVE','A SECOND NEEDLE',None,RED)
    elif t<c['no']:
        a=c['go'];g=c['grav']
        if t<c['syr']:p=ss(t,a,a+.34);im=bagshot(-t,1.8*(1-p),.3);v,q=view(im,150,290,1.16);hud(v,t,1.8*(1-p));LB(v,t,a+.12,c['syr']-.03,'GO SLOWLY','',None,GRN)
        elif t<g:u=t-c['syr'];im,rb_,tp=section(t,.75*ss(t,c['syr']+.18,g+.2),ss(t,c['syr']-.05,c['syr']+.20));v,q=view(im,*keys(t,[(c['syr'],(150,235,1.10)),(g,(150,226,1.15))]));hud(v,t,.05);LB(v,t,c['syr']+.03,g-.02,'BY SYRINGE','',q(*rb_) if 0 else None,GRN)
        else:L=.1+.5*ss(t,g,c['no']);im=bagshot(t,L,.2);v,q=view(im,*keys(t,[(g,(146,240,1.35)),(c['no'],(146,290,1.14))]));hud(v,t,L,.96);LB(v,t,g+.02,c['no']-.03,'OR BY GRAVITY','',None,GRN)
    elif t<c['rule']:
        a=c['no'];im=suction(t-a);sx,sy=shake((t*4)%.3,1.5);v,q=view(im,132+sx,262+sy,1.12+.06*(t-a));LB(v,t,a+.02,c['rule']-.03,'NO WALL','SUCTION',None,RED);cross(v,t-a-.40,48,70,150,250)
    elif t<c['listen']:
        a=c['rule'];L=.6+.9*ss(t,a,c['stop']+.45);im=bagshot(t,L,.2 if L<1.49 else 0.,stop=ss(t,c['stop']-.05,c['stop']+.25));v,q=view(im,*keys(t,[(a,(150,290,1.14)),(c['listen'],(156,276,1.30))]));hud(v,t,L,.96);LB(v,t,c['stop'],c['listen']-.03,'STOP AT','1.5 LITRES',None,RED)
    elif t<c['clamp']:
        if t<c['coughs']:im=ward('Dli',int(CB(t,.7)>.5),t,flow=.8);v,q=view(im,*keys(t,[(c['listen'],(180,212,1.12)),(c['coughs'],(180,196,1.22))]));LB(v,t,c['listen']+.02,c['coughs']-.03,'AND LISTEN','TO HIM',None,GRN)
        elif t<c['chest']:h=[c['coughs']+.22,c['coughs']+.52];k=cg(t,0,h);im=ward('Cco',int(round(.3+2.6*k)),t,flow=0);sx,sy=shake(min([t-x for x in h if t>=x]+[9]),4);v,q=view(im,174+sx,214+sy,1.35);LB(v,t,c['coughs']+.02,c['chest']-.03,'IF HE COUGHS','',None,RED)
        else:
            k=CB(t-c['chest'],.7);f=WARD['Chu'][int(k>.5)];im=ward('Chu',int(k>.5),t,flow=.8);x,y=f['chest'];r=np.hypot(X_-x-6,(Y_-y+8));w=(t*1.6)%1
            for j in range(2):
                u=(w+j/2)%1;R=(26+46*u) if t<c['tight'] else 72-46*u;e=f['man']&(np.abs(r-R)<2.2)&(RIM>u*.7);im[e]=(240,50,66)
            v,q=view(im,*keys(t,[(c['chest'],(160,240,1.25)),(c['clamp'],(162,250,1.55))]));LB(v,t,c['chest']+.02,c['tight']-.03,'IF HIS CHEST','HURTS',None,RED);LB(v,t,c['tight'],c['clamp']-.03,'OR FEELS TIGHT','',None,RED)
        hud(v,t,1.0 if t<c['coughs'] else 1.2,None if t<c['coughs'] else .92)
    elif t<c['rest']:
        a=c['clamp'];s=ss(t,a+.16,a+.40);im,p=clamp(t,ss(t,a-.12,a+.16),s);sx,sy=shake(t-a-.38,5);v,q=view(im,*(np.array(keys(t,[(a,(158,240,1.15)),(c['rest'],(166,232,1.42))]))+[sx,sy,0]));hud(v,t,1.2,.92);LB(v,t,a+.03,c['rest']-.03,'STOP THERE','',None,RED)
    elif t<c['let']:
        a=c['rest'];o=c['other']
        if t<o:im=chest(t,.40,.20,.1,CB(t,1.3)*.6,drain=0);v,q=view(im,*keys(t,[(a,(130,280,1.18)),(o,(106,290,1.45))]));LB(v,t,a+.02,o-.02,'THE REST','CAN WAIT',q(35,308),AM)
        else:im=calendar(t,ss(t,o+.02,o+.30),ss(t,o+.32,o+.52));v,q=view(im,150,270,1.16);LB(v,t,o+.02,c['let']-.03,'COMES OUT','ANOTHER DAY',None,GRN)
    else:
        a=c['let'];x1=a+.98;x2=a+1.62
        if t<x1:im=sponge(.95*ss(t,a+.05,x1+.35),26+150*ss(t,a+.10,x1+.1));v,q=view(im,150,295,1.16)
        elif t<x2:p=(t-x1)/(x2-x1);im=chest(t,.34*(1-p),.30*(1-ss(p,0,.9)),0,.4*p,flow=.7);v,q=view(im,*keys(t,[(x1,(110,268,1.40)),(x2,(148,250,1.10))]))
        else:im=ward('Wsm',int(CB(t,1.2)>.5),t,.5,.8);v,q=view(im,*keys(t,[(x2,(150,254,1.17)),(DUR,(150,246,1.12))]));hud(v,t,.5)
        (LB(v,t,a+.02,x2-.02,'LET THE SPONGE','OPEN SLOWLY',None,GRN) if t<x2 else None)
    return cuts(v,t,c,['breathe','ten','cough','fast','weeks','like','out','book','springs','vessels','squash','stretch','so','inside','rare','kill','cant','dont','go','syr','grav','no','rule','listen','coughs','chest','clamp','rest','other','let']+[c['stretch']+.62,c['let']+.98,c['let']+1.62])
_VR_=min([(p,q) for p,q in scen_VR] if 0 else __import__('scen')._VR,key=lambda e:np.hypot(*((e[0]+e[1])/2-[165,215])))
if __name__=='__main__':main('wetsponge',frame,DUR,sys.argv)
