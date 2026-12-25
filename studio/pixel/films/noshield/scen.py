import sys;sys.path[:0]=['/home/claude/px/vid/noshield','/home/claude/px']
from kit import *
import kit
D_='/home/claude/px/vid/noshield/';A_=D_+'a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
HK,EY,TB,BO,SP,BE,KY,BT,CE,SH,WL,GH_,OR,MI,SADU=[pk(n) for n in('hook','eyes','table','bowls','spoon','bean','key','bottle','cells','shield','wall','ghost','org','misc','sadu')]
_s=open('/home/claude/px/vid/latebill/scen.py').read();_a=_s.index('X,Y=X_,Y_');_b=_s.index('near=lambda');exec(_s[_a:_b]);_a=_s.index('def halo(');_b=_s.index('def _room()');exec(_s[_a:_b])
for k in CE:
    if k[0] in 'rb':
        for q in CE[k]:q['im']=dclip(q['im']*np.array([.98,.80,.80]))
NEW=lambda c:np.full((H,W,3),c,np.uint8)
RUST=(236,120,36);YE=(250,206,50);BLUS=(70,160,250)
def k1(t,ks):return float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
# ------------------------------------------------ yellow skin and eyes
SCY=hx('6e4c06 a87a0c d6a81a f0ca36 fbe466 fdf2a0')
_Y={}
def yel(name,q,k,kskin=None):
    """whites to gold, skin towards yellow; k 0..1 in 8 steps"""
    ke=int(round(cl(k)*8));ks_=int(round(cl(k*.8 if kskin is None else kskin)*8))
    if ke==0 and ks_==0:return q
    key=(name,ke,ks_)
    if key not in _Y:
        a=q['im'].astype(float).copy();s=q['sk'];f=ks_/8;a[s]=a[s]*(1-f*np.array([.03,.07,.50]))+f*np.array([8,10,0])
        g=(q['im']@np.array([.3,.59,.11]))/255.;y=rp(g*.92,SCY);m=q['sc']&(TL[:g.shape[0],:g.shape[1]]<ke/8+.001)&(g>.35);a[m]=y[m];_Y[key]=dict(q,im=dclip(a))
    return _Y[key]
# ------------------------------------------------ rooms
def _soft():
    b=TB['bg'][:300].astype(float);b=cv2.resize(b,(H*300//300,H),interpolation=0)[:,110:410];a=cv2.GaussianBlur(b,(0,0),3.0);a=np.floor(a/14+TL[:H,:W,None]*.9)*14;return dclip(a*np.array([.72,.80,.86]))
SOFT=_soft()
def table(t,boy,friend,lv,yk=0.):
    im=TB['bg'].copy();paste(im,friend,0,1.2*math.sin(t*2.3+1));paste(im,yel(id(boy),boy,yk) if yk else boy,0,1.2*math.sin(t*2.1));fr=TB['fr'];k=fr&(Y>TB['bw'][0]['o'][1]+30);im[k]=TB['bg'][k]
    if lv is not None:paste(im,TB['bwf']);paste(im,TB['bw'][lv])
    return im
def cloth(dx=0,dy=0):
    y0=int(dy)%160;return SADU[y0:y0+H,60+int(dx):60+int(dx)+W].copy()
def steam(im,t,cx,cy,n=9,col=(255,246,226),h=110,w=60):
    for i in range(n):
        p=(t*.34+i/n)%1;halo(im,cx+w*math.sin(i*2.4)+9*math.sin(t*1.7+i*3+p*5),cy-h*p,8+13*p,col,.26*(1-p)*min(1,p*5))
# ------------------------------------------------ inside the vessel
PLA=hx('04091e 081634 0d264c 143a64 1e507a 2e6a8e 4c8aa4');_n1=noise(700,900,14,3);_n2=noise(700,900,4,4)
WALLP=[dict(im=dclip(WL['w%d'%i]['im']*np.array([.95,.62,.52])),m=WL['w%d'%i]['m'],o=WL['w%d'%i]['o']) for i in range(3)]
def plasma(t,warm=0.,wall=True,n=16,seed=2,speed=1.):
    s=int(t*26*speed)%500;v=.34+.10*_n1[60:60+H,s:s+W]+.05*_n2[90:90+H,(s*2)%560:(s*2)%560+W]+.16*np.exp(-((Y-250)/150.)**2);im=rp(v,PLA)
    if warm>0:g=rp(v*1.05+.08,hx('2a1402 583006 8c560a b87e14 dcaa28 f2ce54 fce890'));im=dclip(im*(1-warm)+g.astype(float)*warm)
    r=np.random.default_rng(seed)
    for i in range(n):
        z=r.uniform(.3,.8);x=(r.uniform(0,360)+t*speed*70*z)%360-30;y=r.uniform(60,470)+5*math.sin(t*1.3+i);st(im,CE['r20' if z<.55 else 'r30'][(i+int(t*3+i))%8],x,y,1.,tint=(.40+.4*z,.42+.3*z,.62+.2*z))
    if wall:
        for i in range(-1,5):
            for y,o in((44,0),(478,34)):st(im,WALLP[i%3],i*74+o+30-(0),y,1.12);
    return im
def shield(im,x,y,s,t,power,kind='full',spin=1.,rim=False):
    """plates: solid round the rim, see-through over the cell"""
    if power<=0:return
    L=SH[kind];q=L[int(t*8*spin)%10];h,w=q['m'].shape;S=(max(2,int(w*s)),max(2,int(h*s)));a=cv2.resize(q['im'],S,interpolation=0);m=cv2.resize(q['m'].astype(np.uint8),S,interpolation=0)>0;r=cv2.resize(q['rr'],S,interpolation=0);x0=int(round(x+(q['o'][0]-115)*s));y0=int(round(y+(q['o'][1]-115)*s));yy,xx=np.mgrid[0:S[1],0:S[0]];d=TL[(yy+y0)%600,(xx+x0)%450];al=(np.where(r>.86,1.05,0.) if rim else np.where(r>.80,1.05,np.where(r>.66,.62,.24 if kind=='full' else .55)))*power;paste(im,dict(im=a,m=m&(d<al),o=(x0,y0)))
def hero(im,x,y,s,t,kind='big',clump=0.,seed=3,tint=None):
    L=CE[kind];q=L[int(t*7)%len(L)];st(im,q,x,y,s,tint=tint)
    if clump>0:clumps(im,x,y,s,t,clump,seed)
CLP=hx('0c0206 1e040c 380a16 561424 7a2436 a84654')
CC=[(28,.66,1.),(152,.64,.9),(258,.66,.85),(330,.60,.7)]
def clumps(im,x,y,s,t,k,seed=3,dots=True):
    """scattered pigment gathers into dark lumps stuck to the inside of the wall"""
    r=np.random.default_rng(seed);R=81*s
    if dots:
        for i in range(70):
            a,q=r.uniform(0,6.28),math.sqrt(r.random())*.78;p0=np.array([math.cos(a)*q,-math.sin(a)*q*.96]);c=CC[i%4];e=np.array([math.cos(math.radians(c[0]))*c[1],-math.sin(math.radians(c[0]))*c[1]])+r.normal(0,.07,2);u=ss(k,.0+.25*r.random(),.65+.3*r.random());p=(p0*(1-u)+e*u)*R+[x,y]+[1.2*math.sin(t*5+i),1.2*math.cos(t*4+i)];z=2 if s>.5 else 1;c_=(150-int(100*u),20,34-int(14*u));cv2.circle(im,(int(p[0]),int(p[1])),z+1,(60,6,16),-1);cv2.circle(im,(int(p[0]),int(p[1])),z,c_,-1)
    for a,q,z in CC:
        g=ss(k,.35,1.)*z*13*s
        if g>1.5:M.blob(im,x+math.cos(math.radians(a))*q*R,y-math.sin(math.radians(a))*q*R,g*1.15,g,CLP,(10,2,6))
def rustp(im,x,y,r,t,i=0):
    """one jagged rust spark"""
    a=np.arange(12)*np.pi/6+t*3+i;R=np.where(np.arange(12)%2==0,r,r*.48);P=np.stack([x+R*np.cos(a),y+R*np.sin(a)],1).round().astype(np.int32);cv2.fillPoly(im,[P],(236,112,30));cv2.polylines(im,[P],True,(70,18,4),1);cv2.circle(im,(int(x),int(y)),max(1,int(r*.36)),(255,214,120),-1)
def oxy(im,x,y,s=6):
    for d in(-.6,.6):M.blob(im,x+d*s,y,s*.82,s*.82,OX,(6,20,46))
def puff(im,x,y,q,r=60,n=26,seed=1,col=((150,20,34),(236,78,62),(255,170,140))):
    """soft burst: ring of membrane beads and a cloud of pigment"""
    g=np.random.default_rng(seed);u=1-(1-cl(q))**2.2;halo(im,x,y,r*(1.1+.9*u),(214,60,54),.95*(1-cl(q))**1.3);halo(im,x,y,r*(.5+.6*u),(255,170,140),.8*(1-cl(q))**2)
    for i in range(n):
        a=i/n*6.283+g.uniform(-.1,.1);R=r*(.30+1.15*u*g.uniform(.25,1.15));z=max(1,(1-q)*9*g.uniform(.25,1.2));X0,Y0=x+R*math.cos(a),y+R*math.sin(a)*.94;cv2.circle(im,(int(X0),int(Y0)),int(z)+1,(54,6,16),-1);cv2.circle(im,(int(X0),int(Y0)),int(z),col[i%3],-1)
def pig(im,t,n,yk,x0=150,y0=250,sp=170,seed=5,vy=0.):
    """free pigment: red specks that turn gold"""
    r=np.random.default_rng(seed)
    for i in range(n):
        a,q=r.uniform(0,6.28),r.random()**.5*sp;x=x0+q*math.cos(a)+8*math.sin(t*1.7+i);y=y0+q*1.35*math.sin(a)+8*math.cos(t*1.4+i*2)+vy;k=ss(yk,r.uniform(0,.6),r.uniform(.6,1.));z=int(r.choice([3,4,5]));c=(int(lp(206,250,k)),int(lp(34,206,k)),int(lp(44,46,k)));cv2.circle(im,(int(x),int(y)),z+1,(int(lp(60,110,k)),int(lp(6,64,k)),12),-1);cv2.circle(im,(int(x),int(y)),z,c,-1);cv2.circle(im,(int(x)-1,int(y)-1),max(0,z-3),(255,int(lp(160,250,k)),int(lp(150,190,k))),-1)
# ------------------------------------------------ score
def hud(v,red,yelk,t,x=10,y=24):
    w,h=250,52;v[y+4:y+h+4,x+4:x+w+4]=(v[y+4:y+h+4,x+4:x+w+4]*.35).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(6,10,24);v[y:y+h,x:x+w]=(14,28,52);v[y:y+2,x:x+w]=(70,130,180)
    for j,(n,val,c,cd) in enumerate((('RED CELLS',red,(232,62,58),(70,22,34)),('YELLOW',yelk,(246,202,46),(66,52,16)))):
        yy=y+14+j*24;txt(v,(x+7,yy),n,VT(32),(236,240,244),'lm')
        for i in range(12):
            X0=x+124+i*10;on=val*12>i+.02;v[yy-7:yy+7,X0:X0+8]=(4,8,18);v[yy-6:yy+6,X0+1:X0+7]=c if on else cd
            if on:v[yy-6:yy-4,X0+1:X0+7]=dclip(np.array(c)+60)
def chip(v,x,y,s,col=(20,30,60),fg=(250,246,232)):
    I=ImageDraw.Draw(Image.fromarray(v));w=int(I.textlength(s,font=VT(32)))+14;x=int(x-w/2);y=int(y);v[y+3:y+27,x+3:x+w+3]=(v[y+3:y+27,x+3:x+w+3]*.4).astype(np.uint8);v[y-2:y+26,x-2:x+w+2]=(8,8,18);v[y:y+24,x:x+w]=col;txt(v,(x+w//2,y+12),s,VT(32),fg,'mm')
# ------------------------------------------------ tea glass (waisted) built on the cup painter
TEA=hx('1c0802 3c1206 6a240a 9a3e10 c86420 ec9444 ffcc8c')
def istikan(im,cx,by,s,t,level=.80):
    """small waisted tea glass on a saucer"""
    yy,xx=np.mgrid[0:H,0:W].astype(float);shadow(im,cx+8,by+8,s*.95,s*.26,.7)
    e=np.hypot((xx-cx)/(s*.80),(yy-by-3)/(s*.20));k=e<1.04;im[k]=(40,44,70);k=e<1;im[k]=rp(.80-.25*(xx-cx)/s-.2*(e>.8)*((yy-by)>0),hx('5a6a90 8ea0c0 c0cede e6eef4 ffffff'))[k];k=(e<.86)&(e>.80);im[k]=(196,44,58)
    h=s*1.55;vv=np.clip((by-yy)/h,0,1);hw=s*(.34+.02*np.cos(vv*9.)-.085*np.exp(-((vv-.52)/.18)**2)+.10*vv**2.5+.03*np.exp(-((vv-.18)/.16)**2));u=(xx-cx)/hw;c=np.sqrt(np.clip(1-u*u,0,1));body=(np.abs(u)<1)&(yy>by-h)&(yy<by+s*.05*c);o=(np.abs(xx-cx)<hw+2)&(yy>by-h-1)&(yy<by+s*.06*c+2);im[o]=(40,30,50);im[body]=dclip(im[body]*.2+rp(.66-.25*u+.1*c,hx('7aa0bc a8c8da d2e6ee f2fafc ffffff'))[body]*.8)
    ys=by-h*level;liq=(np.abs(xx-cx)<hw-3)&(yy>ys)&(yy<by-3+s*.04*c);im[liq]=rp(.40-.22*u+.12*c+.05*np.sin(yy*.3+t*3)+.38*np.exp(-((u+.55)/.13)**2)+.25*np.exp(-((vv-.08)/.10)**2),TEA)[liq]
    e=np.hypot((xx-cx)/(s*(.34+.045)-2),(yy-ys)/(s*.075));k=e<1;im[k]=rp(.72-.3*(xx-cx)/s,TEA)[k];k=(e<1)&(e>.86);im[k]=(255,206,140);er=np.hypot((xx-cx)/(s*.445),(yy-by+h)/(s*.09));k=(er<1)&(er>.86);im[k]=(255,255,255)
COLA[:]=TEA
# ------------------------------------------------ papers
def paper(im,cx,y0,w,h,rot=0.):
    pass
def slip(v,x,y,h,res=None,q=1.,rc=(20,140,96)):
    """lab slip printing downwards; res word and stamp size q"""
    w=206;h=int(h);v[max(0,y+5):y+h+5,x+5:x+w+5]=(v[max(0,y+5):y+h+5,x+5:x+w+5]*.4).astype(np.uint8);P=np.full((190,w,3),(250,248,240),np.uint8);P[:, :3]=(206,206,210);P[:,-3:]=(206,206,210);P[8:38,8:w-8]=(24,74,120);txt(P,(w//2,23),'G6PD TEST',VT(32),(255,255,250),'mm')
    for i,yy in enumerate((52,64)):P[yy:yy+4,14:14+(150,110)[i]]=(190,196,206)
    P[80:82,12:w-12]=(150,160,176);P[84:142,12:w-12]=(230,238,240)
    if res:
        txt(P,(w//2,114),res,VT(48),rc,'mm')
    for i in range(3):P[156+i*9:159+i*9,14:14+(120,160,90)[i]]=(196,202,210)
    a=P[190-h:] if h<190 else P;yy0=max(0,y);yy1=min(v.shape[0],y+h)
    if yy1<=yy0:return
    v[yy0:yy1,x:x+w]=a[:h][yy0-y:yy1-y];cv2.rectangle(v,(x-1,yy0-1),(x+w,y+h),(40,44,60),1)
def stampx(v,x,y,s,col,k=1.,r=30):
    r=int(r*k);cv2.circle(v,(x+3,y+3),r+2,(20,10,20),-1);cv2.circle(v,(x,y),r,(20,8,16),-1);cv2.circle(v,(x,y),r-2,col,-1);cv2.circle(v,(x,y),r-6,(255,250,240),2);txt(v,(x+1,y+1),s,VT(48),(255,250,240),'mm')
def calpage(v,x,y,w,h,k,marks=0,title='WEEK',shade=1.):
    v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);v[y-2:y+h+2,x-2:x+w+2]=(20,24,44);v[y:y+h,x:x+w]=tuple(int(c*shade) for c in(250,246,232));v[y:y+34,x:x+w]=(24,120,130);txt(v,(x+w//2,y+18),title,VT(32),(255,255,246),'mm')
    for i in range(6):
        X0=x+20+i*(w-40)//5;v[y-8:y+6,X0-3:X0+3]=(30,34,54);v[y-7:y+5,X0-1:X0+2]=(214,222,236)
    cw=(w-20)//7
    for i in range(28):
        cx,cy=x+10+(i%7)*cw,y+44+(i//7)*int((h-54)/4);c=(206,226,224) if i<marks else (232,226,210);v[cy:cy+int((h-54)/4)-5,cx:cx+cw-4]=c
        if i<marks:cv2.line(v,(cx+4,cy+5),(cx+cw-9,cy+int((h-54)/4)-11),(20,130,130),2);cv2.line(v,(cx+cw-9,cy+5),(cx+4,cy+int((h-54)/4)-11),(20,130,130),2)
LAB=None
def lab():
    global LAB
    if LAB is None:
        v=.46+.05*noise(H,W,18,6)-.18*(Y/H)+.22*np.exp(-(((X-90)/120)**2+((Y-130)/150)**2));im=rp(v,hx('0a2030 103448 184a5e 226274 327e8a 4c9aa0 76b8b6 a8d6ce'))
        for y,h in((96,8),(236,8)):
            im[y:y+h]=(188,214,214);im[y+h:y+h+3]=(20,50,64)
        r=np.random.default_rng(3)
        for y0 in(96,236):
            x=8
            while x<290:
                w=int(r.integers(14,30));h=int(r.integers(26,62));c=np.array([(210,90,80),(236,186,70),(120,180,210),(220,226,230),(150,120,190)][int(r.integers(5))])*.62
                im[y0-h:y0,x:x+w]=c;im[y0-h:y0,x:x+3]=dclip(c*1.35);im[y0-h:y0,x+w-3:x+w]=c*.6;im[y0-h-6:y0-h,x+3:x+w-3]=(70,90,110);im[y0-h//2-6:y0-h//2+4,x+2:x+w-2]=dclip(c*1.6);x+=w+int(r.integers(4,16))
        k=Y>400;im[k]=rp(.62-.0022*(Y-400)+.03*noise(H,W,3,8),hx('1e3c4c 3a6272 6490a0 98bac4 c8dee2 f0f8f8'))[k];im[398:401]=(240,250,250);im[401:404]=(30,60,76);LAB=im
    return LAB.copy()
