from bake_wire import *
N=16;o=[]
for i in range(N):
    k=S(i/(N-1),0,1);e=float(np.exp(np.log(.34)*(1-k)+np.log(520/2700)*k));V=dict(w=300,h=520,ext=e,cen=tuple(np.array((0,.792,.0))*(1-k)+np.array((0,.812,.030))*k),yaw=180*S(k,.0,1.),pitch=90*S(k,0,.85))
    a=slim(sprite([('wir','.','nrv','smooth')]+EW,aon=8,aol=.02,edge=.0025,**V));b=slim(sprite([('skinm','.','skin','skin')],aon=8,aol=.06,edge=.012,**V)) if i<12 else None;c=slim(sprite([('brain','Allen','brain','brain')],aon=8,aol=.02,edge=.003,**V))
    f=lambda d:None if d is None else dict(im=d['im'],m=d['m'],view=d['view']);o.append(dict(w=f(a),s=f(b),b=f(c)));log(i)
pickle.dump(o,open(D+'a/fly.pkl','wb'))
q=[]
for i in(0,3,6,8,11,15):
    a=np.zeros((520,300,3),np.uint8)+16
    for n in 'sbw':
        d=o[i][n]
        if d:a[d['m']]=d['im'][d['m']]
    q.append(a)
cv2.imwrite(D+'t.png',np.concatenate(q,1)[...,::-1])
