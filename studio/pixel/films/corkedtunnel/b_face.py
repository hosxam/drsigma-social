"""the girl's portrait: younger face, two head angles; painted eyes stay live"""
import sys;sys.path.insert(0,'/home/claude/px/vid/corkedtunnel')
import geoc
from geoc import *
import facec,pickle
A_='/home/claude/px/vid/corkedtunnel/a/';HERE='/home/claude/px/vid/corkedtunnel/'
SK=hx('34140e 5a2818 844428 aa623e c87e56 de9c70 eebc90 f8d8b0 fee8cc fff4e4 ffffff')
HJ=hx('04202a 08343e 0e4c54 16686c 218684 38a49c 62beb2 92d6c8 bfeadd e2f8ef ffffff')   # turquoise scarf
DR=hx('1c0a30 301650 482672 623a92 7e54ae 9a72c6 b494d8 ccb4e6 e2d2f2 f4ecfa ffffff')   # violet top
geoc.TUc=hx('08343e 0e4c54 16686c 218684 38a49c 62beb2 92d6c8 bfeadd e2f8ef ffffff')
AX_=(-.006,-.050)
def young(v):
    """rounder cheeks, short soft chin, small nose"""
    v=np.array(v,float);x,y,z=v.T;fr=np.clip((z+.05)/.05,0,1);dx=x+.0065;g=lambda c,w:np.exp(-((y-c)/w)**2)
    k=(.045*g(.715,.022)-.05*g(.672,.014))*fr*np.clip(np.abs(dx)/.02,0,1);v[:,0]=x+dx*k
    v[:,2]=z+.0030*g(.722,.017)*np.exp(-((np.abs(dx)-.034)/.017)**2)*fr-.0040*np.exp(-(dx/.013)**2)*g(.726,.013)*fr-.0022*np.exp(-(dx/.010)**2)*g(.748,.014)*fr
    v[:,1]=y+.0050*np.clip((.690-y)/.03,0,1)*fr*np.exp(-(dx/.05)**2);return v
def head(yaw,nod=0.,aon=16,ext=.36,cen=(-.004,.690,0),w=300,h=520):
    def df(v,n):
        v=drape(v) if n=='tunic' else (young(hijab(v,n)) if n=='VH_F_skin' else hijab(v,n));v=np.array(v,float);k=np.clip((v[:,1]-.545)/.125,0,1);k=k*k*(3-2*k);a=np.radians(yaw)*k;x,z=v[:,0]-AX_[0],v[:,2]-AX_[1];c,s=np.cos(a),np.sin(a);v[:,0]=AX_[0]+x*c+z*s;v[:,2]=AX_[1]-x*s+z*c
        b=np.radians(nod)*k;y,z=v[:,1]-.66,v[:,2]-AX_[1];v[:,1]=.66+y*np.cos(b)-z*np.sin(b);v[:,2]=AX_[1]+y*np.sin(b)+z*np.cos(b);return v
    d=sprite([('skinf','.',SK,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin')],w,h,ext=ext,cen=cen,yaw=6,pitch=0,aon=aon,deform=df)
    P=d['P'].copy();b=-np.radians(nod);y,z=P[...,1]-.66,P[...,2]-AX_[1];P[...,1]=.66+y*np.cos(b)-z*np.sin(b);P[...,2]=AX_[1]+y*np.sin(b)+z*np.cos(b);a=-np.radians(yaw);x,z=P[...,0]-AX_[0],P[...,2]-AX_[1];P[...,0]=AX_[0]+x*np.cos(a)+z*np.sin(a);P[...,2]=AX_[1]-x*np.sin(a)+z*np.cos(a)
    d['P']=P;d=fix(d);return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32))
if __name__=='__main__':
    q='q' in sys.argv;ao=5 if q else 16
    o=dict(front=head(-4,2,ao,.43,(-.004,.706,0)),down=head(-4,11,ao,.43,(-.004,.706,0)),cheek=head(-24,2,ao,.150,(.030,.722,0)))
    pickle.dump(o,open(A_+'face.pkl','wb'))
    facec.EW=.0186;S=[]
    for n,k in(('front',dict(o=1.,worry=.5)),('front',dict(o=1.,smile=.7)),('front',dict(o=.05)),('down',dict(o=.4,gaze=(0,-.2),worry=.3)),('cheek',dict(o=1.))):
        f=o[n];a=facec.paint(f['im'],f['P'],f['face'],**k);a[~f['m']]=(240,214,120);S.append(a)
    cv2.imwrite(HERE+'t/face.png',np.concatenate(S,1)[...,::-1])
