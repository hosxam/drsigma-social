from room import *
t=time.time();o=[]
for L,P,c,f in((ROOM+MAN,LY,CC,dict(open=0.)),(ROOM+MAN,SI,CC,dict(mouth=1.)),(ROOM+MAN,AN,CW,{}),(NUR,dict(SIT_:=dict(root=(CX-.02,FL+.50,CZ),rroot=(0,-80,0),hipL=(-92,0,-4),hipR=(-92,0,4),knL=(88,0,0),knR=(88,0,0),waist=(8,0,0),neck=(10,0,0),shL=(-22,0,-8),shR=(-22,0,8),elL=(-62,0,0),elR=(-62,0,0))),CW,{})):
    d=cam(L,P,c,aon=8,**f);o.append(d);print(time.time()-t,flush=True)
a=light(o[2],'day');n=o[3];z=lambda d:((d['P']-d['view']['c'])@d['view']['R'].T)[...,2];k=n['m']&((z(n)>z(o[2]))|~o[2]['m']);a[k]=n['im'][k]
b=light(o[2],'dim')
cv2.imwrite('/tmp/nx_1.png',cv2.resize(np.concatenate([light(o[0],'day'),light(o[1],'day'),a,b],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
