"""our boy (7): red and white hooped football shirt, dark curls; puffy eyelids on demand"""
from cls import *
import khead as KH
Q['kit']=hx('2a0208 52060e 860c18 b41420 da2430 f04440 fa6e5c ffa088 ffc8b4 ffe8dc ffffff')
Q['kit']=hx('03160a 06260f 0a3c18 105624 187432 259444 3cb25c 64cc7e 98e2a6 ccf4d2 f2fff4')
Q['sun']=hx('4a3208 6e4c0e 966c18 bc8c28 d8aa40 eac25e f4d680 fae6a4 fdf0c4 fff8e0 ffffff')
Q['plumd']=hx('140a22 221236 341c50 48286a 5e3886 764ca0 9068b8 aa88cc c6acde e0d0ee f6f0fa')
Q['pinkb']=hx('1c0a26 341440 54245a 7a3872 a05286 c06f98 da90aa eab2be f6d2d2 fdeae6 ffffff')
Q['lilac']=hx('2a2448 3e3664 564e82 706a9e 8c88b8 a8a6ce c0c0de d6d8ea e8eaf4 f4f6fa ffffff')
Q['rosewood']=hx('1c0612 340c20 521632 722446 92385c ae5074 c66e8e da90aa eab4c6 f6d8e2 fdf0f4')
LK_.clear();LK_.extend([('boy',1,1,'kit','navy',True,''),('girl',0,0,'white','plumd',True,'coral'),('boy',2,1,'sky','navy',True,''),('girl',1,1,'pink','navy',False,''),('boy',0,2,'white','slate',True,''),('girl',2,1,'aqua','navy',True,'pink'),('boy',0,1,'grape','navy',True,''),('girl',0,2,'sky','plumd',False,''),('boy',1,2,'white','navy',True,''),('girl',1,0,'aqua','navy',True,'white'),('boy',2,1,'coral','navy',True,'')])
_h=K.head;PUFF=0.;JAWK=0.;FRN=0.
def _head(cry,lid,*a):
    K.JAW=JAWK;V=_h(cry,lid,*a);x,y,z=K.V0.T;ax=np.abs(x);f=(z>.75)
    if PUFF:
        up=np.exp(-((ax-.31)/.20)**2-((y-7.43)/.085)**2)*f;lo=np.exp(-((ax-.31)/.20)**2-((y-7.10)/.085)**2)*f
        V[:,2]+=PUFF*(.075*up+.120*lo);V[:,1]+=PUFF*(-.030*up+.034*lo)
    if FRN:V[:,1]-=.075*FRN*np.exp(-((ax-.27)/.10)**2-((y-6.62)/.10)**2)*(z>.9)
    return V
K.head=_head;K.KA=.54
_hp=headp
def boy(P,lid=0.,sm=0.,puff=0.,jaw=0.,frown=0.):
    global PUFF,JAWK,FRN;PUFF,JAWK,FRN=puff,jaw,frown
    o=child(0,P,lid=lid+.10*puff,sm=sm);PUFF=JAWK=FRN=0.;return o
def paintb(d,puff=0.,**f):
    """white chest band on the green school top"""
    nm=np.array(d['names']+['']);A=d['A'];im=d['im'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]
    s=(nm[d['pid']]=='h_shirt')&~d['e'];y=A[...,1];ar=np.abs(A[...,0])>.215;w=s&(((np.abs(y-.405)<.030)&~ar)|((np.abs(y-.455)<.012)&ar));v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];p=Q['white'];im[w]=p[np.clip(np.floor(np.clip(v+.12,0,.999)*11+b*.8),0,10).astype(int)][w]
    if d['ppm']*S2*.6<30:
        k=(nm[d['pid']]=='k_face')&(A[...,2]>1.0);x,yy=A[...,0],A[...,1];px=1/(d['ppm']*S2*.6);c=k&(np.hypot(x/.36,(yy-6.60)/.17)<1);p=SKS[1];im[c]=p[np.clip(np.floor(np.clip(v-.02,0,.999)*len(p)+b*.7),0,len(p)-1).astype(int)][c];m=k&(np.abs(x)<.24)&(np.abs(yy-6.60-(1.9 if f.get('sm') else -1.2 if f.get('frown') else 0)*(x*x-.02))<px*.52);im[m]=(92,30,34)
    return d
def bshot(P,cam,extra=(),puff=0.,lid=0.,sm=0.,jaw=0.,frown=0.,gaze=(0,0),red=.35,aon=14,**k):
    d=shot(boy(P,lid,sm,puff,jaw,frown)+list(extra),cam,i=0,f=dict(lid=min(lid+.0*puff,1.),red=red,gaze=gaze,jaw=jaw),aon=aon,edge=.012,**k);d=paintb(d,puff,sm=sm,frown=frown)
    return d
def lashes(q,op):
    """closed lids: a lash line where the open eye sat (q shut, op open; same pose)"""
    e0=op['ey'];oo=op['o'];im=q['im']
    for sd in np.array_split(np.arange(e0.shape[1]),1):
        for xx in np.flatnonzero(e0.any(0)):
            yy=np.flatnonzero(e0[:,xx]);X2=xx+oo[0]-q['o'][0];Y2=int(round(yy.min()*.30+yy.max()*.70))+oo[1]-q['o'][1];n=2 if e0.sum()>400 else 1
            if 0<=X2<im.shape[1]:im[Y2:Y2+n,X2]=(52,18,20);im[Y2+n,X2]=(150,82,64)
    return q
def eyem(d):d['ey']=np.array(d['names']+[''])[d['pid']]=='k_eye';return d
def grab(d,keep=()):
    ys,xs=np.nonzero(d['m']);a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=dict(im=d['im'][a:b,c:e].astype(np.uint8),m=d['m'][a:b,c:e],o=(c,a))
    for q in keep:o[q]=d[q][a:b,c:e]
    return o
def paste(im,q,dx=0,dy=0):
    x,y=q['o'][0]+dx,q['o'][1]+dy;h,w=q['m'].shape;y0,y1,x0,x1=max(0,y),min(im.shape[0],y+h),max(0,x),min(im.shape[1],x+w)
    if y1>y0 and x1>x0:m=q['m'][y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][m]=q['im'][y0-y:y1-y,x0-x:x1-x][m]
    return im
STP=dict(sc=.60,sx=.86,root=(0,0,0),waist=(4,0,0),neck=(6,0,0),shL=(4,0,-10),shR=(4,0,10),elL=(-20,0,0),elR=(-20,0,0))
def fcam(P,ppm,yaw=0,pitch=2,off=(0,0,0)):return camera(yaw,pitch,ppm,tuple(tow(P,np.array([[0,7.2,.5]]))[0]+np.array(off)))
def sheetim(L,f,bg=(120,170,210),k=1.5):
    o=[]
    for q in L:a=np.full((520,300,3),bg,np.uint8);paste(a,q);o.append(a)
    cv2.imwrite(f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
