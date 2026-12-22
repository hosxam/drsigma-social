"""true coronal section of the head, repainted: bright water, warm brain; plus the fields that let the water be squeezed away"""
from secmesh import *
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
src=open('/home/claude/px/vid/epidural/bake4.py').read().split("if __name__")[0].split("from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G")[1]
WATER="'08306a 0e52a4 1c7cd4 46aaf0 92dcff'"
src=src.replace("'0c0e22 151a36 20284e 2e3a68 42528a'",WATER).replace("'060a1c 0e1732 1a2850 284070 40609c'",WATER)
src=src.replace("rmp(.34+.10*f2-.002*(X)+.10*(f1>1.2)","rmp(.50+.12*f2-.002*(X)+.10*(f1>1.2)").replace("rmp(.45+.10*f2-.01*X","rmp(.52+.12*f2-.006*X")
src=src.replace("'5e2a38 8a4852 b06a6e cc8c8a e2aca4 f2cabe'","'6a2436 9c4250 c4646a de8a84 f0ac9e fccdb8'").replace("'b8807c d8aca2 ecccc0 f8e4d8 fff4ea ffffff'","'c08078 e0aa98 f2c8b4 fbe0cc fff2e2 ffffff'")
exec(src)
CORO=True;cy0=800.;t=time.time()
L0,_=section(2,-.004,(0,.80),1350,300,520);X,Y=grid((0,.80),1350,300,520);ri,ro=radii(L0,X,Y,CY);TH=np.arange(720)/2
for c_ in(176,4):ro=ro-3.0*np.exp(-(((TH-c_+180)%360-180)/20)**2)
OUT={}
for n,c,s in(('big',(0,.808),1540),('face',(-.004,.734),1444.44),('near',(.030,.846),3000)):
    lab=section(2,-.004,c,s,300,520)[0];X,Y=grid(c,s,300,520);b,a,m,pb=paint(lab,X,Y,s,CY,ri,ro);mm=1000/s;k=lab>=4
    r=np.hypot(X,Y-CY);th=(np.degrees(np.arctan2(Y-CY,X))%360)*2;rin,rout=ri[th.astype(int)%720],ro[th.astype(int)%720]
    solid=k&(lab!=7);ins=(r<rin)&~pb;ex=E(~solid);g=ex*mm;core=E(solid)*mm>1.3;ii=E(~core,return_indices=True)[1];fill=a[ii[0],ii[1]].astype(float);sg=max(.8,.9/mm);fl=np.stack([G(fill[...,i],sg) for i in range(3)],-1)*.95;sul=(g>.5)&(g>=np.maximum.reduce([np.roll(g,d,(0,1)) for d in((0,1),(0,-1),(1,0),(-1,0))])-.12*mm);fl[sul]=fl[sul]*.70;full=np.where(solid[...,None],a,np.clip(fl+(np.random.default_rng(2).random(g.shape)[...,None]-.5)*14,0,255)).astype(np.uint8)
    wat=np.where((lab==7)[...,None],a,b);w0=hx('08306a 0e52a4 1c7cd4 46aaf0 92dcff')[np.clip(np.floor(np.clip(.50+.10*noise(*g.shape,max(.8,1.6/mm),2),0,.99)*5+bb(*g.shape)*.8),0,4).astype(int)]
    OUT[n]=dict(c=c,s=s,lab=lab.astype(np.uint8),base=b.astype(np.uint8),full=full,g=np.where(solid,0,g).astype(np.float32),ven=(lab==7),wat=w0.astype(np.uint8),ins=ins,pb=pb,r=r.astype(np.float32),ri=rin.astype(np.float32),ro=rout.astype(np.float32),X=X.astype(np.float32),Y=Y.astype(np.float32));print(n,time.time()-t,flush=True)
OUT['rin'],OUT['rout']=ri,ro;pickle.dump(OUT,open(L+'sec.pkl','wb'))
cv2.imwrite('/home/claude/px/vid/fullbox/t/s.png',cv2.resize(np.concatenate([np.concatenate([np.where((OUT[n]['ins']&(OUT[n]['g']>0))[...,None],OUT[n]['wat'],np.where(OUT[n]['ins'][...,None],OUT[n]['full'],OUT[n]['base'])),np.where(OUT[n]['ins'][...,None],OUT[n]['full'],OUT[n]['base'])],1) for n in('big','face','near')],1).astype(np.uint8)[...,::-1],None,fx=1,fy=1))
