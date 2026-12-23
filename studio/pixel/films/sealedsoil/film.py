from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/sealedsoil')
from sect import *
C,DUR=cues('sealedsoil',dict(full=('and its full',0,-.04),surg=('the surgeon',0,-.05),clean=('cleans it',0,-.02),puts=('puts down',0,-.06),leaves=('and leaves',0,-.08),did=('did she',0,-.08),imag=('imagine',0,-.10),line=('a neat',0,-.05),farm=('the farmer',0,-.08),go=('go under',0,-.10),still=('theres still',0,-.06),beside=('beside it',0,-.06),strip=('a strip',0,-.03),dead=('its dead',0,-.05),noblood=('no blood',0,0),white=('white cells',0,-.08),so=('so do',0,-.06),neith=('neither',0,-.08),but=('but the',0,-.06),there=('there with',0,0),food=('with food',0,-.03),shes=('and she has',0,-.08),closed=('closed the',0,0),mult=('they multiply',0,-.05),pus_=('builds up',0,-.12),noway=('no way',0,-.10),deeper=('it pushes',0,-.06),abx=('antibiotics help',0,-.08),cant=('but they',0,-.06),knife=('knife',0,0),first=('so first',0,-.08),cut=('cut away',0,-.04),wash=('then wash',0,-.08),again=('wash it again',0,-.05),cover=('cover it',0,-.08),open_=('and leave it',0,-.05),tet=('check his',0,-.08),shots=('shots',0,0),look=('look again',0,-.08),two=('two days',0,0),pink=('clean and',0,-.08),now=('now you',0,-.05),stitch=('stitch she',0,-.05),sdf=('she didnt',0,-.08),dirty=('a dirty',0,-.08),twice=('twice',0,0),once=('once by',0,-.06),dress=('dressing then',0,-.04),then=('then when',0,-.06),earn=('earned it',0,0),byn=('by a needle',0,-.04)),tail=.95)
R_=(214,60,52);G_=(70,140,70);T_=(20,140,130);A_=(222,140,34);B_=(60,110,200);P_=(130,60,200);LOOP=DUR-.50
MARK=C['imag']
def motes(im,t,c=(255,240,196),n=16):
    r=np.random.default_rng(3)
    for i in range(n):x=int((r.uniform(0,W)+t*r.uniform(-9,9))%(W-2));y=int((r.uniform(0,H)+t*r.uniform(4,12))%(H-2));im[y:y+2,x:x+2]=c
def crumbs(im,x,y,q,n=14,seed=1,v=70):
    if not 0<=q<.8:return
    r=np.random.default_rng(seed)
    for i in range(n):a=r.uniform(-2.9,-.2);s=r.uniform(.3,1)*v;grain(im,x+math.cos(a)*s*q*2,y+math.sin(a)*s*q*2+260*q*q,r.uniform(1.4,3.6),i+40)
def cool(v,k=1.):
    """the what-if: colder light"""
    a=v.astype(float);g=a@np.array([.3,.59,.11]);b=np.stack([g*.70+a[...,0]*.22,g*.52+a[...,1]*.46,g*.50+a[...,2]*.46+26],-1);return np.clip(a*(1-k)+b*k,0,255).astype(np.uint8)
def whatif(v,t):
    y=26;v[y+3:y+33,13:119]=(8,14,20);v[y-2:y+30,8:116]=(12,20,30);v[y:y+28,10:114]=(190,220,232);txt(v,(62,y+14),'WHAT IF',VT(32),(18,44,66),'mm')
# ------------------------------------------------ the needle, thread behind it
def needle(im,x,y,sc=1.,rot=0.,th=True,t=0.):
    d=TL['hold'];mm=tipat(im,d,x,y,sc,rot,sh=(14,22))
    if th:
        P=bez([(x-14*sc,y-10*sc),(x-34*sc,y-70*sc+5*math.sin(t*5)),(x+30*sc,y-70*sc),(x+70*sc+6*math.sin(t*4),y-10*sc)],22);poly(im,P,(8,10,24),3);poly(im,P,(84,112,200),1)
def armscene(t,**k):
    im=TABLE.copy();armon(im);wound(im,**k);return im
def hook(t):
    """needle comes down, stops dead, waits, goes away"""
    im=armscene(t,o=1.,dirt=1.,shake_=max(0,1-(t-.36)*3) if .36<t<.7 else None);u=cl(t/.36);j=0 if t<.36 else 5*math.exp(-(t-.36)*9)*math.sin((t-.36)*60)
    x,y=lp(CXW+74,CXW+16,u*u),lp(CYW-96,CYW-20,u*u)+j+1.2*math.sin(t*7);crumbs(im,CXW,CYW-8,t-.36,16,3,60)
    needle(im,x,y,.92,t=t);return im
def jet(im,x0,y0,x1,y1,t,n=44,w=3.):
    r=np.random.default_rng(int(t*30))
    for i in range(n):
        q=r.random();x,y=lp(x0,x1,q)+r.normal(0,w)*(1+q),lp(y0,y1,q)+30*(q*q-q)*.6+r.normal(0,w*.6)*(1+q);dx,dy=(x1-x0),(y1-y0);L=math.hypot(dx,dy);l=r.uniform(5,12);cv2.line(im,(int(x),int(y)),(int(x-dx/L*l),int(y-dy/L*l)),((96,176,226),(176,226,250),(255,255,255))[i%3],2)
    for i in range(18):a=r.uniform(-3.1,0);d=r.uniform(6,48);cv2.circle(im,(int(x1+math.cos(a)*d),int(y1+math.sin(a)*d*.8)),int(r.integers(1,4)),((190,232,252),(236,250,255))[i%2],-1)
def nozzle(im,x,y,rot=0.):
    """big wash syringe, tip at x,y, body goes up right"""
    a=math.radians(-48+rot);c,s=math.cos(a),math.sin(a);f=lambda u,w:(x+c*u-s*w,y+s*u+c*w)
    def seg(u0,u1,w0,w1,col):
        q=np.array([f(u0,-w0),f(u1,-w1),f(u1,w1),f(u0,w0)]).round().astype(np.int32);cv2.fillPoly(im,[q],col);cv2.polylines(im,[q],True,OL,2)
    seg(0,26,3,5,(226,236,238));seg(26,150,19,19,(206,232,238));q=np.array([f(30,-15),f(120,-15),f(120,15),f(30,15)]).round().astype(np.int32);cv2.fillPoly(im,[q],(104,186,226))
    q=np.array([f(30,-12),f(146,-12),f(146,-7),f(30,-7)]).round().astype(np.int32);cv2.fillPoly(im,[q],(240,252,255))
    for i in range(6):poly(im,[f(44+i*15,18),f(44+i*15,8)],(30,60,80),1)
    seg(150,158,27,27,(188,208,214))
def moon(v,x,y,r,ph=0):
    yy_,xx_=np.mgrid[0:v.shape[0],0:v.shape[1]];d=np.hypot(xx_-x,yy_-y);b=np.tile(B8+.5,(v.shape[0]//8+1,v.shape[1]//8+1))[:v.shape[0],:v.shape[1]];k=(d<r+16)&(d>=r)&(b<.34*(1-(d-r)/16));v[k]=(v[k]*.5+np.array([200,214,240])*.5).astype(np.uint8);m=d<r;s=.80-.35*((xx_-x)+(yy_-y))/(2*r)*.7;p=hx('8a90a8 b4b8c8 d8d8d8 f0ecdc fffbec');v[m]=p[np.clip(np.floor(np.clip(s,0,.99)*5+(b-.5)*.9),0,4).astype(int)][m]
    for a,c,q in((-.3,-.2,.22),(.25,.3,.28),(.35,-.35,.14),(-.35,.4,.13)):k=np.hypot(xx_-x-a*r,yy_-y-c*r)<q*r;v[k&m]=(v[k&m]*.86).astype(np.uint8)
    e=(d>=r)&(d<r+1.5);v[e]=(20,24,44)
def tile(v,t,t0,y,a,tick):
    """a vaccination card with a box to tick"""
    q=ss(t,t0,t0+.18)
    if q<=0:return
    x0=int(lp(300,9,q));w,h=250,74;xs=max(0,x0);x1=min(VW,x0+w)
    if x1<=xs:return
    v[y+5:y+h+5,min(VW,xs+5):min(VW,x1+5)]=(v[y+5:y+h+5,min(VW,xs+5):min(VW,x1+5)]*.4).astype(np.uint8);v[y-2:y+h+2,max(0,xs-2):min(VW,x1+2)]=(24,14,10);v[y:y+h,xs:x1]=(246,238,214);v[y:y+18,xs:x1]=(60,120,96)
    if q>.95:
        for i in range(5):v[y+6:y+12,x0+12+i*14:x0+20+i*14]=(170,214,190)
        txt(v,(x0+12,y+33),a[0],VT(32),(34,24,18),'lm');txt(v,(x0+12,y+57),a[1],VT(32),(34,24,18),'lm');bx=x0+w-52;cv2.rectangle(v,(bx,y+28),(bx+36,y+64),(34,24,18),3);z=t-tick
        if z>0:
            P=[(bx+6,y+46),(bx+15,y+57),(bx+34,y+24)];k=cl(z/.14);Q=[P[0],(lp(P[0][0],P[1][0],min(1,k*2)),lp(P[0][1],P[1][1],min(1,k*2)))]
            if k>.5:Q.append((lp(P[1][0],P[2][0],k*2-1),lp(P[1][1],P[2][1],k*2-1)))
            poly(v,Q,(10,60,34),9);poly(v,Q,(54,176,96),5)
def germn(t):
    """how many bacteria are out, 7 to all"""
    k=[(C['but'],7),(C['shes'],8),(C['mult'],9),(C['mult']+.55,18),(C['mult']+1.1,34),(C['noway'],56),(C['deeper'],74),(C['abx'],NB)]
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<=b:return p if t<=a else lp(p,q,(t-a)/(b-a))
    return NB
def press(t):return ss(t,C['pus_'],C['abx']) *.92+.05*math.sin(t*6)*(t>C['noway'])
def barf(t):
    f=.18+.82*(germn(t)-7)/(NB-7);
    if t>C['abx']:f=1-.24*ss(t,C['abx']+.5,C['cant']+.1)+.10*ss(t,C['cant']+.2,C['first'])
    if t>C['first']:f=lp(.86,.34,ss(t,C['first'],C['cut']+.05))-.20*ss(t,C['cut']+.2,C['wash'])-.08*ss(t,C['wash']+.2,C['again'])-.05*ss(t,C['again']+.1,C['cover'])
    return f
def under(t):
    """everything that happens below the neat line"""
    p=press(t) if t>C['pus_'] else 0.;im,ins,g=base(0.,p,cold=1.);n=germn(t);wb=t>=C['but']
    if t>C['pus_']:pus(im,ins,t,lp(356,184,ss(t,C['pus_'],C['deeper']+.4)))
    flow(im,g,t);soil(im,g,t)
    if t>=C['white']:
        for i in(1,2,3):riders(im,g,t,C['white']-.15+i*.05,'w',i,5,.85)
        riders(im,g,t,C['white']+.1,'w',5,4,.8)
    if C['so']<=t<C['abx']+9:
        for i in(1,3,2):riders(im,g,t,C['so']-.12+i*.05,'b',i,6,.85)
    if t>=C['abx']:
        for i in(5,6,7):
            for j in range(9):
                z=(t-C['abx'])*1.25-j*.11
                if z<0:continue
                if z<1:x,y=vpos(g,i,z)
                else:
                    w=min(1,(z-1)*1.5);e=V[i][-1];r=np.random.default_rng(i*20+j);ty=lp(230,385,r.random());x0,y0=scr(g,e[0],e[1]);tx=CX+r.uniform(-.2,.95)*max(4,g[int(ty)]-6);x,y=lp(x0,tx,w)+2*math.sin(t*5+j),lp(y0,ty,w)+2*math.cos(t*4+j)
                bead(im,x,y,j+t*2)
    if t<C['but']-.0:
        germs(im,g,t,0)
    else:
        q=t-C['but'];germs(im,g,t,n if q>.35 else 7*q/.35,ss(t,C['abx']+.6,C['cant']+.1)*.62)
        if C['there']<=t<C['shes']+.3:       # they eat: crumbs of dead fat
            for i in range(7):
                z=((t*1.7+i/7)%1);x,y=scr(g,122+(i*17)%24,200+(i*29)%60);im[int(y-z*7):int(y-z*7)+2,int(x+3*math.sin(i)):int(x+3*math.sin(i))+2]=(214,208,180)
    stitch(im,g);return im,ins,g
def frame(t):
    v=_frame(t)
    if C['but']<=t<C['cover']:hud(v,t,C['but']+.05,max(0,barf(t)))
    return cuts(v,t,C,['surg','puts','leaves','did','imag','farm','go','first','cover','tet','look','pink','sdf','dirty',LOOP])
def _frame(t):
    if t<C['surg']:
        im=hook(t);motes(im,t);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(CXW+44,CYW-34,1.30)),(.36,(CXW+38,CYW-26,1.42)),(C['full'],(CXW+34,CYW-18,1.5)),(C['full']+.35,(CXW+14,CYW-4,1.85)),(C['surg'],(CXW+12,CYW-2,2.0))]),(*shake(t-.36,8),0))])
        LB(v,t,.40,C['surg']-.04,'A DEEP CUT','FULL OF SOIL',p(CXW-12,CYW+28),A_,376);return v
    if t<C['puts']:
        q=t-C['surg'];k=ss(t,C['surg']+.12,C['puts']-.05);im=armscene(t,o=1.,dirt=1-k);tx,ty=CXW+18*math.sin(q*6)*AX[1]+4,CYW+30*math.cos(q*6);jet(im,CXW+66,CYW-92,tx,ty,t);nozzle(im,CXW+66,CYW-92)
        r=np.random.default_rng(5)
        for i in range(16):
            z=(q*1.5-i*.05)
            if 0<z<1:x,y=w2s(r.uniform(-.8,.8),r.uniform(-.5,.8));grain(im,x-50*z*r.uniform(.4,1.4),y+110*z*z+10*z,r.uniform(1.6,4),i+9)
        v,p=view(im,*keys(t,[(C['surg'],(CXW+24,CYW-30,1.45)),(C['puts'],(CXW+16,CYW-18,1.62))]));LB(v,t,C['surg']+.04,C['puts']-.05,'SHE CLEANS IT','',None,T_,376);return v
    if t<C['leaves']:
        # the needle goes back on the tray
        im=TRAY.copy();q=t-C['puts'];hit=.42;u=cl(q/hit);y=lp(-150,268,u*u) if q<hit else 268-7*abs(math.sin((q-hit)*17))*math.exp(-(q-hit)*8);x=lp(210,150,u);r=lp(-60,-24,u)+(5*math.exp(-(q-hit)*8)*math.sin((q-hit)*40) if q>hit else 0);k=int(4+40*(1-u))
        paste(im,TL['holder'],x,y,1.05,r,(k,k+4))
        if q<hit+.1:
            hu=max(0,(q-hit*.7)*2.4);paste(im,PN,x+66+60*hu,y-150-260*hu,1.,0,(k+10,k+16))
        if 0<q-hit<.35:
            for i in range(9):a=i*.698;z=(q-hit)/.35;poly(im,[(150+math.cos(a)*(50+60*z),262+math.sin(a)*(40+50*z)),(150+math.cos(a)*(62+66*z),262+math.sin(a)*(50+56*z))],(255,255,240),2)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['puts'],(150,240,1.14)),(C['leaves'],(150,252,1.3))]),(*shake(q-hit,6),0))]);LB(v,t,C['puts']+.04,C['leaves']-.04,'PUTS DOWN','THE NEEDLE',None,A_,376);return v
    if t<C['did']:
        im=armscene(t,o=1+.02*math.sin(t*5),dirt=0.);motes(im,t);v,p=view(im,*keys(t,[(C['leaves'],(CXW+10,CYW-20,1.35)),(C['did'],(CXW+6,CYW-4,1.8))]));LB(v,t,C['leaves']+.04,C['did']-.04,'AND LEAVES IT','WIDE OPEN',p(CXW,CYW+10),R_,376);return v
    if t<C['imag']:
        q=t-C['did'];im=clinic(t);b=0. if .75<q<.84 else 1.;g=(-.18,-.12) if q<.4 else ((.22,0) if q<.85 else (0,0));paste(im,surgeon(b,g,.55 if q>.3 else .2),150,306+1.5*math.sin(t*2.4),.95,0,(12,10));motes(im,t)
        z=t-C['did']-.55;v,p=view(im,*keys(t,[(C['did'],(150,236,1.12)),(C['imag'],(150,214,1.45))]))
        if z>0:
            k=1+1.4*(1-cl(z/.12));y=62+2*math.sin(t*6);Q=np.zeros((64,40,3),np.uint8);m=np.zeros((64,40),bool)
            for w,c in((13,OL),(8,(255,206,70))):cv2.ellipse(Q,(20,19),(12,12),0,-200,70,c,w);cv2.line(Q,(22,31),(20,42),c,w);cv2.circle(Q,(20,55),w//2,c,-1)
            m=Q.any(-1);M_=cv2.warpAffine(Q,np.float32([[k*1.1,0,214-20*k*1.1],[0,k*1.1,y+18-32*k*1.1]]),(VW,VH),flags=0);mm=M_.any(-1);v[mm]=M_[mm]
        LB(v,t,C['did']+.04,C['imag']-.05,'DID SHE FORGET','SOMETHING?',None,A_,376);return v
    if t<C['farm']:
        q=t-C['imag'];k=ss(t,C['imag']+.45,C['line']+.45);o=1-.97*ss(t,C['imag']+.40,C['line']+.25);im=armscene(t,o=o,dirt=0.,dead=True);stitches(im,k)
        u=lp(-.85,.85,k);x,y=w2s(u,.4*math.sin(k*38),0);
        z=ss(t,C['line']+.45,C['line']+.75);needle(im,x+10+150*z,y-10-170*z,.92,t=t)
        if z>.4:
            for i in range(4):glint(im,*w2s(-.6+i*.4,0,0),(t-C['line']-.6-i*.08)*2.4,11)
        v,p=view(im,*keys(t,[(C['imag'],(CXW+20,CYW-30,1.35)),(C['line']+.3,(CXW+8,CYW-6,1.7)),(C['farm'],(CXW+4,CYW,1.85))]));v=cool(v,.72);whatif(v,t);LB(v,t,C['imag']+.05,C['line']-.05,'IMAGINE SHE','HAD STITCHED IT',None,B_,376);LB(v,t,C['line']+.03,C['farm']-.04,'A NEAT LINE','',p(CXW-10,CYW+24),B_,376);return v
    if t<C['go']:
        q=t-C['farm'];im=farm(t);s=ss(t,C['farm']+.25,C['farm']+.6);farmer(im,150+1.5*math.sin(t*2),352+3*abs(math.sin(t*4.5)),.80,smile=round(s,1),mouth=round(.45*s,1),open=(1-.3*round(s,1),)*2,brow=round(.5*s,1));v,p=view(im,*keys(t,[(C['farm'],(150,250,1.12)),(C['go'],(150,262,1.32))]));v=cool(v,.36);whatif(v,t);LB(v,t,C['farm']+.04,C['go']-.05,'THE FARMER','GOES HOME HAPPY',None,B_,376);return v
    if t<C['go']+.42:
        im=armscene(t,o=0.,dirt=0.);stitches(im,1);u=(t-C['go'])/.42;v,p=view(im,CXW,CYW,lp(1.7,5.2,u**1.6));return cool(v,.72)
    if t<C['first']:
        im,ins,g=under(t);k=[(C['go']+.42,(150,150,2.6)),(C['still'],(150,216,1.35)),(C['still']+.6,(156,300,1.9)),(C['beside'],(158,318,2.2)),(C['strip']+.25,(122,236,1.95)),(C['dead'],(116,232,2.05)),(C['noblood'],(112,238,1.8)),(C['white'],(112,262,1.55)),(C['white']+.9,(106,250,1.8)),(C['neith'],(104,242,1.75)),(C['neith']+.3,(110,236,2.1)),(C['but'],(112,236,2.1)),(C['but']+.4,(124,238,1.95)),(C['food'],(126,236,2.1)),(C['shes']+.1,(146,190,1.7)),(C['mult'],(150,170,1.85)),(C['mult']+.35,(140,250,1.5)),(C['noway'],(150,268,1.3)),(C['deeper'],(150,268,1.25)),(C['deeper']+.8,(150,314,1.5)),(C['abx'],(150,300,1.3)),(C['cant'],(160,300,1.38)),(C['first'],(140,266,1.35))]
        zz=(150,0,0);sh=shake(t-C['closed']-.02,7) if t<C['mult'] else (0,0);v,p=view(im,*[a+b for a,b in zip(keys(t,k),(*sh,0))])
        if t<C['but']:v=cool(v,.25)
        G=lambda x,y:p(*scr(g,x,y));Y=376
        LB(v,t,C['go']+.44,C['still']-.03,'UNDER THAT LINE','',None,B_,Y);LB(v,t,C['still']+.03,C['beside']-.03,'STILL SOME SOIL','IN THE CORNER',p(CX+6,336),A_,60);LB(v,t,C['strip']+.0,C['dead']-.03,'A STRIP OF','CRUSHED FAT',G(128,238),R_,Y);LB(v,t,C['dead']+.03,C['white']-.04,"IT'S DEAD:",'NO BLOOD GETS IN',G(124,246),R_,Y)
        LB(v,t,C['white']+.03,C['so']-.03,'WHITE CELLS','TRAVEL BY BLOOD',None,B_,Y);LB(v,t,C['so']+.03,C['neith']-.04,'SO DO','ANTIBIOTICS',None,T_,Y);LB(v,t,C['neith']+.03,C['but']-.03,'NEITHER CAN','GET TO THAT STRIP',None,R_,Y)
        LB(v,t,C['but']+.04,C['food']-.02,'BACTERIA ARE','ALREADY THERE',G(130,232),P_,Y);LB(v,t,C['food']+.01,C['shes']-.03,'WITH FOOD','',None,P_,Y);LB(v,t,C['shes']+.03,C['mult']-.03,'SHE JUST CLOSED','THE DOOR FOR THEM',None,R_,Y);LB(v,t,C['mult']+.02,C['pus_']-.03,'THEY MULTIPLY','',None,P_,Y);LB(v,t,C['pus_']+.02,C['noway']-.02,'PUS BUILDS UP','',None,A_,Y);LB(v,t,C['noway']+.01,C['deeper']-.03,'NO WAY OUT','',None,R_,Y);LB(v,t,C['deeper']+.03,C['abx']-.04,'IT PUSHES','DEEPER',None,R_,Y)
        LB(v,t,C['abx']+.04,C['cant']-.03,'ANTIBIOTICS','HELP',None,T_,Y);LB(v,t,C['cant']+.03,C['first']-.04,"BUT CAN'T",'REPLACE THE KNIFE',None,R_,Y)
        if C['neith']+.25<t<C['but']:        # stop marks at the blind ends
            for i in(1,2,3):x,y=p(*vpos(g,i,1.));x+=12;a=5+int(1.5*math.sin(t*14));[cv2.line(v,(int(x-a),int(y-a*s_)),(int(x+a),int(y+a*s_)),c,w) for w,c in((6,(60,6,16)),(3,(240,60,60))) for s_ in(1,-1)]
        if t>C['noway'] and t<C['abx']:
            x0=CX
            for i in range(4):
                a=[-.2,.5,2.64,3.3][i] if 0 else [0.35,1.2,1.94,2.8][i];z=(t*2.2)%1;r0,r1=70+12*z,92+12*z;c_=(CX,300);A,B=p(c_[0]+math.cos(a)*r0*.62,c_[1]+math.sin(a)*r0*1.1),p(c_[0]+math.cos(a)*r1*.72,c_[1]+math.sin(a)*r1*1.12)
                if max(A[1],B[1])<372:cv2.arrowedLine(v,tuple(map(int,A)),tuple(map(int,B)),OL,8,tipLength=.5);cv2.arrowedLine(v,tuple(map(int,A)),tuple(map(int,B)),(255,226,90),4,tipLength=.5)
            if int(t*6)%2:edge(v,(214,40,50))
        z=t-C['closed']+.12
        if 0<z<1.05:
            for s_ in(-1,1):
                d=lp(74,34,1-math.exp(-z*9))+4*math.exp(-z*5)*math.sin(z*30);A,B=p(CX+s_*(d+44),Y0+34),p(CX+s_*d,Y0+34);A=(A[0],A[1]);cv2.arrowedLine(v,tuple(map(int,A)),tuple(map(int,B)),OL,13,tipLength=.42);cv2.arrowedLine(v,tuple(map(int,A)),tuple(map(int,B)),(250,238,208),8,tipLength=.42)
        z=t-C['deeper']-.42
        if t<C['abx'] and z>0:b=card(v,z,'STITCH IT','TIDY',84);cross(v,z-.36,*b)
        if t>C['knife']-.28:
            u=1-math.exp(-(t-C['knife']+.28)*9);B=np.zeros((H,W,3),np.uint8);tipat(v,TL['scal'],lp(300,128,u),lp(-40,214,u)+1.5*math.sin(t*7),.72);glint(v,134,206,(t-C['knife']-.02)*2.4,18)
        return v
    if t<C['cover']:
        rw=cl((t-C['first'])/(C['cut']-C['first']));q=t-C['cut'];cutp=ss(t,C['cut']+.16,C['wash']-.14);o=ss(t,C['first'],C['cut']+.06);pp=press(C['abx'])*(1-o);w1=ss(t,C['wash']+.1,C['cover']-.12)
        im,ins,g=base(o,pp,cutp if q>.1 else 0.,light=max(.02,o));
        if o<.7:pus(im,ins,t,lp(184,410,o/.7))
        flow(im,g,t);wet=t>=C['wash'];tipx,tipy=0,0
        if wet:
            sx=CX+20*math.sin((t-C['wash'])*7);sy=300+30*math.cos((t-C['wash'])*5);jet(im,CX+34,176,sx,sy,t,40,3.4);fl=ins&(Y_>334+3*np.sin(X_/6.+t*9));mixc(im,fl&(DM<.7),(150,210,240),.6)
        soil(im,g,t,gone=w1,o=1.);nn=lp(NB,14,o) if t<C['cut']+.1 else 14;yc=178+104*cutp
        germs(im,g,t,nn if not wet else 14,0,gone=(lambda x,y,k:(k=='t' and y<yc+4 and q>.1) or (k=='c' and w1>cl((y-200)/200.))))
        if .1<q and t<C['wash']+.25:           # slices of dead fat lifted away
            r=np.random.default_rng(9)
            for i in range(12):
                y0=184+i*8.5;z=(cutp*104+178-y0)/46.+max(0,t-C['wash'])*3
                if 0<z<1.7 and (cutp<1 or t<C['wash']+.25):
                    x,y=scr(g,CX-18+r.uniform(-9,9),y0);x-=6+34*z;y-=150*z*z*.5+44*z;s=r.uniform(5,9)*(1-.35*z);a=z*4+i;Q=np.array([(x+math.cos(a+b_)*s*(1.5 if j%2 else 1),y+math.sin(a+b_)*s*.7) for j,b_ in enumerate((0,1.3,2.5,3.8,5.1))]).round().astype(np.int32);cv2.fillPoly(im,[Q],(134,130,116));cv2.polylines(im,[Q],True,(30,26,30),2);im[max(0,int(y)-1):int(y)+1,max(0,int(x)-2):int(x)+2]=(196,192,172)
                    if i%3==0:rod(im,x+4,y-3,a)
        if q>-.05 and t<C['wash']+.12:
            e=1-math.exp(-(q+.05)*12);z=max(0,t-C['wash']+.12)*4;x,y=scr(g,CX-30*math.sqrt(max(0,1-((min(yc,279)-230)/50.)**2))**.7,yc);x=max(x,0);tipat(im,TL['scal'],lp(330,x+3+2*math.sin(t*30),e)+160*z,lp(40,yc,e)-160*z,.95)
        if wet:nozzle(im,CX+34,176)
        if t>C['again']+.2:
            for i in range(5):glint(im,*scr(g,[118,112,120,176,182][i]*1.,[190,226,262,240,300][i]),((t-C['again'])*1.5-i*.13-.2)%1.2,8)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['first'],(150,262,1.25)),(C['cut'],(140,236,1.35)),(C['cut']+.5,(120,226,1.6)),(C['wash']-.05,(122,234,1.6)),(C['wash']+.3,(150,250,1.25)),(C['again'],(150,262,1.32)),(C['cover'],(150,250,1.15))]),(*shake(q-.12,3),0))])
        if rw<1 and t<C['cut']:            # rewind
            v=np.stack([np.roll(v[...,i],d,1) for i,d in((0,5),(1,0),(2,-5))],-1)
            for y in range(int(t*400)%40,VH,40):v[y:y+4]=np.clip(v[y:y+4].astype(int)+60,0,255)
            for i in(0,1):cv2.fillPoly(v,[np.array([(108+i*34,236),(142+i*34,212),(142+i*34,260)],np.int32)],(20,10,10));cv2.fillPoly(v,[np.array([(113+i*34,236),(139+i*34,218),(139+i*34,254)],np.int32)],(255,240,200))
        LB(v,t,C['first']+.05,C['wash']-.04,'FIRST CUT AWAY',"WHAT'S DEAD",None,R_,376);LB(v,t,C['wash']+.03,C['again']-.02,'THEN WASH IT','',None,B_,376);LB(v,t,C['again']+.02,C['cover']-.04,'AND WASH IT','AGAIN',None,B_,376);return v
    if t<C['tet']:
        q=t-C['cover']
        if t<C['open_']:
            im=armscene(t,o=1.,dirt=0.,dead=False,left=False,pink=.25);u=cl(q/.26);l=1-u*u;x,y=CXW+90*l,CYW-150*l;pad_(im,x,y,.95*(1+.25*l),PADR+16*l,l)
            hu=max(0,q-.28)*5;paste(im,PN,x+92+60*hu,y-66-150*hu,.95,0,(16+20*l,20+30*l));crumbs(im,0,0,-1)
            v,p=view(im,*[a+b for a,b in zip(keys(t,[(C['cover'],(CXW+24,CYW-30,1.2)),(C['open_'],(CXW+12,CYW-10,1.5))]),(*shake(q-.26,3),0))]);LB(v,t,C['cover']+.03,C['open_']-.02,'COVER IT','',None,T_,376);return v
        im,ins,g=base(1.,0,1.,light=1.);flow(im,g,t);k=ins&(Y_>Y0+22+4*np.sin(X_/9.));im[k]=GZ[k];e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[e&~k&ins]=OL
        x0,x1=62,238;yt=112;im[yt-2:yt+14,x0-2:x1+2]=OL;im[yt:yt+12,x0:x1]=GZ[yt+100:yt+112,x0:x1];im[yt:yt+2,x0:x1]=(255,255,250);z=5*math.sin(t*8)
        for s in(-1,1):A=(CX+s*22,164);B=(CX+s*(56+z),164);cv2.arrowedLine(im,tuple(map(int,A)),tuple(map(int,B)),OL,9,tipLength=.4);cv2.arrowedLine(im,tuple(map(int,A)),tuple(map(int,B)),(60,176,110),5,tipLength=.4)
        v,p=view(im,*keys(t,[(C['open_'],(150,214,1.35)),(C['tet'],(150,226,1.18))]));LB(v,t,C['open_']+.02,C['tet']-.04,'LEAVE IT OPEN','NO STITCHES YET',None,T_,376);return v
    if t<C['look']:
        im=TABLE.copy();armon(im);bandage(im,ss(t,C['tet'],C['tet']+.55));motes(im,t);v,p=view(im,*keys(t,[(C['tet'],(CXW+20,CYW-34,1.15)),(C['look'],(CXW+18,CYW-44,1.32))]));tile(v,t,C['tet']+.10,74,('CHECK TETANUS','SHOTS'),C['shots']+.02);return v
    if t<C['pink']:
        q=(t-C['look'])/(C['pink']-C['look']);u=q*2;i=int(min(1,u));w=u-i;day=.5-.5*math.cos(2*math.pi*u) if u<2 else 0.
        # two nights go by: moon up, moon down, a flash of day between
        k=math.sin(math.pi*w);im=NIGHT.copy();dk=(DM<cl((.34-k)*3.2));im[dk]=FARM_[dk];v,p=view(im,150,lp(232,246,q),1.13)
        x=lp(-20,VW+20,w);y=190-120*math.sin(math.pi*w);m=v.copy();moon(m,x,y,23);z=np.zeros((VH,VW),bool);z[:int(p(0,262)[1])]=True;v[z]=m[z]
        n=1 if u<1 else 2;c=(255,226,150);yb=250;v[yb-4:yb+46,56:214]=(14,12,20);v[yb-2:yb+44,58:212]=(238,226,196);v[yb-2:yb+10,58:212]=(176,64,44);txt(v,(135,yb+27),f'DAY {n}',VT(32),(40,24,20),'mm')
        LB(v,t,C['look']+.05,C['pink']-.05,'LOOK AGAIN','IN 2 DAYS',None,B_,376);return v
    if t<C['sdf']:
        q=t-C['pink'];n=t>=C['now'];k=ss(t,C['now']+.10,C['sdf']-.22);im=armscene(t,o=1-.97*ss(t,C['now']+.05,C['sdf']-.35),dirt=0.,pink=1.,dead=False,left=False)
        if not n:
            u=cl((q-.06)/.34);u=u*u
            if u<1:pad_(im,CXW+190*u,CYW-230*u,.95*(1+.3*u),PADR+40*u,u)
            for i in range(5):glint(im,*w2s(-.6+i*.3,(-.3,.3)[i%2]),(q-.38-i*.06)*2.6,10)
        else:
            stitches(im,k);u=lp(-.85,.85,k);x,y=w2s(u,.4*math.sin(k*38),0);z=1-ss(t,C['now'],C['now']+.14);needle(im,x+10+90*z,y-10-110*z,.92,t=t)
        v,p=view(im,*keys(t,[(C['pink'],(CXW+14,CYW-14,1.4)),(C['now'],(CXW+4,CYW,1.95)),(C['sdf'],(CXW+10,CYW-10,1.6))]));LB(v,t,C['pink']+.04,C['now']-.03,'CLEAN AND PINK?','',p(CXW,CYW+8) if q>.36 else None,(220,90,110),376);LB(v,t,C['now']+.02,C['sdf']-.04,'NOW YOU STITCH','',None,T_,376);return v
    if t<C['dirty']:
        q=t-C['sdf'];im=clinic(t);paste(im,surgeon(1. if not .3<q<.39 else 0,(0,0),0.,1.),150,306+1.5*math.sin(t*2.4)-2*math.sin(math.pi*cl(q/.4)),.95,0,(12,10));motes(im,t);v,p=view(im,*keys(t,[(C['sdf'],(150,226,1.3)),(C['dirty'],(150,220,1.5))]));LB(v,t,C['sdf']+.03,C['dirty']-.04,"SHE DIDN'T",'FORGET',None,T_,376);return v
    if t<LOOP:
        # two closures, one above the other
        a=armscene(t,o=1.,dirt=0.,pink=0.3,dead=False,left=False);d1=C['dress']-.12;u=cl((t-d1)/.24);l=1-u*u
        if t>d1:pad_(a,CXW+120*l,CYW-150*l,.95*(1+.2*l),PADR+14*l,l)
        k=ss(t,C['byn']-.10,LOOP-.02);on=t>=C['then'];b=armscene(t,o=1-.97*ss(t,C['byn']-.15,LOOP-.12),dirt=0.,pink=1.,dead=False,left=False);stitches(b,k)
        if on:
            e=ss(t,C['then'],C['then']+.3);x,y=w2s(lp(-.85,.85,k),.4*math.sin(k*30),0);h=(1-ss(t,C['byn']-.25,C['byn']))*30;needle(b,x+10+110*(1-e)+h*.6,y-10-120*(1-e)-h+2*math.sin(t*6),.92,t=t)
        A,_=view(a,CXW+14,CYW+58,1.42);B,_=view(b,CXW+14,CYW+58,1.42);v=np.zeros((VH,VW,3),np.uint8);S=ss(t,C['dirty'],C['dirty']+.22);hh=206;f=lambda z,on_:z if on_ else (z*.42+np.array([24,14,8])).astype(np.uint8)
        v[:hh]=f(A[62:62+hh],t>=C['once']);yy_=int(lp(VH,hh,S));v[yy_:VH]=f(B[62:62+VH-yy_],on);
        if yy_>hh:z=f(A[62+hh:min(VH,62+yy_)],0);v[hh:hh+len(z)]=z;v[hh+len(z):yy_]=(20,10,6)
        v[max(0,yy_-4):yy_+4]=(20,10,6);v[max(0,yy_-2):yy_+2]=(196,140,84)
        def badge(x,y,n,on_,c):
            cv2.circle(v,(x+2,y+3),22,(8,6,4),-1);cv2.circle(v,(x,y),22,(20,10,6),-1);cv2.circle(v,(x,y),20,c if on_ else (96,84,72),-1);cv2.circle(v,(x,y),20,(255,240,210) if on_ else (140,126,110),2);txt(v,(x+1,y+1),n,VT(48),(255,250,236) if on_ else (180,168,150),'mm')
        badge(40,42,'1',t>=C['once'],(40,140,124));
        if S>.9:badge(40,hh+62,'2',on,(70,104,200))
        LB(v,t,C['dirty']+.05,C['once']-.03,'A DIRTY WOUND','GETS CLOSED TWICE',None,A_,184);LB(v,t,C['once']+.02,C['then']-.03,'ONCE BY','A DRESSING',None,T_,150);LB(v,t,C['then']+.03,C['byn']-.02,'THEN, WHEN IT','HAS EARNED IT',None,B_,384);LB(v,t,C['byn']+.0,LOOP+.02,'BY A NEEDLE','',None,B_,384);return v
    im=armscene(t,o=1.,dirt=1.);u=ss(t,LOOP,DUR);motes(im,t);needle(im,CXW+74+90*(1-u),CYW-96-110*(1-u),.92,t=t);v,p=view(im,*keys(t,[(LOOP,(CXW+36,CYW-34,1.5)),(DUR,(CXW+44,CYW-34,1.30))]));return v
def _tray():
    im=TABLE.copy();x0,x1,y0,y1=28,272,80,440;r=26
    d=np.maximum(np.maximum(x0+r-X_,X_-(x1-r)),0)**2+np.maximum(np.maximum(y0+r-Y_,Y_-(y1-r)),0)**2;k=d<r*r;o=d<(r+3)**2;s=np.roll(np.roll(o,14,0),10,1);im[s]=(im[s]*.5).astype(np.uint8);im[o]=OL
    v=.52+.10*np.sin(Y_*1.9+N2)*.4+.30*np.exp(-(((X_+Y_*.7-250)/46)**2))+.18*np.exp(-(((X_+Y_*.7-370)/18)**2))+.04*N1-.0004*Y_;im[k]=ramp(np.clip(v,0,.99),hx('2a3238 48545c 6a7880 8e9ca4 b2bfc6 d4dde2 f2f7f9'),.85)[k]
    q=d<(r-9)**2;q2=k&~(cv2.erode(k.astype(np.uint8),np.ones((19,19)))>0);a=q2&((X_<150)&(Y_<400)|(Y_<100));im[q2]=np.clip(im[q2]*.72,0,255).astype(np.uint8);im[a]=np.clip(im[a]*1.5+14,0,255).astype(np.uint8);e=(cv2.erode(k.astype(np.uint8),np.ones((19,19)))>0)&~(cv2.erode(k.astype(np.uint8),np.ones((23,23)))>0);im[e]=(52,62,70);return im
TRAY=_tray();cv2.circle(TRAY,(84,140),25,OL,-1);cv2.circle(TRAY,(84,140),23,(206,218,224),-1);cv2.circle(TRAY,(84,140),18,(40,70,84),-1);cv2.circle(TRAY,(84,140),16,(110,186,216),-1);cv2.ellipse(TRAY,(80,135),(9,5),-30,0,360,(214,240,250),-1)
_g=_g2=noise(H,W,3,61);GZ=ramp(np.clip(.66+.10*np.sin(X_*1.5+_g*1.2)*np.sin(Y_*1.5+_g)+.13*np.sin((X_*.5+Y_)/13.+2*N2)+.03*N1,0,.99),hx('6a6452 9c947e c0b8a2 dcd5c0 efeadb fbf9f0'),.7)
FARM_=farm(1.)
if __name__=='__main__':main('sealedsoil',frame,DUR,sys.argv)
