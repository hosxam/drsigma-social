"""close-up of the listening cell: cups on its skin catch acid, its long wire goes down to the breathing muscle. drops, chamber, sample slip pieces"""
import sys;sys.path.insert(0,'/home/claude/px/vid/sleepybreath')
from r3 import *
import time;t0=time.time();q_='q' in sys.argv
TUR=hx('04182a 083048 0e4c62 18707e 2a9496 48b4aa 78d0c0 aee6d6 dcf8ee ffffff');CUP=hx('3a0e34 641c50 922e6a bc4a80 dc7096 f09cb0 fcc6cc ffe8e8 ffffff');NUC=hx('0a1238 141f58 24347e 3a52a4 5a78c4 88a4de b8ccf2 e2ecfc');AXN=hx('3a2006 6a400c 9c6618 c88e2c e8b64c f8d67e feeeb4 fffbe2 ffffff')
CUPS=[(-62,1.22),(-28,1.16),(8,1.18),(43,1.18),(76,1.24)]          # angle from straight up, reach
def cell(g=0.):
    s=S();r=np.random.default_rng(3)
    s.ell((0,0,0),(1.12,1.0,.8),1,0,0);s.ell((.05,.02,.62),(.42,.36,.24),2,5,.03)
    for i,(a,L) in enumerate(CUPS):
        q=math.radians(a);d=np.array([math.sin(q),math.cos(q),.18]);d/=np.linalg.norm(d);n=np.array([math.sin(q*.55),math.cos(q*.55),.38]);n/=np.linalg.norm(n);b=d*.8;e=d*(L+.42);s.cone(b,e,.24,.13,1,0,.18);s.at(rotm(math.degrees(math.asin(n[2])),0,-math.degrees(math.atan2(n[0],n[1]))),e+n*.12);s.ell((0,0,0),(.40,.30,.40),3,10+i,.04);s.ell((0,.24,0),(.31,.30,.31),3,10+i,.03,1);s.at()
    # feeding arms left and right, wire down to the right
    for P,R in(([(-.7,-.3,-.1),(-1.5,-.55,-.3),(-2.1,-.30,-.4),(-2.9,-.55,-.5)],[.40,.22,.16,.09]),([(-1.5,-.55,-.3),(-1.9,-1.05,-.3),(-2.6,-1.35,-.4)],[.18,.12,.07]),([(.8,-.2,-.1),(1.6,-.25,-.3),(2.2,.10,-.4),(3.,.0,-.5)],[.38,.2,.14,.08]),([(-.35,-.8,-.1),(-.75,-1.5,-.2),(-1.2,-2.0,-.3),(-1.3,-2.9,-.4)],[.32,.18,.13,.07])):s.chain([np.array(p) for p in P],R,1,0,.22)
    s.chain([(.3,-.75,0),(.72,-1.35,.1)],[.42,.25],1,0,.22);A=[(.72,-1.35,.1),(1.0,-1.9,.15),(1.12,-2.6,.15),(1.16,-3.6,.15),(1.16,-5,.15)]
    for i in range(len(A)-1):
        a,b=np.array(A[i]),np.array(A[i+1]);n=max(1,int(np.linalg.norm(b-a)/.62))
        for j in range(n):p,q=a+(b-a)*(j+.06)/n,a+(b-a)*(j+.94)/n;s.cone(p,q,.25,.25,4,30+(i*7+j)%9,.02)
    s.chain([np.array(q) for q in A],[.15]*5,1,0,.05);return s
def bake():
    o={}
    for k,g in(('cell',0),):
        w,h,cx,cy,sc=300,520,0,-.62,56;s=cell();O=s.render(w,h,cx,cy,sc,7,.5);n=noise(h,w,5,4);n2=noise(h,w,14,7);im,m=shade(O,{1:(TUR,.16,1.05),2:(NUC,.25,1.1),3:(CUP,.22,1.1),4:(AXN,.12,1.05)},ol=(8,8,30),dz=.8,edge=.10,bump=.018*n+.02*n2,tint=.03*n);o['cell']=np.dstack([im,(m*255).astype(np.uint8)]);o['mat']=O['m'].astype(np.int8)
        px=lambda p:(w/2+(p[0]-cx)*sc,h/2-(p[1]-cy)*sc);o['cups']=[]
        for a,L in CUPS:q=math.radians(a);d=np.array([math.sin(q),math.cos(q),.18]);d/=np.linalg.norm(d);nn=np.array([math.sin(q*.55),math.cos(q*.55),.38]);nn/=np.linalg.norm(nn);o['cups'].append(px(d*(L+.42)+nn*.30))
        o['ax']=[px(p) for p in((.3,-.75),(.72,-1.35),(1.0,-1.9),(1.12,-2.6),(1.16,-3.6),(1.16,-5))]
    # red cells, white and red, acid beads, crystals
    RB=hx('30060e 5c0e18 8c1a24 b62c30 d84c44 ee7a66 fbac94 ffd8c8');o['r']={}
    for sc in(9,15,24,36):
        L=[]
        for i in range(10):s=S();s.at(rotm(28+18*math.sin(i*.63),i*36,20));s.ell((0,0,0),(1,.36,1),1,0,.0);s.ell((0,.52,0),(.55,.36,.55),1,0,.12,1);s.ell((0,-.52,0),(.55,.36,.55),1,0,.12,1);n=int(sc*2.4);q=s.render(n,n,0,0,sc,4,.5);a,m=shade(q,{1:(RB,.22,1.12)},ol=(24,2,14),dz=.7,edge=.2);L.append(np.dstack([a,(m*255).astype(np.uint8)]))
        o['r'][sc]=L
    def bead(p,sc,gl=.5):s=S();s.ell((0,0,0),(1,1,1),1,0,0);n=int(sc*2.4)+1;a,m=shade(s.render(n,n,0,0,sc,3,.4),{1:(p,gl,1.1)},ol=(24,10,20),dz=.6);return np.dstack([a,(m*255).astype(np.uint8)])
    GO=hx('5a2c00 8c4c04 c07a10 e6a820 fccc44 ffe884 fffac8 ffffff');VI=hx('260a4a 441a7a 6830ac 8e52d2 b27eea d2acf8 eed8fe ffffff');WA=hx('062a52 0c4a80 1a74b0 389cd4 6cc2ec a8e2fa dcf6ff ffffff');MI=hx('6a6480 9a94ac c0bccc dcd8e2 f0eef2 fcfbfa ffffff ffffff')
    for n,p in(('acid',GO),('k',VI),('h2o',WA),('milk',MI)):o[n]={q:bead(p,q) for q in(3,5,7,10,15,22)}
    o['salt']={}
    for q in(4,6,9,14):
        L=[]
        for i in range(6):s=S();s.at(rotm(24,15*i+8,8));s.box((0,0,0),(.62,.62,.62),.06,1,0);n=int(q*2.5)+1;a,m=shade(s.render(n,n,0,0,q,3,.4),{1:(hx('5a6a94 8494bc aebcdc d2dcf0 ecf2fc ffffff ffffff'),.4,1.1)},ol=(24,28,60),dz=.6);L.append(np.dstack([a,(m*255).astype(np.uint8)]))
        o['salt'][q]=L
    pickle.dump(o,open(AD+'mic.pkl','wb'));return o
if __name__=='__main__':
    o=bake();a=o['cell'].copy();b=a[...,:3].copy();b[a[...,3]==0]=(44,20,60)
    for x,y in o['cups']:cv2.circle(b,(int(x),int(y)),3,(255,240,0),-1)
    R=np.zeros((520,300,3),np.uint8)+np.array([60,20,40],np.uint8);y=4
    for q in(9,15,24,36):
        for i,s in enumerate(o['r'][q][:3]):h=s.shape[0];k=s[...,3]>0;R[y:y+h,4+i*(h+4):4+i*(h+4)+h][k]=s[...,:3][k]
        y+=int(q*2.4)+4
    x=4
    for n in('acid','k','h2o','milk'):s=o[n][15];h=s.shape[0];k=s[...,3]>0;R[y:y+h,x:x+h][k]=s[...,:3][k];x+=h+6
    s=o['salt'][14][0];h=s.shape[0];k=s[...,3]>0;R[y:y+h,x:x+h][k]=s[...,:3][k]
    cv2.imwrite(D+'t/mic.png',np.concatenate([b,R],1)[...,::-1]);print(time.time()-t0)
