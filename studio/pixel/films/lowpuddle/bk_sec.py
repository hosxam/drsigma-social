"""side cut-away of a male pelvis: real bowel, bladder, rectum and bones; belly wall, fat and the lining painted. view from his left: front = image left"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/psacalendar']
from organ import *
import organ as O,anat
from scipy.ndimage import distance_transform_edt as edt
OUT='/home/claude/px/vid/lowpuddle/';anat.setg()
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def push(p):                                              # the rectum rests just behind the bladder; the pocket shoves it back
    def f(v):
        v=v.copy();y=v[:,1];v[:,2]+=.013*(1-sm(y,.030,.085))-.024*p*np.exp(-((y-.045)/.022)**2)*(1-sm(y,.055,.082));return v
    return f
ps=lambda v:v
def layers(p):
    bl=lambda v:v+np.array([0,0,1.])*(.006*p*np.exp(-((v[:,1]-.045)/.02)**2)*sm(-v[:,2],-.03,.017))[:,None]
    return [('pelvis','VH_M_ilium_compact_bone_R','bone','bone'),('sbowel','ileum|jejunum','gut','tube'),('colon','caecum|sigmoid|ascending|transverse|valve','colon','haustra'),('colon','rectum',anat.RC,'haustra',push(p)),('bladder','.',anat.BL,'lobe',bl),('pro','.',anat.PR,'lobe'),('ur','.',anat.BL,'tube'),('sv','.',anat.SV,'tube')]
SK=O._load('skinm')[0][1];BON=[m for n,m in O._load('pelvis') if re.search('sacrum|coccyx|pubis_compact_bone_L',n)]
sv=np.asarray(SK.vertices);sv=sv[np.abs(sv[:,0])<.012];ys=np.arange(-.02,.42,.01);zf=gaussian_filter([sv[np.abs(sv[:,1]-y)<.006][:,2].max() for y in ys],1.5)
CAV=np.array([(.122,.42),(.122,.16),(.116,.10),(.100,.066),(.075,.053),(.054,.054),(.02,.053),(-.012,.050),(-.018,.040),(-.021,.026),(-.028,.020),(-.040,.024),(-.050,.04),(-.055,.06),(-.045,.085),(-.022,.115),(.0,.145),(.004,.18),(.004,.42)])
def smooth(P,n=400):
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in(0,1)],1),(5,0),mode='nearest')
def scene(w,h,S,cz,cy,p,aon):
    px=lambda q:np.stack([w/2-(q[:,0]-cz)*S,h/2-(q[:,1]-cy)*S],1);yy,xx=np.mgrid[0:h,0:w].astype(float);z=cz-(xx-w/2)/S;y=cy-(yy-h/2)/S;M=S/1000.   # pixels per mm
    P3=np.stack([np.zeros_like(z),y,z],-1);n1,n2,n3=vn(P3,60,3),vn(P3,160,5),vn(P3,420,7);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    R=lambda v,pal:(lambda q:q[np.clip(np.floor(np.clip(v,0,.999)*len(q)+bb*.8),0,len(q)-1).astype(int)])(hx(pal) if isinstance(pal,str) else pal)
    def fill(polys):k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[np.round(px(q)*16).astype(np.int32) for q in polys],1,shift=4);return k>0
    cav=fill([smooth(CAV)]);dc=edt(~cav)/M                                     # mm outside the lining
    im=R(.30+.05*n1+.02*n3+.28*np.exp(-(((z-.03)/.10)**2+((y-.10)/.13)**2)),'050c16 081624 0c2234 123048 1a4260 26587a').astype(float)
    # fat and muscle packing outside the lining, dissolving away from the lining
    from scipy.spatial import cKDTree
    rg=np.random.default_rng(8);g_=.0062;gx,gy=np.meshgrid(np.arange(-.20,.24,g_),np.arange(-.10,.44,g_));q_=np.stack([gx.ravel(),gy.ravel()],1)+rg.uniform(-.42,.42,(gx.size,2))*g_;(dd,ii)=cKDTree(q_).query(np.stack([z.ravel()+.0008*n2.ravel(),y.ravel()+.0008*n1.ravel()],1),k=2)
    f1,f2=dd[:,0].reshape(h,w),dd[:,1].reshape(h,w);c_=q_[ii[:,0]];lx,ly=(z-c_[:,0].reshape(h,w))/g_,(y-c_[:,1].reshape(h,w))/g_;eg=(f2-f1)/g_
    fat=R(.52+.05*n1+.34*(lx*.6+ly*.7)-.10*(rg.random(len(q_))[ii[:,0]].reshape(h,w)-.5)-.34*(eg<.10)+.16*np.exp(-((lx-.18)**2+(ly-.2)**2)/.012)-.0035*dc,'2a1210 54281a 86481e b67430 d89c48 eebf6c fadc98')
    skin=np.interp(y,ys,zf);depth=(skin-z)*1000                                 # mm under the skin, front
    front=(z>.045)&(y>-.02);back=~cav&~front
    fade=1-np.clip((dc-26)/30.,0,1);fade=np.minimum(fade,1-np.clip((-.012-y)/.045,0,1));k=back&(bb*.98+.01<fade);im[k]=fat[k]
    # belly wall in layers
    wall=~cav&front&(depth>0);st=.5+.5*np.sin((z*900+n1*2.+y*120)*1.0)
    t1=R(.62-.02*depth+.05*n3,'5e2c20 a2623f d49a68 f0c89c fff0da');t2=fat;t3=R(.40+.16*np.sin(y*2100+n2*3)+.10*n2,'2c0610 5a101c 8c2028 b43c3a d86258 f09a88');din=dc
    wf=np.clip((y+.005)/.05,0,1);wall&=(bb*.98+.01<wf);mt=8.5*sm(z,.048,.075);im[wall]=t2[wall];k=wall&(din<mt);im[k]=t3[k];k=wall&(np.abs(din-mt)<.45)&(mt>1);im[k]=(246,222,200);k=wall&(depth<2.6);im[k]=t1[k];k=wall&(np.abs(depth-2.7)<max(.35,.5/M));im[k]=(90,34,26)
    k=~cav&front&(depth<=0);im[k]=R(.34+.05*n1+.1*sm(y,.0,.3),'060a16 0a1426 10203a 182e50')[k];k=front&~cav&(depth>0)&~wall;im[k]=R(.30+.05*n1,'050c16 081624 0c2234 123048')[k];k=wall&(depth<max(.5,.8/M));im[k]=(24,8,12)
    lin=~cav&(dc<max(1.1,1.5/M));im[lin]=R(.6+.2*n2,'a04a4a dc8a7a f8c8b0 fff0e0')[lin];k=~cav&(np.abs(dc-max(1.1,1.5/M))<.6/M);im[k]=(60,16,22);k=cav&(edt(cav)<1.6);im[k]=(20,4,14)
    # cut bones
    bon=np.zeros((h,w),bool)
    for m in BON:
        s=None
        for x0 in(.006,.009,.004):
            s=m.section([1,0,0],[x0,0,0])
            if s is not None:break
        if s is not None:bon|=fill([max((q[:,[2,1]] for q in s.discrete),key=len)])
    db=edt(bon)/M;sp=np.abs(vn(P3,520,17));sp_=R(.60+.2*n3-.55*(sp<.13),'4a1a1a 7c3a30 b87a58 e0b484 f6dcb0 fff4da');cor=R(.74+.12*n2-.03*db,'6a5236 a8906a d8c8a0 f2e8cc fffaec')
    im[bon]=sp_[bon];k=bon&(db<2.4);im[k]=cor[k];k=cv2.dilate(bon.astype(np.uint8),np.ones((3,3)))>0;im[k&~bon]=(20,3,10)
    d=sprite(layers(p),w=w,h=h,ext=h/S,cen=(0,cy,cz),yaw=-90,pitch=0,aon=aon);pid,m=d['pid'],d['m'];nm=d['names'];keep=m&~wall
    a=d['im'].astype(float);far=np.array([bool(re.search('ilium',n)) for n in nm]+[0])[pid]>0;a[far]=a[far]*np.array([.20,.26,.36])+np.array([4,12,24])
    xx_=d['P'][...,0];dim=np.clip(1-(-xx_-.035)/.10,.42,1)[...,None];a=np.where(far[...,None],a,a*dim+np.array([6,16,34])*(1-dim)*1.2);im[keep]=a[keep]
    rec=np.array([('rectum' in n) for n in nm]+[0])[pid]>0;blad=np.array([bool(re.search('bladder|ureteral',n)) for n in nm]+[0])[pid]>0
    lm=(a@np.array([.3,.59,.11]))/255.;k=rec&keep&(bb<sm(y,.030,.085));im[k]=R(lm*1.06,O.P_['colon'])[k]
    # the same slice as a scanner sees it
    g=np.where(cav,.30,.0)+0.;g=np.where(back|wall,.24+.04*n1,g);g=np.where(wall&(din<mt),.50+.04*n2,g);g=np.where(wall&(depth<2.6),.55,g);g=np.where(back&(dc>20),.42+.10*np.clip(n1,-1,1),g)*np.where(back,np.clip(fade*1.4,0,1),1)
    e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0)):e|=np.roll(d['P'][...,0],(dy,dx),(0,1))-d['P'][...,0]>.004
    og=keep&~far;di=edt(og&~e)/M;lum=.56-.16*sm(di,1.6,4.)+.03*n3;g=np.where(og,lum,g);g=np.where(blad&keep,.44+.10*(di<2.4),g);g=np.where(rec&keep,.54-.24*sm(di,2.5,6)+.03*n2,g);g=np.where(bon,.80+.16*(db<2.4)+.05*n3,g);g=np.where(~cav&front&(depth<=0),.02,g);g=np.where(front&~cav,g*np.clip((y+.005)/.05,0,1),g)
    return dict(im=np.clip(im,0,255).astype(np.uint8),ct=np.clip(g*255,0,255).astype(np.uint8),cav=cav,rec=rec&keep,blad=blad&keep,S=S,cz=cz,cy=cy)
def axial(w=360,h=520,S=950,y0=.062):
    px=lambda q:np.stack([w/2+q[:,0]*S,h/2-(q[:,1]-.0)*S],1);yy,xx=np.mgrid[0:h,0:w].astype(float);x=(xx-w/2)/S;z=-(yy-h/2)/S;P3=np.stack([x,z,0*x],-1);n1,n2,n3=vn(P3,45,3),vn(P3,160,5),vn(P3,430,7);M=S/1000.
    def sec(f,rx,big=False):
        k=np.zeros((h,w),np.uint8)
        for n,m in O._load(f):
            if not re.search(rx,n):continue
            s=m.section([0,1,0],[0,y0,0])
            if s is None:continue
            L=[q[:,[0,2]] for q in s.discrete]
            if big:L=[max(L,key=lambda q:-abs(q[:,0].mean())*9+np.ptp(q[:,0]))]
            for q in L:cv2.fillPoly(k,[np.round(px(q)*16).astype(np.int32)],1,shift=4)
        return k>0
    body=sec('skinm','.',True);bon=sec('pelvis','compact|sacrum|coccyx');gut=sec('sbowel','ileum')|sec('colon','sigmoid|caecum');rec=np.hypot((x-.012)/.021,(z+.076)/.015)<1
    di=edt(body)/M;ring=cv2.morphologyEx(np.pad(bon,60).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(75,75)))[60:-60,60:-60]>0
    from scipy.ndimage import binary_fill_holes as bf
    hull=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(hull,cv2.convexHull(np.argwhere(bon)[:,::-1].astype(np.int32)),1);inn=(hull>0)&(z<.03);pel=((np.abs(x)/.060)**3+(np.abs(z-.010)/.092)**3+.10*n1<1)
    g=np.zeros((h,w));g[body]=(.23+.03*n1+.02*n3)[body];mus=body&(di>14+4*n1)&~pel;g[mus]=(.45+.05*n2+.03*n3-.07*(np.abs(vn(P3,24,12)+.3*n1)<.05))[mus];front=body&(z>.10)&(di>14)&(di<23);g[front]=(.46+.03*n3)[front]
    g[pel]=(.25+.03*n1+.02*n3)[pel];dg=edt(gut)/M;g[gut]=(.56-.15*sm(dg,1.8,4)+.03*n3)[gut];dr=edt(rec)/M;g[rec]=(.55-.35*sm(dr,3,5))[rec];bon=bf(cv2.morphologyEx(bon.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))));db=edt(bon)/M;g[bon]=(.72+.24*(db<2)+.06*n3)[bon];sk_=body&(di<2);g[sk_]=.5
    for sx,(a,b) in((1,(.047,.022)),(-1,(.047,.022))):
        for j,(q,v) in enumerate(((a,.90),(a+.012,.70))):g[np.hypot(x-sx*q,z-b+.012*j)<.0052]=v         # vessels, bright with contrast
    return dict(ct=np.clip(g*255,0,255).astype(np.uint8),S=S,pel=pel,body=body)
def appx():
    f=lambda k:(lambda v:v) if k==0 else (lambda v:v+(v-gaussian_filter(v,(0,0)))*0)
    def swell(v):
        c=np.array([-.034,.126,.026]);w=v.copy();ax=np.array([1,.25,0.]);ax/=np.linalg.norm(ax);d=w-c;al=d@ax
        B_=np.digitize(al,np.linspace(al.min(),al.max(),12));o=w.copy()
        for i in range(1,14):
            k=B_==i
            if k.any():m=w[k].mean(0);o[k]=m+(w[k]-m)*1.75
        return o+np.array([.006,-.010,.034])
    L=[('colon','caecum|ascending|valve','colon','haustra'),('sbowel','ileum_terminal','gut','tube')];a=('colon','appendix','inflamed','tube',swell);v=dict(w=300,h=520,ext=.21,cen=(-.043,.128,.05),yaw=-6,pitch=4,aon=6 if 'q' in sys.argv else 14)
    x=sprite(L+[a],**v);y=sprite(L,**v);k=sprite([a],**v);P=[x['pix'](q) for q in((-.004,.124,.06),(-.06,.124,.06))]
    return dict(on=(x['im'],x['m']),off=(y['im'],y['m']),app=(k['im'],k['m']),pts=[(float(q[0]),float(q[1])) for q in P])
if __name__=='__main__':
    q='q' in sys.argv;an=6 if q else 14
    W_=dict(w=420,h=640,S=1450,cz=.018,cy=.150);C_=dict(w=380,h=640,S=3500,cz=-.022,cy=.052)
    o=dict(wide=[scene(p=p,aon=an,**W_) for p in((1,) if q else (0,.5,1.))],close=[scene(p=p,aon=an,**C_) for p in((0,1) if q else np.linspace(0,1.15,9))])
    o['ax']=axial();o['app']=appx()
    pickle.dump(o,open(OUT+'a/sec.pkl','wb'));l=[o['wide'][-1]['im'],np.repeat(o['wide'][-1]['ct'][...,None],3,2),o['close'][0]['im'],o['close'][-1]['im'],np.repeat(o['close'][-1]['ct'][...,None],3,2)]+[np.pad(q,((0,120),(0,0),(0,0))) for q in(np.repeat(o['ax']['ct'][...,None],3,2),o['app']['on'][0],o['app']['off'][0])];cv2.imwrite(OUT+'t/sec.png',np.hstack(l)[...,::-1])
