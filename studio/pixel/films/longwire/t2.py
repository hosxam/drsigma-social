from anat import *
o=[]
for p in (90,72):
    R=nview(0,p);c=(-.0015,.655,.036);A=dict(R=R,c=c,ext=.085,w=330,h=520)
    d=scene([(cat(G('hra/larynx.glb','thyroid|cricoid')),PL['lar'],.25),(cat(G('hra/larynx.glb','arytenoid|cornic')),PL['tum'],.25),(cat(TRC),PL['trc'],.2)],R,np.array(c),.085,330,520,aol=.02,aon=10,edge=.006)
    a=d['im'];a[~d['m']]=(60,30,70)
    for q,cc in(((.003,.652,.043),(255,0,0)),((-.004,.652,.043),(255,0,0)),((-.0018,.654,.055),(0,255,0))):
        x,y=proj(**A)(q)[0];print(p,x,y);cv2.circle(a,(int(x),int(y)),3,cc,-1)
    o.append(a)
cv2.imwrite(TT+'lx.png',np.concatenate(o,1)[...,::-1])
