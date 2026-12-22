from bake_tree import *
P={0:hx('0c2a24 164a3c 22705a 349a7a 5cc09a 98e0be d8f8e6'),1:hx('4a1c08 84380e c4601c ec9038 fcc070 ffe8c0'),2:hx('060c14 0a141e 101e2a 182a38'),3:hx('3a3440 6a6474 a8a4b4 e0dee8 ffffff')}
S=Scene();th=np.linspace(0,2*np.pi,121);ys=np.linspace(0,1,50)
def se(a,rx,rz,n=3.2):c,s=np.cos(a),np.sin(a);return np.sign(s)*np.abs(s)**(2/n)*rx,np.sign(c)*np.abs(c)**(2/n)*rz
for inner in(0,1):
    G=np.zeros((50,121,3));A=np.zeros((50,121,4))
    for i,u in enumerate(ys):
        rx=np.interp(u,[0,.1,.6,.95,1],[92,98,104,92,78])-inner*7;rz=np.interp(u,[0,.1,.6,.95,1],[50,53,56,50,42])-inner*7;x,z=se(th,rx,rz);x=x*(1+.012*np.sin(th*5+u*9));y=(262+4*np.sin(th*2))*(1-u)+500*u;G[i]=np.stack([150+x,y,z],1);A[i]=np.stack([th,0*th+u,0*th,0*th],1)
    if inner:G=G[:,::-1];A=A[:,::-1]
    S.grid(G,A,2 if inner else 0)
rim=np.stack([150+se(th,88.5,46.5)[0],262+4*np.sin(th*2),se(th,88.5,46.5)[1]],1);S.tube(rim,5.5,3,k=8)
v,f=rbox(150,410,60,128,110,30,12);S.add(v,f,np.c_[v,v[:,0]*0+1],1);v,f=rbox(150,362,76,132,34,12,6);S.add(v,f,np.c_[v,v[:,0]*0+2],1)
a=np.linspace(0,np.pi,30);S.tube(np.stack([150+34*np.cos(a),262-52*np.sin(a),-46+0*a],1),6,0,k=10)
v,f=rbox(150,376,86,16,20,6,3);S.add(v,f,np.zeros((len(v),4)),3)
q=S.cast(R=rot(-12,26),c=(150,330,0),scale=.98,aon=24,aol=60);n=vn(q['P'],.5,3);v=light(q['N'],q['ao'],.5*n,.15,.20,.56);pid=np.where(q['part']<0,255,q['part']);v[pid==2]*=.7
im=color(pid,v,P);im[edges(q['P'],q['m'],9)]=(8,14,20)
z=q['P'][...,2];th_=q['A'][...,0];part=q['part'];front=(part==1)|((part==0)&(np.abs((th_+np.pi)%(2*np.pi)-np.pi)<np.pi/2)&(q['A'][...,1]>.001))|((part==3)&(np.arange(520)[:,None]>268))
front[:192]=False;pickle.dump(dict(im=im,m=q['m'],front=front),open(OUT+'bag.pkl','wb'));b=im.copy();b[front]=b[front]//2;cv2.imwrite(OUT+'bag.png',np.concatenate([im,b],1)[...,::-1])
