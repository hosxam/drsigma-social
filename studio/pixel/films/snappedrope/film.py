"""She planted her foot and turned: the front rope of the knee snaps."""
import sys;sys.path.insert(0,'/home/claude/px/vid/snappedrope');sys.path.insert(0,'/home/claude/px')
from scen import *
import kit
C,DUR=cues('snappedrope',dict(turn=('turned',0,-.06),heard=('and everyone',0,-.08),pop=('pop',0,-.02),what=('what was',0,-.08),go=('go into',0,-.08),two=('two short',0,-.10),cross=('cross in',0,-.04),front=('the front',0,-.10),stops=('stops the',0,-.02),
 now=('now watch',0,-.10),shoe=('her shoe',0,-.10),body=('and her whole',0,-.08),rope=('the rope',0,-.10),stret=('it stretches',0,-.04),snap=('it snaps',0,.10),that=('that rope',0,-.10),fills=('so the knee',0,-.06),hours=('and within',0,-.05),huge=('its huge',0,-.04),
 torn=('a torn',0,-.10),men=('the meniscus',0,-.04),usual=('usually',0,-.10),day=('over a',0,-.05),coach=('her coach',0,-.10),walk=('walk it',0,-.04),nxt=('and next',0,-.08),can=('maybe she',0,-.04),then=('then she',0,-.06),turns=('turns',1,-.06),gives=('gives way',0,-.06),dam=('and that can',0,-.08),cush=('the cushion',0,-.02),
 test=('so test',0,-.10),bend=('bend the',0,-.05),hold=('hold the',0,-.05),pull=('and pull',0,-.05),heal=('a healthy',0,-.10),hstop=('stops you',0,.02),hard=('hard',0,-.04),hers=('hers feels',0,-.08),soft=('soft',0,-.04),thats=('thats a',0,-.10),acl=('acl',0,-.05),rehab=('she needs',0,-.10),some=('and some',0,-.08),newr=('a new',0,-.04),
 one=('one foot',0,-.10),one1=('one turn',0,-.05),pop2=('one pop',0,-.05),bang=('one pop',0,.17),know=('now you',0,-.10),snd=('snapped',0,-.02)),tail=1.05)
c=C;LOOP=DUR-.72
PL,SI,CO,SH,WK,KC,EX,SQ=[pk(n) for n in('play','sit','coach','shoe','walk','kneec','exam','squat')]
P0=.10;POP0=.42
def fr(d):return d['im'].copy()
def dust(im,x,y,q,n=9,seed=1):
    if not 0<=q<.55:return
    r=np.random.default_rng(seed)
    for i in range(n):a=r.uniform(-.2,3.3);R=q*r.uniform(40,110);s=int(r.integers(2,5)*(1-q/.6))+1;X1,Y1=x+math.cos(a)*R,y-abs(math.sin(a))*R*.35;cv2.circle(im,(int(X1),int(Y1)),s,(214,228,250),-1)
def squeak(im,x,y,q):
    if not 0<=q<.32:return
    for i,a in enumerate((-2.6,-2.2,-.9,-.5)):r0,r1=18+q*40,30+q*62;cv2.line(im,(int(x+math.cos(a)*r0),int(y+math.sin(a)*r0*.7)),(int(x+math.cos(a)*r1),int(y+math.sin(a)*r1*.7)),(20,14,30),4);cv2.line(im,(int(x+math.cos(a)*r0),int(y+math.sin(a)*r0*.7)),(int(x+math.cos(a)*r1),int(y+math.sin(a)*r1*.7)),(255,244,170),2)
def ballat(t,i):
    """in her hand until the pop; off screen while her body hides that hand"""
    x,y=PL[i]['hand'];xi,yi=int(np.clip(x,0,W-1)),int(np.clip(y,0,H-1));n=PL[i]['names']+[''];q=PL[i]['p'][max(0,yi-4):yi+5,max(0,xi-4):xi+5];vis=q.size and any(n[j]=='h_skinc' for j in np.unique(q));return (x,y-9) if vis else (-99,-99)
def drop(im,q,x0,y0,t):
    u=q;x=x0+70*u;y=y0+420*u*u;fl=436
    if y>fl:tb=math.sqrt(max(.01,(fl-y0)/420.));w=u-tb;y=fl-abs(math.sin(w*6.5))*46*math.exp(-w*2.4)
    if x<330:cv2.ellipse(im,(int(x),fl+9),(10,3),0,0,360,(20,44,110),-1);ballm(im,x,y,10,t*8)
def play(t,ks):
    """picture index from key times [(time,index)]"""
    for (a,i),(b,j) in zip(ks,ks[1:]):
        if t<b:return int(round(lp(i,j,cl((t-a)/(b-a)))))
    return ks[-1][1]
def scene_hook(t):
    i=play(t,[(-1,3),(.03,3),(P0,4),(.17,4),(POP0,11),(.60,12),(.78,13),(9,13)]);d=PL[i];im=fr(d);fx,fy=d['foot'];kx,ky=PL[11]['knee']
    if t<POP0+.02:x,y=ballat(t,i);ballm(im,x,y,10,t*8)
    else:x,y=ballat(t,11);drop(im,t-POP0,x,y,t)
    dust(im,PL[4]['foot'][0],PL[4]['foot'][1]+6,t-P0);squeak(im,PL[4]['foot'][0],PL[4]['foot'][1],t-P0-.03)
    a,b=shake(t-POP0,5);v,p=view(im,lp(150,kx-4,ss(t,.2,1.0))+a,lp(262,300,ss(t,.2,1.0))+b,lp(1.14,1.42,ss(t,.2,1.0)));x,y=p(kx,ky);ring(v,x,y,t-POP0,170);popt(v,cl(x+62,70,205),y-62,t-POP0);return v
def scene_shoe(t,a,b,z0=1.12,z1=1.3,hold=.12):
    u=ss(t,a+hold,b-.05);i=int(cl(round(u*7),0,7));d=SH[i];im=fr(d)
    for k in range(3):
        if u>.05:R=34+k*9;cv2.ellipse(im,(150,446),(int(R*1.7),int(R*.55)),0,20+k*8,20+k*8+int(150*u),(250,232,150),1)
    v,p=view(im,lp(150,158,u),lp(262,330,u),lp(z0,z1,u));return v,p,u
def ghostknee(v,p,cx,cy,r,spr,sx,sy,sc,rim=(255,244,214),bgc=(20,40,58)):
    """round window through the cloth onto the real bones"""
    if r<3:return
    x,y=p(cx,cy);yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);k=d<r;t0=v.copy();im=np.zeros((H,W,3),np.uint8);im[:]=bgc;im[:VH,:VW]=(im[:VH,:VW]+((noise(H,W,7,5)[:VH,:VW,None])*26)).clip(0,255).astype(np.uint8);put(im,spr['im'],spr['m'],x+(spr['m'].shape[1]/2-sx)*sc,y+(spr['m'].shape[0]/2-sy)*sc,sc);v[k]=im[:VH,:VW][k];e=np.abs(d-r)<2.2;v[e]=(18,14,26);e=np.abs(d-r+1)<1.1;v[e]=rim
def scene_go(t):
    a=c['go'];d=KC[0];im=fr(d);kx,ky=d['knee'];v,p=view(im,*keys(t,[(a,(lp(150,kx,.4),262,1.12)),(a+.75,(kx,ky,1.6)),(c['two']+.1,(kx,ky,2.1))]));r=lp(0,150,ss(t,a+.40,a+.85));z=keys(t,[(a,(0,0,1.12)),(a+.75,(0,0,1.6)),(c['two']+.1,(0,0,2.1))])[2]
    ghostknee(v,p,kx,ky,r,PAIR[0],135,150,.80*z*.8);return v
def slipx(t,ks):return int(cl(round(np.interp(t,[k[0] for k in ks],[k[1] for k in ks])),0,99))
def frame(t):
    if t<c['turn']-.05:
        v=scene_hook(t);LB(v,t,.55,c['turn']-.08,'SHE PLANTED','HER FOOT',None,GOLD)
    elif t<c['heard']:
        v,p,u=scene_shoe(t,c['turn']-.05,c['heard']);LB(v,t,c['turn'],c['heard']-.03,'SHE TURNED','',None,GOLD,300)
    elif t<c['go']:
        i=int(t*2.2)%2;d=SI[i];im=fr(d);kx,ky=d['knee'];q=t-c['pop']
        v,p=view(im,*keys(t,[(c['heard'],(150,262,1.12)),(c['pop'],(150,268,1.18)),(c['what'],(160,300,1.30)),(c['go'],(kx,ky,2.0))]));x,y=p(kx,ky);ring(v,x,y,q,190);popt(v,x+4,y-152,q if t<c['what'] else 9)
        LB(v,t,c['heard']+.05,c['what']-.03,'EVERYONE HEARD','A POP',None,RED);LB(v,t,c['what'],c['go']+.0,'WHAT WAS IT?','',None,RED)
    elif t<c['two']:
        v=scene_go(t);LB(v,t,c['go']+.10,c['two']-.03,'GO INTO','HER KNEE',None,BLU)
    elif t<c['front']:
        a=c['two'];i=lp(0,8,ss(t,a,c['front']-.1));d=FR[int(round(i))];im=front(t,i);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['cross'],(150,250,1.75)),(c['front'],(152,246,1.95))]));LB(v,t,a+.05,c['front']-.03,'TWO SHORT ROPES','CROSS IN THERE',p(*d['px']['a']),GOLD)
    elif t<c['now']:
        a=c['front'];g=c['stops'];k=slipx(t,[(g-.1,0),(g+.35,3),(g+.55,2),(g+.75,3),(g+1.0,3),(g+1.1,0),(g+1.35,3)]);pcl=t<a+.30;d=SLP[0] if pcl else SL[k];im=on(T2,d);tight=k==3
        if not pcl and t<g:glow(im,d['rp'],(255,246,190),.6+.4*math.sin(t*9))
        if t>g:
            arrow(im,(206,334),(160-6*k,334),(255,120,90),9)
            if tight:glow(im,d['rp'],(255,250,206),.9)
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(g,(158,268,1.32)),(c['now'],(158,280,1.40))]))
        LB(v,t,a+.05,g-.03,'THE FRONT ONE','',p((d['a'][0]+d['b'][0])/2,(d['a'][1]+d['b'][1])/2),GOLD);LB(v,t,g,c['now']-.03,'STOPS THE SHIN','SLIDING FORWARD',None,GRN)
    elif t<c['shoe']:
        a=c['now'];q=(t-a)/(c['shoe']-a);i=int(round(lp(11,2,cl(q/.45)))) if q<.45 else int(round(lp(2,4,(q-.45)/.55)));d=PL[i];im=fr(d);x,y=ballat(t,i);ballm(im,x,y,10,-t*5);v,p=view(im,150,262,lp(1.12,1.22,q))
        if q<.45:
            for y in range(int(t*160)%46-46,VH,46):v[max(0,y):max(0,y+2)]=np.clip(v[max(0,y):max(0,y+2)].astype(int)+60,0,255)
        tag(v,VW//2,46,'<< AGAIN' if q<.45 else 'SLOW MOTION',(40,52,96));LB(v,t,a+.05,c['shoe']-.03,'WATCH IT AGAIN','SLOWLY',None,BLU)
    elif t<c['body']:
        a=c['shoe'];v,p,u=scene_shoe(a+.05,a,a+9);im=fr(SH[0]);z=ss(t,a,c['body']);v,p=view(im,lp(150,140,z),lp(300,392,z),lp(1.2,1.75,z));x,y=p(150,452)
        for k in range(7):
            q=(t-a)*1.4-k*.06
            if q>0:X=int(x-66+k*22);h=int(9*min(1,q*4));cv2.line(v,(X,int(y)),(X-5,int(y+h)),(255,236,150),2)
        tag(v,VW//2,46,'SLOW MOTION',(40,52,96));LB(v,t,a+.05,c['body']-.03,'HER SHOE','GRIPS THE FLOOR',None,GOLD,86)
    elif t<c['rope']:
        a=c['body'];u=ss(t,a+.05,c['rope']-.05);i=int(round(lp(4,11,u)));d=PL[i];im=fr(d);x,y=ballat(t,i);ballm(im,x,y,10,t*2);fx,fy=PL[4]['foot'];v,p=view(im,lp(150,160,u),lp(262,278,u),lp(1.14,1.20,u));x,y=p(fx,fy+4)
        cv2.ellipse(v,(int(x),int(y)),(44,13),0,-10,-10+int(250*u),(18,14,28),5);cv2.ellipse(v,(int(x),int(y)),(44,13),0,-10,-10+int(250*u),(255,226,90),3);LB(v,t,a+.05,c['rope']-.03,'HER WHOLE BODY','TURNS ON TOP',None,GOLD)
    elif t<c['that']:
        a=c['rope'];s,z=c['stret'],c['snap']
        if t<s:d=TW[slipx(t,[(a,0),(s-.05,8)])]
        elif t<z:d=FRY[slipx(t,[(s,0),(z-.03,6)])]
        else:d=SN[slipx(t,[(z,0),(z+.16,4)])]
        im=on(T3,d);j=0 if t<s else (t-s)/(z-s) if t<z else 0
        if t<s:q=(t-a)*2.2;cv2.ellipse(im,(int((d['a'][0]+d['b'][0])/2),int((d['a'][1]+d['b'][1])/2)),(46,17),-52,20+q*90,20+q*90+230,(24,12,20),6);cv2.ellipse(im,(int((d['a'][0]+d['b'][0])/2),int((d['a'][1]+d['b'][1])/2)),(46,17),-52,20+q*90,20+q*90+230,(255,248,210),3)
        elif t<z:arrow(im,(96,392),(34,412),(255,120,90),10);arrow(im,(196,150),(240,96),(255,120,90),10)
        q=t-z;mx,my=(d['a'][0]+d['b'][0])/2,(d['a'][1]+d['b'][1])/2
        if 0<=q<.4:
            r=np.random.default_rng(7)
            for i in range(20):A=r.uniform(0,6.28);R=q*r.uniform(120,380);x,y=mx+math.cos(A)*R,my+math.sin(A)*R+200*q*q;cv2.line(im,(int(x),int(y)),(int(x-math.cos(A)*7),int(y-math.sin(A)*7)),(255,214,110),2)
        w=j*1.6*math.sin(t*70);sx,sy=shake(q,9) if q>=0 else (w,w*.6);v,p=view(im,lp(150,136,ss(t,a,z))-16*ss(t,z,z+.2)+sx,lp(258,268,ss(t,a,z))+sy,keys(t,[(a,(0,0,1.12)),(z,(0,0,1.42)),(z+.25,(0,0,1.22)),(c['that'],(0,0,1.18))])[2]);x,y=p(mx,my);ring(v,x,y,q,170)
        LB(v,t,a+.05,s-.03,'THE ROPE','TWISTS',None,GOLD);LB(v,t,s,z-.03,'IT STRETCHES','',None,RED);LB(v,t,z+.02,c['that']-.03,'IT SNAPS','',None,RED)
    elif t<c['fills']:
        a=c['that'];d=SN[4];im=on(T3,d);k=ss(t,a+.1,a+.7);vessels(im,d['rp'],k);drops(im,[(92,302),(182,212),(176,232),(100,318)],t,a+.55,40,2);v,p=view(im,*keys(t,[(a,(120,266,1.16)),(c['fills'],(116,270,1.24))]));LB(v,t,a+.05,c['fills']-.03,'IT HAS','BLOOD VESSELS',p(70,322),RED)
    elif t<c['torn']:
        a=c['fills'];h=c['huge'];f=lp(.02,.70,ss(t,a,c['hours']))+.28*ss(t,c['hours'],h+.1);s=lp(0,16,ss(t,a+.2,c['hours']))+16*ss(t,c['hours'],h+.12);im=kneefill(t,f,s,0);sx=5*math.exp(-max(0,t-h)*5)*math.sin((t-h)*30) if t>h else 0
        v,p=view(im,*keys(t,[(a,(150,250,1.24)),(c['hours'],(146,240,1.14)),(h,(146,240,1.12)),(h+.15,(136,222,1.30)),(c['torn'],(136,222,1.34))]));swell(v,222,46,ss(t,a,h+.1),lp(0,5,(t-a)/(h-a)) if t<h else 5.)
        LB(v,t,a+.05,c['hours']-.03,'THE KNEE FILLS','WITH BLOOD',None,RED);LB(v,t,c['hours'],h-.03,'WITHIN HOURS','',None,RED);LB(v,t,h,c['torn']-.03,"IT'S HUGE",'',None,RED)
    elif t<c['usual']:
        a=c['torn'];im=topv(t,ss(t,a+.12,a+.5));v,p=view(im,*keys(t,[(a,(150,232,1.14)),(c['men'],(190,214,1.5)),(c['usual'],(198,212,1.62))]));LB(v,t,a+.05,c['men']-.03,'A TORN CUSHION','',p(252,217),GRN);LB(v,t,c['men'],c['usual']-.03,'THE MENISCUS','',p(252,217),GRN)
    elif t<c['coach']:v=two(t)
    elif t<c['nxt']+.16:
        a=c['coach'];i=int((t-a)*5)%3 if t>c['walk'] else (0 if (t-a)<.2 else 1);im=fr(CO[i]);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['nxt'],(146,268,1.22))]))
        if t>c['walk']-.05:
            b=card(v,t-c['walk']+.05,'WALK IT','OFF',352)
            if t>c['nxt']-.12:cross(v,t-c['nxt']+.12,*b)
    elif t<c['then']:
        a=c['nxt']+.16;u=(t-a)/(c['then']-a);k=(t-a)*1.05;i=int(k*8)%8;d=WK[i];bg=CO_BG;x0=(k*132)%600;im=np.roll(np.concatenate([bg,bg[:,::-1]],1),-int(x0),1)[:,:W].copy();m=WM[i];s=np.zeros((H,W),bool);cv2.ellipse(im,(158,452),(44,7),0,0,360,(26,60,140),-1);im[m]=d['im'][m];v,p=view(im,150,266,lp(1.14,1.2,u));LB(v,t,a+.02,c['then']-.03,'NEXT WEEK','MAYBE SHE CAN',None,GOLD)
    elif t<c['dam']:
        a=c['then'];g=c['gives'];b=c['turns'];i=play(t,[(a-1,1),(a,1),(b-.05,4),(b+.45,8),(g+.02,10),(g+.14,12),(g+.28,13),(99,13)]);d=PL[i];im=fr(d);sx,sy=shake(t-g-.05,5);z=ss(t,b,g+.2);kx,ky=d['knee'];v,p=view(im,lp(150,kx,z*.7)+sx,lp(262,300,z)+sy,lp(1.13,1.5,z));x,y=p(kx,ky)
        if t>g:ring(v,x,y,t-g-.06,80,(255,96,86),6)
        LB(v,t,a+.05,g-.32,'THEN SHE TURNS','',None,GOLD);LB(v,t,g-.29,c['dam']-.03,'THE KNEE','GIVES WAY',None,RED)
    elif t<c['test']:
        a=c['dam'];b=c['cush']
        if t<b-.12:
            i=4*ss(t,a+.10,a+.34);im=kneefill(t,0,0,i);sx,sy=shake(t-a-.30,6);arrow(im,(214,430),(214-54*ss(t,a+.08,a+.3),430),(255,120,90),10);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(150,268,1.2)),(b,(160,290,1.5))]),(sx,sy,0))]);LB(v,t,a+.05,b-.14,'THE SHIN SLIPS','',None,RED)
        else:
            q=t-b+.12;h=ss(q,.12,.40);im=topv(t,h,(0,14*ss(q,0,.18)));sx,sy=shake(q-.2,6);v,p=view(im,lp(170,200,ss(q,0,.6))+sx,214+sy,lp(1.3,1.7,ss(q,0,.7)));x,y=p(242,188);ring(v,x,y,q-.18,70,(255,96,86),6);LB(v,t,b-.06,c['test']-.03,'IT CAN DAMAGE','THE CUSHION TOO',None,RED)
    elif t<c['heal']:v=lach(t)
    elif t<c['thats']:v=duel(t)
    elif t<c['rehab']:
        a=c['thats'];im=on(T3,SN[4]);d=SN[4];glow(im,d['rp'],(255,110,90),.5+.5*math.sin(t*8));v,p=view(im,*keys(t,[(a,(132,264,1.12)),(c['acl'],(126,266,1.14)),(c['rehab'],(114,268,1.22))]));LB(v,t,a+.05,c['acl']-.03,"THAT'S A TORN",'',p(68,314),RED);LB(v,t,c['acl'],c['rehab']-.03,"THAT'S A TORN",'A.C.L.',p(68,314),RED)
    elif t<c['some']:
        a=c['rehab'];k=.5-.5*math.cos((t-a)*2*math.pi/1.15);d=SQ[int(round(k*4))];im=fr(d);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['some'],(156,272,1.26))]));LB(v,t,a+.05,c['some']-.03,'SHE NEEDS','PROPER REHAB',None,GRN)
    elif t<c['one']:
        a=c['some'];n=c['newr'];d=NW[slipx(t,[(a+.12,0),(n+.22,5)])];im=on(T1,d);q=t-n-.24
        if q>0:glow(im,d['rp'],(220,255,226),1-ss(q,.0,.5))
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(n,(186,268,1.75)),(c['one'],(186,268,1.85))]));
        if q>0:x,y=p(200,266);ring(v,x,y,q,60,(170,255,200),5)
        LB(v,t,a+.05,c['one']-.03,'SOME KNEES','NEED A NEW ROPE',None,GRN)
    elif t<c['one1']:
        a=c['one'];q=t-a-.12;im=fr(SH[0]);h=int(70*(1-ss(q,-.12,0))**2)
        if h>1:
            m=SHM[0];b=SHB.copy();s=np.zeros_like(m);s[:H-h]=m[h:];r=np.zeros_like(im);r[:H-h]=im[h:];b[s]=r[s];im=b
        dust(im,150,456,q,12,3);squeak(im,150,474,q);sx,sy=shake(q,5) if q>0 else (0,0);v,p=view(im,150+sx,300+sy,1.24);LB(v,t,a+.05,c['one1']-.03,'ONE FOOT','',None,GOLD,86)
    elif t<c['pop2']:
        a=c['one1'];u=ss(t,a,c['bang']-.05);i=int(round(lp(4,11,u)));im=fr(PL[i]);x,y=ballat(t,i);ballm(im,x,y,10,t*4);v,p=view(im,lp(150,166,u),lp(262,290,u),lp(1.14,1.4,u));LB(v,t,a+.03,c['pop2']-.03,'ONE TURN','',None,GOLD)
    elif t<c['know']:
        a=c['pop2'];z=c['bang'];i=play(t,[(0,11),(z,11),(z+.12,12),(z+.30,13),(99,13)]);d=PL[i];im=fr(d);kx,ky=PL[11]['knee']
        if t<z:x,y=ballat(t,11);ballm(im,x,y,10,t*4)
        else:x,y=ballat(t,11);drop(im,t-z,x,y,t)
        sx,sy=shake(t-z,6);v,p=view(im,166+sx,290+sy,1.4);x,y=p(kx,ky);ring(v,x,y,t-z,170);popt(v,cl(x+62,70,205),y-62,t-z);LB(v,t,a+.03,c['know']-.03,'ONE POP','',None,RED)
    elif t<LOOP:
        a=c['know'];d=SN[4];im=on(T3,d);vessels(im,d['rp'],1.);j=math.sin(t*5)*1.5;v,p=view(im,124+j,268,lp(1.22,1.12,ss(t,a,LOOP)));LB(v,t,a+.05,LOOP-.06,'NOW YOU KNOW','WHAT SNAPPED',p(68,314),RED)
    else:
        q=(t-LOOP)/(DUR-LOOP);k=int(cl(q*4.3,0,3));im=fr(PL[k]);x,y=ballat(t,k);ballm(im,x,y,10,t*8);v,p=view(im,150,262,1.14)
    return cuts(v,t,C,['heard','go','two','front','now','shoe','body','rope','that','fills','torn','usual','coach','then','dam','test','heal','thats','rehab','some','one','one1','know',c['turn']-.05,c['nxt']+.16,c['cush']-.12,LOOP])
# ------------------------------------------------ two knees, two clocks
def _half(col,flip=False):
    im=np.zeros((VH,135,3),np.uint8);n=noise(H,W,14,3)[:VH,:135];im[:]=ramp(np.clip(.35+.25*n+.12*(1-Y_[:VH,:135]/VH),0,.99),hx(col),.9);return im
HL,HR_=_half('10122a 1a1f42 26305c 344478'),_half('08242a 0e383e 165054 206a6a');_e=PAIR[0]
def puff(b,k,t,wob):
    """clothless diagram: swelling as a soft red cushion round the joint"""
    y,x=np.mgrid[0:VH,0:135];d=np.hypot((x-67)/(36+22*k),(y-218)/(46+26*k))+.02*np.sin(np.arctan2(y-218,x-67)*7+t*3)*wob;bb=np.tile(B8+.5,(VH//8+1,18))[:VH,:135];m=(d<1)&(bb<k*(1.02-.55*d));b[m]=np.where((d<.6)[...,None],np.array([206,40,48]),np.array([160,24,38]))[m].astype(np.uint8);e=(np.abs(d-1)<.035)&(k>.03);b[e]=(255,150,130)
def two(t):
    a=c['usual'];z=c['coach'];u=cl((t-a-.1)/(z-a-.45));v=np.zeros((VH,VW,3),np.uint8);D=u*2.                      # days
    for i,(b0,k) in enumerate(((HL,cl(D/.25)),(HR_,cl((D-.55)/1.35)))):
        b=b0.copy();k=k*k*(3-2*k);im=np.zeros((VH,135,3),np.uint8);mm=np.zeros((VH,135),bool);s=.86;A=np.float32([[s,0,67-135*s],[0,s,218-163*s]]);im=cv2.warpAffine(_e['im'],A,(135,VH),flags=0);mm=cv2.warpAffine(_e['m'].astype(np.uint8),A,(135,VH),flags=0)>0;o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0
        leg=np.abs(np.arange(135)[None]-67-np.zeros((VH,1)))<(44+16*k*np.exp(-((np.arange(VH)[:,None]-214)/50.)**2));e=leg&~(np.roll(leg,1,1)&np.roll(leg,-1,1));b[leg]=(b[leg]*.75+np.array([70,60,84])*.4).clip(0,255).astype(np.uint8);b[e]=(190,204,226);b[o]=(20,10,18);b[mm]=im[mm];puff(b,k,t,1.);v[:,i*135:(i+1)*135]=b
    v[:,133:137]=(18,16,24);v[:,134:136]=CREAM[:,134:136]
    # sun and moon pass over both
    v[24:62]=np.where((np.tile(B8+.5,(5,34))[:38,:VW]<.5+.5*math.cos(D*2*math.pi))[...,None],np.array([92,160,214]),np.array([18,22,60])).astype(np.uint8);v[22:24]=(18,16,24);v[62:64]=(18,16,24)
    for j in range(5):
        x=int(VW*.5+(j*.5-D)*220)
        if -14<x<VW+14:
            if j%2==0:cv2.circle(v,(x,43),12,(90,50,8),-1);cv2.circle(v,(x,43),11,(255,206,70),-1);cv2.circle(v,(x-3,40),4,(255,240,170),-1)
            else:cv2.circle(v,(x,43),11,(224,230,246),-1);cv2.circle(v,(x+5,40),9,(18,22,60),-1)
    tag(v,67,92,'ROPE',(196,120,16));tag(v,202,92,'CUSHION',(24,128,124));swell(v,67,326,cl(D/.25),min(D*24,6.),name=None);swell(v,202,326,cl((D-.55)/1.35),(D*24)%12,name=None)
    LB(v,t,a+.05,c['day']-.03,'USUALLY SWELLS','LATER',None,GRN);LB(v,t,c['day'],z-.03,'OVER A DAY','OR TWO',None,GRN);return v
def lach(t):
    a,b,h,p_=c['test'],c['bend'],c['hold'],c['pull'];k=0 if t<h-.02 else 1 if t<h+.12 else 2 if t<p_+.10 else (3 if t<p_+.22 else 4)
    if t>p_+.55:k=(4,3,2,3,4,4,4)[int((t-p_-.55)*12)%7]
    d=EX[k];im=fr(d);kx,ky=d['knee'];
    if t>p_:q=ss(t,p_,p_+.3);x,y=d['sh'];arrow(im,(x-34,y+34),(x-34,y+34-46*q),(255,226,90),9)
    v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,270,1.2)),(h,(142,278,1.45)),(p_,(132,276,1.5)),(c['heal'],(130,274,1.56))]))
    if b<t<h:x,y=p(kx,ky);cv2.ellipse(v,(int(x),int(y)),(int(28+3*math.sin(t*9)),)*2,0,0,360,(18,14,28),5);cv2.ellipse(v,(int(x),int(y)),(int(28+3*math.sin(t*9)),)*2,0,0,360,(255,226,90),3)
    LB(v,t,a+.05,b-.03,'TEST THE ROPE','',None,GRN);LB(v,t,b,h-.03,'BEND THE KNEE','A LITTLE',None,GRN);LB(v,t,h,p_-.03,'HOLD THE THIGH','',p(*d['th']),GRN);LB(v,t,p_,c['heal']-.03,'PULL THE SHIN','FORWARD',None,GRN);return v
def duel(t):
    a,hs,b,s=c['heal'],c['hstop'],c['hers'],c['soft'];pull=lambda t0:ss(t,t0,t0+.13)
    i=slipx(t,[(hs-.12,0),(hs,3),(c['hard']-.12,3),(c['hard']-.10,0),(c['hard'],3)]);j=slipx(t,[(b+.05,0),(s+.25,8),(s+.40,7),(s+.55,8)]);A=on(T4,LO[i]);B=on(T4,LB_[j])
    q=min([t-x for x in(hs,c['hard']) if t>=x] or [9]);sx=int(round(5*math.exp(-q*9)*math.sin(q*60))) if q<1 else 0
    if q<.25:
        for w in range(6):an=w*1.05+.3;x,y=170,146;cv2.line(A,(int(x+math.cos(an)*(26+q*60)),int(y+math.sin(an)*(26+q*60))),(int(x+math.cos(an)*(38+q*90)),int(y+math.sin(an)*(38+q*90))),(255,248,200),3)
    arrow(A,(236,222),(236-9*i-8,222),(120,240,180),10);arrow(B,(236,222),(236-10*j-8,222),(255,120,90),10)
    if j>2:
        x=int(108-1.2*j)
    v=np.zeros((VH,VW,3),np.uint8);fa=lambda z,off:z[4:244,15+off:285+off] if off>=0 else np.roll(z,-off,1)[4:244,15:285];v[:240]=fa(A,sx);v[240:]=fa(B,0);dim=t<b
    if dim:v[240:]=(v[240:]*.45).astype(np.uint8)
    v[237:243]=(18,16,24);v[239:241]=CREAM[239:241];tag(v,206,44,'HEALTHY',(20,150,110));tag(v,206,284,'HERS',(196,40,52))
    LB(v,t,a+.05,c['hard']-.03,'IT STOPS YOU','',None,GRN,196);LB(v,t,c['hard'],b-.03,'HARD STOP','',None,GRN,196);LB(v,t,b+.02,s-.03,'HERS FEELS','',None,RED);LB(v,t,s,c['thats']-.03,'HERS FEELS','SOFT',None,RED);return v
WM=[np.isin(np.array(d['names']+[''])[d['p']],[n for n in d['names'] if n in('fskin','hijab','h_skinc','m_slv','bib','top','trou','sock','sole','lace')]) for d in WK]
def _plate(ds,ms):
    """empty hall: median of what is seen behind her"""
    o=np.zeros((H,W,3));n=np.zeros((H,W,1))
    for d,m in zip(ds,ms):k=~(cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0);o[k]+=d['im'][k];n[k]+=1
    im=(o/np.maximum(n,1)).astype(np.uint8);h=n[...,0]==0;im[h]=np.repeat(np.median(np.where(n>0,im,0)[:, 200:290],axis=1)[:,None],W,1).astype(np.uint8)[h];return im
_b=pk('empty');CO_BG,SHB=_b['wide'],_b['shoe']
SHM=[np.isin(np.array(d['names']+[''])[d['p']],['top','trou','sock','sole','lace','m_slv','h_skinc']) for d in SH]
if __name__=='__main__':main('snappedrope',frame,DUR,sys.argv)
