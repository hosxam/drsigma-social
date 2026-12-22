import sys,os,inspect,pickle
os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
import skin,hand,numpy as np,cv2
src=inspect.getsource(hand.build);ssrc=inspect.getsource(skin.hand_sprite)
def mk(curl,spr,ang,off,ext,w=300,h=300,palm=False,tilt=-14,nn=()):
    s=src.replace("curl={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};spr={2:5,3:1,4:-3,5:-7,1:0}",f"curl={curl};spr={spr}");assert str(curl) in s
    ns=dict(hand.__dict__);exec(s,ns);q=ssrc.replace('np.radians(-14)','np.radians(%f)'%tilt).replace("m,r,I=build()","m,r,I=build();m0=m")
    if palm:q=q.replace("n=-I['n'];u=","n=I['n'];u=").replace('vein*=(','vein*=0*(')
    if nn:q=q.replace('nail=np.where(reg&(k<1),f,nail)','nail=np.where(reg&(k<1)&(f not in NN),f,nail)').replace('ne=np.where(reg','ne=np.where((f not in NN)&reg').replace('lun=np.where(reg','lun=np.where((f not in NN)&reg').replace('red+=(np','red+=0*(np')
    ks=dict(skin.__dict__);ks['NN']=nn;ks['build']=ns['build'];exec(q,ks);im,M,pix,I=ks['hand_sprite'](w,h,ang,ext,off);J=I['jp']
    return dict(im=im,m=M,tips={f:np.array(pix(J[f][3]),float) for f in J},wr=np.array(pix(I['wr']),float))
A={2:(4,8,6),3:(4,8,6),4:(5,9,6),5:(6,10,8),1:(0,4,8)};B={2:(78,98,58),3:(82,100,58),4:(86,100,56),5:(90,98,54),1:(38,34,46)}
def mix(k,f):
    kk=min(1,max(0,k*1.25-.07*(f-2 if f>1 else 3)));return tuple(round(a+(b-a)*kk,2) for a,b in zip(A[f],B[f]))
if __name__=='__main__':
    w=sys.argv[1];o={}
    if w=='test':
        q=dict(B);n5=(2,3,4,5)
        L=[mk({**q,1:c},{2:0,3:0,4:0,5:0,1:sp},90,(-.15,-.35),2.4,210,300,True,8,n5) for c,sp in(((12,34,56),-78),((22,34,50),-92),((0,34,56),-85))]
        L+=[mk({2:(2,8,4),3:(20,10,6),4:(80,95,50),5:(84,95,50),1:c},{2:a_,3:b_,4:0,5:-2,1:sp},90,(-.15,-.35),2.4,210,300,True,8,n5[2:]) for a_,b_,c,sp in((-25,20,(12,34,56),-85),(-22,26,(22,34,56),-95))]
    else:
        n5=(2,3,4,5);E=lambda k:max(0,min(1,(k-.35)/.65));o['fist']=[mk({**{f:mix(k,f) for f in n5},1:(12*E(k),4+30*E(k),8+48*E(k))},{2:6*(1-k),3:1,4:-4*(1-k),5:-11*(1-k),1:-78*E(k)},90,(-.15,-.35),2.4,250,360,True,8,n5) for k in np.linspace(0,1,9)];L=o['fist'][:]
        o['rub']=mk({2:(3,10,6),3:(4,12,7),4:(5,13,8),5:(8,14,8),1:(-4,4,8)},{2:7,3:1,4:-5,5:-13,1:4},40,(-.2,.1),2.4)
        o['cross']=mk({2:(2,8,4),3:(20,10,6),4:(80,95,50),5:(84,95,50),1:(12,34,56)},{2:-25,3:20,4:0,5:-2,1:-85},90,(-.15,-.35),2.4,250,360,True,8,n5)
        pickle.dump(o,open('/home/claude/px/vid/pph/assets_local/hands.pkl','wb'));L=L[::2]+[o['rub'],o['cross']]
    O=[]
    for d in L:x=d['im'].copy();x[~d['m']]=(40,60,90);O.append(np.pad(x,((0,360-x.shape[0]),(0,4),(0,0))))
    cv2.imwrite('/tmp/pp4.png',np.concatenate(O,1)[...,::-1])
