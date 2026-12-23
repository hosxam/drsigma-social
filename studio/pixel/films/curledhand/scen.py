"""drawing for the curled hand"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/curledhand']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/curledhand/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HD,FC,NK,GT,TUB,TAB=pk('hand'),pk('face'),pk('neck'),pk('gate'),pk('tube'),pk('tab')
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;GR=(20,150,138);AM=(255,206,96);LG=np.array([.3,.59,.11])
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RR=np.random.default_rng(7).random((500,5))
def paste(im,a,m,x=0,y=0,al=1.,tint=None):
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
def _ball(r):
    n=int(r*2+7)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx('3c6878 6ea2ae a4d2d6 d2f0ec f4fffa ffffff'),(12,30,48));return q,(q!=(1,2,3)).any(-1)
CB={r:_ball(r) for r in(2.4,3.2,4.,5.,6.5,11.)}
def ca(im,x,y,r=4.,tag=False):
    a,m=CB[r];paste(im,a,m,x-m.shape[0]//2,y-m.shape[0]//2)
    if tag:txt(im,(int(x)+1,int(y)+1),'Ca',SK,(16,60,84),'mm')
def dust(im,t,n=24,col=(255,236,206)):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
# ------------------------------------------------- the score
def hud(v,t,t0,L):
    """a glass column of calcium"""
    u=ss(t,t0,t0+.18);w,h=58,122;x0=VW-w-12;y0=int(lp(-130,24,u))
    if y0<4:return
    col=(80,226,180) if L>.62 else (255,190,70) if L>.42 else (255,84,92);bad=L<=.42 and int(t*6)%2
    v[y0+4:y0+h+4,x0+2:x0+w+4]=(6,6,12);v[y0-2:y0+h+2,x0-2:x0+w+2]=col if bad else (230,222,204);v[y0:y0+h,x0:x0+w]=(12,24,42);txt(v,(x0+w//2+1,y0+9),'CALCIUM',SK,(200,240,236),'mm')
    a,b,c,d=x0+15,x0+43,y0+18,y0+115;v[c-1:d+2,a-2:b+3]=(196,222,232);v[c:d,a:b+1]=(24,42,66);top=int(lp(d,c+3,L));r=np.random.default_rng(3)
    z=v[top:d,a:b+1];z[:]=(np.array(col)*.45).astype(np.uint8);k=0
    for y in range(d-5,top-1,-8):
        for x in range(a+5+(k%2)*4,b-3,8):q=y+int(round(.8*math.sin(t*3+x+k)));cv2.circle(v,(x,q),4,(18,48,66),-1);cv2.circle(v,(x,q),3,(214,244,240),-1);v[q-1,x-1]=(255,255,255)
        k+=1
    v[top:top+2,a:b+1]=col;yy=int(lp(d,c+3,.70));v[yy:yy+1,a-6:a]=(80,226,180);v[yy-1:yy+2,a-9:a-6]=(80,226,180);v[c+2:d-2,a+2:a+3]=u8(v[c+2:d-2,a+2:a+3]*.5+120)
def day(v,t,t0,n,x=16,y=24):
    q=t-t0
    if q<=0:return
    u=ss(q,0,.14);w,h=66,62;y=int(y-(1-u)*70)
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(10,6,18);v[y-2:y+h+2,x-2:x+w+2]=(24,14,30);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+18,x:x+w]=(214,72,66);txt(v,(x+w//2+1,y+9),'DAY',SK,(255,244,224),'mm');txt(v,(x+w//2+1,y+41),str(n),VT(48),(30,22,40),'mm')
# ------------------------------------------------- room at dawn
def _room():
    im=np.zeros((H,W,3));t_=(Y/H)[...,None];im[:]=np.array([112,108,150])*(1-t_)+np.array([72,84,128])*t_
    w=(X>168)&(X<330)&(Y>-5)&(Y<232);g=np.clip(Y/232,0,1)[...,None];sky=np.array([255,176,132])*(1-g)+np.array([255,226,170])*g;im[w]=sky[w];im[w&((Y.astype(int)//13)%2==0)]*=.80;im[(np.abs(X-168)<6)&(Y<238)]=(236,224,226);im[(np.abs(Y-234)<6)&(X>160)]=(236,224,226);im[(np.abs(X-250)<3)&(Y<232)]=(236,224,226)
    k=np.exp(-(((X-240)/150)**2+((Y-120)/170)**2))[...,None];im+=k*np.array([60,34,10])
    p=(((X-90)/140)**4+((Y-330)/120)**4<1);im[p]=np.array([214,214,236])
    im=cv2.GaussianBlur(np.clip(im,0,255).astype(np.float32),(0,0),6);n=noise(H,W,9,4)[...,None];im=im*(1+.03*n);s=15.;return u8(np.floor(im/s+DZ[...,None])*s)
ROOM=_room()
def _sheet():
    f=.52+.16*np.sin((X*.035+Y*.05)+1.3*noise(H,W,34,2))+.10*np.sin((X*.09-Y*.03)+2*noise(H,W,20,6))+.05*noise(H,W,3,5)-.10*(X/W-.3);return ramp(np.clip(f+.10,0,.99),hx('3c4a7a 5e6e9e 8494be aab6d6 ccd4e8 e6e8f2 f8f4f4 ffffff'),.9)
SHEET=_sheet();_edge=404+10*np.sin(X[0]*.03+.6)+4*np.sin(X[0]*.09)
SMK=Y>_edge[None]
def face_im(k,t,eye=1.,worry=.7,gaze=(0,0),smile=0.,tw=0.,pale=.10,lipglow=0.):
    d=FC[k]
    if (t*.31+.3)%1<.045:eye=.06
    a=paint(d['im'],d['P'].astype(float),d['face'],eye,worry,gaze,1.,0.,smile,0.,0.,pale,tw=tw);P=d['P']
    if lipglow>0:
        dd=np.hypot((P[...,0]+.0075)/.036,(P[...,1]-.6985)/.0165);q=d['face']&(np.abs(dd-.95)<.34)&(DZ<lipglow*(.24+.20*np.sin(t*14+dd*9)));a[q]=u8(a[q]*.45+np.array([255,226,120])*.6)
        for i in range(16):
            an=i/16*6.283+.2*math.sin(t*3+i);r_=1.0+.35*math.sin(t*9+i*2.1);p=facepx(k,-.0075+.040*math.cos(an)*r_,.6985+.021*math.sin(an)*r_)
            if p is not None and math.sin(t*17+i*2.7)>-.2:x,y=p;a[y-2:y+3,x]=(255,250,210);a[y,x-2:x+3]=(255,250,210)
    m=d['m'].copy();m[468:]=False;return a,m
_fp={}
def facepx(k,x,y):
    q=(k,round(x,3),round(y,3))
    if q not in _fp:
        d=FC[k];P=d['P'];e=np.where(d['m']&(P[...,2]>-.09),np.hypot(P[...,0]-x,P[...,1]-y),9);j=e.argmin();_fp[q]=(int(j%W),int(j//W)) if e.flat[j]<.004 else None
    return _fp[q]
def close(k,t,dy=0,bg=None,**kw):
    im=(ROOM if bg is None else bg).copy();dust(im,t);a,m=face_im(k,t,**kw);b=int(round(1.1*math.sin(t*2.)))+dy;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([30,14,28],np.uint8),o,0,b);paste(im,a,m,0,b);im[466+b:]=SHEET[466+b:];return im
# ------------------------------------------------- the hand
CU,RL=HD['curl'],HD['rel']
def curlf(q):return CU[int(round(cl(q)*(len(CU)-1)))]
def tremor(t,k):return (k*1.1*math.sin(t*41),k*.9*math.cos(t*53))
def drawhand(im,o,dx=0,dy=0,shadow=True,sl=True):
    m=o['m'];s=HD['sl'];mm=m|s['m'] if sl else m
    if shadow:
        z=cv2.warpAffine(mm.astype(np.uint8),np.float32([[1,0,dx+16],[0,1,dy+14]]),(W,H),flags=0)>0;k=z&(DZ<.62)&(Y>330);im[k]=u8(im[k]*np.array([.52,.50,.66]))
    paste(im,o['im'],m,dx,dy)
    if sl:paste(im,s['im'],s['m'],dx,dy)
def sparkle(im,x,y,t,i,col=(255,232,130)):
    p=(t*2.3+i*.37)%1;r=int(3+13*p)
    if p<.7:cv2.circle(im,(int(x),int(y)),r,col if p<.35 else (255,170,70),1)
    for j in range(4):
        a=j*1.571+t*3+i;d=6+3*math.sin(t*19+i+j);cv2.line(im,(int(x+d*.5*math.cos(a)),int(y+d*.5*math.sin(a))),(int(x+d*math.cos(a)),int(y+d*math.sin(a))),(255,250,214),1)
def wider(a,m,n=66):
    """the sprite stops at its frame: carry the shoulder on, sloping away"""
    h,w=m.shape
    if 'ix' not in _wd:i=np.arange(n);d=(i*.30+(i/n)**2.4*70).astype(int);_wd['ix']=(np.arange(h)[:,None]-d[None],np.broadcast_to(w-3-np.abs((i%36)-18)*2,(h,n)))
    y,x=_wd['ix'];k=y>=0;y=np.clip(y,0,h-1);k&=m[y,x]&(y>286);return np.concatenate([a,a[y,x]],1),np.concatenate([m,k],1)
_wd={}
def hero(t,o,shake_=0.,worry=.7,eye=1.,dx=34,dy=62,gaze=(.12,-.22),smile=0.):
    """her behind, the hand big in front"""
    im=ROOM.copy();dust(im,t);a,m=face_im('F',t,eye,worry,gaze,smile);a,m=wider(*resz(a,m,.80));FX=-4;b=int(round(1.1*math.sin(t*2.)));ed=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((*m.shape,3),np.uint8)+np.array([30,14,28],np.uint8),ed,FX,60+b);paste(im,a,m,FX,60+b)
    im[SMK]=SHEET[SMK];k=(Y>_edge[None])&(Y<_edge[None]+3);im[k]=(250,250,255);x,y=tremor(t,shake_);drawhand(im,o,dx+x,dy+y);return im
SB=bgd('0a1026 101a3a 18284e 243a68 345086 4c6ea6',4,(150,240,130))
def study(t,o,nerve=0.,tips=0.,mus=0.,shake_=0.,sl=True,dx=6,dy=30,bg=None):
    """the hand alone on blue, for looking inside"""
    im=(SB if bg is None else bg).copy();dust(im,t,30,(150,190,240));x,y=tremor(t,shake_);x,y=int(round(dx+x)),int(round(dy+y));a=o['im'].copy();m=o['m']
    if mus>0:
        A,B=o['a'].astype(float),o['b'].astype(float);k=m&(((A<-.10))|((A<.42)&(A>.05)&(B>.06)&(o['part']==0)));f=np.sin(B*58+np.sin(A*5)*2)*.5+.5;pul=.5+.5*math.sin(t*16);g=(a@LG)/255.;v=np.clip(.16+.55*g+.16*f*(.6+.4*pul)+.05*np.sin(A*40-t*26),0,.99);c=ramp(v,hx('3a0610 6d0f1c a0202c cc3c3c ea6650 fca078 ffd8b0'),.8);k&=DZ<mus*.92;a[k]=c[k]
    paste(im,a,m,x,y)
    if sl:paste(im,HD['sl']['im'],HD['sl']['m'],x,y)
    if nerve>0:
        J=o['jp'];w=np.array(o['wr']);P0=[(-20,470),tuple(np.array([18,392])),tuple(w*.6+np.array([18,392])*.4+[3,0]),tuple(w)]
        for f in(2,3,4,1):
            q=np.array(P0+[tuple(p) for p in J[f][(0 if f>1 else 1):]],float);q=np.array([[np.interp(s,range(len(q)),q[:,i]) for i in(0,1)] for s in np.linspace(0,len(q)-1,90)]);q=cv2.GaussianBlur(q.astype(np.float32),(1,9),2.2);n=int(90*cl(nerve))
            if n>2:
                p=[(q[:n]+[x,y]).astype(np.int32)]
                for th,c in((6,(60,24,6)),(4,(226,150,34)),(1,(255,238,160))):cv2.polylines(im,p,False,c,th)
                for i in range(3):j=int(((t*1.1+i/3+f*.09)%1)*(n-1));cx,cy=q[j]+[x,y];cv2.circle(im,(int(cx),int(cy)),3,(255,255,226),-1);glow(im,cx,cy,12,.6)
    if tips>0:
        for f in range(1,6):
            q=np.array(o['jp'][f][3])*.72+np.array(o['jp'][f][2])*.28;glow(im,q[0]+x,q[1]+y,22,.75*tips);sparkle(im,q[0]+x,q[1]+y,t,f)
    return im
# ------------------------------------------------- behind the thyroid
BGN=bgd('08161e 0e2430 163644 20505c 30707a 4c949a',5,(150,240,130))
def neck(t,yaw,thy=1.,ghost=False,gl=0.,bruise=(0,0,0,0),lift=0.,gone=None,ring=0.):
    """yaw 0 front..180 back; thy = opacity; gl = glow of the four; bruise per gland; lift = the thyroid leaves, with gland `gone`"""
    i=int(np.argmin([abs(a-yaw) for a in NK['yaw']]));im=BGN.copy();dust(im,t,30,(150,220,220));b=NK['b'][i];T=NK['t'][i];p=NK['p'][i];im[b[1]]=b[0][b[1]];zz=np.where(b[1],b[2],-9.)
    if thy>0:
        a=T[0];ly=int(-lift*330);k=T[1]&(T[2]>zz) if lift<=0 else T[1]
        if ghost:g=(a@LG)[...,None];a=u8(g*np.array([.55,.80,1.0])*.8+np.array([20,46,70]))
        k=k&(DZ<thy);paste(im,a,k,0,ly)
        if ghost:e=T[1]&~(cv2.erode(T[1].astype(np.uint8),np.ones((3,3)))>0);e&=(T[2]>zz)|(lift>0);e&=((X+Y+t*20).astype(int)%7<4);paste(im,np.zeros((H,W,3),np.uint8)+np.array([170,236,255],np.uint8),e,0,ly)
    P=NK['g'][i]
    for j in range(4):
        k=p[1]&((p[3]==j)|(p[3]==j+4))&(p[2]>zz-(0 if yaw<100 else .02));bz=bruise[j];ly=0
        if gone==j and lift>0:ly=int(-lift*330);k=k&(p[3]==j)
        if gl>0 and not ly and bz<.5:glow(im,P[j][0],P[j][1]+ly,26,gl*(.55+.2*math.sin(t*6+j)))
        a=p[0]
        if bz>0:q=(p[3]==j);a=a.copy();g=(a@LG)[...,None];c=u8(g*np.array([.50,.30,.52])+np.array([26,8,34]));a[q]=u8(a*(1-bz)+c*bz)[q]
        paste(im,a,k,0,ly)
    return im,P
def _rice():
    h,w=30,52;y,x=np.mgrid[0:h,0:w].astype(float);u=(x-w/2)/21;r=7.2*np.clip(1-np.abs(u)**2.6,0,1)**.5;d=(y-h/2)/np.maximum(r,.1);m=(np.abs(u)<1)&(np.abs(d)<1);v=np.clip(.72-.28*d-.12*u+.05*np.sin(y*2.2+x*.1),0,.99);a=ramp_(v,hx('7a6a58 a89880 d0c4a8 ece4cc faf6e6 ffffff'));e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a[e]=(60,44,40);return a,m
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(v*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,len(p)-1).astype(int)].astype(np.uint8)
_r=_rice();_r=(np.rot90(_r[0]).copy(),np.rot90(_r[1]).copy());RICE=resz(*_r,.60)
# ------------------------------------------------- her blood
def blood(t,L,flow=1.,drain=0.,inn=0.):
    im=ST.copy()
    for i in range(34):a,b,c_,d,e=RR[i];x=(a*340+t*(60+40*c_)*flow)%340-20;y=106+b*80;M.spr(im,RB[0][int(i+t*4)%8],x,y+2*math.sin(t*3+i))
    n=int(46*L)
    for i in range(46):
        a,b,c_,d,e=RR[100+i];x=(a*340+t*(46+30*c_)*flow)%340-20;y=102+b*88+2*math.sin(t*2.6+i);r=(4.,5.,3.2)[i%3]
        if i<n:ca(im,x,y,r)
        elif drain>0:
            q=drain*2.2-(i-n)/46*1.1
            if 0<=q<1:ca(im,x,y+q*q*240,r,False) if y+q*q*240<330 else None
    if inn>0:
        cv2.line(im,(20,-10),(96,96),(30,40,60),13);cv2.line(im,(20,-10),(96,96),(196,216,226),9);cv2.line(im,(17,-10),(93,96),(240,250,252),2);cv2.line(im,(96,96),(118,126),(40,46,60),7);cv2.line(im,(96,96),(118,126),(206,214,222),4)
        for i in range(int(26*inn)):
            a,b,c_,d,e=RR[200+i];q=(t*.62+a)%1
            if q<.3:u_=q/.3;ca(im,lp(20,112,u_),lp(-10,120,u_),3.2)
            else:u_=(q-.3)/.7;ca(im,118+u_*200,126+(b-.5)*70*min(1,u_*2.2)+16*u_,(4.,5.)[i%2])
    return im
# ------------------------------------------------- the gates
GX=(62,150,238);GY0=175
def _axon():
    v=np.clip(.40+.10*noise(H,W,16,3)+.06*noise(H,W,3,8)-.10*(Y-300)/220,0,.99);a=ramp(v,hx('1a0a2c 2c1244 441e5e 602e7a 804496 a464ae'),.9)
    for i in range(9):
        y=int(392+i*17+4*math.sin(i*2.1));
        for x in range(0,W):yy=int(y+2.5*math.sin(x*.03+i));a[yy:yy+3,x]=((150,96,170),(196,140,206),(96,52,120))[(x//3+i)%2] if (x//3)%7 else (96,52,120)
    o=ramp(np.clip(.36+.12*noise(H,W,20,9)+.22*np.exp(-(((X-130)/150)**2+((Y-60)/130)**2)),0,.99),hx('04161e 08242e 0e3642 184e5a 286c76 3e8e94'),.9);a[:280]=o[:280];return a
AXB=_axon()
def gates(t,guard=1.,op=(0,0,0),fire=0.):
    """guard 1 = calcium stands at every gate, 0 = gone; op = each gate 0..1; fire = sparks"""
    im=AXB.copy()
    for i in range(30):a,b,c_,d,e=RR[300+i];x=int((a*W+t*6*(c_-.5))%W);y=int(20+b*190+3*math.sin(t+d*6));cv2.circle(im,(x,y),2,(255,176,60),-1);im[y-1,x-1]=(255,240,190)
    if fire>0:k=(Y>300)&(DZ<fire*(.20+.16*np.sin(X*.05-t*18)));im[k]=u8(im[k]*.5+np.array([255,196,70])*.55)
    for g,x0,x1 in((0,0,106),(1,106,194),(2,194,300)):
        a,m=GT['st'][int(round(cl(op[g])*5))];sl_=m[:,x0:x1];z=im[GY0:GY0+220,x0:x1];z[sl_]=a[:,x0:x1][sl_]
        if op[g]>.4:                                   # charge rushes in
            for i in range(12):
                a_,b_,c_,d_,e_=RR[340+i+g*14];q=(t*(1.9+b_)+a_)%1;w=lp(26,7,min(1,q*2.6)) if q<.38 else lp(7,34,(q-.38)/.62);x=GX[g]+(c_-.5)*2*w;y=lp(166,392,q)
                if q<.30 or q>.62 or abs(c_-.5)<.5:cv2.circle(im,(int(x),int(y)),3,(120,50,10),-1);cv2.circle(im,(int(x),int(y)),2,(255,196,70),-1);im[int(y)-1,int(x)-1]=(255,250,220)
    if fire>.25:
        r=np.random.default_rng(int(t*24));n=26;xs=np.linspace(-6,W+6,n)
        for yy,am in((352,13),(372,8)):
            env=.35+.65*np.exp(-((((xs/W-t*1.6)%1)-.5)/.22)**2);p=[np.stack([xs,yy+r.normal(0,am,n)*env*fire],1).astype(np.int32)];cv2.polylines(im,p,False,(255,150,40),5);cv2.polylines(im,p,False,(255,250,200),2)
    for g in range(3):
        for j,(ox,oy,r) in enumerate(((0,-24,11.),(-19,-12,6.5),(19,-12,6.5))):
            k=cl(guard*1.5-.5*(g*.4+j*.12)) if guard<1 else 1.;x=GX[g]+ox+1.2*math.sin(t*2.3+g+j);y=GY0+45+oy+1.5*math.sin(t*2.9+g*2+j)
            q=1-k
            if q>=1:continue
            x+=(q*q)*(170 if g!=0 else -170)*(1 if j%2 else .8);y-=q*150;ca(im,x,y,r,r>10)
    return im
# ------------------------------------------------- heart line
def beatv(ph,late):
    """one beat, phase 0..1; late = how far the last wave is pushed back"""
    g=lambda c,w,a:a*math.exp(-((ph-c)/w)**2);T_=lp(.42,.66,late);return g(.08,.022,.12)-g(.172,.008,.10)+g(.19,.009,1.)-g(.21,.009,.22)+g(T_,.040,.26)
def paper(t,late,x0,scroll=70.,RRx=128.,k=0.):
    """pink tracing paper sliding out"""
    im=ROOM.copy();y0,y1=128,316;im[y0+8:y1+8]=u8(im[y0+8:y1+8]*.5);f=np.full((y1-y0,W,3),(252,226,222),np.uint8);o=int(t*scroll);xx=(np.arange(W)+o)
    f[:,xx%8==0]=(246,200,198);f[::8]=(246,200,198);f[:,xx%40==0]=(228,150,152);f[::40]=(228,150,152);im[y0:y1]=f;im[y0-2:y0]=im[y1:y1+2]=(60,30,46)
    p=[(x,int(258-88*beatv(((x+o)/RRx)%1,late))) for x in range(0,W)];p=[np.array(p,np.int32)];cv2.polylines(im,p,False,(40,20,50),3)
    if k>0:                                            # the gap, start of the spike to the end of the last wave
        for n in range(-1,4):
            s=int((n+.165)*RRx-o%RRx);e=int((n+lp(.42,.66,late)+.075)*RRx-o%RRx);e=int(lp(s,e,k));y=280
            cv2.line(im,(s,y),(e,y),(224,50,64),3);cv2.line(im,(s,y-8),(s,y+8),(224,50,64),3);cv2.line(im,(e,y-8),(e,y+8),(224,50,64),3)
            if k>.9:txt(im,((s+e)//2,y+16),'QT',VT(32),(200,36,56),'mm')
    im[:]=np.where(((X<x0)[...,None]),im,ROOM) if x0<W else im;return im
def screen(v,t,late,x=16,y=26,w=164,h=78):
    """bedside monitor"""
    v[y+4:y+h+4,x+4:x+w+4]=(8,8,16);v[y-3:y+h+3,x-3:x+w+3]=(26,30,44);v[y-1:y+h+1,x-1:x+w+1]=(150,164,176);v[y:y+h,x:x+w]=(6,20,26);v[y:y+h:11,x:x+w]=(10,42,46);v[y:y+h,x:x+w:11]=(10,42,46);p=[]
    for i in range(w-6):T_=t-(w-6-i)/62.;p.append((x+3+i,int(y+h-20-46*beatv((T_*1.15)%1,late))))
    p=[np.array(p,np.int32)];c=(90,246,170) if late<.5 else (255,190,70);cv2.polylines(v,p,False,tuple(q//3 for q in c),4);cv2.polylines(v,p,False,c,2);b=((t*1.15)%1);
    if .15<b<.4:cv2.circle(v,(x+w-12,y+12),4,(255,90,100),-1)
# ------------------------------------------------- drip
def bag(t,q,lv):
    """bag, chamber and slow drops; lv how full"""
    im=ROOM.copy();dust(im,t);bx,by,bw,bh=62,34,166,214;cv2.rectangle(im,(143,0),(147,by),(190,200,212),-1);cv2.rectangle(im,(143,0),(144,by),(240,246,250),-1)
    r=((np.abs(X-145)/(bw/2))**6+(np.abs(Y-by-bh/2)/(bh/2))**6);m=r<1;sh=((np.abs(X-157)/(bw/2))**6+(np.abs(Y-by-bh/2-12)/(bh/2))**6)<1;k=sh&(DZ<.5);im[k]=u8(im[k]*.6);sy=by+22+(1-lv)*140
    v=np.clip(.62-.30*(X-145)/bw-.12*(Y-by)/bh+.18*np.exp(-((X-88)/7)**2)-.35*np.clip(r-.55,0,1)+.03*noise(H,W,5,2),0,.99);A=ramp(v,hx('20405e 346488 5490b0 84bcd0 b4e0e6 dcf6f4 ffffff'),.8);E_=ramp(np.clip(v+.12,0,.99),hx('4a5c7c 7088a8 98b0c8 c0d2e0 e0ecf2 fafcff'),.8);im[m]=np.where((Y>sy+1.5*np.sin(X*.09+t*2.4))[...,None],A,E_)[m];e=m&(r>.86);im[e]=(24,40,66);k=m&(np.abs(Y-sy)<1.5);im[k]=(255,255,255)
    im[by+66:by+138,82:208]=(24,40,66);im[by+68:by+136,84:206]=(250,246,234);im[by+68:by+76,84:206]=(20,150,138);txt(im,(146,by+92),'CALCIUM',VT(32),(24,30,54),'mm');txt(im,(146,by+118),'GLUCONATE',VT(32),(24,30,54),'mm')
    for i in range(16):a,b,c_,d,e_=RR[400+i];x=76+a*138;y=by+bh-14-((t*(8+8*b)+c_*150)%150);ca(im,x,y,2.4) if (y>sy+6 and not(80<x<210 and by+62<y<by+142)) else None
    cv2.rectangle(im,(138,by+bh-4),(152,by+bh+16),(24,40,66),-1);cv2.rectangle(im,(140,by+bh-3),(150,by+bh+14),(226,238,242),-1)
    cx,cy,ch=145,by+bh+16,84;k=(np.abs(X-cx)<19)&(Y>cy)&(Y<cy+ch);im[k]=u8(im[k]*.45+np.array([190,222,232])*.5);w_=k&(Y>cy+ch-30+1.2*np.sin(X*.4+t*6)*math.exp(-((t*.85)%1)*5));im[w_]=(110,186,206);k2=(np.abs(X-cx)<21)&(Y>cy-2)&(Y<cy+ch+2)&~k;im[k2]=(24,40,66);im[(np.abs(X-cx+13)<1.5)&(Y>cy+6)&(Y<cy+ch-8)]=(250,255,255)
    p=(t*.85)%1;                                      # one slow drop at a time
    if p<.55:ca(im,cx,cy+5+p*5,3.2 if p<.3 else 4.)
    else:u_=(p-.55)/.45;ca(im,cx,cy+8+u_*u_*48,4.)
    cv2.line(im,(cx,cy+ch),(cx,H),(24,40,66),8);cv2.line(im,(cx,cy+ch),(cx,H),(196,222,232),5);cv2.line(im,(cx-1,cy+ch),(cx-1,H),(250,255,255),1)
    for i in range(3):y=cy+ch+((t*38+i*34)%104);ca(im,cx,y,2.4)
    return im
# ------------------------------------------------- blood tube
def _fill():
    a=TUB['im'].copy();m=TUB['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];ys=np.nonzero(m)[0];y0,y1=ys.min(),ys.max();e=cv2.distanceTransform(np.pad(m,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1];k=m&(yy>y0+(y1-y0)*.40)&(e>5);g=(a@LG)/255.;c=ramp(np.clip(g*.62-.06,0,.99),hx('2a0408 560a14 86121e b41e28 d63c3a f07a62 ffd0b8'),.8);a[k]=c[k];k2=k&(yy<y0+(y1-y0)*.40+5);a[k2]=(226,96,80);return a
TI,TM=resz(_fill(),TUB['m'],.80)
