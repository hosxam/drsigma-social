"""Two women, the same chin hair. Ten years against three months: the speed is the score."""
import sys;sys.path.insert(0,'/home/claude/px/vid/fasthair')
from kit import *
import kit
from sets_ import *
from facep import paint
C,DUR=cues('fasthair',dict(same=('the same',0,0),one=('one took',0,-.05),ten=('ten years',0,0),oth=('the other',0,-.06),three=('three months',0,-.05),why=('why does',0,-.07),down=('go down',0,-.08),into=('the skin',0,.02),root=('the root',0,-.08),list_=('listens to',0,-.04),andro=('called androgens',0,.24),women=('women make',0,-.08),little=('just a',0,-.05),turn=('turn them',0,-.05),pale=('and pale',0,-.05),grows=('grows thick',0,-.05),first=('in the',0,-.08),crept=('it crept',0,-.05),per=('her periods',0,-.08),pcos=('thats usually',0,-.08),name=('polycystic ovary',0,-.05),common=('common and',0,-.06),sec=('in the',1,-.08),some=('something slammed',0,-.06),slam=('slammed the',0,.10),tum=('and that',0,-.08),ov=('in the',2,-.05),adr=('or in',0,-.06),above=('above the',0,-.04),makes=('it makes',0,-.08),ign=('and it',0,-.05),stop=('stop signal',0,0),voice=('her voice',0,-.08),scalp=('the hair',0,-.08),so=('so she',0,-.06),label=('same label',0,-.05),pill=('a pill',0,0),meas=('measure her',0,-.08),scan=('then scan',0,-.08),sov=('ovaries and',0,0),sad=('the adrenals',0,.10),much=('how much',0,-.08),fast=('how fast',0,-.08),ask=('ask her',0,-.08),when=('when did',0,-.08)),1.05)
LOOP=round(DUR-.30,3)
SM=pk('small');CH=pk('chin');FA=pk('faceA')[0];FB=pk('faceB');MI=pk('mirror');BO=pk('body');AD=pk('adr');TU=pk('tums');TB=pk('tube')
LA=hx('3a120e 642822 8c4038 b05c50 ca7c6c de9e8c eec0b0 f8dcd0 fff0ea');LB_=hx('2e0a14 561426 7c2438 a03a4a bc5660 d27478 e8999a f6c0be ffe6e2')
IA_=hx('1a0c06 3a200c 5e3a16 865a26 ae803c d4aa60');IB_=hx('100606 22100a 381c10 542e18 744626 96643c')
SMO=dict(A=dict(LPx=LA,IRx=IA_,bw=1.15,bh=.02),B=dict(LPx=LB_,IRx=IB_,bw=.92,bh=.05))
ROOT=[(-.021,.679),(-.013,.682),(-.004,.679),(.006,.681),(-.017,.670),(-.008,.673),(.001,.670),(.009,.672),(-.011,.663),(-.003,.662),(.005,.664)]
def roots(d):
    P=d['P'];o=[]
    for x,y in ROOT:
        q=np.where(d['face'],(P[...,0]-x)**2+(P[...,1]-y)**2,9);i=int(q.argmin());o.append((i%q.shape[1],i//q.shape[1]) if q.min()<4e-6 else None)
    return o
for d in(SM['A'],SM['B'],CH['A'],CH['B'],CH['Abig'],CH['Bbig'],FA,*FB):d['r']=roots(d);d['s']=d['view']['s']
def hairs(im,d,g,ox=0,oy=0,t=0.,L=.0062):
    """the same chin hairs on whichever picture; g 0..1 how grown"""
    s=d['s']*L;n=len(ROOT)
    for i,q in enumerate(d['r']):
        k=cl(g*1.7-.7*((i*7)%n)/n)
        if q is None or k<=0:continue
        l=s*k*(.8+.4*((i*5)%7)/6);x,y=q[0]+ox,q[1]+oy;sd=1 if ROOT[i][0]>-.006 else -1;P=[np.array(bez([(x,y),(x+sd*l*.12,y+l*.5),(x+sd*l*(.30+.12*(i%3)),y+l)],9)).round().astype(np.int32)];w=max(1,int(round(d['s']*(.0009 if 1800<d['s']<3000 else .00055))))
        if d['s']>1800:cv2.polylines(im,[P[0]+np.array([w,w])],False,(112,58,38),w)
        cv2.polylines(im,P,False,(22,10,14),w)
        if w>2:cv2.polylines(im,[P[0][:6]-np.array([1,0])],False,(96,66,64),max(1,w//3))
FC={}
def face(who,d,key,o=1.,worry=0.,gaze=(0,0),smile=0.,pale=0.):
    """painted face sprite, cached by its pose"""
    k=(key,round(o*6),round(worry*5),round(gaze[0]*8),round(gaze[1]*8),round(smile*5))
    if k not in FC:
        if len(FC)>60:FC.pop(next(iter(FC)))
        a=paint(d['im'],d['P'],d['face'],k[1]/6,k[2]/5,(k[3]/8,k[4]/8),1.,0.,k[5]/5,0.,0.,pale,**SMO[who])
        if d.get('op'):mouth(a,d)
        FC[k]=a
    return FC[k]
from facep import LP
def mouth(a,d):
    q=d['op'];P=d['P'];x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262;g=(d['im']@np.array([.3,.59,.11]))/255.
    bot=my-.0004-.0150*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;k=sk&(np.abs(u)<1)&(y<my+.0002)&(y>bot-.0085*np.clip(1-np.abs(u)**2.4,0,1)**.7);a[k]=ramp(np.clip(g*.9+.10,0,.99),LB_,.7)[k];z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y<bot+.004*q)&(np.abs(u)<.6)]=(150,52,60);tq=.0036 if q>.3 else -1;a[z&(y>my-tq)&(np.abs(u)<.72)]=(238,230,218);a[sk&(np.abs(u)<1)&(np.abs(y-bot)<.0007)]=(58,10,20)
for i,d in enumerate(FB):d['op']=i/4
def paste(im,a,m,ox,oy,line=(12,6,18)):
    h,w=m.shape;h_,w_=im.shape[:2];x0,y0,x1,y1=max(0,ox),max(0,oy),min(w_,ox+w),min(h_,oy+h)
    if x1<=x0 or y1<=y0:return
    q=im[y0:y1,x0:x1];S_=np.s_[y0-oy:y1-oy,x0-ox:x1-ox];mm=m[S_]
    if line is not None:q[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=line
    q[mm]=a[S_][mm]
blink=lambda t,o,ph=0.:.10 if ((t+ph)%2.3)>2.18 else o
# ---------------------------------------------------------------- the two women, side by side
GLR=39
def glass_chin(who,g):
    d=CH[who];a=d['im'].copy();c=paint(a,d['P'],d['face'],1.,0,(0,0),1.,**SMO[who]) if ('g',who) not in FC else FC[('g',who)];FC[('g',who)]=c;a=c.copy();hairs(a,d,g,L=.0066);return a
def pane(who,t,up,g,dim=0.,eye=1.,worry=0.,gaze=(0,0),dl=None,z=1.,pg=None):
    """one woman, 135 x 480. up: mirror raised 0..1; g: hair; dl: dial value instead of the mirror"""
    im=(WA if who=='A' else WB)[:,60:230].copy();d=SM[who];br=int(round(1.2*math.sin(t*2.1+(who=='B'))))
    paste(im,face(who,d,'s'+who,eye,worry,gaze),d['m'],0,34+br)
    if up<1.3 and up>-.05:
        M_=MI[who];cx,cy=M_['c'];y=lp(560,287,up)+br;x=85+(3 if who=='A' else -3);ox,oy=int(x-cx),int(y-cy);a=M_['im'].copy();yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];k=(xx-cx)**2+(yy-cy)**2<GLR**2;gc=glass_chin(who,g);gy=np.clip((yy-cy+72).astype(int),0,129);gx=np.clip((xx-cx+65).astype(int),0,129);a[k]=gc[gy,gx][k];sh=k&(np.abs((xx-cx)+(yy-cy)*1.0+34+8*math.sin(t*1.3))<5)&(B8[yy%8,xx%8]>0);a[sh]=np.clip(a[sh].astype(int)+70,0,255);rr=np.hypot(xx-cx,yy-cy);a[k&(rr>GLR-2)]=(40,20,12)
        s=im[max(0,oy+6):oy+6+260,:];paste(im,a,M_['m'],ox,oy)
    w,h=135/z,480/z;cx,cy=85.5,240+(250-240)*(z-1)*6;A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);v=cv2.warpAffine(im,A,(135,480),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
    if dl is not None:dial(v,67,int(lp(620,287,dl[1])),dl[0],t,84)
    if dim>0:v=(v*(1-.55*dim)).astype(np.uint8)
    return v
def split(a,b):
    v=np.concatenate([a,b],1);v[:,133:137]=(12,8,18);v[:,134:136]=(246,241,226);return v
LPA,LPB=Loose(3),Loose(5)
def hook(t,still=False):
    c=C;up=0 if still else ss(t,.03,.21)+.10*math.sin(max(0,t-.19)*19)*math.exp(-max(0,t-.19)*8)*(t>.19)
    if t<c['one']:ga=gb=1.;da=db=0
    elif t<c['oth']:ga=cl((t-c['one']-.1)/(c['oth']-c['one']-.25));gb=1.;da,db=0,ss(t,c['one'],c['one']+.12)
    else:u=t-c['three'];ga=1.;gb=cl((u+.05)/.42);da,db=ss(t,c['oth'],c['oth']+.12),1-ss(t,c['oth'],c['oth']+.12)
    gz=(.10*math.sin(t*2.2),-.12);z=1+.03*ss(t,0,c['why']);v=split(pane('A',t,up,ga,da,blink(t,.82,.4),.1,gz,z=z),pane('B',t,up,gb,db,blink(t,.9),.55 if t>c['oth'] else .3,(-gz[0],-.12),z=z))
    if not still and t>=c['one']:
        q=(t-c['one'])/(c['oth']-c['one']-.18)*10;i=int(min(9,q));f=cl((q-i)/.5) if q<10 else 1;page(v,31,28,str(i+1),'YEARS' if i else 'YEAR',f,al=ss(t,c['one']-.02,c['one']+.10),col=(38,132,96))
        for j in range(10):LPA.draw(v,j,t-c['one']-j*(c['oth']-c['one']-.18)/10,60,70,-1 if j%2 else -.55)
    if not still and t>=c['oth']:
        q=(t-c['three'])/.42*3;i=int(cl(q,0,2));f=cl((q-i)/.5) if 0<q<3 else 1;page(v,159,28,str(i+1),'MONTHS' if i else 'MONTH',f,al=ss(t,c['oth']-.02,c['oth']+.10),w=88)
        for j in range(3):LPB.draw(v,j,t-c['three']-j*.14,212,70,1 if j%2 else .55)
    return v
# ---------------------------------------------------------------- big faces
def big(who,t,g,o=1.,worry=0.,gaze=(0,0),mo=0,smile=0.,dy=0,wall=None):
    d=FA if who=='A' else FB[int(round(cl(mo)*4))];im=(WA if who=='A' else WB).copy() if wall is None else wall;b=dy+int(round(1.4*math.sin(t*2.)));a=face(who,d,'b'+who+str(int(round(mo*4))),o,worry,gaze,smile);paste(im,a,d['m'],0,b);hairs(im,d,g,0,b+(int(round(mo*12)) if who=='B' else 0),L=.0060);return im
def talk(t):return max(0,math.sin(t*13))**.8*(.55+.45*math.sin(t*5.1+1))
# ---------------------------------------------------------------- the root
def bulb(k):k=round(k*(NF-1))/(NF-1);rb=lp(27,47,k);x,y=axis(k)[-1];return x,y+rb*.35,rb
_rb=np.random.default_rng(12);BD=[(_rb.uniform(0,1),_rb.uniform(-1,1),_rb.uniform(.8,1.2)) for _ in range(46)]
RC_=[-2.62,-2.18,-1.80,-1.34,-.96,-.52]
def rootscene(t,k,n,out=False,grow=1.):
    """n beads arrive through the small vessel and dock on the root"""
    im=FOL[int(round(cl(k)*(NF-1)))].copy();x,y,rb=bulb(cl(k))
    if out:hairs_out(im,k,t,grow)
    if n<=0:return im
    pr=[(x+rb*.53*math.cos(a),y+rb*.36+rb*.90*math.sin(a),a) for a in RC_]
    for i,(px,py,a) in enumerate(pr):                      # receptors: little open cups on the papilla
        L=max(5,rb*.17);c,s=math.cos(a),math.sin(a)
        for w,cc in((5,(4,30,40)),(3,(60,214,214))):
            for e in(-.9,.9):cv2.line(im,(int(px),int(py)),(int(px+c*L-s*L*.62*np.sign(e)),int(py+s*L+c*L*.62*np.sign(e))),cc,w)
    lit=0
    for j in range(int(n)):
        u0,sd,sp=BD[j];q=(t*.55*sp+u0)%1;px,py,a=pr[j%6];L=max(5,rb*.17)
        P=np.array(bez([(x-rb*.22,y+rb*1.75),(x-rb*.24,y+rb*.8),(x+(px-x)*.3,y+rb*.2),(px+math.cos(a)*L*1.0,py+math.sin(a)*L*1.0)],20));w=ss(q,0,.62);f=w*19;i=int(min(18,f));p=P[i]*(1-f+i)+P[i+1]*(f-i);p=p+np.array([sd*5*(1-w),0])
        if q>.62:
            z=(q-.62)/.38
            if z<.6:cv2.circle(im,(int(p[0]),int(p[1])),int(6+16*z),(255,240,170),1)
        bead(im,p[0],p[1],3.6 if n<12 else 4.2)
    return im
# ---------------------------------------------------------------- year planner
MO='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split();DR=[0,2,3,7,9]
def drop(im,x,y,s,c=(206,34,52)):
    P=np.array([(x,y-s*1.5),(x+s*.62,y-s*.35),(x+s,y+s*.35),(x+s*.62,y+s),(x,y+s*1.2),(x-s*.62,y+s),(x-s,y+s*.35),(x-s*.62,y-s*.35)]).round().astype(np.int32);cv2.fillPoly(im,[P],(60,6,20));cv2.polylines(im,[P],True,(60,6,20),3);cv2.fillPoly(im,[P],c);cv2.ellipse(im,(int(x-s*.36),int(y+s*.2)),(max(1,int(s*.18)),max(1,int(s*.38))),20,0,360,(255,170,170),-1)
def planner(t,t0):
    im=WA.copy();x0,y0,w,h=36,72,228,262;im[y0+6:y0+h+6,x0+6:x0+w+6]=(im[y0+6:y0+h+6,x0+6:x0+w+6]*.5).astype(np.uint8);im[y0-3:y0+h+3,x0-3:x0+w+3]=(30,14,16);im[y0:y0+h,x0:x0+w]=np.where(RIM[y0:y0+h,x0:x0+w,None]>.5,np.array([246,240,224]),np.array([238,230,210]));im[y0:y0+22,x0:x0+w]=(38,132,96);im[y0:y0+4,x0:x0+w]=(110,196,152)
    for xx in range(x0+16,x0+w,28):cv2.circle(im,(xx,y0+2),4,(30,20,28),-1);cv2.rectangle(im,(xx-2,y0-9),(xx+2,y0+2),(186,196,210),-1)
    for i in range(12):
        a,b=x0+6+(i%4)*55,y0+28+(i//4)*77;im[b:b+72,a:a+51]=(222,214,194);im[b+1:b+71,a+1:a+50]=(252,248,236);txt(im,(a+5,b+4),MO[i],SK,(120,100,104))
        for yy in range(4):
            for xx in range(6):im[b+20+yy*12:b+23+yy*12,a+6+xx*7:a+9+xx*7]=(214,204,190)
        if i in DR:
            q=(t-t0-.12-DR.index(i)*.17)/.16
            if q>0:s=14*min(1,q)*(1+.35*max(0,1-abs(q-1)*1.4) if q<2 else 1);drop(im,a+26,b+42,s)
        elif t>t0+.95 and int(t*6)%2==0:cv2.rectangle(im,(a,b),(a+50,b+71),(230,150,60),2)
    return im
# ---------------------------------------------------------------- tumour scenes
STP=hx('5a0610 9a1420 d42c36 f0605c ffb0a4')
def stopsign(v,x,y,r,a=0.):
    P=np.array([(x+r*math.cos(a+math.pi/8+i*math.pi/4),y+r*math.sin(a+math.pi/8+i*math.pi/4)) for i in range(8)]).round().astype(np.int32);cv2.fillPoly(v,[P+np.array([2,3])],(8,4,12));cv2.fillPoly(v,[P],(206,34,46));cv2.polylines(v,[P],True,(30,4,12),3);cv2.polylines(v,[P],True,(255,236,226),1)
    if r>=17:txt(v,(int(x)+1,int(y)),'STOP',SK,(255,246,238),'mm')
def flowbead(im,P,n,t,sp=.6,r=4.,seed=0):
    P=np.asarray(P,float);m=len(P)-1
    for j in range(n):
        u=((t*sp+j/n)%1)*m;i=int(min(m-1,u));p=P[i]*(1-u+i)+P[i+1]*(u-i);bead(im,p[0]+3.5*math.sin(j*2.4+t*3),p[1]+3.5*math.cos(j*1.7+t*2),r)
_ab=None
def adrbg():
    global _ab
    if _ab is None:
        im=ramp(np.clip(.22+.09*noise(H,W,24,71)+.34*np.exp(-((X-110)**2+(Y-150)**2)/26000),0,.99),hx('08101e 0e1c30 163048 204a62 34708a'),.9).astype(np.uint8);b=AD['base'];paste(im,b['im'],b['m'],0,20);_ab=im
    return _ab.copy()
def adrscene(t,g,n):
    im=adrbg();G=AD['tum'][int(round(cl(g)*6))]
    if g>0:paste(im,G['im'],G['m'],0,20)
    if n>0:
        V=AD['vein']+[0,20];flowbead(im,np.concatenate([[np.array(AD['ct'])+[0,20]],V,AD['vein2']+[0,20]]),n,t,.55,4.)
    return im
BRN=asset('brain_side')
_sb=None
def stopscene(t,t0):
    """brain above, tumour below: stop signals come down and bounce off"""
    global _sb
    if _sb is None:
        im=ramp(np.clip(.20+.09*noise(H,W,24,75)+.34*np.exp(-((X-150)**2+(Y-330)**2)/14000)+.20*np.exp(-((X-150)**2+(Y-90)**2)/9000),0,.99),hx('0c0818 1a0e2c 2e1642 4a2258 6e3470'),.9).astype(np.uint8);put(im,BRN['im'],BRN['m'],186,92,.60)
        V=[np.array([(-8,376),(60,364),(150,376),(240,364),(308,376)]).astype(np.int32)]
        for w,c in((40,(12,8,34)),(34,(50,66,150)),(22,(84,108,196))):cv2.polylines(im,V,False,c,w)
        cv2.polylines(im,[V[0]-np.array([0,9])],False,(170,192,240),2);_sb=im
    im=_sb.copy();s=1+.03*math.sin(t*9);a,m=TU[int(t*5)%8];flowbead(im,[(150,300),(170,350),(230,364),(320,376)],11,t,.8,4.6);flowbead(im,[(150,300),(128,350),(70,364),(-20,376)],11,t+.3,.8,4.6);put(im,a,m,150,286,.62*s)
    if t>t0:
        for j in range(9):
            q=t-t0-.02-j*.21
            if q<0:continue
            x0=150+(-34,20,2,36,-16)[j%5]
            if q<.34:stopsign(im,lp(180,x0,q/.34),lp(150,212,(q/.34)**1.5),18)
            elif q<1.1:
                z=q-.34;sd=1 if j%2 else -1;stopsign(im,x0+sd*250*z,212-190*z+420*z*z,18,sd*z*9)
                if z<.13:
                    for i in range(7):aa=-2.8+i*.42;cv2.line(im,(int(x0+12*math.cos(aa)),int(228+12*math.sin(aa))),(int(x0+(16+130*z)*math.cos(aa)),int(228+(16+130*z)*math.sin(aa))),(255,240,170),2)
    return im
# ---------------------------------------------------------------- body map
def _bmap():
    im=ramp(np.clip(.22+.09*noise(H,W,24,81)+.30*np.exp(-((X-150)**2+(Y-240)**2)/40000),0,.99),hx('050c1c 0a1830 122a4a 1c4066'),.9).astype(np.uint8);s=BO['skin'];l=(s['im']@np.array([.3,.59,.11]))/255.;m=s['m'];im[m]=ramp(np.clip(l*.95-.18,0,.99),hx('0a1a34 10264a 183662 22487c 2e5e96 4078ac'),.9)[m]
    b=BO['bone'];l=(b['im']@np.array([.3,.59,.11]))/255.;q=b['m'];im[cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0]=(6,14,30);im[q]=ramp(np.clip(l*.95,0,.99),hx('1c3c5e 2e5880 467aa2 689ec0 94c2d8 c6e4ee'),.9)[q]
    for g in(BO['org'],BO['gl']):paste(im,g['im'],g['m'],0,0,(6,8,20))
    return im
BMAP=cache('bmap',_bmap)
def scanscene(t):
    c=C;im=BMAP.copy();a=c['scan'];y=keys(t,[(a,(500,)),(a+.10,(500,)),(c['sov']+.12,(392,)),(c['sov']+.38,(388,)),(c['sad']+.05,(112,)),(c['much'],(108,))])[0];pt=BO['pt'];hit=t>c['sad']+.12
    if hit:g=BO['tum'];paste(im,g['im'],g['m'],0,0)
    k=np.abs(Y-y)<30;z=k&(RIM<.62*(1-np.abs(Y-y)/30));im[z]=np.clip(im[z].astype(int)+[20,70,80],0,255).astype(np.uint8);im[int(y)-1:int(y)+2]=(190,255,250);im[int(y)-3]=(60,190,200)
    for n,t0 in(('oL',c['sov']+.02),('oR',c['sov']+.02),('aL',c['sad']-.02),('aR',c['sad']-.02)):
        if t>t0:
            x,yy=pt[n];r=int(lp(44,21,ss(t,t0,t0+.18)));h=n=='aL' and hit;cl_=(255,90,80) if h else (120,255,220)
            for s0 in range(4):aa=s0*90+t*70;cv2.ellipse(im,(int(x),int(yy)),(r,r),0,aa,aa+56,(6,10,20),4);cv2.ellipse(im,(int(x),int(yy)),(r,r),0,aa,aa+56,cl_,2)
    if hit:
        q=(t*1.6)%1;x,yy=pt['tum'];cv2.circle(im,(int(x),int(yy)),int(8+30*q),(255,190,120),1)
        z=(np.hypot(X-x,Y-yy)<26)&(RIM<.35+.2*math.sin(t*12))&(np.hypot(X-x,Y-yy)>11);im[z]=np.clip(im[z].astype(int)+[110,60,20],0,255).astype(np.uint8)
    return im
# ---------------------------------------------------------------- blood tube, big calendar, voice
TBG=ramp(np.clip(.26+.09*noise(H,W,24,91)+.36*np.exp(-((X-130)**2+(Y-220)**2)/24000),0,.99),hx('1c0a1e 34123a 521e56 74306e 9a4c86'),.9).astype(np.uint8)
def tubescene(t,f):
    im=TBG.copy();a=TB['im'].copy();m=TB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];nm=TB['pid'];top=float(TB['top'][1])+26;bot=float(TB['bot'][1]);lv=lp(bot,top,f)+2.5*np.sin(xx/9.+t*7)*(1-ss(f,.9,1.)*.6);g=(a@np.array([.3,.59,.11]))/255.;k=m&(nm==0)&(yy>lv);BLD=hx('2a0208 54060e 82101a b01e26 d2403c ee7c68 ffc4b0');a[k]=ramp(np.clip(1.0-1.05*np.abs((xx-w/2+7)/38.)**1.6*.75-.12,0,.99),BLD,.7)[k];e=k&(yy<lv+3);a[e]=(255,140,120);z=k&(xx>w*.27)&(xx<w*.32);a[z]=(255,214,204)
    ox,oy=85,44;r=np.random.default_rng(5)
    s=np.roll(np.roll(m,8,0),9,1);S_=np.s_[oy:oy+h,ox:ox+w];q=im[S_];q[s]=(q[s]*.5).astype(np.uint8);paste(im,a,m,ox,oy)
    for j in range(26):
        x=ox+w/2+r.uniform(-28,28)+3*math.sin(t*2+j);y=oy+bot-14-((r.uniform(0,1)+t*.10*r.uniform(.6,1.3))%1)*(bot-top-6)
        if y>oy+lp(bot,top,f)+8:bead(im,x,y,3.8)
    if f<1:
        x=ox+w//2-2;cv2.line(im,(x,0),(x,int(oy+lp(bot,top,f))),(90,6,16),7);cv2.line(im,(x,0),(x,int(oy+lp(bot,top,f))),(196,34,42),4)
        im[oy+8:oy+66,ox+18:ox+w-18]=im[oy+8:oy+66,ox+18:ox+w-18];kk=m&(nm==1);q=im[S_];q[kk]=a[kk]
    return im
def bigcal(v,num,flip,t,u,mark=0.):
    x,y,w,h=43,70,184,214;y=int(lp(-260,y,u));I=Image.fromarray(v);d=ImageDraw.Draw(I);d.fontmode='1'
    if y<-240:return
    d.rectangle((x+7,y+7,x+w+7,y+h+7),fill=(4,18,26))
    for j in(3,2,1):d.rectangle((x+j*2,y+j*2,x+w+j*2,y+h+j*2),fill=(206,198,180),outline=(50,44,54))
    d.rectangle((x-2,y-2,x+w+2,y+h+2),fill=(16,14,24));d.rectangle((x,y,x+w,y+h),fill=(246,240,224));d.rectangle((x,y,x+w,y+38),fill=(206,44,58));d.rectangle((x,y,x+w,y+5),fill=(244,112,108))
    for k in range(20,w,36):d.rectangle((x+k-3,y-11,x+k+3,y+9),fill=(186,196,210),outline=(20,20,32))
    f=VT(48);s='MONTH';g=VT(32);d.text((x+w//2-int(d.textlength(s,font=g)/2),y+6),s,font=g,fill=(255,240,230));v[:]=np.array(I)
    q=np.zeros((40,34,3),np.uint8);q[:]=(246,240,224);txt(q,(17,-4),num,f,(24,20,34),'ma');q=cv2.resize(q,None,fx=4,fy=4,interpolation=0)[4:]
    if y+46+q.shape[0]<VH and y>0:a,b=y+48,x+w//2-68;v[a:a+q.shape[0],b:b+q.shape[1]]=np.where(q.sum(-1,keepdims=True)<500,q,v[a:a+q.shape[0],b:b+q.shape[1]])
    if flip<1:hh=max(5,int(60*abs(math.cos(flip*3.1))));yl=y+38+int((h-44)*(1-flip));v[yl:min(y+h,yl+hh),x:x+w]=(216,208,190);v[yl:yl+2,x:x+w]=(60,54,66)
    if mark>0:cv2.ellipse(v,(x+w//2,y+122),(64,66),-8,-100,-100+int(385*mark),(120,10,24),8);cv2.ellipse(v,(x+w//2,y+122),(64,66),-8,-100,-100+int(385*mark),(236,48,62),5)
def voicepanel(v,t,q,x=30,y=302,w=210,h=54):
    v[y+4:y+h+4,x+4:x+w+4]=(6,6,10);v[y-2:y+h+2,x-2:x+w+2]=(150,164,172);v[y:y+h,x:x+w]=(8,18,26);v[y:y+h:11,x:x+w]=(14,40,48);v[y:y+h,x:x+w:11]=(14,40,48);txt(v,(x+6,y+4),'VOICE',SK,(150,210,214));xs=np.arange(w-8);f=lp(.62,.13,q);e=.45+.55*np.abs(np.sin(xs*.045-t*7));am=lp(11,23,q);yy=y+32+am*.8*e*np.sin(xs*f-t*lp(38,15,q));col=tuple(int(a) for a in np.array([90,240,220])*(1-q)+np.array([255,120,100])*q);p=[np.stack([x+4+xs,yy],1).round().astype(np.int32)];cv2.polylines(v,p,False,tuple(a//3 for a in col),4);cv2.polylines(v,p,False,col,2)
def dimd(v,k):return (v*(1-k)).astype(np.uint8)
CTL=[0.]
# ---------------------------------------------------------------- the film
def frame(t):
    c=C;t=float(t)
    if t>=LOOP:v=hook(0.,True)
    elif t<c['why']:                                       # two women, one mirror each
        v=hook(t)
        if t>c['three']+.1 and int(t*7)%2==0:v[:,VW-5:]=(224,30,50);v[:,137:141]=(224,30,50);v[:5,137:]=(224,30,50);v[-5:,137:]=(224,30,50)
        if t<c['one']:LB(v,t,.04,c['one']-.05,'TWO WOMEN','SAME CHIN HAIR')
        elif t<c['oth']:LB(v,t,c['one'],c['oth']-.04,'ONE TOOK','TEN YEARS',None,GRN)
        else:LB(v,t,c['oth'],c['why']-.05,'THE OTHER TOOK','THREE MONTHS')
    elif t<c['down']:                                      # why her?
        a=c['why'];v,q=view(big('B',t,1,blink(t,1.,.9),.9,(.10*math.sin(t*2.4),0)),*keys(t,[(a,(150,200,1.12)),(a+.6,(150,205,1.17)),(c['down']-.35,(150,216,1.24)),(c['down'],(148,322,3.2))]));page(v,12,26,'3','MONTHS',w=88);LB(v,t,a+.02,c['down']-.06,'WHY DOES SHE','WORRY THE DOCTOR?')
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['into']:                                      # onto the chin
        a=c['down'];d=CH['Bbig'];im=face('B',d,'macro').copy();hairs(im,d,1.,L=.0072);r=d['r'][6] or (150,220);v,q=view(im,*keys(t,[(a,(150,200,1.15)),(c['into'],(r[0]+8,r[1]+10,4.4))]));LB(v,t,a+.03,c['into']+.2,'GO DOWN','INTO THE SKIN',None,CY)
    elif t<c['first']:                                     # the hair root
        a=c['into'];k=1.;p=0;n=0;x1,y1,_=bulb(1)
        if t<c['women']:n=int(lp(0,16,ss(t,c['list_'],c['andro'])));cam=keys(t,[(a,(125,300,2.4)),(a+.12,(125,330,1.9)),(c['list_']-.15,(x1,y1-40,1.5)),(c['women']-.05,(x1-4,y1-4,2.0))]);im=rootscene(t,1,n)
        elif t<c['pale']:
            k=1-ss(t,c['women']+.05,c['little']+.25);p=lp(.55,.12,ss(t,c['women'],c['little']+.2));p=lp(p,1,ss(t,c['turn']+.12,c['turn']+.42));n=int(lp(16,3,1-k)+34*ss(t,c['turn']+.2,c['pale']));x0,y0,_=bulb(0);cam=keys(t,[(c['women'],(x1-4,y1-10,1.8)),(c['little']+.25,(x0+6,y0-6,2.1)),(c['pale']-.08,(x0+4,y0-14,1.75)),(c['pale']+.2,(135,460,1.3))]);im=rootscene(t,k,n)
        else:
            k=ss(t,c['grows']-.10,c['first']-.30);p=1;cam=keys(t,[(c['pale']-.01,(140,500,1.4)),(c['pale']+.32,(140,262,1.35)),(c['grows'],(140,262,1.35)),(c['first'],(135,210,1.14))]);im=rootscene(t,k,0,True,1.)
        v,q=viewT(im,*cam);LB(v,t,a-.3,c['root']-.04,'GO DOWN','INTO THE SKIN',None,CY) if 0 else None
        LB(v,t,c['root'],c['list_']-.03,'THE HAIR ROOT','',q(x1,y1-30) if t>c['root']+.4 else None,(120,60,150));LB(v,t,c['list_'],c['women']-.05,'LISTENS TO','ANDROGENS',None,GOLD);LB(v,t,c['women'],c['turn']-.04,'WOMEN MAKE THEM','JUST A LITTLE',None,GOLD);LB(v,t,c['turn'],c['pale']-.03,'TURN THEM UP','',None,RED);LB(v,t,c['pale'],c['grows']-.03,'PALE FLUFF','',q(110,250),GOLD);LB(v,t,c['grows'],c['first']-.05,'GROWS THICK','AND DARK',None,RED)
        if t>c['women']-.02:dial(v,218,int(lp(-60,70,ss(t,c['women']-.02,c['women']+.16))),p,t)
    elif t<c['per']:                                       # the slow one
        a=c['first'];b=c['crept'];u=cl((t-b)/(c['per']-b-.25));v,q=view(big('A',t,u,blink(t,.85,.3),.12,(.08*math.sin(t*1.6),0),smile=.12,dy=2),*keys(t,[(a,(150,200,1.12)),(c['per'],(150,212,1.20))]));z=u*10;i=int(min(9,z));page(v,14,28,str(i+1),'YEARS' if i else 'YEAR',cl((z-i)/.4) if z<10 else 1,col=(38,132,96));dial(v,220,70,.12+.45*u,t)
        for j in range(10):LPA.draw(v,j,t-b-j*(c['per']-b-.25)/10,40,80,-1 if j%2 else -.55)
        LB(v,t,a+.02,b-.03,'THE FIRST WOMAN','',None,GRN);LB(v,t,b,c['per']-.05,'IT CREPT UP','YEAR AFTER YEAR',None,GRN)
    elif t<c['pcos']:
        a=c['per'];v,q=view(planner(t,a),*keys(t,[(a,(150,232,1.12)),(c['pcos'],(150,222,1.17))]));LB(v,t,a+.03,c['pcos']-.05,'HER PERIODS','ARE IRREGULAR',None,GRN)
    elif t<c['sec']:                                       # many small follicles
        a=c['pcos'];n=c['name'];im=OV['n'].copy() if t<n-.35 else OV['p'].copy();pu=.5+.5*math.sin(t*5)
        if n-.35<=t<n+.55:
            im=OV['n'].copy()
            for i,(x,y,r) in enumerate(FPC):
                g=cl((t-n+.35-i*.055)/.14)
                if g>0 and i not in(1,4,8,11):fol(im,x,y,max(6,r*g*(1+.2*math.sin(min(1,g)*math.pi))))
        elif t>=n+.55:g=RIM<.35+.6*pu;im[g]=OV['g'][g]
        flowbead(im,[(150,225),(190,250),(236,300),(310,330)],5,t,.22);v,q=view(im,*keys(t,[(a,(150,200,1.9)),(a+.4,(150,212,1.30)),(c['sec'],(150,216,1.14))]));dial(v,218,70,.57+.02*math.sin(t*2),t);LB(v,t,a+.02,c['common']-.04,'POLYCYSTIC OVARY','SYNDROME',None,GRN);LB(v,t,c['common'],c['sec']-.05,'COMMON','AND SLOW',None,GRN)
    elif t<c['some']:                                      # the fast one
        a=c['sec'];v,q=view(big('B',t,0,blink(t,.95,.2),.3,(0,0),dy=2),*keys(t,[(a,(150,200,1.12)),(c['some'],(150,206,1.19))]));page(v,12,28,'1','MONTH',w=88);dial(v,220,70,.12,t);LB(v,t,a+.02,c['some']-.04,'THE SECOND WOMAN','')
    elif t<c['tum']:                                       # slam
        a=c['some'];s=c['slam'];u=t-s;p=.12+.03*math.sin(t*30)*ss(t,a,s) if u<0 else lp(.12,1.,ss(t,s,s+.07));dx,dy=shake(u-.05,13);im=TBG.copy()
        im=ramp(np.clip(.20+.09*noise_bg+.5*np.exp(-((X-150)**2+(Y-215)**2)/(9000+9000*ss(t,s,s+.2))),0,.99),hx('10040c 2c0a18 5a1424 962432 d04a3c' if u>0 else '0a0c1c 14182e 202848 2e3c66 445a8c'),.9).astype(np.uint8)
        if u>0:
            for j in range(44):
                aa=j*2.4;sp=120+90*((j*7)%5);r_=74+sp*u*(1-.25*u);bead(im,150+r_*math.cos(aa),215+r_*math.sin(aa)*1.1,5+j%3)
        dial(im,150,215,p,t,200,False);v,q=view(im,*[x+d for x,d in zip(keys(t,[(a,(150,232,1.12)),(s,(150,226,1.32)),(s+.09,(150,238,1.12)),(c['tum'],(150,234,1.2))]),(dx,dy,0))])
        txt(v,(q(150,215)[0]+1,q(150,266)[1]),'HORMONE',VT(32),(255,226,170) if u<0 else (255,150,130),'mm')
        if 0<=u<.08:v[:]=np.clip(v.astype(int)+90,0,255)
        if u>0 and int(t*8)%2==0:edge(v,(255,70,60))
        LB(v,t,a+.02,c['tum']-.05,'SOMETHING','SLAMMED THE DIAL')
    elif t<c['adr']:                                       # ovary
        a=c['tum'];g=ss(t,a+.10,c['ov']);im=OV['T'][int(round(g*7))][0].copy();flowbead(im,[TPO,(212,250),(256,300),(320,330)],int(16*g),t,.75,4.4);dx,dy=0,0;v,q=view(im,*keys(t,[(a,(160,214,1.7)),(c['adr'],(156,222,1.16))]));dial(v,218,70,1,t);LB(v,t,a+.02,c['ov']-.03,'IT CAN BE','A TUMOUR');LB(v,t,c['ov'],c['adr']-.03,'IN THE OVARY','',q(TPO[0]-14,TPO[1]+22))
    elif t<c['makes']:                                     # adrenal
        a=c['adr'];g=ss(t,a+.18,a+.75);v,q=view(adrscene(t,g,int(12*g)),*keys(t,[(a,(110,120,2.2)),(a+.35,(130,170,1.45)),(c['above'],(140,190,1.3)),(c['makes'],(150,240,1.13))]));dial(v,50,70,1,t);LB(v,t,a+.02,c['above']-.03,'OR THE','ADRENAL GLAND',q(AD['ct'][0]+33,AD['ct'][1]+74),GOLD);LB(v,t,c['above'],c['makes']-.04,'ABOVE','THE KIDNEY',q(160,230),(190,70,70))
    elif t<c['voice']:                                     # deaf to the stop signal
        a=c['makes'];n=c['ign'];v,q=view(stopscene(t,n-.05),*keys(t,[(a,(150,300,1.75)),(n-.15,(150,296,1.5)),(n+.22,(150,226,1.12)),(c['voice'],(150,236,1.17))]));dial(v,50,70,1,t);LB(v,t,a+.02,n-.03,'IT MAKES','HORMONE',None,GOLD);LB(v,t,n,c['voice']-.05,'IT IGNORES','THE STOP SIGNAL')
    elif t<c['scalp']:                                     # voice
        a=c['voice'];v,q=view(big('B',t,1,blink(t,1.05,1.1),.6,(.06*math.sin(t*2),0),talk(t),dy=-16),*keys(t,[(a,(150,200,1.12)),(c['scalp'],(150,206,1.18))]));dial(v,226,58,1,t,72);voicepanel(v,t,ss(t,a+.15,a+.9));LB(v,t,a+.02,c['scalp']-.05,'HER VOICE','GETS DEEPER')
    elif t<c['so']:                                        # skin close-up only
        a=c['scalp'];v,q=view(scalp(t,lp(.10,1,ss(t,a+.05,c['so']-.25))),*keys(t,[(a,(150,240,1.5)),(c['so'],(150,250,1.13))]));dial(v,220,70,1,t);LB(v,t,a+.02,c['so']-.05,'HER HEAD HAIR','IS THINNING')
    elif t<c['meas']:                                      # wrong label
        a=c['so'];v,q=view(big('B',t,1,blink(t,1.05,.6),.75,(0,.0)),*keys(t,[(a,(150,200,1.12)),(c['meas'],(150,206,1.19))]));dial(v,226,64,1,t,72);z=card(v,t-a-.12,"IT'S PCOS",'TAKE THE PILL',318);cross(v,t-c['pill']+.12,*z)
        if t>c['pill'] and int(t*6)%2:edge(v,(224,30,50))
    elif t<c['scan']:                                      # blood
        a=c['meas'];v,q=view(tubescene(t,ss(t,a+.05,a+.8)),*keys(t,[(a,(150,200,1.35)),(c['scan'],(150,236,1.14))]));dial(v,226,64,1,t,72);LB(v,t,a+.02,c['scan']-.05,'MEASURE','HER HORMONES',None,CY)
    elif t<c['much']:                                      # scan
        a=c['scan'];v,q=view(scanscene(t),*keys(t,[(a,(150,270,1.12)),(c['sov'],(150,330,1.25)),(c['sov']+.35,(150,320,1.25)),(c['sad']+.1,(158,210,1.3)),(c['much'],(176,180,1.55))]));LB(v,t,a+.02,c['much']-.05,'SCAN THE OVARIES','AND THE ADRENALS',None,CY)
    elif t<c['fast']:                                      # same amount
        a=c['much'];u=ss(t,a-.02,a+.16);v=split(pane('A',t,u,1,0,blink(t,1.,.5),.1,(.12,-.08)),pane('B',t,u,1,0,blink(t,1.05),.45,(-.12,-.08)));q=ss(t,a+.25,a+.4)
        if q>0:
            r=int(24*q);cv2.circle(v,(135,287),r+3,(16,12,22),-1);cv2.circle(v,(135,287),r,(246,241,226),-1)
            if q>.8:
                for yy in(278,291):cv2.rectangle(v,(123,yy),(147,yy+5),(24,18,32),-1)
        LB(v,t,a+.02,c['fast']-.05,'HOW MUCH HAIR',"WON'T TELL YOU",None,GOLD)
    elif t<c['ask']:                                       # different speed
        a=c['fast'];u=t-a;up=1-ss(t,a,a+.12);dv=ss(t,a+.05,a+.20);pa=.12+.42*cl((u-.15)/.95);pb=.12 if u<.42 else lp(.12,1,ss(u,.42,.50));v=split(pane('A',t,up if up>0 else 9,1,0,1,.1,(0,0),(pa,dv)),pane('B',t,up if up>0 else 9,1,0,1.1,.6,(0,0),(pb,dv)));i=int(cl((u-.12)/.9)*9);page(v,31,28,str(i+1),'YEARS' if i else 'YEAR',col=(38,132,96));i=int(cl((u-.12)/.34)*2);page(v,159,28,str(i+1),'MONTHS' if i else 'MONTH',w=88)
        if u>.45 and int(t*8)%2==0:v[:,VW-5:]=(224,30,50);v[:,137:141]=(224,30,50);v[:5,137:]=(224,30,50);v[-5:,137:]=(224,30,50)
        LB(v,t,a+.02,c['ask']-.05,'HOW FAST IT CAME','WILL TELL YOU')
    elif t<c['when']:
        a=c['ask'];v,q=view(big('B',t,1,blink(t,1.05,.9),.35,(0,-.04)),*keys(t,[(a,(150,200,1.12)),(c['when'],(150,206,1.20))]));LB(v,t,a+.02,c['when']-.05,'ASK HER','ONE QUESTION',None,CY)
    else:                                                  # the calendar runs back to its first page
        a=c['when'];v,q=view(WB,150,250,1.12+.05*ss(t,a,LOOP));u=t-a;z=cl((u-.18)/.62)*2;i=int(min(1.999,z));n=3-i if z<2 else 1;bigcal(v,str(n),(z-i) if 0<z<2 else 1,t,ss(t,a-.05,a+.12),ss(t,a+.85,a+1.10));LB(v,t,a+.02,LOOP-.10,'WHEN DID','IT START?',None,RED)
        if u<.85:
            for j in range(3):LPB.draw(v,j+4,.6-(u-.15-j*.2),135,190,1 if j%2 else -1)
    return cuts(v,t,C,['why','into','first','per','pcos','sec','some','tum','adr','makes','voice','scalp','so','meas','scan','much','ask','when',LOOP])
noise_bg=noise(H,W,24,75)
if __name__=='__main__':main('fasthair',frame,DUR,sys.argv)
