import re
src=open('/home/claude/px/vid/sparring/bk_hnd.py').read().split("if __name__")[0];exec(src)
R=[];C0={2:(28,58,30),3:(34,62,34),4:(40,66,36),5:(46,70,40),1:(-20,40,40)};S1={2:10,3:2,4:-4,5:-9,1:-24}
v2=lambda p:np.stack([.98+p[:,1],-.02+p[:,0],p[:,2]],1)
o=spray(C0,S1,mir=-1,r=.19);q=cuff();O._C['cf']=[('cf',trimesh.Trimesh(v2(q.vertices),q.faces,process=False))];O._C['cf'][0][1].fix_normals();regv(vial(-.66,.205,1.04),o[0])
for y,p in((70,14),(100,10),(130,10),(150,10),(130,-14)):R.append(imk(sprite(LV(1)+[('cf','.',WH,'bone')],w=240,h=300,ext=2.35,cen=(.2,.0,0),yaw=y,pitch=p,aon=6,aol=.3,edge=.004)))
import pickle;H_=pickle.load(open('/home/claude/px/vid/loanedshield/a/her.pkl','rb'));print(H_.keys(),{k:getattr(v,'shape',v) if not isinstance(v,dict) else 0 for k,v in H_['face'].items()})
a=H_['face']['im'].copy();R.append(a[:300])
cv2.imwrite(HERE+'ref/hd.png',np.concatenate(R,1)[...,::-1])
