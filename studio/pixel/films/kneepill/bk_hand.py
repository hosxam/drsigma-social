from hcup import *
import hcup as HC,time
t0=time.time()
z=D_*.62+LAT*.52+U_*.35;R=Rv(LAT,z);HC.CC=CC+NN*.05;CC=HC.CC;c=wr+U_*.36+NN*.25-LAT*.02;ext=3.3;w,h=330,340
def alone(ctr,ax_,a,aon=12,ext=1.9,w=200,h=200,R=R):im,m,z_=cupimg(R,ctr,ext,w,h,-1,ctr,ax_,aon);return dict(im=im[:,::-1].copy() if 0 else im,m=m)
if 'test' in sys.argv:
    I=[]
    for z in(D_*.62+LAT*.52+U_*.35,D_*.62+LAT*.52-U_*.35,NN*.5+LAT*.5+U_*.7,NN*.8+LAT*.5-U_*.1):
        d=scene(Rv(LAT,z),c,ext,w,h,GR,lx=-1,aon=6);a=d['im'];a[~d['m']]=(200,190,140);I.append(a)
    cv2.imwrite(OUT+'v/h.png',np.concatenate([np.concatenate(I[:2],1),np.concatenate(I[2:],1)],0)[...,::-1]);print(time.time()-t0)
Z3=NN*.5+LAT*.5+U_*.7;Z1=D_*.62+LAT*.52+U_*.35
def gr(th,op,sp=0):return dict(GR,curl={**GR['curl'],1:th},op=op,spr={**GR['spr'],1:sp})
if 'test2' in sys.argv:
    I=[]
    for z in(Z3,Z1):
        for th,op,dl in(((4,14,22),(60,-6),.0),((-10,6,10),(38,-20),.0),((-4,4,6),(75,-10),.10),((8,20,30),(80,0),.12)):
            HC.CC=CC+LAT*dl;d=scene(Rv(LAT,z),c,ext,w,h,gr(th,op),lx=-1,aon=5);a=d['im'];a[~d['m']]=(200,190,140);I.append(a[60:330])
    cv2.imwrite(OUT+'v/h.png',np.concatenate([np.concatenate(I[:4],1),np.concatenate(I[4:],1)],0)[...,::-1]);print(time.time()-t0)

if 'bake' in sys.argv:
    o={};HC.CC=CC+LAT*.12;C0=HC.CC;G4=gr((8,20,30),(80,0));w,h=300,400;ext=400/132.
    for nm,z,off in(('h',Z3,-U_*.42+LAT*.10),('d',Z1,-U_*.40+LAT*.18)):
        R=Rv(LAT,z);c=C0+off;d=scene(R,c,ext,w,h,G4,lx=-1,aon=16)
        # which pixels are tea
        ci,cm,cz=cupimg(R,c,ext,w,h,-1,C0,LAT,2);T_=HC.LAST;d['tea']=T_&(np.abs(d['im'].astype(int)-ci).sum(-1)<60)
        q=(C0-c)@R.T;d['cc']=(float(w/2-q[0]*h/ext),float(h/2-q[1]*h/ext));o[nm]=d;print(nm,d['cc'],time.time()-t0,flush=True)
        if nm=='h':o['open']=[scene(R,c,ext,w,h,mixd(G4,OP,k),cup=False,lx=-1,aon=14) for k in(.25,.5,.74)]
    R=Rv(LAT,Z3);R2=R@np.diag([1,1,1.]);I=[]
    for i in range(20):
        a=np.radians(i*18);y=rot(R[2],a)@(rot(R[0],.35*np.sin(a))@LAT);im,m,z_=cupimg(R,C0,200/132.,200,200,-1,C0,y,10,tea=False,zz=R[2]+.3*R[0]);I.append(dict(im=im,m=m))
    o['fall']=I;I=[];E=np.eye(3)
    for i in range(9):                    # lying on its side on the floor, seen from above, rolling a little
        a=np.radians(-28+7*i);y=nrm(np.array([.80,-.22,.52]));z0=nrm(np.cross(y,[0,1,.0]));zz=rot(y,a+.6)@z0;im,m,z_=cupimg(E,np.zeros(3),1.5,260,260,1,np.zeros(3),y,16,tea=False,zz=zz);I.append(dict(im=im,m=m))
    o['lie']=I;im,m,z_=cupimg(Rv(np.array([0,1,0.]),np.array([.0,.42,1.])),np.zeros(3),1.5,260,260,1,np.zeros(3),np.array([0,1,0.]),16);o['stand']=dict(im=im,m=m,tea=HC.LAST)
    pickle.dump(o,open(OUT+'a/hand.pkl','wb'));F_=lambda d:(lambda a:(a.__setitem__(~d['m'],(200,190,140)),np.pad(a,((0,400-a.shape[0]),(0,0),(0,0))))[1])(d['im'].copy())
    cv2.imwrite(OUT+'v/h.png',np.concatenate([F_(x) for x in(o['h'],o['open'][0],o['open'][2],o['d'],o['fall'][3],o['fall'][8],o['lie'][0],o['lie'][8],o['stand'])],1)[...,::-1]);print(time.time()-t0)
