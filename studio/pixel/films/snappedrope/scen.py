"""inside views, soft tissue, blood, swelling, small props"""
import sys;sys.path[:0]=['/home/claude/px/vid/snappedrope','/home/claude/px']
from kit import *
import kit
HERE='/home/claude/px/vid/snappedrope/';pk=lambda n:pickle.load(open(HERE+'a/%s.pkl'%n,'rb'))
BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
FR,SL,SLP,TW,FRY,SN,TO,NW,LO,LB_,TOP,PAIR=[pk(n) for n in('front','slip','slipp','twist','fray','snap','torn','new','lok','lbad','top','pair')]
ss_v=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
smo=lambda P,n=16:(lambda p:np.concatenate([np.array([0.5*((2*p[i])+(-p[i-1]+p[(i+1)%len(p)])*u+(2*p[i-1]-5*p[i]+4*p[(i+1)%len(p)]-p[(i+2)%len(p)])*u*u+(-p[i-1]+3*p[i]-3*p[(i+1)%len(p)]+p[(i+2)%len(p)])*u**3) for u in np.linspace(0,1,n,endpoint=False)]) for i in range(len(p))]))(np.array(P,float))
SKIN=smo([(108,-40),(78,40),(38,110),(34,190),(58,262),(88,330),(104,420),(122,560),(420,560),(420,-40)]);SKIN_=SKIN
CAV=smo([(128,42),(152,52),(170,120),(200,180),(240,172),(268,180),(286,214),(280,262),(250,282),(200,292),(150,290),(122,278),(112,244),(116,200),(112,150),(116,90)])
FAT=smo([(84,246),(108,238),(120,262),(146,280),(132,298),(120,340),(112,350),(100,310)])
QT=[(128,-20),(112,60),(92,138)];PTN=[(82,236),(98,300),(116,362)]
MU=hx('1e0610 3a0c18 5a1622 7a2430 963640 ae4e52 c66e6a dc968a');FA=hx('5a2c0c 8e4e16 be7a26 e0a63e f2ca68 fae69a fff6cc');TEN=hx('4a3a3a 7a6660 a8948a ccbcae e4d8ca f4ece0 fffaf2');SY=hx('12060e 220a16 341020 48182c 5e2238 763046')
OUT=hx('04141e 07202c 0a2e3c 0e3e4e 145062');SKC=hx('6a3020 9a5038 c47a58 e0a07c f2c6a4')
BL=hx('28040a 420810 600c16 7e141e 9a1e28 b63036 cc4a48')
def fillm(P,f,w=W,h=H):m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.round(f(np.array(P,float))*16).astype(np.int32)],1,shift=4);return m>0
def outside():
    """court lines ghosted in the dark round the knee"""
    v=.34+.22*noise(H,W,30,4)-.10*(Y_/H);im=ramp(np.clip(v,0,.99),OUT,.9)
    for r in(150,156,240,300):
        d=np.abs(np.hypot(X_-330,Y_-470)-r*1.5);k=(d<1.3)&((np.arctan2(Y_-470,X_-330)*14)%1<(.6 if r==240 else 1.1));im[k]=(22,84,104)
    return im
def tissue(ppm=2213.,cy=-.415,cz=0.,h=H,seed=1):
    """soft parts of a knee cut from front (left) to back, drawn for any side view scale"""
    s=ppm/2212.8;f=lambda P:np.stack([(P[:,0]-150)*s+150+cz*ppm,(P[:,1]-260)*s+h/2+(cy+.415)*ppm],1)
    X=(X_[:h]-150-cz*ppm)/s+150;Y=(Y_[:h]-h/2-(cy+.415)*ppm)/s+260;im=outside()[:h].copy();sk=fillm(SKIN,f,W,h);n1=noise(H,W,9,seed)[:h];n2=noise(H,W,3,seed+1)[:h]
    ang=X*1.0+Y*.10+16*np.sin(Y/70.);st=.5+.5*np.sin(ang*.62+.9*n1);v=.30+.30*st+.18*n2-.10*(X/300);im[sk]=ramp(np.clip(v,0,.99),MU,.9)[sk]
    k=sk&(((ang*.62/(2*np.pi)*.30+.10*n1)%1)<.07);im[k]=ramp(np.clip(.55+.3*n2,0,.99),TEN,.8)[k]*.75
    d=cv2.distanceTransform(np.pad(sk,60,mode='edge').astype(np.uint8),2,5)[60:-60,60:-60]/s;b=sk&(d<17)&(X<220);im[b]=ramp(np.clip(.45+.35*n2+.2*np.sin(d*.5),0,.99),FA,.9)[b];b=sk&(d<6.5)&(X<220);im[b]=ramp(np.clip(.9-d*.11+.1*n2,0,.99),SKC,.8)[b]
    fa=fillm(FAT,f,W,h);c=np.abs(np.sin(X*.36+1.6*n1)*np.sin(Y*.36+1.4*n2));im[fa]=ramp(np.clip(.25+.65*c,0,.99),FA,.8)[fa]
    for P,r in((QT,9),(PTN,8.5)):
        q=bez([tuple(a) for a in P],30) if len(P)==3 else np.array(P);D=np.full(X.shape,1e9)
        for a in np.array(q):D=np.minimum(D,np.hypot(X-a[0],(Y-a[1])))
        k=(D<r+1.5)&sk;im[k]=(40,18,20);k=(D<r)&sk;im[k]=ramp(np.clip(.80-.5*(D/r)**2+.22*np.sin(X*1.9+Y*.3)*1.,0,.99),TEN,.8)[k]
    ca=fillm(CAV,f,W,h);e=cv2.dilate(ca.astype(np.uint8),np.ones((3,3)),iterations=max(1,int(2*s)))>0;im[e]=ramp(np.clip(.7+.3*n2,0,.99),hx('5a1a34 84304e ac4e6a cc7888 e8a8ac'),.8)[e];im[ca]=ramp(np.clip(.25+.35*n1+.3*n2,0,.99),SY,.9)[ca]
    o=cv2.dilate(sk.astype(np.uint8),np.ones((3,3)))>0;im[o&~sk]=(24,6,14);return im,ca
T1,C1=tissue();T2,C2=tissue(H/.17,-.42,-.02);T3,C3=tissue(H/.095,-.417,-.024);T4,C4=tissue(250/.118,-.418,-.024,250)
def on(bg,d,sh=(3,4)):
    im=bg.copy();m=d['m'];s=np.roll(np.roll(m,sh[1],0),sh[0],1)&~m;im[s]=(im[s]*.45).astype(np.uint8);im[m]=d['im'][m];return im
def blood(im,ca,lv,t,cells=26,seed=2):
    """dark blood standing in the joint space up to height lv (canvas y)"""
    y=lv+2.2*np.sin(X_[:im.shape[0]]*.07+t*3)+1.2*np.sin(X_[:im.shape[0]]*.17-t*4.3);Yy=Y_[:im.shape[0]];k=ca&(Yy>y);n=noise(H,W,16,9)[:im.shape[0]];v=.42+.26*np.roll(n,int(t*9),1)+.12*np.sin(Yy*.09+t)-.0008*(Yy-lv);c=ramp(np.clip(v,0,.99),BL,.9);im[k]=c[k];s=ca&(Yy>y)&(Yy<y+2.2);im[s]=(236,112,100)
    r=np.random.default_rng(seed);ys,xs=np.nonzero(k)
    if len(ys)>400:
        for i in range(cells):
            j=int(r.random()*len(ys));x,yy=xs[j]+3*math.sin(t*1.4+i),ys[j]+2*math.cos(t*1.1+i*2);a=int(yy),int(x)
            if 0<=a[0]<k.shape[0] and 0<=a[1]<W and k[a]:cv2.ellipse(im,(a[1],a[0]),(3,2),i*40,0,360,(222,70,62),-1);cv2.ellipse(im,(a[1],a[0]),(1,1),0,0,360,(120,16,26),-1)
    return im
def bulge(im,s,x0=112,x1=118):
    """push the front of the knee outwards by s pixels (swelling); x0..x1 is the strip that stretches"""
    sh=s*np.exp(-((Y_-178)/78)**2);sx=np.where(X_<x0-sh,X_+sh,np.where(X_<x1,x0+(X_-(x0-sh))*(x1-x0)/(x1-x0+sh),X_)).astype(np.float32);return cv2.remap(im,sx,Y_.astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
def kneefill(t,fill,s,fr=0,drip=0.):
    d=TO[int(cl(fr,0,4))];im=T1.copy();ca=C1
    if s>.3:im=bulge(im,s,134,152);ca=bulge(C1.astype(np.uint8),s,134,152)>0
    if fill>0:im=blood(im,ca,lp(292,48,fill),t)
    b=np.zeros((H,W,4),np.uint8);b[...,:3]=d['im'];b[...,3]=d['m']
    if s>.3:b=bulge(b,s)
    o=on(im,dict(im=b[...,:3],m=b[...,3]>0))
    if fill>0:   # thin veil of blood over what lies in it
        k=ca&(b[...,3]>0)&(Y_>lp(292,48,fill)+2)&(BB<.20);o[k]=(134,22,32)
    return o
def drops(im,src,t,t0,n=22,seed=1,g=230,ln=190):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=src[i%len(src)];a=t0+r.uniform(0,.9);p=t-a;q=r.uniform(-14,14);z=r.integers(2,5)
        if p<0:continue
        p=p%.95;X1,Y1=x+q*p*1.6+r.uniform(-9,9),y+8*p+g*p*p*.5
        if Y1-y<ln:cv2.circle(im,(int(X1),int(Y1)),int(z),(70,6,14),-1);cv2.circle(im,(int(X1),int(Y1)),int(max(1,z-1)),(200,30,38),-1);im[int(np.clip(Y1-1,0,H-1)),int(np.clip(X1-1,0,W-1))]=(255,170,150)
def vessels(im,m,k):
    """small vessels that run along the rope"""
    r=np.random.default_rng(3);ys,xs=np.nonzero(m)
    if not len(ys):return
    for i in range(13):
        j=r.integers(len(ys));x,y=float(xs[j]),float(ys[j]);a=math.atan2(-150,170)+r.normal(0,.3);P=[]
        for q in range(int(34*k)):
            P.append((x,y));a+=r.normal(0,.22);x+=math.cos(a)*2;y+=math.sin(a)*2
            if not(0<=int(y)<H and 0<=int(x)<W and m[int(y),int(x)]):break
        if len(P)>4:cv2.polylines(im,[np.array(P,np.int32)],False,(120,10,20),3);cv2.polylines(im,[np.array(P,np.int32)],False,(240,56,52),1)
def frontbg():
    im=outside();n=noise(H,W,9,3);n2=noise(H,W,3,4)
    for sg in(-1,1):
        e=150+sg*(128+14*np.sin(Y_/80+sg)-40*np.exp(-((Y_-120)/90)**2)*-1*0);k=(X_-e)*sg>0;st=.5+.5*np.sin(X_*.7+Y_*.05*sg+3*n);im[k]=ramp(np.clip(.22+.34*st+.2*n2,0,.99),MU,.9)[k];b=np.abs(X_-e)<2.4;im[b]=(172,78,106)
    return im
FB=frontbg()
def front(t,i):return on(FB,FR[int(cl(round(i),0,8))])
def glow(im,m,c=(255,240,170),a=1.):
    o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;k=o&~m&(BB[:im.shape[0]]<a);im[k]=c
def arrow(im,a,b,c=(255,226,90),w=5):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d)
    if L<4:return
    d/=L;n=np.array([-d[1],d[0]]);h=min(12,L*.6);e=b-d*h
    P=np.array([a+n*w/2,e+n*w/2,e+n*w*1.4,b,e-n*w*1.4,e-n*w/2,a-n*w/2]);cv2.polylines(im,[P.astype(np.int32)],True,(20,12,20),4);cv2.fillPoly(im,[P.astype(np.int32)],c)
def ring(v,x,y,q,R=150,col=(255,255,255),wd=9):
    """one shock ring, thin, dithered"""
    if not 0<=q<.55:return
    h,w=v.shape[:2];r=R*(1-(1-q/.55)**2.2);Yy,Xx=np.mgrid[0:h,0:w];d=np.hypot(Xx-x,Yy-y);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];k=(np.abs(d-r)<wd*(1-q/.6))&(b<1.1-q*1.7);v[k]=col;k=(np.abs(d-r*.62)<wd*.35*(1-q/.55))&(b<.8-q*1.4);v[k]=(255,210,120)
def popt(v,x,y,q,s='POP!'):
    if q<0 or q>1.0:return
    u=1+.45*math.exp(-q*9)*math.cos(q*32) if q>.03 else .6;P=[]
    for i in range(22):a=i*math.pi/11+.12;r=(48 if i%2==0 else 33)*u*(1 if i%4 else 1.12);P.append((x+r*1.15*math.cos(a),y+r*.74*math.sin(a)))
    P=np.array(P,np.int32);cv2.fillPoly(v,[P+[3,4]],(16,10,20));cv2.fillPoly(v,[P],(250,206,60));cv2.polylines(v,[P],True,(26,12,20),2);txt(v,(int(x),int(y)),s,VT(48),(190,22,40),'mm',(255,248,226))
def swell(v,x,y,f,hrs,col=(228,50,56),r=25,name='SWELLING'):
    """score: ring that fills with swelling round a clock"""
    cv2.circle(v,(x+2,y+3),r+6,(6,8,14),-1);cv2.circle(v,(x,y),r+6,(12,26,34),-1);cv2.circle(v,(x,y),r+6,(20,12,24),1);cv2.ellipse(v,(x,y),(r+1,r+1),-90,0,360,(44,62,72),6);cv2.ellipse(v,(x,y),(r+1,r+1),-90,0,360*cl(f),col,6);cv2.circle(v,(x,y),r-4,(246,241,226),-1);cv2.circle(v,(x,y),r-4,(24,18,30),1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+math.sin(a)*(r-7)),int(y-math.cos(a)*(r-7))),(int(x+math.sin(a)*(r-6)),int(y-math.cos(a)*(r-6))),(60,50,70),1)
    for q,L,w in((hrs/12.,r-13,3),(hrs,r-9,1)):a=q*2*math.pi;cv2.line(v,(x,y),(int(round(x+math.sin(a)*L)),int(round(y-math.cos(a)*L))),(24,18,30),w)
    if name:
        w=len(name)*7+6;v[y+r+10:y+r+23,x-w//2:x+w//2]=(12,26,34);txt(v,(x,y+r+16),name,SK,(246,226,214),'mm')
def topv(t,crack=0.,sh=(0,0),hit=0.):
    d=TOP[0];im=bgd('0a0c1c 141a34 20304e 2e4a68 3f6680',4,(150,250,120));m=d['m']&(BB>=ss_v(Y_,352,392));a=d['im'].copy();dx,dy=int(sh[0]),int(sh[1])
    if crack>0:
        P=[(222,192),(230,205),(226,214),(238,224),(234,236),(246,247)];n=max(2,int(len(P)*crack+.5));q=np.array(P[:n],np.int32);cv2.polylines(a,[q],False,(20,40,52),7);cv2.polylines(a,[q],False,(236,70,64),3);cv2.polylines(a,[q+[-2,-1]],False,(255,214,190),1)
        if crack>.95:cv2.fillPoly(a,[np.array([(246,247),(236,238),(231,249),(240,258)],np.int32)],(176,236,224));cv2.polylines(a,[np.array([(246,247),(236,238),(231,249),(240,258)],np.int32)],True,(24,60,70),1)
    A=np.float32([[1,0,dx+4],[0,1,dy-50]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;return on(im,dict(im=a,m=m),(6,8))
def tag(v,x,y,s,col=(20,150,138),an='mm'):
    f=VT(32);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=f))+12;x0=x-w//2 if an=='mm' else x;v[y-13:y+17,x0+3:x0+w+3]=(10,8,14);v[y-16:y+14,x0-2:x0+w+2]=(18,16,24);v[y-14:y+12,x0:x0+w]=col;txt(v,(x0+w//2,y-1),s,f,(255,250,236),'mm')
def ballm(im,x,y,r,rot):
    """plain two-tone hand ball, no marks"""
    p=hx('2a0e3a 4a1c66 7032a0 9654c8 bc86e4 e0bef6 ffffff');kit._b(im,x,y,r,p,(18,8,26))
    q=[(x+math.cos(rot)*r*.8*u-math.sin(rot)*r*.32*(1-u*u),y+math.sin(rot)*r*.8*u+math.cos(rot)*r*.32*(1-u*u)) for u in np.linspace(-1,1,9)];cv2.polylines(im,[np.array(q,np.int32)],False,(66,24,100),1)
if __name__=='__main__':
    t=1.;L=[front(t,2),on(T2,SLP[0]),on(T2,SL[3]),on(T3,TW[8]),on(T3,SN[4]),kneefill(t,.0,0),kneefill(t,.95,30,3)];o=on(T3,SN[4]);vessels(o,(SN[4]['rp']),1.);drops(o,[(90,300),(190,215)],2.,0);L.append(o)
    a=np.zeros((H,W,3),np.uint8);a[:250]=on(T4,LO[3]);a[260:510]=on(T4,LB_[8]);swell(a,50,60,.6,3.);popt(a,220,300,.3);L+=[a,topv(t,1.)]
    cv2.imwrite(HERE+'t/scen.png',np.concatenate([np.concatenate(L[:5],1),np.concatenate(L[5:],1)],0)[...,::-1])
