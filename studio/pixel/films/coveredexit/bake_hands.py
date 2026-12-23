"""violet gloved hands, a bare hand that grabs the wrist, a fist round a scan probe"""
import sys,importlib.util as iu,os
sp=iu.spec_from_file_location('ph','/home/claude/px/vid/pph/bake_hand.py');ph=iu.module_from_spec(sp);sp.loader.exec_module(ph);mk=ph.mk
import pickle,numpy as np,cv2
os.chdir("/home/claude/px")
from art import hx,B8
os.chdir("/home/claude/px/mesh")
D='/home/claude/px/vid/coveredexit/'
GL=hx('140a3c 241460 3c2490 5840bc 7660dc 9684f0 b6aafa d6cefe f0ecff ffffff');SK=hx('2c120e 4e2418 743c26 9a5a38 bc7c50 d69c70 eabc94 f8d8b8 fff0dc')
def rec(im,m,P,ga=.92,off=0.):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.;k=m&(g>.13);h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];o=im.copy();v=np.clip((g-.12)*1.12*ga+off,0,.999);o[k]=P[np.clip((v*len(P)+b*.75).astype(int),0,len(P)-1)][k];return o.astype(np.uint8)
n5=(1,2,3,4,5);O={}
def put(n,q,P=GL,ga=.92):O[n]=dict(im=rec(q['im'],q['m'],P,ga),m=q['m'],tips=q['tips'],wr=q['wr'])
o=mk({f:ph.mix(0,f) if f>1 else (0,4,8) for f in n5},{2:6,3:1,4:-4,5:-11,1:0},90,(-.15,-.46),2.4,250,360,True,8,n5);put('open',o)
o=mk({2:(6,14,8),3:(12,22,12),4:(16,28,14),5:(20,30,14),1:(0,8,12)},{2:7,3:1,4:-5,5:-12,1:6},90,(-.15,-.46),2.4,250,360,True,8,n5);put('soft',o)
o=mk({2:(2,8,4),3:(80,95,50),4:(82,95,50),5:(84,95,50),1:(12,34,56)},{2:0,3:0,4:0,5:-2,1:-85},90,(-.15,-.47),2.4,250,360,True,8,n5);put('point',o)
q=dict(ph.B);o=mk({2:(70,92,40),3:(74,94,42),4:(78,96,44),5:(82,96,46),1:(14,30,40)},{2:0,3:0,4:0,5:0,1:-70},90,(-.15,-.35),2.4,250,360,True,8,n5);put('fist',o)
O['bare']=dict(O['fist'],im=rec(o['im'],o['m'],SK,1.))
for n,c in(('g0',(8,14,8)),('g1',(20,34,18))):
    o=mk({2:c,3:c,4:c,5:c,1:(4,14,18)},{2:2,3:0,4:-1,5:-3,1:(20 if n=='g0' else 4)},180,(.02,.0),2.3,400,240,False,8,());put(n,o,SK,1.)
pickle.dump(O,open(D+'a/hands.pkl','wb'));T=[]
for n in O:d=O[n];x=d['im'].copy();x[~d['m']]=(200,170,150);cv2.circle(x,tuple(int(a) for a in d['wr']),4,(255,0,0),-1);T.append(np.pad(x,((0,360-x.shape[0]),(0,4),(0,0))));print(n,d['wr'],{k:v.round() for k,v in d['tips'].items()})
cv2.imwrite(D+'tmp/h.png',np.concatenate(T,1)[...,::-1])
