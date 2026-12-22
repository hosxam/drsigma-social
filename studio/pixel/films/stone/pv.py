import pickle,numpy as np,cv2
L=lambda n:pickle.load(open('/home/claude/px/vid/stone/a/'+n+'.pkl','rb'))
c=lambda i,m:np.where(m[...,None],i,(60,50,70)).astype(np.uint8)
t=L('t0');cv2.imwrite('p3.png',np.concatenate([d['im'] for d in t],1)[...,::-1])
s=L('small');v=L('vial');pad=lambda a:np.pad(a,((0,300-a.shape[0]),(0,4),(0,0)))
r1=np.concatenate([pad(c(*s['big'][0])),pad(c(*s['big'][5])),pad(c(*s['mid'][2])),pad(c(*s['sml'][2])),pad(c(*s['rice'][0])),pad(c(*s['rice'][3])),pad(c(*s['riceS'])),pad(c(*v['mor'])),pad(c(*v['nsa']))],1)
cv2.imwrite('p4.png',cv2.resize(r1[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
x=L('xmap');a=[c(x[k]['im'],x[k]['m']) for k in('skin','bone','org')]
o=a[1].copy();m=x['org']['m'];o[m]=x['org']['im'][m]
for k,cc in(('UL',(0,255,0)),('pain',(255,255,0))):
    for p in x[k]:cv2.circle(o,(int(p[0]),int(p[1])),1,cc,-1)
cv2.imwrite('p5.png',cv2.resize(np.concatenate(a+[o],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
