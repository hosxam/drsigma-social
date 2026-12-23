"""the lining of the cervix (outer, flat-celled part): layered wall, healthy version and changed version on their own cell maps"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float)
TOP=128;BASE=396
AD='/home/claude/px/vid/quietcell/a/'
top=TOP+3*np.sin(X/29)+2*np.sin(X/11+1);pap=8*np.sin(X/46+.6)+3*np.sin(X/19);base=BASE+pap
u=np.clip((base-Y)/(base-top),0,1)          # 0 at the floor, 1 at the free surface
inside=(Y>top)&(Y<base)
def tiss(rows,seed,pal,line,nuc,nr,jit=.25,irr=0.):
    """rows: list of (thickness, width) from the floor up. returns im,id,centres"""
    r=np.random.default_rng(seed);tot=sum(a for a,b in rows);P=[];y=0
    for h,w in rows:
        n=int(W/w)+3;off=r.uniform(0,w)
        for i in range(n):P.append(((i-1)*w+off+r.uniform(-jit,jit)*w,(y+h/2+r.uniform(-jit,jit)*h*.55)/tot,w,h))
        y+=h
    P=np.array(P);sc=(BASE-TOP);yy=u*sc;d1=np.full((H,W),1e9);d2=d1.copy();I=np.zeros((H,W),int);hh=P[:,3]*sc/tot
    for i,(px,pu,w,h) in enumerate(P):
        d=np.sqrt(((X-px)/w)**2+((yy-pu*sc)/hh[i])**2);k=d<d1;d2=np.where(k,d1,np.minimum(d2,d));I[k]=i;d1=np.where(k,d,d1)
    px,pw,ph=P[I,0],P[I,2],hh[I];dx=(X-px)/pw;dy=-(yy-P[I,1]*sc)/ph;gap=(d2-d1)*np.minimum(pw,ph)
    ton=r.uniform(-.09,.09,len(P))[I];return P,I,dx,dy,gap,ton,pw,ph
def paint(q,seed,healthy):
    P,I,dx,dy,gap,ton,pw,ph=q;r=np.random.default_rng(seed+9);n1=noise(H,W,1.1,seed,1.6);n2=noise(H,W,2.2,seed+1)
    v=.56+ton-.40*(dy*1.0+dx*.5)+.035*n1-.26*np.clip(1-gap/3.4,0,1)
    if healthy:
        pals=[hx('4a1030 7a1e46 a83a5c cc5e6c e88a82 f8b69c ffdcc0'),hx('5c1634 962e4e c4535f e27f76 f6a98c ffd0ac fff0d8'),hx('7a2a40 b24c56 da7a6c f2a382 fec89e ffe6c4 fffaec')]
        b=u*3+.30*n2*.3+BM*.35-.2;lev=np.clip(np.floor(b),0,2).astype(int);im=np.zeros((H,W,3),np.uint8)
        for i,p in enumerate(pals):im[lev==i]=ramp(np.clip(v+.05*u,0,.99),p,.7)[lev==i]
        line=np.array((74,12,42));c1,c2,c3=(66,22,92),(104,44,132),(166,104,190);fr=np.interp(P[I,1],[0,.12,.35,.7,1],[.33,.30,.23,.16,.12]);ry=np.where(P[I,1]>.7,.16,np.where(P[I,1]<.09,.36,.30));rx=fr*np.where(P[I,1]>.7,1.1,1)
    else:
        im=ramp(np.clip(v-.04,0,.99),hx('1c0e40 382070 5630a0 7a4cc4 a076dc c8a4f0 ecd4ff'),.7);line=np.array((12,4,28));c1,c2,c3=(10,4,22),(30,10,44),(92,42,120);fr=np.full((H,W),.345);ry=np.full((H,W),.345);rx=fr
        a=r.uniform(-.5,.5,len(P))[I];rx=rx*(1+.25*a);ry=ry*(1-.25*a);dx=dx+.05*r.uniform(-1,1,len(P))[I];dy=dy+.05*r.uniform(-1,1,len(P))[I]
    im[gap<(.9 if healthy else 1.0)]=line;hl=(gap>1.4)&(gap<2.7)&(dy<-.12)&(dx<.25)&(r.random((H,W))<.7);im[hl]=np.clip(im[hl].astype(int)+(46,40,34),0,255)
    k=(dx/rx)**2+(dy/ry)**2+(0 if healthy else .09*n2);nk=(k<1.);im[nk]=c1;m=k<.72;im[m]=c2;im[m&(dy<-.02)&(dx<.02)&(k<.42)]=c3
    if not healthy:
        s=(n1>1.3)&m;im[s]=(96,46,130);im[(n1<-1.5)&m]=(8,2,18)
    return im,nk
def under(im):
    """floor (basement membrane) and the loose tissue below it, with small vessels"""
    d=Y-base;v=.44+.10*noise(H,W,5,21,3)+.10*np.sin((d+6*noise(H,W,9,4,2))/5.)-.10*np.clip(d/110,0,1);s=ramp(np.clip(v,0,.99),hx('1c0a2c 30143e 4a2050 683060 884872 aa6684 ce8e9c'),.9);k=d>=0;im[k]=s[k]
    r=np.random.default_rng(4)
    for i in range(26):
        x0=r.uniform(-40,W);y0=BASE+22+r.uniform(0,100);p=bez([(x0,y0),(x0+30,y0+r.uniform(-14,14)),(x0+70,y0+r.uniform(-14,14)),(x0+100,y0)],14);dd,_=polyd(X,Y,p);q=(dd<.8)&(d>12);im[q]=(206,146,166) if i%2 else (150,96,130)
    for cx,cy,rx,ry in((62,452,26,13),(216,466,34,15),(140,498,20,10)):
        e=((X-cx)/rx)**2+((Y-cy)/ry)**2;im[e<1.35]=(60,10,28);im[e<1.22]=(232,120,116);im[e<1.0]=(120,24,44);im[e<.86]=ramp(np.clip(.5-.2*(Y-cy)/ry,0,.99),hx('3a0612 5c0c1c 7e1626'),.8)[e<.86]
    for o,c in((-3,(40,8,34)),(-2,(255,226,150)),(-1,(250,200,110)),(0,(232,166,80)),(1,(176,104,52)),(2,(110,54,44)),(3,(34,8,30))):im[(np.abs(d-o)<.52)]=c
    k=(np.abs(d)<2)&(((X+40*np.sin(X/40)).astype(int)%7)==0);im[k]=(140,80,48)
if __name__=='__main__':
    H_=tiss([(20,13),(19,16),(20,20),(21,24),(20,28),(18,32),(14,36),(11,40),(9,42),(8,44)],3,None,None,None,None)
    A_=tiss([(16,17.5)]*15,8,None,None,None,None,.34)
    hi,_=paint(H_,3,True);ai,_=paint(A_,8,False)
    lum=ramp(np.clip(.34+.34*np.exp(-((top-Y)/60)**2)*0+.10*noise(H,W,18,6)+.10*np.sin(Y/60)+.16*(Y/TOP),0,.99),hx('041620 08262e 0e3a40 165054 236a6a 3a8a84'),.9)
    for im in(hi,ai):
        k=Y<=top;im[k]=lum[k];e=np.abs(Y-top)<1.2;im[e]=(255,226,196) if im is hi else (196,150,226);im[np.abs(Y-top+1.6)<.8]=(24,6,24);under(im)
    pts=lambda q:np.stack([q[0][:,0],BASE-q[0][:,1]*(BASE-TOP)],1)
    pickle.dump(dict(h=hi,a=ai,hid=H_[1],aid=A_[1],hg=H_[4],ag=A_[4],hp=pts(H_),ap=pts(A_),inside=inside,top=top[0],base=base[0],u=u.astype(np.float32),ph=H_[0],pa=A_[0]),open(AD+'wall.pkl','wb'))
    cv2.imwrite('/home/claude/px/vid/quietcell/t/w.png',cv2.resize(np.concatenate([hi,ai],1),None,fx=2.4,fy=2.4,interpolation=0)[...,::-1])
