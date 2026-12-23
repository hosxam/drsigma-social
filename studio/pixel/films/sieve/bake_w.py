import sys;sys.path.insert(0,'/home/claude/px/vid/sieve')
from ward import *
PS=POSES() if 'fast' not in sys.argv else None
if PS is None:
    try:PS=pickle.load(open(OUT+'poses.pkl','rb'))
    except Exception:PS=POSES()
pickle.dump(PS,open(OUT+'poses.pkl','wb'))
_R=O.nview(-40,26);CA=dict(yaw=-40,pitch=26,ext=520/188.,cen=tuple(np.array([-.16,.16,.02])+_R[0]*.20+_R[1]*.20),w=300,h=520)
CB=dict(yaw=-52,pitch=16,ext=520/400.,cen=(.0,.34,-.30),w=300,h=520)
CU_=dict(yaw=-58,pitch=10,ext=880/420.,cen=(.10,.02,.18),w=300,h=880)
f3=lambda im:im[:,::-1].copy()
def go(cm,ps,**kw):
    Q=PS['Q'];hd=poser(Q)(np.array([palm*[-1,1,1]]),'h_skinc')[0]
    reg('m_dtub',tube(np.concatenate([bz((PX,.88,PZ+.02),(PX+.02,.35,PZ),(PX-.02,.0,-.35),hd+[-.02,.10,-.10],14),bz(hd+[-.02,.10,-.10],hd+[-.01,.13,-.06],hd+[0,.06,-.04],hd+[0,.02,-.02],6)]),.0062))
    room=rend(ROOM_,None,cm);o=dict(F=[])
    for br,f in ps:
        p=dict(Q,waist=(Q['waist'][0]+.9*br,0,0));d=rend(BED+BLN+him(),p,cm,**f);k=d['m']&(d['z']>room['z']);o['F'].append(f3(np.where(k[...,None],d['im'],room['im']).astype(np.uint8)))
    pix=lambda q:(lambda a:(cm['w']-float(a[0]),float(a[1])))(room['pix'](np.array(q,float)))
    o['pt']=dict(chest=pix(poser(Q)(np.array([[0,.42,.10]]),'h_shirt')[0]),legL=pix((.13,.05,.55)),legR=pix((-.13,.05,.55)),bag=pix((BGX+.02,-.45,BGZ)),head=pix(poser(Q)(np.array([[0,.79,.05]]),'h_hair')[0]),hand=pix(hd),drip=pix((PX,1.2,PZ)),cham=pix((PX,.93,PZ)),scr=[pix((W0+.143,y,z)) for y,z in((.98,.12),(.98,-.46),(.59,-.46),(.59,.12))])
    return o
if __name__=='__main__':
    B=[(i,dict(mouth=.12,open=.75,brow=.5)) for i in range(3)]
    o=dict(wide=go(CA,B),mid=go(CB,B),low=go(CU_,B[:2]));dump('bed',o)
    print(o['wide']['pt'])
    a=[np.pad(o[k]['F'][0][:880],((0,880-min(880,o[k]['F'][0].shape[0])),(0,4),(0,0))) for k in o];cv2.imwrite(HERE+'t/w.png',np.concatenate(a,1)[...,::-1])
