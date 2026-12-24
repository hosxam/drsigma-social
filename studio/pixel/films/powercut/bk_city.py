"""the night city: power station at the bottom, suburbs, towers, the hospital on its hill. lit picture, dark picture, map of blocks"""
import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from kit import *
A_='/home/claude/px/vid/powercut/a/';X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];r=np.random.default_rng(11)
n1,n2,n3=noise(H,W,2,3),noise(H,W,9,4),noise(H,W,34,5)
sky='05061a 0a0c2a 10143c 181e52 242c6a 343e84 4a549c'
def ground(l):
    v=np.where(Y<150,.18+.30*np.clip((Y-20)/130,0,1)+.07*n3,.0);a=ramp(np.clip(v,0,.99),hx(sky),.9)
    g=ramp(np.clip(.34+.10*n2+.07*n1-.0002*Y,0,.99),hx('060a1e 0a122c 101c3c 18284c 22365c 304a70'),.9);k=Y>=150-14*np.exp(-((X-150)/95)**2)-4*np.sin(X/31);a[k]=g[k];return a.astype(np.uint8)
ON=ground(1);OF=ON.copy();Z=np.full((H,W),-1.,np.float32)      # Z: 0..1 = when this block goes dark; -1 never lit, 2 = hospital
for i in range(90):
    x,y=int(r.integers(0,W)),int(r.integers(2,120));c=(150,160,210) if r.random()<.7 else (230,236,255)
    if (ON[y,x].sum()<260):ON[y,x]=OF[y,x]=c
cv2.circle(ON,(246,50),13,(226,232,246),-1);cv2.circle(ON,(241,47),12,tuple(int(v) for v in ON[50,225]),-1);OF[30:70,228:264]=ON[30:70,228:264]
hx1=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def fill(pts,on,of,z=None):
    p=[np.array(pts).round().astype(np.int32)];m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,p,1);m=m>0;d=.97+.05*n1[m][:,None]
    ON[m]=np.clip(np.array(on)*d,0,255);OF[m]=np.clip(np.array(of)*d,0,255)
    if z is not None:Z[m]=z
    e=np.zeros((H,W),np.uint8);cv2.polylines(e,p,True,1,1);ON[e>0]=(8,8,24);OF[e>0]=(6,6,20)
def glow(x,y,rx,ry,a,z,col=(255,176,80)):
    d=((X-x)/rx)**2+((Y-y)/ry)**2;m=(d<1)&(BB<a*(1-d));ON[m]=np.clip(ON[m]*.55+np.array(col)*.45,0,255);Z[m&(Z<0)]=z
def win(x,y,w,h,z,p=.8,warm=True):
    lit_=r.random()<p;c=((255,206,110),(255,226,150),(255,184,84))[int(r.integers(3))] if warm else ((200,240,255),(236,250,255),(255,240,200))[int(r.integers(3))];x,y=int(x),int(y);OF[y:y+h,x:x+w]=(22,28,60);ON[y:y+h,x:x+w]=c if lit_ else (34,38,74)
    if lit_ and h>3:ON[y:y+1,x:x+w]=np.minimum(255,np.array(c)+30)
    Z[y:y+h,x:x+w]=z
def house(x,y,s,z,k):
    """gable house, front on; y = foot"""
    w,h,rf=26*s,16*s,13*s;wl=hx1(('a87468','7c84a8','8c7894','6c9098')[k%4]);wd=hx1(('2c2444','20264c','262248','1c2a4a')[k%4]);ro=hx1(('6a2c3c','4a3464','34486c','703c30')[(k*3+1)%4]);rd=hx1(('1c1434','18143a','121a3a','1c1632')[(k*3+1)%4])
    glow(x+w/2,y+3,w*.95,9*s,.62,z);fill([(x,y),(x,y-h),(x+w,y-h),(x+w,y)],wl,wd,z);fill([(x-3*s,y-h),(x+w*.30,y-h-rf),(x+w*.70,y-h-rf),(x+w+3*s,y-h)],ro,rd,z)
    for i in range(1,4):yy=int(y-h-rf*i/4);x0,x1=int(x-3*s+(w*.30+3*s)*i/4)+1,int(x+w+3*s-(w*.30+3*s)*i/4)-1;ON[yy,x0:x1]=ON[yy,x0:x1]*.78;OF[yy,x0:x1]=OF[yy,x0:x1]*.8
    q=max(3,int(5*s));fill([(x+w*.70,y-h-rf*.4),(x+w*.70,y-h-rf*1.35),(x+w*.82,y-h-rf*1.35),(x+w*.82,y-h-rf*.3)],ro,rd,z)
    win(x+3*s,y-h+4*s,q,q,z,1.);win(x+w-3*s-q,y-h+4*s,q,q,z,.8);dw=max(3,int(5*s));fill([(x+w/2-dw/2,y),(x+w/2-dw/2,y-9*s),(x+w/2+dw/2,y-9*s),(x+w/2+dw/2,y)],(92,44,40),(18,16,38),z)
def lampp(x,y,s,z):
    x,y=int(x),int(y);h=int(20*s);glow(x,y,14*s,5*s,.9,z);
    for I,c in((ON,(120,124,150)),(OF,(34,38,70))):I[y-h:y,x]=c;I[y-h,x:x+3]=c
    ON[y-h+1:y-h+3,x+1:x+4]=(255,244,190);OF[y-h+1:y-h+3,x+1:x+4]=(40,46,80);Z[y-h-1:y,x-1:x+5]=z
def tower(x,y,w,h,z,k):
    fr=((74,74,122),(60,84,124),(92,68,112))[k%3];fd=((24,24,58),(20,28,60),(28,22,54))[k%3];s=5;fill([(x+w,y),(x+w,y-h),(x+w+s,y-h-3),(x+w+s,y-3)],np.array(fr)*.6,np.array(fd)*.7,z);fill([(x,y-h),(x+s,y-h-3),(x+w+s,y-h-3),(x+w,y-h)],np.array(fr)*1.25,np.array(fd)*1.2,z);fill([(x,y),(x,y-h),(x+w,y-h),(x+w,y)],fr,fd,z)
    for yy in range(int(y-h+4),int(y-4),6):
        for xx in range(int(x+3),int(x+w-3),5):win(xx,yy,3,3,z,.72)
def tree(x,y,s,z):
    x,y=int(x),int(y);
    for I,p in((ON,(30,72,74)),(OF,(12,26,48))):cv2.circle(I,(x,y-int(6*s)),int(5*s),(6,10,24),-1);cv2.circle(I,(x,y-int(6*s)),int(4*s),p,-1);cv2.circle(I,(x-1,y-int(7*s)),int(2*s),tuple(int(v*1.35) for v in p),-1)
    cv2.circle(I0:=np.zeros((H,W),np.uint8),(x,y-int(6*s)),int(5*s),1,-1);Z[I0>0]=z
# the hill road and the hospital at the top
def hosp():
    x0,x1,yb=84,216,176;glow(150,yb+3,104,17,1.,2,(170,226,255));f,fd=(196,216,232),(60,76,120)
    fill([(x0,yb),(x0,yb-42),(x1,yb-42),(x1,yb)],f,fd,2);fill([(120,yb),(120,yb-76),(180,yb-76),(180,yb)],(222,236,246),fd,2);fill([(116,yb-76),(116,yb-82),(184,yb-82),(184,yb-76)],(120,150,186),fd,2);fill([(x0-3,yb-42),(x0-3,yb-47),(119,yb-47),(119,yb-42)],(120,150,186),fd,2);fill([(181,yb-42),(181,yb-47),(x1+3,yb-47),(x1+3,yb-42)],(120,150,186),fd,2)
    for yy in(yb-36,yb-26,yb-16):
        for xx in list(range(x0+5,116,7))+list(range(184,x1-5,7)):win(xx,yy,4,5,2,1.,r.random()<.5)
    for yy in(yb-46,yb-36,yb-26):
        for xx in range(125,176,7):win(xx,yy,4,5,2,1.,r.random()<.5)
    fill([(139,yb),(139,yb-14),(161,yb-14),(161,yb)],(255,246,206),(40,50,90),2);ON[yb-14:yb,150]=(110,130,160)
    fill([(140,yb-72),(160,yb-72),(160,yb-52),(140,yb-52)],(20,150,120),(20,60,70),2);ON[yb-69:yb-54,143:146]=ON[yb-69:yb-54,154:157]=ON[yb-63:yb-60,143:157]=(255,255,255);OF[yb-69:yb-54,143:146]=OF[yb-69:yb-54,154:157]=OF[yb-63:yb-60,143:157]=(120,140,170)
for i,(x,w,h) in enumerate(((2,22,52),(30,18,36),(54,20,58),(228,22,48),(256,18,62),(280,20,38))):tower(x,192,w,h,.86+.02*(i%3),i)
hosp()
rows=[(222,.78,9,.74),(252,.92,8,.60),(286,1.08,7,.46),(324,1.26,6,.32),(366,1.46,5,.18),(412,1.68,5,.06)]
for j,(y,s,n,z) in enumerate(rows):
    # street in front of the houses
    k=(Y>y+3)&(Y<y+3+8*s);ON[k]=(26,28,56);OF[k]=(12,14,36);q=k&(np.abs(Y-(y+3+4*s))<.8)&((X+j*9)%int(16*s)<8*s);ON[q]=(150,140,130);OF[q]=(34,38,70)
    st=W/n
    for i in range(-1,n+1):
        x=i*st+(j%2)*st*.5-6+4*r.random();zz=z+.10*r.random()
        house(x,y,s,zz,int(r.integers(0,40)))
        if i%2==j%2:tree(x+st-3*s,y+2,s*1.1,zz)
    for i in range(0,n+1,2):
        xl=i*st+st*.45+(j%2)*st*.5
        if xl<W-6:lampp(xl,y+5+8*s,s,z+.04)
# power station
yb=512;fill([(-4,yb+10),(-4,462),(304,462),(304,yb+10)],(24,26,52),(14,16,38))
fill([(20,yb),(20,470),(128,470),(128,yb)],(86,72,104),(34,32,66),-1);fill([(14,470),(30,454),(120,454),(134,470)],(110,90,120),(40,38,74),-1)
for x in(150,196):
    p=[(x-20,yb),(x-13,480),(x-11,456),(x-14,440),(x+14,440),(x+11,456),(x+13,480),(x+20,yb)];fill(p,(150,140,160),(58,58,96),-1)
    for i in range(8):ON[440:yb,x+8:x+8+i]=ON[440:yb,x+8:x+8+i]*.97
for xx in range(28,120,13):
    for yy in(478,494):win(xx,yy,7,8,-1,1.)
def pyl(x,y,s):
    for I,c in((ON,(150,156,190)),(OF,(70,76,120))):
        for a,b in(((x-7*s,y),(x-1,y-34*s)),((x+7*s,y),(x+1,y-34*s)),((x-9*s,y-26*s),(x+9*s,y-26*s)),((x-7*s,y-32*s),(x+7*s,y-32*s)),((x-5*s,y-10*s),(x+4*s,y-18*s)),((x+5*s,y-10*s),(x-4*s,y-18*s))):cv2.line(I,tuple(int(v) for v in a),tuple(int(v) for v in b),c,1)
PY=[(262,500,1.5),(272,430,1.2),(262,340,1.),(240,262,.8),(222,206,.62)]
for p in PY:pyl(*p)
wire=[]
for (a,b,s),(c,d,q) in zip(PY,PY[1:]):
    p0,p1=(a,b-26*s),(c,d-26*q);u=np.linspace(0,1,40);wire+=[(p0[0]+(p1[0]-p0[0])*k,p0[1]+(p1[1]-p0[1])*k+7*math.sin(k*math.pi)) for k in u]
u=np.linspace(0,1,40);wire+=[(222+(213-222)*k,178+(134-178)*k) for k in u]
pickle.dump(dict(on=ON,off=OF,z=Z,wire=np.array(wire),stack=[(150,440),(196,440)]),open(A_+'city.pkl','wb'))
h=.4;k=np.where(Z<0,1,np.where(Z>1,1,(Z>h)));mid=np.where((k>0)[...,None],ON,OF)
cv2.imwrite(A_+'../t/city.png',np.concatenate([ON,mid,OF],1)[...,::-1])
