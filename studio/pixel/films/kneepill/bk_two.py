from hcup import *
import hcup as HC
R=CAMA(.10,.22);c=wr+u*.40;w,h,ext=190,400,400/118.
H2=dict(curl={2:(8,14,8),3:(6,12,8),4:(9,14,9),5:(14,18,10),1:(-4,6,10)},spr={2:8,3:2,4:-5,5:-13,1:6},op=(8,-8),flex=-4);o={}
for nm,lx in(('l',1),('r',-1)):
    f=[scene(R,c,ext,w,h,dict(H2,curl={k:tuple(x+d*(3 if k%2 else -3) for x in v) for k,v in H2['curl'].items()}),cup=False,lx=lx,aon=14) for d in(-1,1)];o[nm]=f
pickle.dump(o,open(OUT+'a/two.pkl','wb'));I=[]
for k in'lr':
    for d in o[k]:a=d['im'].copy();a[~d['m']]=(200,190,140);I.append(a)
import pickle as pk
P=lambda n:pk.load(open(OUT+'a/'+n+'.pkl','rb'))
S=P('sto');q=P('b_kidney')['kid']['im'].copy();q[~P('b_kidney')['kid']['m']]=90
K=pk.load(open('/home/claude/px/vid/stone/a/kid.pkl','rb'))[0][0]
print([getattr(z,'shape',type(z)) for z in K]);K0=K[0];pk.dump(K,open(OUT+'a/kcut.pkl','wb'))
I=[np.pad(a,((0,520-a.shape[0]),(0,0),(0,0))) for a in I]+[S['im'],K0,q]
cv2.imwrite(OUT+'t/j.png',np.concatenate([a[:520] for a in I],1)[...,::-1])
