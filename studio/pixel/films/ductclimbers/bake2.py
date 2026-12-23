"""isolated tissue block: skin, ducts, glands (SEC 360x900) and a close-up of the skin with a duct mouth (SKC 300x520)"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/ductclimbers')
from kit import *
from scipy.ndimage import distance_transform_edt as edt
D='/home/claude/px/vid/ductclimbers/a/';INK=(20,5,16)
def sec():
    w,h=360,900;Y,X=np.mgrid[0:h,0:w].astype(float);n1,n2,n4,n12,n30=[noise(h,w,s,i+3) for i,s in enumerate((1,2,4,12,30))]
    ys=lambda x:236-62*np.exp(-(np.abs((x-180)/72.))**4)+3*np.sin(x*.21)+2*np.sin(x*.47+1)-7*np.exp(-((x-70)/11)**2)-7*np.exp(-((x-296)/11)**2)
    S_=ys(X[0]);tis=Y>=S_[None];d=edt(tis)
    im=ramp(np.clip(.26+.07*n30+.05*n12+.30*np.exp(-(((X-120)/130)**2+((Y-60)/110)**2)),0,.99),hx('050a18 081226 0c1c38 122a4c 1c3c64'),.9)
    # stroma: wavy collagen that flows down along the ducts
    BG=im.copy()
    fl=X+9*np.sin(Y*.021+X*.012)+7*n30+3*n12;v=.50+.20*np.sin(fl*.62+n12*1.3)+.10*np.sin(fl*1.5+n4)+.07*n2+.10*n30-.08*(Y/h)
    st=ramp(np.clip(v,0,.99),hx('3a0c28 561638 74244a 94385c b4506c cf7080 e49a9a f4c6ba'),.8)
    # fat lobes deeper down, between bands of fibre
    lob,li,lg=cells(h,w,22,19,hx('6a3c0a 946010 bc861e dcaa38 f0cc62 fbe69c fff7d4'),(74,34,12),5,warp=n12*4,jit=.44,lw=1.3)
    fm=(n30*.8+.55*n12+np.clip((Y-430)/170,-1.6,.75)+.55*np.clip((np.abs(X-180)-70)/80,-1,1))>.35;fe=edt(fm);k=tis&fm&(d>40);
    im[tis]=st[tis];im[k]=lob[k];e=tis&fm&(fe<2.6)&(d>40);im[e]=(92,30,40);e=tis&fm&(fe>=2.6)&(fe<4.)&(d>40);im[e]=(250,214,150)
    # little blood vessels
    for i,(p,c1,c2) in enumerate(((((20,300),(70,380),(40,520),(90,640),(60,900)),(196,34,44),(255,130,110)),(((345,300),(300,410),(338,540),(290,700),(320,900)),(52,72,170),(140,170,250)),(((100,250),(120,330),(88,420),(110,520)),(196,34,44),(255,130,110)))):
        q=[np.round(bez(p,40)).astype(np.int32)];cv2.polylines(im,q,False,INK,7);cv2.polylines(im,q,False,c1,5);cv2.polylines(im,[q[0]-np.array([1,1])],False,c2,1)
    # ---- ducts
    main=np.concatenate([bez([(186,ys(186.)-3),(188,190),(170,260),(182,340)],24),bez([(182,340),(196,430),(160,500),(176,590)],26)[1:],bez([(176,590),(190,650),(172,700),(180,770)],20)[1:]])
    duct=[(main,15.)]
    LB_=[]   # lobule centres
    def branch(p,r,cl_,rc):duct.append((p,r));LB_.append((cl_,rc))
    branch(bez([(174,575),(130,600),(110,650),(92,700)],20),9,(84,722),36);branch(bez([(182,640),(226,660),(246,700),(262,740)],20),9,(270,764),38);branch(bez([(180,770),(180,790),(178,800)],8),10,(176,826),40)
    side=[(158,[(158,0),(150,200),(120,290),(96,380)],[(96,380),(80,430),(60,450),(46,480)],(40,498),30),(170,[(170,0),(166,200),(150,300),(136,410)],[(136,410),(130,470),(116,500),(112,520)],(108,542),30),(202,[(202,0),(206,200),(222,300),(224,400)],[(224,400),(228,460),(240,490),(246,520)],(250,544),32),(214,[(214,0),(224,210),(262,300),(286,370)],[(286,370),(300,420),(312,440),(316,460)],(320,480),28)]
    for x0,a,b,c,rc in side:
        a=[(x0,float(ys(x0))-3)]+a[1:];p=np.concatenate([bez(a,24),bez(b,18)[1:]]);duct.append((p,7.));LB_.append((c,rc))
    DM=np.full((h,w),1e9);PR=np.zeros((h,w));TT=np.zeros((h,w))
    # lobules first: bunches of tiny sacs
    r=np.random.default_rng(9)
    for (cx,cy),rc in LB_:
        k=((X-cx)**2+(Y-cy)**2)<(rc+5)**2;o=((X-cx)**2+(Y-cy)**2)
        rr=np.sqrt(o)+2.5*n12;im[rr<rc+5]=INK;kk=rr<rc+4;im[kk]=ramp(np.clip(.42+.12*n4+.15*np.sin(rr*.9)-.004*(X-cx+Y-cy),0,.99),hx('3c1238 5a2050 7c3468 a05080 c47898'),.8)[kk]
        P=[]
        for q in range(900):
            a=r.uniform(0,2*math.pi);z=rc*math.sqrt(r.uniform(0,1))*.92;p=(cx+z*math.cos(a),cy+z*math.sin(a))
            if all(math.hypot(p[0]-u,p[1]-s)>12.2 for u,s in P):P.append(p)
        for x,y in P:
            M.blob(im,x,y,7,7,hx('8a3c30 b85c44 dc865c f4b484 ffdcb0'),(48,10,28));cv2.circle(im,(int(x),int(y)),3,(60,14,44),-1);cv2.circle(im,(int(x),int(y)),2,(28,20,60),-1);im[int(y)-1,int(x)-1]=(120,150,220)
    for p,rd in duct[1:]+duct[:1]:
        ds,T=polyd(X,Y,p);L=np.linalg.norm(np.diff(p,axis=0),axis=1).sum();s=T*L;wr=rd+ .7*np.sin(s*.09)
        k=ds<wr+6;im[k]=INK;k=ds<wr+5;im[k]=ramp(np.clip(.55+.25*np.sin(ds*2.2)+.1*n2-.012*(X-180)*0,0,.99),hx('5e1c3c 8a3450 b45468 d8808a f0b0a8'),.7)[k]
        k=ds<wr+1;im[k]=(66,16,34);u=(s/5.2)%1;b=(ds<wr);q=np.clip(.80-.55*np.abs(u-.45)-.05*(ds-wr+4),0,.99);im[b]=ramp(q,hx('a04c34 cc7848 eea468 fccc94 ffeecc'),.5)[b];im[b&(u<.13)]=(104,40,34)
        nu=b&(np.abs(u-.55)<.17)&(np.abs(ds-(wr-2.2))<1.2);im[nu]=(92,46,110)
        li_=wr-4.6;k=ds<li_;im[k]=INK;k=ds<li_-1;im[k]=ramp(np.clip(.22+.10*n4+.45*np.clip(1-Y/520,0,1)+.05*(ds),0,.99),hx('0a1230 10204a 183468 245088 3c78ac 70acd0'),.8)[k]
        if rd>12:DM=ds;TT=s;MAINL=L
    im[~tis]=BG[~tis]
    # ---- epidermis over everything except duct mouths
    ep,_,_=cells(h,w,8,6.5,hx('8a4030 b0604a cc8262 e4a680 f4c8a0 ffe4c4'),(84,30,34),11,warp=(236-S_)[None]*np.ones((h,1)),jit=.40,lw=.8,nuc=(1.7,1.5,[(120,44,50),(140,60,60),(180,96,84)],.9))
    rete=19+2.6*np.sin(X*.55)+1.2*np.sin(X*.23+1);mouth=np.zeros((h,w),bool)
    for p,rd in duct:mouth|=(np.abs(X-p[0][0])<rd-3.6)&(Y<p[0][1]+30)
    k=tis&(d<rete)&(d>6)&~mouth;im[k]=ep[k];e=tis&(np.abs(d-rete)<1.)&~mouth;im[e]=(44,12,40)
    co=ramp(np.clip(.62+.25*np.sin(d*2.0+n4*.8+.4*np.sin(X*.3))+.1*n2,0,.99),hx('7a5238 a87c54 cca478 e6caa0 f8e8cc'),.7);k=tis&(d<=6)&~mouth;im[k]=co[k];k=tis&(d<1.5)&~mouth;im[k]=(255,240,214)
    k=(~tis)&(edt(~tis)<1.6);im[k]=INK;im[mouth&tis&(d<3)]=(20,40,70)
    pickle.dump(dict(im=im,ys=S_,d=d.astype(np.float32),main=main,mouth=mouth,tis=tis,rete=rete.astype(np.float32),dm=DM.astype(np.float32),lob=LB_,ducts=[(p,r_) for p,r_ in duct]),open(D+'sec.pkl','wb'));cv2.imwrite(D+'../t/sec.png',im[...,::-1])
def skc():
    w,h=300,520;Y,X=np.mgrid[0:h,0:w].astype(float);n1,n2,n4,n12,n30=[noise(h,w,s,i+13) for i,s in enumerate((1,2,4,12,30))]
    S_=122+4*np.sin(X[0]*.045)+2*np.sin(X[0]*.13);dx=np.abs(X-150);S_=S_+16*np.exp(-((X[0]-150)/30)**2);tis=Y>=S_[None];d=Y-S_[None]
    im=ramp(np.clip(.26+.07*n30+.05*n12+.35*np.exp(-(((X-90)/130)**2+((Y-30)/80)**2)),0,.99),hx('050a18 081226 0c1c38 122a4c 1c3c64'),.9)
    fl=Y+14*np.sin(X*.03+1)+8*n30+4*n12;de=ramp(np.clip(.46+.22*np.sin(fl*.42+n12)+.10*np.sin(fl*.95)+.07*n2,0,.99),hx('3a0c28 561638 74244a 94385c b4506c cf7080 e49a9a'),.8)
    # keratinocytes: tall at the base, flat at the top
    vv=d.clip(0,300);wp=np.interp(vv,[0,40,90,230],[60,36,20,0])
    e1,_,_=cells(h,w,30,24,hx('8a3c34 ac5846 c87a5c e09c76 f2c098 ffe2c0'),(76,24,32),4,jit=.40,lw=1.5,nuc=(6.5,6,[(96,30,44),(130,52,60),(188,104,92)],1.));e2,_,_=cells(h,w,34,13,hx('a05a44 c07c5c d89c76 ecbc92 f8d8b2 fff0d6'),(96,40,40),6,jit=.40,lw=1.3,nuc=(6,2.8,[(116,44,50),(146,66,64),(196,116,98)],.8))
    co,_,_=cells(h,w,46,7.5,hx('74503a a07a56 c4a078 e2c69c f6e6c6 fff8e4'),(70,40,34),8,jit=.44,lw=1.1)
    rete=212+22*np.sin(X*.062+.6)+8*np.sin(X*.15);T1=34+4*n12;T2=92+5*n12
    im[tis]=de[tis];k=tis&(d<rete);im[k]=e1[k];k=tis&(d<T2);im[k]=e2[k];k=tis&(d<T1);im[k]=co[k];e=tis&(np.abs(d-rete)<2);im[e]=(40,10,36);e=tis&(d-rete>2)&(d-rete<4.5);im[e]=(246,190,190);e=(np.abs(d-T1)<1.2);im[e]=(60,24,40)
    for x0,y0 in((44,372),(256,380),(212,420),(92,430)):
        p=[np.round(bez([(x0-12,540),(x0-14,y0),(x0+14,y0),(x0+12,540)],30)).astype(np.int32)];cv2.polylines(im,p,False,INK,11);cv2.polylines(im,p,False,(170,30,48),8);cv2.polylines(im,p,False,(232,86,84),3)
    # duct coming up through the skin
    wd=26+3*np.sin(Y*.05)+16*np.clip((165-Y)/40,0,1)**2;k=(dx<wd+20)&(Y>S_[None]);im[k&(dx<wd+20)&(Y>200)]=INK;k2=k&(dx<wd+18.5)&(Y>200)
    im[k2]=ramp(np.clip(.55+.3*np.sin(dx*1.5)+.1*n2,0,.99),hx('5e1c3c 8a3450 b45468 d8808a f0b0a8'),.7)[k2]
    b=(dx<wd+13)&(Y>S_[None]+20);u=(Y/15.)%1;im[b]=ramp(np.clip(.88-.62*np.abs(u-.42)-.012*(X-150)*np.sign(150-X)*0-.02*np.abs(dx-wd-6),0,.99),hx('8e4030 bc6844 e4965e fcc48c ffeac4'),.6)[b];im[b&(u<.09)]=(92,32,34);nu=b&(((u-.52)*15/4.)**2+((dx-wd-7)/3.6)**2<1);im[nu]=(92,46,120);nu=b&(((u-.46)*15/2.)**2+((dx-wd-6)/2.)**2<1);im[nu]=(150,100,170);im[(np.abs(dx-wd-13)<1.)&b]=INK
    k=(dx<wd+1.5)&(Y>S_[None]-1);im[k]=INK;k=(dx<wd)&(Y>S_[None]-1);im[k]=ramp(np.clip(.16+.06*n4+.75*np.clip(1-(Y-110)/260,0,1),0,.99),hx('0a1230 10204a 183468 245088 3c78ac 70acd0 b8e0ec'),.8)[k]
    e=(np.abs(d)<1.3)&(dx>wd);im[e]=(255,244,220);e=(d<-1.3)&(d>-3)&(dx>wd);im[e]=INK
    pickle.dump(dict(im=im,S=S_,d=d.astype(np.float32),rete=rete.astype(np.float32),tis=tis&(dx>wd+13),wd=wd[:,0]),open(D+'skc.pkl','wb'));cv2.imwrite(D+'../t/skc.png',im[...,::-1])
if __name__=='__main__':sec();skc()
