from base import *
import kit
from math import sin,cos,pi
V_='/home/claude/px/vid/lostmessage/'
def cache(f,fn):
    p=V_+'a/'+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
HL=LD('hall');BW=LD('br_whole')['b'];MED=LD('br_med');NEA=LD('br_near');BOD=LD('body');KID=LD('b_kidney')
def lay(im,d,dx=0,dy=0,al=1.,tint=None):
    m,a=d['m'],d['im']
    if dx or dy:
        A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if al<1:m=m&(DM<al)
    im[m]=a[m] if tint is None else np.clip(a[m]*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8);return m
def disp(im,d,x,y,sc=1.,rot=0.,al=1.,tint=None,anchor=None,shade=0):
    """centre (or anchor px) of a small sprite at x,y"""
    h,w=d['m'].shape;ax,ay=anchor or (w/2,h/2);H_,W_=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;r=int(max(w,h)*sc*1.5)+4;x0,x1,y0,y1=max(0,int(x-r)),min(W_,int(x+r)),max(0,int(y-r)),min(H_,int(y+r))
    if x1<=x0 or y1<=y0:return
    A[0,2]-=x0;A[1,2]-=y0;s=(x1-x0,y1-y0);a=cv2.warpAffine(d['im'],A,s,flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,s,flags=0)>0
    if al<1:m&=np.tile(DM,(2,2))[y0:y1,x0:x1]<al
    R=im[y0:y1,x0:x1]
    if shade:k=np.roll(np.roll(m,shade,0),shade,1)&~m;R[k]=(R[k]*.55).astype(np.uint8)
    R[m]=a[m] if tint is None else np.clip(a[m]*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
# ------------------------------------------------------------------ little things: red cells, water, salt, envelopes, letterbox
RC=hx('2a0410 5a0a1a 8e1622 c02a30 e04c42 f47a62 ffb496')
def _rc():
    o=[]
    for i in range(24):
        a=i/24*2*pi;R=11.;til=.35+.55*abs(cos(a*1.0+.6));yy,xx=np.mgrid[-14:15,-14:15].astype(float);u=xx*cos(a)+yy*sin(a);v=(-xx*sin(a)+yy*cos(a))/til;r=np.hypot(u,v)/R;m=r<1;dim=np.exp(-(r/.42)**2);L=(-xx*.55-yy*.75)/R;val=.52+.30*L*np.clip(r,0,1)-.26*dim*(1-.6*L)+.10*(np.abs(r-.72)<.14);im=ramp(np.clip(val,0,.99),RC,.8).astype(np.uint8);e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(28,2,14);o.append(dict(im=im,m=m))
    return o
RCS=_rc()
WB=hx('06264e 0e5490 2492d4 66ccf4 c0f2ff ffffff')
def _ball(r,p,l):
    n=int(r)+2;yy,xx=np.mgrid[-n:n+1,-n:n+1].astype(float);q=np.hypot(xx,yy);m=q<r+.4;v=.50-.33*(xx*.6+yy*.8)/r;im=ramp(np.clip(v,0,.99),p,.6).astype(np.uint8);im[m&(q>r-.7)]=l;im[np.hypot(xx+r*.35,yy+r*.4)<max(.8,r*.22)]=(255,255,255);return dict(im=im,m=m)
WAT={r:_ball(r,WB,(4,18,52)) for r in(3,4,5,6)}
def _salt(s):
    n=s*2+3;im=np.zeros((n,n,3),np.uint8);c=n//2;t=np.array([(c,c-s),(c+s,c-s//2),(c,c),(c-s,c-s//2)]);l=np.array([(c-s,c-s//2),(c,c),(c,c+s),(c-s,c+s//2)]);r=np.array([(c+s,c-s//2),(c,c),(c,c+s),(c+s,c+s//2)]);m=np.zeros((n,n),np.uint8)
    for p,col in((t,(255,255,255)),(l,(214,222,240)),(r,(142,154,190))):cv2.fillPoly(im,[p.astype(np.int32)],col);cv2.fillPoly(m,[p.astype(np.int32)],1)
    hull=np.array([(c,c-s),(c+s,c-s//2),(c+s,c+s//2),(c,c+s),(c-s,c+s//2),(c-s,c-s//2)]);cv2.polylines(im,[hull.astype(np.int32)],True,(40,40,74),1);cv2.polylines(m,[hull.astype(np.int32)],True,1);return dict(im=im,m=m>0)
SAL={s:_salt(s) for s in(4,5,6)}
def env(w,h,green=False,opened=False):
    """airmail envelope, back side with flap and drop seal"""
    P=hx('5a4a3a 9a8468 ccb48e ecdab4 fbf0d2 fffbee') if not green else hx('06382a 0e6a4a 1ea070 4cd098 9cf0c4 e8fff0')
    n=6;yy,xx=np.mgrid[0:h,0:w].astype(float);v=.74-.14*(xx/w)-.12*(yy/h)+.04*noise(h,w,1.5,3);cx=w/2;fl=yy<h*.62*(1-np.abs(xx-cx)/cx);b=np.abs(yy-h*.62*(1-np.abs(xx-cx)/cx));lo=(yy>h-h*.42*(1-np.abs(np.abs(xx-cx)-cx)/cx)) if w>40 else np.zeros((h,w),bool)
    v=np.where(fl,v+.12,v);v=np.where((b<max(1,w*.02))&~fl,v-.30,v);im=ramp(np.clip(v,0,.99),P,.7).astype(np.uint8);bw=max(1.,w*.045);ed=(xx<bw)|(yy<bw)|(xx>=w-bw)|(yy>=h-bw);s=((xx+yy)//max(2,w*.075))%4;A=(206,44,58) if not green else (255,255,255);B=(36,84,176) if not green else (10,120,84);im[ed&(s==0)]=A;im[ed&(s==2)]=B
    r=max(2.2,w*.095);q=np.hypot(xx-cx,yy-h*.60);se=q<r;sv=.55-.35*((xx-cx)+(yy-h*.6))/r;SP=hx('4a0a14 8a1624 c42c38 ee5a54 ffa890') if not green else hx('6a4a06 a87c14 e0b030 fcdc70 fff8c8');im[se]=ramp(np.clip(sv,0,.99),SP,.6)[se];im[(q>=r)&(q<r+1)]=(40,16,24)
    if w>60:
        dq=np.hypot(xx-cx,yy-h*.62)/ (r*.5);dr=(dq<1)|((yy<h*.62)&(yy>h*.62-r*1.0)&(np.abs(xx-cx)<(yy-(h*.62-r*1.0))*.5));im[dr&(q<r*.85)]=(150,224,255)
    m=np.ones((h,w),bool);im=np.pad(im,((1,1),(1,1),(0,0)));m=np.ones((h+2,w+2),bool);im[0]=im[-1]=(24,14,24);im[:,0]=im[:,-1]=(24,14,24);return dict(im=im,m=m)
EV={g:{s:env(*q,g) for s,q in dict(s=(19,13),m=(34,23),l=(64,43),x=(168,112)).items()} for g in(False,True)}
BRP=hx('2a1408 5a3410 90601c c0902e e4be54 f8e294 fffbe0')
def slot(im,x,y,o,w=34,h=16,dim=0.):
    """brass letterbox plate, flap open 0..1"""
    x,y=int(x),int(y);x0,y0=x-w//2,y-h//2;yy,xx=np.mgrid[0:h,0:w].astype(float);v=.60+.22*(1-yy/h)-.16*xx/w+.05*np.sin(xx*1.7);p=ramp(np.clip(v,0,.99)*(1-.45*dim),BRP,.6).astype(np.uint8);R=im[max(0,y0-1):y0+h+1,max(0,x0-1):x0+w+1];R[:]=(20,8,14)
    if x0<0 or y0<0 or x0+w>im.shape[1] or y0+h>im.shape[0]:return
    im[y0:y0+h,x0:x0+w]=p;a,b=x0+4,x0+w-4;t0,t1=y0+h//2-3,y0+h//2+4;im[t0-1:t1+1,a-1:b+1]=(30,12,12);im[t0:t1,a:b]=(8,4,10);fh=int(round((t1-t0)*(1-.8*o)))
    if fh>0:im[t0:t0+fh,a:b]=ramp(np.full((fh,b-a),(.80-.3*dim)),BRP,.5);im[t0+fh-1,a:b]=(90,56,20)
    for q in(x0+1,x0+w-3):im[y0+1:y0+3,q:q+2]=(255,250,220);im[y0+h-3:y0+h-1,q:q+2]=(90,56,20)
# ------------------------------------------------------------------ gauge
def gauge(v,t,t0,val,ghost=None,x=14,y=26,name='SODIUM'):
    """val 0..1 ; green zone .36-.60"""
    if t<t0:return
    y=int(lp(-60,y,ss(t,t0,t0+.16)));w,h=242,50
    if y<0:return
    st,col=('HIGH',(255,84,84)) if val>.62 else ('LOW',(90,176,255)) if val<.34 else ('NORMAL',(80,226,160));v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,16);v[y:y+h,x:x+w]=(16,22,40);v[y:y+2,x:x+w]=col
    txt(v,(x+9,y+16),name,VT(32),(232,238,246),'lm');txt(v,(x+w-9,y+16),st,VT(32),col,'rm');a,b=x+9,x+w-9;n=b-a;u=np.arange(n)/n;r=v[y+32:y+42,a:b];c=np.where((u<.34)[:,None],np.array([46,110,200]),np.where((u<.62)[:,None],np.array([34,170,116]),np.array([206,50,60])));r[:]=c;r[:2]=np.clip(c+50,0,255);r[-2:]=(c*.6).astype(int);r[:,::11]=(r[:,::11]*.6).astype(np.uint8)
    for q,cc,al in ((ghost,(180,210,255),.5),(val,(255,255,255),1)):
        if q is None:continue
        p=int(a+n*cl(q,.02,.98));P=np.array([(p-6,y+27),(p+6,y+27),(p,y+36)],np.int32);cv2.fillPoly(v,[P],(10,8,18));cv2.fillPoly(v,[P+[[1,0],[-1,0],[0,-2]]],cc)
        if al==1 or int(t*10)%2:v[y+31:y+44,p-1:p+2]=(10,8,18);v[y+32:y+43,p]=cc
_RN=np.random.default_rng(12).permutation(512)/512.
def flaot(i,k=.6180339):return float(_RN[(i*29+int(k*997)*13)%512]+i*.6180339*0)%1
# ------------------------------------------------------------------ the hall
FLP=hx('78805e a4aa7a ccd094 e4e6ac f4f4cc fffff0');GLP=hx('1a3a4c 3a6a7e 6a9cac a2c8d2 d2e8ec f4fcfc ffffff')
PALE=hx('3e7484 6ca2aa 9cc8c4 c6e2ce e6f4dc fbfff4');CLR=hx('3e7490 6ca4bc 9ccad8 c8e4ec e8f6fa ffffff')
def jugd(im,j,x,y,lev,t=0.,seed=0,pal=FLP,thr=1.55):
    """jug with its base on x,y ; lev 0..1"""
    bx,by=j['base'];h,w=j['v'].shape;x0,y0=int(round(x-bx)),int(round(y-by));a,b,c,d=max(0,x0),max(0,y0),min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if c<=a or d<=b:return
    sl=(slice(b-y0,d-y0),slice(a-x0,c-x0));R=im[b:d,a:c];v,yy,xx,pt,e=[j[k][sl] for k in('v','y','x','part','e')];g=pt==1;L=thr*lev+.03*np.sin(xx*7+t*9+seed)*(0<lev<1);w_=g&(yy<L)&(yy>.03)
    gl=ramp(np.clip(v*.95,0,.99),GLP,.7);R[g]=(R[g]*.42+gl[g]*.58).astype(np.uint8);R[w_]=(im[b:d,a:c]*0+R)[w_]*0+ramp(np.clip(v*.80+.04,0,.99),pal,.7)[w_];s=w_&(np.abs(yy-L)<.05);R[s]=pal[-1]
    k=pt==2;R[k]=ramp(np.clip(v,0,.99),BRP,.7)[k];R[e]=(22,14,28)
    if 0<lev<1:
        r=np.random.default_rng(seed)
        for i in range(7):
            q=(t*1.6+r.uniform())%1;X=int(bx-x0*0+r.uniform(-.4,.4)*w*.4);Y=int(by-3-(thr*lev)*(by/2.4)*q)
            X+=x0;Y+=y0
            if a<X<c-1 and b<Y<d-1:im[Y:Y+2,X:X+2]=(255,255,246)
def hallW(t,boy=None,levels=None):
    im=HL['bgW'].copy()
    for i,(x,y) in enumerate(HL['jxW']):jugd(im,HL['jugW'],x,y,(levels[i] if levels else 0),t,i)
    if boy:
        d=HL[boy+'W'] if boy[-1]!='b' else HL[boy[:-1]+'Wb'];sh=np.roll(np.roll(d['m'],7,1),4,0)&~d['m'];k=sh&(DM<.8);im[k]=(im[k]*.6).astype(np.uint8);im[d['m']]=d['im'][d['m']]
        if sin(t*2.6)>0:m=d['m'].copy();m[275:]=False;m2=np.roll(m,-1,0);im[m2]=np.roll(d['im'],-1,0)[m2]
    dust(im,t);return im
def dust(im,t):
    r=np.random.default_rng(4)
    for j in range(18):
        x=(r.uniform(0,W)-t*r.uniform(4,14))%W;y=(r.uniform(0,H)+t*r.uniform(5,12))%H;im[int(y):int(y)+1+j%2,int(x):int(x)+1+j%2]=(255,246,220)
def hallB(t,boy,levels=None):
    im=HL['bgB'].copy()
    for i,(x,y) in enumerate(HL['jxB']):jugd(im,HL['jugB'],x,y,(levels[i] if levels else 1),t,i)
    d=HL[boy+'B'] if boy[-1]!='b' else HL[boy[:-1]+'Bb'];sh=np.roll(np.roll(d['m'],12,1),7,0)&~d['m'];k=sh&(DM<.8);im[k]=(im[k]*.6).astype(np.uint8);im[d['m']]=d['im'][d['m']]
    if sin(t*2.6)>0:m=d['m'].copy();m[300:]=False;m2=np.roll(m,-1,0);im[m2]=np.roll(d['im'],-1,0)[m2]
    dust(im,t);return im
def helm(im,x,y,ang,sc=1.):
    d=HL['hel'][int(round(ang/360*28))%28];disp(im,d,x,y,sc,0)
# ------------------------------------------------------------------ vein under the gland
def _vh():
    """horizontal vessel cut open: lumen y 306..372"""
    n1,n2,n3=N1,N2,N3;yt=300+3*np.sin(X_/38.);yb=384+3*np.sin(X_/44.+1);m=(Y_>yt-15)&(Y_<yb+15);im=np.zeros((H,W,3),np.uint8);lum=(Y_>yt)&(Y_<yb);u=(Y_-yt)/(yb-yt);im[lum]=ramp(np.clip(.34-.20*np.abs(u-.45)*2+.05*n2+.03*n1,0,.99),hx('1a0420 360a34 5a1444 7e2254 a63a64'),.9)[lum]
    w=m&~lum;d=np.where(Y_<=yt,yt-Y_,Y_-yb);v=.66-.022*d+.07*np.sin(X_*.55+n3*2)*(d>5)+.05*n1-.12*(Y_>yb);im[w]=ramp(np.clip(v,0,.99),hx('160a34 2a1c60 44388e 6a62ba 9a98dc cdd0f4 f4f6ff'),.8)[w];k=w&(d<4);im[k]=ramp(np.clip(.55+.18*((X_/13)%1)+.1*n1,0,.99),hx('5a1440 9a3462 d06a86 f2a8b0 ffdcd8'),.7)[k];k=w&(np.abs(d-4.5)<.6);im[k]=(30,10,40);k=(np.abs(d-15)<1)&~lum;im[k&m]=(12,4,20);nuc=(np.hypot((X_%26)-13,(d-2.2)*2.2)<4.)&w&(d<4);im[nuc]=(110,30,96);return dict(im=im,m=m,lum=lum)
VH_=cache('vh',_vh)
BGN=bgd('0a0a20 121434 1c204c 2a3168 3c4788',5,glow=(150,150,120))
SHY=-38
GX,GY=NEA['gc'][0],NEA['gc'][1]+SHY;SX,SY=NEA['st'][0],NEA['st'][1]+SHY;SLT=(GX-15,GY+4)
def near(t,sway=0.,dim=0.,op=0.,cells=1.,sl=True,lifted=0.,brk=0.):
    im=BGN.copy();lay(im,NEA['b'],0,SHY)
    if dim>0:k=NEA['b']['m'];k=np.roll(k,SHY,0);im[k]=np.clip(im[k]*(1-.35*dim)+np.array([26,20,60])*.35*dim,0,255).astype(np.uint8)
    g=NEA['g'];a=math.radians(sway);A=np.float32([[cos(a),sin(a),0],[-sin(a),cos(a),0]]);p=np.array([NEA['st'][0],NEA['st'][1]]);A[:,2]=np.array([SX,SY])-A[:,:2]@p;ai=cv2.warpAffine(g['im'],A,(W,H),flags=0);am=cv2.warpAffine(g['m'].astype(np.uint8),A,(W,H),flags=0)>0
    s=np.roll(np.roll(am,6,0),6,1)&~am;im[s]=(im[s]*.6).astype(np.uint8);im[ringout(am)]=(24,4,16);im[am]=ai[am] if dim<=0 else np.clip(ai[am]*(1-.55*dim)+np.array([92,86,130])*.5*dim,0,255).astype(np.uint8)
    q=A[:,:2]@np.array([NEA['gc'][0]-15,NEA['gc'][1]+4])+A[:,2]
    if sl:slot(im,q[0],q[1],op,32,15,dim)
    k=VH_['m'];im[k]=VH_['im'][k]
    for i in range(16):
        x=(flaot(i)*360+t*62*(.8+.4*flaot(i,.37)))%360-30;y=322+44*flaot(i,.754)+3*sin(t*2+i);disp(im,RCS[int(t*9+i*5)%24],x,y,.95)
    for i in range(7):disp(im,SAL[4+i%2],(flaot(i,.42)*340+t*55)%340-20,318+52*flaot(i,.29),1,t*40+i*50)
    return im,(q[0],q[1])
def letters(im,t,q,t0,t1,every=.62,g=False):
    """post drops from the slot into the vein and floats off to the right"""
    n=0;s=t0
    while s<min(t,t1):
        d=t-s
        if d<3.4:
            if d<.75:u=d/.75;x=q[0]-2+3*sin(d*9);y=q[1]+6+ (326-q[1])*u**1.7;r=18*sin(d*8+n)
            else:x=q[0]-2+(d-.75)*92;y=326+(20+16*(n%3))*ss(d,.75,1.4)+3*sin(d*4+n);r=14*sin(d*3+n)
            disp(im,EV[g]['m'],x,y,1.,r,shade=2)
        s+=every;n+=1
# ------------------------------------------------------------------ glass body
def _bodyim():
    im=bgd('050716 0a1030 121c48 1c2c64 2a4186',4,glow=(150,250,150))
    for g_ in range(0,W,30):im[:,g_][DM[:,g_]<.35]=(34,52,104)
    for g_ in range(0,H,30):im[g_][DM[g_]<.35]=(34,52,104)
    d=BOD['skin'];l=d['im'].mean(-1)/255.;z=ramp(np.clip(.08+.62*l,0,.99),hx('081634 0e2a58 184684 2a6cb0 5aa0d8 a4d8f6'),.9);m=d['m'];im[m]=z[m]
    k=X_*0;e=ringout(m)&(X_>1)&(X_<W-2);im[e]=(130,226,250);lay(im,BOD['kid']);lay(im,BOD['brain'],al=.86);return im
BIM=cache('bim',_bodyim);PT_=BOD['pt']
RT={s:bez([PT_['pit'],(152,165),PT_['neck'],PT_['aor0'],(155,300),(155,362),PT_['aor1']],50).tolist()+bez([PT_['aor1'],PT_['h'+s],PT_['k'+s]],14).tolist() for s in 'LR'}
def body(t,t0,go=True):
    im=BIM.copy();x,y=PT_['pit'];glow(im,x,y,16+3*sin(t*9),(255,130,90),.8);cv2.circle(im,(int(x),int(y)),4,(60,6,20),-1);cv2.circle(im,(int(x),int(y)),3,(255,110,90),-1)
    # carotid/neck stretch of the route, dotted
    for i in range(0,34,3):p=RT['L'][i];im[int(p[1]):int(p[1])+2,int(p[0])-1:int(p[0])+1]=(236,96,96)
    for i in range(9):
        d=(t-t0)*.95-i*.16
        if not go or d<0 or d>1.0:
            if d>1 and d<1.35:
                for s in 'LR':glow(im,*PT_['k'+s],26,(255,226,140),.6*(1-(d-1)/.35))
            continue
        P=RT['LR'[i%2]];q=d*(len(P)-1);a=int(q);u=q-a;b=min(a+1,len(P)-1);x=P[a][0]*(1-u)+P[b][0]*u;y=P[a][1]*(1-u)+P[b][1]*u;disp(im,EV[False]['s'],x,y,1,12*sin(t*7+i),shade=1)
    return im
# ------------------------------------------------------------------ the collecting tube: lumen | cells | blood
CY=[70+130*k for k in range(-1,5)]
def _tube():
    n1,n2,n3=N1,N2,N3;im=np.zeros((H,W,3),np.uint8);wob=3*np.sin(Y_/31.)+1.5*np.sin(Y_/13.)
    ax=113+4*np.cos((Y_-70)/130*2*pi)+0*wob;bx=196+1.5*np.sin(Y_/40.);lw=20+3*np.sin((Y_+20)/130*2*pi)
    # tube water
    k=(X_>lw)&(X_<ax);u=(X_-lw)/(ax-lw);im[k]=ramp(np.clip(.30+.34*np.sin(pi*np.clip(u,0,1))+.05*n2+.03*NV,0,.99),hx('082a3c 0e4a60 1a7488 3aa0ac 74c8c8'),.9)[k]
    def cellp(x0,x1,sgn):
        """one row of tall cells"""
        fy=((Y_-5)%130);kk=np.floor((Y_-5)/130);w=(x1-x0);ux=(X_-x0)/w;d=np.minimum(np.minimum(fy,130-fy),np.minimum(X_-x0,x1-X_));v=.56+.05*n1+.07*n2-.10*ux-.12*(fy/130)+.05*np.sin(kk*2.1)-.20*np.exp(-d/3.)+.06*np.sin(X_*.5+n2*2+Y_*.12);return v,d,fy
    v,d,fy=cellp(ax,bx,1);k=(X_>=ax)&(X_<bx);P=hx('3a0e28 6a1e3a 9e3a4c c85e5c e68a72 f6b690 ffdcb8 fff2dc');im[k]=ramp(np.clip(v,0,.99),P,.85)[k];j=k&(np.minimum(fy,130-fy)<1.6);im[j]=(52,10,34);j=k&(np.abs(np.minimum(fy,130-fy)-3)<.8);im[j]=(255,206,166)
    # brush of short folds on the tube side, deep folds on the blood side
    j=k&(X_<ax+5);im[j]=ramp(np.clip(.72+.22*np.sin(Y_*1.5),0,.99),hx('7a2c4a b85668 e88c84 ffc8a4 fff0d8'),.6)[j];j=k&(np.abs(X_-ax)<1);im[j]=(48,8,32);j=k&(X_>bx-14)&(np.sin(Y_*.9+n2)>.72);im[j]=(168,70,84)
    r=np.random.default_rng(6)
    for cy in CY:
        q=np.hypot((X_-150)/21,(Y_-(cy+48))/15);z=(q<1.08)&k;im[z]=(60,14,60);z=(q<1)&k;im[z]=ramp(np.clip(.52-.30*((X_-150)/21*.6+(Y_-cy-48)/15*.7)+.10*n1,0,.99),hx('3a1056 5e2482 8a46ac b678d0 dcb0ea f6e2ff'),.8)[z];z=np.hypot(X_-156,Y_-(cy+51))<4.5;im[z]=(70,22,96)
        for _ in range(9):
            x,y=r.uniform(126,184),cy+r.uniform(-54,60)
            if abs(y-cy+22)<18 or (abs(y-cy-48)<20 and abs(x-150)<28) or (x>168 and abs(y-cy-12)<18):continue
            a=int(r.integers(180));cv2.ellipse(im,(int(x),int(y)),(6,3),a,0,360,(96,22,44),-1);cv2.ellipse(im,(int(x),int(y)),(5,2),a,0,360,(246,150,108),-1);cv2.ellipse(im,(int(x),int(y)),(3,0),a,0,360,(150,50,62),1)
    # far wall of the tube
    v,d,fy=cellp(-60*np.ones_like(X_),lw,-1);k=X_<=lw;im[k]=ramp(np.clip(v+.05,0,.99),P,.85)[k];j=k&(np.minimum(fy,130-fy)<1.6);im[j]=(52,10,34);j=k&(X_>lw-5);im[j]=ramp(np.clip(.66+.22*np.sin(Y_*1.5+1),0,.99),hx('7a2c4a b85668 e88c84 ffc8a4 fff0d8'),.6)[j];im[k&(X_>lw-1)]=(48,8,32)
    # basement membrane, thin gap, vessel wall, blood
    k=(X_>=bx)&(X_<bx+3);im[k]=(250,214,160);k=(X_>=bx+3)&(X_<bx+10);im[k]=ramp(np.clip(.4+.08*n1,0,.99),hx('140a2e 241648 3a2a68 584690'),.8)[k];k=(X_>=bx+10)&(X_<bx+17);im[k]=ramp(np.clip(.60+.16*np.sin(Y_/9.)+.06*n1,0,.99),hx('4a1034 8a2c50 c45c70 ee9a98 ffd4c8'),.7)[k];k=(X_>=bx+17);im[k]=ramp(np.clip(.40-.0022*(X_-bx-17)+.05*n2+.03*n1,0,.99),hx('1c0416 3a0a22 5e1430 862440 b03c50'),.9)[k]
    for y in range(20,H,58):cv2.ellipse(im,(int(bx[y,0])+13,y),(3,9),0,0,360,(104,26,86),-1);cv2.ellipse(im,(int(bx[y,0])+12,y-2),(1,4),0,0,360,(198,110,180),-1)
    for x in(3,10,17):
        z=np.abs(X_-bx-x)<.6;im[z]=(34,8,30)
    # basal pores (always open): a gap opposite each gate
    for cy in CY:
        y=cy-22;z=(np.abs(Y_-y)<6)&(X_>bx-5)&(X_<bx+18);im[z]=ramp(np.clip(.5+.1*n1,0,.99),hx('4a1a40 7a3458 a85a70'),.7)[z]
        for s in(-7,7):cv2.circle(im,(int(bx[int(cl(y,0,H-1)),0])+1,int(y+s)),3,(40,10,30),-1);cv2.circle(im,(int(bx[int(cl(y,0,H-1)),0])+1,int(y+s)),2,(120,220,214),-1)
        z=(np.abs(Y_-y)<4+.8*np.sin(X_*.3))&(X_>118)&(X_<bx-5);im[z]=ramp(np.clip(.62+.08*n1,0,.99),P,.7)[z]
    return dict(im=im)
TBI=cache('tube',_tube)['im']
DORP=hx('04263a 0a5068 1a8a9c 4cc4c8 a8f0e8 f4fffc')
def gate(im,y,o,t=0):
    """twin sluice doors in the tube-side membrane; o 0 shut .. 1 open"""
    y=int(y);x0,x1=104,128
    if y<-20 or y>H+20:return
    y0=max(0,y-19);y1=min(H,y+20);im[y0:y1,x0-2:x1+2]=(18,8,24);yy=np.arange(y0,y1)[:,None]-y;xx=np.arange(x0,x1)[None]-x0;v=.62-.012*yy-.010*xx+.0*xx;fr=ramp(np.clip(np.broadcast_to(v,(y1-y0,x1-x0)),0,.99),BRP,.6);im[y0:y1,x0:x1]=fr
    a,b=max(0,y-13),min(H,y+14);im[a:b,x0+0:x1]=ramp(np.full((b-a,x1-x0),.46+.2*o),hx('061c30 0c4460 1c7e9c 5cc4d8'),.8)
    g=int(round(13*(1-o)))
    if g>0:
        for s in(-1,1):
            p0,p1=(y-13,y-13+g) if s<0 else (y+14-g,y+14);p0,p1=max(0,p0),min(H,p1)
            if p1>p0:
                q=np.arange(p0,p1)[:,None];im[p0:p1,x0+4:x1-4]=ramp(np.clip(np.broadcast_to(.66-.02*(np.arange(x1-x0-8)[None])+.10*((q%4)<1),(p1-p0,x1-x0-8)),0,.99),DORP,.6);e=p1-1 if s<0 else p0;im[e,x0+4:x1-4]=(8,20,34)
        if o<.05:im[y-1:y+1,x0+5:x1-5]=(8,20,34);cv2.circle(im,(x0+12,y),3,(20,8,20),-1);cv2.circle(im,(x0+12,y),2,(255,220,110),-1)
def tube(t,op=(0,)*6,topen=None,tclose=None,sl=None,rush=.5,nsalt=10,nwat=6,env_=(),posts=None):
    """op: opening per gate; topen/tclose limit the crossing water; env_: [(cell,green,arrive time)] """
    im=TBI.copy()
    for i in range(int(26+30*rush)):                       # water running down the tube
        sp=70+120*rush;x=30+72*flaot(i);y=(flaot(i,.3819)*560+t*sp*(.85+.3*flaot(i,.71)))%560-20
        if rush>.45:
            y0=int(max(0,y-10-14*rush));xi=int(x);R=im[y0:int(max(0,min(H,y))),xi:xi+2];R[:]=(150,226,236)
        disp(im,WAT[4+i%3],x,y)
    for i in range(15):                                    # red cells going up
        x=226+68*flaot(i,.7548);y=540-((flaot(i)*580+t*46*(.8+.4*flaot(i,.37)))%580);disp(im,RCS[int(t*8+i*7)%24],x,y,1.)
    for i in range(int(nwat)):disp(im,WAT[4],224+70*flaot(i,.51),540-(flaot(i,.33)*580+t*52)%580)
    for i in range(int(math.ceil(nsalt))):
        k=min(1,nsalt-i);disp(im,SAL[5+i%2],222+72*flaot(i+3,.6180339),540-(flaot(i,.4567)*580+t*40)%580,.3+.7*k,sin(t+i)*30)
    for j,cy in enumerate(CY):
        o=op[j] if j<len(op) else 0;y=cy-22;gate(im,y,o,t)
        if topen is not None and o>.2:
            for i in range(4):
                rate=.85;ph=t*rate+i/4+j*.13;u=ph%1;s=t-u/rate
                if s<topen-.05 or (tclose and s>tclose):continue
                P=[(58,y-46),(96,y-6),(116,y),(160,y+2*sin(t*6)),(204,y),(236,y-14),(250+10*(i%2),y-70)];q=u*6;a=min(5,int(q));f=q-a;x=P[a][0]*(1-f)+P[a+1][0]*f;yy=P[a][1]*(1-f)+P[a+1][1]*f;disp(im,WAT[5],x,yy)
        so=(sl[j] if sl else 0);sy=cy+12;slot(im,190,sy,so,17,30) if 0 else vslot(im,192,sy,so)
    for j,g,ta in env_:
        d=t-ta;cy=CY[j]+12
        if d<-.9:continue
        if d<0:u=1+d/.9;x=lp(262,226,ss(u,.4,1));y=lp(cy+190,cy,ss(u,0,1));r=20*(1-u)*sin(t*8);disp(im,EV[g]['m'],x,y,1.1,r,shade=2)
        else:
            e=EV[g]['m'];w=e['m'].shape[1];k=ss(d,0,.22);x=226-34*k;cut_=int(w*1.0*min(1,k*1.02));m=e['m'].copy();m[:,:cut_]=False
            if m.any():disp(im,dict(im=e['im'],m=m),x+0*cut_,cy)
            if d<.5:glow(im,190,cy,34,(255,230,140) if not g else (130,255,190),.9*(1-d/.5))
    return im
def vslot(im,x,y,o):
    """letterbox on the blood side, seen side on: a brass throat that lights when mail goes in"""
    x,y=int(x),int(y);h,w=26,22
    if y-h//2<0 or y+h//2>=H:return
    y0,x0=y-h//2,x-w//2+6;im[y0-1:y0+h+1,x0-1:x0+w+1]=(20,8,14);yy,xx=np.mgrid[0:h,0:w].astype(float);im[y0:y0+h,x0:x0+w]=ramp(np.clip(.74-.014*yy-.012*xx,0,.99),BRP,.6);a=int(3+3*o);im[y-a-1:y+a+1,x0+4:x0+w]=(10,4,12)
    if o<.5:im[y-a:y+a,x0+w-5:x0+w-1]=(196,146,52);im[y-a:y+a,x0+w-2]=(255,236,160)
    else:im[y-a:y+a,x0+6:x0+w-1]=ramp(np.full((2*a,w-7),.6),hx('8a5a10 e0b040 fff0a0'),.6)
# ------------------------------------------------------------------ blood, close up
def _bb(p,s):return ramp(np.clip(.44+.10*N3+.06*N2+.03*N1+.16*np.exp(-((X_-90)**2+(Y_-150)**2)/26000),0,.99),hx(p),.9).astype(np.uint8)
BB1=cache('bb1',lambda:_bb('26041a 4a0c26 741a34 9e2e42 c44c54',1));BB2=cache('bb2',lambda:_bb('0c1a44 1c3066 384a86 5e6aa6 8c92c2',2))
def blood(t,kind,k=1.):
    im=(BB1 if kind=='salt' else BB2).copy();n=17 if kind=='salt' else 10
    for i in range(n):x=(flaot(i)*360+t*22)%360-30;y=(flaot(i,.7548)*580-t*14*(1+flaot(i,.3)))%580-30;disp(im,RCS[int(t*5+i*7)%24],x,y,1.9)
    if kind=='salt':
        for i in range(int(12+26*k)):disp(im,SAL[6],(flaot(i,.414)*330+t*16)%330-15,(flaot(i,.6457)*560+t*8)%560-20,1.3,30*sin(t+i))
    else:
        for i in range(int(34+60*k)):disp(im,WAT[6],(flaot(i,.414)*330+t*26)%330-15,(flaot(i,.6457)*560-t*30)%560-20,1.+.5*flaot(i,.2))
        for i in range(3):disp(im,SAL[6],(flaot(i,.51)*330+t*16)%330-15,150+90*i+8*sin(t+i),1.3,30*sin(t+i))
    return im
# ------------------------------------------------------------------ kitchen/lab counter
def _cnt():
    im=bgd('0c2436 143a50 20566c 347a8c 58a0a8',9,glow=(90,130,130));fx,fy=X_%30,Y_%30;j=(fx<1)|(fy<1);im[j&(Y_<400)]=(im[j&(Y_<400)]*.72).astype(np.uint8);j=((fx-1)<1.5)|((fy-1)<1.5);j&=(Y_<400)&~((fx<1)|(fy<1));im[j]=np.clip(im[j]*1.25+8,0,255).astype(np.uint8)
    k=Y_>=356;im[k]=ramp(np.clip(.62-.0016*(Y_-356)+.09*np.sin(Y_*.8+4*N3+X_*.02)+.05*NH,0,.99),PALW,.8)[k];k=(Y_>=352)&(Y_<356);im[k]=(255,226,178);k=(Y_>=424)&(Y_<430);im[k]=(60,24,20);return im
PALW=hx('3a1a1c 6a3428 965238 c07a4e e2a672 f8d2a2')
CNT=cache('cnt',_cnt)
def cylr(im,x0,x1,y0,y1,p,v0=.62,al=None,rb_=0):
    """upright cylinder band with soft side light"""
    x0,x1,y0,y1=[int(a) for a in(x0,x1,y0,y1)]
    if y1<=y0:return
    u=(np.arange(x0,x1)-x0+.5)/(x1-x0)*2-1;v=v0-.42*u*np.abs(u)*1.-.22*u*u+.20*np.exp(-((u+.52)/.13)**2);z=ramp(np.clip(np.repeat(v[None],y1-y0,0),0,.99),p,.7);R=im[y0:y1,x0:x1];R[:]=z if al is None else (R*(1-al)+z*al).astype(np.uint8)
def glassw(im,x,y,lev,t,w=74,h=104):
    x0,x1=x-w//2,x+w//2;sh=np.hypot((X_-x-14)/(w*.72),(Y_-y)/9)<1;im[sh&(DM<.7)]=(im[sh&(DM<.7)]*.55).astype(np.uint8);im[y-h-1:y+3,x0-3:x1+3]=(20,20,34);im[y-h:y,x0:x1]=CNT[y-h:y,x0:x1];cylr(im,x0-1,x1+1,y-h,y+1,GLP,.6,.5);wy=int(y-6-(h-22)*lev)
    if lev>0:cylr(im,x0+3,x1-3,wy,y-5,CLR,.64);cv2.ellipse(im,(x,wy),(w//2-4,4),0,0,360,(246,253,255),-1);cv2.ellipse(im,(x,wy),(w//2-4,4),0,0,360,(120,170,190),1)
    cv2.ellipse(im,(x,y-h),(w//2+1,5),0,0,360,(20,20,34),3);cv2.ellipse(im,(x,y-h),(w//2+1,5),0,0,360,(236,248,252),1);im[y-h+8:y-8,x0+5:x0+8]=(255,255,255);return wy
def tap(im,x,y,t,run,ybot):
    for (a,b,c,d) in((x-62,x+8,y-42,y-22),):im[c-2:d+2,a-2:b+2]=(24,12,18);zz=np.repeat(np.linspace(.92,.25,d-c)[:,None],b-a,1);im[c:d,a:b]=ramp(zz,BRP,.6)
    im[y-32:y+2,x-12:x+14]=(24,12,18);cylr(im,x-10,x+12,y-34,y,BRP,.62);im[y-60:y-42,x-34:x-22]=(24,12,18);cylr(im,x-32,x-24,y-60,y-42,BRP,.6);im[y-68:y-58,x-54:x-2]=(24,12,18);im[y-66:y-60,x-52:x-4]=ramp(np.repeat(np.linspace(.9,.4,6)[:,None],48,1),BRP,.6)
    if run:
        for yy in range(y,int(ybot)):q=int(1.6*sin(yy*.22-t*30));im[yy,x-4+q:x+6+q]=(196,232,244);im[yy,x-2+q:x+1+q]=(255,255,255)
# ------------------------------------------------------------------ kidney
def _kd():
    im=bgd('10061e 1e0c34 301650 482672 68409a',11,glow=(150,250,140));lay(im,KID['kidA']);return im
KDI=cache('kdi',_kd)
KM=KID['kid']['m'];KCX=[float(np.nonzero(KID['cut']['m'])[1].mean()),float(np.nonzero(KID['cut']['m'])[0].mean())]
def kidney(t,cut=0.,wet=0.):
    im=KDI.copy()
    if cut>0:lay(im,KID['cut'],al=cut)
    return im
