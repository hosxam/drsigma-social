"""the player, always clothed: football kit, and T-shirt + shorts in the clinic (bare feet, left ankle bruised or braced)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/plumankle/lib')
from body import *
import body as B_
D='/home/claude/px/vid/plumankle/'
YEL=hx('4a2a02 7a4a06 a86c0a d09414 f0b824 fccc3c ffdc64 ffe992 fff4c0 fffce6 ffffff');NAV=hx('080e24 101a3c 1a2a58 263c78 365298 4a6cb4 6888ca 8eaade b6caee dae6fa f6faff')
BLK=hx('060810 0c1020 161e32 222e48 324262 465a7e 5e769a 8096b4 a8bace d2dcea f4f8fc');TEE=hx('0a3a40 10525a 187078 249098 3aaeb0 60c8c4 8cdcd4 b4ebe2 d6f6ee f0fdf8 ffffff');GRY=hx('24283a 363c52 4c546e 666f8a 828ca6 a0a9c0 bec6d8 d8dee8 ecf0f6 fafcff ffffff')
PURP=hx('14061e 240a34 34104a 461860 582274 6c2e86 803c98 9850aa b470be d09ad2 e8c8e6')
O._C['h_shorts']=[('h_shorts',trousers(-.29,.023,.016))]
S_=lambda k,sel,off,sm:O._C.__setitem__(k,[(k,shell(sel,off,sm))])
S_('h_legs',lambda c:c[:,1]<-.20,0.,0);S_('h_sock',lambda c:(c[:,1]<-.50)&(c[:,1]>-.86),.009,3);S_('h_sokb',lambda c:(c[:,1]<-.53)&(c[:,1]>-.555),.0115,1);S_('h_bt',lambda c:c[:,1]<-.805,.013,10)
S_('h_bruise',lambda c:(c[:,1]<-.79)&(c[:,1]>-.878)&(c[:,2]<.006)&(c[:,0]>.165)&(np.hypot(c[:,1]+.836,(c[:,2]+.036)*.85)<.036),.0065,6)
S_('h_brace',lambda c:(c[:,1]<-.72)&(c[:,0]>0)&(c[:,2]<.055),.010,4);S_('h_brst',lambda c:(c[:,0]>0)&((np.abs(c[:,1]+.735)<.010)|((np.abs(c[:,1]+.835+.8*(c[:,2]))<.011)&(c[:,2]<.055))),.0135,1)
SKN_=TAN
base=[('h_skinc','.',SKN_,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x')]
KIT=base+[('h_legs','.',SKN_,'skin'),('h_shirt','.',YEL,'bone'),('h_shorts','.',NAV,'bone'),('h_sock','.',YEL,'bone'),('h_sokb','.',NAV,'bone'),('h_bt','.',BLK,'bone')]
CLN=base+[('h_legs','.',SKN_,'skin'),('h_shirt','.',TEE,'bone'),('h_shorts','.',GRY,'bone')]
BRU=CLN+[('h_bruise','.',PURP,'skin')];BRC=CLN+[('h_brace','.',BLK,'bone'),('h_brst','.',TEE,'x')]
def L(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def footpix(d,P,side='L'):
    """lowest point of the feet in sprite pixels"""
    f=poser(P);V=[];
    for n in('h_legs',):
        v=np.asarray(O._C[n][0][1].vertices,float);k=(v[:,1]<-.8);q=f(v,n)[k];s=v[k][:,0]>0;V=q;vw=d['view'];p=(q-vw['c'])@vw['R'].T;X,Y=p[:,0]*vw['s']+vw['w']/2,vw['h']/2-p[:,1]*vw['s']
        i=Y[s].argmax();j=Y[~s].argmax();return dict(L=(X[s][i],Y[s][i]),R=(X[~s][j],Y[~s][j]))
def shot(kit,P,aon=16,**k):
    d=face(sprite(kit,deform=poser(P),aol=.1,aon=aon,**k),P);nm=np.array(d['names']+['']);b=(nm[d['pid']]=='h_bruise')&d['m'];im=d['im'];e1=cv2.erode(b.astype(np.uint8),np.ones((3,3)))>0;e2=cv2.erode(b.astype(np.uint8),np.ones((5,5)))>0
    if b.any():
        g=im.astype(float).max(-1,keepdims=True);sk=np.clip(np.array([1.35,.92,.70])*g*1.05,0,235);yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]]
        for q,w in((b&~e1,.80),(e1&~e2,.42)):im[q]=(im[q]*(1-w)+sk[q]*w).astype(np.uint8)
    o=dict(im=im,m=d['m']);o.update(footpix(d,P));return o
# jump: run-up take off, header, falling, landing on the side of the left foot, knees give
J0=dict(waist=(14,0,0),neck=(-14,0,0),hipL=(-30,0,0),hipR=(18,0,0),knL=(34,0,0),knR=(52,0,0),anL=(-6,0,0),anR=(30,0,0),shL=(34,0,0),shR=(-44,0,0),elL=(-40,0,0),elR=(-70,0,0))
J1=dict(waist=(-10,0,0),neck=(-22,0,0),hipL=(12,0,-4),hipR=(-22,0,4),knL=(40,0,0),knR=(64,0,0),anL=(34,0,0),anR=(34,0,0),shL=(-34,0,26),shR=(-30,0,-24),elL=(-34,0,0),elR=(-40,0,0))
J2=dict(waist=(10,0,0),neck=(12,0,0),hipL=(-10,0,-3),hipR=(-34,0,6),knL=(12,0,0),knR=(66,0,0),anL=(26,0,-14),anR=(24,0,0),shL=(-16,0,34),shR=(-14,0,-34),elL=(-24,0,0),elR=(-24,0,0))
J3=dict(waist=(16,0,-8),neck=(14,0,-6),hipL=(-20,0,-10),hipR=(-46,0,10),knL=(30,0,0),knR=(74,0,0),anL=(4,0,-34),anR=(24,0,0),shL=(-10,0,40),shR=(-10,0,-38),elL=(-16,0,0),elR=(-40,0,0))
J4=dict(rroot=(0,0,-10),waist=(30,0,-14),neck=(20,0,-8),hipL=(-58,0,-10),hipR=(-52,0,10),knL=(86,0,0),knR=(94,0,0),anL=(-10,0,-38),anR=(10,0,0),shL=(-10,0,34),shR=(-34,0,-14),elL=(-20,0,0),elR=(-60,0,0))
KEY=[J0,J1,J2,J3,J4]
def walk(p,limp=0.):
    """p 0..1 one full cycle (two steps)"""
    a=2*np.pi*p;P=dict(neck=(4,0,0),waist=(3,0,1.5*np.sin(a)))
    for s,f in(('L',a),('R',a+np.pi)):
        h=-24*np.sin(f)+2;sw=max(0,np.cos(f));k=6+50*sw**1.4;P['hip'+s]=(h-k*.22,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(-(h-k*.22)-k+(8*np.sin(f+2.6) if np.cos(f)<0 else 10*sw),0,0)
        P['sh'+s]=(20*np.sin(f),0,-11 if s=='L' else 11);P['el'+s]=(-22-10*np.sin(-f),0,0)
    return P
if __name__=='__main__':
    import time;t=time.time();fast='test' in sys.argv;aon=5 if fast else 16
    kj=dict(cen=(0,-.02,.0),ext=2.6,yaw=-28,pitch=3,w=300,h=420);kw=dict(cen=(0,.0,.0),ext=2.45,yaw=-64,pitch=3,w=260,h=430)
    us=[0,1,2,3,4] if fast else [0,.33,.66,1,1.33,1.66,2,2.5,3,3.33,3.66,4];o=[]
    for u in us:i=min(3,int(u));o.append(shot(KIT,L(KEY[i],KEY[i+1],u-i),aon,**kj))
    n=4 if fast else 12;wb=[shot(BRU,walk(i/n),aon,**kw) for i in range(n)];print(time.time()-t,flush=True);wr=[shot(BRC,walk(i/n),aon,**kw) for i in range(n)]
    pickle.dump(o,open(D+'a/jump.pkl','wb'));pickle.dump(wb,open(D+'a/walkb.pkl','wb'));pickle.dump(wr,open(D+'a/walkr.pkl','wb'));print(time.time()-t)
    R=[]
    for x in o+wb+wr[:2]:
        a=x['im'].copy();a[~x['m']]=(60,80,70);cv2.circle(a,tuple(int(q) for q in x['L']),3,(255,0,0),-1);R.append(np.pad(a,((0,430-a.shape[0]),(0,300-a.shape[1]),(0,0))))
    n=6 if fast else 12;R+=[R[0]*0]*(-len(R)%n);cv2.imwrite(D+'pm.png',np.concatenate([np.concatenate(R[i:i+n],1) for i in range(0,len(R),n)],0)[...,::-1])
