"""see-through child's head, seen from his right: glass skin, skull rim, brain, swelling chambers, tube"""
from who import *
PZ=dict(sc=.60,sx=.86,rroot=(0,0,0),root=(0,.05,0),waist=(0,0,0),neck=(0,0,0),shL=(4,0,-10),shR=(4,0,10))
vi,vo,VF=pickle.load(open('/home/claude/px/vid/fullbox/a/vault.pkl','rb'));VT=pickle.load(open(ME+'a/vent.pkl','rb'))
Q['bone']=P_['bone'];Q['pinkb']=hx('1c0a26 341440 54245a 7a3872 a05286 c06f98 da90aa eab2be f6d2d2 fdeae6 ffffff');Q['csf']=hx('02203e 054070 0a68a4 1492cc 2cb8e6 5cd6f4 94ecfc c4f8ff ecffff ffffff ffffff')
C0=tow(PZ,np.array([[0,7.35,.55]]))[0]
YA,PI_=58,6
def brainm(sel=None,sc=1.):
    o=[]
    for n,m in load('hra/brain.glb'):
        if re.search('ventric|aqueduct',n):continue
        N=n.lower()
        if not re.search('gyr|lobul|cuneus|pole|cort|hemisphere|verm|opercul|planum|pons|medulla|peduncle',N):continue
        o.append(m)
    return cat(*[trimesh.Trimesh(m.vertices,m.faces,process=False) for m in o])
BR=brainm();CB=np.array([0,.835,0])
def W_(X):return h2w(PZ,X)
def mk(v,f):return trimesh.Trimesh(W_(v),f,process=False)
def glass(d,lo,hi,pw=1.6):
    """rim-lit shell colour from the facing angle"""
    N=d['N'];f=np.clip(1-N[...,2],0,1)**pw;l=np.clip(N@np.array([-.55,.6,.3]),0,1)
    v=.10+.62*f+.30*l*(.3+f);b=np.tile(B8,(d['m'].shape[0]//8+1,d['m'].shape[1]//8+1))[:d['m'].shape[0],:d['m'].shape[1]]
    p=hx('0a1030 101a48 182a66 22408a 3060ae 4688d0 6cb2ea a0d8fa d8f4ff');a=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)];return a.astype(np.uint8)
def bodyglass(P,cam,w,h,i=0,aon=6,**k):
    d=shot(child2(i,P,lid=k.get('lid',0.),sm=0),cam,w=w,h=h,i=i,f=dict(lid=k.get('lid',0.)),aon=aon);g=glass(d,0,1);im=d['im'].astype(float)
    grey=(im@np.array([.3,.59,.11]))[...,None]/255;g=np.clip(g*.80+grey*np.array([50,96,150])*.55,0,255);g[d['e']]=(150,222,255);return dict(im=g.astype(np.uint8),m=d['m'],e=d['e'],z=d['z'],d=d)
def swellbrain(k):
    v=np.asarray(BR.vertices);return np.array([1+.030*k,1+.022*k,1+.030*k])*(v-CB)+CB
def bake(cam,w,h,steps,aon=12):
    o={};b=bodyglass(PZ,cam,w,h);o['skin']=(b['im'],b['m'],b['e'])
    # skull: the half near us taken off, so the bone shows as a rim
    c=((vo+vi)/2)[VF].mean(1);R=cam['R'];zc=(W_(c)-W_(CB[None]))@R.T;f=VF[zc[:,2]<.004];
    d=render([(mk(vo,f),None,Q['bone'],'x','o'),(mk(vi,f[:,::-1]),None,Q['bone'],'x','i')],cam,w,h,aon=aon,aol=.05,edge=.01);a=d['im'];g=lambda v,ff:render([(mk(v,ff),None,Q['bone'],'x','o')],cam,w,h,aon=1)['m']
    rim=g(vo,VF)&~g(vi,VF);yy,xx=np.mgrid[0:h,0:w].astype(float);n=vn(np.stack([xx/3,yy/3,0*xx],-1),1.,4);n2=vn(np.stack([xx/9,yy/9,0*xx],-1),1.,5);v=.70-.10*(yy-yy[rim].mean())/np.ptp(yy[rim])-.25*(n>.38)+.06*n2;b_=np.tile(B8,(h//8+1,w//8+1))[:h,:w];a[rim]=P_['bone'][np.clip(np.floor(np.clip(v,0,.99)*11+b_*.8),0,10).astype(int)][rim]
    ed=rim&~cv2.erode(rim.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);a[ed]=(60,36,30);o['skull']=(a,d['m']|rim)
    # true cut rim: both outlines at the cutting plane
    o['br']=[];o['v']=[];o['bm']=[]
    for k in steps:
        d=render([(mk(swellbrain(k),BR.faces),None,Q['pinkb'],'x','b')],cam,w,h,aon=aon,aol=.02,edge=.0016,line=(30,8,40));o['br'].append(d['im']);o['bm'].append(d['m'])
        v,f=VT[int(round(k*10))];d=render([(mk(v,f),None,Q['csf'],'gloss','v')],cam,w,h,aon=aon,aol=.02,edge=.004,line=(4,40,90));o['v'].append((d['im'],d['m']));print(k,time.time()-t0,flush=True)
    return o
def comp(o,i,bg):
    im=bg.copy();s,m,e=o['skin'];im[m]=s[m];a,m2=o['skull'];im[m2]=a[m2];b,bm=o['br'][i],o['bm'][i];im[bm]=b[bm];v,vm=o['v'][i];im[vm]=v[vm];im[e]=s[e];return im
if __name__=='__main__':
    cam=camera(YA,PI_,900,C0);w,h=300,520;o=bake(cam,w,h,(0.,.5,1.));bg=np.full((h,w,3),(8,8,24),np.uint8);r=[comp(o,i,bg) for i in range(3)]
    q=proj(cam,tubew(PZ),w,h)[:,:2].astype(np.int32);cv2.polylines(r[0],[q],False,(120,250,255),4)
    hole=proj(cam,tubew(PZ,2)[:1],w,h);tip=proj(cam,W_(np.array([[-.012,.846,.012]])),w,h);print(hole,tip)
    cv2.line(r[0],tuple(hole[0,:2].astype(int)),tuple(tip[0,:2].astype(int)),(255,240,120),3);cv2.imwrite(ME+'t/h.png',cv2.resize(np.concatenate(r,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
