import sys;sys.path.insert(0,'/home/claude/px/vid/theplane')
from kit import *
import functools
ME='/home/claude/px/vid/theplane/'
C,DUR=cues('theplane',dict(points=('points',0,-.02),turns=('turns to',0,-.02),other=('the other',0,-.08),watches=('watches',0,0),why=('why does',0,-.08),look=('look at',0,-.08),want=('he didnt',0,-.05),plane2=('plane',1,.05),wanted=('he wanted',0,-.06),see=('see it',0,0),eyes=('his eyes',0,-.08),toplane=('to the plane',0,0),toher=('to her',0,0),back=('back again',0,-.05),tri=('a triangle',0,-.10),learn=('and a',0,-.08),inside=('inside that',0,-.10),hep=('he points',0,-.05),says=('she says',0,0),pl3=('plane',3,0),hel=('he laughs',0,-.05),shel=('she laughs',0,-.05),lesson=('lesson after',0,-.05),second=('the second',0,-.08),two=('two',0,0),maybe=('maybe he',0,-.07),but=('but he',0,-.07),share=('share it',0,0),also=('he also',0,-.07),cars=('cars',0,0),change=('a change',0,-.05),upsets=('upsets',0,0),shy=('hes just',0,-.07),buts=('but a',0,-.03),still=('usually',0,-.30),shows=('shows things',0,0),notp=('not pointing',0,-.08),isnt=('isnt a',0,.02),reason=('its a',0,-.06),look2=('look',1,0),hear=('check his',0,-.08),ask=('then ask',0,-.08),aut=('autism',0,0),dont=('and dont',0,-.08),result=('result',0,0),support=('support',0,-.08),speech=('speech and',0,0),now=('now',0,0),so=('so next',0,-.08),goes=('goes over',1,0),pt=('point at',0,-.03),then=('then see',0,-.05),looks=('looks at',0,-.05)),tail=1.15)
LOOP=DUR-.42
CUTS=['other','why','look','eyes','tri','inside','second','maybe','but','also','shy','still','notp','hear','ask','dont','support','so',LOOP]
def L_(n):
    f=ME+'a/%s.pkl'%n
    return pickle.load(open(f if os.path.exists(f) else f.replace('.pkl','_t.pkl'),'rb'))
K={}
for n in('boysA','boysB','shy','faces','sits','sitm','med'):K.update(L_(n))
PLC,MU,BUS,RO,CR_,PN,CAR=[L_(n) for n in('place','mums','busts','rooms','crew','plane','cars')]
BR=asset('brain_side')
CW,CH=360,560
GOLD=(255,206,84);CY=(110,226,255);WHT=(246,241,226);PNK=(255,150,176)
BC=np.tile(B8+.5,(CH//8+1,CW//8+1))[:CH,:CW];BV=np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW];SY,SX=np.mgrid[0:VH,0:VW].astype(float)
def mir(q,w):return dict(im=q['im'][:,::-1],m=q['m'][:,::-1],o=(w-q['o'][0]-q['m'].shape[1],q['o'][1]))
# ---------------------------------------------------------------- pasting
def stick(im,q,dx=0,dy=0,br=None):
    """br = breathing 0/1: everything above the waist rides one pixel up"""
    x,y=int(q['o'][0]+dx),int(q['o'][1]+dy);h,w=q['m'].shape;HH,WW=im.shape[:2]
    def go(r0,r1,sh):
        a,b,c,d=max(0,y+r0+sh),min(HH,y+r1+sh),max(0,x),min(WW,x+w)
        if a<b and c<d:u=(slice(a-y-sh,b-y-sh),slice(c-x,d-x));m=q['m'][u];im[a:b,c:d][m]=q['im'][u][m]
    if br:k=int(h*br);go(k-1,h,0);go(0,k,-1)
    else:go(0,h,0)
def at(q,cx,cy,sc=1.,al=None,v=None,rot=0.):put(v,q['im'],q['m'],cx,cy,sc,rot,al)
def cam(im,cx,cy,z,shk=(0,0)):
    h,w=im.shape[:2];ww,hh=VW/z,VH/z;cx=cl(cx+shk[0],ww/2,w-ww/2);cy=cl(cy+shk[1],hh/2,h-hh/2);A=np.float32([[1/z,0,cx-ww/2],[0,1/z,cy-hh/2]]);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2))
def glow(v,x,y,R,col,al=.7):
    R=int(R);y0,y1,x0,x1=max(0,int(y)-R),min(v.shape[0],int(y)+R),max(0,int(x)-R),min(v.shape[1],int(x)+R)
    if y0>=y1 or x0>=x1:return
    Y,X=np.mgrid[y0:y1,x0:x1];d=np.hypot(X-x,Y-y)/R;b=np.tile(B8+.5,((y1-y0)//8+2,(x1-x0)//8+2))[y0%8:y0%8+y1-y0,x0%8:x0%8+x1-x0];l=np.floor(np.clip(1-d,0,1)**1.5*al*6+b)/6;q=v[y0:y1,x0:x1];q[:]=np.clip(q*(1-.35*l[...,None])+l[...,None]*np.array(col)*.75,0,255).astype(np.uint8)
def gline(v,a,b,k,t,col=GOLD,w=1.,faint=0.,beads=True,rev=False):
    """line of shared attention: soft halo, bright core, beads running along it"""
    if k<=0:return
    a,b=np.array(a,float),np.array(b,float);e=a+(b-a)*cl(k);h,W_=v.shape[:2];L=np.hypot(*(b-a))
    P=lambda q:(int(round(q[0])),int(round(q[1])))
    m=np.zeros((h,W_),np.uint8);cv2.line(m,P(a),P(e),1,int(11*w));bb=np.tile(B8+.5,(h//8+1,W_//8+1))[:h,:W_]
    pu=.5+.12*math.sin(t*5);g=(m>0)&(bb<pu*(1-faint));v[g]=np.clip(v[g]*.45+np.array(col)*.55,0,255)
    m[:]=0;cv2.line(m,P(a),P(e),1,max(1,int(5*w)));g=(m>0)&(bb<1.05-faint);v[g]=np.array(col)*.55
    m[:]=0;cv2.line(m,P(a),P(e),1,max(1,int(3*w)));g=(m>0)&(bb<1.05-faint);v[g]=col
    if faint<.3:cv2.line(v,P(a),P(e),(255,250,226),1)
    if beads and faint<.6:
        n=max(1,int(L/42))
        for i in range(n):
            u=((i/n+t*.55*(-1 if rev else 1))%1)
            if u<k:x,y=a+(b-a)*u;cv2.circle(v,P((x,y)),4,(90,54,10),-1);cv2.circle(v,P((x,y)),3,(255,246,206),-1)
    if k<1:glow(v,e[0],e[1],16,col);cv2.circle(v,P(e),4,(255,252,236),-1)
def ghost(v,a,b,t,col=(236,240,250)):
    a,b=np.array(a,float),np.array(b,float);n=int(np.hypot(*(b-a))/9)
    for i in range(n):
        x,y=a+(b-a)*(i+.5)/n;x,y=int(x),int(y);cv2.circle(v,(x,y),2,(40,60,90),-1);cv2.circle(v,(x,y),1,col,-1)
# ---------------------------------------------------------------- open-air scene
_sk=hx('4ea2e6 62b2ee 7cc2f2 9ad2f4 bce2f2 dceeee f4f2e0');_y=np.linspace(0,1,CH)[:,None]*np.ones((1,CW*3));_b3=np.tile(B8+.5,(CH//8+1,CW*3//8+1))[:CH,:CW*3]
_n=noise(CH,CW*3,46,5)+.55*noise(CH,CW*3,18,6)+.28*noise(CH,CW*3,7,7);_n=(_n-_n.min())/np.ptp(_n);_n+=.10*np.cos((np.mgrid[0:CH,0:CW*3][0]-120)/70.)
SKY=_sk[np.clip((_y*1.75*7+(_b3-.5)).astype(int),0,6)];_c=np.clip((_n-.655)/.20,0,1);_lt=np.clip(.62+(_n-np.roll(_n,(7,7),(0,1)))*3.2,0,.999);_cp=hx('a8c6e2 c4daec dcebf4 f0f6f8 ffffff ffffff');_k=_c>_b3*.55+.04
SKY[_k]=_cp[np.clip((_lt*6+(_b3-.5)).astype(int),0,5)][_k];SKY=SKY.astype(np.uint8)
def sky(t,o=0):s=int(60+o+t*5)%(CW*2);return SKY[:,s:s+CW].copy()
SH=np.zeros((130,300),np.uint8)
for p in([(6,66),(40,56),(250,58),(290,40),(296,44),(268,66),(250,74),(40,76)],[(110,60),(188,4),(206,4),(160,62)],[(110,72),(168,126),(190,126),(160,70)],[(246,58),(276,26),(286,26),(268,60)],[(246,70),(270,94),(280,94),(266,70)]):cv2.fillPoly(SH,[np.array(p,np.int32)],1)
def pshadow(im,x,y,al=.40):
    """the plane's shadow slides over ground and people"""
    s=cv2.resize(SH,(330,118),interpolation=0);h,w=s.shape;x,y=int(x),int(y);a,b,c,d=max(0,y),min(CH,y+h),max(0,x),min(CW,x+w)
    if a<b and c<d:
        k=(s[a-y:b-y,c-x:d-x]>0);q=im[a:b,c:d];q[k]=(q[k]*(1-al)+np.array([16,30,80])*al*.5).astype(np.uint8)
def foot(im,x,y,rx,ry):
    Y,X=np.mgrid[max(0,y-ry):y+ry,max(0,x-rx):min(im.shape[1],x+rx)];k=((X-x)/rx)**2+((Y-y)/ry)**2<1-.5*BC[Y,X];im[Y[k],X[k]]=(im[Y[k],X[k]]*.58).astype(np.uint8)
BAX,BAY=66,256;BBX,BBY=98,256          # sprite canvas -> scene canvas
PA0=(118,118);PB0=(262,118)
HAND_A=(BAX+48,BAY+22);HEAD_A=(BAX+101,BAY+38);MUM_A=(287,203);HEAD_B=(BBX+99,BBY+38);MUM_B=(73,203)
blink=lambda t,p,o=0.:(t+o)%p<.12
def scene(which,t,boy,mum,pl=None,sh=None,psz='m',side=None,extra=None):
    A=which=='A';im=sky(t,0 if A else 330)
    if pl is not None:
        q=PN[psz];q=q if A else mir(q,300);at(q,pl[0],pl[1]+1.2*math.sin(t*2.2),v=im)
    g=PLC[which];im[g['m']]=g['im'][g['m']]
    if boy:x,y=(BAX,BAY) if A else (BBX,BBY);foot(im,x+97,y+186,44,9)
    foot(im,238 if A else 122,440,44,8)
    if mum:stick(im,MU[mum],0,0,.42 if math.sin(t*2.1)>.2 else None)
    if boy:stick(im,K[boy],BAX if A else BBX,BAY if A else BBY,.5 if math.sin(t*2.7+1)>.1 else None)
    if extra:extra(im)
    if sh is not None:pshadow(im,*sh)
    r=np.random.default_rng(8)          # drifting seeds in the light
    for i in range(16):
        x=(r.uniform(0,CW)+t*r.uniform(6,16)*(-1 if A else 1)+4*math.sin(t+i))%CW;y=(r.uniform(150,CH)-t*r.uniform(2,6))%CH;im[int(y),int(x)]=(255,250,220)
    return im
# ---------------------------------------------------------------- small parts
_tw=functools.lru_cache(300)(lambda s,z=32:int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(z))))
def bubble(v,x,y,s,q,side=-1,col=(255,255,255)):
    """speech bubble; side -1 tail to the left"""
    if q<=0:return
    k=ss(q,0,.14)*(1+.12*math.sin(min(q,.4)*16)*math.exp(-q*9));w=(_tw(s) if s else 34)+20;h=36;w2,h2=int(w*k/2),int(h*k/2)
    if w2<5:return
    tx=x+side*w2*.55;T_=np.array([(tx-7*side,y+h2-3),(tx+5*side,y+h2-3),(tx+side*12,y+h2+13)],np.int32)
    for e,c in((3,(22,20,40)),(0,col)):
        cv2.rectangle(v,(int(x-w2+7-e),int(y-h2-e)),(int(x+w2-7+e),int(y+h2+e)),c,-1);cv2.rectangle(v,(int(x-w2-e),int(y-h2+7-e)),(int(x+w2+e),int(y+h2-7+e)),c,-1)
        for a in(-1,1):
            for b in(-1,1):cv2.circle(v,(int(x+a*(w2-7)),int(y+b*(h2-7))),7+e,c,-1)
        cv2.fillPoly(v,[T_],c)
        if e:cv2.polylines(v,[T_],True,c,5)
    if k>.8:
        if s:txt(v,(int(x),int(y)+1),s,VT(32),(28,30,60),'mm')
        else:
            for i in range(3):cv2.circle(v,(int(x-10+i*10),int(y+2*math.sin(q*7-i))),3,(70,80,120),-1)
def heart_(v,x,y,r,col=(240,70,96)):
    x,y,r=int(x),int(y),max(2,int(r))
    for e,c in((2,(60,10,30)),(0,col)):
        cv2.circle(v,(x-r//2,y),r//2+1+e,c,-1);cv2.circle(v,(x+r//2,y),r//2+1+e,c,-1);cv2.fillPoly(v,[np.array([(x-r-e,y+1),(x+r+e,y+1),(x,y+r+e+2)],np.int32)],c)
    v[max(0,y-r//4):y,max(0,x-r//2-1):x-r//2+1]=(255,206,214)
def smile_(v,x,y,r):
    x,y,r=int(x),int(y),int(r);cv2.circle(v,(x,y),r+2,(90,50,6),-1);cv2.circle(v,(x,y),r,(255,212,70),-1);cv2.ellipse(v,(x,y+1),(max(1,int(r*.55)),max(1,int(r*.5))),0,20,160,(96,44,10),1);e=max(1,int(r*.4))
    for s in(-1,1):v[y-e:y-e+2,x+s*e-(s<0):x+s*e+1]=(96,44,10)
def hud(v,t,n,q=1.,pop=9.):
    """SHARED MOMENTS: pips fill one by one, no digits"""
    y=int(lp(-46,26,ss(q,0,.2)));
    if y<0:return
    x,w,h=14,VW-28,52;v[y+3:y+h+3,x+3:x+w+3]=(8,8,22);v[y-1:y+h+1,x-1:x+w+1]=(14,12,34);v[y:y+h,x:x+w]=(34,28,74);v[y:y+2,x:x+w]=GOLD
    txt(v,(x+w//2,y+16),'SHARED MOMENTS',VT(32),(255,232,170),'mm')
    for i in range(12):
        X=x+16+i*19;Y=y+40;on=i<n;cv2.circle(v,(X,Y),6,(12,10,30),-1);cv2.circle(v,(X,Y),5,GOLD if on else (62,54,110),-1)
        if on:cv2.circle(v,(X-1,Y-1),2,(255,250,220),-1)
        if on and i==n-1 and pop<.2:cv2.circle(v,(X,Y),int(8+30*pop),(255,240,190),1)
def med(v,x,y,r,q,col,dx=0,dy=0,sc=1.,bgc=((40,96,150),(120,196,236)),ph=0.):
    """round window with a person or the plane"""
    x,y=int(round(x)),int(round(y));R=r+10;s=np.zeros((2*R,2*R,3),np.uint8);Y,X=np.mgrid[-R:R,-R:R];b=np.tile(B8+.5,(2*R//8+1,2*R//8+1))[:2*R,:2*R];l=np.clip((Y+R)/(2*R)+(b-.5)*.3,0,1);l=np.floor(l*5)/5;s[:]=(np.array(bgc[0])*(1-l[...,None])+np.array(bgc[1])*l[...,None])
    put(s,q['im'],q['m'],R+dx,R+dy,sc);d=np.hypot(X,Y);y0,y1,x0,x1=max(0,y-R),min(VH,y+R),max(0,x-R),min(VW,x+R)
    if y0>=y1 or x0>=x1:return
    u=(slice(y0-y+R,y1-y+R),slice(x0-x+R,x1-x+R));w=v[y0:y1,x0:x1];D=d[u];k=D<r;w[k]=s[u][k];w[(D>=r-1)&(D<r+6)]=(26,18,50);k=(D>=r)&(D<r+4);w[k]=col;k&=(X[u]+Y[u]<-r*.7);w[k]=(255,250,230)
MO=(8,44)
CENT=lambda q:(q['o'][0]+q['m'].shape[1]/2,q['o'][1]+q['m'].shape[0]/2)
# ---------------------------------------------------------------- scenes
def pathA(t):return (PA0[0]+92*math.exp(-t*1.7)-1.2*t+8*ss(t,1,3),PA0[1]+10*math.exp(-t*1.5))
def hook(t):
    T_,U=C['turns'],C['points'];s=(lp(300,-420,cl((t+.12)/1.05)),390-18*t)
    b='A0' if t<.24 else 'A1' if t<.33 else 'A2' if t<.42 else 'Apb' if 1.25<t<1.36 else 'Ap2' if .42<t<.55 or 1.6<t<2.0 else 'Ap' if t<T_ else 'At1' if t<T_+.10 else 'At2' if t<T_+.20 else 'Am2' if (t*3)%2<1 else 'Am'
    m='Au' if t<T_+.12 else 'Al'
    im=scene('A',t,b,m,pathA(t),s if s[0]>-330 else None)
    z=keys(t,[(0,(196,292,1.0)),(1.3,(186,280,1.08)),(T_-.1,(186,280,1.1)),(T_+.5,(222,268,1.28)),(C['other'],(224,266,1.32))]);v,p=cam(im,*z,shk=(0,1.5*math.sin(t*40)*math.exp(-abs(t-.35)*5)))
    q=t-.42
    if 0<=q<.35:x,y=p(*HAND_A);[cv2.line(v,(int(x+math.cos(a)*(8+q*40)),int(y+math.sin(a)*(8+q*40))),(int(x+math.cos(a)*(15+q*50)),int(y+math.sin(a)*(15+q*50))),(255,250,220),2) for a in(-2.9,-2.35,-1.8,-1.25)]
    LB(v,t,.06,1.5,'A PLANE','GOES OVER',None,BLU);LB(v,t,1.56,2.36,'ONE BOY POINTS','',None,RED);LB(v,t,2.40,C['other']-.08,'AND TURNS','TO HIS MUM',None,GOLD);return v
def pathB(u):return (PB0[0]-70*math.exp(-u*1.2)+3*u,PB0[1]+6*math.exp(-u))
def bstate(t):return 'Bub' if blink(t,2.3) else 'Bu2' if math.sin(t*1.7)>.3 else 'Bu'
def other(t):
    u=t-C['other'];im=scene('B',t,bstate(t),'Bbb' if blink(t,3.1,1) else 'Bb',pathB(u));v,p=cam(im,*keys(u,[(0,(164,292,1.02)),(1.5,(180,276,1.14))]))
    LB(v,t,C['other']+.1,C['why']-.06,'THE OTHER ONE','JUST WATCHES',None,GRN);return v
def why(t):
    u=t-C['why'];v=np.zeros((VH,VW,3),np.uint8);e=ss(u,0,.28);a,p=cam(scene('A',t,'Am2' if (t*3)%2<1 else 'Am','Ab',(104,120)),200,223+0*u,.86+.03*u);b,p2=cam(scene('B',t,bstate(t),'Bb',(268,120)),160,223,.86+.03*u)
    o=int((1-e)*VW);h=VH//2;v[:h]=np.roll(a[120:360],0,1);v[h:]=b[120:360]
    if o:v[:h]=(np.concatenate([a[120:360][:,:VW-0]*0+np.array([24,30,70],np.uint8),a[120:360]],1)[:,VW-o:2*VW-o]);
    v[h-3:h+3]=(18,16,30);v[h-1:h+1]=WHT;LB(v,t,C['why']+.05,C['look']-.05,'WHY DOES','THAT MATTER?',None,GOLD,366);return v
def first(t):
    c=C;b='Amb' if blink(t,2.6) else 'Ap' if t<c['wanted'] else 'At2' if t<c['wanted']+.12 else 'Am2' if (t*2.4)%2<1 else 'Am'
    if t<c['look']+.45:b='Am'
    elif t<c['look']+.60:b='At2'
    m='Ab' if t<c['see']-.05 else 'Au';im=scene('A',t,b,m,(110-2*(t-c['look']),120));z=keys(t,[(c['look'],(196,288,1.04)),(c['want'],(170,276,1.22)),(c['wanted']-.1,(172,272,1.26)),(c['wanted']+.5,(206,262,1.22)),(c['eyes'],(208,258,1.26))]);v,p=cam(im,*z)
    if t>c['wanted']+.12:gline(v,p(HEAD_A[0]+16,HEAD_A[1]-6),p(MUM_A[0]-16,MUM_A[1]+6),ss(t,c['wanted']+.12,c['wanted']+.5),t)
    if t>c['see']:gline(v,p(MUM_A[0]-14,MUM_A[1]-10),p(110+34,124),ss(t,c['see'],c['see']+.38),t)
    LB(v,t,c['look']+.1,c['want']-.05,'LOOK WHAT','HE DID',None,RED)
    if c['want']<=t<c['wanted']-.02:
        bx=card(v,t-c['want'],'HE WANTS','THE PLANE',352);cross(v,t-c['plane2'],*bx)
    LB(v,t,c['wanted']+.03,c['eyes']-.06,'HE WANTED HER','TO SEE IT TOO',None,GOLD);return v
_bk=cv2.resize(cv2.resize(np.where(PLC['A']['m'][...,None],PLC['A']['im'],SKY[:,60:60+CW]),(30,47),interpolation=cv2.INTER_AREA),(CW,CH),interpolation=1).astype(float)
SOFTA=(np.floor(_bk/18+BC[...,None]*.95)*18).clip(0,255).astype(np.uint8)
_bk=cv2.resize(cv2.resize(np.where(PLC['B']['m'][...,None],PLC['B']['im'],SKY[:,300:300+CW]),(30,47),interpolation=cv2.INTER_AREA),(CW,CH),interpolation=1).astype(float);SOFTB=(np.floor(_bk/18+BC[...,None]*.95)*18).clip(0,255).astype(np.uint8)
def eyes(t):
    c=C;a,b,d=c['toplane'],c['toher'],c['back']
    n='F1' if t<a-.12 else 'Fu' if t<b-.10 else 'F1' if t<b-.02 else 'F2' if t<b+.06 else 'Fm' if t<d-.05 else 'F2' if t<d+.02 else 'F1' if t<d+.10 else 'Fu'
    if n in('Fu','Fm') and abs(t-(a+.22))<.05:n+='b'
    im=SOFTA[20:540,30:330].copy();stick(im,K[n],0,0,None if math.sin(t*2.4)>0 else .5);v,p=cam(im,150,262+3*math.sin(t*.9),1.11+.02*(t-c['eyes']))
    P1,P2=(66,82),(206,84);ey=p(150,268);up=t<b-.05 or t>d+.05
    if a<=t<b+.05:gline(v,(ey[0]-30,ey[1]-52),(P1[0]+14,P1[1]+36),ss(t,a,a+.28)*1.,t)
    if b<=t<d+.1:gline(v,(ey[0]+34,ey[1]-52),(P2[0]-8,P2[1]+38),ss(t,b,b+.25),t)
    if t>=d:gline(v,(ey[0]-30,ey[1]-52),(P1[0]+14,P1[1]+36),ss(t,d+.05,d+.28),t)
    k=ss(t,c['eyes'],c['eyes']+.2);med(v,P1[0],lp(-60,P1[1],k),40,PN['s'],GOLD if up and t>a else (150,170,210),0,2,.92);med(v,P2[0],lp(-60,P2[1],k),40,BUS['Al' if (b<t<d+.2) else 'An'],GOLD if not up else (150,170,210),*MO,.74)
    LB(v,t,c['eyes']+.12,a-.06,'HIS EYES GO','',None,RED);LB(v,t,a,b-.06,'TO THE PLANE','',None,BLU);LB(v,t,b,d-.06,'TO HER','',None,PNK);LB(v,t,d,c['tri']-.05,'AND BACK AGAIN','',None,GOLD);return v
def tri(t):
    c=C;u=t-c['tri'];im=scene('A',t,'Am2' if (t*2.4)%2<1 else 'Am','Al',(108,120));z=keys(t,[(c['tri'],(200,262,1.04)),(c['learn']+.1,(196,238,1.12)),(c['inside']+.02,(178,205,2.6))]);v,p=cam(im,*z);a,b,d=p(HEAD_A[0]-2,HEAD_A[1]-26),p(116,134),p(MUM_A[0]-14,MUM_A[1]-4)
    k=ss(u,.62,1.);
    if k>0:
        m=np.zeros((VH,VW),np.uint8);cv2.fillPoly(m,[np.array([a,b,d],np.int32)],1);g=(m>0)&(BV<.34*k+.05*math.sin(t*6)+.45*ss(t,c['learn'],c['inside']));v[g]=np.clip(v[g]*.4+np.array(GOLD)*.62,0,255)
    w=1+.6*ss(t,c['learn'],c['inside']);gline(v,a,b,ss(u,.0,.26),t,w=w);gline(v,b,d,ss(u,.24,.46),t,w=w);gline(v,d,a,ss(u,.44,.66),t,w=w)
    q=u-.66
    if 0<=q<.4:
        for P in(a,b,d):cv2.circle(v,(int(P[0]),int(P[1])),int(6+60*q),(255,246,206),2)
    LB(v,t,c['tri']+.08,c['learn']-.04,'A TRIANGLE','',None,GOLD);LB(v,t,c['learn'],c['inside']-.05,'A LOT OF','LEARNING',None,GRN);return v
# inside the triangle
_v=.24+.10*noise(VH,VW,40,3)+.5*np.exp(-(((SX-135)/110)**2+((SY-215)/120)**2));IN_=ramp(np.clip(_v,0,.99),hx('120c34 1e1450 2e1f70 422c90 5a3cac 7650c2'),.9)
_r=np.random.default_rng(3);STA=[(_r.integers(0,VW),_r.integers(0,VH),_r.uniform(0,6)) for _ in range(70)]
A1,A2,A3=np.array([135,126]),np.array([58,306]),np.array([212,306])
_g=np.argwhere(cv2.erode(BR['m'].astype(np.uint8),np.ones((17,17)))>0);LIT=[]
for i in _r.permutation(len(_g)):
    if all(np.hypot(*(_g[i]-j))>17 for j in LIT):LIT.append(_g[i])
    if len(LIT)>=46:break
LIT=[(p[1],p[0]) for p in LIT]
BRS=.50
def nlit(t):
    c=C;return int(np.interp(t,[c['inside'],c['hep'],c['pl3'],c['hel'],c['shel']+.3,c['lesson'],c['second']-.15],[0,3,7,10,15,17,46]))
EV=['hep','pl3','hel','shel']
def nmom(t):
    c=C;n=sum(t>=c[k]+.12 for k in EV);return n+int(cl((t-c['lesson'])/(c['second']-.2-c['lesson']))*8)
def inside(t):
    c=C;u=t-c['inside'];v=IN_.copy()
    for x,y,f in STA:
        if math.sin(t*2+f)>-.2:yy=int(y-t*4)%VH;v[yy,x]=(210,196,255)
    s=lp(1.25,1,ss(u,0,.5));ce=np.array([135,240]);E=[ce+(p-ce)*s for p in(A1,A2,A3)];fast=ss(t,c['lesson'],c['lesson']+.3)
    # brain in the middle
    n=nlit(t);bx,by=135,232+1.5*math.sin(t*1.8);q=1+.012*math.sin(t*4)
    glow(v,bx,by,84,(255,190,90),.16+.40*n/46);put(v,BR['im'],BR['m'],bx,by,BRS*q)
    for i,(x,y) in enumerate(LIT[:n]):
        X,Y=bx+(x-135)*BRS*q,by+(y-105)*BRS*q;b_=.75+.25*math.sin(t*6+i*1.7);glow(v,X,Y,11,(255,206,70),1.25*b_);v[int(Y)-1:int(Y)+2,int(X)-1:int(X)+2]=(255,255,226)
    for i in range(n):                    # little sparks jump between lit places
        if (int(t*12)+i*7)%23==0 and i>0:
            a,b=LIT[i],LIT[(i*5)%n];cv2.line(v,(int(bx+(a[0]-135)*BRS),int(by+(a[1]-105)*BRS)),(int(bx+(b[0]-135)*BRS),int(by+(b[1]-105)*BRS)),(255,236,170),1)
    for a,b in((0,1),(1,2),(2,0)):gline(v,E[a],E[b],1,t,w=1.25,beads=False)
    # beads: words and smiles run round the triangle
    N=9;sp=.115+.10*fast
    ph=u*.115+max(0,t-c['lesson'])*.10
    for i in range(N):
        w=((i/N+ph)%1)*3;j=int(w);f=w-j;a,b=[(E[1],E[0]),(E[0],E[2]),(E[2],E[1])][j];x,y=a+(b-a)*f
        if i%3==0:smile_(v,x,y,9)
        elif i%3==1:heart_(v,x,y-2,8)
        else:
            x,y=int(x),int(y);cv2.rectangle(v,(x-12,y-8),(x+12,y+7),(24,20,44),-1);cv2.rectangle(v,(x-11,y-7),(x+11,y+6),(255,255,255),-1);cv2.fillPoly(v,[np.array([(x-6,y+6),(x+1,y+6),(x-7,y+12)])],(255,255,255))
            for z in(-6,0,6):v[y-1:y+2,x+z-1:x+z+1]=(70,90,170)
    tp,ts,tl,sl,le=c['hep'],c['pl3'],c['hel'],c['shel'],c['lesson'];cyc=(t-le)*2.6
    bl=blink(t,2.7);bn='Np' if tp<=t<tl else ('Nl' if int(t*7)%2 else 'Nl2') if tl<=t<le else ('Np' if cyc%2<1 else 'Nl') if t>=le else ('N0b' if bl else 'N0')
    mn=('Al' if int(t*7)%2 else 'Al2') if sl<=t<le or (t>=le and cyc%2>1) else 'Al' if ts<=t<sl else ('Ab' if blink(t,3.2,1) else 'An')
    jb=-abs(math.sin((t-tl)*11))*4 if tl<=t<sl else 0;jm=-abs(math.sin((t-sl)*11))*4 if sl<=t<le else 0
    sel=lambda a,b:(255,240,170) if a<=t<b else GOLD
    med(v,*E[0],36,PN['s'],GOLD,3*math.sin(t*1.4),2,.82);med(v,E[1][0],E[1][1]+jb,45,K[bn],sel(tp,ts) if t<tl else sel(tl,sl),2 if bn!='Np' else -8,18 if bn!='Np' else 22,.92);med(v,E[2][0],E[2][1]+jm,45,BUS[mn],sel(ts,tl) if t<sl else sel(sl,le),*MO,.80)
    if ts-.02<=t<tl+.1:bubble(v,196,226,'PLANE',t-ts+.02,1)
    for T0,x,s_ in((tl,E[1][0],1),(sl,E[2][0],-1)):
        q=t-T0
        if 0<=q<.75:
            for i in range(3):X,Y=x+s_*(20+i*13),238-i*9-q*22;(smile_(v,X,Y,6+i) if q>i*.1 else None)
    last=max([c[k]+.12 for k in EV if t>=c[k]+.12]+[-9]);hud(v,t,nmom(t),u,t-last)
    LB(v,t,c['inside']+.08,tp-.06,'INSIDE THAT','TRIANGLE',None,GOLD);LB(v,t,tp,ts-.22,'HE POINTS','',None,RED);LB(v,t,ts-.18,tl-.05,'SHE SAYS "PLANE"','',None,BLU);LB(v,t,tl,sl-.05,'HE LAUGHS','',None,RED);LB(v,t,sl,le-.05,'SHE LAUGHS','',None,BLU);LB(v,t,le,c['second']-.05,'LESSON','AFTER LESSON',None,GRN);return v
def second(t):
    u=t-C['second'];im=scene('B',t,bstate(t),'Bbb' if blink(t,3.1,1) else 'Bb',(266,119));v,p=cam(im,*keys(u,[(0,(166,286,1.06)),(1.3,(192,280,1.34))]));LB(v,t,C['second']+.06,C['maybe']-.05,'THE SECOND BOY','IS TWO',None,GRN);return v
def faceB(t,n0='Gu',cx=150):
    n=n0+'b' if blink(t,2.1,.7) else ('Gu2' if n0=='Gu' and math.sin(t*2.2)>.2 else n0);im=SOFTB[20:540,30:330].copy();stick(im,K[n],0,0,None if math.sin(t*2.4)>0 else .5);return im
def maybe(t):
    u=t-C['maybe'];im=faceB(t);v,p=cam(im,150,262,1.11+.03*u);k=ss(u,.12,.4)
    for i,(x,y,r) in enumerate(((176,176,5),(190,154,8))):
        if u>.1+i*.08:cv2.circle(v,(x,y),r+2,(24,22,50),-1);cv2.circle(v,(x,y),r,(255,255,255),-1)
    if k>.1:med(v,196,92,max(6,int(46*k)),PN['s'],(255,255,255),0,5+2*math.sin(t*3),.95*k)
    if u>.45:
        for i in range(3):q=(t*.9+i/3)%1;heart_(v,150+i*40+4*math.sin(t*4+i),92-q*50,8*(1-q)+3)
    LB(v,t,C['maybe']+.08,C['but']-.05,'MAYBE HE LOVED','THAT PLANE',None,PNK);return v
def butn(t):
    c=C;u=t-c['but'];im=scene('B',t,bstate(t),'Bbb' if blink(t,3.1,1) else 'Bb',(266,119));v,p=cam(im,170,262+0*u,1.04+.02*u);a,b,d=p(HEAD_B[0]+10,HEAD_B[1]-24),p(258,136),p(MUM_B[0]+14,MUM_B[1]+2);gline(v,a,b,ss(u,.02,.35),t)
    if u>.4:ghost(v,(a[0]-30,a[1]+14),d,t)
    hud(v,t,1,1.);LB(v,t,c['but']+.06,c['also']-.05,"BUT HE DIDN'T",'SHARE IT',None,GRN);return v
# ---------------------------------------------------------------- at home
CO=['red','yel','sky','grass','berry','lilac'];RX=[70+i*44 for i in range(6)]
def icon(v,x,y,w,h,k,flip=1.):
    """picture card of the daily routine: cup, shoe, swing, question"""
    w2=max(2,int(w*abs(flip)/2));v[y+3:y+h+3,x-w2+3:x+w2+3]=(20,12,40);cv2.rectangle(v,(x-w2-1,y-1),(x+w2,y+h),(24,18,44),-1);cv2.rectangle(v,(x-w2,y),(x+w2-1,y+h-1),(250,244,226),-1)
    if abs(flip)<.7:return
    cx,cy=x,y+h//2
    if k=='cup':cv2.rectangle(v,(cx-14,cy-12),(cx+8,cy+14),(30,90,180),-1);cv2.rectangle(v,(cx-14,cy-12),(cx+8,cy-7),(250,250,255),-1);cv2.ellipse(v,(cx+10,cy+1),(8,9),0,-90,90,(30,90,180),4)
    elif k=='shoe':cv2.fillPoly(v,[np.array([(cx-20,cy-10),(cx-6,cy-10),(cx+4,cy),(cx+18,cy+3),(cx+20,cy+12),(cx-20,cy+12)])],(214,54,60));cv2.rectangle(v,(cx-21,cy+12),(cx+21,cy+16),(250,250,255),-1);cv2.rectangle(v,(cx-21,cy+12),(cx+21,cy+16),(60,50,80),1);[cv2.line(v,(cx-6+i*5,cy-7+i*4),(cx-1+i*5,cy-11+i*4),(255,255,255),2) for i in(0,1)]
    elif k=='swing':cv2.line(v,(cx-20,cy+16),(cx-10,cy-16),(200,40,60),4);cv2.line(v,(cx+20,cy+16),(cx+10,cy-16),(200,40,60),4);cv2.line(v,(cx-13,cy-16),(cx+13,cy-16),(200,40,60),4);cv2.line(v,(cx-6,cy-14),(cx-6,cy+8),(70,76,100),1);cv2.line(v,(cx+6,cy-14),(cx+6,cy+8),(70,76,100),1);cv2.rectangle(v,(cx-9,cy+7),(cx+9,cy+10),(236,170,30),-1)
    else:txt(v,(cx,cy),'?',VT(48),(96,70,160),'mm')
def home(t):
    c=C;u=t-c['also'];im=RO['H']['im'].copy();ar=c['cars']-.05;bx,by=62,128
    n='S0b' if blink(t,2.4,1.1) else 'S0'
    if ar-.32<t<ar+.22:n='S2'
    if t>c['change']+.1:n='S5'
    foot(im,bx+138,by+240,112,20);stick(im,K[n],bx,by,.62 if math.sin(t*2.4)>0 else None)
    for i,k in enumerate(CO):
        q=CAR[k+'s'];x,y=RX[i],428
        if i==5:e=ss(t,ar-.25,ar+.08);x=lp(x+52,x,e)
        if t<ar-.4+0*i and i<5:y-=abs(math.sin(max(0,(t-c['also']-i*.10))*9))*5*math.exp(-max(0,t-c['also']-i*.1)*5)
        foot(im,int(x),int(y+13),22,5);stick(im,q,int(x-75),int(y-60))
    z=keys(t,[(c['also'],(190,336,1.10)),(c['cars']+.1,(196,350,1.26)),(c['change'],(192,306,.92)),(c['shy'],(192,304,.94))]);v,p=cam(im,*z)
    if t>c['change']-.05:
        q=t-c['change']+.05;y=int(lp(-90,28,ss(q,0,.22)));sw=c['change']+.35;f=math.cos(min(1,max(0,(t-sw)/.30))*math.pi)
        if y>0:cv2.line(v,(10,y-6),(VW-10,y-6),(60,40,90),3);cv2.line(v,(10,y-7),(VW-10,y-7),(236,220,250),1)
        for i,k in enumerate(('cup','shoe','swing')):
            X=54+i*81;wob=int(2*math.sin((t-c['upsets'])*22)*math.exp(-max(0,t-c['upsets'])*4)) if t>c['upsets'] and i==1 else 0
            if y>0:icon(v,X+wob,y,58,50,('ask' if f<0 else k) if i==1 else k,f if i==1 else 1.);cv2.rectangle(v,(X-4,y-10),(X+4,y+4),(220,60,90),-1)
        if t>c['upsets']:
            r=t-c['upsets']
            if r<.6:cv2.circle(v,(135,y+25),int(38+70*r),(250,214,120),2)
    LB(v,t,c['also']+.08,c['change']-.05,'HE LINES UP','HIS CARS',None,GOLD);LB(v,t,c['change'],c['shy']-.05,'ROUTINE CHANGES','UPSET HIM',None,(120,80,200));return v
def shy(t):
    c=C;u=t-c['shy'];v,p=cam(faceB(t,'Gf'),150,262,1.11+.03*u);bx=card(v,u-.05,"HE'S JUST",'SHY',352);cross(v,t-c['buts'],*bx);return v
SCX,SCY=112,250
def shychild(t):
    c=C;u=t-c['still'];up=t>c['shows']-.1;b='C0' if not up else 'C1b' if blink(t,1.9,.3) else 'C1';sl=int(lp(26,0,ss(u,0,.45)))
    im=scene('A',t,None,None,None,extra=lambda im:(foot(im,138,452,46,8),foot(im,SCX+97+sl,SCY+186,40,8),stick(im,K[b],SCX+sl,SCY,.5 if math.sin(t*2.7)>0 else None),stick(im,CR_['Cb' if blink(t,2.7) else 'C0'],0,12,.4 if math.sin(t*2.)>.2 else None),stick(im,CAR['reds'],SCX-28+sl-0,SCY+8-(4 if up else 0)-0)))
    v,p=cam(im,*keys(u,[(0,(176,300,1.04)),(1.6,(172,290,1.2))]))
    if up:
        h=p(SCX+44,SCY+58);k=ss(t,c['shows']-.05,c['shows']+.25);a,d=p(SCX+90,SCY+30),p(150,170);gline(v,a,d,k,t);gline(v,d,(h[0],h[1]-8),ss(t,c['shows']+.2,c['shows']+.45),t);gline(v,(h[0],h[1]-8),a,ss(t,c['shows']+.4,c['shows']+.6),t,w=.8,beads=False)
    LB(v,t,c['still']+.05,c['notp']-.05,'A SHY CHILD','STILL SHOWS MUM',None,(140,90,210));return v
def notp(t):
    c=C;u=t-c['notp'];im=scene('B',t,bstate(t),'Bb',(266,119));v,p=cam(im,176,276,1.10+.02*u);k=t-c['reason']
    if k<0:bx=card(v,u-.03,'NOT POINTING IS','A DIAGNOSIS',352);cross(v,t-c['isnt'],*bx)
    if k>-.1:
        e=ss(k,-.1,.45);x,y=lp(330,p(*HEAD_B)[0],e),lp(120,p(*HEAD_B)[1]-0,e)+3*math.sin(t*2);R=74;m=faceB(t,'Gu');w=cv2.warpAffine(m,np.float32([[1.25,0,x-164*1.25],[0,1.25,y-272*1.25]]),(VW,VH),flags=0);d=np.hypot(SX-x,SY-y);cv2.line(v,(int(x+R*.72),int(y+R*.72)),(int(x+R*1.35),int(y+R*1.45)),(24,16,40),20);cv2.line(v,(int(x+R*.74),int(y+R*.74)),(int(x+R*1.33),int(y+R*1.43)),(120,70,190),13);cv2.line(v,(int(x+R*.72),int(y+R*.76)),(int(x+R*1.30),int(y+R*1.43)),(186,140,240),4)
        q=d<R;v[q]=w[q];v[(d>=R-1)&(d<R+9)]=(24,16,40);q=(d>=R+1)&(d<R+7);v[q]=(206,214,230);v[q&(SX+SY<x+y-R*.6)]=(255,255,255);q=(d<R-5)&(np.abs(SX-x+SY-y+R*1.0)<7)&(d>R*.45)&(BV<.5);v[q]=(230,246,255)
    LB(v,t,c['reason']+.02,c['hear']-.05,"IT'S A REASON",'TO LOOK',None,GOLD);return v
# ---------------------------------------------------------------- steps
_u=((SX+SY)/20)%1;_w=((SX-SY)/20)%1;FOAM=ramp(np.clip(.30+.22*(np.abs(_u-.5)+np.abs(_w-.5))+.10*(_u-.5)-.12*np.hypot(SX-135,SY-200)/240,0,.99),hx('0a1230 121e48 1c2e64 284080 38569c'),.8)
def strip(v,t,on):
    """three steps as pictures: ear, clipboard, speech and play"""
    x0,y,w=44,26,182;v[y+3:y+47,x0+3:x0+w+3]=(8,8,20);v[y-1:y+45,x0-1:x0+w+1]=(14,14,34);v[y:y+44,x0:x0+w]=(30,34,72)
    for i in range(3):
        x=x0+31+i*60;a=i==on;col=(255,255,255) if a else (112,120,164);v[y+3:y+41,x-25:x+25]=(20,140,130) if a else (38,44,88)
        cy=y+22
        if i==0:cv2.ellipse(v,(x,cy-2),(9,12),0,-215,70,col,3);cv2.ellipse(v,(x,cy-2),(4,6),0,-200,60,col,2);cv2.line(v,(x+4,cy+8),(x-1,cy+13),col,3)
        elif i==1:cv2.rectangle(v,(x-11,cy-12),(x+11,cy+14),col,2);cv2.rectangle(v,(x-5,cy-15),(x+5,cy-10),col,-1);[cv2.line(v,(x-6,cy-4+j*6),(x+6,cy-4+j*6),col,1) for j in range(3)]
        else:cv2.rectangle(v,(x-15,cy-12),(x+3,cy+1),col,-1);cv2.fillPoly(v,[np.array([(x-12,cy),(x-5,cy),(x-12,cy+7)])],col);cv2.rectangle(v,(x+1,cy+4),(x+11,cy+14),col,-1);cv2.rectangle(v,(x+6,cy-6),(x+15,cy+3),col,2)
        if i<2:cv2.line(v,(x+26,cy),(x+33,cy),(200,206,236),2)
def hear(t):
    u=t-C['hear'];im=np.zeros((520,300,3),np.uint8);im[20:500,15:285]=FOAM;im[:20]=im[20];im[500:]=im[499];im[:,:15]=im[:,15:16];im[:,285:]=im[:,284:285];stick(im,K['H0b' if blink(t,2.2,.4) else 'H0'],0,0,None if math.sin(t*2.4)>0 else .5);v,p=cam(im,150,262,1.11+.03*u)
    for s in(-1,1):
        for i in range(3):
            q=(t*1.3+i/3)%1;x=135+s*(92+q*34);c_=tuple(int(k) for k in np.array(CY)*(1-q)+np.array([50,80,140])*q);cv2.ellipse(v,(int(x-s*14),256),(12,int(16+16*q)),0,-60 if s>0 else 120,60 if s>0 else 240,c_,3)
    strip(v,t,0);LB(v,t,C['hear']+.05,C['ask']-.05,'CHECK HIS HEARING','FIRST',None,GRN);return v
def clinic(t,busy=True):
    im=RO['K']['im'].copy();foot(im,150,440,60,8);foot(im,290,440,40,8);b='mS4' if math.sin(t*1.3)>-.2 else 'mS5';b='mS0b' if blink(t,2.9) else b
    stick(im,K[b],72,222,None if math.sin(t*2.5)>0 else .6);stick(im,RO['T']);q=t%1.9
    for i,k in enumerate(('kred','kyel','ksky')):x,y=((128,318),(151,318),(140,297))[i];y-=(abs(math.sin(q*5))*10*math.exp(-q*3) if i==2 else 0);stick(im,CAR[k],int(x-40),int(y-40))
    stick(im,CR_['Db' if blink(t,3.3,.5) else 'D1' if math.sin(t*2.6)>0 else 'D0'],0,0,.4 if math.sin(t*2)>0 else None);stick(im,CAR['kgrass'],int(216-40),int(326-40-3*abs(math.sin(t*3))));return im
def ask(t):
    u=t-C['ask'];v,p=cam(clinic(t),*keys(u,[(0,(200,318,1.05)),(1.7,(214,300,1.16))]));strip(v,t,1);LB(v,t,C['ask']+.05,C['dont']-.05,'THEN AN AUTISM','ASSESSMENT',None,GRN);return v
def dont(t):
    u=t-C['dont'];v,p=cam(clinic(t),214,300,1.16);v=(v*.45+np.array([20,30,60])*.35).astype(np.uint8);o=ss(t,C['support']-.28,C['support']);y=int(lp(500,92,ss(u,0,.25)));x=int(48-o*280);w,h=174,224
    s=np.zeros((h,w,3),np.uint8);s[:]=(250,246,232);s[(np.tile(B8+.5,(29,23))[:h,:w]<.12)]=(236,228,206);cv2.rectangle(s,(0,0),(w-1,h-1),(28,24,50),3);cv2.rectangle(s,(3,3),(w-4,38),(24,118,128),-1);txt(s,(w//2,21),'RESULT',VT(32),(255,255,255),'mm')
    for i in range(3):cv2.line(s,(20,66+i*18),(w-20-i*18,66+i*18),(196,190,176),4)
    cv2.circle(s,(w//2,162),36,(28,24,50),-1);cv2.circle(s,(w//2,162),33,(255,255,255),-1);a=u*2.2-1.57;cv2.line(s,(w//2,162),(int(w/2+math.cos(a)*25),int(162+math.sin(a)*25)),(214,54,80),3);a=u*.4-1.;cv2.line(s,(w//2,162),(int(w/2+math.cos(a)*16),int(162+math.sin(a)*16)),(28,24,50),4)
    for i in range(12):a=i*math.pi/6;cv2.circle(s,(int(w/2+28*math.cos(a)),int(162+28*math.sin(a))),1,(90,90,120),-1)
    a0,a1,b0,b1=max(0,y),min(VH,y+h),max(0,x),min(VW,x+w)
    if a0<a1 and b0<b1:v[a0:a1,b0:b1]=s[a0-y:a1-y,b0-x:b1-x]
    LB(v,t,C['dont']+.05,C['support']-.08,"DON'T WAIT",'FOR THE RESULT',None,RED);return v
def support(t):
    c=C;u=t-c['support'];im=RO['H']['im'].copy();foot(im,95,425,70,12);foot(im,268,425,70,12);foot(im,182,452,66,12);mv=math.sin(t*2.2)
    stick(im,CR_['Tb' if blink(t,3.1) else 'T1' if mv>0 else 'T0'],0,28,.4 if math.sin(t*2)>0 else None);stick(im,CR_['Mb' if blink(t,2.6,1) else 'M1' if mv<-.3 else 'M0'],0,28,.4 if math.sin(t*2+1)>0 else None)
    g=ss(t,c['now']-.55,c['now']+.2);n='mS5' if u<.35 else 'mS3' if t<c['now']-.6 else 'mS5' if t<c['now']-.5 else 'mS4';n=n+'b' if n=='mS3' and blink(t,1.7) else n
    stick(im,K[n],92,268,None if math.sin(t*2.5)>0 else .6)
    for i,k in enumerate(('kred','kyel','ksky','kgrass')):
        T0=c['support']+.25+i*.28;q=cl((t-T0)/.2);x,y=((158,424),(182,426),(206,424),(182,404))[i]
        if t>T0-.02:stick(im,CAR[k],x-40,int(y-40-(1-q)**2*60))
    v,p=cam(im,*keys(u,[(0,(182,330,1.06)),(2.4,(182,322,1.14))]))
    if t>c['speech']-.05:bubble(v,*[int(k) for k in p(160,196)],'',t-c['speech']+.05,-1)
    if g>0:gline(v,p(196,304),p(252,196),g,t,faint=lp(.75,.35,ss(t,c['now'],c['now']+.5)),beads=False)
    strip(v,t,2);LB(v,t,c['speech']-.05,c['so']-.05,'SPEECH AND PLAY','CAN BEGIN NOW',None,GRN);return v
def final(t):
    c=C;u=t-c['so'];sh=(lp(-380,340,cl((u-.35)/1.15)),392);P=c['pt'];a=c['looks']
    m='Bu' if u<.9 else 'Bb' if t<P-.12 else 'Bp1' if t<P else 'Bp' if t<c['then']+.1 else 'Bpb'
    b='Bu' if t<a else 'Bt1' if t<a+.10 else 'Bt2' if t<a+.20 else 'Bmb' if a+.55<t<a+.65 else 'Bm'
    if b=='Bu':b=bstate(t)
    e=cl(u/1.2);pl=(lp(150,262,1-(1-e)**2)+2*u,lp(140,118,e));im=scene('B',t,b,m,pl,sh if 0<u-.3<1.25 else None);v,p=cam(im,*keys(t,[(c['so'],(168,290,1.02)),(P,(168,274,1.10)),(LOOP,(166,256,1.24))]))
    if t>P+.1:gline(v,p(174,190),p(228,134),ss(t,P+.1,P+.4),t,w=.9)
    if t>a+.12:gline(v,p(HEAD_B[0]-18,HEAD_B[1]-6),p(MUM_B[0]+18,MUM_B[1]+4),ss(t,a+.12,a+.45),t,faint=.30,beads=False)
    LB(v,t,c['so']+.06,P-.08,'NEXT TIME','A PLANE GOES OVER',None,BLU);LB(v,t,P,c['then']-.05,'POINT AT IT','',None,GOLD);LB(v,t,c['then'],LOOP-.05,'THEN SEE WHO','HE LOOKS AT',None,GRN);return v
SC=[('other',hook),('why',other),('look',why),('eyes',first),('tri',eyes),('inside',tri),('second',inside),('maybe',second),('but',maybe),('also',butn),('shy',home),('still',shy),('notp',shychild),('hear',notp),('ask',hear),('dont',ask),('support',dont),('so',support)]
def raw(t):
    for k,f in SC:
        if t<C[k]:return f(t)
    if t<LOOP:return final(t)
    im=scene('A',t,'A0','Au',(118+92-2*(t-LOOP),128));return cam(im,196,292,1.0)[0]
def frame(t):return cuts(raw(t),t,C,CUTS)
if __name__=='__main__':main('theplane',frame,DUR,sys.argv)
