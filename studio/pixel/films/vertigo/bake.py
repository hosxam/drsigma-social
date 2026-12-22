import sys,time;sys.path[:0]=['/home/claude/px/vid/vertigo']
from body import *
D='/home/claude/px/vid/vertigo/assets_local/'
def go(which,test=False):
    o={}
    if which=='bed':
        for i,a in enumerate([0,90] if test else np.linspace(0,1,9)*90):
            Rb,Rh=bedR(a*.86),bedR(a);o[i]=person(Rb,Rh,E3,400,300,.36,tuple(NK+[.022,.012,0]),aon=10)
    if which=='tr':
        K=['sit0','dh','left','roll','sit1']
        L=[TR[k] for k in K] if test else [(sl(TR[a][0],TR[b][0],u),sl(TR[a][1],TR[b][1],u)) for a,b in zip(K,K[1:]) for u in np.linspace(0,1,8)[:-1]]+[TR['sit1']]
        for i,(Rb,Rh) in enumerate(L):o[i]=person(Rb,Rh,CAMT,300,250,.66,tuple(NK+[.02,-.02,0]),aon=8);print(i,flush=True)
    if which=='prof':
        VV=Ry(90);kw=dict(w=300,h=340,ext=.36,cen=tuple(NK+[0,.075,0]));o[0]=person(E3,E3,VV,**kw);o[1]=sprite([('brain','.','brain','brain')],deform=lambda v,n:NK+(v-NK)@VV.T,yaw=0,pitch=0,aon=20,aol=.012,**kw);o[1].pop('pix')
        for k in(0,1):o[k]['ear']=((-NK+[-.085,.80,.006]))
    if which=='eyes':o[0]=person(E3,E3,E3,300,440,.200,(0,.800,0),aon=16)
    if which=='eye1':o[0]=person(E3,E3,E3,300,440,.080,(-.035,.804,0),aon=16)
    if which=='yaw':
        for i,a in enumerate(np.linspace(-50,50,9)):o[i]=person(Ry(a*.12),Ry(a),Rx(6),130,130,.40,tuple(NK+[0,.055,0]),aon=10)
    return o
t=time.time();w=sys.argv[1];T=len(sys.argv)>2;o=go(w,T);print(time.time()-t)
if not T:pickle.dump(o,open(D+w+'.pkl','wb'))
q=[]
for i in o:a=o[i]['im'].copy();a[~o[i]['m']]=(30,34,60);q.append(a)
q+=[q[0]*0]*(-len(q)%6 if len(q)>6 else 0);n=min(6,len(q));cv2.imwrite(f'/tmp/vt_{w}.png',np.concatenate([np.concatenate(q[i:i+n],1) for i in range(0,len(q),n)],0)[...,::-1])
