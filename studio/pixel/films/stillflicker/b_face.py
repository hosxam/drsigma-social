"""her portrait, head turned by any angle; painted from un-turned coordinates"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
import geope
from geope import *
from facepe import paint
import pickle
A_='/home/claude/px/vid/stillflicker/a/';HERE='/home/claude/px/vid/stillflicker/'
SKW=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJ=hx('0c1c34 14304e 1e486a 2e6286 447ea0 629ab4 84b4c6 a8ccd6 cae0e4 e6f2f2 ffffff');DR=hx('200a22 38143a 522252 6c346a 864a82 a0649a b882b0 cea2c6 e2c4da f2e2ee ffffff')
geope.TUc=hx('14304e 1e486a 2e6286 447ea0 629ab4 84b4c6 a8ccd6 cae0e4 e6f2f2 ffffff')
AX_=(-.006,-.050)
def ry(a):c,s=np.cos(a),np.sin(a);return c,s
def jaw(v,k):v=np.array(v,float);w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006;return v
def head(yaw,nod=0.,aon=16,looks=((.95,0,.75,(0,0)),(.08,0,.75,(0,0)))):
    def df(v,n):
        v=drape(v) if n=='tunic' else jaw(hijab(v,n),.95);v=np.array(v,float);k=np.clip((v[:,1]-.545)/.125,0,1);k=k*k*(3-2*k);a=np.radians(yaw)*k;x,z=v[:,0]-AX_[0],v[:,2]-AX_[1];c,s=ry(a);v[:,0]=AX_[0]+x*c+z*s;v[:,2]=AX_[1]-x*s+z*c
        b=np.radians(nod)*k;y,z=v[:,1]-.66,v[:,2]-AX_[1];v[:,1]=.66+y*np.cos(b)-z*np.sin(b);v[:,2]=AX_[1]+y*np.sin(b)+z*np.cos(b);return v
    d=(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',DR,'skin')],300,520,ext=.40,cen=(-.004,.680,0),yaw=9,pitch=0,aon=aon,deform=df))
    P=d['P'].copy();b=-np.radians(nod);y,z=P[...,1]-.66,P[...,2]-AX_[1];P[...,1]=.66+y*np.cos(b)-z*np.sin(b);P[...,2]=AX_[1]+y*np.sin(b)+z*np.cos(b);a=-np.radians(yaw);x,z=P[...,0]-AX_[0],P[...,2]-AX_[1];P[...,0]=AX_[0]+x*np.cos(a)+z*np.sin(a);P[...,2]=AX_[1]-x*np.sin(a)+z*np.cos(a)
    d['P']=P;d=fix(d)
    return [(paint(d['im'],P,d['face'],e,w,g,1,0,s,0,.10),d['m']) for e,w,s,g in looks]
if __name__=='__main__':
    q='q' in sys.argv;S_=(.50,.30,-.05,(0,-.12));C_=(.08,.30,-.05,(0,0))
    if q:o=head(-36,8,5,(S_,))+head(-19,4,5,(S_,))+head(-4,0,5,((.95,0,.5,(0,0)),(.95,-.05,.80,(0,0))));show([dict(im=a,m=m) for a,m in o],HERE+'t/face.png',k=1.,bg=(40,60,56))
    else:
        o=dict(away=head(-36,8,16,(S_,C_,(.72,.35,-.1,(.0,-.05)))))
        for i,(y,n,l) in enumerate(((-36,8,.0),(-28,6,.1),(-19,4,.25),(-11,2,.4),(-4,0,.55))):o['t%d'%i]=head(y,n,16,((.55+.10*i,.25-.06*i,l,(0,-.08+.02*i)),))
        o['to']=head(-4,0,16,((.95,0,.55,(0,0)),(.08,0,.55,(0,0)),(.95,-.05,.80,(0,0)),(.08,-.05,.80,(0,0))));pickle.dump(o,open(A_+'face.pkl','wb'));show([dict(im=a,m=m) for a,m in o['away']+[o['t%d'%i][0] for i in range(5)]+o['to'][2:3]],HERE+'t/face.png',k=.8,bg=(40,60,56))
