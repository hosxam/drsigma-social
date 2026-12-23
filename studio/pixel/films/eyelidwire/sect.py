"""the big neck artery cut open along its length, the gold wire running up its outside. k = blood splitting the wall"""
from body import *
_n1=noise2(H,W,2.2,3);_n2=noise2(H,W,9,5);_n3=noise2(H,W,(14,1.2),7);BBH=BB(H,W)
FAT=hx('100c22 1e1a3c 302c58 484678 666898 8a90b6 b4bcd4');MUSC=hx('28060e 4e0e1a 7a1c28 a43238 c8504a e27a66 f4ae92');LUM=hx('1e040c 380814 560e1c 761826 942430');CLOT=hx('22040c 46081a 700e22 98182c b82c38')
_r=np.random.default_rng(11);CE=[(_r.uniform(-.9,.9),_r.uniform(),_r.uniform(.8,1.25),int(_r.integers(8))) for i in range(58)];CF=[(_r.uniform(-.7,.7),_r.uniform(),int(_r.integers(8))) for i in range(16)]
_pts=_r.uniform((-10,-10),(W+10,H+10),(230,2));_d=np.stack([np.hypot(X_-x,Y_-y) for x,y in _pts]);_d.partition(1,0) if 0 else None
_s=np.sort(_d,0)[:2];_cell=_s[1]-_s[0];_id=np.argmin(_d,0);_v=.42+.030*(9-_s[0])+.05*_n1+.10*np.sin(_id*2.3);FATIM=ramp(np.clip(_v,0,.99),FAT,.8).astype(np.uint8);FATIM[_cell<1.5]=(14,10,30)
RBS=[[cv2.resize(q,(z,z),interpolation=0) for q in RB[0]] if isinstance(RB[0],(list,tuple)) else None for z in(12,15,18)]
def bump(y):return np.exp(-(np.clip((y-235)/92.,-3,3))**4)
def section(t,k):
    b=bump(Y_);wig=2.2*np.sin(Y_*.021+.6);xo=112+wig-30*k*b;xi=140+wig+13*k*b;ro=246+wig;ri=222+wig;im=FATIM.copy()
    sh=(X_>xo-9)&(X_<xo);im[sh]=(im[sh]*.55).astype(np.uint8)
    def wall(a,c,flip):
        u=(X_-a)/(c-a);u=1-u if flip else u;q=(u>=0)&(u<=1);v=.50+.16*np.sin(u*26+.5*_n3)+.05*_n1-.10*u;im[q]=ramp(np.clip(v,0,.99),MUSC,.8)[q].astype(np.uint8);q2=q&(u<.16);im[q2]=ramp(np.clip(.62+.06*_n1,0,.99),hx('5a2a28 8c4c44 b87466 dca48e f4d0b8'),.8)[q2].astype(np.uint8);q3=q&(u>.88);im[q3]=ramp(np.clip(.62+.10*np.sin(Y_*.55),0,.99),hx('7a2838 b05058 e08c84 fcd0c0'),.8)[q3].astype(np.uint8);im[q&(np.abs(u-.88)*np.abs(c-a)<.8)]=(60,8,20)
    lum=(X_>=xi)&(X_<=ri);d=np.minimum(X_-xi,ri-X_);im[lum]=ramp(np.clip(.25+.010*d+.05*_n2,0,.99),LUM,.9)[lum].astype(np.uint8);wall(xo,xi,False);wall(ri,ro,True)
    # the split in the wall, fed through a tear low down
    ty=322;fo=xo+8;fi=xi-8.5;fl=np.zeros((H,W),bool)
    if k>.02:
        w=np.clip((b*k-.12)*3,0,1);mid=(fo+fi)/2;hw=(fi-fo)/2*w;top=lp(ty,140,min(1,k*1.15));fl=(np.abs(X_-mid)<hw)&(Y_>top)&(Y_<ty+22);hw=hw*np.sqrt(np.clip((Y_-top)/34.,0,1));fl=(np.abs(X_-mid)<hw)&(Y_>top)&(Y_<ty+22);dd=hw-np.abs(X_-mid);im[dil(fl)&~fl]=(36,4,14);im[fl]=ramp(np.clip(.38+.03*dd+.09*_n2+.05*_n1,0,.99),CLOT,.9)[fl].astype(np.uint8)
        g=8+7*k;te=(np.abs(Y_-ty+ (X_-xi)*.55)<g*.5)&(X_>mid-2)&(X_<xi+2);im[dil(te)&~te&~fl&(X_<xi)]=(36,4,14);im[te]=ramp(np.clip(.45+.1*_n1,0,.99),CLOT,.9)[te].astype(np.uint8)
        fx=140+2.2*math.sin(ty*.021+.6)+13*k*float(bump(ty));q=np.array([(fx-6,ty-g*.5-1),(fx+10*k+2*math.sin(t*9),ty-12-8*k),(fx+4*k,ty-22),(fx-7,ty-15)],np.int32);cv2.fillPoly(im,[q],(236,160,146));cv2.polylines(im,[q],True,(70,10,24),1)
    for e in(xo,ro):im[np.abs(X_-e)<1.1]=(40,8,16)
    # cells: up towards the head
    for o,u,z,j in CE:
        y=(H+20-((u*560+t*150*(1.1-.45*o*o))%560));yi=int(cl(y,0,H-1));a,c=xi[yi,0],ri[yi,0];x=(a+c)/2+o*((c-a)/2-9);M.spr(im,RBS[int(z>1)+int(z>1.15)][int(j+t*5)%8],x,y) if RBS[0] else cv2.circle(im,(int(x),int(y)),6,(210,50,50),-1)
    if k>.25:
        for o,u,j in CF:
            y=ty-((u*170+t*26)%170)*min(1,k);yi=int(cl(y,0,H-1));m_=float((fo+fi)[yi,0]/2);h_=float((fi-fo)[yi,0]/2)
            x=m_+o*(h_-7)
            if 0<=int(x)<W and fl[yi,int(x)] and h_>9:M.spr(im,RBS[0][int(j+t*2)%8] if RBS[0] else None,x,y)
    # the wire on the outside of the wall
    wx=94+wig-44*k*b;R=6.5-1.6*k*b;d=np.abs(X_-wx)/R;sq=k*b;im[(d<1.32)]=(26,12,8);q=d<1;v=.56-.40*(X_-wx)/R*.7-.15*d*d;f=((-Y_/150.-t*.9)%1);pul=np.exp(-((f-.5)/.10)**2)*(1-np.clip(k*1.6-.2,0,1)*(Y_<250));live=~((Y_<236)&(Y_>236-330*cl(k*1.6-.35)));g=ramp(np.clip(v+.5*pul,0,.99),GW,.7);im[q&live]=g[q&live].astype(np.uint8);g=ramp(np.clip(v,0,.99),GR,.7);im[q&~live]=g[q&~live].astype(np.uint8);h=(d>1.32)&(d<3)&live&(BBH<.30*(3-d)/1.7);im[h]=np.clip(im[h]*.5+np.array([255,196,60])*.4,0,255).astype(np.uint8)
    return im
if __name__=='__main__':cv2.imwrite(HERE+'t/s.png',cv2.resize(np.concatenate([section(1.,0),section(1.2,.5),section(1.5,1.)],1),None,fx=2,fy=2,interpolation=0)[...,::-1])
