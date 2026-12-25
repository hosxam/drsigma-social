from lad import *
import grip as GP_
o=[]
m=RAW['c_arm']
for y in(0,90,-90):o.append(grab(render([(m,None,SKC,'skin','skin')],camera(y,0,1900,(-.43,.04,.01)),aon=6)))
sheetim(o,HERE+'t/curl.png',k=1.2)
C={2:(34,46,30),3:(38,48,30),4:(42,48,32),5:(46,46,32),1:(4,10,16)};S={2:3,3:1,4:-2,5:-5,1:4}
h,J=GP_.norm(*GP_.hand(C,S));v=np.asarray(h.vertices);print(v.min(0),v.max(0));print({k:np.round(q,2).tolist() for k,q in J.items()})
Rz=np.array([[0,-1,0],[1,0,0],[0,0,1.]])
o=[]
for yw in(0,60,120,180,240,300):
    q=trimesh.Trimesh(v@Rz.T,h.faces,process=False);o.append(grab(render([(q,None,SKC,'skin','skin')],camera(yw,0,95,(-.6,0,0)),aon=6)))
sheetim(o,HERE+'t/grip.png',k=.8)
