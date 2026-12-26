"""painted and traced insides: vessel wall that lets go, slice through the belly (womb, big vein), placenta (real model), lagoon with villi, baby"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
from kit import *
import film3 as F3
from scipy.ndimage import gaussian_filter
HERE='/home/claude/px/vid/lowtide/';A_=HERE+'a/';X,Y=X_,Y_;nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);BB=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MUSC=hx('3a0a1c 641430 902842 b84452 d86a62 ee9478 fabc98 fee0c4');LUM=hx('24040e 420a18 641224 841c30 a22a3c');TIS=hx('1a0c2c 2a1644 3c2460 52367c 6e5098 9072b4')
def vessel(k):
    """k 0 tight .. 1 let go. a leg vessel, upright; muscle bands wrap it"""
    hw=lp(23,66,k)+3*np.sin(Y/37.+1)+2*np.sin(Y/17.);d=np.abs(X-150-5*np.sin(Y/90.));T=lp(30,15,k);im=ramp(np.clip(.36+.10*nz(20,3)+.12*(F3.cells(H,W,16,12,hx('000000 404040 808080 c0c0c0 ffffff'),(0,0,0),3)[0][...,0]/255.-.5),0,.99),TIS,.9).astype(np.uint8)
    side=np.where(X<150,1,-1);r=(d-hw)/T;w=(d>=hw)&(r<1);per=lp(17.,24.,k);ph=(Y+10*r*side*lp(1.6,.4,k)+3*np.sin(Y/50.))/per;b=np.abs((ph%1)-.5)*2;v=.80-.55*b**2.2-.30*np.abs(r-.45)**1.5+.07*np.sin(r*26+nz(9,5)*2)+.05*nz(1.4,6)-.12*(X>150)-.10*k
    a=ramp(np.clip(v,0,.99),MUSC,.8);im[w]=a[w];im[w&(b>.93)]=(46,8,28)
    e=(d>=hw-5)&(d<hw+1);q=ramp(np.clip(.66+.22*np.cos(Y/5.)+.08*nz(2,2)-.10*(X>150),0,.99),hx('7a2a3c b45a5c e09484 f8c8ac fff0dc'),.8);im[e]=q[e];o=(d>=hw+T)&(d<hw+T+5);im[o]=ramp(np.clip(.5+.2*np.sin(Y/7.+X/3.),0,.99),hx('5c3a6a 8c66a0 bc9ccc e4d0ee'),.8)[o]
    l=d<hw-5;im[l]=ramp(np.clip(.62-.55*(d/np.maximum(hw,1))**2+.10*nz(24,8)-.05*k,0,.99),LUM,.9)[l]
    for t in(hw-5,hw+T,hw+T+5):im[np.abs(d-t)<.8]=(30,6,24)
    return im,(hw-5).astype(np.float32)[:,0]
# ---- slice through the belly, seen from her feet: her right is on the left of the picture
SPN=None
def axial(lean,turn,N=700):
    """lean 0..1 womb rests on the vein. turn 0..1 she is on her left side (whole picture turns clockwise)"""
    global SPN
    if SPN is None:
        sys.path.insert(0,'/home/claude/px/vid/horsetail');import axial as AX;SPN=AX.paint(0,0);SPN=(SPN['im'],SPN['L'])
    yy,xx=np.mgrid[0:N,0:N].astype(float);c=N/2;x,y=xx-c,yy-c;n1=noise(N,N,26,3);n2=noise(N,N,5,7);n3=noise(N,N,1.4,9);b=np.tile(B8,(N//8+1,N//8+1))[:N,:N]
    R=lambda v,p:p.astype(float)[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)]
    im=np.zeros((N,N,3));M=np.zeros((N,N),bool);el=lambda cx,cy,a,bb,p=2.:((np.abs((x-cx)/a)**p+np.abs((y-cy)/bb)**p)**(1/p)-1)*min(a,bb)
    B_=el(0,12,246,282,2.25);k=B_<16;im[k]=R(.62+.10*np.sin(x/6.+y/9.)-.0010*(x+y),hx('4a5f86 7288ac 9ab0cc c0d2e4 e0eaf4 f8fbff'))[k];M|=k
    k=B_<4;im[k]=R(.5+.2*n1+.12*n2,hx('8a4c14 b87a28 dca848 f0ca74 fae4a4'))[k];k=B_<-16;im[k]=R(.44+.16*np.sin(B_*.9)+.10*n2,hx('3a0a1c 641430 902842 b84452 d86a62'))[k];k=B_<-28;im[k]=R(.34+.22*n1+.12*n2,hx('1c1238 2c1e54 443070 604a90'))[k]
    for t in(16,4,-16,-28):im[np.abs(B_-t)<.9]=(30,10,34)
    a,L=SPN;s=.80;sx,sy_=(x/s+150),(y-96)/s+150;ok=(sx>2)&(sx<297)&(sy_>74)&(sy_<518);si,sj=np.clip(sy_,0,519).astype(int),np.clip(sx,0,299).astype(int);lab=np.where(ok,L[si,sj],0);k=ok&(B_<-16)&((lab>=3)|((y>86)&(np.abs(x)<118)));im[k]=a[si,sj][k]
    k=(B_<-16)&(y>70+.0016*(np.abs(x)-118)**2+7*n1)&(np.abs(x)>=118);im[k]=R(.42+.14*np.sin(x*.4+y*.25+n1*3)+.12*n2,hx('2c0614 4a0e20 6c1a2e 8e2c3e b04452 cc666a'))[k]
    sq=lean*(1-ss_(turn,.05,.7));ux,uy=lp(0,54,turn),-132+30*sq;va,vb=lp(23,33,sq),lp(20,4.8,sq);vy=12+(20-vb)*.85
    U=el(ux,uy,166*(1+.05*sq),118*(1-.03*sq),2.1);k=U<0;im[k]=R(.42+.14*np.sin(U*.75+n1*2.5)+.10*n2+.26*np.clip(-((x-ux)*.5+(y-uy)*.7)/150,-1,1),hx('5a1020 8c2430 bc4844 e07660 f8a688 fed4b4'))[k];im[np.abs(U)<1.4]=(44,6,20)
    k=U<-22;im[k]=R(.46+.14*np.sin(x/17+y/23+n1)+.06*n1+.16*np.clip((U+20)/-60,0,1),hx('0c4858 17697a 2c8c9a 52b0b4 8cd4cc c4f0e4'))[k];im[np.abs(U+22)<1.3]=(250,206,176)
    an=np.arctan2((y-uy)*1.35,x-ux);q=((an+2.15+np.pi)%(2*np.pi)-np.pi)/.95;th=34*np.sqrt(np.clip(1-np.abs(q)**3,0,1));pl=(U<-22)&(U>-22-th)&(th>3);im[pl]=R(.44+.20*np.sin(q*17+n1)+.12*n2,hx('3a0610 6a1020 9c2430 c84440 e87c64'))[pl];e=pl&(cv2.erode(pl.astype(np.uint8),np.ones((3,3)))==0);im[e]=(40,6,22)
    # baby's trunk in the slice: skin, ribs, liver, spine; two limbs apart
    SKB=hx('6a3020 9c5438 c87c58 e8a880 f8cca8 ffe8d0');bx,by=ux+14,uy+20
    for cx,cy,r1,r2 in((bx,by,58,50),(bx+84,by-6,19,17),(bx+70,by+34,17,14),(bx-78,by+18,17,20)):
        F=el(cx,cy,r1,r2);k=F<0;im[k]=R(.62-.0060*((x-cx)+(y-cy))+.05*n2,SKB)[k];im[np.abs(F)<1.3]=(60,20,26)
        if r1<30:k=el(cx,cy,6,5.4)<0;im[k]=(250,238,214);im[np.abs(el(cx,cy,6,5.4))<.8]=(150,90,60)
    F=el(bx,by,45,38);k=F<0;im[k]=R(.42+.12*n1+.12*n2,hx('7a1828 a83440 d05c54 ec8a74'))[k];k=(np.abs(F)<3)&(np.sin(np.arctan2(y-by,x-bx)*12)>-.25);im[k]=(252,238,212);k=el(bx+4,by-34,10,8)<0;im[k]=(252,238,212);k=el(bx+4,by-34,4,3.4)<0;im[k]=(240,190,90)
    for cx,cy,ra,rb,p,wl in((-31,vy,va,vb,hx('0c1450 1c2c86 3450b8 5c7cdc 98b0f4'),hx('3a4ca4 6e88d4 aabcf0 dce6fe')),(29,14,18,17,hx('6a0818 a01c28 d03c38 f07058 ffb498'),hx('7a1424 b43c40 e07864 fcc4a8'))):
        d=el(cx,cy,ra,rb);k=d<5;im[k]=R(.6-.05*(x-cx)/ra-.12*(y-cy)/max(rb,6),wl)[k];im[np.abs(d-5)<1.1]=(20,8,34);k=d<0;im[k]=R(.62-.4*np.hypot((x-cx)/ra+.3,(y-cy)/rb+.3)*.6+.05*n2,p)[k];im[np.abs(d)<.8]=(30,10,40)
    return u8(im),M,(-31.,vy),(ux,uy)
def ss_(x,a,b):q=np.clip((x-a)/(b-a),0,1);return float(q*q*(3-2*q))
def rotax(q,ang,sc=.55,cx=150,cy=262):
    im,M,v,w=q;N=M.shape[0];A=cv2.getRotationMatrix2D((N/2,N/2),-ang,sc);A[0,2]+=cx-N/2;A[1,2]+=cy-N/2;a=cv2.warpAffine(im,A,(W,H),flags=0);m=cv2.warpAffine(M.astype(np.uint8),A,(W,H),flags=0)>0;p=lambda u:tuple(A@np.array([u[0]+N/2,u[1]+N/2,1.]));return dict(im=a,m=m,vein=p(v),womb=p(w))
# ---- lagoon
def villi():
    im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);r=np.random.default_rng(11);seg=[]
    def br(x,y,a,l,wd,g):
        if wd<2.2 or y<150:return
        P=[(x,y)]
        for s in range(6):a+=r.uniform(-.13,.13);x+=l/6*math.sin(a);y-=l/6*math.cos(a);P.append((x,y))
        seg.append((np.array(P),wd,g))
        for q in((-.55,.52) if wd>6 else (-.72,.02,.70)):br(x,y,a*.75+q*r.uniform(.75,1.2),l*r.uniform(.66,.84),wd*.68,g+1)
    for x in(28,92,158,222,280):br(x,470,r.uniform(-.10,.10),66,14,0)
    seg.sort(key=lambda s:s[1]);PV=hx('4a1c50 7a3c74 a86494 cc90ac e8bcc4 fae0dc')
    for P,wd,g in seg:cv2.polylines(im,[P.round().astype(np.int32)],False,(34,8,36),int(wd*1.5)+5)
    for P,wd,g in seg:
        q=P.round().astype(np.int32);n=int(wd*1.5)+2
        for j,c in enumerate(PV[1:6]):cv2.polylines(im,[q-[j,0]],False,tuple(int(z) for z in c),max(1,n-j*3))
        if g>1:
            e=P[-1];R_=int(wd*.9)+2
            for rr,c in((R_+2,(34,8,36)),(R_,PV[3]),(max(1,R_-3),PV[4])):cv2.circle(im,(int(e[0]),int(e[1])),rr,tuple(int(z) for z in c),-1)
    for P,wd,g in seg:
        o=max(1,wd*.28)
        for s,c in((-1,(74,96,206)),(1,(222,52,62))):cv2.polylines(im,[(P+[s*o,0]).round().astype(np.int32)],False,c,max(1,int(wd*.30)))
    yb=462+5*np.sin(X/27.)+3*np.sin(X/11.);k=Y>yb;im[k]=ramp(np.clip(.60+.12*np.sin(X/13.+Y/9)+.07*nz(2,3)-.006*(Y-yb),0,.99),hx('3a1c3a 6a3c5c 9c6480 c890a0 ecc0bc fce8d8'),.8)[k];im[np.abs(Y-yb)<1.3]=(50,14,40);return im,(im!=np.array([1,2,3])).any(-1)
JX=(48,150,252)
def roof():
    """the wall of the womb above, three of her vessels open downwards"""
    e=104+8*np.sin(X/31.)+4*np.sin(X/12.+1);k=Y<e;v=.46+.13*np.sin(Y/5.+2*np.sin(X/36.)+nz(20,3)*1.1)+.06*nz(1.3,5)-.0006*X;im=ramp(np.clip(v,0,.99),MUSC,.85).astype(np.uint8);c=F3.cells(H,W,12,9,hx('5a2030 8a4048 b87068 d89888 f0c0a8 fce4cc'),(70,16,34),5)[0];q=k&(e-Y<16);im[q]=c[q];im[np.abs(Y-e)<1.6]=(50,8,24);m=k|(np.abs(Y-e)<1.6)
    for i,x0 in enumerate(JX):
        cx=x0+7*np.sin(Y/14.+i*2);d=np.abs(X-cx);fl=5*np.clip((Y-88)/16,0,1);r=13+fl
        for w_,p in((r+6,None),(r+4,1),(r,2)):
            z=(d<w_)&(Y<e+3);im[z]=(40,6,20) if p is None else (ramp(np.clip(.62-.022*(X-cx)+.10*np.sin(Y/2.6),0,.99),hx('6a1424 a83440 dc6858 f8a488 fed8bc'),.8) if p==1 else ramp(np.clip(.52-.02*(X-cx),0,.99),hx('4a0814 7a101e a81e2a cc3c3c'),.8))[z];m|=z
    return im,m
if __name__=='__main__':
    import time;t0=time.time();o={};q='q' in sys.argv
    K=np.linspace(0,1,3 if q else 11);o['ves']=[vessel(k) for k in K];print(time.time()-t0,flush=True)
    L=[(0,0),(1,0),(1,1)] if q else [(k,0) for k in np.linspace(0,1,8)]+[(1,k) for k in np.linspace(0,1,11)[1:]]
    o['ax']=[rotax(axial(a,b),62*b,.55-.05*b) for a,b in L];o['axn']=(8,10);print(time.time()-t0,flush=True)
    o['vil']=villi();o['roof']=roof()
    sys.path.insert(0,'/home/claude/px/mesh');import organ as OG;import os
    P=lambda s:hx(s);LL=[('placenta','basal',P('2a0412 4a0a1e 741830 a02c40 c44c50 e07866 f4a688 fcd0b0 ffecd8 ffffff'),'lobe'),('placenta','chorionic',P('3a1838 5a2c50 80466a a66684 c88a9c e4b0b2 f6d4c8 feece0 ffffff ffffff'),'wet'),('placenta','placenta_vessels',P('0a1c4a 143070 244c9c 3e70c4 6494e0 94b8f0 c2d8fa e8f2ff ffffff ffffff'),'wet'),('placenta','umbilical_cord',P('4a2438 7a4a62 a87488 cca0a4 e6c6bc f6e2d2 fffaf0'),'wet'),('placenta','umbilical_vein|umbilical_art',P('0a1c4a 143070 244c9c 3e70c4 6494e0 94b8f0'),'wet')]
    d=OG.sprite(LL,300,300,ext=.25,cen=(-.02,.20,.16),yaw=0,pitch=-6,aon=6 if q else 20);d2=OG.sprite(LL,300,300,ext=.25,cen=(-.02,.20,.16),yaw=180,pitch=0,aon=6 if q else 20);o['pla']=(d['im'],d['m']);o['plb']=(d2['im'],d2['m']);print(time.time()-t0,flush=True)
    os.chdir('/home/claude/px');from fet import fetus
    o['fet']=[fetus(k,b,92,150,250,rz=14) for k,b in(((0,0),) if q else ((0,0),(0,1),(.5,1),(1,.5)))];print(time.time()-t0,flush=True)
    pickle.dump(o,open(A_+('orgq' if q else 'org')+'.pkl','wb'));bg=np.zeros((H,W,3),np.uint8)+np.array([20,70,90],np.uint8);T=[o['ves'][0][0],o['ves'][-1][0]]
    for i in([0,1,2] if q else [0,7,17]):a=bg.copy();z=o['ax'][i];a[z['m']]=z['im'][z['m']];T.append(a)
    a=bg.copy();a[:]=(120,20,34);[a.__setitem__(m,i[m]) for i,m in(o['vil'],o['roof'])];T.append(a);a=bg.copy();put(a,*o['pla'],150,140,.9);put(a,*o['plb'],150,390,.9);T.append(a);a=bg.copy();z=o['fet'][0];a[z['m']]=z['im'][z['m']];T.append(a)
    cv2.imwrite(HERE+'t/org.png',np.concatenate(T,1)[...,::-1])
