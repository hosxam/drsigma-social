"""arm of the patient + doctor's hands (ray traced)"""
import sys,os,inspect,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
import skin,hand,numpy as np,cv2
OUT='/home/claude/px/vid/glassrash/a/'
src=inspect.getsource(hand.build);hs=inspect.getsource(skin.hand_sprite).replace("return im.astype(np.uint8),M,pix,I","return im.astype(np.uint8),M,pix,I,p,v,N").replace("tilt=np.radians(-14)","tilt=np.radians(TILT)")
def mk(curl,spr,ang,off,ext,w=300,h=300,tilt=-14):
    s=src.replace("curl={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};spr={2:5,3:1,4:-3,5:-7,1:0}",f"curl={curl};spr={spr}");assert str(curl) in s
    ns=dict(hand.__dict__);exec(s,ns);g=dict(skin.__dict__);g['build']=ns['build'];g['TILT']=tilt;exec(hs,g);im,M,pix,I,p,v,N=g['hand_sprite'](w,h,ang,ext,off);J=I['jp'];return dict(im=im,m=M,p=p.astype(np.float32),v=v.astype(np.float32),N=N.astype(np.float32),tips={f:np.array(pix(J[f][3]),float) for f in J},kn={f:np.array(pix(J[f][0]),float) for f in J},wr=np.array(pix(I['wr']),float))
REL=({2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)},{2:5,3:1,4:-3,5:-7,1:0})
if __name__=='__main__':
    w=sys.argv[1];o=[]
    if w=='test':
        o=[mk(*REL,a,of,2.6,300,520,t) for a,of,t in((0,(.55,0),-6),(-12,(.55,0),-6))]
        o+=[mk({2:c,3:c,4:c,5:c,1:th},{2:1,3:0,4:-1,5:-2,1:-4},8,(-.25,0),2.5) for c,th in(((24,42,24),(6,22,18)),((38,50,30),(10,30,20)))]
    if w=='arm':
        d=mk(*REL,float(sys.argv[2]),(float(sys.argv[3]),float(sys.argv[4])),float(sys.argv[5]),300,520,float(sys.argv[6]));pickle.dump(d,open(OUT+'arm.pkl','wb'));o=[d]
    if w=='grip':
        c=(30,46,26);d=mk({2:c,3:(33,48,28),4:(35,50,28),5:(36,50,28),1:(-10,40,40)},{2:1,3:0,4:-1,5:-2,1:-35},6,(-.45,0),2.7);pickle.dump(d,open(OUT+'grip.pkl','wb'));o=[d]
    if w=='thumb':
        c=(30,46,26);o=[mk({2:c,3:(33,48,28),4:(35,50,28),5:(36,50,28),1:t},{2:1,3:0,4:-1,5:-2,1:sp},6,(-.45,0),2.7) for t,sp in(((8,26,18),-22),((25,40,30),-30),((-10,40,40),-35),((40,30,30),-10))]
    O=[]
    for d in o:x=d['im'].copy();x[~d['m']]=(40,60,90);O.append(np.pad(x,((0,520-x.shape[0]),(0,4),(0,0))));print(d['tips'],d['wr'])
    cv2.imwrite('/tmp/gr/h.png',cv2.resize(np.concatenate(O,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
