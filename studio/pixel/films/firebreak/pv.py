import pickle,numpy as np,cv2,plan as pl
o=pickle.load(open('a/kids.pkl','rb'));r=pickle.load(open('a/room.pkl','rb'))
def comp(k,st=lambda s:'f'):
    a=r[k].copy();p=64*k;W,H=int(p*1.1),int(p*1.34);c=np.array((0,.12,.1))
    for s in pl.SEATS:
        q=o[p,pl.LOOKS[s],'d' if s==pl.HER else st(s)];x,y=pl.px(pl.pos(*s)+c);x0=int(round(x*k-W/2))+q['o'][0];y0=int(round(y*k-H/2))+q['o'][1];h,w=q['m'].shape
        A,B,C,D=max(0,y0),min(a.shape[0],y0+h),max(0,x0),min(a.shape[1],x0+w);u=(slice(A-y0,B-y0),slice(C-x0,D-x0));m=q['m'][u];a[A:B,C:D][m]=q['im'][u][m]
    return a
if __name__=='__main__':
    a=comp(1);b=comp(4)[1000:1520,300:900];cv2.imwrite('ref/pv.png',np.concatenate([np.repeat(np.repeat(a,2,0),2,1),np.repeat(np.repeat(b,2,0),2,1)[:1040]],1)[...,::-1])
