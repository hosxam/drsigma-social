import pickle,numpy as np,cv2
A='/home/claude/px/vid/bothnames/a/';ld=lambda n:pickle.load(open(A+n+'.pkl','rb'))
def on(b,*ds):
    b=b.copy()
    for d,dx in ds:
        x,y=d['o'];x+=dx;h,w=d['m'].shape
        x0,x1=max(0,x),min(b.shape[1],x+w);s=(slice(y,y+h),slice(x0,x1));k=d['m'][:,x0-x:x1-x];b[s][k]=d['im'][:,x0-x:x1-x][k]
    return b
R,M,Wo,Ro,Au,N=[ld(n) for n in('rooms','man','wom','row','aunt','nurse')]
o=[on(R['M'],(M['manM'][0],0)),on(R['M'],(M['manT'][1],0)),on(R['M'],(M['manU'][2],0)),on(R['W'],(Wo['W'][0],0),(M['manW'][0],98)),on(R['M'],(Wo['U'][2],0)),on(R['M'],(N[0],0)),on(R['M'],(N[3],0)),on(R['M'],(Wo['M'][0],0),(Au[0][1],-100),(Au[2][1],100))]
b=R['W']*0+np.array([20,50,120],np.uint8)
row=np.zeros((250,660,3),np.uint8)
for i,f in enumerate(Ro):row=on(row,(f[0],i*110))
cv2.imwrite('/home/claude/px/vid/bothnames/t/p2.png',cv2.resize(np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)],0)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
r2=np.concatenate([row,np.zeros((250,20,3),np.uint8)],1);a=np.concatenate([on(R['M']*0,(Au[i][j],0))[:400] for i in range(3) for j in(1,)],1);print(N[3]['tabs'],N[0]['tabs'])
cv2.imwrite('/home/claude/px/vid/bothnames/t/p3.png',cv2.resize(r2[...,::-1],None,fx=2,fy=2,interpolation=0))
