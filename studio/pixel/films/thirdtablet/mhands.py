import sys;import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/thirdtablet/'
BRN=(P_['skin'].astype(float)*.45+P_['skindark']*.55).astype(np.uint8)
src=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()},{k:A@v for k,v in I['nd'].items()}
def nails(J,ND=None):return None
SLV=hx('2a1408 4a260c 744010 9c5c16 c07c22 dc9c34 f0ba54 fad27c fde6ac fff4d6 ffffff')
def sleeve(m,y0=-.62):
    v=m.vertices;R=[];ys=np.linspace(y0,v[:,1].min()+.02,150);Q=[]
    for y in ys:q=v[np.abs(v[:,1]-y)<.07];lo,hi=q.min(0),q.max(0);Q.append([(lo[0]+hi[0])/2,(lo[2]+hi[2])/2,(hi[0]-lo[0])/2,(hi[2]-lo[2])/2])
    Q=gaussian_filter(np.array(Q),(9,0),mode='nearest');th=np.linspace(0,2*np.pi,48,endpoint=False)
    for i,(y,(cx,cz,a,b)) in enumerate(zip(ys,Q)):
        cuff=(.028+.010*(i%4<2))*(i<18);w=1+.045*np.sin(y*13+2.2*np.sin(th*2+y))+.025*np.sin(th*5+y*6);R.append(np.stack([cx+(a+.075+cuff)*np.cos(th)*w,np.full(48,y),cz+(b+.075+cuff)*np.sin(th)*w],1))
    V=np.concatenate([(R[0]-R[0].mean(0))*.86+R[0].mean(0)]+R);F=[]
    for j in range(len(R)):
        for i in range(48):a,b=j*48+i,j*48+(i+1)%48;F+=[[a,b,a+48],[b,b+48,a+48]]
    t=trimesh.Trimesh(V,np.array(F),process=False);t.fix_normals();return t
def shot(C,S,mir=1,yaw=180,pitch=0,roll=0,w=300,h=400,ext=3.4,cen=(0,.4,0),aon=18):
    m,J,ND=norm(*hand(C,S));k=np.array([mir,1,1.]);m=trimesh.Trimesh(m.vertices*k,m.faces if mir>0 else m.faces[:,::-1],process=False);O._C['g']=[('g',m)];O._C['sl']=[('sl',sleeve(m))]
    d=sprite([('g','.',BRN,'skin'),('sl','.',SLV,'bone')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004)
    R_=nview(yaw,pitch,roll);FC={a:float((R_@(-v*k))[2]) for a,v in ND.items()};J={a:[d['pix'](p*k) for p in q] for a,q in J.items()};im=d['im']
    M=d['m'];g=np.random.default_rng(3);yy,xx=np.mgrid[0:h,0:w]
    # knuckle creases and nails, painted on the back of the hand
    for f in range(1,6):
        P=[np.array([float(q[0]),float(q[1])]) for q in J[f]];t=P[3]-P[2];L=np.linalg.norm(t)+1e-6;t=t/L;n_=np.array([-t[1],t[0]])
        if FC[f]>.25 and L>5:
            c=P[2]+t*L*.80;a=(xx-c[0])*t[0]+(yy-c[1])*t[1];b=(xx-c[0])*n_[0]+(yy-c[1])*n_[1];NW=NWID*h/ext
            e=(np.abs(a/(L*.30))**2.6+np.abs(b/NW)**2.6);k_=M&(e<1);im[k_]=(im[k_]*.55+np.array([236,186,164])*.45).astype(np.uint8);k_=M&(e<1)&(a>L*.17);im[k_]=(244,226,206);k_=M&(e>=1)&(e<1.55);im[k_]=(im[k_]*.62).astype(np.uint8);k_=M&(e<.55)&(b<-L*.05)&(b>-L*.12);im[k_]=np.minimum(255,im[k_].astype(int)+36)
        for j,q in((1,3),(2,2)):
            if f==1 and j==1:continue
            u=P[j]-P[j-1];l=np.linalg.norm(u)+1e-6;u=u/l;n2=np.array([-u[1],u[0]])
            if l<9:continue
            for o in range(q):
                a=(xx-P[j][0])*u[0]+(yy-P[j][1])*u[1]-(o-(q-1)/2)*3.6;b=(xx-P[j][0])*n2[0]+(yy-P[j][1])*n2[1];k_=M&(np.abs(a-.012*b*b*(1 if o else -1))<.6)&(np.abs(b)<l*.20);im[k_]=(im[k_]*.72).astype(np.uint8)
    return dict(im=im,m=M,J={a:[(float(p[0]),float(p[1])) for p in q] for a,q in J.items()})
NWID=.062
OPEN=({2:(4,8,5),3:(5,9,6),4:(6,11,7),5:(8,12,8),1:(-4,4,8)},{2:12,3:3,4:-6,5:-16,1:6})
def CL(q):return ({2:(26+8*q,34+18*q,22+10*q),3:(30+8*q,36+18*q,24+10*q),4:(34+8*q,38+16*q,24+8*q),5:(40+7*q,38+14*q,24+8*q),1:(14,24,26)},{2:7,3:2,4:-3,5:-9,1:2})
if __name__=='__main__':
    o={};o['open']=shot(*OPEN,w=300,h=520,ext=3.9,cen=(0,.18,0),aon=20);o['claw']=[shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=420,h=380,ext=2.85,cen=(.35,.0,0),aon=16) for q in np.linspace(0,1,5)]
    pickle.dump(o,open(HERE+'a/hands.pkl','wb'));show([o['open'],o['claw'][0],o['claw'][4]],HERE+'t/h.png',bg=(20,40,48),k=1)
