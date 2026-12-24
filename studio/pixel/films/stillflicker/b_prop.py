import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker');sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import r3
from r3 import *
import organ as O
from organ import nview,sprite
import os;os.chdir("/home/claude/px");from film3 import ramp,txt,VT,SK;os.chdir("/home/claude/px/mesh")
HERE='/home/claude/px/vid/stillflicker/';A_=HERE+'a/';W,H=300,520
print(names('uterus'))
V=np.concatenate([np.asarray(m.vertices) for n,m in O._load('hra/uterus.glb') if not re.search('vag|ovar|fallop|tube|lig',n,re.I)]);print(V.min(0),V.max(0))

R_=nview(0,-52,0);up=R_[1];C0_=(V.min(0)+V.max(0))/2;t_=(V-C0_)@up;lo,hi=t_.min(),t_.max();CB_=C0_+up*(lo+(hi-lo)*.70)
def swell(v,n):
    """ten weeks: the body has grown round, the neck has not"""
    v=np.asarray(v,float);t=((v-C0_)@up-lo)/(hi-lo);w=np.clip((t-.34)/.40,0,1);w=w*w*(3-2*w);q=v-CB_;a=(q@up)[:,None]*up;return v+w[:,None]*(q*np.array([.30,.55,.55])+a*.45)
o={}
d=sprite([('uterus','.',hx('38101c 5e1e2c 8a343c b4544c d47c62 eca680 f8cca4 fee8cc fffaf0'),'wet')],300,520,ext=.150,cen=C0_+up*.004,yaw=0,pitch=-52,aon=20,deform=swell);o['ut']=(d['im'],d['m']);os.chdir('/home/claude/px')
# soft oval capsules
PEA=hx('4a3a30 7c6654 a89078 ccb698 e6d4b4 f6ead0 fffaec ffffff')
def cap(rx,ry,rz,sc=34,w=110,h=80):
    s=S();s.at(rotm(rx,ry,rz));s.ell((0,0,0),(1.15,.62,.62),1,0,0);q=s.render(w,h,0,0,sc,3,.5);return rgba(*shade(q,{1:(PEA,.75,1.05)},dz=.7,edge=.2,ol=(36,20,30)))
o['cap']=[cap(0,0,a) for a in(-18,12,34)]
Y,X=np.mgrid[0:H,0:W].astype(float)
def pack():
    """plain box, no maker: only the name of the medicine"""
    h,w=150,220;a=np.zeros((h,w,4),np.uint8);y,x=np.mgrid[0:h,0:w].astype(float)
    top=np.array([(22,30),(44,6),(214,6),(196,30)]);side=np.array([(196,30),(214,6),(214,116),(196,144)]);m=np.zeros((h,w),np.uint8)
    for p,v0,pal in((top,.86,'8a6c88 b898b4 dcc4d8 f0e0ee fffaff'),(side,.40,'4a2c50 6a4470 8c6490 b08cb4 d4b8d8')):k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[p.astype(np.int32)],1);k=k>0;a[...,:3][k]=ramp(np.clip(v0+.04*noise(h,w,3,3)-.001*x,0,.99),hx(pal),.7)[k];a[...,3][k]=255
    k=(x>=22)&(x<196)&(y>=30)&(y<144);a[...,:3][k]=ramp(np.clip(.88+.03*noise(h,w,3,4)-.0009*x-.0006*y,0,.99),hx('8a7c94 b4a8bc d8d0dc f0ecf2 ffffff'),.7)[k];a[...,3][k]=255
    b=(x>=22)&(x<196)&(y>=112)&(y<144);a[...,:3][b]=ramp(np.clip(.66+.05*np.sin(x/9)-.001*x,0,.99),hx('4a1c50 743080 a250ac cc84d0 f0c4ee'),.7)[b]
    im=a[...,:3].copy();txt(im,(109,72),'PROGESTERONE',VT(32),(60,24,70),'mm')
    for i in range(3):cv2.ellipse(im,(80+i*30,128),(11,6),0,0,360,(255,244,226),-1);cv2.ellipse(im,(80+i*30,128),(11,6),0,0,360,(60,24,70),1)
    for p in(top,side,np.array([(22,30),(196,30),(196,144),(22,144)])):cv2.polylines(im,[p.astype(np.int32)],True,(30,16,38),2)
    a[...,:3]=im;return a
o['pack']=pack()
def desk():
    """booking sheet on a clipboard, desk lamp glow; pen separate"""
    n=noise(H,W,3,4);n2=noise(H,W,40,6);im=ramp(np.clip(.34+.05*n+.05*n2+.06*np.sin(Y/3.2+4*np.sin(X/60)+n2*3)+.26*np.exp(-(((X-90)/150)**2+((Y-120)/190)**2)),0,.99),hx('1a0e12 301a1c 4a2a28 683e34 8a5844 ae7a5c cc9e7c'),.85)
    x0,y0,x1,y1=46,56,256,408;im[y0+8:y1+10,x0+8:x1+10]=(im[y0+8:y1+10,x0+8:x1+10]*.4).astype(np.uint8);im[y0-2:y1+2,x0-2:x1+2]=(14,12,22);im[y0:y1,x0:x1]=ramp(np.clip(.5+.04*n-.001*(X-100)-.0006*(Y-100),0,.99),hx('0a2c30 124448 1c6264 2e8482 54a8a0'),.8)[y0:y1,x0:x1]
    a,b,c,d=x0+12,y0+30,x1-12,y1-14;im[b-1:d+1,a-1:c+1]=(30,24,40);im[b:d,a:c]=ramp(np.clip(.86+.03*n-.0006*(X-a)-.0004*(Y-b),0,.99),hx('8a7c78 b0a296 ccc0ae e2d8c4 f0e8d6 f8f2e4 fffaf0'),.7)[b:d,a:c]
    cv2.rectangle(im,(116,46),(186,82),(14,12,22),-1);im[48:80,118:184]=ramp(np.clip(.75-.012*(Y-48)+.05*n,0,.99),hx('4c566a 76839a a0adc0 c4cfdc eef4f8'),.7)[48:80,118:184];cv2.circle(im,(151,58),5,(40,44,60),-1)
    txt(im,(151,104),'THEATRE LIST',VT(32),(30,60,70),'mm');im[118:120,a+8:c-8]=(30,60,70)
    for i in range(7):
        y=134+i*36;cv2.rectangle(im,(a+10,y),(a+28,y+18),(120,110,120),2);r=np.random.default_rng(i)
        if i in(0,1,2):
            x=a+38
            while x<c-26:w_=int(r.integers(8,24));im[y+4:y+7,x:x+w_]=(150,142,150);im[y+11:y+14,x:x+max(4,w_-6)]=(178,170,174);x+=w_+6
            cv2.line(im,(a+13,y+9),(a+18,y+14),(34,150,130),3);cv2.line(im,(a+18,y+14),(a+27,y+2),(34,150,130),3)
        im[y+26:y+27,a+8:c-8]=(196,186,176)
    return im
o['desk']=desk()
def pen():
    a=np.zeros((160,130,4),np.uint8);tip=np.array([8.,150.]);u=np.array([.62,-.785]);w=np.array([.785,.62])
    for d0,d1,r0,r1,c in((0,12,1,4,(196,170,90)),(12,18,5,6,(230,234,240)),(18,120,7,8,(120,50,110)),(120,128,8,8,(226,190,90)),(128,176,8,6,(84,30,84))):
        z=np.array([tip+u*d0-w*r0,tip+u*d0+w*r0,tip+u*d1+w*r1,tip+u*d1-w*r1]).round().astype(np.int32);cv2.fillPoly(a,[z],(*c,255));cv2.polylines(a,[z],True,(20,12,30,255),1);z=np.array([tip+u*d0-w*r0*.6,tip+u*d0-w*r0*.1,tip+u*d1-w*r1*.1,tip+u*d1-w*r1*.6]).round().astype(np.int32);cv2.fillPoly(a,[z],(*[min(255,i+70) for i in c],255))
    return a
o['pen']=pen()
f=pickle.load(open('/home/claude/px/vid/twodates/a/fet.pkl','rb'));g=lambda a:a[0] if isinstance(a,tuple) else a;o['grow']=[[g(a) for a in l] for l in(f['row'][2],f['late'][1],f['late'][4])]
pickle.dump(o,open(A_+'prop.pkl','wb'))
def on(a,bg=(70,60,80)):
    b=a[...,:3].copy();b[a[...,3]==0]=bg;return b
L=[on(rgba(*o['ut'])),o['desk'],on(o['pack']),on(o['cap'][0]),on(o['pen'])];h=520;cv2.imwrite(HERE+'t/prop.png',np.concatenate([np.pad(a,((0,h-len(a)),(0,4),(0,0))) for a in L],1)[...,::-1])
