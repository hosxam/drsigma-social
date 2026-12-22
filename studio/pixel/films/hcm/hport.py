import sys;sys.path.insert(0,'/home/claude/px');sys.path.append('/home/claude/px/vid/falsealarm')
from kit import *
from facep import paint
V='/home/claude/px/vid/';ld=lambda p:pickle.load(open(V+p+'.pkl','rb'))
h=ld('falsealarm/assets_local/her')[0];her=dict(im=paint(h['im'],h['P'],h['face'],o=.9,smile=.5,nz=h['nz']).astype(np.uint8),m=h['m'])
b=ld('hcm/a_bust')[0];him=b
fa=ld('eyebrow/assets_local/bustA');un=ld('alcohol/a/close')[0]
def feat(d,ex,ey,mx,my,hair,tan,shirt=None):
    im=d['im'].astype(float).copy();m=d['m'];sk=(im[...,0]>im[...,2]*1.25)&(im[...,0]>70)&(np.arange(im.shape[0])[:,None]<shirt);im[sk]*=np.array(tan)
    k=m&(np.arange(im.shape[0])[:,None]<ey-14)&(im.max(-1)-im.min(-1)<34);im[k]=np.clip(im[k]*hair[0]+hair[1],0,255);im=im.astype(np.uint8).copy()
    for s_,x in zip((-1,1),ex):
        cv2.ellipse(im,(x,ey),(16,7),0,0,360,(226,212,200),-1);cv2.circle(im,(x+1,ey),7,(70,40,24),-1);cv2.circle(im,(x+1,ey),3,(12,8,10),-1);cv2.circle(im,(x-1,ey-3),2,(255,255,250),-1);cv2.ellipse(im,(x,ey),(17,8),0,180,360,(40,18,18),4)
        cv2.ellipse(im,(x+s_*2,ey-6),(24,14),s_*5,205,335,tuple(int(q) for q in hair[2]),5)
    cv2.ellipse(im,(mx,my-6),(27,11),0,20,160,(96,36,34),4);cv2.ellipse(im,(mx,my+4),(18,6),0,20,160,(196,118,100),3)
    return dict(im=im,m=m)
fa=feat(fa,(165,249),160,201,240,(1.25,58,(150,148,152)),(.80,.76,.74),268)
un=feat(un,(168,250),188,210,268,(1,0,(28,18,18)),(.86,.74,.68),345)
o={}
def crop(n,d,x,y,w,PW=62,PH=76,bg='1c2c3c 2c4458 40607a 5c809a',sd=1,hue=None):
    im=d['im'].astype(np.uint8);m=d['m'];hgt=int(w*PH/PW);z=np.zeros((hgt,w,3),np.uint8);mm=np.zeros((hgt,w),np.uint8)
    for yy in range(hgt):
        for_=y+yy
        if 0<=for_<im.shape[0]:
            x0=max(0,x);x1=min(im.shape[1],x+w);z[yy,x0-x:x1-x]=im[for_,x0:x1];mm[yy,x0-x:x1-x]=m[for_,x0:x1]
    if hue is not None:
        hs=cv2.cvtColor(z,cv2.COLOR_RGB2HSV);k=(hs[...,0]>118)&(hs[...,0]<150)&(hs[...,1]>60);hs[...,0][k]=hue;z2=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB);z[k]=z2[k]
    pa=hx(bg);v=.45+.4*(1-np.mgrid[0:PH,0:PW][0]/PH)+.0*sd;B=np.tile(B8+.5,(12,12))[:PH,:PW];g=pa[np.clip(np.floor(v*len(pa)+B*.8-.3),0,len(pa)-1).astype(int)]
    a=cv2.resize(mm.astype(np.float32),(PW,PH),interpolation=cv2.INTER_AREA)[...,None];q=cv2.resize((z*mm[...,None]).astype(np.float32),(PW,PH),interpolation=cv2.INTER_AREA)/np.maximum(a,.02)
    q=np.clip((q-110)*1.12+112,0,255);r=np.where(a>.5,q,g);e=(a[...,0]>.5)&(cv2.erode((a[...,0]>.5).astype(np.uint8),np.ones((3,3)))==0);r[e]=r[e]*.35;r=(np.floor(r/14+B[...,None]*.6)*14).clip(0,255);o[n]=dict(im=r.astype(np.uint8))
for n,d in(('her',her),('him',him),('fa',fa),('un',un)):print(n,d['im'].shape,[int(q) for q in(np.nonzero(d['m'].any(0))[0][[0,-1]])],[int(q) for q in np.nonzero(d['m'].any(1))[0][[0,-1]]])
P=json.loads(open('/home/claude/px/vid/hcm/crops.json').read())
for n,(k,x,y,w,bg,hue) in P.items():crop(n,dict(her=her,him=him,fa=fa,un=un)[k],x,y,w,bg=bg,hue=hue)
pickle.dump(o,open('/home/claude/px/vid/hcm/ports.pkl','wb'))
full=[cv2.resize(np.pad(d['im'][:520,:300],((0,520-min(520,d['im'].shape[0])),(0,300-min(300,d['im'].shape[1])),(0,0))),(300,520)).astype(np.uint8) for d in(her,him,fa,un)]
s=np.concatenate([cv2.resize(x['im'],None,fx=4,fy=4,interpolation=0) for x in o.values()],1);s=s[:, :1200] if s.shape[1]>1200 else np.pad(s,((0,0),(0,1200-s.shape[1]),(0,0)))
cv2.imwrite('/tmp/hcm4.png',np.concatenate([np.concatenate(full,1),s],0)[...,::-1])
