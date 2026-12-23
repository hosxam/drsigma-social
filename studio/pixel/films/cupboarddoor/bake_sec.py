"""true coronal section (three zooms) and axial section, my own colours"""
from secmesh import *
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
src=open('/home/claude/px/vid/cupboarddoor/ep_bake4_src.py').read().split("if __name__")[0].split("from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G")[1]
CSF="'06283a 0a4458 126478 2a8c9a 66bcc0'"
src=src.replace("'0c0e22 151a36 20284e 2e3a68 42528a'",CSF).replace("'060a1c 0e1732 1a2850 284070 40609c'",CSF).replace("rmp(.34+.10*f2-.002*(X)+.10*(f1>1.2)","rmp(.40+.10*f2-.001*(X)+.12*(f1>1.2)").replace("rmp(.45+.10*f2-.01*X","rmp(.36+.10*f2-.004*X")
src=src.replace("'5e2a38 8a4852 b06a6e cc8c8a e2aca4 f2cabe'","'5c2c3e 8a4a58 b4707a d2949a e8b6b4 f6d6d0'").replace("'b8807c d8aca2 ecccc0 f8e4d8 fff4ea ffffff'","'c49a88 dec0a8 eedac2 f8ecd8 fffaec ffffff'")
exec(src)
CORO=True;cy0=800.;t=time.time()
L0,_=section(2,-.004,(0,.80),1350,300,520);X,Y=grid((0,.80),1350,300,520);ri,ro=radii(L0,X,Y,CY);TH=np.arange(720)/2
for c_ in(176,4):ro=ro-3.0*np.exp(-(((TH-c_+180)%360-180)/20)**2)
OUT={}
for n,c,s in(('full',(0,.808),1500),('mid',(-.030,.856),2700),('near',(-.028,.888),5600)):
    lab=section(2,-.004,c,s,300,520)[0];X,Y=grid(c,s,300,520);b,a,m,pb=paint(lab,X,Y,s,CY,ri,ro);OUT[n]=dict(pb=pb,base=b.astype(np.uint8),brain=a.astype(np.uint8),m=m,c=c,s=s,cy=CY,rin=ri,rout=ro,lab=lab);print(n,round(time.time()-t),flush=True)
CORO=False;c=(0,-.003);cy0=c[1]*1000;cyA=-3.;L0,_=section(1,.850,c,1350,300,520);X,Y=grid(c,1350,300,520);ri,ro=radii(L0,X,Y,cyA);lab=section(1,.850,c,1500,300,520)[0];OUT['ax']=dict(lab=lab,c=c,s=1500,cy=cyA,rin=ri,rout=ro)
pickle.dump(OUT,open(L+'sec.pkl','wb'))
o=[np.where(OUT[k]['m'][...,None],OUT[k]['brain'],OUT[k]['base']) for k in('full','mid','near')]+[hx('101418 c87350 e8dec2 4a2834 d69c98 fce8de b48e3c 30486a')[lab]]
cv2.imwrite('/home/claude/px/vid/cupboarddoor/t/sec.png',np.concatenate(o,1).astype(np.uint8)[...,::-1])
