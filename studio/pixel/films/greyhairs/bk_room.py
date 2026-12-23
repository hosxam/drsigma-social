"""the reading room: a big light box on the wall, a door with daylight behind it"""
from her_geo import *
OUT='/home/claude/px/vid/greyhairs/';Z0=-.75
PK=dict(w=hx('0a0e2a 121840 1b2558 263572 34498e 4760a8 607cc0 829cd4 a8bde6 cedcf4 f2f7ff'),d=hx('140a2c 221245 341c60 48297c 5e3a96 7650ae 9270c4 b096d8 cebcea e8def8 ffffff'),st=hx('1a2034 2a3350 3d496c 536286 6c7c9e 8898b4 a6b4ca c4cfde dfe6ee f3f6fa ffffff'),fl=hx('0c1230 141d46 1e2b5e 2b3c78 3b5092 5068ac 6c86c4 90a8d8 b8cbea dce8f8 ffffff'),te=hx('02202a 05343f 0a4c58 126672 1c818a 309c9f 52b5b2 7ccbc4 a8ded6 d2f0ea ffffff'),or_=hx('3a1204 5e2008 8a340e b84e18 dc6c26 f28c3c fcac5c ffc888 ffdfb4 fff2de ffffff'),lt=hx('b8dcf0 d0ecf8 e4f8fc f4fefe ffffff'))
P=[]
def add(m,p,s,n):P.append((m,None,PK[p],s,n))
BXC=(-.62,.62);BS=(.52,.62)          # light box centre x,y  half size
D0,D1=.62,1.42
def scene():
    add(BX(-3,3,FL-.1,FL,-1.6,5.),'fl','floor','floor');add(cat(BX(-3,D0,FL,2.4,Z0-.1,Z0),BX(D1,3,FL,2.4,Z0-.1,Z0),BX(D0,D1,1.18,2.4,Z0-.1,Z0)),'w','wall','wall');add(cat(BX(-3,D0,FL,-.16,Z0,Z0+.02),BX(D1,3,FL,-.16,Z0,Z0+.02)),'d','wall','dado');add(cat(BX(-3,D0-.06,-.18,-.13,Z0,Z0+.04),BX(D1+.06,3,-.18,-.13,Z0,Z0+.04)),'st','x','rail')
    add(cat(BX(D0-.07,D0,FL,1.25,Z0-.1,Z0+.04),BX(D1,D1+.07,FL,1.25,Z0-.1,Z0+.04),BX(D0-.07,D1+.07,1.18,1.25,Z0-.1,Z0+.04)),'st','x','dfr')
    x,y=BXC;a,b=BS;t=.055;add(cat(rbox(x-a-t,x+a+t,y+b,y+b+t+.03,Z0,Z0+.16,.02,3),rbox(x-a-t,x+a+t,y-b-t-.02,y-b,Z0,Z0+.16,.02,3),rbox(x-a-t,x-a,y-b,y+b,Z0,Z0+.16,.02,3),rbox(x+a,x+a+t,y-b,y+b,Z0,Z0+.16,.02,3)),'st','gloss','lbx');add(BX(x-a,x+a,y-b,y+b,Z0+.06,Z0+.08),'lt','flatc','panel')
    add(cat(*[rbox(x+s*.32-.05,x+s*.32+.05,y+b-.03,y+b+.02,Z0+.10,Z0+.19,.012,2) for s in(-1,1)]),'te','gloss','clip')
    # low cabinet with folders under the box
    add(cat(rbox(-1.35,.12,FL+.04,-.30,Z0,Z0+.42,.02,3)),'te','x','cab');add(cat(*[BX(-1.31+i*.475,-.88+i*.475,FL+.12,-.36,Z0+.42,Z0+.435) for i in range(3)]),'te','x','drw');add(cat(*[cyl((-1.16+i*.475,-.55,Z0+.46),(-1.03+i*.475,-.55,Z0+.46),.013) for i in range(3)]),'st','gloss','hnd')
    r=np.random.default_rng(3);z=[]
    for i in range(9):add(BX(-1.27+i*.052,-1.225+i*.052,-.30,-.30+r.uniform(.24,.32),Z0+.06,Z0+.30),('or_','te','d','st')[i%4],'x','fld%d'%i)
    add(cat(BX(D0,D1,FL,1.18,-1.7,-1.68)),'lt','flatc','day')
def go(n,ppm,c,w):
    cam=dict(R=nview(0,5),c=np.array(c),ppm=ppm);x,y=BXC;d=render(P,cam,w=w,h=520,aon=10,aol=.3,edge=.025,line=(8,6,26),pls=[((x,y,Z0+.75),.95,.25),(((D0+D1)/2,.5,Z0-.35),.9,.15),(((D0+D1)/2,.3,Z0+.9),.8,.2)])
    nm=np.array(d['names']+['']);A,B_,C=d['PL'];b=np.tile(B8,(65,w//8+1))[:520,:w,None]*.12;q=lambda v:np.floor((v[...,None]+b)*9)/9;im=d['im']*np.array([.36,.40,.66])+d['su']*(q(A)*np.array([.70,.95,1.12])+q(B_)*np.array([1.2,.95,.6])+q(C)*np.array([.75,.6,.42]));k=nm[d['pid']]=='panel';j=nm[d['pid']]=='day'
    im[k]=d['su'][k];X=d['X'];v=np.clip((X[...,1]-FL)/2.1,0,1);im[j]=(np.array([255,206,140])*(1-v[...,None])+np.array([255,244,206])*v[...,None])[j];pr=lambda q_:tuple(float(e) for e in proj(cam,np.array(q_),w,520)[:2]);x,y=BXC;a,b_=BS
    return dict(im=np.clip(im,0,255).astype(np.uint8),box=(pr((x-a,y+b_,Z0+.08)),pr((x+a,y-b_,Z0+.08))),m=k)
if __name__=='__main__':
    t=time.time();scene();o=dict(wide=go('wide',150,(.15,.20,0),560),med=go('med',300,(-.30,.42,0),420));pickle.dump(o,open(OUT+'a/room.pkl','wb'));print(time.time()-t,o['wide']['box'],o['med']['box']);cv2.imwrite(OUT+'t/room.png',np.concatenate([o['wide']['im'],o['med']['im']],1)[...,::-1])
