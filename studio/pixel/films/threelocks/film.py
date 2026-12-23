"""Fully open, pushing hard, and the head does not move. A door with three padlocks: power, passenger, passage."""
import sys;sys.path.insert(0,'/home/claude/px/vid/threelocks')
from kit import *
import kit
from facepe import paint
from geo import u2s,b2s,r2,FAR,NEAR,ANG,HC,U
A_='/home/claude/px/vid/threelocks/a/';pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
_b=kit._b;X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(14,10,28)
C,DUR=cues('threelocks',dict(push=('shes pushing',0,-.06),head=('and the head',0,-.08),what=('whats holding',0,-.08),three=('there are three',0,-.08),first=('the first',0,-.08),womb=('the womb has',0,-.08),strong=('strong and often',0,-.05),often=('often the second',0,-.05),second=('the second',0,-.08),fits=('a baby fits',0,-.08),tuck=('chin tucked',0,-.05),this=('this one',0,-.08),ceil=('the ceiling',0,-.05),chin=('chin up',0,-.08),wider=('so a wider',0,-.06),third=('the third',0,-.08),bones=('the bones',0,-.08),room=('and the room',0,-.06),shout=('everyone is',0,-.08),harder=('push harder',0,-.05),but=('but thats',0,-.04),key=('one key',0,-.08),one=('for one lock',0,-.05),count=('so count',0,-.08),exam=('then examine',0,-.08),face=('which way',0,-.08),low=('how low',0,-.08),scalp=('is his scalp',0,-.08),weak=('weak squeezes',0,-.08),sen=('a senior may',0,-.08),oxy=('oxytocin strong',0,-.05),strong2=('strong squeezes',0,-.08),stuck=('and still',0,-.05),more=('then more',0,-.08),dang=('is dangerous',0,-.04),wall=('it drives',0,-.08),tear=('and the womb can',0,-.06),call=('call the',0,-.08),help=('he may',0,-.08),cs=('sometimes a',0,-.08),never=('she was',0,-.08),nobody=('nobody had',0,-.08),locks=('checked the',0,-.05)),1.35)
SLAM=DUR-.42;LOOP=DUR-.10
AN=pk('anat');DO=pk('door');PE=pk('pel')['fr'];PP=pk('people');PR=pk('props')
TEAL=(70,226,200);GOL=(255,200,84);HOT=(255,84,92);LC=((240,82,82),(248,190,56),(64,196,204))
sp=lambda a:(a[...,:3].copy(),a[...,3]>0)
FW=[(sp(d['cav']),sp(d['wall'])) for d in AN['far_wall']];NW=[(sp(d['cav']),sp(d['wall'])) for d in AN['near_wall']]
FF=[sp(a) for a in AN['far_fet']];FT=[sp(a) for a in AN['far_tuck']];NF=[sp(a) for a in AN['near_fet']];NC=[sp(a) for a in AN['near_cap']];BO={k:sp(a) for k,a in AN['bone'].items()};ES=AN['es'];RG=AN['ring'];BG=AN['bg'];BG2=AN['bg2'];del AN
DS=[sp(a) for a in DO['door']];DW,DH=DO['wall'],DO['hole'];LS=[[sp(a) for a in q] for q in DO['small']];LBG=[[sp(a) for a in q] for q in DO['big']]
AX=np.array([math.sin(math.radians(ANG)),math.cos(math.radians(ANG))])      # the way out, on screen
SU={'far':U*FAR['px'],'near':U*NEAR['px']}
_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(3,11),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(46)]
def paste(im,s,dx=0,dy=0,al=None,tint=None):
    a,m=s;dx,dy=int(round(dx)),int(round(dy));h,w=m.shape;x0,x1=max(0,dx),min(im.shape[1],dx+w);y0,y1=max(0,dy),min(im.shape[0],dy+h)
    if x1<=x0 or y1<=y0:return None
    q=m[y0-dy:y1-dy,x0-dx:x1-dx];b=a[y0-dy:y1-dy,x0-dx:x1-dx]
    if al is not None:q=q&(RIM[y0:y1,x0:x1]<al)
    if tint is not None:b=np.clip(b*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    cv2.copyTo(b,q.astype(np.uint8),im[y0:y1,x0:x1]);return None
def motes(im,t,c=((90,120,210),(140,170,240),(60,84,170))):
    for x,y,s,p,k in MOT:yy=int((y-t*s)%H);xx=int(x+5*math.sin(t*.7+p))%W;im[yy:yy+1+k//2,xx:xx+1+k//2]=c[k]
def cont(t,a,T=1.3):return max(0,math.sin(math.pi*(((t-a)/T)%1)))**1.4 if t>=a else 0.
def arr(v,x,y,dx,dy,s=1.,c=GOL):
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=[p,p-u*9*s+w*8*s,p-u*9*s+w*3.2*s,p-u*24*s+w*3.2*s,p-u*24*s-w*3.2*s,p-u*9*s-w*3.2*s,p-u*9*s-w*8*s];q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,True,OL,4);cv2.fillPoly(v,q,c)
def tick(v,x,y,q,c=TEAL,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((8,OL),(4,c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
# ---------------------------------------------------------------- the score: three small locks and how far the head has come
_mini={}
def mini(i,lit):
    k=(i,lit)
    if k not in _mini:
        a,m=LS[i][0];ys,xs=np.nonzero(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=(24,33);a=cv2.resize(a,s,interpolation=cv2.INTER_AREA);m=cv2.resize(m.astype(np.uint8),s,interpolation=0)>0
        if not lit:g=(a@np.array([.3,.59,.11]))[...,None];a=(g*np.array([.40,.44,.62])).astype(np.uint8)
        _mini[k]=(a,m)
    return _mini[k]
def hud(v,t,lit=(),prog=.30,jit=0.,q=1.):
    y=int(lp(-60,24,q));h=46
    if y<-h:return
    a=max(0,y);v[a+3:y+h+3,11:265]=(4,4,12);v[max(0,y-1):y+h+1,7:263]=OL;v[a:y+h,8:262]=(16,22,56);v[max(0,y):max(0,y+2),8:262]=(226,172,64)
    if y<0:return
    for i in range(3):
        on=i in lit;x=13+i*29
        if on and int(t*5)%2==0:v[y+4:y+44,x-2:x+26]=tuple(int(c*.45) for c in LC[i])
        paste(v,mini(i,on),x,y+7)
    x0,x1,yy=112,250,y+30;txt(v,(x0-2,y+7),'HEAD DESCENT',SK,(170,186,236));v[yy-1:yy+9,x0-2:x1+2]=OL;v[yy:yy+8,x0:x1]=(44,54,108);X1=int(lp(x0,x1,cl(prog+jit)));v[yy:yy+8,x0:X1]=(96,206,190) if prog>.4 else (232,150,120);v[yy:yy+2,x0:X1]=(255,226,200) if prog<=.4 else (190,250,236)
    for i in range(8):x=x0+int(i*(x1-x0)/7);v[yy+4:yy+8,min(x,x1-1)]=(150,164,220)
    cv2.circle(v,(X1,yy+4),8,OL,-1);cv2.circle(v,(X1,yy+4),6,(232,162,132),-1);cv2.circle(v,(X1-2,yy+2),2,(255,226,204),-1)
# ---------------------------------------------------------------- anatomy, seen from her right, lying on her back
def contact(kind):
    f=(FF[0] if kind=='far' else NC[0])[1].astype(np.uint8);b=BO[kind][1].astype(np.uint8);n=17 if kind=='far' else 31
    d1=cv2.distanceTransform(1-f,cv2.DIST_L2,3);return ((BO[kind][1])&(d1<n)),d1
CT={k:contact(k) for k in('far','near')}
def glow(im,m,q,t,c=(60,34,22)):
    if q<=0:return
    f=((t*1.1)%1)*330;w=np.exp(-((X-f)/46.)**2)*.7+.45;k=m&(RIM<q*w);im[k]=np.minimum(255,im[k].astype(int)+list(c)).astype(np.uint8)
def far(t,sq=0.,d=0.,tuck=False,red=0.,bg=None,warn=0.):
    im=(BG if bg is None else bg).copy();motes(im,t);c,w=FW[int(round(cl(sq)*5))];paste(im,c);paste(im,BO['far']);o=AX*d*SU['far'];L=FT if tuck else FF
    if red>0:k=CT['far'][0]&(RIM<red);im[k]=(im[k]*.35+np.array([255,60,60])*.65).astype(np.uint8)
    paste(im,L[int(t*2.6)%len(L)],*o);paste(im,w);glow(im,w[1],sq*.8,t)
    if warn>0:
        z=np.exp(-(((X-150)/34)**2+((Y-292)/22)**2))+np.exp(-(((X-196)/30)**2+((Y-190)/24)**2));k=w[1]&(RIM<warn*z*1.8);im[k]=(im[k]*.25+np.array([255,70,50])*.75).astype(np.uint8)
    return im
def near(t,e=-8.,sq=0.,d=0.,cap=None,red=0.,bone=True,fet=True,bg=None):
    im=(BG2 if bg is None else bg).copy();motes(im,t);c,w=NW[int(round(cl(sq)*5))];paste(im,c)
    if bone:paste(im,BO['near'])
    if red>0:k=CT['near'][0]&(RIM<red*np.clip(1.4-CT['near'][1]/26,0,1));im[k]=(im[k]*.35+np.array([255,60,60])*.65).astype(np.uint8)
    o=AX*d*SU['near']+np.array([0,1.2*math.sin(t*2.1)])
    if fet:paste(im,NC[int(round(cap*5))] if cap is not None else NF[int(np.argmin(np.abs(ES-e)))],*o)
    paste(im,w);glow(im,w[1],sq*.8,t);return im
def width(e):
    ks=np.array(sorted(RG));g=lambda j:float(np.interp(e,ks,[RG[k][j] for k in ks]));return g(1),g(2),g(3)
def hoop(im,e,d,c,front=True,dash=False,t=0.,grow=1.,at=None):
    """ring round the widest part of the head, square to the way out"""
    a,b,y=width(e) if at is None else at;m=(a+b)/2;a=m+(a-m)*grow;b=m+(b-m)*grow;p=u2s((a,y),NEAR)+AX*d*SU['near'];q=u2s((b,y),NEAR)+AX*d*SU['near'];n=(p+q)/2;u=(q-p)/2;w=AX*np.hypot(*u)*.26;A=np.linspace(0,np.pi,40) if front else np.linspace(np.pi,2*np.pi,40);P=np.array([n+u*math.cos(s)+w*math.sin(s) for s in A]).round().astype(np.int32)
    if dash:
        for i in range(0,38,4):
            z=[P[i:i+3]];cv2.polylines(im,z,False,OL,5);cv2.polylines(im,z,False,c,2)
        return p,q
    cv2.polylines(im,[P],False,OL,7);cv2.polylines(im,[P],False,c,4);cv2.polylines(im,[P-1],False,tuple(min(255,z+70) for z in c),1);return p,q
def hooped(t,e,sq,d,c,red=0.,grow=1.,ghost=None):
    im=(BG2).copy();motes(im,t);cv,w=NW[int(round(cl(sq)*5))];paste(im,cv);paste(im,BO['near'])
    if red>0:k=CT['near'][0]&(RIM<red*np.clip(1.4-CT['near'][1]/26,0,1));im[k]=(im[k]*.35+np.array([255,60,60])*.65).astype(np.uint8)
    hoop(im,e,d,c,False,grow=grow);paste(im,NF[int(np.argmin(np.abs(ES-e)))],*(AX*d*SU['near']));paste(im,w);P=hoop(im,e,d,c,True,grow=grow)
    if ghost:
        a,b,y=width(28.);a1,b1,y1=width(e);m=(a1+b1)/2;hoop(im,0,d,TEAL,True,True,at=(m-(b-a)/2,m+(b-a)/2,y1));hoop(im,0,d,TEAL,False,True,at=(m-(b-a)/2,m+(b-a)/2,y1))
    return im,P
def strip(v,t,f,y=296,h=54,col=TEAL,tally=0,name='SQUEEZES',x=20,w=230):
    """paper of the contractions: f(time) 0..1"""
    v[y+3:y+h+3,x+3:x+w+3]=(4,4,12);v[y-2:y+h+2,x-2:x+w+2]=OL;p=v[y:y+h,x:x+w];p[:]=(250,240,214);p[::9]=(240,196,176);o=int(t*46)%9
    for i in range(8-o,w,9):p[:,i]=(240,196,176)
    q=np.arange(w-8);T=t-(w-8-q)/46.;yy=y+h-7-(h-22)*np.array([f(z) for z in T]);c=np.stack([x+4+q,yy],1).round().astype(np.int32);cv2.polylines(v,[c],False,(120,20,50),3);cv2.polylines(v,[c],False,(214,44,74),1);cv2.circle(v,tuple(int(z) for z in c[-1]),3,(120,20,50),-1);v[y:y+12,x:x+60]=(16,22,56);txt(v,(x+5,y+2),name,SK,(250,236,206))
    for i in range(tally):a=x+w-20-14*(tally-1-i);cv2.line(v,(a,y+4),(a-2,y+20),OL,4);cv2.line(v,(a,y+4),(a-2,y+20),(214,44,74),2)
# ---------------------------------------------------------------- the door
LY=(118,206,294);NAMES=('POWER','PASSENGER','PASSAGE')
yy_,xx_=np.nonzero(DH);RAY=None
def lightim(t):
    r=np.hypot((X-150)*1.2,Y-240);a=np.arctan2(Y-240,X-150);v=.62+.30*np.exp(-(r/110)**2)+.10*np.sin(a*14+t*1.3)*np.clip(r/140,0,1);return ramp(np.clip(v,0,.99),hx('c8641c e88c30 f8b44c ffd87c fff0b4 fffce8'),.95)
def doorsc(t,sh=0.,op=0.,locks=(1.,1.,1.),opened=(0,0,0),lit=None,rattle=(0,0,0),plates=(1,1,1),torch=None):
    """sh: push from inside 0..1. op: 0..1 open. locks: 0..1 drop in"""
    im=DW.copy();li=lightim(t);k=DH;im[k]=li[k];j=int(round(cl(op)*8));dx=round(2.6*sh*math.sin(t*71));dy=round(1.8*sh*math.cos(t*63));paste(im,DS[j],dx+(2*sh if j==0 else 0),dy)
    if op>0:
        g=np.exp(-((X-190)/90)**2)*np.clip((Y-430)/90,0,1)*op;k=(Y>434)&(RIM<g*.9);im[k]=np.minimum(255,im[k].astype(int)+[110,70,20]).astype(np.uint8);k=~DH&(Y<446)&(RIM<.42*op*np.exp(-((X-242)/36)**2));im[k]=np.minimum(255,im[k].astype(int)+[90,60,16]).astype(np.uint8)
    if sh>.02:
        k=cv2.dilate(DH.astype(np.uint8),np.ones((13,13)))>0;k&=~DH&(RIM<.8*sh);im[k]=np.minimum(255,im[k].astype(int)+[100,64,10]).astype(np.uint8);q=np.random.default_rng(int(t*1.6)+3)
        for i in range(34):x=q.uniform(56,246);y=84+q.uniform(0,1)*20+((t*1.6)%1)*q.uniform(60,300);im[int(y)%H:int(y)%H+2,int(x):int(x)+2]=(206,196,226)
    else:
        for x,y,s,p,kk in MOT[:16]:yy=int((y+t*s*2)%H);im[yy,int(x)]=(170,160,200)
    for i in range(3):
        z=locks[i]
        if z<=0:continue
        y=LY[i];b=-(1-ss(z,0,.75))*46+(4*math.sin(z*26)*(1-z) if z>.7 else 0);
        if plates[i]:
            x0,y0=56,y+4;w=126;im[y0+2:y0+28,x0+3:x0+w+3]=(8,20,26);im[y0-1:y0+26,x0-1:x0+w+1]=OL;on=lit is None or lit==i;c=(246,234,204) if on else (120,130,140);im[y0:y0+25,x0:x0+w]=c;im[y0:y0+2,x0:x0+w]=(255,252,236) if on else (150,160,170);im[y0+23:y0+25,x0:x0+w]=LC[i];txt(im,(x0+w//2,y0+13),NAMES[i],VT(32) if len(NAMES[i])<9 else VT(32),(30,20,44),'mm')
        im[y+8:y+20,186:262]=OL;im[y+9:y+19,187:261]=(112,114,142);im[y+9:y+11,187:261]=(214,220,234)
        for x in(192,254):cv2.circle(im,(x,y+14),2,(40,40,66),-1)
        r=rattle[i]*3*math.sin(t*58+i);a,m=LS[i][min(3,int(round(opened[i]*3)))];dim=None if (lit is None or lit==i) else ((20,24,60),.45);paste(im,(a,m),214-42+dx+r,y+14-66+b+dy,tint=dim)
        if lit==i and int(t*6)%2==0:cv2.ellipse(im,(216,y+16),(40,44),0,0,360,(255,240,190),1)
    if torch is not None:
        r=np.hypot(X-torch[0],Y-torch[1]);k=r>52;dk=np.clip(im*.34+np.array([4,4,20]),0,255).astype(np.uint8);im[k]=dk[k];e=(r<=52)&(RIM<.4);im[e]=np.minimum(255,im[e].astype(int)+[36,32,14]).astype(np.uint8);cv2.circle(im,(int(torch[0]),int(torch[1])),53,(255,236,170),1)
    return im
def pulse(t,L,T=.42):
    for a in L:
        q=t-a
        if 0<=q<T:return (1-q/T)**.8
    return 0.
_bk={}
def biglock(t,i,q):
    """the lock swings in large"""
    if i not in _bk:b=doorsc(0,lit=i);b=cv2.GaussianBlur(cv2.resize(b[LY[i]-60:LY[i]+120,110:214],(W,H),interpolation=cv2.INTER_LINEAR),(9,9),0);_bk[i]=(b*.42+np.array(LC[i])*.10).astype(np.uint8)//10*10
    im=_bk[i].copy();motes(im,t,((255,230,170),(200,170,120),(140,110,90)))
    for k in range(3):
        r=((q*.9+k/3)%1);cv2.circle(im,(150,232),int(90+120*r),LC[i],2 if r<.5 else 1)
    a,m=LBG[i][0];an=9*math.exp(-q*4)*math.sin(q*13);dy=-260*(1-ss(q,-.02,.16));put(im,(a*0+8).astype(np.uint8),m,157,222+dy,1.0,an,.5);put(im,a,m,150,212+dy,1.0,an);f=(q*.55)%1
    k=(np.abs((X-150)+(Y-250)*.6-lp(-260,260,f))<9)&(RIM<.45);mm=im[k];im[k]=np.minimum(255,mm.astype(int)+40).astype(np.uint8);return im
# ---------------------------------------------------------------- her room
_sc={}
def standing(im,who,i,x,y,sc=.70,flip=False):
    key=(who,i,sc,flip)
    if key not in _sc:
        a,m=PP[who][i]
        if flip:a,m=a[:,::-1],m[:,::-1]
        h,w=m.shape;s=(int(w*sc),int(h*sc));b=np.pad(cv2.resize(a,s,interpolation=0),((2,2),(2,2),(0,0)));k=np.pad(cv2.resize(m.astype(np.uint8),s,interpolation=0)>0,2);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;b[o]=OL;_sc[key]=(b,k|o)
    b,k=_sc[key];h,w=k.shape;paste(im,(b,k),x-w/2,y-h)
def scene(t,strain=0.,ppl=()):
    im=PP['wall'].copy();s=1.6*math.sin(t*2)
    for i in range(4):yy=int(120+i*17);im[yy:yy+2,38+(i*29)%100:40+(i*29)%100]=(255,226,140) if int(t*3+i)%3 else (120,70,80)
    k=(np.abs(X-(204-(Y-70)*.18))<(20+(Y-70)*.40))&(Y>72)&(Y<380)&(RIM<.20);im[k]=np.minimum(255,im[k].astype(int)+[40,36,16]).astype(np.uint8)
    for p in ppl:standing(im,*p)
    b=int(round(1+math.sin(t*(7 if strain>.3 else 1.8))));f=PP['bed'][1 if strain>.3 else 0][b];paste(im,f,round(strain*1.2*math.sin(t*47)),0);return im
_fc={}
FB=cv2.resize(PP['wall'][60:320,60:210],(W,H),interpolation=0);FB=(FB*.62).astype(np.uint8)
def face(t,eye=.9,worry=0.,smile=0.,gaze=(0,0),flush=.2,dy0=0,dx=0):
    e=.08 if ((t%2.3)>2.18 and eye>.3) else eye;key=(round(e,1),round(worry,1),round(smile,1),round(gaze[0],1),round(gaze[1],1),flush)
    if key not in _fc:d=PP['face'][0];_fc[key]=paint(d['im'],d['P'],d['face'],e,worry,(key[3],key[4]),1.,0.,smile,0.,flush)
    im=FB.copy();motes(im,t);d=PP['face'][0];s=(_fc[key],d['m']);dy=round(1.5*math.sin(t*1.8))+dy0;o=(np.zeros_like(FB)+np.uint8(OL),cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0);paste(im,o,dx,dy);paste(im,s,dx,dy);im[max(0,H+dy):]=im[max(0,min(H-1,H+dy-1))];return im
def sweat(im,t):
    for x,y,s in((90,116,.7),(224,110,.9),(228,176,.6),(84,176,.8)):
        q=(t*s+x*.01)%1;yy=int(y+26*q);cv2.ellipse(im,(x,yy),(3,5),0,0,360,(40,60,110),-1);cv2.ellipse(im,(x,yy),(2,4),0,0,360,(170,220,250),-1);im[yy-2,x-1]=(255,255,255)
def grip(im,t,x=214,y=446,q=1.):
    """her hand locked round the bed rail"""
    y=y+int(150*(1-q));cv2.rectangle(im,(-2,y-8),(W+2,y+8),OL,-1);cv2.rectangle(im,(-2,y-6),(W+2,y+6),(150,164,196),-1);im[max(0,y-5):y-2]=(236,242,252);a,m=PR['fist'][8 if q>.8 else 5];sc=.62;j=1.3*math.sin(t*53)
    k=put(im,a,m,x+j,y+44,sc,-6);fing=k&(Y<y+13);bar=(np.abs(Y-y)<=8)&k&~(Y<y+13);return im
def bubble(v,x,y,s,q,left=True,big=False):
    if q<=0:return
    f=VT(48) if big else VT(32);w=int((118 if big else 78)*min(1,.6+q*4));h=int((46 if big else 32)*min(1,.6+q*4));j=int(2*math.sin(q*40)*math.exp(-q*4));x+=j;P=np.array([(x+(18 if left else w-18),y+h-4),(x+(8 if left else w-8),y+h+15),(x+(38 if left else w-38),y+h-4)],np.int32)
    v[y+4:y+h+4,x+4:x+w+4]=(6,6,14);v[y-2:y+h+2,x-2:x+w+2]=OL;cv2.polylines(v,[P],True,OL,5);v[y:y+h,x:x+w]=(255,250,232);cv2.fillPoly(v,[P],(255,250,232))
    if q>.08:txt(v,(x+w//2,y+h//2+1),s,f,(214,30,50),'mm')
def ring(v,p,r,t,c=HOT):r=int(r+3*math.sin(t*12));cv2.circle(v,p,r,OL,5);cv2.circle(v,p,r,c,2)
FC=(140,238,1.12)
def z_(t,L,sh=(0,0)):a=keys(t,L);return a[0]+sh[0],a[1]+sh[1],a[2]
sin1=lambda t,a,T:cont(t,a,T)
# ---------------------------------------------------------------- the film
def frame(t):
    c=C;t=float(t);HS=.50
    if t<HS or t>=SLAM:                                                   # the door: something hits it from inside
        if t<HS:q=t+.10;L=[-.02];sh=pulse(q,[.0],.62);dx,dy=shake(q,7)
        else:q=t-SLAM;sh=pulse(t,[SLAM],.62) ;dx,dy=shake(q,9)
        im=doorsc(t if t<HS else t-DUR,sh,0,(0,0,0));v,p=view(im,150+dx,262+dy,1.12 if t>=HS else lp(1.12,1.2,ss(t,0,HS)))
        if t<HS:LB(v,t,-.45,HS+.0,"IT WON'T",'OPEN')
    elif t<c['push']:                                                     # her room
        a=HS;v,p=view(scene(t,1.,(('mid',2,122,384,.66),)),*z_(t,[(a,(140,280,1.14)),(c['push'],(132,286,1.26))]));LB(v,t,a+.02,c['push']-.04,"SHE'S",'FULLY OPEN',None,GRN)
    elif t<c['head']:                                                     # everything she's got
        a=c['push'];s=cont(t,a-.1,.9);im=face(t,.08,1.,-.8,(0,0),.9,dx=round(1.6*math.sin(t*57)*s),dy0=round(-6*s));sweat(im,t);grip(im,t,q=ss(t,a-.05,a+.14),y=404);v,p=view(im,*z_(t,[(a,(150,236,1.12)),(c['head'],(150,246,1.24))]));LB(v,t,a+.04,c['head']-.04,'PUSHING WITH',"ALL SHE'S GOT",None,RED,24)
    elif t<c['what']:                                                     # the head has not moved
        a=c['head'];s=cont(t,a+.05,.62);d=.16*s;v,p=view(far(t,s,d,red=.8*s),*z_(t,[(a,(140,236,1.12)),(c['what'],(166,256,1.42))]));hud(v,t,(),.30,.05*s,ss(t,a-.05,a+.15));LB(v,t,a+.04,c['what']-.04,'BUT THE HEAD',"HASN'T MOVED",p(*(b2s((-.02,.118),FAR)+[0,24])),RED)
    elif t<c['first']:                                                    # the door, then three locks
        a=c['what'];b=c['three'];L=[a+.1,a+.72];sh=pulse(t,L,.5);T=[b+.12,b+.42,b+.72];z=[cl((t-x)/.22) for x in T];dx,dy=shake(min([t-x for x in L+[x+.13 for x in T] if t>=x] or [-1]),5)
        im=doorsc(t,sh,0,z,plates=(0,0,0));v,p=view(im,*z_(t,[(a,(150,262,1.12)),(b,(150,256,1.18)),(b+.3,(160,250,1.24)),(c['first'],(164,248,1.30))],(dx,dy)));LB(v,t,a+.05,b-.04,"WHAT'S HOLDING",'THE DOOR?',None,GOLD,366);LB(v,t,b+.06,c['first']-.05,'THREE LOCKS','',None,GOLD)
    elif t<c['womb']:
        a=c['first'];v,p=view(biglock(t,0,t-a),150,250,1.12+.06*(t-a));hud(v,t,(0,));LB(v,t,a+.10,c['womb']-.05,'LOCK 1','POWER')
    elif t<c['second']:                                                   # power
        a=c['womb'];b=c['strong'];T=.92;f=lambda q:cont(q,a+.1-9*T,T);s=f(t);im=far(t,s,.12*s);v,p=view(im,*z_(t,[(a,(140,250,1.12)),(b,(146,262,1.18)),(c['second'],(150,268,1.12))]))
        for x,y,dx,dy in((40,120,.6,.7),(100,98,.2,1),(20,196,1,-.1),(70,278,.4,-1),(158,134,-.4,1)):arr(v,*p(x+dx*12*s,y+dy*12*s),dx,dy,.8+.35*s,(255,196,84))
        hud(v,t,(0,),.30,.04*s);strip(v,t,f,y=300,h=50);LB(v,t,a+.04,b-.05,'THE WOMB HAS','TO SQUEEZE');LB(v,t,b,c['second']-.05,'STRONG','AND OFTEN',None,GOLD)
    elif t<c['fits']:
        a=c['second'];v,p=view(biglock(t,1,t-a),150,250,1.12+.06*(t-a));hud(v,t,(1,));LB(v,t,a+.10,c['fits']-.05,'LOCK 2','THE PASSENGER',None,GOLD)
    elif t<c['this']:                                                     # tucked chin fits
        a=c['fits'];b=c['tuck'];d=lp(0,.34,ss(t,b+.2,c['this']));im,P=hooped(t,28,.2,d,TEAL,grow=lp(1.35,1.,ss(t,a+.1,a+.5)));v,p=view(im,*z_(t,[(a,(150,250,1.14)),(b,(148,238,1.30)),(c['this'],(156,258,1.16))]));hud(v,t,(1,),.30+.25*ss(t,b+.2,c['this']))
        if t>b:x,y=p(*(u2s((.60,-.42),NEAR)+AX*d*SU['near']));arr(v,x-2,y-18-5*abs(math.sin(t*8)),-.5,1,.9,TEAL)
        tick(v,222,96,(t-b-.5)/.12,TEAL,1.5);LB(v,t,a+.04,b-.04,'A BABY','FITS BEST',None,GRN);LB(v,t,b,c['this']-.05,'WITH HIS CHIN','TUCKED IN',None,GRN)
    elif t<c['chin']:                                                     # this one looks at the ceiling
        a=c['this'];b=c['ceil'];im=far(t,.1);k=ss(t,a+.05,a+.35);fx,fy=u2s((.95,-1.25),FAR)
        im[0:84]=(58,74,136);im[82:85]=OL;im[78:82]=(150,170,224);im[40:42]=(34,46,96);
        for x in range(-6,300,42):im[0:78,max(0,x):max(0,x+1)]=(34,46,96)
        cv2.ellipse(im,(238,86),(26,9),0,0,360,OL,-1);cv2.ellipse(im,(238,85),(23,7),0,0,360,(255,250,214),-1)
        u=np.array([238-fx,92-fy]);n=np.array([-u[1],u[0]])/np.hypot(*u);S_=((X-fx)*u[0]+(Y-fy)*u[1])/(u@u);D_=np.abs((X-fx)*n[0]+(Y-fy)*n[1]);m=(S_>0)&(S_<k)&(D_<3+22*S_)&(RIM<.42);im[m]=np.minimum(255,im[m].astype(int)+[120,100,40]).astype(np.uint8)
        for i in range(5):
            s=(i/5+t*.5)%1
            if s<k:q=np.array([fx,fy])+u*s;cv2.circle(im,(int(q[0]),int(q[1])),2,(255,240,170),-1)
        v,p=view(im,*z_(t,[(a,(164,246,1.18)),(b,(164,240,1.14)),(c['chin'],(170,240,1.28))]));LB(v,t,a+.04,b-.04,'THIS ONE','IS FACING',None,GOLD);LB(v,t,b,c['chin']-.05,'THE CEILING','',None,GOLD)
    elif t<c['third']:                                                    # chin up, wider ring, stuck
        a=c['chin'];b=c['wider'];e=lp(28,-8,ss(t,a+.02,b+.10));s=cont(t,b+.45,.66) if t>b+.45 else 0;g=1+.03*math.sin(t*9)*(t>b);im,P=hooped(t,e,s,.10*s,HOT if t>b else GOL,red=.85*ss(t,b+.3,b+.5)*(.5+.5*s),grow=g,ghost=t>b);v,p=view(im,*z_(t,[(a,(150,232,1.22)),(b,(150,250,1.28)),(c['third'],(150,254,1.16))]));hud(v,t,(1,),.30,.04*s)
        if t<b:x,y=p(*u2s((.62,-.86),NEAR));arr(v,x-6,y-34-6*abs(math.sin(t*9)),.35,-1,1.1,HOT)
        else:
            for q,sd in((P[0],-1),(P[1],1)):n=np.array(P[1])-np.array(P[0]);n=n/np.hypot(*n)*sd;x,y=p(*(np.array(q)+n*(26+5*math.sin(t*9))));arr(v,x,y,n[0],n[1],.9,HOT)
        LB(v,t,a+.02,b-.04,'CHIN UP','');LB(v,t,b,c['third']-.05,'A WIDER PART','HAS TO FIT')
    elif t<c['bones']:
        a=c['third'];v,p=view(biglock(t,2,t-a),150,250,1.12+.06*(t-a));hud(v,t,(2,));LB(v,t,a+.10,c['bones']-.05,'LOCK 3','THE PASSAGE',None,BLU)
    elif t<c['shout']:                                                    # the real pelvis turns
        a=c['bones'];b=c['room'];q=ss(t,a-.05,b+.10);i=int(round(q*13));im=BG2.copy();motes(im,t);f,m,h=PE[i];oy=104+round(2*math.sin(t*2));o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,(f*0+np.uint8(OL),o),0,oy);sh=im[oy+8:oy+308];sh[:]=sh
        if t>b-.25:
            k=ss(t,b-.25,b+.1);u=.55+.45*math.sin(t*5);H_=np.zeros((H,W),bool);H_[oy:oy+300]=h;r=np.hypot(X-150,(Y-oy-150)*1.1);g=ramp(np.clip(.95-r/110+.12*np.sin(r/5-t*9),0,.99),hx('0c3a5c 14708c 28a8b0 6cdcd0 c0fae8 ffffff'),.95);z=H_&(RIM<k);im[z]=g[z]
        paste(im,(f,m),0,oy);v,p=view(im,*z_(t,[(a,(150,250,1.12)),(b,(150,256,1.14)),(c['shout'],(150,262,1.34))]));hud(v,t,(2,));LB(v,t,a+.04,b-.04,'THE BONES','OF HER PELVIS',None,GOLD);LB(v,t,b,c['shout']-.05,'AND THE ROOM','INSIDE THEM',None,BLU)
    elif t<c['key']:                                                      # everyone shouts
        a=c['shout'];b=c['harder'];im=scene(t,1.,(('mid',1 if int(t*4)%2 else 2,120,384,.66),('doc',2 if int(t*4+.5)%2 else 3,262,392,.72)));dx,dy=shake((t-a)%.5,2.5);v,p=view(im,*z_(t,[(a,(150,266,1.12)),(b,(146,270,1.16)),(c['key'],(142,272,1.22))],(dx,dy)));hud(v,t,(0,),.30,.03*abs(math.sin(t*6)))
        bubble(v,30,92,'PUSH!',t-a-.12,True);bubble(v,172,86,'PUSH!',t-a-.42,False)
        if t>b-.05:B=card(v,t-b+.05,'PUSH','HARDER!',136);cross(v,t-c['but'],*B)
        LB(v,t,a+.05,b+.1,'EVERYONE','IS SHOUTING');LB(v,t,b+.12,c['key']-.04,'"PUSH HARDER"','')
    elif t<c['count']:                                                    # one key, one lock
        a=c['key'];b=c['one'];q=ss(t,a+.02,a+.34);o=ss(t,a+.38,a+.50);r=1. if t>b+.12 else 0.;im=doorsc(t,.0,0,(1,1,1),(o,0,0),None,(0,r,r),(0,1,1));K=PR['key'];tw=ss(t,a+.32,a+.42);y=LY[0]+30;kk=(K[...,:3],K[...,3]>0)
        put(im,(kk[0]*0+10).astype(np.uint8),kk[1],lp(-90,146,q)+4,y+6,1.,-20*tw,.5);put(im,*kk,lp(-90,146,q),y,1.,-20*tw)
        v,p=view(im,*z_(t,[(a,(156,210,1.24)),(b,(156,214,1.24)),(c['count'],(160,240,1.18))]));LB(v,t,a+.04,b-.03,"THAT'S ONE KEY",'',None,GRN,26);LB(v,t,b,c['count']-.05,'FOR ONE LOCK','',None,RED,26)
        if t>b+.12:
            for i in(1,2):ring(v,p(216,LY[i]+18),36,t)
    elif t<c['exam']:                                                     # a hand on the covered belly counts
        a=c['count'];T=.62;f=lambda q:cont(q,a+.02,T);s=f(t);im=PR['belly'].copy();ha,hm=PR['rub'];y=292-7*s;put(im,(ha*0+36).astype(np.uint8),hm,184,y+14+3*s,.9,0,.45);put(im,ha,hm,172,y,.9*(1+.02*s));v,p=view(im,*z_(t,[(a,(150,250,1.14)),(c['exam'],(150,256,1.22))]))
        strip(v,t,lambda q:f(q) if q>a else 0.,y=84,h=64,tally=min(3,int((t-a)/T+.35)));hud(v,t,(0,));LB(v,t,a+.04,c['exam']-.04,'COUNT','THE SQUEEZES',None,GOLD)
    elif t<c['face']:                                                     # then examine
        a=c['exam'];im=(PP['wall']*.55).astype(np.uint8);im=cv2.resize(im[60:320,140:290],(W,H),interpolation=0);motes(im,t);q=ss(t,a-.02,a+.2);g=PR['glove'][1 if t>a+.3 else 0];put(im,(g[0]*0+6).astype(np.uint8),g[1],160,lp(560,292,q)+8,1.05,0,.5);put(im,*g,152,lp(560,284,q)+3*math.sin(t*5),1.05,3*math.sin(t*4));v,p=view(im,*z_(t,[(a,(150,256,1.12)),(c['face'],(150,250,1.2))]));hud(v,t,(1,2));LB(v,t,a+.04,c['face']-.04,'EXAMINE HER','',None,GRN)
    elif t<c['low']:                                                      # which way is he facing
        a=c['face'];im=near(t);v,p=view(im,*z_(t,[(a,(150,236,1.16)),(c['low'],(150,232,1.30))]));x0,y0=p(*u2s((-.05,-1.38),NEAR));w=.55*math.exp(-(t-a)*2.6)*math.sin((t-a)*11);th=math.radians(ANG)-0+w;u=np.array([math.cos(th),-math.sin(th)]);R=62
        cv2.circle(v,(x0,y0),R+4,OL,3);cv2.circle(v,(x0,y0),R+4,GOL,1)
        for i in range(12):b=i*math.pi/6;cv2.line(v,(int(x0+math.cos(b)*(R-2)),int(y0+math.sin(b)*(R-2))),(int(x0+math.cos(b)*(R+4)),int(y0+math.sin(b)*(R+4))),GOL,2)
        arr(v,x0+u[0]*(R+22),y0+u[1]*(R+22),u[0],u[1],1.7,GOL);hud(v,t,(1,));LB(v,t,a+.04,c['low']-.04,'WHICH WAY','IS HE FACING?',None,GOLD)
    elif t<c['scalp']:                                                    # how low is he
        a=c['low'];im=near(t);v,p=view(im,*z_(t,[(a,(156,256,1.18)),(c['scalp'],(164,264,1.26))]));k=ss(t,a,a+.3);n=np.array([AX[1],-AX[0]])
        for i in range(-1,4):                                             # levels across the way out
            m=np.array(u2s((-.05,-2.15),NEAR))+AX*(i*20);L=62*k;P,Q=p(*(m-n*L)),p(*(m+n*L));cc=HOT if i==0 else (130,190,240)
            for w,c2 in((4,OL),(2,cc)):
                for j in range(0,10):
                    if j%2==0 or i==0:s0,s1=j/10,(j+1)/10;cv2.line(v,(int(lp(P[0],Q[0],s0)),int(lp(P[1],Q[1],s0))),(int(lp(P[0],Q[0],s1)),int(lp(P[1],Q[1],s1))),c2,w)
        m=np.array(u2s((-.05,-2.15),NEAR));b=5*abs(math.sin(t*7));x,y=p(*(m+n*74));arr(v,x-AX[0]*0+b,y,-n[0],-n[1],1.,HOT);hud(v,t,(1,2));LB(v,t,a+.04,c['scalp']-.04,'HOW LOW','IS HE?',None,BLU)
    elif t<c['weak']:                                                     # is his scalp swelling
        a=c['scalp'];k=ss(t,a+.15,a+.95);im=near(t,cap=k);q=u2s((-.20,-2.28),NEAR);v,p=view(im,*z_(t,[(a,(160,262,1.25)),(a+.5,(184,286,1.7)),(c['weak'],(186,288,1.8))]));x,y=p(*q);ring(v,(x,y),50,t);hud(v,t,(1,2));LB(v,t,a+.04,c['weak']-.04,'IS HIS SCALP','SWELLING?')
    elif t<c['sen']:                                                      # weak squeezes
        a=c['weak'];f=lambda q:.26*cont(q,a-.4-13,1.3);s=f(t);v,p=view(far(t,s,.02*s),*z_(t,[(a,(140,250,1.18)),(c['sen'],(144,258,1.12))]));hud(v,t,(0,));strip(v,t,f,y=300,h=50);LB(v,t,a+.04,c['sen']-.04,'WEAK SQUEEZES?','',None,GOLD)
    elif t<c['strong2']:                                                  # a senior may start the drip
        a=c['sen'];b=c['oxy']+.10
        if t<b:v,p=view(dripsc(t,a),*z_(t,[(a,(150,250,1.14)),(b,(150,262,1.22))]));hud(v,t,(0,));LB(v,t,a+.04,c['strong2']-.04,'A SENIOR MAY','START OXYTOCIN',None,GRN)
        else:
            q=ss(t,b+.05,c['strong2']-.1);f=lambda z:(.3+.7*ss(z,b,b+.4))*cont(z,b-.1,.55);s=f(t);d=.62*q;v,p=view(far(t,s,d),*z_(t,[(b,(150,256,1.12)),(c['strong2'],(180,268,1.24))]));hud(v,t,(0,),.30+.40*q);x,y=p(*(u2s((-.1,-2.2),FAR)+AX*(d*SU['far']+16)));arr(v,x,y,*AX,1.1,TEAL);LB(v,t,a+.04,c['strong2']-.04,'A SENIOR MAY','START OXYTOCIN',None,GRN)
    elif t<c['more']:                                                     # strong and still stuck
        a=c['strong2'];b=c['stuck'];f=lambda q:cont(q,a-6.2,.62);s=f(t);v,p=view(far(t,s,.12*s,red=.9*s),*z_(t,[(a,(140,252,1.12)),(b,(150,258,1.2)),(c['more'],(166,262,1.36))]));hud(v,t,(1,2) if t>b else (0,),.30,.05*s);strip(v,t,f,y=300,h=50);LB(v,t,a+.04,b-.03,'STRONG SQUEEZES','');LB(v,t,b,c['more']-.04,'STILL STUCK?','')
        if t<b+.3:tick(v,60+0,100,(t-a-.3)/.12,TEAL,1.2)
    elif t<c['wall']:                                                     # more oxytocin: no
        a=c['more'];b=c['dang'];v,p=view(dripsc(t,a-1),*z_(t,[(a,(150,240,1.14)),(c['wall'],(150,232,1.28))]));hud(v,t,(1,2));B=card(v,t-a-.12,'MORE','OXYTOCIN',220);cross(v,t-b,*B);LB(v,t,a+.04,b-.03,'THEN MORE','OXYTOCIN');LB(v,t,b,c['wall']-.05,'IS DANGEROUS','')
        if t>b and int(t*6)%2:edge(v,(236,40,60))
    elif t<c['tear']:                                                     # driven against a wall
        a=c['wall'];s=cont(t,a+.05,.46);dx,dy=shake((t-a-.18)%.46,5) if t>a+.18 else(0,0);im=near(t,sq=s,d=.13*s,cap=.6+.4*ss(t,a,c['tear']),red=.5+.5*s);v,p=view(im,*z_(t,[(a,(150,256,1.18)),(c['tear'],(166,270,1.36))],(dx,dy)));x,y=p(*u2s((-.1,-.6),NEAR));arr(v,x+AX[0]*20*s,y+AX[1]*20*s,*AX,2.2,HOT);hud(v,t,(1,2),.30,.05*s);LB(v,t,a+.04,c['tear']-.04,'IT DRIVES HIM','AGAINST A WALL')
    elif t<c['call']:                                                     # the womb can tear
        a=c['tear'];s=.6+.4*cont(t,a,.5);w=.55+.45*math.sin((t-a)*13);v,p=view(far(t,s,.10,red=.7,warn=.5+.5*w),*z_(t,[(a,(140,250,1.18)),(c['call'],(150,256,1.40))]));hud(v,t,(1,2));LB(v,t,a+.04,c['call']-.04,'THE WOMB','CAN TEAR')
        if int(t*6)%2:edge(v,(236,40,60))
    elif t<c['help']:                                                     # the phone
        a=c['call'];q=ss(t,a+.05,a+.34);im=cv2.resize((PP['wall'][232:384,100:188]),(W,H),interpolation=0);im=(im*.75).astype(np.uint8)
        for i in range(3):
            r=((t-a)*1.3+i/3)%1;cv2.circle(im,(150,190),int(60+150*r),(255,170,120),3 if r<.5 else 1)
        a_=PR['phone'][int(round(q*3))];s=(a_[...,:3],a_[...,3]>0);jx=2*math.sin(t*70)*(1-q);paste(im,(s[0]*0+8,s[1]),9+jx,-22+10,al=.5);paste(im,s,jx,-30);v,p=view(im,*z_(t,[(a,(150,244,1.14)),(c['help'],(150,236,1.26))]));LB(v,t,a+.04,c['help']-.04,'CALL THE','SENIOR NOW')
    elif t<c['cs']:                                                       # the senior arrives
        a=c['help'];q=ss(t,a-.1,a+.75);x=lp(350,232,q);bob=-2*abs(math.sin((t-a)*11))*(1-q);v,p=view(scene(t,.0,(('mid',4,122,384,.66),('doc',5 if q<.95 else 3,x,392+bob,.74))),*z_(t,[(a,(160,270,1.14)),(c['cs'],(168,264,1.26))]));LB(v,t,a+.04,c['cs']-.04,'HE MAY NEED','HELP TO COME OUT',None,GRN)
    elif t<c['never']:                                                    # sometimes theatre
        a=c['cs'];im=PR['thea'].copy();q=ss(t,a+.1,a+.45);b=PR['baby'][int(round(1+math.sin(t*2.2)))];y=lp(240,14,q)+2*math.sin(t*2);paste(im,(b[0]*0+8,b[1]),6,y+8,al=.4);paste(im,b,0,y);v,p=view(im,*z_(t,[(a,(150,232,1.12)),(c['never'],(150,250,1.24))]));LB(v,t,a+.04,c['never']-.04,'SOMETIMES A','CAESAREAN',None,GRN)
    elif t<c['nobody']:                                                   # she was never pushing badly
        a=c['never'];k=ss(t,a+.1,a+.6);im=face(t,lp(.6,.75,k),.2*(1-k),lp(.2,.85,k),(.05,lp(0,-.10,k)),.3,-2);b=PR['baby'][int(round(1+math.sin(t*2.0)))];put(im,(b[0]*0+10).astype(np.uint8),b[1],150,436,.76,24,.4);put(im,b[0],b[1],144,430+math.sin(t*2),.82,24);v,p=view(im,*z_(t,[(a,(150,246,1.12)),(c['nobody'],(150,240,1.2))]));LB(v,t,a+.04,c['nobody']-.04,'SHE WAS NEVER','PUSHING BADLY',None,GRN,24)
    else:                                                                 # nobody had checked the locks
        a=c['nobody'];b=c['locks'];O=[ss(t,b+.02+i*.13,b+.12+i*.13) for i in range(3)];e=b+.52;op=ss(t,e,e+.30)*(1-ss(t,SLAM-.13,SLAM));gone=[1-ss(t,e-.10,e+.04)]*3
        tor=None if t>b else (216,lp(LY[0],LY[2],ss(t,a+.02,b-.04))+16);z=[1. if g>.5 else 0. for g in gone];dy=[0,0,0]
        im=doorsc(t,0,op,z,O,None,(0,0,0),(1,1,1),tor)
        if z[0]==0 and t<e+.5:
            for i in range(3):
                q=t-e+.03;s=LS[i][3];y=LY[i]+14-66+900*q*q
                if y<H:put(im,s[0],s[1],214+(-1)**i*60*q,y+58,1.,(-1)**i*160*q)
        v,p=view(im,*z_(t,[(a,(168,236,1.32)),(b,(166,250,1.26)),(e,(156,258,1.18)),(SLAM,(150,262,1.12))]));LB(v,t,a+.04,b-.03,'NOBODY HAD','',None,GOLD);LB(v,t,b,SLAM-.05,'CHECKED','THE LOCKS',None,GOLD)
    return cuts(v,t,C,[HS,'push','head','what','first','womb','second','fits','this','chin','third','bones','shout','key','count','exam','face','low','scalp','weak','sen',C['oxy']+.10,'strong2','more','wall','tear','call','help','cs','never','nobody'])
DB=cv2.resize(PP['wall'][20:280,30:180],(W,H),interpolation=0);DB=(DB*.60).astype(np.uint8)
def dripsc(t,a):
    im=DB.copy();motes(im,t);s=PR['drip'];paste(im,(s[0]*0+6,s[1]),7,30+8,al=.5);paste(im,s,0,30);im[30+133:30+205,106:195]=(248,250,252);im[30+133:30+139,106:195]=(58,130,200);txt(im,(150,30+160),'OXYTOCIN',SK,(20,40,96),'mm');im[30+176:30+178,114:186]=im[30+186:30+188,114:172]=(150,164,196);q=((t-a)*2.4)%1;y=30+306+34*q*q;_b(im,150,y,4,hx('163454 28587c 4484a4 74b0c4 b0dce0 f2ffff'),(8,30,50))
    for i in range(4):yy=int(410+((t*70+i*30)%110));im[yy:yy+6,149:152]=(250,255,255)
    return im
if __name__=='__main__': main('threelocks',frame,DUR,sys.argv)
