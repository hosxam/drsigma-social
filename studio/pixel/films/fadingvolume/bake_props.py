import sys;sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
from cot import *
import cot
fl=np.array([1,-1,1]);D={}
RED_=hx('30060a 5e0e14 921a20 c62e2a e8543a fa8658 ffbc90 fff0dc');WHT=hx('6a6478 9a94a4 c6c2cc e6e4e8 faf8f6 ffffff');WD=hx('2c140c 54280f 844618 b46c2a dc9a4c f6c67c ffe8b4');MT=hx('1a2030 343e54 5a667e 8a98ac bcc8d4 e8eef2 ffffff');RUB=hx('0a0a12 1c1c28 30303e 4a4a5a 6c6c7e');OUT_=hx('180810 180810')
def lathe(S,prof,mid,n=72,sq=None):
    a=np.linspace(0,2*np.pi,n+1);P=np.array(prof,float);G=np.zeros((len(P),n+1,3));G[...,0]=P[:,:1]*np.cos(a);G[...,1]=P[:,1:];G[...,2]=P[:,:1]*np.sin(a);S.grid(G*fl,np.concatenate([G,np.zeros(G.shape[:2]+(1,))],-1),mid)
def cup():
    S=Scene();y=np.linspace(-1,1,30);lathe(S,np.c_[.78+.14*(y+1)/2,y],1);lathe(S,[(0,-1),(.70,-1),(.78,-.95)],1);lathe(S,[(.92,1),(.95,1.04),(.90,1.08),(.84,1.03),(.82,.9),(.74,-.7),(0,-.75)],2)
    for s in(1,-1):
        a=np.linspace(-1.75,1.75,30);C=np.stack([s*(.86+.50*np.cos(a)),.02+.52*np.sin(a),0*a],1);S.tube(C*fl,.115,3,k=14)
    return S
def star(x,y,r):a=np.arctan2(x,y);d=np.hypot(x,y);k=(np.cos(5*a)*.22+.72)*r;return d<k
def shc(S,R,sc,w,h,c=(0,0,0),aon=16):
    b=S.cast(R=R,c=c,w=w,h=h,aon=aon,aol=sc,scale=sc);pt,A=b['part'],b['A'];v=light(b['N'],b['ao'],None,.45,.20,.60);pid=np.full(pt.shape,255);pid[(pt==1)|(pt==3)]=1;pid[pt==2]=2
    k=(pt==1)&star(A[...,0],A[...,1]-.02,.50)&(A[...,2]>0);pid[k]=2;k=(pt==1)&(np.abs(np.abs(A[...,1])-.80)<.05);pid[k]=2;e=edges(b['P'],b['m'],.10*sc);o=cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0;pid[e|(o&~b['m'])]=9
    return dict(im=color(pid,v,{1:RED_,2:WHT,9:OUT_}),m=pid!=255)
S=cup()
for n,sc,w,h in(('cupL',70,240,190),('cupM',32,112,92),('cupS',17,60,50)):D[n]=shc(S,rot(0,18),sc,w,h)
D['cupT']=shc(S,rot(0,14,-18),32,130,110)
# ----- rubber stamp: wooden knob, brass collar, block, rubber foot
S=Scene()
for c,s,m in(((0,0,0),(1.55,.34,.62),1),((0,-.42,0),(1.50,.10,.58),4)):v,f=sbox(c,s,n=9);S.add(v*fl,f,np.c_[v,np.zeros(len(v))],m)
lathe(S,[(0,.3),(.42,.3),(.42,.5),(.30,.55),(0,.56)],3);lathe(S,[(.24,.5),(.20,.8),(.17,1.1),(.22,1.35),(.40,1.6),(.50,1.85),(.46,2.12),(.28,2.30),(0,2.36)],2)
sc=62;b=S.cast(R=rot(-14,34),c=(0,-.8,0),w=270,h=250,aon=16,aol=sc,scale=sc);A=b['A'];g=vn(A[...,:3]*np.array([1.2,6,6])+30,1.6,4);v=light(b['N'],b['ao'],.05*sc*np.where(np.isin(b['part'],(1,2)),g,0)*.3,.4,.2,.58);pid=np.where(b['m'],b['part'],255);o=cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0;pid[edges(b['P'],b['m'],.1*sc)|(o&~b['m'])]=9;D['stamp']=dict(im=color(pid,v,{1:WD,2:hx('3a0a10 6c141a a22624 d2442e ee7a4c fcb27c ffe4c0'),3:MT,4:RUB,9:OUT_}),m=pid!=255)
# birthday cakes with 1 and 2 candles
for nc in(1,2):
    S=Scene();lathe(S,[(0,-1),(1.25,-1),(1.32,-.9),(1.32,-.1),(1.2,.02),(0,.03)],1);a=np.linspace(0,2*np.pi,73);
    for i in range(14):
        q=i/14*2*np.pi;C=np.stack([1.33*np.cos(q)+0*np.linspace(0,1,6),np.linspace(.0,-.25-.22*((i*5)%3)/2,6),1.33*np.sin(q)+0*np.linspace(0,1,6)],1);S.tube(C*fl,np.array([.17,.17,.16,.16,.17,.13]),2)
    lathe(S,[(0,.0),(1.22,.0),(1.38,-.08),(1.30,-.16)],2);lathe(S,[(0,-1.0),(1.75,-1.0),(1.8,-1.06),(1.7,-1.12),(0,-1.12)],4)
    for x in((0,),(-.42,.42))[nc-1]:C=np.stack([np.full(10,x),np.linspace(0,.95,10),np.full(10,.1)],1);S.tube(C*fl,.11,3,k=12)
    sc=30;b=S.cast(R=rot(0,22),c=(0,0,0),w=116,h=100,aon=14,aol=sc,scale=sc);v=light(b['N'],b['ao'],None,.25,.2,.6);pid=np.where(b['m'],b['part'],255);A=b['A'];pid[(pid==3)&((A[...,0]*5)%1<.35)]=2;k=(pid==1)&(np.abs(A[...,1]+.55)<.09);pid[k]=2;o=cv2.dilate(b['m'].astype(np.uint8),np.ones((3,3)))>0;pid[edges(b['P'],b['m'],.1*sc)|(o&~b['m'])]=9
    D['cake%d'%nc]=dict(im=color(pid,v,{1:hx('4a1c10 7a3a1c b06a34 dc9c58 f6ca8c ffe8c0'),2:hx('9a4a6a d07a94 f0a8b4 fcd4d4 fff2ee ffffff'),3:hx('1a4a7a 2c78b0 58a8d8 98d4f0 e0f6ff'),4:WHT,9:OUT_}),m=pid!=255)
pickle.dump(D,open(OUT+'a/props.pkl','wb'));r=[]
for d in D.values():a=np.full((260,280,3),(90,120,110),np.uint8);h,w=d['m'].shape;a[:h,:w][d['m']]=d['im'][d['m']];r.append(a)
cv2.imwrite(OUT+'p3.png',cv2.resize(np.concatenate([np.concatenate(r[:4],1),np.concatenate(r[4:]+[r[0]*0]*(8-len(r)),1)],0),None,fx=1.4,fy=1.4,interpolation=0)[...,::-1])
