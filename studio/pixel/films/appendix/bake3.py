import sys,os,inspect,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
import skin,hand,numpy as np,cv2
src=inspect.getsource(hand.build)
def mk(curl,spr,ang,off,ext,w=300,h=300):
    s=src.replace("curl={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};spr={2:5,3:1,4:-3,5:-7,1:0}",f"curl={curl};spr={spr}");assert str(curl) in s
    ns=dict(hand.__dict__);exec(s,ns);skin.build=ns['build'];im,M,pix,I=skin.hand_sprite(w,h,ang,ext,off);tip=pix(I['jp'][2][3]);return dict(im=im,m=M,tip=np.array(tip,float))
a=mk({2:(4,10,6),3:(5,11,6),4:(7,13,7),5:(9,14,8),1:(-2,6,10)},{2:1,3:0,4:-1,5:-3,1:0},12,(-.35,.0),2.7)
b=mk({2:(2,6,4),3:(62,82,45),4:(68,84,45),5:(70,80,45),1:(16,38,34)},{2:0,3:0,4:0,5:0,1:-6},12,(-.35,.0),2.7)
pickle.dump(dict(flat=a,point=b),open('/home/claude/px/vid/appendix/hands.pkl','wb'));o=[]
for d in(a,b):x=d['im'].copy();x[~d['m']]=(40,60,70);cv2.circle(x,tuple(int(v) for v in d['tip']),3,(0,255,0),1);o.append(x)
cv2.imwrite('/tmp/ap/h.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
