import pickle,numpy as np,cv2
A='/home/claude/px/vid/twoexits/a/';L=lambda n:pickle.load(open(A+n+'.pkl','rb'))
def on(d,b=(30,34,60)):a=d['im'].copy();a[~d['m']]=b;return a
w=L('w_at');b=L('body');n=L('neckt');x=on(w[1]);c=on(b['bone'])
for k in('art','vein','lung'):c[b[k]['m']]=b[k]['im'][b[k]['m']]
q=x.copy();q[b['bone']['m']]=(q*.3+b['bone']['im']*.7).astype(np.uint8)[b['bone']['m']]
cv2.imwrite('t/a.png',np.hstack([on(w[0]),x,c,q])[...,::-1]);cv2.imwrite('t/b.png',cv2.resize(np.hstack([on(n[k]) for k in('full','plain','rest','lobe')]),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1])
