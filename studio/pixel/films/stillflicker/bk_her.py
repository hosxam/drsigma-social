"""her: raspberry dress, mint-white scarf, standing behind the table, hand on her belly"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillflicker')
from pset import *
import pset
SKW=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJ=hx('2a4a54 44707a 62929a 82b0b4 a2cac8 bedcd8 d4eae4 e6f4ee f4fbf6 ffffff ffffff');DR=hx('22041a 420a30 641446 88205a ac3270 c84c86 dc6e9e ea94b8 f4b8d0 fbdae6 fff4f8')
WHO['H']=dict(sk=SKW,hj=HJ,dr=DR,sc=.95,sx=.78)
AM=.098
def bump(v,A=AM):
    v=np.asarray(v,float).copy();k=v[:,2]>-.03;up=np.where(v[:,1]>.17,.150,.20);w=np.exp(-((v[:,0]/.150)**2+((v[:,1]-.17)/up)**2))*k;v[:,2]+=A*w;return v
_robe=pset.robe
def robe(P,ph=None,amp=0.):
    m,v,p,st,n=_robe(dict(P,root=(0,0,0),rroot=(0,0,0),sc=1.),ph,amp);w=np.asarray(m.vertices,float);w[:,0]*=.80;w=bump(w);lo=np.clip((.02-w[:,1])/.5,0,1)*(w[:,2]>0);w[:,2]+=.028*lo
    return trimesh.Trimesh(P.get('sc',1.)*(w@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,p,st,n
pset.robe=robe
def her(P,sit=False):
    R,Q_=woman('H',P,extra=False,sit=sit);o=[]
    for r in R:
        if r[4]=='top':m=RAW['b_tee'];v=np.asarray(m.vertices,float);r=(trimesh.Trimesh(poser(Q_)(bump(v),'b_tee'),m.faces,process=False),v)+r[2:]
        o.append(r)
    return o
def handbel(P,side,s,y,o,dn):
    f=poser(P);q=f(bump(np.array([[s,y,.13]])),'b_tee')[0];q2=f(bump(np.array([[s,y,.23]])),'b_tee')[0];n=(q2-q)/np.linalg.norm(q2-q);return hold2(P,q+n*o,side,dn,-n)
B0=dict(root=(0,0,0),rroot=(0,-34,0),waist=(-3,0,0),neck=(10,10,0),shL=(4,0,-14),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
if __name__=='__main__':
    q='q' in sys.argv;f=A_+'pose1.pkl'
    if os.path.exists(f):P=pickle.load(open(f,'rb'))
    else:
        g=rot(*B0['rroot']);P=handbel(B0,'R',-.045,.115,.028,g@np.array([.75,-.35,.35]));P=handbel(P,'L',.045,.255,.028,g@np.array([-.8,-.25,.3]));pickle.dump(P,open(f,'wb'))
    F=lambda ey:[('fskin',dict(o=ey,brow=.35,gy=-.002))];C1=camera(0,4,430,(.02,.32,0));C2=camera(-34,4,255,(.0,.02,0));o=dict(up=[],side=None)
    for w_,nk,ey in([(0,10,1.)] if q else [(0,10,1.),(-.7,10,1.),(-1.4,10,1.),(0,10,.06),(-.7,24,.8),(-1.2,24,.8)]):
        o['up'].append(people([her(dict(P,waist=(-3+w_,0,0),neck=(nk,10,0)))],C1,faces=F(ey),aon=5 if q else 12,mood='day'));print(time.time()-t0,flush=True)
    o['side']=people([her(P)],C2,faces=F(1.),aon=5 if q else 10,mood='day')
    if not q:pickle.dump(o,open(A_+'her.pkl','wb'))
    showim(o['up'][:5]+[o['side']],'t/her.png',k=1.2,bg=(150,220,210))
