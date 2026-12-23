"""see-through body with her real colon and brain; colon close-up with distance along it; brains"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loudwire')
from people import *
import geo as G,time
from kit import ramp
import os;os.chdir("/home/claude/px/mesh")
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
t0=time.time()
ST_=dict(root=(0,0,0),rroot=(0,0,0),shL=(2,0,-12),shR=(2,0,12),elL=(-10,0,0),elR=(-10,0,0),neck=(0,0,0),waist=(0,0,0),sc=.95,sx=.80,twL=0.,twR=0.)
cv=np.concatenate([np.asarray(m.vertices) for n,m in O._load('colon') if 'appendix' not in n.lower() or 1]);
o=0;E=[]
for n,m in O._load('colon'):f=np.asarray(m.faces)+o;E+=[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]];o+=len(m.vertices)
E=np.concatenate(E)
# weld the pieces: join near neighbours
T_=cKDTree(cv);NMC=[n for n,m in O._load('colon')];OFF=np.r_[0,np.cumsum([len(m.vertices) for n,m in O._load('colon')])];ORD=['rectum','sigmoid','descending','splenic','transverse','hepatic','ascending','caecum','appendix'];ix=lambda k:[i for i,n in enumerate(NMC) if k in n][0];pr=[]
LNK=list(zip(ORD,ORD[1:]))+[('ileocecal','caecum')]
for a_,b_ in LNK:
    i,j=ix(a_),ix(b_);A_1,B_1=cv[OFF[i]:OFF[i+1]],cv[OFF[j]:OFF[j+1]];q,p_=cKDTree(A_1).query(B_1);k=np.argsort(q)[:40];pr.append(np.stack([p_[k]+OFF[i],k+OFF[j]],1))

for i in range(len(NMC)):
    q=cKDTree(cv[OFF[i]:OFF[i+1]]).query_pairs(.0022,output_type='ndarray');pr.append(q+OFF[i])
pr=np.concatenate(pr);E=np.concatenate([E,pr]);d=np.linalg.norm(cv[E[:,0]]-cv[E[:,1]],axis=1)+1e-6;Gm=coo_matrix((d,(E[:,0],E[:,1])),shape=(len(cv),)*2).tocsr()
end=int(np.argmin(cv[:,1]));D_=dijkstra(Gm,directed=False,indices=end);bad=~np.isfinite(D_);print('unreached',bad.sum(),'len',D_[~bad].max(),'far end',cv[np.argmax(np.where(bad,-1,D_))]);_gi=np.flatnonzero(~bad);D_[bad]=D_[_gi[cKDTree(cv[_gi]).query(cv[bad])[1]]];DW=1-D_/D_.max()      # 0 caecum .. 1 rectum
def cw(d):
    k=d['pid']>=0;w=np.zeros(k.shape,np.float32);_,i=T_.query(d['P'][k]);w[k]=DW[i];return w
def bodyghost():
    CB=camera(8,2,395,(0,.445,0));P=ST_;L=lady(P,hij=K_['coral'],dr=K_['cob'],preg=False,feet=False,shoe=K_['white'],skn=SKW);r=robe(P);L=[q for q in L if q[4] not in('lap','trou','shoe')]+[(r[0],r[1],K_['cob'],'cloth','robe')]
    g=render(L,CB,aon=8,aol=.3,edge=.02,pls=PLG);l=g['v'];pal=hx('040a1c 08142e 0e2246 163462 20497e 2e6298 447eb2 6a9ec8 9cc2de d6ecf6');im=ramp(np.clip(.02+.70*l,0,.99),pal,.8);e=g['m']&~(cv2.erode(g['m'].astype(np.uint8),np.ones((3,3)))>0);im[e|(g['e']&g['m'])]=(96,176,214)
    f=poser(P);B=[]
    for n,m in O._load('colon'):B.append((trimesh.Trimesh(f(np.asarray(m.vertices,float),'h_boot'),m.faces,process=False),np.asarray(m.vertices,float),O.P_['colon'],'gloss','colon'))
    a=render(B,CB,aon=10,aol=.05,edge=.012);B=[]
    for n,m in O._load('brain'):
        if re.search('atrium|ventricle',n,re.I):continue
        B.append((trimesh.Trimesh(f(np.asarray(m.vertices,float),'h_hair'),m.faces,process=False),np.asarray(m.vertices,float),O.P_['brain'],'x','brain'))
    b=render(B,CB,aon=10,aol=.03,edge=.004)
    def pic(d,g_=1.25):
        im=pal_(d,np.clip(.06+g_*d['v'],0,.99)).astype(np.uint8);im[d['e']]=(30,8,20);return dict(im=im,m=d['m'])
    ca=pic(a,.98);w=np.zeros((520,300),np.float32);_,i=T_.query(a['A'][a['m']]);w[a['m']]=DW[i];ca['w']=w
    # the wire: from the gut, up beside the gullet, into the brainstem
    pts=np.array([(.035,.12,.05),(.030,.20,.04),(.018,.30,.02),(.014,.42,.0),(.018,.52,-.01),(.028,.60,-.01),(.030,.66,-.015),(.020,.72,-.02),(.008,.765,-.02)])
    q=proj(CB,f(pts,'h_boot') if 0 else np.concatenate([f(pts[:6],'h_boot'),f(pts[6:],'h_hair')]))[:,:2]
    return dict(im=im.astype(np.uint8),m=g['m'],col=ca,br=pic(b,.95),wire=q)
def colclose():
    d=sprite([('colon','.','colon','haustra')],300,520,ext=.545,cen=(.002,.150,.05),yaw=-6,pitch=4,aon=20);return dict(im=d['im'],m=d['m'],w=cw(d))
def brains():
    o={};rx='^(?!.*(?:atrium|ventricle)).*$'
    for n,w,h,ext,yaw in(('big',300,260,.175,78),('small',132,112,.172,78)):d=sprite([('brain',rx,'brain','brain')],w,h,ext=ext,cen=(0,.835,-.01),yaw=yaw,pitch=2,aon=22,aol=.02);o[n]=dict(im=d['im'],m=d['m'],P=d['P'].astype(np.float16));ys,xs=np.nonzero(d['m']);print(n,xs.min(),xs.max(),ys.min(),ys.max())
    return o
if __name__=='__main__':
    o=dict(body=bodyghost());print(time.time()-t0,flush=True);o['col']=colclose();print(time.time()-t0,flush=True);o.update(brains());print(time.time()-t0);pickle.dump(o,open(A_+'anat.pkl','wb'),4)
    a=o['body'];im=a['im'].copy();[im.__setitem__(k['m'],k['im'][k['m']]) for k in(a['col'],a['br'])];cv2.polylines(im,[a['wire'].round().astype(np.int32)],False,(255,210,60),3);c=o['col'];w=(np.stack([c['w']]*3,-1)*255).astype(np.uint8);b=np.zeros((520,300,3),np.uint8);b[:260]=o['big']['im'];b[270:382,:132]=o['small']['im'];cv2.imwrite(HERE+'t/an.png',cv2.resize(np.concatenate([im,c['im'],w,b],1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
