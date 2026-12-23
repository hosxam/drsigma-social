import sys;sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px/vid/turnedpage','/home/claude/px']
from oldman import *
from facepe import paint
O={}
def down(im,m,f):
    h,w=m.shape;s=(int(w*f),int(h*f));a=cv2.resize(m.astype(np.float32),s,interpolation=cv2.INTER_AREA);q=cv2.resize((im*m[...,None]).astype(np.float32),s,interpolation=cv2.INTER_AREA)/np.maximum(a,.02)[...,None];q=np.clip((q-110)*1.12+114,0,255);b=np.tile(B8+.5,(s[1]//8+1,s[0]//8+1))[:s[1],:s[0]];q=np.floor(q/12+b[...,None]*.7)*12;k=a>.5;e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);q[e]*=.3;return dict(im=q.clip(0,255).astype(np.uint8),m=k)
def crop(im,m,x0,x1,y0,y1):return im[y0:y1,x0:x1],m[y0:y1,x0:x1]
M_=Man('bust');print(M_.m.shape)
def man(old,**k):
    im=M_.draw(**k).copy() if old else super(Man,M_).face(**k).copy()
    X,Y=M_.X,M_.Y;a=im.astype(int);sat=a.max(-1)-a.min(-1)
    if not old:
        g=a@np.array([.3,.59,.11])/255;hair=M_.m&(Y>800)&(sat<34)&(a.sum(-1)>60)&((Y>850)|(np.abs(X)>52));hair=cv2.morphologyEx(hair.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0;hair&=(sat<60)
        im[hair]=ramp(np.clip(g*.75-.05,0,.99),hx('0a0608 140c0e 20151a 30222a 48363e 6a565c'),.8)[hair]
        n=noise(M_.h,M_.w,.7,4);k_=M_.beard&(n>-.35);im[k_]=(im[k_]*.50+np.array([24,14,14])*.4).astype(np.uint8)
        k_=M_.m&(np.abs(np.abs(X)-37)<24)&(np.abs(Y-828)<10)&(sat<40)&(a.sum(-1)<560);im[k_]=(im[k_]*.35).astype(np.uint8)
    return im
o_=[(man(0),0),(man(0,open=(.05,.05)),0),(man(1,smile=.5),1),(man(1,smile=.5,open=(.05,.05)),1),(man(1,smile=.8,gaze=(0,-1.5)),1)]
ys=np.nonzero(M_.m.any(1))[0];cx=M_.w//2;top=ys[0]
W_=122;bx=(cx-W_,cx+W_,max(0,top-14),min(M_.h,top-14+int(W_*2*1.22)))
MM=cv2.morphologyEx(M_.m.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))>0;M_.m=MM
O['man']=[down(*crop(a,M_.m,*bx),118/(2*W_)) for a,_ in o_]
fa=pickle.load(open('/home/claude/px/vid/parkedcar/a/faces.pkl','rb'))
def wrink(im,P,sk,k):
    x,y,z=P[...,0],P[...,1],P[...,2];fr=sk&(z>-.045);o=im.astype(float)
    for c,s in((-.0425,-1),(.0305,1)):
        u=(x-c)*s
        for j in range(3):q=fr&(u>.0195)&(u<.033)&(np.abs(y-(.7645+(j-1)*(.004+.35*(u-.0195))))<.0009);o[q]*=1-.42*k
        q=fr&(np.abs(u)<.017)&(np.abs(y-(.7490-.0035*np.clip(1-(u/.017)**2,0,1)))<.0011);o[q]*=1-.38*k
        q=fr&(np.abs(u)<.015)&(np.abs(y-(.7440-.0045*np.clip(1-(u/.017)**2,0,1)))<.0009);o[q]*=1-.22*k
        v=np.clip((.7185-y)/.016,0,1);q=fr&(y<.7185)&(y>.7035)&(np.abs((x+.0065)*s-(.0205+.0125*v))<.0011);o[q]*=1-.26*k
    for j in range(3):q=fr&(np.abs(x+.006)<.036-.004*j)&(np.abs(y-(.799+.0062*j+.0012*np.sin(x*230+j)))<.0009);o[q]*=1-.36*k
    return o.clip(0,255).astype(np.uint8)
def lady(d,old,o=1.,sm=.3):
    im=paint(d['im'],d['P'],d['face'],o=o,smile=sm,gaze=(0,0))
    if old:
        P=d['P'];a=im.astype(int);k=d['face']&(P[...,1]>.772)&(P[...,1]<.790)&(a.sum(-1)<240);im=im.copy();im[k]=(150,142,146);im=wrink(im,P,d['face'],1.)
    return im
print(fa['A'][0].keys())
for n,key in(('womA','A'),('womB','B')):
    d=fa[key][0];ys=np.nonzero(d['m'].any(1))[0];t0=max(0,ys[0]-14);bx=(0,300,t0,t0+366);O[n]=[down(*crop(lady(d,a,b,c),d['m'],*bx),118/300) for a,b,c in((0,1.,.15),(0,.05,.15),(1,.92,.6),(1,.05,.6),(1,.8,.9))]
pickle.dump(O,open('/home/claude/px/vid/bathtub/a/faces.pkl','wb'))
R=[]
for n in O:
    r=[]
    for d in O[n]:x=d['im'].copy();x[~d['m']]=(70,100,120);r.append(np.pad(x,((0,150-x.shape[0]),(0,4),(0,0))) if x.shape[0]<150 else x[:150])
    print(n,O[n][0]['im'].shape);R.append(np.concatenate([np.pad(q,((0,0),(0,126-q.shape[1]),(0,0))) for q in r],1))
cv2.imwrite('/home/claude/px/vid/bathtub/t/f.png',cv2.resize(np.concatenate(R)[...,::-1],None,fx=2,fy=2,interpolation=0))
