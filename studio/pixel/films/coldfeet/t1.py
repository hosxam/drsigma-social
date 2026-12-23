from tod import *
import time;t=time.time()
o=[]
V,I=pose({});print('h',V[np.unique(FBODY)].min(0),V[np.unique(FBODY)].max(0),DOR,FTF)
def sh(P,M,c,sc,R=np.eye(3),**k):
    lid=k.pop('lid',0);S,I=build(P,lid=lid,M=M,**k);q=S.cast(c=(c[0],-c[1],c[2]),R=R,aon=6,aol=.8*sc,scale=sc);d=shadeT(q,sc,lid=lid);im=tintT(d);im[d['pid']==255]=(60,90,96);o.append(im);print(time.time()-t,flush=True)
sh({},np.eye(3),(0,3,0),34)
sh({},axr([0,1,0],-50),(0,3,0),34)
REL=dict(uaL=(.5,-1,.1),laL=(.2,-1,.3),haL=((0,-1,.3),(1,0,0)),uaR=(-.5,-1,.1),laR=(-.2,-1,.3),haR=((0,-1,.3),(-1,0,0)),curlL=18,curlR=18,ulR=(-.25,-1,.25),llR=(-.1,-1,-.1),ulL=(.25,-1,.25),llL=(.1,-1,-.1),head=(25,0,0))
sh(REL,lie(),(0,-1.6,0),24,R=rot(0,22),lid=.5)
cv2.imwrite('a/t1.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
