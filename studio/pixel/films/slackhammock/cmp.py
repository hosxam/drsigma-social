import pickle,cv2,numpy as np
A=lambda n:pickle.load(open('/home/claude/px/vid/slackhammock/a/'+n+'.pkl','rb'))
c,h,f,t=A('cafe'),A('her'),A('fri'),A('table')
def P(im,s):
    x,y=s['o'];q=im[y:y+s['m'].shape[0],x:x+s['m'].shape[1]];q[s['m']]=s['im'][s['m']]
o=[]
for a,b in(('back','fwd'),('mid','mid'),('stop','offer')):
    im=c['im'].copy();P(im,f[b]);P(im,h[a]);P(im,t);o.append(im)
cv2.imwrite('/home/claude/px/vid/slackhammock/t/c.png',cv2.resize(np.concatenate(o,1),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
