import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
HERE='/home/claude/px/vid/paperpouch/'
BRN=(P_['skin'].astype(float)*.45+P_['skindark']*.55).astype(np.uint8)
src=open('hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()},{k:A@v for k,v in I['nd'].items()}
def nails(J,ND=None):return None
GLOVE=hx('0a1a30 0e2c4c 14466c 1c668c 2a88a8 46a8be 6ec4d0 98dae0 c0ecec e4faf8 ffffff');SLV=hx('2c3244 4c5468 70788c 949cae b4bac8 ced2dc e2e4ea f0f1f4 fafafc ffffff ffffff')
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
    d=sprite([('g','.',GLOVE,'cartilage'),('sl','.',SLV,'bone')],w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=roll,aon=aon,aol=.3,edge=.004)
    R_=nview(yaw,pitch,roll);FC={a:float((R_@(-v*k))[2]) for a,v in ND.items()};J={a:[d['pix'](p*k) for p in q] for a,q in J.items()};im=d['im']
    M=d['m'];g=np.random.default_rng(3);yy,xx=np.mgrid[0:h,0:w]
    return dict(im=im,m=M,J={a:[(float(p[0]),float(p[1])) for p in q] for a,q in J.items()})
NWID=.062
OPEN=({2:(4,8,5),3:(5,9,6),4:(6,11,7),5:(8,12,8),1:(-4,4,8)},{2:12,3:3,4:-6,5:-16,1:6})
def CL(q):return ({2:(26+8*q,34+18*q,22+10*q),3:(30+8*q,36+18*q,24+10*q),4:(34+8*q,38+16*q,24+8*q),5:(40+7*q,38+14*q,24+8*q),1:(14,24,26)},{2:7,3:2,4:-3,5:-9,1:2})
PUSH=({2:(4,6,4),3:(4,6,4),4:(5,7,5),5:(6,8,6),1:(0,6,8)},{2:7,3:2,4:-3,5:-9,1:4})
OP2=({2:(6,8,5),3:(5,8,5),4:(7,9,6),5:(9,11,7),1:(-2,6,8)},{2:10,3:3,4:-4,5:-12,1:5})
FIST=lambda q:({2:(30+34*q,38+40*q,24+20*q),3:(32+34*q,40+40*q,26+20*q),4:(36+32*q,42+36*q,26+20*q),5:(42+28*q,42+34*q,26+20*q),1:(10+8*q,20+14*q,20+18*q)},{2:6,3:2,4:-3,5:-8,1:4})
if __name__=='__main__':
    G=dict(mir=1,yaw=180,pitch=20,roll=75,w=420,h=300,ext=2.5,cen=(0,0,0),aon=14);o=dict(grab=[shot(*FIST(q),**G) for q in(0,.35,.7,1)],push=shot(*OP2,**dict(G,pitch=0,roll=-90)),point=shot({2:(2,3,2),3:(62,78,44),4:(64,78,44),5:(66,76,44),1:(16,34,38)},{2:3,3:1,4:-2,5:-5,1:3},**G))
    pickle.dump(o,open(HERE+'a/hands.pkl','wb'));show(o['grab']+[o['push'],o['point']],HERE+'t/h.png',bg=(90,70,60),k=1)
