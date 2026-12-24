"""she scrubs her cheeks with both hands (posed mesh, clothed, hijab), seen from the mirror"""
import sys;sys.path[:0]=['/home/claude/px/vid/loudfilm']
from bk_her import *
OUT='/home/claude/px/vid/corkedtunnel/'
K.HIJ=hx('04202a 08343e 0e4c54 16686c 218684 38a49c 62beb2 92d6c8 bfeadd e2f8ef ffffff');K.TUN=hx('1c0a30 301650 482672 623a92 7e54ae 9a72c6 b494d8 ccb4e6 e2d2f2 f4ecfa ffffff');K.SKW=hx('34140e 5a2818 844428 aa623e c87e56 de9c70 eebc90 f8d8b0 fee8cc fff4e4 ffffff')
q='q' in sys.argv;ao_=3 if q else 10
B=dict(root=(0,0,0),rroot=(0,0,0),hipL=(0,0,-2),hipR=(0,0,2),knL=(0,0,0),knR=(0,0,0),anL=(0,0,0),anR=(0,0,0),waist=(6,0,0),neck=(8,0,0),shL=(-50,0,-10),shR=(-50,0,10),elL=(-110,0,0),elR=(-110,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
CAM=camera(0,2,860,(0,.70,0))
FL='/home/claude/px/vid/corkedtunnel/a/scrubp.pkl'
def poses2():
    if os.path.exists(FL):return pickle.load(open(FL,'rb'))
    o={};p0=dict(B)
    for i,(dx,dy) in enumerate(((0,.0),(.0,.022),(.010,-.016))):
        n=dict(B,neck=(8+(0,-2,2)[i],(0,3,-3)[i],0));p=n
        for sd,s,yy in(('L',1,dy),('R',-1,-dy)):
            m=headpt(n,(s*.052-.006,.676+yy,.052),(s*(.026+dx),0,.020));p=hand(p,sd,m,(-s*.25,.95,-.10),(-s*.75,.05,-.65),n=5,x0=[-70,0,-20*s,-125,0,0,0] if i==0 else list(o[0]['sh'+sd])+list(o[0]['el'+sd])+[o[0]['tw'+sd]])
        o[i]=p
    pickle.dump(o,open(FL,'wb'));return o
Z=poses2();R=[]
for i in range(1 if q else 3):
    R.append(shotx(her(Z[i]),CAM,[('fskin',dict(o=.30,brow=-.8,mouth=0.))],aon=ao_,w=300,h=520,pls=PLC));print(i,round(time.time()-t0),flush=True)
pickle.dump(R,open(OUT+'a/scrub.pkl','wb'));o=[]
for a in R:b=a['im'].copy();b[~a['m']]=(240,214,120);o.append(b)
cv2.imwrite(OUT+'t/scrub.png',np.concatenate(o,1)[...,::-1])
