"""her open wrist and two fingers of another hand on the pulse (both from the same real hand mesh)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
from handrig import *
import time;t0=time.time();HERE='/home/claude/px/vid/stillpond/'
A1=(hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8'),hx('3a1216 62282a 8c3e3a b05a50 cc7664 de947e eeb09a f8c8b4 fee0d0 fff2e8'))
A2=(hx('1e0a0a 3a1614 582820 763c2c 92523a ac6a4c c48664 d8a484 eac4a6 f8e2cc'),hx('28080c 481418 6c2622 8a3a30 a65042 be6a58 d48872 e6a890 f4c8b0 fce4d2'))
CB=hx('060a2c 0c164a 14266c 1e3a90 2c52b4 4470d0 6692e2 90b4ee bad2f6 dce8fc ffffff');WH=hx('4a4a66 686a86 888aa2 a6a8bc c0c2d0 d6d8e2 e8eaf0 f6f7fa ffffff ffffff ffffff')
def paint_(o,pal):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=np.where((o['red']+bb*.7>.46)[...,None],pal[1][ix],pal[0][ix]);k=o['nail']>0;im[k]=np.clip(im[k]*.75+np.array([255,226,220])*.27,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(26,8,18);return np.clip(im,0,255).astype(np.uint8)
def slv(kw,R_,Cn,EX,c0,off,pal,wv,w=300,h=520):
    m,r,I=build(sub=1,**kw);m=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces,process=True);al=(np.asarray(m.vertices)-wr)@u;v=np.asarray(m.vertices)-np.maximum(0,al-c0)[:,None]*u;q=trimesh.Trimesh(v,m.faces[(al[m.faces]<c0).any(1)],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(wv*(np.sin(al*17+((v-wr)@lat)*5)+.6*np.sin(al*33+1)))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3)
    a_,b_=trimesh.remesh.subdivide(q.vertices,q.faces);q=trimesh.Trimesh(a_,b_,process=False);IR,t,N,P=cast(q,R_,Cn,EX,w,h);M=t>=0;A=ao(IR,t,N,P,.5,12,1);L=np.array([LS*-.48,.60,.64]);L/=np.linalg.norm(L);v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=pal[np.clip(np.floor(v*11+bb*.75),0,10).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0);im[e]=(14,8,24);return im.astype(np.uint8),M
def lay(kw,R_,Cn,EX,pal,cuff,sl,aon,c0,flip):
    global LS
    LS=1;o=shot(R_,np.asarray(Cn),EX,300,520,aon,**kw);im=paint_(o,pal);m=o['m'].copy();s=slv(kw,R_,Cn,EX,c0,cuff,sl,.02);im[s[1]]=s[0][s[1]];m|=s[1]
    # pixel of the radial pulse point: palm side, thumb side, just above the wrist crease
    q=wr-u*.16+lat*.13+n*.12;px=((q-Cn)@R_.T)*520/EX;px=np.array([px[0]+150,260-px[1]])
    tp=[o['jp'][f][3] for f in(2,3)]
    if flip:im=im[:,::-1].copy();m=m[:,::-1].copy();px[0]=299-px[0];tp=[np.array([299-a[0],a[1]]) for a in tp]
    return dict(im=im,m=m,pulse=px,tips=tp)
T='q' in sys.argv;an=5 if T else 16
# hers: palm up, fingers to the upper left after the flip, thumb on the near side
a=np.radians(20);up=u*np.cos(a)-lat*np.sin(a);R1=Rv(up,n+.18*lat);HERS=dict(curl={2:(14,20,10),3:(18,24,12),4:(22,26,14),5:(26,26,14),1:(4,12,12)},spr={2:4,3:1,4:-2,5:-5,1:0},flex=-8)
her=lay(HERS,R1,wr+u*.12-lat*.02,3.55,A1,.09,CB,an,-.72,True)
# the examiner: back of the hand, index and middle straight, the rest folded
o=[]
for d in((0,) if T else (0,1,2)):
    b=np.radians(62);up=u*np.cos(b)+lat*np.sin(b);R2=Rv(up,-n+.35*u*0-.25*lat);EXA=dict(curl={2:(17+d*3,18,10),3:(20+d*3,20,10),4:(58,66,34),5:(64,66,34),1:(18,26,20)},spr={2:-3,3:2,4:-2,5:-4,1:0},flex=4);o.append(lay(EXA,R2,wr+u*.62,3.55,A2,.10,WH,an,-.35,False))
pickle.dump(dict(her=her,ex=o),open(HERE+'a/wrist.pkl','wb'));print(her['pulse'],her['tips'],o[0]['tips'],time.time()-t0)
I=[]
for z in(her,o[0]):
    i=np.full((520,300,3),(110,170,160),np.uint8);i[z['m']]=z['im'][z['m']];cv2.circle(i,tuple(int(q) for q in z['pulse']),4,(255,0,0),-1)
    for q in z['tips']:cv2.circle(i,tuple(int(c) for c in q),3,(0,0,255),-1)
    I.append(i)
cv2.imwrite(HERE+'t/wr.png',np.concatenate(I,1)[...,::-1])
