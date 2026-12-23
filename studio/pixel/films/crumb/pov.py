"""breakfast seen through his right eye: his nose is at the left edge. and the black curtain"""
from geo import *
X,Y=X_,Y_
def tile(m,v,pal,im,d=.8):im[m]=ramp(np.clip(v,0,.99),hx(pal),d)[m]
def poly(p):
    k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.array(p,np.int32)],1);return k>0
def ell(cx,cy,rx,ry):return ((X-cx)/rx)**2+((Y-cy)/ry)**2<1
def _bg():
    im=np.zeros((H,W,3),np.uint8);n=noise(H,W,2,3);nb=noise(H,W,18,4)
    # wall
    tile(Y>=0,.58+.05*nb+.03*n-.0006*np.abs(X-150),'4a2a1c 7a4a28 a87038 cc9448 e4b466 f6d494',im)
    # window: morning sea, towers, palm
    w=(X>44)&(X<262)&(Y>14)&(Y<206);v=.98-Y/260+.05*noise(H,W,(3,16),6);tile(w,v,'f8c080 fcd49a fde4b8 d8ecd8 a8dcdc 74c0d4 4ca0c4',im,.9)
    d=np.hypot(X-92,Y-128);tile(w&(d<17),1.1-d/30,'ffd080 ffe8a8 fffbe0',im);k=w&(d>17)&(d<40)&(BM<.5*(1-(d-17)/23));im[k]=(255,236,180)
    r=np.random.default_rng(2);x=44
    while x<262:
        ww=int(r.integers(10,22));h=int(r.integers(14,46)*(1.5 if 150<x<230 else .8));k=w&(X>=x)&(X<x+ww)&(Y>164-h)&(Y<166);tile(k,.55-.03*(X-x)/ww*8+.05*n,'3e6a86 5a88a0 7aa8b8 9cc4cc',im);k2=k&(((X-x).astype(int)%4)==2)&((Y.astype(int)%5)<2);im[k2]=(250,226,170);x+=ww+int(r.integers(0,5))
    k=w&(X>196)&(X<203)&(Y>92)&(Y<164);im[k]=(92,136,156);k=w&(X>=199)&(X<=200)&(Y>74)&(Y<93);im[k]=(92,136,156)
    k=w&(Y>=164);tile(k,.5+.18*np.sin(Y*1.4+2*noise(H,W,(1,9),8))+.0*X-.006*(Y-164),'1e6a88 2c8aa4 4cb0bc 8cd8d4 e0f8ec',im)
    # palm
    tr=bez([(238,206),(234,160),(240,112)],16)
    dd,u=polyd(X,Y,tr);k=w&(dd<4-1.5*u);tile(k,.5+.2*np.sin(Y*1.1)-.05*(X-238),'2c1810 543020 7e5030 a87444',im)
    im0=im
    return im,w
def _fg(im):
    n=noise(H,W,2,3);nb=noise(H,W,18,4)
    # frame, sill
    fr=(X>36)&(X<270)&(Y>6)&(Y<214);inn=(X>44)&(X<262)&(Y>14)&(Y<206);f=fr&~inn;tile(f,.66+.05*n-.1*(X>262)-.12*(Y>206),'5a4a3c 8c785e bca484 e2d0ae fbf2dc',im);m=(np.abs(X-152)<4)&inn;tile(m,.62-.06*(X-152),'5a4a3c 8c785e bca484 e2d0ae fbf2dc',im);m=(np.abs(Y-104)<3)&inn;tile(m,.62-.08*(Y-104),'5a4a3c 8c785e bca484 e2d0ae fbf2dc',im)
    for e in(np.abs(X-36)<.8,np.abs(X-270)<.8):im[e&(Y>6)&(Y<214)]=(50,28,24)
    for a in(44,262):im[(np.abs(X-a)<.8)&(Y>14)&(Y<206)]=(60,38,30)
    s=(Y>=206)&(Y<220)&(X>26)&(X<280);tile(s,.72-.04*(Y-206),'5a4a3c 8c785e bca484 e2d0ae fbf2dc',im);im[(np.abs(Y-220)<.9)&(X>26)&(X<280)]=(50,28,24)
    # plant on the sill
    pot=poly([(58,176),(92,176),(87,208),(63,208)]);tile(pot,.72-.016*(X-58)+.03*n,'5a1e14 92381e c85c30 ec8c50 fcc08a',im);im[edge(pot)]=(44,12,12);k=pot&(Y<183);im[k]=np.minimum(255,im[k]+22)
    r=np.random.default_rng(5)
    for i in range(17):
        a=r.uniform(-2.7,-.45);L=r.uniform(26,58);x1,y1=75+math.cos(a)*L*.8,178+math.sin(a)*L;P=bez([(75,178),(75+math.cos(a)*L*.3,178+math.sin(a)*L*.8),(x1,y1)],10);dd,u=polyd(X,Y,P);wd=4.6*np.sin(np.clip(u*.93+.07,0,1)*np.pi)**.7;k=dd<wd;tile(k,.42+.2*(i%3)/2+.10*np.sin(u*40)-.05*dd,'08261a 124630 1e6c3e 3c944c 78c064 c0e694',im);im[(dd<wd+1)&~k]=(6,24,20);im[(dd<.6)&(u<.95)]=(150,214,120)
    # table: woven cloth in perspective
    ty=250;tb=Y>=ty;p=1/np.maximum(.08,(Y-ty+46)/46.);uu=(X-150)*p;vv=np.log(np.maximum(1,(Y-ty+46)/46.))*150
    a=np.floor(uu/13);b=np.floor(vv/13);c1=(np.floor(uu/52)%2==0);v=.50+.05*n+.07*((a+b)%2)+.03*nb;tile(tb,v,'10344a 1c5470 2c7894 4a9cb0 82c4c8 c4e6dc',im)
    st=tb&(np.abs((uu%78)-39)<6);tile(st,v+.06,'6a2418 a23c22 d8643a f29a62 fccf9e',im);st=tb&(np.abs((vv%78)-39)<5);tile(st,v+.02,'8a5a18 c08a2a e8bc54 fae294',im)
    im[tb&(np.abs(Y-ty)<1.2)]=(8,26,40);k=tb&(Y<ty+5)&(Y>ty+1);im[k]=np.minimum(255,im[k].astype(int)+34).astype(np.uint8)
    def shadow(cx,cy,rx,ry):k=ell(cx,cy,rx,ry)&tb;im[k]=(im[k]*.50).astype(np.uint8)
    # plate with bread and dates
    shadow(84,372,72,29)
    for rx,ry,pal,dv in((70,30,'6a7480 9aa6b0 c6d0d4 eef2ee ffffff',0),(56,22,'8a949c b4c0c4 dce2e0 fafaf4 ffffff',.02)):
        k=ell(78,362,rx,ry);tile(k,.74-.004*(X-78)-.008*(Y-362)+dv,pal,im);im[edge(k)]=(40,44,60)
    for cx,cy,rx,ry,sd in((66,350,42,15,2),(84,344,38,14,7)):
        k=((X-cx)/rx)**2+((Y-cy)/ry)**2<1+.06*np.sin(np.arctan2(Y-cy,X-cx)*7+sd);hh=noise(H,W,3,20+sd);tile(k,.60+.13*hh-.012*(Y-cy)-.003*(X-cx),'5a2c10 8e5018 c2822e e4b45e f8dc9c fff2cc',im);im[edge(k)]=(56,24,12);k2=k&(hh>1.35);im[k2]=(120,60,24)
    for i,(cx,cy) in enumerate(((104,372),(118,366),(113,378),(128,374),(96,379))):
        k=((X-cx)*.95+(Y-cy)*.3)**2/64+(-(X-cx)*.3+(Y-cy)*.95)**2/20<1;tile(k,.42-.05*(Y-cy)-.02*(X-cx)+.08*np.sin(X*1.7+i),'1c0808 3c1410 662418 963c22 d07844 f8c890',im);im[edge(k)]=(18,4,8)
    # juice
    shadow(262,356,30,10);g=poly([(238,268),(280,268),(275,352),(243,352)])|ell(259,352,16,5)|ell(259,268,21,6);lq=g&(Y>290);tile(g,.62-.010*(X-240)+.02*n,'6a8c98 9cc0c4 cce6e2 f6fffa',im);tile(lq,.78-.018*(X-240)+.03*n,'9a4408 cc6a10 f0941c fcbe3c ffe486',im);tile(ell(259,290,19,5.4),.8+0*X,'f0941c fcbe3c ffe486 fff4c0',im);im[edge(g)]=(24,40,54);im[(np.abs(X-246)<1.2)&(Y>276)&(Y<340)]=(255,255,244);im[(np.abs(np.hypot((X-259)/21,(Y-268)/6)-1)<.09)]=(236,252,250)
    return im
edge=lambda m:dil(m)&~m
BG0,WIN=_bg();BG=_fg(BG0.copy())
def _palm(im,t):
    s=3*math.sin(t*1.3)
    for i,a in enumerate((-3.0,-2.5,-2.0,-1.5,-1.05,-.55,-.1,.25)):
        L=44;P=bez([(240,112),(240+math.cos(a)*L*.6,112+math.sin(a)*L*.7-8),(240+math.cos(a)*L+s*.5,112+math.sin(a)*L*.35+18+s*math.cos(a))],9).round().astype(np.int32)
        q=np.zeros((H,W),np.uint8);cv2.polylines(q,[P],False,1,5);k=(q>0)&WIN&((X+Y*2).astype(int)%4<3)&~((np.abs(X-152)<5)|(np.abs(Y-104)<4));im[k]=((34,92,64),(20,66,56))[i%2];cv2.polylines(q,[P],False,2,1);k=(q==2)&WIN&~(np.abs(Y-104)<4);im[k]=(120,176,96)
def _cup():
    im=np.zeros((H,W,3),np.uint8);k=ell(186,404,66,23);tile(k,.76-.005*(X-186)-.012*(Y-404),'5c2a18 98502a d08a4c f2c68a fff0cc',im);m=k.copy();k2=ell(186,401,46,14);tile(k2,.56-.005*(X-186)-.02*(Y-401),'5c2a18 98502a d08a4c f2c68a fff0cc',im);im[edge(k2)&k]=(90,40,24)
    h=np.abs(np.hypot((X-238)/25,(Y-350)/27)-.80)<.20;h&=X>228;tile(h,.62-.02*(Y-350)+.02*(X-238),'06303a 0c5458 168078 38b09a 8ce0c4 e4fff0',im);m|=h
    yb=np.clip((Y-318)/80,0,1);hw=52-17*yb**2.1;b=(np.abs(X-186)<hw)&(Y>=318)&(Y<398);b|=ell(186,398,35,9);u=(X-186)/hw;v=.60-.30*u-.20*np.clip(u-.4,0,1)+.02*noise(H,W,2,9)-.05*yb;tile(b,v,'06303a 0c5458 168078 38b09a 8ce0c4 e4fff0',im);m|=b
    bd=b&(np.abs(Y-352-4*np.sqrt(np.clip(1-u**2,0,1)))<9);tile(bd,v+.06,'4a2a0c 86561a c48e34 ecc870 fff2c4',im);z=bd&(np.abs(((np.arcsin(np.clip(u,-1,1))*26)%10)-5)+np.abs(Y-352-4*np.sqrt(np.clip(1-u**2,0,1)))*.8<4);im[z]=(20,90,96)
    k=ell(186,318,52,14);tile(k,.8-.006*(X-186),'0c5458 168078 38b09a 8ce0c4 e4fff0',im);m|=k;k=ell(186,319,46,11);tile(k,.44-.004*(X-186)-.05*(Y-319)+.05*noise(H,W,2,5),'1c0a08 3a1a10 663018 965026 cc8a4c',im);im[np.abs(np.hypot((X-186)/46,(Y-319)/11)-1)<.03]=(10,30,34);k=ell(170,316,12,2.6);im[k]=(224,168,110)
    hl=b&(np.abs(u+.62)<.05)&(Y>328)&(Y<388);im[hl]=(240,255,246);o=edge(m);im[o]=(8,18,28);return im,m|o
CUP,CUPM=_cup()
def table(t,cup=1.,drink=0.):
    """drink 0..1: the cup is lifted a little"""
    im=BG.copy();_palm(im,t)
    # gulls over the sea
    for i in range(3):
        x=(30+t*17+i*70)%300;y=56+i*13+4*math.sin(t*2+i);w=int(4+2*math.sin(t*9+i))
        if 48<x<256 and abs(x-152)>10:cv2.polylines(im,[np.array([(x-6,y-w+2),(x,y),(x+6,y-w+2)],np.int32)],False,(255,255,250),1)
    # light moving on the cloth
    k=(Y>252)&(np.abs(((X+Y*.55-20*math.sin(t*.5))%120)-60)<24)&(BM<.30);im[k]=np.minimum(255,im[k].astype(int)+30).astype(np.uint8)
    dy=int(round(-26*drink));k=ell(196,410,70,24)&~CUPM;im[k]=(im[k]*.5).astype(np.uint8)
    c=np.roll(CUP,dy,0);m=np.roll(CUPM,dy,0);im[m]=c[m]
    for j in range(3):                                      # steam
        yy=np.arange(210,312);xx=174+j*13+6*np.sin(yy*.075-t*2.6+j*2)+3*np.sin(yy*.16+t*1.7+j);a=.62*np.clip((yy-210)/60,0,1)*np.clip((312-yy)/14,0,1)
        for d in range(-4,5):
            x=(xx+d).astype(int);k=BM[(yy+dy)%H,x%W]<a*(1-abs(d)/5);im[(yy+dy)[k],x[k]]=(im[(yy+dy)[k],x[k]]*.35+np.array([255,250,240])*.65).astype(np.uint8)
    return im
VX,VY=np.arange(VW)[None]+0.,np.arange(VH)[:,None]+0.
_fold=noise(VH,VW,(40,3),12);_grain=noise(VH,VW,1,5)
def lids(v,op=1.):
    """the rim of his own eye: brow shade above, nose at the left"""
    d=np.maximum(((VX-VW*.55)/(VW*.66))**4+((VY-VH*.48)/(VH*.60*max(.05,op)))**4,0);k=BB(VH,VW)<np.clip((d-.55)*1.5,0,1);v[k]=(v[k]*.25+np.array([26,10,14])*.7).astype(np.uint8)
    e=np.hypot((VX+42)/76.,(VY-330)/150.);k=e<1;q=np.clip(.62-.55*e+.02*_grain,0,.99);n=ramp(q,hx('4a1e16 7a3a24 a85c36 c88050'),.9).astype(np.uint8);k&=BB(VH,VW)<np.clip((1-e)*6,0,1);v[k]=(n[k]*.8+v[k]*.2).astype(np.uint8);return v
def curtain(v,k,t,sway=1.):
    """k 0 up .. 1 all the way down. heavy black cloth"""
    if k<=0:return v
    h=k*(VH+34)-6;x=VX+5*np.sin(t*2.1)*sway;hem=h+9*np.sin(x*.045+t*1.7)*sway+4*np.sin(x*.12-t*2.3)*sway;m=np.broadcast_to(VY,(VH,VW))<hem
    f=np.sin(x*.21+1.1*np.sin(x*.05+t*.9)+.4*_fold+VY*.004);q=np.clip(.30+.26*f+.05*_grain+.10*np.clip(1-(hem-VY)/40,0,1),0,.99)
    c=ramp(np.broadcast_to(q,(VH,VW)),hx('020205 05050b 0a0912 12101e 1c182c 2a243e'),.9);v[m]=c[m]
    b=m&((hem-VY)<5);v[b]=(58,46,72);b=m&((hem-VY)<2);v[b]=(4,4,8)
    s=~m&((VY-hem)<16)&(BB(VH,VW)<.75*np.clip(1-(VY-hem)/16,0,1));v[s]=(v[s]*.3).astype(np.uint8);return v
if __name__=='__main__':
    o=[]
    for t,k,d in((.1,.03,0),(.5,.62,0),(1.4,.82,0),(9.,0,.7)):
        v,p=view(table(t,1,d),156,268,1.12);v=curtain(v,k,t);o.append(lids(v))
    cv2.imwrite('/home/claude/px/vid/crumb/t/pov.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
