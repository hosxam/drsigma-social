from bk_hand import *
I=[]
for zz,up in((lat*.95-n*.18,u*.9+n*.1),(lat*.98-n*.02,u*.9+n*.35)):
    RT=Rv(nrm(up),nrm(zz));kw=dict(c=wr+u*.35,w=300,h=420,ppm=125.,aon=5)
    for T1 in((-18,-8,0,22.,8.),(-22,-14,-6,38.,6.),(-14,-10,-4,50.,14.)):
        p=dict(TAP1,curl={**TAP1['curl'],1:T1[:3]},op=T1[3:])
        if T1[0]==-18:I.append(comp(bake(TAP0,RT,**kw)))
        I.append(comp(bake(p,RT,**kw)))
cv2.imwrite(OUT+'t/b3.png',np.concatenate([np.concatenate(I[:4],1),np.concatenate(I[4:],1)],0)[...,::-1])
