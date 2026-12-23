"""drawing: the table, the glass, the border, the gland, the calendar"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/tabletfortwo']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/tabletfortwo/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
KIT,BAB,CLN,TOP,TAB,SD,PP,NK=pk('kit'),pk('baby'),pk('clin'),pk('top'),pk('tab'),pk('sdf'),pk('ppl'),pk('neck')
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;GR=(20,150,138);AM=(255,206,96)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def paste(im,a,m,x,y,al=1.,tint=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def resz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X[:y1-y0,:x1-x0]+x0-x,Y[:y1-y0,:x1-x0]+y0-y)/r;q=np.tile(B8+.5,(h//8+1,w//8+1))[y0:y1,x0:x1]<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*.45+np.array(col)*.55)
# ---- golden hormone beads
def _ball(r):
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff'),(60,24,4));return q,(q!=(1,2,3)).any(-1)
GB={r:_ball(r) for r in(2.0,2.6,3.4,4.4,5.6,6.8)}
def bead(im,x,y,r=3.4):a,m=GB[r];paste(im,a,m,x-m.shape[0]//2,y-m.shape[0]//2)
_R=np.random.default_rng(7);RR=_R.random((400,5))
DUST=RR[:60]
def dust(im,t,n=24,col=(255,238,190)):
    for a,b,c_,d,e in DUST[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
# ---------------------------------------------------------------- the score: a small glass
def lv_(K,t):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def hud(v,t,t0,L,two=True,al=True):
    u=ss(t,t0,t0+.18);w,h=62,92;x0=VW-w-12;y0=int(lp(-100,24,u))
    if y0<-95:return
    col=(70,226,160) if L>.62 else (255,190,70) if L>.42 else (255,84,92);bl=L<=.42 and int(t*6)%2
    a=max(0,y0-2);v[a+4:y0+h+4,x0+2:x0+w+4]=(6,6,12);v[a:y0+h+2,x0-2:x0+w+2]=(230,222,204);v[max(0,y0):y0+h,x0:x0+w]=(14,24,40)
    if y0<0:return
    v[y0:y0+2,x0:x0+w]=col;txt(v,(x0+w//2,y0+9),'HORMONE',SK,(255,226,170),'mm');cx=x0+w//2;ty,by=y0+26,y0+86
    s=[(cx+7,by-8),(cx+15,ty-7)];cv2.line(v,s[0],s[1],(250,240,226),4);cv2.line(v,s[0],s[1],(232,96,84),2)
    if two:cv2.line(v,(cx-6,by-10),(cx-14,ty-6),(110,220,200),2)
    for y in range(ty,by+1):
        k=(y-ty)/(by-ty);hw=int(lp(20,15,k));r=v[y,cx-hw:cx+hw+1]
        if k>1-L:
            wv=(np.arange(2*hw+1)*.5+t*4);c=np.where(((np.arange(2*hw+1)+y)%5==0)[:,None],(255,232,140),(240,166,40)) if k>1-L+.05 else np.full((2*hw+1,3),(255,236,170));r[:]=u8(r*.18+c*.82)
        else:r[:]=u8(r*.75+np.array([120,160,190])*.18)
        v[y,cx-hw]=v[y,cx+hw]=(214,232,240);v[y,cx-hw+3]=u8(v[y,cx-hw+3]*.5+110)
    v[by:by+2,cx-15:cx+16]=(214,232,240)
    if bl:v[y0-2:y0,x0-2:x0+w+2]=(255,84,92);v[y0+h:y0+h+2,x0-2:x0+w+2]=(255,84,92);v[y0-2:y0+h+2,x0-2:x0]=(255,84,92);v[y0-2:y0+h+2,x0+w:x0+w+2]=(255,84,92)
# ---------------------------------------------------------------- table from above
def table(t,l1=1.,l2=1.,g=0.,ghost=0.,pop=0.):
    """l1,l2 the two lines 0..1; g the tablet 0..1 = a quarter bigger; ghost = its old rim"""
    im=TOP['im'].copy();q=np.array(TOP['win']);x0,y0=q.min(0);x1,y1=q.max(0);x0,x1=int(x0)+2,int(x1)-1;y0,y1=int(y0)+2,int(y1)-1
    wet=ss(t,-.3,.25) if l1<1 else 1
    for k,fy in((l1,.30),(l2,.66)):
        if k<=0:continue
        y=int(lp(y0,y1,fy));z=im[y-3:y+4,x0:x1];m=np.tile(B8+.5,(1,6))[:7,:x1-x0]<k;z[m]=(214,40,92);z[2:4][m[2:4]]=(236,66,116)
    px,py=TOP['pill'];s=TAB['t'][int(round(cl(g)*5))];r=25*(1+.25*g)+pop
    e=((X-px-5)/(r+1))**2+((Y-py-7)/(r*.92))**2<1;k=e&(DZ<.72);im[k]=u8(im[k]*.42)
    a,m=(s['im'],s['m']) if pop<=0 else resz(s['im'],s['m'],1+pop/26);paste(im,a,m,px-m.shape[1]/2,py-m.shape[0]/2)
    if ghost>0:
        for i in range(26):
            an=i/26*2*math.pi+t*.6
            if i%2==0 and i/26<ghost:cv2.ellipse(im,(int(px),int(py)-2),(25,22),0,math.degrees(an),math.degrees(an)+12,(226,60,86),2)
    d=(t*22)%420;im=im.copy();dust(im,t,20);return im
# ---------------------------------------------------------------- faces
def _soft(im,x0,y0,x1,y1,pal,seed=4):
    a=cv2.resize(im[y0:y1,x0:x1],(W,H),interpolation=1);a=cv2.GaussianBlur(a,(0,0),5).astype(float)
    n=noise(H,W,12,seed)[...,None];b=a*(1+.03*n);q=26.;return u8(np.floor(b/q+DZ[...,None])*q)
_kb=KIT['her'][0].copy();_kb[140:330,95:195]=_kb[140:330,200:201]
BGK=_soft(_kb,0,20,290,430,None);BGE=u8(_soft(BAB['im'][0],0,0,100,200,None)*np.array([1.0,.86,.92]))
def face(who,t,eye=1.,smile=.5,gaze=(0,0),worry=0.,dy=0,im=None,bg=None):
    d=PP[who];P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/d['kx']-.006
    if (t*.33+(.45 if who=='B' else 0))%1<.04:eye=.06
    a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,smile,0.,.14);m=d['m'];im=(BGK if bg is None else bg).copy() if im is None else im;b=int(round(1.0*math.sin(t*2.)))+dy
    if b:a=np.roll(a,b,0);m=np.roll(m,b,0);m[:max(0,b)]=False;a[b:]=a[b:]
    if b<0:m=m.copy();m[b:]=m[b-1:b];a[b:]=a[b-1:b]
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(28,8,22);im[m]=a[m];return im
# ---------------------------------------------------------------- the gland
_n=np.array(NK['f'][0]['names']+[''])[NK['f'][0]['pid']];NA,NM=NK['f'][0]['im'],NK['f'][0]['m'];THY=_n=='thy';VSL=np.isin(_n,['tve','tar'])
BGW=bgd('08202a 0e3038 16444a 225c60 347a78 509a90',5,(140,230,90));BGC=bgd('0c0e22 141832 1e2444 2c345c 404a78 5a6490',6,(140,230,90))
_g=(NA@np.array([.3,.59,.11]))[...,None];PALE=NA.copy();PALE[THY|VSL]=u8(_g*np.array([.80,.76,.92])*.92+np.array([34,28,44]))[THY|VSL]
LN=[np.array(bez(p,60),float) for p in([(112,300),(76,300),(64,240),(60,120),(58,-20)],[(192,300),(228,300),(238,240),(242,120),(244,-20)],[(120,320),(84,330),(66,380),(62,460),(60,560)],[(186,320),(222,330),(238,380),(242,460),(244,560)],[(96,236),(70,220),(60,140),(58,60),(57,-20)],[(206,236),(232,220),(240,140),(243,60),(244,-20)])]
def neck(t,sick=False,act=.4,sweep=0.):
    im=(BGC if sick else BGW).copy();a=PALE if sick else NA;im[NM]=a[NM]
    if not sick:
        s=1+.045*act+.012*math.sin(t*5)*act;cx,cy=151,275;A=np.float32([[s,0,cx-cx*s],[0,s,cy-cy*s]]);k=(THY|VSL).astype(np.uint8);aa=cv2.warpAffine(NA,A,(W,H),flags=0);kk=cv2.warpAffine(k,A,(W,H),flags=0)>0;im[kk]=aa[kk]
        g=kk&(DZ<.10+.50*act*(.75+.25*math.sin(t*6)));im[g]=u8(im[g]*.62+np.array([255,176,70])*.42)
    n=int(8+76*act) if not sick else 0
    for i in range(n):
        q,b,c_,d,e=RR[i];L=LN[i%6];u=(q+t*(.16+.22*act)*(.75+.5*b))%1;j=u*59;p=L[int(j)];bead(im,p[0]+(c_-.5)*9,p[1]+(d-.5)*6,(2.6,3.4,3.4,4.4)[i%4])
    if sick:
        for i in range(3):
            u=(t*.22+i/3)%1;L=LN[i*2%6];p=L[int(u*59)];bead(im,p[0],p[1],2.6)
    return im
def dial(v,x,y,k,t,ok=True):
    """a brass knob that turns by itself (or tries to). k 0..1"""
    for i in range(11):
        a=math.radians(135+27*i);c=((90,214,160) if ok else (120,110,130)) if i/10<=k+.02 else (60,56,74);cv2.line(v,(int(x+30*math.cos(a)),int(y+30*math.sin(a))),(int(x+36*math.cos(a)),int(y+36*math.sin(a))),(12,8,18),5);cv2.line(v,(int(x+30*math.cos(a)),int(y+30*math.sin(a))),(int(x+36*math.cos(a)),int(y+36*math.sin(a))),c,3)
    d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);an=np.arctan2(Y[:VH,:VW]-y,X[:VH,:VW]-x);a0=math.radians(135+270*k);m=d<27;v[m]=(20,10,20);m=d<25;lit=.45-.35*((X[:VH,:VW]-x)*.6+(Y[:VH,:VW]-y)*.8)/25+.09*(np.sin((an-a0)*16)>0)*(d>18);im=ramp(np.clip(np.where(d<17,.50-.25*((X[:VH,:VW]-x)*.6+(Y[:VH,:VW]-y)*.8)/17,lit),0,.99),hx('3a2008 6a4010 a06a1c d09a34 f2c860 fff0b0') if ok else hx('24202e 3c3648 585064 7a7288 a49cb0 d8d2de'),.8);v[m]=im[m]
    for r in range(6,23):cv2.circle(v,(int(x+r*math.cos(a0)),int(y+r*math.sin(a0))),1,(40,14,20),-1)
# ---------------------------------------------------------------- the embryo
E=SD['e'];BGF=bgd('0e0a24 191238 281c50 3c2c6c 584488 7e66a4',9,(140,200,120))
_am=np.sqrt(((X-146)/150)**2+((Y-236)/196)**2)+.02*np.sin(np.arctan2(Y-236,X-146)*5)
_k=(np.abs(_am-1)<.012);BGF[_k]=u8(BGF[_k]*.4+np.array([226,190,224])*.6);_k=(_am>1.012)&(_am<1.05)&(DZ<.35);BGF[_k]=u8(BGF[_k]*.6+np.array([150,110,170])*.4)
_by,_bx=np.nonzero(E['neur']&(E['u']>.6));_ny,_nx=np.nonzero(E['neur'])
def embryo(t,br=0.,fed=1.,grow=1.,beads=0.):
    im=BGF.copy()
    for i,(a,b,c_,d,e) in enumerate(RR[60:110]):
        x,y=int((a*W+4*math.sin(t+d*9))%W),int((b*H-t*7*(.3+c_))%H);im[y,x]=(190,170,220);
    dy=int(round(1.5*math.sin(t*1.7)));a=E['im'].copy();n=E['neur']
    if br>0:
        w=br*fed*(.62+.38*math.sin(t*7));k=n&(DZ<np.clip((E['u']-.35)*1.7,.12,1)*w);a[k]=u8(a[k]*.42+np.array([255,206,92])*.62)
    if fed<1:k=n|(E['m']&~E['yolk']);g=(a@np.array([.3,.59,.11]))[...,None];a[k]=u8(a*(.35+.65*fed)+(g*np.array([.72,.72,.95]))*.65*(1-fed)*.95)[k]
    b=im[16:H-0];paste(im,a,E['m'],0,dy)
    if br>0:
        for i in range(int(20*br*(.25+.75*fed))):
            q,b_,c_,d,e=RR[110+i];p=(t*(1.1+b_)+q)%1;s=int((t*(1.1+b_)+q))*7+i*31;j=s%len(_by);x,y=_bx[j],_by[j]+dy
            if p<.42:r=int(1+7*p/.42);cv2.circle(im,(int(x),int(y)),r,(255,240,160) if p<.2 else (255,170,80),1);im[max(0,y-1):y+1,max(0,x-1):x+1]=(255,255,226)
    if beads>0:
        P=np.array(bez([(40,520),(70,440),(104,376),(138,318),(160,240),(172,170)],60))
        for i in range(int(34*beads)):q,b_,c_,d,e=RR[150+i];u=(q+t*.34*(.8+.4*b_))%1;p=P[int(u*59)];bead(im,p[0]+(c_-.5)*(12 if u<.6 else 40),p[1]+dy+(d-.5)*12,(2.6,3.4,4.4)[i%3])
    return im
def ghostgland(v,x,y,t,k):
    """the gland it does not have yet: only a dotted plan"""
    P=[(0,14),(-8,10),(-16,16),(-27,10),(-30,-8),(-24,-30),(-17,-34),(-13,-18),(-8,0),(0,4),(8,0),(13,-18),(17,-34),(24,-30),(30,-8),(27,10),(16,16),(8,10),(0,14)];P=np.array(P)*1.5+[x,y];L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(L[-1]/4.);
    for i in range(int(n*k)):
        if (i+int(t*8))%3==2:continue
        s=i*4.;j=min(len(P)-2,np.searchsorted(L,s,'right')-1);p=P[j]+(P[j+1]-P[j])*(s-L[j])/(L[j+1]-L[j]);a,b=int(p[0]),int(p[1]);v[b-2:b+3,a-2:a+3]=(16,8,30);v[b-1:b+2,a-1:a+2]=(176,232,255)
def leaf(v,x,y,s,sub,q,hot=(214,60,66)):
    """tear-off leaf popping up"""
    u=ss(q,0,.14)
    if u<=0:return
    w,h=54,58;y=int(y+(1-u)*30);x=int(x);v[y+3:y+h+3,x+3:x+w+3]=(10,6,18);v[y-2:y+h+2,x-2:x+w+2]=(24,14,30);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+16,x:x+w]=hot;txt(v,(x+w//2,y+8),sub,SK,(255,244,224),'mm');txt(v,(x+w//2+1,y+38),s,VT(48),(30,22,40),'mm')
# ---------------------------------------------------------------- the border between them
DYB=45;SE=SD['se'];BD=SD['b'];PTH=[np.asarray(p)+[0,DYB] for p in BD['paths']]
BLD=ramp(np.clip(.34+.12*noise(H,W,18,3)+.05*noise(H,W,3,5)+.12*np.exp(-(((X-190)/110)**2+((Y-430)/110)**2)),0,.99),hx('1c0410 32081a 4e0e24 6e1a2c 8e2c34 ae4a40'),.9);PLT=PLY=232+DYB-37
WL=BLD.copy();_f=bgd('0e0a24 191238 281c50 3c2c6c 584488 7e66a4',9,(150,110,90));WL[:PLT+8]=_f[:PLT+8]
STK=np.array(bez([(102,246),(112,196),(128,160),(140,130),(150,96),(154,70)],40))
RB_=RB[0]
def border(t,feed=1.,dim=0.):
    im=WL.copy()
    for i in range(46):
        a,b,c_,d,e=RR[200+i];y=PLT+34+(b*(H-PLT-20)-t*(16+18*c_))%(H-PLT-20);x=(a*W+18*math.sin(t*.7+d*6)+t*9)%(W+20)-10;M.spr(im,RB_[int(i+t*2.)%8],x,y)
    n=int(46*feed)
    for i in range(n):a,b,c_,d,e=RR[250+i];y=PLT+40+(b*230-t*22)%230;x=(a*W+14*math.sin(t+d*6)+t*6)%W;bead(im,x,y,(2.6,3.4,4.4)[i%3])
    paste(im,BD['im'],BD['m'],0,DYB)
    for i in range(12):a,b,c_,d,e=RR[330+i];y=PLT+60+(b*230-t*(30+16*c_))%230;x=(a*W+18*math.sin(t*.7+d*6)-t*12)%(W+20)-10;M.spr(im,RB_[int(i+t*3)%8],x,y)
    dy=0;a=SE['im'].copy();w=.6*feed*(.6+.4*math.sin(t*7));k=SE['neur']&(DZ<np.clip((SE['u']-.35)*1.7,.1,1)*w);a[k]=u8(a[k]*.4+np.array([255,206,92])*.62);paste(im,a,SE['m'],0,0)
    for i in range(int(40*feed)):
        q,b,c_,d,e=RR[i];p=PTH[(i*7)%len(PTH)];u=(q+t*.30*(.8+.4*b))%1
        if u<.52:z=p[int(u/.52*(len(p)-1))];x,y=z+[(c_-.5)*3,0]
        elif u<.68:k=(u-.52)/.16;z=p[-1];x=lp(z[0],102,k);y=lp(z[1]-4,PLT+16,min(1,k*2))
        else:z=STK[int((u-.68)/.32*39)];x,y=z+[(c_-.5)*5,0]
        bead(im,x,y,(2.6,3.4,3.4)[i%3])
    return im
# ---------------------------------------------------------------- one glass, two straws
GX,GT,GB_=162,262,430
hw=lambda y:lp(58,45,(y-GT)/(GB_-GT))
_pts=[]
for r_ in range(16):
    y=GB_-9-r_*10.4;w=hw(y)-8;n=int(w*2/12.5)
    for i in range(n+1):_pts.append((GX-w+2*w*(i+.5*(r_%2)*(i<n))/n,y))
_pts=np.array(_pts)
WOOD=TOP['im'][:, :][:120].copy()
def _desk():
    im=face('A',.6,1.,.45,(0,.0),0.,-52);a=TOP['im'];h=H-398;w=cv2.resize(a[395:520],(W,h),interpolation=0);im[398:]=w;im[398:401]=(250,206,140);im[401:402]=(60,24,24);return im
DESKX=None
def straw(im,p,col,w,t,flow=0.,n=7):
    p=np.array(p,float);q=[p.astype(np.int32)];cv2.polylines(im,q,False,(30,12,24),w+3);cv2.polylines(im,q,False,(250,240,226),w)
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=0
    while s<L[-1]:
        j=min(len(p)-2,np.searchsorted(L,s,'right')-1);a=p[j]+(p[j+1]-p[j])*(s-L[j])/(L[j+1]-L[j]);cv2.circle(im,(int(a[0]),int(a[1])),max(1,w//2),col,-1);s+=w*1.9
    if flow>0:
        for i in range(n):u=(t*.9+i/n)%1;s=u*L[-1];j=min(len(p)-2,np.searchsorted(L,s,'right')-1);a=p[j]+(p[j+1]-p[j])*(s-L[j])/(L[j+1]-L[j]);bead(im,a[0],a[1],3.4 if w>5 else 2.0)
def glass(t,L,s2=0.,tab=None,sip=1.,mark=0.,fed=1.,big=1.,eye=1.,smile=.35,s1=1.,two=0.):
    """she drinks; the small straw goes to the embryo in its bubble. tab = time since the tablet started to fall"""
    im=face('A',t,eye,smile,(.05,-.22),0.,-52);im[398:]=DESK[398:];sy=GB_-(GB_-GT-10)*L
    ell=((X-GX-10)/62)**2+((Y-GB_-4)/11)**2<1;k=ell&(DZ<.7);im[k]=u8(im[k]*.45)
    w=lp(58,45,np.clip((Y-GT)/(GB_-GT),0,1));ins=(np.abs(X-GX)<w)&(Y>GT)&(Y<GB_+5-5*((X-GX)/45)**2*1.)
    im[ins]=u8(im[ins]*.62+np.array([176,206,214])*.30)
    liq=ins&(Y>sy+1.2*np.sin(X*.12+t*3.));im[liq]=u8(im[liq]*.22+np.array([214,122,20])*.80)
    # straws behind the front beads
    if s1>0:straw(im,[(GX-14,GB_-16),(GX-6,sy),(GX-2,GT-18),(GX-8,GT-42),(150,188)],(226,70,72),7,t,sip,8)
    bc=(50,300)
    if s2>0:
        yb=lp(-140,0,s2);straw(im,[(GX-30,GB_-20+yb*.0),(GX-44,GT+10),(GX-52,GT-14),(GX-66,GT-20),(bc[0]+26,GT-2),(bc[0]+14,bc[1]-14)],(40,170,150),4,t,sip*s2,7) if s2>.6 else None
    vis=_pts[:,1]>sy+3
    for i,(x,y) in enumerate(_pts):
        if vis[i]:bead(im,x+1.2*math.sin(t*2.2+i),y+1.0*math.sin(t*1.7+i*1.3),(5.6,4.4,6.8,5.6)[i%4])
    e=((X-GX)/hw(sy))**2+((Y-sy)/7)**2;k=(e<1);im[k]=u8(im[k]*.35+np.array([255,206,96])*.62);k=(e<1)&(e>.80);im[k]=(255,240,184)
    if tab is not None:
        ts=TAB['side'][1 if big>1 else 0];fall=.34
        if tab<fall:y=lp(GT-190,sy,(tab/fall)**2);paste(im,ts['im'],ts['m'],GX+14-35,y-30)
        else:
            q=tab-fall;y=min(GB_-20,sy+q*46)
            if q<1.5:paste(im,ts['im'],ts['m'],GX+14-35,y-30,1-ss(q,.5,1.5))
            if q<.5:
                for i in range(12):
                    a=-math.pi*(i+.5)/12;v0=60+40*RR[i,0];x_=GX+14+math.cos(a)*v0*q*1.1;y_=sy+math.sin(a)*v0*q*2.4+260*q*q;bead(im,x_,y_,(3.4,4.4)[i%2])
            if q<2.4:
                for i in range(18):r=RR[20+i];p=q*(.5+r[1])-.05*i;bead(im,GX+14+(r[0]-.5)*60*min(1,q*1.5),lp(GB_-24,sy,cl(p)),(2.6,3.4)[i%2]) if 0<p<1 else None
    # glass itself
    for s_ in(-1,1):cv2.line(im,(int(GX+s_*58),GT),(int(GX+s_*45),GB_),(28,30,52),4);cv2.line(im,(int(GX+s_*58),GT),(int(GX+s_*45),GB_),(214,236,242),2)
    cv2.ellipse(im,(GX,GT),(58,8),0,0,360,(28,30,52),3);cv2.ellipse(im,(GX,GT),(58,8),0,0,360,(226,244,248),1);cv2.ellipse(im,(GX,GB_),(45,6),0,0,180,(28,30,52),5);cv2.ellipse(im,(GX,GB_),(45,6),0,0,180,(214,236,242),2)
    k=(np.abs(X-(GX-44+(Y-GT)*.07))<3)&(Y>GT+14)&(Y<GB_-26)&(DZ<.62);im[k]=u8(im[k]*.4+np.array([255,255,250])*.6);k=(np.abs(X-(GX+45-(Y-GT)*.07))<1.2)&(Y>GT+24)&(Y<GB_-50);im[k]=u8(im[k]*.5+np.array([255,255,250])*.5)
    if mark>0:
        y=int(GB_-(GB_-GT-10)*.72);x1=int(lp(GX-55,GX+55,mark));cv2.line(im,(GX-52,y),(x1,y),(30,12,30),4);cv2.line(im,(GX-52,y),(x1,y),(255,250,236),2)
        if mark>.9:im[y-12:y+13,GX-112:GX-58]=(30,12,30);im[y-10:y+11,GX-110:GX-60]=(246,241,226);txt(im,(GX-85,y),'FOR ONE',SK,(30,20,40),'mm')
    if s2>0:
        r=int(40*ss(s2,0,.6));d=np.hypot(X-bc[0],Y-bc[1]);im[d<r+3]=(30,12,34);k=d<r+1;im[k]=(236,214,232);k=d<r-1;im[k]=BGF[100:][:H-100][np.clip(Y,0,H-101).astype(int),X.astype(int)][k] if 0 else np.array([40,28,80])
        if r>30:
            g=SEm;a=g['im'].copy();kk=g['neur']&(DZ[:g['m'].shape[0],:g['m'].shape[1]]<.8*fed*(.6+.4*math.sin(t*7)));a[kk]=(255,214,110)
            if fed<1:a=u8(a*(.45+.55*fed)+(a@np.array([.3,.59,.11]))[...,None]*np.array([.7,.7,1.])*.5*(1-fed))
            m=g['m'].copy();yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];ox,oy=bc[0]-m.shape[1]//2+2,bc[1]-m.shape[0]//2+8;m&=np.hypot(xx+ox-bc[0],yy+oy-bc[1])<r-2;paste(im,a,m,ox,oy)
            k=(np.hypot(X-bc[0]+14,Y-bc[1]+20)<8)&(DZ<.4);im[k]=(255,250,255)
    return im
_s=SE['m'];_ys,_xs=np.nonzero(_s);SEm=dict(im=SE['im'][50:176,100:190],m=SE['m'][50:176,100:190],neur=SE['neur'][50:176,100:190]);_q=.62;SEm=dict(im=cv2.resize(SEm['im'],None,fx=_q,fy=_q,interpolation=0),m=cv2.resize(SEm['m'].astype(np.uint8),None,fx=_q,fy=_q,interpolation=0)>0,neur=cv2.resize(SEm['neur'].astype(np.uint8),None,fx=_q,fy=_q,interpolation=0)>0)
DESK=_desk()
# ---------------------------------------------------------------- forty weeks
PAP=ramp(np.clip(.72+.05*noise(H,W,2,8)+.04*noise(H,W,20,2),0,.99),hx('a88a70 c8ac8c e2ccaa f0e0c2 f8eed8 fef8ea'),.8);WAL=ramp(np.clip(.42+.07*noise(H,W,14,3)+.05*np.sin(X/7)*(DZ<.5),0,.99),hx('16343a 20484c 2e6062 40797a 569290 70aaa4'),.9)
TUB=pickle.load(open(HERE+'a/tube.pkl','rb'));
def _fill():
    a=TUB['im'].copy();m=TUB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];ys=np.nonzero(m)[0];y0,y1=ys.min(),ys.max();e=cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1];k=m&(yy>y0+(y1-y0)*.40)&(e>5);g=(a@np.array([.3,.59,.11]))/255.;c=ramp(np.clip(g*.62+.02*0-.06,0,.99),hx('2a0408 560a14 86121e b41e28 d63c3a f07a62 ffd0b8'),.8);a[k]=c[k];k2=k&(yy<y0+(y1-y0)*.40+5);a[k2]=(226,96,80);return a
TUB=dict(TUB,im=_fill());_ti,_tm=resz(TUB['im'],TUB['m'],.075)
CX0,CY0,CW,CH_=34,146,58,33.
def cal(t,today,ticks,half,sweep):
    """rows of four weeks: 40 in all; tubes on 5, 9, 13, 17, the line under 20"""
    im=WAL.copy();x0,y0,x1,y1=22,112,278,488;im[y0+6:y1+6,x0+6:x1+6]=u8(im[y0+6:y1+6,x0+6:x1+6]*.4);im[y0-2:y1+2,x0-2:x1+2]=(40,20,30);im[y0:y1,x0:x1]=PAP[y0:y1,x0:x1];im[y0:y0+30,x0:x1]=(206,74,66);im[y0+28:y0+30,x0:x1]=(140,36,44);txt(im,(x0+14,y0+16),'40 WEEKS',VT(32),(255,240,214),'lm')
    for i in range(9):x=x0+18+i*27;im[y0-8:y0+6,x:x+4]=(214,220,226);im[y0-8:y0+6,x+3:x+4]=(110,116,130)
    for w in range(40):
        r,c_=divmod(w,4);x=int(CX0+c_*CW);y=int(CY0+r*CH_);dn=w+1<sweep;hlf=w<20
        im[y:y+int(CH_)-3,x:x+CW-3]=u8(im[y:y+int(CH_)-3,x:x+CW-3]*(.93 if hlf else .80)+(np.array([24,20,6]) if dn and hlf else 0))
        im[y:y+1,x:x+CW-3]=(170,140,110);im[y:y+int(CH_)-3,x:x+1]=(170,140,110);txt(im,(x+5,y+3),str(w+1),VT(32) if 0 else VT(32),(64,44,60) if hlf else (150,126,116))
    x,y=CX0,int(CY0+CH_)
    if today>0:
        for th,co in((5,(40,14,26)),(3,(226,48,84))):cv2.ellipse(im,(x+27,y+16),(30,18),0,-90,-90+int(360*today),co,th)
    for j,w in enumerate((5,9,13,17)):
        k=ticks[j]
        if k>0:x=int(CX0+34);y=int(CY0+(w-1)//4*CH_)-1-int(30*(1-k));paste(im,_ti,_tm,x+9,y)
    if half>0:
        y=int(CY0+5*CH_)-2;xe=int(lp(x0+4,x1-4,half));im[y-2:y+3,x0+4:xe]=(40,14,26);im[y-1:y+2,x0+4:xe]=(26,166,120)
    return im
# ---------------------------------------------------------------- waiting
VS=ST;
def slow(t):
    """red cells rush, the golden hormone crawls"""
    im=ST.copy() if ST.shape[:2]==(H,W) else np.array(ST);
    for i in range(44):a,b,c_,d,e=RR[i];x=(a*340+t*(120+60*c_))%340-20;y=102+b*86;M.spr(im,RB_[int(i+t*5)%8],x,y+2*math.sin(t*3+i))
    for i in range(15):a,b,c_,d,e=RR[60+i];x=(a*300+t*3.2)%300;y=108+b*76;glow(im,x,y,13,.6);bead(im,x,y,(5.6,6.8)[i%2])
    return im
def bench(t,q):
    im=bgd('0c1c30 143048 1e4a66 2e6a86 4a90a6 74b6be',3,(150,220,110)) if not hasattr(bench,'b') else bench.b.copy()
    if not hasattr(bench,'b'):
        im[392:]=cv2.resize(CLN['im'][0][330:360],(W,H-392),interpolation=0);im[392:394]=(240,246,250);bench.b=im.copy()
    a,m=resz(TUB['im'],TUB['m'],.72);k=((X-110)/56)**2+((Y-396)/9)**2<1;k&=DZ<.7;im[k]=u8(im[k]*.5);paste(im,a,m,64,96)
    # sand clock
    x,y=216,300;im[y-74:y-64,x-32:x+33]=(150,92,50);im[y+84:y+94,x-32:x+33]=(150,92,50);im[y-74:y-72,x-32:x+33]=(230,170,110);im[y+84:y+86,x-32:x+33]=(230,170,110)
    for yy in range(-64,84):
        z=(yy-10)/74;w_=int(3+25*min(1,abs(z)*1.35)**.8);r=im[y+yy,x-w_:x+w_+1];r[:]=u8(r*.55+np.array([190,220,232])*.32);top=yy<10;f=q*.5
        if top and yy>-50+90*f*.6:r[3:-3]=(232,178,84) if (yy+int(t))%3 else (250,206,120)
        if not top and yy>84-22-50*f*(1-abs(0)):r[3:-3]=(232,178,84) if yy%3 else (250,206,120)
        im[y+yy,x-w_]=im[y+yy,x+w_]=(226,242,248)
    for i in range(12):yy=int(y+12+((t*60+i*6)%60));im[yy:yy+2,x:x+1]=(250,206,120)
    return im
def weeks(v_,t,t0,t1,y=24):
    """weeks sliding by on a paper strip"""
    v=v_[:,:VW-82];VW_=VW-82;q=cl((t-t0)/(t1-t0));off=q*4.2;v[y+4:y+74,:]=u8(v[y+4:y+74,:]*.45);v[y-2:y+72,:]=(30,16,28);v[y:y+70,:]=CREAM[y:y+70,:VW_];v[y:y+18,:]=(206,74,66)
    for i in range(-1,8):
        x=int(60+(i-off)*96)
        if -70<x<VW_+70:
            if x-48>0:v[y:y+70,max(0,min(VW_-1,x-48))]=(150,120,100)
            v=np.ascontiguousarray(v)
            for s,xy,f,c_ in(('WEEK',(x,y+9),SK,(255,240,216)),(str(5+i),(x,y+44),VT(48),(30,22,40))):txt(v,xy,s,f,c_,'mm')
            v_[:,:VW-82]=v
