"""painted insides: the back of his eye, the small brain artery cut across and lengthways, the torn aorta"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
ME='/home/claude/px/vid/toofastdown/';X,Y=X_,Y_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];L_=(14,4,20)
n1,n2,n3,n7,n20=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,20,5)
def pt(im,k,pal,v,d=.8):q=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d);im[k]=q[k]
def dkn(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
# ---------------------------------------------------------------- 1 back of the eye. k 0 clear disc .. 1 swollen disc
DX,DY=150,232
def fund(k):
    im=np.zeros((H,W,3),np.uint8);R=np.hypot(X-DX,Y-DY);r=np.random.default_rng(6)
    pt(im,Y>-1,'5a100a 8a220c b83c14 dc5e20 f08a3c fcb868 ffdc9c',.56+.05*n20+.035*n2-.0011*R+.06*np.exp(-(R/70)**2),.9)
    mx,my=36,246;d=np.hypot(X-mx,Y-my);dkn(im,TL<.7*np.exp(-(d/30)**2),.62)
    P=[]
    for s in(-1,1):
        T=bez([(DX,DY),(DX-10,DY+s*56),(DX-74,DY+s*112),(DX-190,DY+s*96)],34);N=bez([(DX,DY),(DX+14,DY+s*50),(DX+60,DY+s*104),(DX+170,DY+s*150)],30);br=lambda Q,i,*q:bez([Q[i]]+[Q[i]+np.array([a,s*b]) for a,b in q],18)
        P+=[(T,4.6),(N,4.0),(br(T,9,(4,36),(14,84),(-8,150)),2.8),(br(T,17,(-16,26),(-28,70),(-70,130)),2.4),(br(N,12,(-4,34),(12,80),(20,150)),2.4),(br(T,13,(-14,-6),(-34,-18),(-52,-52)),1.7),(br(N,14,(24,-6),(50,-26),(90,-30)),1.8),(br(T,21,(-10,-12),(-26,-30),(-30,-58)),1.4)]
    dz=25+13*k                                                       # the swollen head of the nerve covers the vessels where they cross its edge
    for i,(Q,rr) in enumerate(P):
        for off,c1,c2,w,vein in((7,(74,8,26),(126,22,46),1.35+.45*k,1),(0,(170,24,22),(255,150,104),1.,0)):
            t=np.linspace(0,1,len(Q));a=np.gradient(Q,axis=0);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;q=Q+np.array([off,off*.4])+(np.stack([-a[:,1],a[:,0]],1)*(np.sin(t*24+i)*2.6*k*t.clip(0,.4)*2.5)[:,None] if vein else 0)
            d,u=polyd(X,Y,q);w_=rr*w*(1-.55*u);im[d<w_]=c1;im[(d<w_*.34)&(u<.9)]=c2
    d=np.hypot((X-DX)/dz,(Y-DY)/(dz*1.10));fz=.16*k*n3+.05*n2;e=d+fz
    if k<.5:
        q=e<1;v=.62+.28*np.exp(-(d/.42)**2)+.04*n2;ves=np.zeros((H,W),bool)
        for Q,rr in P[:2]+P[8:10]:dd,u=polyd(X,Y,Q);ves|=(dd<rr*.62)&(d>.30)
        z=q&~ves;pt(im,z,'d07830 eca850 fad488 fff0c4 ffffff',v);im[(np.abs(e-1)<.05)&~ves]=(176,74,32)
    if k>0:
        # pale grey-pink swelling with fine streaks, no sharp rim, folds beside it
        a=np.arctan2(Y-DY,X-DX);st=np.sin(a*46+3*n7);v=.60+.16*np.exp(-(d/.5)**2)+.11*st*np.clip(d-.3,0,.6)-.10*(X-DX+Y-DY)/60+.04*n2;q=TL<np.clip((1.45-e)*1.9,0,1)*min(1,k*1.5);pt(im,q&(d<1.6),'b05a34 d88452 eeb07c fad4aa ffeed6 ffffff',v)
        ves=np.zeros((H,W),bool)
        for Q,rr in P[:2]+P[8:10]:
            dd,u=polyd(X,Y,Q);ves|=(dd<rr*.62)&(d<1.0)&(d>.22)&(TL<.75-.5*d)
        im[ves]=(196,72,58)
        for j,rad in enumerate((1.62,1.80)):dkn(im,(np.abs(d+.05*n7-rad)<.02)&(X<DX)&(np.abs(Y-DY)<46),.78)
        # a few flame-shaped streaks along the nerve fibres, two soft pale spots
        for j,(an,ra,L,w_) in enumerate(((-2.35,1.45,20,3.6),(-.72,1.38,17,3.2),(.62,1.50,22,4.),(2.5,1.42,16,3.),(1.62,1.75,17,3.),(-1.30,1.9,14,2.6))):
            if j>=k*6.2:continue
            u0=np.array([math.cos(an),math.sin(an)]);c=np.array([DX,DY])+u0*ra*dz;s=(X-c[0])*u0[0]+(Y-c[1])*u0[1];t=-(X-c[0])*u0[1]+(Y-c[1])*u0[0];q=(np.abs(s)<L)&(np.abs(t+.6*n2)<w_*np.sqrt(np.clip(1-(s/L)**2,0,1))+.9*np.sin(s*1.1+t*2)*(np.abs(s)>L*.4));pt(im,q,'5a0810 8c121c b4242a d4483c',.55+.1*n2-.05*t)
        if k>.6:
            for x,y,q in((66,150,11),(214,330,12)):d_=np.hypot((X-x)/1.5,Y-y)+2.2*n3;pt(im,(d_<q)&(TL<1.3-d_/q),'eab070 f8dca8 fff4d8',.7-.03*(d_))
    return im
# ---------------------------------------------------------------- 2 brain tissue behind every vessel picture
def tissue(seed=3):
    im=np.zeros((H,W,3),np.uint8);pt(im,Y>-1,'0a1426 10203a 183252 22486e 32648a 4e86a4',.42+.10*n20+.07*n7+.05*n2,.95);r=np.random.default_rng(seed)
    for i in range(170):                                             # fine threads
        x,y=r.uniform(0,W),r.uniform(0,H);a=r.uniform(0,6.28);P=[(x,y)]
        for j in range(9):a+=r.normal(0,.35);x+=11*math.cos(a);y+=11*math.sin(a);P.append((x,y))
        cv2.polylines(im,[np.array(P).round().astype(np.int32)],False,[(26,62,92),(38,92,122),(20,48,78),(74,72,128)][i%4],1)
    def cell(x,y,R,pal,nu,n,L,seed):
        q=np.random.default_rng(seed);
        for j in range(n):
            a=6.283*j/n+q.uniform(-.3,.3);P=[(x,y)];w=R*.55;xx,yy=x,y
            for s in range(8):a+=q.normal(0,.22);xx+=L/8*math.cos(a);yy+=L/8*math.sin(a);P.append((xx,yy))
            for s in range(8):cv2.line(im,tuple(int(v) for v in P[s]),tuple(int(v) for v in P[s+1]),(10,12,34),max(2,int(w*(1-s/8)))+2)
            for s in range(8):cv2.line(im,tuple(int(v) for v in P[s]),tuple(int(v) for v in P[s+1]),tuple(int(v) for v in hx(pal)[3 if s<4 else 2]),max(1,int(w*(1-s/8))))
        M.blob(im,x,y,R,R*.92,hx(pal),(10,12,34),seed);M.blob(im,x+1,y+1,R*.42,R*.42,hx(nu),(20,10,40),seed+1)
    for i,(x,y) in enumerate(((26,84),(276,120),(20,300),(284,318),(64,470),(236,476),(150,24),(100,60) if 0 else (246,30),(48,196),(270,220))):
        if i%2==0:cell(x,y,13,'2a2058 44348a 6450b4 8c78d4 baaaf0 e6dcff','3a1048 6a2470 a04a98',6,62,i)
        else:cell(x,y,9,'0c4048 14666a 249088 4cb8a4 96e0c8 defaec','0a2c40 1a5a70 3a90a0',8,46,i)
    return im
TIS=None
WALL='2a0514 520a24 861a34 b8333e dc5a4c f48a6c ffc09a'
CX,CY=150,232
RO=lambda k:88+16*k
RI=lambda k:64-30*k
def ring(k):
    """cut across. k 0 thin and open .. 1 thick and tight"""
    im=TIS.copy();a=np.arctan2(Y-CY,X-CX);wob=1.6*np.sin(a*3+.6)+1.1*np.sin(a*5+2);R=np.hypot(X-CX,(Y-CY))+wob;ri,ro=RI(k),RO(k);lx=-(np.cos(a)*.6+np.sin(a)*.78)
    sh=(np.hypot(X-CX-6,Y-CY-8)<ro+17);dkn(im,sh,.45)
    z=(R>ro-1)&(R<ro+15);pt(im,z,'2c2038 5a3a4e 8c6266 bc9478 e4c69c fff0d0',.5+.26*np.sin((R-ro)*1.0+2*np.sin(a*9))+.10*n3+.14*lx);im[np.abs(R-ro-15)<1]=L_
    # star-shaped neighbours put their feet on the wall
    ft=(R>ro+13)&(R<ro+19)&(np.sin(a*11+.5)>.1);pt(im,ft,'0c4048 14666a 249088 4cb8a4 96e0c8',.6+.3*lx);im[np.abs(R-ro)<.8]=L_
    z=(R>ri+9)&(R<=ro);T=ro-ri-9;nr=max(2,int(round(T/9)));p=(R-ri-9)/T*nr+.18*np.sin(a*7);row=np.floor(p);f=p-row;L=36.;u=((a+3.15)*(ri+9+(row+.5)*T/nr)+row*17)%L
    pt(im,z,WALL,.42+.34*np.sin(f*np.pi)+.05*n2+.20*lx-.06);im[z&(f<.10)]=(58,8,28);im[z&(u<1.8)]=(66,8,30);nu=z&(((u-L/2)/6.5)**2+((f-.5)/.22)**2<1);im[nu]=(84,26,92);im[nu&(((u-L/2+1.5)/3.6)**2+((f-.6)/.12)**2<1)]=(170,96,172)
    w=2.2*np.sin(a*(30+0*k))*(.5+k);z=(R>ri+5+w*.0)&(R<=ri+10);im[z]=(70,12,34);z=np.abs(R-ri-7.6-w*.8)<1.5;im[z]=(255,206,128);im[np.abs(R-ri-7.0-w*.8)<.6]=(255,244,206)
    n=22;q=((a+3.15)/6.2832*n)%1;bump=2.2*np.cos((q-.5)*6.283)
    z=(R>ri-bump)&(R<=ri+5.5);pt(im,z,'6a1c3c a43854 d06874 f09c98 fed0c0 fff2e6',.62+.16*np.cos((q-.5)*6.28)+.22*lx-.02*n2);im[z&(q<.05)]=(92,18,42);nu=z&(np.abs(q-.5)<.17)&(np.abs(R-ri-2.4)<1.7);im[nu]=(98,40,114)
    z=R<=ri-bump;pt(im,z,'14020a 2a0414 4a0a1e 6e1626 8e2430',.62-.30*(R/ri)**2-.18*lx+.05*n3);im[np.abs(R-ri+bump)<.9]=(40,4,18);return im
def pipe(o):
    """cut lengthways, blood going up. always the thick wall; o 0 tight .. 1 a little more open"""
    im=TIS.copy();V=X-150-3*np.sin(Y/43.)-1.3*np.sin(Y/17.+1);h=34+10*o;M_=58-6*o;dkn(im,np.abs(V-5)<h+M_+30,.5)
    for sd in(-1,1):
        d=V*sd-h;s=Y+(9 if sd>0 else 0);q=(s/21)%1;lt=.13*(-sd);a=11.5+M_
        z=(d>a)&(d<=a+14);pt(im,z,'2c2038 5a3a4e 8c6266 bc9478 e4c69c fff0d0',.5+.25*np.sin(d*1.0+2.2*np.sin(s*.05+1)+n7)+.05*n2+lt);im[np.abs(d-a-14.4)<1]=L_
        ft=(d>a+12)&(d<a+19)&(np.sin(s*.16)>.0);pt(im,ft,'0c4048 14666a 249088 4cb8a4 96e0c8',.6+lt*2+0*V)
        z=(d>10.5)&(d<=a);nr=6;p=(d-10.5)/M_*nr+.16*np.sin(s*.07);row=np.floor(p);f=p-row;u=(s+row*17)%36;pt(im,z,WALL,.36+.34*np.sin(f*np.pi)+.05*n2+lt);im[z&(f<.10)]=(58,8,28);im[z&(u<1.6)]=(66,8,30);nu=z&(((u-18)/6.5)**2+((f-.5)/.22)**2<1);im[nu]=(84,26,92);im[nu&(((u-16.5)/3.6)**2+((f-.6)/.12)**2<1)]=(170,96,172)
        e=8+1.8*np.sin(s*.5);im[(d>5.5)&(d<=11)]=(70,12,34);im[np.abs(d-e)<1.4]=(255,206,128);im[np.abs(d-e+.6)<.5]=(255,244,206)
        z=(d>-1.5*np.cos((q-.5)*6.283))&(d<=6);pt(im,z,'6a1c3c a43854 d06874 f09c98 fed0c0 fff2e6',.62+.16*np.cos((q-.5)*6.28)+lt*1.3);im[z&(q<.05)]=(92,18,42);im[z&(np.abs(q-.5)<.19)&(np.abs(d-2.6)<1.7)]=(98,40,114)
    z=np.abs(V)<h-1;pt(im,z,'16030c 30061a 540e24 7a1c2e a02e38',.55-.38*np.abs(V/h)**1.8+.05*n3-.06*V/h);return im
# ---------------------------------------------------------------- 3 the aorta torn: inner layer lifted, blood splitting the wall
def tornaorta(k):
    im=np.zeros((H,W,3),np.uint8);pt(im,Y>-1,'1a0a24 2c1236 421c48 5c2a5a',.4+.12*n20+.05*n3);V=X-150;h=58.
    for sd in(-1,1):
        fl=k*30*np.exp(-((Y-250)/95.)**2)*(sd>0);d=V*sd-h
        z=(d>-fl)&(d<=46);gap=(d>10-fl)&(d<12)&(sd>0)
        pt(im,z,WALL,.44+.20*np.sin(d*.62+1.2*np.sin(Y*.04))+.05*n2-.12*sd);el=z&(np.abs(np.sin(d*.31+.6*np.sin(Y*.05)))<.16)&(d>12);im[el]=(250,196,120)
        if sd>0:
            pt(im,gap&(fl>2),'1c0210 34061c 540c26 741430',.55+.12*n3);pt(im,(d>-fl)&(d<=10-fl)&(fl>2),'b8444a e07a68 f8a88c ffd0b4 ffeadc',.62-.03*(d+fl)+.05*n2)
        z=(d>46)&(d<58);pt(im,z,'2c2038 5a3a4e 8c6266 bc9478 e4c69c',.5+.2*np.sin(d+np.sin(Y*.06)));im[np.abs(d-58)<1]=L_;im[(np.abs(d+fl)<1.8)]=(255,226,204);im[(np.abs(d+fl-9.5)<.9)&(sd>0)&(fl>2)]=(255,206,160)
        if sd>0:o=(np.abs(Y-318)<11*k)&(d>-fl-3)&(d<12);pt(im,o,'30040e 5e0a1c 8c1626 b42a30',.55+.1*n3)
    z=(V>-h)&(V<h-k*30*np.exp(-((Y-250)/95.)**2)-1);pt(im,z,'30040e 5e0a1c 8c1626 b42a30 d04a40',.60-.30*np.abs(V/h)**2+.05*n3);return im
def go():
    global TIS
    TIS=tissue();o=dict(fund=[fund(k) for k in np.linspace(0,1,7)],ring=[ring(k) for k in np.linspace(0,1,13)],pipe=[pipe(k) for k in(0,.5,1.)],torn=[tornaorta(k) for k in np.linspace(0,1,7)],tis=TIS);pickle.dump(o,open(ME+'a/art.pkl','wb'),4);return o
if __name__=='__main__':
    if 'f' in sys.argv:
        o=pickle.load(open(ME+'a/art.pkl','rb'));o['fund']=[fund(k) for k in np.linspace(0,1,7)];o['torn']=[tornaorta(k) for k in np.linspace(0,1,7)];pickle.dump(o,open(ME+'a/art.pkl','wb'),4)
    else:o=go()
    h0=np.zeros((H,W,3),np.uint8);h0[:]=(20,20,40);heart(h0,.3,'beat')
    cv2.imwrite(ME+'t/art.png',np.concatenate([o['fund'][0],o['fund'][3],o['fund'][6],o['torn'][6],o['torn'][3]],1)[...,::-1])
