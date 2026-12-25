from nb import *
import time;t0=time.time()
T_='t' in sys.argv;AO=5 if T_ else 16
def W1(n,o):
    if not T_:pickle.dump(o,open(A_+n+'.pkl','wb'))
    print(n,round(time.time()-t0,1),flush=True)
def show_(L,n,bg=(40,110,120),k=1.5):
    o=[]
    for q in L:
        a=np.full((520,300,3),bg,np.uint8)
        for s in (q if isinstance(q,list) else [q]):paste(a,s)
        o.append(a)
    cv2.imwrite(HERE+f't/{n}.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
OP=-.24
def hook():
    P=dict(STP,neck=(-2,-10,0),waist=(3,0,0));cam=fcam(P,1240,-2,2,(0,-.035,0));o={}
    for i,j in enumerate((0,.25,.5,.75,1.)):o['j%d'%i]=grab(nshot(dict(P,neck=(-2-2*j,-10,0)),cam,jaw=.62*j,lid=OP,gaze=(-.10,-.20),aon=AO),KEEP)
    o['c0']=grab(nshot(P,cam,jaw=.0,lid=OP,sm=1.,aon=AO),KEEP);o['c1']=grab(nshot(P,cam,jaw=.10,lid=OP,aon=AO),KEEP);o['b']=grab(nshot(P,cam,lid=1.,aon=AO),KEEP);lashes(o['b'],o['c0'])
    W1('hook',o);show_([o[k] for k in('j0','j2','j4','c0','b')],'hook')
def eyes():
    P=dict(STP,neck=(0,0,0));cam=fcam(P,2850,0,1,(0,.004,0));o={}
    for n,g,l in(('e0',(0,0),OP-.1),('e1',(-.16,0),OP-.1),('e2',(.16,0),OP-.1)):o[n]=grab(nshot(P,cam,lid=l,gaze=g,aon=AO,frown=.3),KEEP)
    W1('eyes',o);show_([o[k] for k in('e0','e1','e2')],'eyes')
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
