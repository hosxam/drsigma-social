import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
from organ import _load
D='/home/claude/px/vid/soapbubbles/'
KW=dict(w=300,h=420,ext=.33,cen=(.0,.525,.02),yaw=0,pitch=0,aon=22)
LU='lobe|pleura|lung(?!.*bronch)|segment';ns=names('lung');PAR=[n for n in ns if re.search('pulmonary|hilum|lobe|posterior_basal$',n)];print(ns);RX='|'.join('^'+re.escape(n)+'$' for n in PAR)
BRX='|'.join('^'+re.escape(n)+'$' for n in ns if n not in PAR)
AIRW=[('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('larynx','thyroid|cricoid','cart','cartilage')]
ROSE=hx('240a18 4a1428 782640 a43e54 c85c68 e27e80 f4a49c fcc8b8 ffe4d6 fff6ee ffffff');DUL=hx('120c1c 241a32 3a2c48 544260 705a78 8c748e a8909e c2acb0 d8c8c8 ece2e0 ffffff')
TREE=hx('2a1424 54243c 86405a b46478 d88c94 f0b4b0 fcd6cc fff0e8 ffffff')
O={}
for n,p in(('good',ROSE),('bad',DUL)):
    d=sprite(AIRW+[('lung',RX,p,'lung')],**KW);O[n]=(d['im'],d['m'])
d=sprite(AIRW+[('lung',BRX,TREE,'tube')],**dict(KW,aol=.012));O['tree']=(d['im'],d['m'])
# road for the drops: down the middle of the windpipe, then into each side
b=lambda f,rx:np.concatenate([np.asarray(m.vertices) for n,m in _load(f) if re.search(rx,n)])
tr=b('trachea','.');P=[]
for y in np.linspace(tr[:,1].max(),tr[:,1].min()+.012,12):
    k=abs(tr[:,1]-y)<.006;P.append(d['pix'](tr[k].mean(0)))
O['tr']=np.array(P);O['side']=[]
for s in('left','right'):
    v=b('bronchus','%s_main'%s);g=1 if s=='left' else -1;q=[P[-1]];xs=np.linspace(np.abs(v[:,0]).min(),np.abs(v[:,0]).max(),7)
    for a,c in zip(xs[1:-1],xs[2:]):
        k=(np.abs(v[:,0])>=a)&(np.abs(v[:,0])<=c)
        if k.sum()>3:q.append(d['pix'](v[k].mean(0)))
    w=b('lung','%s.*(posterior_basal|lower_lobar|medial_basal).*'%s) if s=='right' else b('lung','left.*(posterior_basal|lower|medial_basal).*')
    for y in np.linspace(w[:,1].max(),w[:,1].min(),6)[1:-1]:
        k=abs(w[:,1]-y)<.006
        if k.sum()>3:q.append(d['pix'](w[k].mean(0)))
    O['side'].append(np.array(q))
print(O['tr'][[0,-1]],[s.round().tolist() for s in O['side']])
pickle.dump(O,open(D+'a/lung.pkl','wb'));ims=[]
for n in('good','bad','tree'):
    a=O[n][0].copy();a[~O[n][1]]=(10,40,40)
    if n=='tree':
        for q in [O['tr']]+O['side']:cv2.polylines(a,[q.round().astype(np.int32)],False,(255,210,60),2)
    ims.append(a)
cv2.imwrite(D+'t/l.png',np.concatenate(ims,1)[...,::-1])
