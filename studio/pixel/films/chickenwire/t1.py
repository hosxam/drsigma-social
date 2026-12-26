from scene import *
t=time.time();b=stand(.0,.0,.03,18)
RL=solve(1,b,(PX+.27,rl_(PX+.27) if PX+.27>0 else rl_(0)-.035,RZ+.03),(0,-.6,-.8),(1,-.1,-.2),(-50,0,-20,-40,0,-10,60),wn=.2,wf=.1)
P=stand(0,.02,.03,18,RL);o=[]
d=snap_(P,CHK,STW,open=.8);lightw(paints(d));o.append(d['im']);print(time.time()-t)
P=stand(.09,.10,0,8);d=snap_(P,CWD,STW,open=.8);lightw(paints(d));o.append(d['im'])
i=inside(P,CWD);a=(d['im']*.35).astype(np.uint8);a[i['b'][1]]=i['b'][0][i['b'][1]];a[i['n'][1]]=(255,210,80);o.append(a);print(time.time()-t)
cv2.imwrite(HERE+'tmp/t1.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
