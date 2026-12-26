import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/openchart');import facepe as FP,facea as FA
BR='/home/claude/px/vid/openchart/'
C,DUR=cues('openchart',dict(fine=('hes fine',0,-.06),smil=('hes even',0,-.05),do=('do you',0,-.08),chart=('the chart',0,-.08),nob=('and nobody',0,-.05),small=('a small',0,-.08),noh=('no harm',0,-.05),now=('now watch',0,-.08),n1=('nobody checks',0,-.05),n2=('nobody asks',0,-.08),tom=('and tomorrow',0,-.06),ano=('another tired',0,-.06),pick=('picks up',0,-.06),fn=('and fine',0,-.07),isnt=('isnt the',0,-.04),so=('so look',0,-.10),exam=('examine him',0,-.08),call=('call your',0,-.08),sit=('then sit',0,-.08),plain=('use plain',0,-.04),hap=('this is',0,-.10),could=('this is',1,-.08),wat=('this is',2,-.08),sorry=('and im',0,-.02),write=('then write',0,-.10),rep=('and report',0,-.06),trap=('so the hospital',0,-.04),fix=('fix the',0,-.02),blame=('and not',0,-.05),wi=('what if',0,-.08),reach=('before it',0,-.02),still=('still report',0,-.10),ask=('then ask',0,-.07),hes=('hes still',0,-.08),only=('only now',0,-.10),reason=('has a',0,-.10)),tail=1.0)
c=C
def pk(n):
    p=BR+'a/'+n+'.pkl';return pickle.load(open(p if os.path.exists(p) else BR+'a/'+n+'_t.pkl','rb'))
HK,BA,EX,SI,SE,ST_,PO,BO,FC,HN,IN,PD=[pk(n) for n in('hook','back','exam','sit','sen','std','pop','box','face','hand','in','pad')]
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,90))[:H,:720];INK=(14,8,20)
MARI=(244,184,72);REDI=(196,30,44)
def stamp(im,s,x,y,sc=1.,al=1.,fl=False,rot=0.,out=0,piv=None,mul=None,ocol=INK,sy=1.):
    a,m=(s['im'],s['m']) if isinstance(s,dict) else s
    if fl:a,m=a[:,::-1],m[:,::-1]
    h,w=m.shape;px,py=(w/2,h/2) if piv is None else piv
    A=cv2.getRotationMatrix2D((px,py),rot,sc);A[0,2]+=x-px;A[1,2]+=y-py
    if sy!=1:A[1]*=sy;A[1,2]+=y*(1-sy)
    S=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,S,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,S,flags=0)
    if out==2:
        q=cv2.dilate(mm,np.ones((7,7),np.uint8));im[cv2.dilate(q,np.ones((3,3),np.uint8))>0]=INK;im[q>0]=np.clip(np.array((250,243,226))*(1 if mul is None else np.array(mul)),0,255)
    elif out:im[cv2.dilate(mm,np.ones((3,3),np.uint8))>0]=ocol
    mm=mm>0
    if al<1:mm&=TL[:im.shape[0],:im.shape[1]]<al
    if mul is not None:aa=np.clip(aa*np.array(mul),0,255).astype(np.uint8)
    im[mm]=aa[mm];return mm
def mulwarp(im,tex,quad,only=None):
    """ink on lit paper: the paper keeps its own light"""
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));a=cv2.warpPerspective(tex,A,(im.shape[1],im.shape[0]),flags=0,borderValue=(255,255,255));m=a.sum(-1)<735
    if only is not None:m&=only
    im[m]=(im[m]*(a[m]/255.)).astype(np.uint8)
def motes(im,t,col=(255,236,180),n=14,box=(0,0,300,520)):
    x0,y0,x1,y1=box
    for i in range(n):x=int(x0+(i*47+9*math.sin(t*.7+i)+t*6)%(x1-x0));y=int(y0+(i*83-t*9)%(y1-y0));im[y,x]=col
def glow(im,x,y,r,col,k):
    g=np.clip(1-np.hypot(X-x,Y-y)/r,0,1);q=TL[:H,:W]<g*k;im[q]=np.clip(im[q].astype(int)+col,0,255)
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def page(w=200,h=284):return np.full((h,w,3),255,np.uint8)
# ---------------------------------------------------------------- trust and the five steps
TK=[(0,1.),(.30,1.),(1.3,.86),(c['do'],.80),(c['chart'],.76),(c['small'],.60),(c['now'],.54),(c['n1'],.50),(c['n2'],.36),(c['tom'],.24),(c['fn'],.16),(c['so'],.07),(c['so']+.7,.22),(c['call'],.32),(c['sit'],.40),(c['hap'],.48),(c['sorry'],.62),(c['write'],.76),(c['rep'],.82),(c['wi'],.88),(c['hes'],.92),(c['reason'],.94),(c['reason']+.5,1.),(DUR,1.)]
def trust(t):return float(np.interp(t,[a for a,_ in TK],[b for _,b in TK]))
def hud(v,t):
    k=trust(t);n=k*10;x,y,w,h=12,27,140,32;col=(60,214,150) if k>.62 else (250,190,60) if k>.33 else (240,74,84);v[y+3:y+h+3,x+3:x+w+3]=(6,4,10);v[y-1:y+h+1,x-1:x+w+1]=INK;v[y:y+h,x:x+w]=(26,20,46);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+3),'TRUST',VT(32),(238,232,246))
    for i in range(10):
        a=x+76+i*6;f=n-i;v[y+8:y+25,a:a+5]=(54,46,80)
        if f>=1:v[y+8:y+25,a:a+5]=col
        elif f>0:z=int(17*f);v[y+25-z:y+25,a:a+5]=col
    if t<c['now'] and t>.30 or c['n1']<t<c['so']:    # crumbs fall off the end of the bar
        for i in range(4):
            p=(t*1.3+i*.27)%1;a=int(x+76+n*6+3*math.sin(i*9+t));b=int(y+25+26*p*p);v[b:b+2,a:a+2]=col if p<.7 else tuple(int(q*.6) for q in col)
STP=['exam','call','sit','write','rep']
def steps(v,t):
    if not c['so']+.3<t<c['wi']:return
    q=ss(t,c['so']+.3,c['so']+.55)
    for i,s in enumerate(STP):
        x=158+i*20;y=int(lp(-24,27,cl(q*1.4-i*.08)));on=t>=c[s];p=t-c[s];b=int(3*max(0,1-p*4)) if on else 0;x0,y0,x1,y1=x-b,y-b,x+18+b,y+18+b
        if y<2:continue
        v[y0+2:y1+2,x0+2:x1+2]=(6,4,10);v[y0-1:y1+1,x0-1:x1+1]=INK;v[y0:y1,x0:x1]=(40,190,140) if on else (54,46,80);k=(250,252,244) if on else (120,110,150);X0,Y0=x+9,y+9
        if i==0:cv2.ellipse(v,(X0,Y0-3),(4,5),0,0,180,k,1);cv2.line(v,(X0,Y0+2),(X0,Y0+5),k,1);cv2.circle(v,(X0+3,Y0+5),2,k,-1)
        if i==1:cv2.rectangle(v,(X0-3,Y0-6),(X0+3,Y0+6),k,1);v[Y0+4,X0]=k;cv2.line(v,(X0-1,Y0-4),(X0+1,Y0-4),k,1)
        if i==2:cv2.rectangle(v,(X0-6,Y0-5),(X0+6,Y0+2),k,-1);cv2.line(v,(X0-3,Y0+3),(X0-5,Y0+6),k,2)
        if i==3:cv2.line(v,(X0-4,Y0+4),(X0+4,Y0-4),k,2);cv2.line(v,(X0-6,Y0+6),(X0+6,Y0+6),k,1)
        if i==4:cv2.line(v,(X0-4,Y0-6),(X0-4,Y0+6),k,1);cv2.fillPoly(v,[np.array([(X0-3,Y0-6),(X0+6,Y0-3),(X0-3,Y0+1)])],k)
# ---------------------------------------------------------------- the ward, the chart
KK=[0,.35,.7,1,1.35,1.7,2,2.35,2.7,3];
if len(HK['k'])==4:KK=[0,1,2,3]
WR=page();DO=page()
txt(WR,(100,70),'WRONG',VT(48),(200,16,36),'mm');txt(DO,(100,70),'DOSE',VT(48),(200,16,36),'mm')
WR=cv2.resize(WR[30:110,40:160],(200,150),interpolation=0);DO=cv2.resize(DO[30:110,40:160],(200,150),interpolation=0)
def pageon(tx,ln=True):
    a=page()
    a[34:184]=tx
    for i in range(3):a[204+i*24:208+i*24,24:176-(i*37)%60]=(150,150,196)
    return a
WR,DO=pageon(WR),pageon(DO)
def wardk(k,t,alt=None):
    s=HK['k'][int(np.argmin([abs(k-a) for a in KK]))] if alt is None else alt;im=s['im'].copy();k=KK[int(np.argmin([abs(k-a) for a in KK]))] if alt is None else 0
    if k<.8:mulwarp(im,DO,s['q'][0]);mulwarp(im,WR,s['q'][1])
    motes(im,t);return im
OK0=(152,268,1.12)
def hook(t):
    if t<.24:k=0
    elif t<.38:k=ss(t,.24,.36)*1.
    elif t<.46:k=1
    else:k=1+2*ss(t,.46,.92)
    return wardk(k,t,HK['ko'][1] if 'ko' in HK and 1.12<t<1.24 else None) if k==0 or not 1.12<t<1.24 else wardk(3,t)
# ---------------------------------------------------------------- faces
FA.PAL['B']['IR']=hx('140804 30180c 522c16 7a4822 a06a34 c49254 e4be84')
MN={k:FA.Man('head',k) for k in 'BA'}
def reshirt(M,pal):
    im=M.im.astype(int);s=(im[...,2]>im[...,0]+6)&(M.Y<716)|((M.Y<668)&(im[...,0]>im[...,2]+60)&False);
    if M.who=='A':s=(M.Y<655+1150*np.abs(M.X/1000)**1.35*1.0+0*M.X)&M.m
    l=(M.im@np.array([.3,.59,.11]))/255.;q=ramp1(np.clip(l*1.0+.02,0,.99),pal);M.im[s]=q[s]
def ramp1(v,p):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(v*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
reshirt(MN['B'],hx('0e2a40 18405a 265a76 387692 5092ac 6eacc2 90c4d4 b2d8e2 d2eaf0'));reshirt(MN['A'],hx('02201a 08362c 0e4e40 166856 22846c 389e84 58b69c 82ccb4 aee0ce'))
def bgw(x0,y0,dk,zz=2):a=HK['k'][-1]['im'][y0:y0+H//zz,x0:x0+W//zz];return np.clip(cv2.resize(cv2.blur(a,(5,5)),(W,H),interpolation=0)*np.array(dk),0,255).astype(np.uint8)
BG1=bgw(40,20,(.80,.82,.84));BG2=bgw(130,60,(.62,.64,.78))
_yy=np.clip(1-((X-150)/178)**4-((Y-330)/214)**4,0,1);PIL_=ramp(np.clip(.30+.55*_yy**.5-.10*(X/300)+.03*np.sin(X*.11+Y*.07),0,.99),hx('5a4a5a 7c6a74 a08e90 c0aeaa d8c8be eaded0 f6eee0'),.9);PIM=_yy>0
def his(t,who='B',bg=None,x=0,y=0,sc=1.,al=0,**k):
    im=(BG1 if bg is None else bg).copy()
    if who=='B':
        e=cv2.dilate(PIM.astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[PIM]=PIL_[PIM]
    M_=MN[who]
    if ((t+.6)%2.6)<.12:k['open']=(.04,.04)
    k={a:(tuple(round(z*12)/12 for z in b) if isinstance(b,tuple) else round(b*12)/12) for a,b in k.items()};f=M_.face(**k);f=(f*np.array((.93,.86,.84))).astype(np.uint8) if who=='B' else (f*np.array((.86,.80,.84))).astype(np.uint8);stamp(im,(f,M_.m),150+x,262+y,sc,out=1,rot=al);return im
def her(t,q=0.,x=0,y=0,bg=None,rot=0.,**k):
    im=(BG2 if bg is None else bg).copy();i=int(np.argmin([abs(q-a) for a in(0,.35,.7,1.)]));i=min(i,len(FC)-1);f=FC[i]
    if ((t+.9)%2.9)<.12:k['o']=.05
    a=FP.paint(f['im'],f['P'],f['face'],**k)
    if q>.05:
        P=f['P'];u=(P[...,0]+.0075)/.0215;v=P[...,1]-.6985;h=np.clip(1-np.abs(u)**2.4,0,1)**.7;m=f['face']&(P[...,2]>-.04)&(np.abs(u)<1);o=m&(v<.0014*h)&(v>-.0125*q*h);a[o]=(58,12,22);tt=o&(v>-.0040*h)&(np.abs(u)<.80);a[tt]=(244,236,224);l=m&(v<=-.0125*q*h)&(v>-(.0125*q+.0072)*h);a[l]=(a[l]*.4+np.array([196,84,84])*.6).astype(np.uint8)
    b=1.4*math.sin(t*2.2);stamp(im,(a,f['m']),150+x,268+y+b,1.,out=1,rot=rot);return im
def talk(t):return (.35,.7,0,.35,.7,.35)[int(t*9)%6]
# ---------------------------------------------------------------- the pop-up ward in the chart
LW=dict(eve=(1.,.62,.16),night=(0.,1.0,.0),dawn=(0,.45,.62),day=(.12,0,1.0))
mixw=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b))
def lit(o,w):return np.clip(o['l']*float(w[0])+o['n']*float(w[1])+o['d']*float(w[2]),0,255).astype(np.uint8)
def tint(w,warm=1.):return np.clip(np.array((1.05,.86,.62))*w[0]*.62*warm+np.array((.46,.54,.92))*w[1]*.86+np.array((.98,.96,.94))*w[2],0,1.12)
def skytex(d,t):
    """d 0 night .. 1 morning"""
    h,w=110,100;yy,xx=np.mgrid[0:h,0:w];u=yy/h;n=ramp(np.clip(.08+.6*u,0,.99),hx('060a24 0c1440 16225c 24367c 3a4e98'),.9) if h<=H else None;m=ramp(np.clip(.95-.85*u,0,.99)[::-1]*0+np.clip(.10+.85*u,0,.99),hx('58a8dc 86c4e6 b8dcea f0e2c0 fccc88 f8a86a'),.9);r=np.random.default_rng(4);a=n.copy();s=r.random((h,w))<.018;a[s]=(236,240,255)
    p=((t-c['n1'])*.22);cv2.circle(a,(int(16+60*p),int(36-18*math.sin(math.pi*cl(p)))),11,(250,244,214),-1);cv2.circle(a,(int(12+60*p),int(33-18*math.sin(math.pi*cl(p)))),3,(226,214,176),-1)
    b=m.copy();sy=int(lp(120,56,d));cv2.circle(b,(56,sy),15,(255,238,150),-1);k=np.tile(B8+.5,(15,14))[:h,:w]<d;a[k]=b[k];return a
for q_ in('bed','bedz'):ST_[q_]['m'][462:]=False
_bb=np.argwhere(ST_['bed']['m']);_b0,_b1=_bb.min(0),_bb.max(0);DOC=ST_['doc'];_db=np.argwhere(DOC['m']);_d1=_db.max(0);DPV=(float(_db[:,1].mean()),float(_d1[0]))
SHB=np.zeros((H,W),np.uint8)
def shade(im,m,dx,dy):
    A=np.float32([[1,-.55,dx],[0,.35,dy]]);return m
def standee(im,s,piv,x,y,sc,k,w,warm=1.):
    """paper cut-out on its foot; k = how far it has folded up"""
    if k<.06:return
    sh=np.zeros((H,W),np.uint8);A=np.float32([[sc,-.42*sc*k,x-piv[0]*sc+.42*sc*k*piv[1]],[0,.10*sc*k,y-piv[1]*.10*sc*k]]);sh=cv2.warpAffine(s['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[sh]=(im[sh]*.62).astype(np.uint8)
    stamp(im,s,x,y,sc,out=2,piv=piv,mul=tint(w,warm),sy=k)
OPK=[0,.12,.28,.46,.64,.80,.92,1.] if len(PO['open'])>4 else [0,.5,1.]
def pop(t,k=1.,w=LW['eve'],trap=0,fix=False,day=0.,bed=True,sleep=False,doc=None,extra=None):
    i=int(np.argmin([abs(k-a) for a in OPK]));o=PO['fix'] if fix else PO['trap'][min(len(PO['trap'])-1,{100:0,70:1,35:2}[trap])] if trap else PO['open'][i];im=lit(o,w)
    if OPK[i]>.9:
        z=im.copy();h,ww=110,100;A=cv2.getPerspectiveTransform(np.float32([(0,0),(ww,0),(ww,h),(0,h)]),np.float32(PO['win']));a=cv2.warpPerspective(skytex(day,t),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);q=o['sky'];im[q]=a[q]
    kk=ss(OPK[i],.3,1.)
    if bed:bx,by=PO['bed'];standee(im,ST_['bedz' if sleep else 'bed'],((_b0[1]+_b1[1])/2,float(_b1[0])),bx+2,by+20,.41,kk,w)
    if doc is not None:
        x,y,clip,al=doc;h0=im.copy();standee(im,DOC,DPV,x,y,.36,1.,w)
        if clip is not None:im[int(clip):]=h0[int(clip):]
    if w[0]>.2 and OPK[i]>.9:x,y=PO['lamp'];glow(im,x,y+8,60,(60,44,10),.7*w[0])
    motes(im,t,(255,240,200) if w[1]<.7 else (150,170,240),12);return im
# ---------------------------------------------------------------- the two boxes
def btex(ch,col):
    a=np.full((250,170,3),255,np.uint8);txt(a,(85,76),ch,VT(48),col,'mm');b=a[52:102,60:110].copy();a[:]=255;a[58:158,35:135]=cv2.resize(b,(100,100),interpolation=0)
    cv2.rectangle(a,(26,34),(144,40),(150,156,190),-1);cv2.rectangle(a,(26,48),(108,53),(176,182,208),-1);return a
TA,TB,TBo=btex('A',(24,70,150)),btex('B',(24,70,150)),btex('B',(208,70,10))
def boxes(t,w,lift=None,fix=False,hand=None,claw=2):
    """lift=(dx,dy) of box B out of its place"""
    o=BO['fix'] if fix else BO['two'] if lift is None else BO['one'];im=lit(o,w);mulwarp(im,TA,BO['qa2' if fix else 'qa']);
    if lift is None:mulwarp(im,TBo if fix else TB,BO['qb2' if fix else 'qb'])
    else:
        dx,dy=lift;b=lit(BO['b'],w);mulwarp(b,TB,BO['qb']);m=BO['b']['m'];kk=1-min(.55,abs(dy)/220);cx0,cy0=(BO['qb'][2][0]+BO['qb'][3][0])/2+14,BO['qb'][3][1]-6;sh=((X-cx0-dx*.5)/(74*kk+18))**2+((Y-cy0)/(15*kk+3))**2<1;im[sh]=(im[sh]*.6).astype(np.uint8);stamp(im,(b,m),W/2+dx,H/2+dy,1.)
    if hand is not None:
        x,y=hand;stamp(im,HN['claw'][min(claw,len(HN['claw'])-1)],x,y,.98,out=1,piv=(118,300),mul=tint(w)*1.0)
    motes(im,t,(190,200,250) if w[1]>.6 else (255,250,230));return im
QB=np.array(BO['qb']).mean(0);QT=(float((BO['qb'][0][0]+BO['qb'][1][0])/2),float(BO['qb'][0][1]))
# ---------------------------------------------------------------- inside him
INB=ramp(np.clip(.16+.10*noise(H,W,20,3)+.42*np.exp(-(((X-150)**2+(Y-250)**2)/(2*130.**2))),0,.99),hx('08061a 100c2e 1c1646 2a2262 3a3280'),.9)
def inside(t):
    im=INB.copy();g=IN['g'];stamp(im,(( g['im']*.86).astype(np.uint8),g['m']),150,260,1.,out=1,ocol=(120,200,236));p=(t*1.25)%1;b=1+.035*math.sin(math.pi*cl(p/.35))
    r=IN['b'];im[r['m']]=r['im'][r['m']];h=r['heart'];hx_,hy_=IN['heart'];A=cv2.getRotationMatrix2D((hx_,hy_),0,b);a=cv2.warpAffine(r['im'],A,(W,H),flags=0);m=cv2.warpAffine(h.astype(np.uint8),A,(W,H),flags=0)>0;im[m]=a[m]
    for j,P in enumerate(IN['P']):
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(2,int(L[-1]/13))
        for i in range(n):
            s=((i/n+t*36/L[-1]*(.8+.4*p))%1)*L[-1];x=np.interp(s,L,P[:,0])+1.6*math.sin(i*7+j);y=np.interp(s,L,P[:,1])
            cv2.circle(im,(int(x),int(y)),4,INK,-1);cv2.circle(im,(int(x),int(y)),3,(255,190,50),-1);im[int(y)-1,int(x)-1]=(255,250,210)
    return im
# ---------------------------------------------------------------- chart pages close, a pen
def pen(im,x,y):
    h=HN['pen'];gx,gy=x+42,y-56;cv2.line(im,(int(x-4),int(y+12)),(int(gx+6),int(gy+16)),(60,70,90),5);cv2.line(im,(int(x),int(y)),(int(gx+34),int(gy-46)),INK,9);cv2.line(im,(int(x)+5,int(y)-7),(int(gx+34),int(gy-46)),(40,70,180),6);cv2.line(im,(int(x)+4,int(y)-8),(int(gx+32),int(gy-46)),(140,170,250),1);cv2.line(im,(int(x),int(y)),(int(x)+6,int(y)-8),(240,206,120),4);stamp(im,h,gx,gy,.62,rot=16,out=1,piv=(64,153))
def ptp(q,x,y,w=200,h=284):M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));v=M_@np.array([x,y,1.]);return v[0]/v[2],v[1]/v[2]
def poly(a,P,k,col,w):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];e=d[-1]*cl(k);n=int((d<=e).sum());Q=[*P[:n]];q=(np.interp(e,d,P[:,0]),np.interp(e,d,P[:,1]));Q.append(np.array(q));cv2.polylines(a,[np.round(np.array(Q)).astype(np.int32)],False,col,w);return q
BLUI=(24,50,150)
def draw(a,t,L):
    """L: (start, dur, points, colour, width). returns the pen tip"""
    tip=None
    for s,d,P,col,w in L:
        if t>=s:tip=poly(a,P,(t-s)/d,col,w)
    return tip
box_=lambda x,y,w,h:[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
def happened(t):
    s=c['hap'];im=PD['L']['im'].copy();a=page()
    for x,ch in((22,'A'),(112,'B')):
        k=(t-s-(.0 if ch=='A' else .10))/.12
        if k>.0:poly(a,box_(x,60,66,100),k,BLUI,4)
        if k>.8:cv2.rectangle(a,(x+3,132),(x+63,146),(90,140,220),-1);txt(a,(x+33,96),ch,VT(48),BLUI,'mm')
    tip=draw(a,t,[(s+.26,.26,[(145+48*math.cos(q),112+66*math.sin(q)) for q in np.linspace(-1.4,5.1,40)],(206,20,40),5),(s+.56,.14,[(145,186),(145,214),(145,236)],(206,20,40),5),(s+.70,.08,[(130,222),(145,240),(160,222)],(206,20,40),5)])
    mulwarp(im,a,PD['L']['q']);tip=tip or (60+(t-s)*200,110);x,y=ptp(PD['L']['q'],*tip);pen(im,x,y);motes(im,t);return im
def watching(t):
    s=c['wat'];im=PD['R']['im'].copy();a=page();e=[(28+144*u,104-46*math.sin(math.pi*u)) for u in np.linspace(0,1,24)];f=[(172-144*u,104+46*math.sin(math.pi*u)) for u in np.linspace(0,1,24)]
    tip=draw(a,t,[(s-.05,.22,e+f,BLUI,5),(s+.20,.14,[(100+24*math.cos(q),104+24*math.sin(q)) for q in np.linspace(0,6.4,30)],BLUI,5)])
    if t>s+.34:cv2.circle(a,(100+int(5*math.sin((t-s)*7)),104),11,(20,24,60),-1)
    tip=draw(a,t,[(s+.40,.50,[(16,216),(56,216),(66,204),(76,216),(86,216),(94,184),(104,244),(114,216),(136,216),(148,206),(158,216),(186,216)],(16,140,96),5)]) or tip
    mulwarp(im,a,PD['R']['q']);tip=tip or (30,104);x,y=ptp(PD['R']['q'],*tip);pen(im,x,y);motes(im,t);return im
def scrib(a,x0,y0,w,k,seed,h=8):
    r=np.random.default_rng(seed);n=int(w/3);p=[(x0+i*3,y0+h*math.sin(i*1.25+r.uniform(-.5,.5))*r.uniform(.35,1)) for i in range(n)];m=max(0,int(n*cl(k)))
    if m>1:cv2.polylines(a,[np.array(p[:m]).astype(np.int32)],False,BLUI,3)
    return p[max(0,min(n-1,m))]
def notes(t):
    s=c['write'];im=PD['R']['im'].copy();a=page();cv2.line(a,(20,44),(180,44),(206,20,40),3);txt(a,(100,24),'NOTES',VT(48),(206,20,40),'mm')
    for i in range(5):cv2.line(a,(16,92+i*42),(184,92+i*42),(186,190,220),2)
    tip=(18,84)
    for i in range(4):
        k=(t-s-.02-i*.26)/.24
        if k>0:tip=scrib(a,18,82+i*42,(160,150,164,90)[i],k,3+i)
    mulwarp(im,a,PD['R']['q']);x,y=ptp(PD['R']['q'],*tip);pen(im,x,y);motes(im,t);return im
# ---------------------------------------------------------------- senior on the phone
def _av():
    a=SE['k'][0]['im'];return a[130:210,20:100].copy()
AV=cv2.resize(_av(),(108,108),interpolation=0);_ay,_ax=np.mgrid[0:108,0:108];AVM=np.hypot(_ax-54,_ay-54)<52
def phone(t):
    s=c['call'];im=BG1.copy();q=ss(t,s-.02,s+.18);y0=int(lp(330,56,q)+2.0*math.sin(t*70)*(((t-s)%.34)<.2));x0,x1=66,234;y1=y0+330
    for i in range(3):
        p=((t-s)*1.5+i/3)%1;R=int(100+90*p);
        if q>.9:cv2.ellipse(im,(150,y0+140),(R,R),0,0,360,(255,226,150) if p<.6 else (190,160,110),2)
    def rr(a,b,e,f,col,r=14):cv2.rectangle(im,(a+r,b),(e-r,f),col,-1);cv2.rectangle(im,(a,b+r),(e,f-r),col,-1);[cv2.circle(im,(u,v),r,col,-1) for u in(a+r,e-r) for v in(b+r,f-r)]
    rr(x0-7,y0-7,x1+7,y1+7,INK,18);rr(x0-5,y0-5,x1+5,y1+5,(92,88,120),17);rr(x0,y0,x1,y1,(20,18,40),12);sc=ramp(np.clip(.15+.6*(Y-y0)/330.,0,.99),hx('1a3a56 1e5a6c 22786e 3a9a78'),.9);m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(x0+7,max(0,y0+14)),(x1-7,min(H-1,y1-14)),1,-1);im[m>0]=sc[m>0]
    if y0+150<H:
        cv2.circle(im,(150,y0+92),57,(250,244,226),-1);z=im[y0+38:y0+146,96:204];z[AVM[:z.shape[0]]]=AV[:z.shape[0]][AVM[:z.shape[0]]]
        txt(im,(150,y0+178),'SENIOR',VT(48),(255,255,244),'mm');txt(im,(150,y0+210),'CALLING'+'.'*(1+int(t*6)%3),VT(32),(190,240,214),'mm')
        for x,col in((108,(222,58,66)),(192,(48,190,110))):cv2.circle(im,(x,y0+266),21,INK,-1);cv2.circle(im,(x,y0+266),19,col,-1);cv2.ellipse(im,(x,y0+270),(10,7),0,180,360,(255,255,255),4)
    return im
# ---------------------------------------------------------------- the report goes in the box
FORM=page(150,190);FORM[:]=(250,244,228);cv2.rectangle(FORM,(0,0),(149,34),(200,40,54),-1);txt(FORM,(75,16),'REPORT',VT(48),(255,248,236),'mm')
for x_,ch_ in((20,'A'),(86,'B')):cv2.rectangle(FORM,(x_,50),(x_+44,112),(24,50,150),3);txt(FORM,(x_+22,74),ch_,VT(32),(24,50,150),'mm');cv2.rectangle(FORM,(x_+3,94),(x_+41,104),(90,140,220),-1)
for i_ in range(4):cv2.rectangle(FORM,(20,128+i_*14),(130-(i_*31)%40,132+i_*14),(150,150,190),-1)
FM=np.ones(FORM.shape[:2],bool)
_n2=noise(H,W,9,11)
def slot(t,s,back=0.):
    im=BG2.copy();q=(t-s);y=lp(60,196,ss(q,0,.22)) if q<.30 else lp(196,452,ss(q,.30,.72));rot=lp(-16,0,ss(q,0,.26));d=1.5*math.sin(t*9);stamp(im,(FORM,FM),150,y+d,1.12,rot=rot,out=1)
    x0,x1,y0=34,266,300;b=(X>x0)&(X<x1)&(Y>y0);v=np.clip(.62-.34*(X-x0)/(x1-x0)+.10*np.clip(1-(Y-y0)/12,0,1)*2-.10*(Y-y0)/200+.02*_n2,0,.99);im[(X>x0-3)&(X<x1+3)&(Y>y0-3)]=INK;im[b]=ramp(v,hx('4a1c04 7a340a a85412 d07c1e eca438 fcc868 ffe8a8'),.9)[b]
    e=(X>x0+20)&(X<x1-20)&(Y>y0+6)&(Y<y0+20);im[e]=(20,10,16);im[(X>x0+20)&(X<x1-20)&(Y>=y0+20)&(Y<y0+23)]=(255,236,170);
    # the paper is seen above the lip only: behind it the box front covers it
    z=(X>x0+20)&(X<x1-20)&(Y>y0+6)&(Y<y0+13);w=(np.abs(X-150)<84)&z;im[w&(q<.72)]=(214,206,190)
    fx,fy=222,y0+78;cv2.circle(im,(fx,fy),30,INK,-1);cv2.circle(im,(fx,fy),28,(255,246,226),-1);k=ss(q,.60,.74)
    P=[(fx-13,fy+1),(fx-4,fy+11),(fx+14,fy-10)];cv2.polylines(im,[np.array(P).astype(np.int32)],False,(24,160,110) if k>.5 else (200,190,190),6)
    motes(im,t);return im
# ---------------------------------------------------------------- senior and doctor
QM=cv2.resize(ST_['bed']['im'][215:275,0:80],(80,60),interpolation=0)
def senior(t):
    q=t-c['ask'];tk=int(t*8)%2;a=SE['k'];s=a[(1 if tk else 0)] if q<.9 else a[-1 if tk else 0];s=a[0] if len(a)==1 else (a[0] if (q<.9 and not tk) else a[2] if False else s);im=s['im'].copy();k=ss(q,.12,.32)
    if k>.05:
        x,y=172,116;cv2.circle(im,(208,170),int(5*k),INK,-1);cv2.circle(im,(208,170),int(4*k),(250,244,228),-1);cv2.circle(im,(200,158),int(9*k),INK,-1);cv2.circle(im,(200,158),int(7*k),(250,244,228),-1)
        for r,col in((3,INK),(0,(250,244,228))):cv2.ellipse(im,(x,y),(int((66+r)*k),int((42+r)*k)),0,0,360,col,-1)
        if k>.95:z=np.argwhere(ST_['bed']['m'][215:275,0:80]);im[y-32+z[:,0],x-60+z[:,1]]=QM[z[:,0],z[:,1]];txt(im,(x+40,y-2+int(2*math.sin(t*6))),'?',VT(48),(206,20,40),'mm')
    motes(im,t);return im
def ring(v,p,r,t,col=(60,230,170)):
    r=max(1,r+2.5*math.sin(t*11));cv2.circle(v,(int(p[0]),int(p[1])),int(r),INK,5);cv2.circle(v,(int(p[0]),int(p[1])),int(r),col,2)
def vhs(v,t):
    o=int(t*240)%VH
    for y in(o,(o+190)%VH):
        v[y:y+9]=np.roll(v[y:y+9],7,1);v[y:y+2]=np.minimum(255,v[y:y+2].astype(int)+60)
    for i in range(2):x=196+i*26;q=[np.array([(x+22,92),(x,108),(x+22,124)])];cv2.polylines(v,q,True,INK,5);cv2.fillPoly(v,q,(250,244,226))
    return v
def pointers(im,t):
    a=c['blame'];k=ss(t,a,a+.22)*(1-ss(t,a+.72,a+1.15));hx0,hy0=PO['hole'][:,0].mean(),PO['hole'][:,1].mean();h=HN['point'];tip=h['J'][2][-1]
    if k<.03:return
    for fl,x,y,r in((False,-30,-58,-8),(True,32,-70,10),(False,-34,-14,10)):
        p=(tip[0],tip[1]) if not fl else (420-tip[0],tip[1]);w=4*math.sin(t*13+x);stamp(im,h,hx0+x+(-1 if not fl else 1)*(170*(1-k)-w),hy0+y,.34,fl=fl,rot=r,out=1,piv=p)
# ---------------------------------------------------------------- the film
CUT=['fine','do','chart','small','now','n2','tom','ano','pick','fn','so','exam','call','sit','hap','could','wat','sorry','write','rep','trap','wi','still','ask','hes','only']
HP=(74,248)
def frame(t):
    if t<c['fine']:
        v,p=view(hook(t),*keys(t,[(0,OK0),(.26,OK0),(c['fine'],(152,272,1.2))]));lb(v,t,.02,c['fine']-.02,'YOU GAVE HIM THE','WRONG DOSE')
    elif t<c['do']:
        a=c['fine'];k=ss(t,c['smil']-.1,c['smil']+.35);v,p=view(his(t,smile=.5+1.1*k,mouth=.30*k,gaze=(2.2,.6),brow=(.1*k,.1*k)),*keys(t,[(a,(150,296,1.12)),(c['do'],(150,312,1.24))]));lb(v,t,a+.02,c['smil'],"HE'S FINE",'',None,GRN);lb(v,t,c['smil'],c['do']-.02,"HE'S EVEN",'SMILING AT YOU',None,GRN)
    elif t<c['chart']:
        a=c['do'];v,p=view(her(t,worry=1.,gaze=(-.24*math.sin((t-a)*7),.02)),*keys(t,[(a,(150,238,1.14)),(c['chart'],(150,232,1.28))]));lb(v,t,a+.02,c['chart']-.02,'DO YOU TELL HIM?')
    elif t<c['small']:
        a=c['chart'];s=BA['k'][1] if len(BA['k'])>1 and ((t-a+.2)%1.7)<.13 else BA['k'][0];im=np.clip(s['im']*np.array((1.26,1.24,1.2)),0,255).astype(np.uint8);motes(im,t);v,p=view(im,*keys(t,[(a,(110,330,1.62)),(c['nob']-.1,(112,322,1.55)),(c['nob']+.7,(158,268,1.12)),(c['small'],(170,250,1.26))]));lb(v,t,a+.02,c['nob'],'THE CHART IS','IN YOUR HAND',None,RED,70);lb(v,t,c['nob'],c['small']-.02,'NOBODY ELSE','HAS NOTICED',None,RED,366)
    elif t<c['now']:
        a=c['small'];q=t-a;im=her(t,x=10,y=8,worry=.8,gaze=(-.34,.12),rot=-2);k=ss(q,.05,.3);x,y=70,lp(280,206,k)+3*math.sin(t*4)
        for i in range(3):
            p=(t*1.6+i/3)%1;R=int(10+34*p);cv2.ellipse(im,(int(x),int(y)),(R,R),0,-60,60,(255,236,190) if p<.6 else (200,170,140),2)
        cv2.rectangle(im,(int(x-26*k),int(y-15*k)),(int(x+16*k),int(y+13*k)),INK,-1);cv2.rectangle(im,(int(x-24*k),int(y-13*k)),(int(x+14*k),int(y+11*k)),(250,244,226),-1)
        for i in range(3):cv2.circle(im,(int(x-16+i*11),int(y-1+2*math.sin(t*12-i))),2,(120,40,60),-1)
        v,p=view(im,*keys(t,[(a,(140,250,1.14)),(c['now'],(136,246,1.24))]));lb(v,t,a+.02,c['noh'],'A SMALL VOICE','SAYS...',None,GOLD)
        if t>c['noh']-.02:card(v,t-c['noh']+.02,'NO HARM,','SAY NOTHING',330)
    elif t<c['n2']:
        a=c['now'];k=ss(t,a+.08,a+.72);n=ss(t,c['n1']+.16,c['n1']+.42);w=mixw(LW['eve'],LW['night'],n);v,p=view(pop(t,k,w,sleep=t>c['n1']+.8),*keys(t,[(a,(150,268,1.12)),(a+.7,(150,262,1.12)),(c['n1'],(136,250,1.22)),(c['n2'],(122,262,1.5))]));lb(v,t,a+.02,c['n1'],'NOW WATCH WHAT','SILENCE DOES');lb(v,t,c['n1'],c['n2']-.02,'NOBODY CHECKS','ON HIM TONIGHT',None,BLU)
    elif t<c['tom']:
        a=c['n2'];im=boxes(t,(.0,1.25,.10));k=ss(t,a+.9,a+1.2);v,p=view(im,*keys(t,[(a,(140,280,1.12)),(c['tom'],(150,296,1.24))]))
        if k>0:
            for q in(np.array(BO['qa']).mean(0),QB):x,y=p(q[0],q[1]-18);ring(v,(x,y),36*k,t,GOLD)
        lb(v,t,a+.02,c['tom']-.02,'NOBODY ASKS WHY','TWO LOOK THE SAME',None,BLU,392 if False else 366)
    elif t<c['ano']:
        a=c['tom'];d=ss(t,a+.05,a+.62);v,p=view(pop(t,1.,mixw(LW['night'],LW['dawn'],d),day=d,sleep=True),*keys(t,[(a,(170,210,1.35)),(c['ano'],(190,196,1.6))]));lb(v,t,a+.02,c['ano']-.02,'AND TOMORROW...','',None,GOLD)
    elif t<c['pick']:
        a=c['ano'];q=t-a;v,p=view(his(t,'A',BG2,open=(.52+.08*math.sin(q*5),)*2,worry=.6,brow=(-.2,-.2),y=-20+4*ss(q,.3,.8),al=-3*ss(q,.3,.8),gaze=(0,-1.8)),*keys(t,[(a,(150,250,1.12)),(c['pick'],(150,256,1.2))]));lb(v,t,a+.02,c['pick']-.02,'ANOTHER TIRED','DOCTOR',None,GOLD)
    elif t<c['fn']:
        a=c['pick'];q=t-a;g=ss(q,.02,.24);u=ss(q,.34,.95);dx,dy=-6*u,-104*u;x,y=QT[0]-2,QT[1]+20;im=boxes(t,(.05,.1,.95),None if u<=0 else (dx,dy),hand=(x+dx+30*(1-g),y+dy-190*(1-g)),claw=0 if g<.6 else 1 if g<.95 else 2);v,p=view(im,*keys(t,[(a,(168,280,1.12)),(c['fn'],(182,250,1.24))]));lb(v,t,a+.02,c['fn']-.02,'PICKS UP','THE WRONG ONE')
    elif t<c['so']:
        a=c['fn'];v,p=view(inside(t),*keys(t,[(a,(150,190,1.12)),(c['isnt'],(152,262,1.3)),(c['so'],(156,282,1.42))]));lb(v,t,a+.02,c['isnt'],'FINE RIGHT NOW','',None,GOLD);lb(v,t,c['isnt'],c['so']-.02,"ISN'T THE SAME",'AS SAFE')
        if t>c['isnt']-.05:q=t-c['isnt']+.05;b=card(v,q,'NO HARM,','SAY NOTHING',72);cross(v,q-.30,*b)
    elif t<c['exam']:
        a=c['so'];k=3*(1-ss(t,a+.06,a+.72));im=wardk(k,t);v,p=view(im,*keys(t,[(a,(150,264,1.12)),(a+.7,(150,268,1.14)),(c['exam'],(120,262,1.3))]))
        if t<a+.74:v=vhs(v,t)
        lb(v,t,a+.02,c['exam']-.02,'LOOK AFTER HIM','FIRST',None,GRN)
    elif t<c['call']:
        a=c['exam'];s=EX['k'][int((t-a)*3)%len(EX['k'])];im=s['im'].copy();motes(im,t);v,p=view(im,*keys(t,[(a,(140,270,1.18)),(c['call'],(140,266,1.34))]));x,y=p(*s['pt']);q=((t-a)*1.4)%1;cv2.circle(v,(x,y),int(8+30*q),(255,250,220) if q<.7 else (170,200,200),2);lb(v,t,a+.02,c['call']-.02,'EXAMINE HIM','',None,GRN)
    elif t<c['sit']:v,p=view(phone(t),150,262,1.12);lb(v,t,c['call']+.02,c['sit']-.02,'CALL YOUR SENIOR','',None,GRN)
    elif t<c['hap']:
        a=c['sit'];v,p=view(sitk(t,0 if t<a+.5 else talkf(t)),*keys(t,[(a,(150,268,1.14)),(c['plain'],(150,272,1.2)),(c['hap'],(166,282,1.3))]));lb(v,t,a+.02,c['plain'],'THEN SIT DOWN','BESIDE HIM',None,GRN);lb(v,t,c['plain'],c['hap']-.02,'USE PLAIN WORDS','',None,GRN)
    elif t<c['could']:v,p=view(happened(t),*keys(t,[(c['hap'],(150,250,1.12)),(c['could'],(152,254,1.18))]));lb(v,t,c['hap']+.02,c['could']-.02,'THIS IS','WHAT HAPPENED',None,GRN)
    elif t<c['wat']:
        a=c['could'];v,p=view(his(t,smile=.0,worry=.9,gaze=(2.2,.3)),*keys(t,[(a,(150,300,1.14)),(c['wat'],(150,312,1.24))]));lb(v,t,a+.02,c['wat']-.02,'WHAT IT COULD DO','',None,GRN)
    elif t<c['sorry']:v,p=view(watching(t),*keys(t,[(c['wat'],(150,250,1.12)),(c['sorry'],(150,254,1.18))]));lb(v,t,c['wat']+.02,c['sorry']-.02,"WHAT WE'RE",'WATCHING FOR',None,GRN)
    elif t<c['write']:
        a=c['sorry'];q=.0 if t>c['sorry']+.55 else talk(t)*.5;v,p=view(her(t,q,worry=.55,smile=.22,gaze=(-.12,.0),rot=-1.5),*keys(t,[(a,(150,240,1.2)),(c['write'],(150,236,1.32))]));lb(v,t,a+.02,c['write']-.02,"AND I'M SORRY",'',None,GRN)
    elif t<c['rep']:v,p=view(notes(t),*keys(t,[(c['write'],(150,250,1.12)),(c['rep'],(154,262,1.24))]));lb(v,t,c['write']+.02,c['rep']-.02,'WRITE IT','IN HIS NOTES',None,GRN)
    elif t<c['trap']:v,p=view(slot(t,c['rep']),150,262,1.12);lb(v,t,c['rep']+.02,c['trap']-.02,'REPORT IT','',None,GRN)
    elif t<c['wi']:
        a=c['trap'];f=c['fix'];HQ=PO['hole'];hx0,hy0=HQ[:,0].mean(),HQ[:,1].mean();up=ss(t,a+.25,f-.02);st=100 if t<f-.10 else 70 if t<f-.04 else 35 if t<f+.03 else 0;y=hy0+lp(52,6,up);im=pop(t,1.,LW['day'],trap=st,fix=st==0,day=1.,doc=(hx0,y,HQ[2:,1].mean()-3 if up<.9 else None,1.));q=t-f-.03
        x,y_=PO['tab']
        if 0<q<.45:
            for i in range(12):an=-math.pi*.62+i*math.pi/13;r0,r1=26+36*q,32+60*q;cv2.line(im,(int(x+22+r0*math.cos(an)),int(y_+r0*math.sin(an))),(int(x+22+r1*math.cos(an)),int(y_+r1*math.sin(an))),(255,206,90),2)
        pointers(im,t);v,p=view(im,*keys(t,[(a,(196,300,1.45)),(f-.05,(196,292,1.45)),(f+.4,(204,284,1.5)),(c['blame'],(196,304,1.42)),(c['wi'],(186,304,1.28))]));lb(v,t,a+.02,c['blame'],'FIX THE TRAP','',None,GRN);lb(v,t,c['blame'],c['wi']-.02,'NOT JUST BLAME','WHO FELL IN',None,GRN)
    elif t<c['still']:
        a=c['wi'];r=c['reach'];u=ss(t,a-.2,a+.55)*(1-ss(t,r+.12,r+.62));dx,dy=-34*u,-92*u;x,y=QT[0]-2,QT[1]+20;aw=ss(t,r+.66,r+.86);im=boxes(t,(.10,0,1.),None if u<=.01 else (dx,dy),hand=(x+dx+30*aw,y+dy-200*aw),claw=2 if aw<.1 else 0);v,p=view(im,*keys(t,[(a,(160,240,1.16)),(r+.1,(160,236,1.24)),(c['still'],(164,274,1.14))]))
        if a+.42<t<r+.7:q=p(QB[0]+dx,QB[1]+dy-16);ring(v,q,44,t)
        lb(v,t,a+.02,c['still']-.02,'WHAT IF YOU','CAUGHT IT FIRST?',None,GOLD)
    elif t<c['ask']:v,p=view(slot(t,c['still']),150,262,1.12);lb(v,t,c['still']+.02,c['ask']-.02,'STILL REPORT IT','',None,GRN)
    elif t<c['hes']:a=c['ask'];v,p=view(senior(t),*keys(t,[(a,(150,236,1.12)),(c['hes'],(150,236,1.18))]));lb(v,t,a+.02,c['hes']-.02,'ASK YOUR SENIOR:','SHOULD HE KNOW?',None,GOLD)
    elif t<c['only']:a=c['hes'];v,p=view(his(t,smile=1.2+.5*ss(t,a,a+.4),mouth=.18+.16*ss(t,a,a+.4),gaze=(2.2,.6),brow=(.1,.1)),*keys(t,[(a,(150,300,1.14)),(c['only'],(150,312,1.24))]));lb(v,t,a+.02,c['only']-.02,"HE'S STILL",'SMILING',None,GRN)
    else:
        a=c['only'];alt=None
        if 'ks' in HK and t<DUR-.22:alt=HK['ks'][1] if .5<t-a<.62 else HK['ks'][0]
        v,p=view(wardk(0,t,alt),*keys(t,[(a,(140,268,1.2)),(DUR-.75,(150,268,1.16)),(DUR-.06,OK0)]));lb(v,t,a+.02,c['reason'],'ONLY NOW...','',None,GRN);lb(v,t,c['reason'],DUR-.04,'HE HAS A REASON','TO TRUST YOU',None,GRN)
    v=cuts(v,t,C,CUT);hud(v,t);steps(v,t);return v
def talkf(t):return (1,2,0,1,2,1)[int(t*9)%6]
def sitk(t,i):
    s=SI['k'][min(i,len(SI['k'])-1)];im=s['im'].copy();motes(im,t)
    if t>c['plain']-.3:
        k=ss(t,c['plain']-.3,c['plain'])
        a=page()
        for j in range(4):cv2.rectangle(a,(30,60+j*44),(30+int((140-(j*37)%50)*k),70+j*44),(110,120,190),-1)
        mulwarp(im,a,s['q'][0])
    return im
if __name__=='__main__':main('openchart',frame,DUR,sys.argv)
