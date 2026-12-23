"""Neat stitches on top, the white sheet has come apart below: thin pink fluid is the only messenger."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/pinkgush']
from kit import *
import kit,re
import sect as S_
from sect import scene,SY,FY0,FY1
from facepe import paint,LP
_b=kit._b
A_='/home/claude/px/vid/pinkgush/a/';X,Y=X_,Y_;pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'));RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];RT_=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
C,DUR=cues('pinkgush',dict(why=('so why',0,-.06),soak=('soaked',0,-.05),five=('its five',0,-.08),belly=('surgery on',0,-.05),morn=('this morning',0,-.08),cough=('coughed',0,-.10),then=('and then',0,-.08),gush=('gush',0,-.06),look=('look at',0,-.08),side=('the side',0,-.0),top=('on top',0,-.06),clos=('it closes',0,-.06),only=('and its the',0,-.06),below=('below it',0,-.08),fas=('called the',0,-.05),layer=('thats the layer',0,-.05),holds=('holds her',0,-.05),down=('and down',0,-.05),edges=('the edges',0,-.05),apart=('apart',0,-.02),rug=('the skin is',0,-.08),over=('lying over',0,-.05),hole=('hole in',0,-.03),thin=('so the',0,-.08),finds=('finds its',0,-.05),fresh=('a fresh',0,-.08),hides=('hides',0,-.05),more=('one more',0,-.05),hard=('hard',0,-.05),burst=('and the wound',0,-.06),keep=('so keep',0,-.08),cover=('cover it',0,-.10),ster=('sterile',0,-.05),moist=('moist',0,-.03),call=('and call',0,-.08),now=('surgeon now',0,.62),deep=('if that',0,-.08),op=('opened',0,-.05),back=('she goes',0,-.08),close=('and they',0,-.08),prop=('properly',0,-.05),neat=('neat stitches',0,-.08),skin=('the skin the',0,-.05),pink=('the pink',0,-.08),tell=('is telling',0,-.05),rest=('the rest',0,-.05)),1.15)
c=C;LOOP=DUR-.50;GRNc=(20,150,138);PNKc=(226,92,128);LBL=LB
CL=pk('cl');WIDE=pk('wide')[0];CGH=pk('cough');KEEP=pk('keep');RUG=pk('rug');RUN=pk('run');TH=pk('th');HD=pk('hands')
def flatv(o,s=.62,r=0.):return np.clip(o['f'].astype(np.int16)+(o['s']*s).astype(np.int16)+(o['r']*r).astype(np.int16),0,255).astype(np.uint8)
# ---------------------------------------------------------------- the ward
def _sky(o):
    q=o['win'];y0,y1=q[:,1].min(),q[:,1].max();u=np.clip((Y-y0)/(y1-y0+1e-6),0,1);im=ramp(np.clip(.10+.80*u**1.2+.05*noise(H,W,18,3),0,.99),hx('4a6aa8 7c8cc4 b49ccc e8a8b4 fcc49a ffe0a8 fff2cc'),.9);cx=q[:,0].mean();s=np.hypot(X-cx-6,Y-(y0+.62*(y1-y0)));im[s<15]=(255,246,206);im[(s>=15)&(s<19)&(RIM<.5)]=(255,232,170)
    r=np.random.default_rng(2);b=y0+(y1-y0)*(.80+.10*np.repeat(r.random(60),5)[:W]);k=Y>b[None,:];im[k]=(96,92,140);im[k&(RIM<.3)]=(120,110,156);return im.astype(np.uint8)
for o_ in [WIDE]+CGH+KEEP:o_['skyim']=_sky(o_)
def tally(n,day=True):
    """a whiteboard: days since the operation, counted in strokes"""
    b=np.full((96,132,3),(236,238,240),np.uint8);b[(np.indices((96,132)).sum(0)%23)==0]=(228,230,234);txt(b,(66,14),'DAYS AFTER',VT(32),(52,70,110),'mm');txt(b,(66,34),'SURGERY',VT(32),(52,70,110),'mm');cv2.line(b,(12,47),(120,47),(190,60,72),1)
    for i in range(5):
        q=cl(n-i)
        if q<=0:continue
        if i<4:x=34+i*17;p0,p1=(x,56),(x-2,86)
        else:p0,p1=(24,82),(100,58)
        e=(int(lp(p0[0],p1[0],q)),int(lp(p0[1],p1[1],q)));cv2.line(b,p0,e,(196,44,62) if i==4 else (40,56,100),4)
    return b
def ward(o,t,n=5.,st=0.,sun=.62,shade=0.):
    im=flatv(o,sun+.03*math.sin(t*1.3),shade);k=o['msky'];im[k]=o['skyim'][k]
    q=o['brd'].astype(np.float32);b=tally(n)[:,::1];h,w=b.shape[:2];q=q[[1,0,3,2]] if q[0,0]>q[1,0] else q;M_=cv2.getPerspectiveTransform(np.array([(0,0),(w,0),(w,h),(0,h)],np.float32),q);a=cv2.warpPerspective(b,M_,(W,H),flags=cv2.INTER_AREA if 0 else 0);k=o['mbrd'];l=(im.astype(float).mean(-1)/255.)[...,None];im[k]=np.clip(a*(.45+.62*l),0,255).astype(np.uint8)[k]
    d=o['mdr'];im[d]=np.maximum(im[d],np.array([206,214,226],np.uint8))
    if st>0:
        A=o['A'];r=np.hypot(A[...,0],A[...,1])+.18*n_a;k=d&(r<st*1.5);im[k]=np.clip(im[k]*np.array([1.,.56,.66]),0,255).astype(np.uint8)
    # dust in the light
    for i in range(16):
        x=(37*i+t*(5+i%4))%200;y=(61*i-t*(3+i%3)+20*math.sin(t*.5+i))%330
        if not o['her'][int(y)%H,int(x)%W]:im[int(y),int(x)]=np.minimum(255,im[int(y),int(x)].astype(int)+60)
    return im
n_a=noise(H,W,5,31);n_b=noise(H,W,11,32);n_c=noise(H,W,2.2,33)
def coughlines(v,x,y,t,k=1.):
    for i in range(5):
        a=math.pi+(-.75+i*.36);p=(t*3.4+i*.13)%1;r0=22+26*p;r1=r0+13*(1-p)+4
        for w,cc in((5,(20,26,40)),(2,(255,250,236))):cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),cc,w)
# ---------------------------------------------------------------- the dressing from above
def neatline(o):
    im=o['im'].copy();x,z=o['x']+.0012*np.sin(o['z']*60),o['z'];k=o['p']['skin']&(np.abs(z)<.082);im[k&(np.abs(x)<.0034)]=(im[k&(np.abs(x)<.0034)]*np.array([.98,.84,.80])).astype(np.uint8);im[k&(np.abs(x)<.0011)]=(150,66,62);im[k&(np.abs(x+.0020)<.0007)]=(255,226,206)
    for i in range(11):
        q=-.072+i*.0144;d=np.abs(z-q);kk=o['p']['skin']
        im[kk&(d<.0034)&(np.abs(x)<.0150)]=(60,22,30);im[kk&(d<.0022)&(np.abs(x)<.0140)]=(38,74,176);im[kk&(np.abs(z-q+.0008)<.0006)&(np.abs(x)<.0132)]=(160,196,255)
        for s in(-1,1):im[kk&(np.hypot(x-s*.0152,z-q)<.0022)]=(116,50,46)
        im[kk&(np.hypot(x-.0085,z-q)<.0040)]=(16,28,84);im[kk&(np.hypot(x-.0085,z-q)<.0029)]=(52,92,200);im[kk&(np.hypot(x-.0075,z-q+.001)<.0010)]=(200,222,255)
    return im
NEAT=neatline(CL['bare'])
PK1=np.array([1.02,.50,.60]);PK2=np.array([.97,.66,.72])
def wet(im,o,s,g=0.,t=0.):
    """s: how far the pink has soaked through the pad (1 = all of it); g: it runs out on to the gown and sheet"""
    x,z=o['x'],o['z'];P=o['p'];dr=P['dress']|P['moist'];r=np.hypot((x-.002)/.052,(z-.006)/.082)+.13*n_a+.10*n_b
    if s>0:                                                 # watery: a pale wash, a little deeper in the middle, a faint tide line
        q=np.clip((s*1.35-r)/.75,0,1);k=dr&(r<s*1.35);w=(.62+.38*q+.05*n_b)[...,None];lv=np.floor(w*7+RIM[...,None])/7.;im[k]=np.clip(im*(1-lv*np.array([.0,.31,.22])),0,255).astype(np.uint8)[k]
        rim=k&(r>s*1.35-.045);im[rim]=np.clip(im[rim]*np.array([.96,.84,.88]),0,255).astype(np.uint8);e=dr&(r>=s*1.35)&(r<s*1.35+.09)&(RIM<.5);im[e]=np.clip(im[e]*np.array([1.,.87,.91]),0,255).astype(np.uint8)
    if g>0:                                                 # it runs out on to the gown and sheet
        m=np.zeros(x.shape,bool)
        for i,(x0,w,l,sp) in enumerate(((-.030,.0085,.150,1.),(.006,.0125,.185,1.25),(.036,.0075,.120,.9),(-.052,.0055,.075,.8))):
            L=l*cl(g*sp);cx=x0+.006*np.sin(z*34+i*2);zz=z-.085;m|=(zz>-.03)&(zz<L)&(np.abs(x-cx)<w*(1-.35*np.clip(zz/(L+1e-6),0,1))+.0010*np.sin(z*90-t*8+i))|(np.hypot(x-(x0+.006*np.sin((.085+L)*34+i*2)),zz-L)<w*.85)
        q=(((np.abs(x)/.066)**7+(np.abs(z)/.100)**7)**(1/7.)+.018*n_b);m|=q<1+.11*cl(g*1.2)
        m&=~dr;m=cv2.GaussianBlur(m.astype(np.uint8)*255,(5,5),0)>127;k=m;l=(im[k]@np.array([.3,.59,.11])/200.)[:,None];im[k]=np.clip(im[k]*.42*np.array([1.,.8,.86])+np.array([246,158,178])*(.30+.42*l),0,255).astype(np.uint8);dd=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);im[k&(dd<1.4)]=(im[k&(dd<1.4)]*.86).astype(np.uint8);h=k&(dd>1.6)&(dd<2.6)&(n_b+.5*np.sin(z*90-t*9)>1.25);im[h]=(255,242,242)
    return im
def closeup(kind='dr',s=0.,g=0.,t=0.,puff=0.):
    o=CL[kind];im=wet((NEAT if kind=='bare' else o['im']).copy(),o,s,g,t);puff+=.010*math.sin(t*2.2)                   # she breathes
    r2=((X-150)/110.)**2+((Y-240)/140.)**2;k=puff*np.exp(-r2);return cv2.remap(im,(X-(X-150)*k).astype(np.float32),(Y-(Y-250)*k+6*puff*np.exp(-r2)).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
_bub=cv2.resize(NEAT[150:330,80:220],None,fx=.86,fy=.86,interpolation=0)
def bubble(v,q,cx=206,cy=92,r=50,ok=0.):
    """what you see if you lift the edge: perfect stitches"""
    if q<=0:return
    r=max(3,int(r*q));yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-cx,yy-cy);h,w=_bub.shape[:2];u=np.clip(((xx-cx)/max(q,.05)+w/2).astype(int),0,w-1);z=np.clip(((yy-cy)/max(q,.05)+h/2).astype(int),0,h-1);v[(np.hypot(xx-cx-4,yy-cy-5)<r+3)]=(v[(np.hypot(xx-cx-4,yy-cy-5)<r+3)]*.5).astype(np.uint8);v[d<r+4]=(18,16,30);k=d<r+3;v[k]=(240,234,216);k=d<r;v[k]=_bub[z,u][k]
    if ok>0:tick(v,cx+20,cy+34,ok)
def tick(v,x,y,q,cc=(46,190,140)):
    cv2.circle(v,(x+9,y+4),16,(18,16,30),-1);cv2.circle(v,(x+9,y+4),14,(244,240,226),-1);P=[(x+1,y+4),(x+7,y+11),(x+18,y-4)]
    for w,k in((7,(12,60,50)),(4,cc)):
        e=cl(q*2);cv2.line(v,P[0],(int(lp(P[0][0],P[1][0],e)),int(lp(P[0][1],P[1][1],e))),k,w)
        if q>.5:e=cl(q*2-1);cv2.line(v,P[1],(int(lp(P[1][0],P[2][0],e)),int(lp(P[1][1],P[2][1],e))),k,w)
def hand(im,i,x,y,sc,rot):
    d=HD[i];a,m=d['im'],d['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h*.28),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h*.28;mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;aa=cv2.warpAffine(a,A,(W,H),flags=0);s=np.roll(np.roll(mm,9,0),6,1);im[s]=(im[s]*.60).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(18,12,40);im[mm]=aa[mm]
# ---------------------------------------------------------------- her face (older woman)
FACE=pk('face');MID=[None,None,CGH[0]]
_src=open('/home/claude/px/vid/softscream/scen.py').read().split("def _fbg():")[1].split("# ---------------------------------------------------------------- the opened heart")[0]
exec("def _fbg():"+_src.replace('0e0c22 1c1838 2c2652 3e366c 544a88 7066a6','0e1c22 1a2e34 2c4648 42605e 5e7e78 86a298').replace('[60:220,120:212]','[150:310,60:150]'))
# ---------------------------------------------------------------- score
def bar(v,t,q,t0=-9,y=24,hot=False):
    y=int(lp(-46,y,ss(t,t0,t0+.18)));x,w,h=12,246,30
    if y<1:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(236,226,200) if q>.4 else (255,96,96);v[y:y+h,x:x+w]=(12,18,34);txt(v,(x+7,y+1),'HOLDING',VT(32),(255,244,226));n=10;cs=((30,140,116),(74,216,172),(190,255,226)) if q>.7 else ((150,90,20),(246,180,60),(255,232,150)) if q>.36 else ((150,30,50),(255,84,88),(255,176,160))
    for k in range(n):
        a=x+100+int(k*14.3);on=q*n>k+.35;v[y+6:y+24,a:a+11]=cs[1] if on else (36,42,62)
        if on:v[y+6:y+9,a:a+11]=cs[2];v[y+21:y+24,a:a+11]=cs[0]
# ---------------------------------------------------------------- phone
def phone(v,t,q,call):
    y0=int(lp(520,84,q));x0=62+(int(2*math.sin(t*70)) if call and (t*1.6)%1<.6 else 0);w,h=146,256;I=Image.fromarray(v);d=ImageDraw.Draw(I);d.fontmode='1'
    d.rounded_rectangle((x0+7,y0+9,x0+w+7,y0+h+9),16,fill=(10,20,24));d.rounded_rectangle((x0-3,y0-3,x0+w+3,y0+h+3),18,fill=(8,10,18));d.rounded_rectangle((x0,y0,x0+w,y0+h),16,fill=(196,202,210));d.rounded_rectangle((x0+3,y0+3,x0+w-3,y0+h-3),14,fill=(28,32,46));d.rounded_rectangle((x0+8,y0+14,x0+w-8,y0+h-14),8,fill=(16,60,66));v[:]=np.array(I)
    if y0>VH-30:return
    a,b,c_,d_=max(0,y0+16),min(v.shape[0],y0+h-16),x0+9,x0+w-9;yy,xx=np.mgrid[a:b,c_:d_];v[a:b,c_:d_]=ramp(np.clip(.22+.55*np.exp(-(((xx-x0-73)/60.)**2+((yy-y0-80)/64.)**2)),0,.99),hx('0c2c34 144650 206670 34888e 5cb0ae'),.9).astype(np.uint8);X0,Y0=x0+w//2,y0+76
    for j in range(3):r=30+((t*34+j*14)%42);cv2.circle(v,(X0,Y0),int(r),tuple(int(z*(1-(r-30)/46)+40) for z in(150,230,210)),1)
    cv2.circle(v,(X0,Y0),30,(10,24,30),-1);cv2.circle(v,(X0,Y0),28,(236,232,220),-1)
    # surgeon in cap and mask
    cv2.ellipse(v,(X0,Y0+27),(20,13),0,180,360,(40,140,130),-1);cv2.ellipse(v,(X0,Y0+1),(12,14),0,0,360,(206,140,104),-1);cv2.ellipse(v,(X0,Y0-5),(14,13),0,180,360,(40,140,130),-1);v[Y0-6:Y0-3,X0-14:X0+15]=(24,96,92);v[Y0+4:Y0+14,X0-11:X0+12]=(168,220,224);v[Y0+4:Y0+5,X0-11:X0+12]=(90,150,160)
    for s in(-1,1):v[Y0-1:Y0+2,X0+s*5-1:X0+s*5+2]=(30,18,22)
    txt(v,(X0,y0+132),'SURGEON',VT(32),(255,250,240),'mm');txt(v,(X0,y0+158),'CALLING'+'.'*(int(t*4)%4),SK,(170,240,220),'mm')
    for x,cc in((X0-32,(60,190,120)),(X0+32,(214,56,66))):cv2.circle(v,(x,y0+206),15,(8,16,24),-1);cv2.circle(v,(x,y0+206),13,cc,-1);cv2.ellipse(v,(x,y0+209),(6,4),0,180,360,(255,255,250),3)
RUGB=[np.clip(a.astype(float)*[1.28,1.24,1.22]+[4,4,8],0,255).astype(np.uint8) for a in RUG]
def redge(v,t):
    if (t*1.3)%1<.6:edge(v,(224,30,50))
def pulse_(t,ts,a=.09):q=t-ts;return 0. if q<0 else math.exp(-q*7)*abs(math.sin(q*13))*1.6 if q<1 else 0.
# ---------------------------------------------------------------- deep gap in three coughs
K1,K2,K3=c['down']+.10,c['edges']+.10,c['apart']-.12
def gapat(t):return .34*ss(t,K1,K1+.12)+.33*ss(t,K2,K2+.12)+.33*ss(t,K3,K3+.14)
def hookv(T,t):
    s=ss(T,.13,.62);p=pulse_(T,.10)*.16+pulse_(T,1.02)*.10;dx,dy=shake(T-.11,7);im=closeup('dr',s*(1.0+.12*ss(T,.6,2.)),ss(T,.7,3.2)*.55,t,p);a=keys(T,[(0,(150,252,1.16)),(.4,(150,248,1.26)),(1.35,(150,246,1.18)),(2.7,(150,262,1.62))]);return view(im,a[0]+dx,a[1]+dy,a[2])
def frame(t):
    t=float(t)
    if t<c['soak']-.02 or t>=LOOP:
        T=t if t<LOOP else 0.;v,q=hookv(T,t if t<LOOP else 0.)
        if t<LOOP:
            bubble(v,ss(t,.10,.30)*(1-ss(t,c['why']-.08,c['why']+.08)),ok=ss(t,.62,.90));LBL(v,t,.05,c['why']-.04,'HER STITCHES','LOOK PERFECT',None,GRNc);LBL(v,t,c['why'],c['soak']-.05,'SO WHY IS IT','SOAKED AND PINK?',None,PNKc)
    elif t<c['five']:                                       # she looks down at it
        a=c['soak'];v,q=view(face(t,.18+.10*math.sin(t*6),1.0,.95,(.06,-.16),.30),*keys(t,[(a,(150,238,1.14)),(c['five'],(150,224,1.36))]));LBL(v,t,a-3,c['five']-.04,'SO WHY IS IT','SOAKED AND PINK?',None,PNKc)
    elif t<c['morn']:                                       # five days
        a=c['five'];n=5*cl((t-a-.05)/.95);v,q=view(ward(WIDE,t,n,0.),*keys(t,[(a,(130,210,1.15)),(a+.35,(116,170,1.62)),(c['belly']-.1,(120,172,1.70)),(c['belly']+.35,(186,300,1.60)),(c['morn'],(196,306,1.75))]));LBL(v,t,a+.03,c['belly']-.03,'5 DAYS','AFTER SURGERY',None,BLU);LBL(v,t,c['belly'],c['morn']-.04,'ON HER BELLY','',None,BLU)
    elif t<c['gush']-.02:                                   # the cough
        a=c['morn'];k=c['cough'];q_=t-k;i=0 if t<k-.10 else 1 if t<k else 2 if q_<.22 else 1 if q_<.34 else 2 if q_<.58 else 3;dx,dy=shake(q_,5) if q_<.34 else shake(q_-.34,5);v,q=view(ward(CGH[i],t,5,.0 if q_<.3 else ss(q_,.3,.9)*.7),*(lambda z:(z[0]+dx,z[1]+dy,z[2]))(keys(t,[(a,(150,250,1.13)),(k,(166,236,1.30)),(c['then'],(172,240,1.36)),(c['gush'],(186,276,1.62))])))
        if 0<=q_<.62:x,y=q(CGH[2]['pt'][0]-14,CGH[2]['pt'][1]);coughlines(v,x,y,t)
        LBL(v,t,a+.03,c['then']-.03,'THIS MORNING','SHE COUGHED',None,GOLD);LBL(v,t,c['then'],c['look']-.04,'THEN CAME','THE GUSH',None,PNKc)
    elif t<c['look']:
        a=c['gush'];g=ss(t,a-.02,a+.50);v,q=view(closeup('dr',.75+.45*g,g,t,pulse_(t,a)*.14),*keys(t,[(a,(150,262,1.34)),(c['look'],(150,300,1.24))]));LBL(v,t,a-3,c['look']-.04,'THEN CAME','THE GUSH',None,PNKc)
    elif t<c['side']+.18:                                   # slice line
        a=c['look'];b=c['side']+.18;v,q=view(closeup('bare',0,0,t),*keys(t,[(a,(150,250,1.14)),(b-.25,(150,244,1.42)),(b,(150,244,2.0))]));e=ss(t,a+.15,a+.75);y=q(0,244)[1]
        for x in range(0,int(VW*e),14):cv2.line(v,(x,y),(min(x+8,VW),y),(10,20,40),5);cv2.line(v,(x,y),(min(x+8,VW),y),(120,240,255),2)
        k=np.zeros((VH,VW),bool);k[y+3:,:int(VW*e)]=True;k&=RT_(VH,VW)<.42*ss(t,a+.6,b);v[k]=(v[k]*.45+np.array([20,60,90])*.5).astype(np.uint8);LBL(v,t,a+.04,b-.03,'LOOK AT IT','FROM THE SIDE',None,BLU,392)
    elif t<c['rug']:                                        # down through the layers
        a=c['side']+.18;g=gapat(t);bu=sum(max(0,math.sin(math.pi*cl((t-k+.06)/.42))) for k in(K1,K2,K3));glow=ss(t,c['below']+.3,c['below']+.7)*(1-ss(t,c['down']-.25,c['down']))
        im=scene(t,g,bu,glow=glow);dk=ss(t,c['only'],c['only']+.35)*(1-ss(t,c['below'],c['below']+.45))
        if dk>0:k=(Y>SY+20)&(RIM<dk*1.05);im[k]=(im[k]*.10+np.array([8,8,18])).astype(np.uint8)
        dx=dy=0
        for k in(K1,K2,K3):x_,y_=shake(t-k,5);dx+=x_;dy+=y_
        z=keys(t,[(a,(150,250,1.12)),(c['top']-.1,(150,248,1.14)),(c['top']+.35,(150,170,1.66)),(c['clos']+.2,(150,146,2.05)),(c['only'],(150,150,1.9)),(c['only']+.5,(150,220,1.18)),(c['below'],(150,224,1.18)),(c['below']+.7,(118,300,1.95)),(c['fas'],(140,302,1.95)),(c['layer'],(150,304,1.70)),(c['down'],(150,300,1.50)),(c['apart'],(150,292,1.62)),(c['rug'],(150,286,1.72))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2])
        LBL(v,t,a+.05,c['top']-.04,'HER BELLY WALL','CUT OPEN VIEW' if 0 else 'SIDE VIEW',None,BLU);LBL(v,t,c['top'],c['clos']-.03,'ON TOP: SKIN','',q(186,168),GOLD);LBL(v,t,c['clos'],c['only']-.03,'IT CLOSES','NEATLY',None,GRNc);LBL(v,t,c['only'],c['below']-.04,'THE ONLY PART','YOU CAN SEE',None,GOLD)
        LBL(v,t,c['below']+.05,c['fas']-.03,'BELOW: A TOUGH','WHITE SHEET',q(118,303),BLU);LBL(v,t,c['fas'],c['layer']-.03,'THE FASCIA','',q(118,303),BLU);LBL(v,t,c['layer'],c['down']-.03,'THIS HOLDS HER','TOGETHER',None,GRNc);LBL(v,t,c['edges'],c['rug']-.04,'THE EDGES HAVE','COME APART')
        if t>c['layer']-.1:bar(v,t,1-.80*g,c['layer']-.02)
    elif t<c['thin']:                                       # rug over the hole
        a=c['rug'];o=c['over'];h=c['hole'];b=h+.22;i=0 if t<o+.05 else 1 if t<h-.10 else 2 if t<h+.06 else 3 if t<h+.13 else 4 if t<h+.20 else 5
        if t>h+.34:i=5 if (t*4)%1<.5 else 4
        dx,dy=shake(t-h-.12,6);im=RUGB[i];z=keys(t,[(a,(150,262,1.72)),(a+.45,(150,254,1.12)),(o,(150,258,1.14)),(c['thin'],(150,276,1.36))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);LBL(v,t,a+.05,o-.03,'THE SKIN IS','JUST A RUG',None,GOLD,384);LBL(v,t,o,c['thin']-.04,'OVER A HOLE','IN THE FLOOR',None,RED,384)
    elif t<c['fresh']:                                      # the fluid climbs
        a=c['thin'];f=c['finds'];im=scene(t,1.,.12*math.sin(t*5),ss(t,a+.05,f+.10),ss(t,f+.10,c['fresh']-.05)*.8);v,q=view(im,*keys(t,[(a,(150,330,1.70)),(f,(150,262,1.60)),(c['fresh'],(150,212,1.44))]));bar(v,t,.20);LBL(v,t,a+.05,f-.03,'THIN PINK FLUID','FROM INSIDE',None,PNKc);LBL(v,t,f,c['fresh']-.04,'FINDS ITS','WAY OUT',None,PNKc)
    elif t<c['more']:                                       # the tempting answer
        a=c['fresh'];h=c['hides'];im=closeup('dr',1.05*ss(t,a+.45,c['more']-.05)**1.3,0,t);u=ss(t,a,a+.22)*(1-ss(t,a+.55,a+.85))
        if u>0:hand(im,0,lp(-60,72,u),lp(420,280,u),.62,-34);hand(im,1,lp(360,232,u),lp(420,286,u),.62,34)
        v,q=view(im,*keys(t,[(a,(150,250,1.14)),(c['more'],(150,250,1.32))]));r=card(v,t-a-.10,'JUST CHANGE','THE DRESSING',52);cross(v,t-h+.05,*r);LBL(v,t,h,c['more']-.03,'IT ONLY','HIDES IT')
    elif t<c['hard']:
        a=c['more'];i=1 if t<a+.20 else 2;v,q=view(ward(CGH[i],t,5,1.),*keys(t,[(a,(166,240,1.36)),(c['hard'],(176,232,1.7))]));x,y=q(CGH[2]['pt'][0]-14,CGH[2]['pt'][1])
        if i==2:coughlines(v,x,y,t)
        bar(v,t,.20);LBL(v,t,a+.02,c['burst']-.03,'ONE MORE','HARD COUGH')
    elif t<c['keep']:                                       # everything pushes on the last line
        a=c['hard'];k=a+.28;p=ss(t,k-.05,k+.12);p=p*(.86+.14*math.sin(t*8));dx,dy=shake(t-k,8);im=scene(t,1.+.10*p,1.5*p,.80,.35,strain=p*1.3);z=keys(t,[(a,(150,270,1.40)),(k+.2,(150,226,1.52)),(c['burst']+.2,(150,190,1.72)),(c['keep'],(150,176,1.95))]);v,q=view(im,z[0]+dx,z[1]+dy,z[2]);bar(v,t,.20-.13*p);redge(v,t);LBL(v,t,a-3,c['burst']-.03,'ONE MORE','HARD COUGH');LBL(v,t,c['burst'],c['keep']-.04,'THE WOUND COULD','BURST OPEN')
    elif t<c['cover']:
        a=c['keep'];v,q=view(ward(KEEP[0 if t<a+.35 else 1],t,5,1.),*keys(t,[(a,(150,230,1.12)),(c['cover'],(170,236,1.26))]));LBL(v,t,a+.03,c['cover']-.04,'KEEP HER','IN BED',None,GRNc)
    elif t<c['call']:                                       # sterile, moist
        a=c['cover'];s=c['ster'];u=ss(t,a,a+.38);r=ss(t,a+.62,a+1.0);im=closeup('dr' if t<a+.30 else 'moist',1.05 if t<a+.30 else 0,0,t)
        if t<a+.30:k=(RIM<ss(t,a,a+.25));M_=closeup('moist',0,0,t);im[k]=M_[k]
        for i in range(12):                                 # saline drops
            p=(t*1.5+i*.083*7)%1;x0,z0=84+((i*47)%132),150+((i*71)%190)
            if t>s-.05:
                if p<.45:y=lp(z0-150,z0,p/.45);cv2.line(im,(x0,int(y)-7),(x0,int(y)),(120,190,230),3);cv2.line(im,(x0,int(y)-5),(x0,int(y)),(226,248,255),1)
                else:cv2.ellipse(im,(x0,z0),(int(3+16*(p-.45)),int(2+8*(p-.45))),0,0,360,(150,206,232),1)
        if r<1:hand(im,0,lp(-60,62,u)-120*r,lp(430,262,u)+150*r,.66,-38);hand(im,1,lp(370,242,u)+120*r,lp(430,268,u)+150*r,.66,38)
        if t>s:k=CL['moist']['p']['moist']&(RIM<.30*ss(t,s,s+.5));im[k]=np.clip(im[k]*np.array([.86,.97,1.04]),0,255).astype(np.uint8)
        v,q=view(im,*keys(t,[(a,(150,260,1.13)),(c['call'],(150,246,1.36))]));LBL(v,t,a+.03,s-.03,'COVER IT','',None,GRNc);LBL(v,t,s,c['call']-.04,'STERILE','AND MOIST',None,GRNc)
    elif t<c['now']-.35:
        a=c['call'];v,q=view(FBG.copy(),*keys(t,[(a,(150,250,1.12)),(c['now'],(150,240,1.22))]));phone(v,t,ss(t,a-.08,a+.18),t>a+.2);LBL(v,t,a+.03,c['deep']-.04,'CALL THE','SURGEON NOW')
    elif t<c['deep']:
        a=c['now']-.35;v,q=view(RUN[int(t*11.5)%8],*keys(t,[(a,(150,270,1.12)),(c['deep'],(150,296,1.24))]))
        for i in range(7):y=60+i*52;x=int((i*97-t*900)%340)-40;cv2.line(v,(x,y),(x+44,y),(150,176,204),1)
        LBL(v,t,a-3,c['deep']-.04,'CALL THE','SURGEON NOW')
    elif t<c['back']:
        a=c['deep'];im=scene(t,1.,.10*math.sin(t*5),.45);v,q=view(im,*keys(t,[(a,(150,250,1.16)),(c['back'],(150,302,2.0))]));bar(v,t,.20);LBL(v,t,a+.03,c['back']-.04,'IF THAT DEEP','LAYER OPENED',None,RED)
    elif t<c['close']:                                      # theatre, lamps come up once, smoothly
        a=c['back'];l=ss(t,a+.10,a+.55);o=TH['wide'];im=(o['off']*(1-l)+o['on']*l).astype(np.uint8);b=TH['sur'][int(t*3)%2];q_=b['m']&(b['z']>o['z']);im[q_]=(b['off']*(1-l)+b['on']*l).astype(np.uint8)[q_];v,q=view(im,*keys(t,[(a,(150,240,1.12)),(c['close'],(170,226,1.34))]));LBL(v,t,a+.03,c['close']-.04,'BACK TO','THEATRE',None,BLU)
    elif t<c['neat']:                                       # edge to edge
        a=c['close'];g=1-ss(t,a+.02,a+.30);w=ss(t,a+.26,c['prop']+.22);im=scene(t,g,0,0,0,sew=w if g<.05 else 0.,glow=ss(t,c['prop']+.15,c['prop']+.3));v,q=view(im,*keys(t,[(a,(150,300,1.9)),(c['prop'],(150,300,1.62)),(c['neat'],(150,262,1.22))]));bar(v,t,.20+.80*w);LBL(v,t,a+.03,c['neat']-.04,'THEY CLOSE IT','PROPERLY',None,GRNc)
    elif t<c['pink']:
        a=c['neat'];v,q=view(closeup('bare',0,0,t),*keys(t,[(a,(150,250,1.16)),(c['pink'],(150,244,1.66))]));LBL(v,t,a+.03,c['skin']-.03,'NEAT STITCHES','TELL YOU ABOUT',None,GOLD);LBL(v,t,c['skin'],c['pink']-.04,'THE SKIN','',None,GOLD)
    else:
        a=c['pink'];m=c['tell']
        if t<m:v,q=view(closeup('dr',ss(t,a-.05,a+.30)*1.05,0,t),*keys(t,[(a,(150,250,1.18)),(m,(150,250,1.8))]))
        else:v,q=view(scene(t,1.,.12*math.sin(t*5),1.,.8),*keys(t,[(m,(150,170,1.9)),(c['rest'],(150,280,1.72)),(LOOP,(150,304,1.60))]));bar(v,t,.20)
        LBL(v,t,a+.03,c['rest']-.03,'THE PINK FLUID','TELLS YOU ABOUT',None,PNKc);LBL(v,t,c['rest'],LOOP-.05,'THE REST','',None,PNKc)
    return cuts(v,t,c,['soak','five','morn',c['gush']-.02,'look',c['side']+.18,'rug','thin','fresh','more','hard','keep','cover','call',c['now']-.35,'deep','back','close','neat','pink','tell',LOOP])
if __name__=='__main__':main('pinkgush',frame,DUR,sys.argv)
