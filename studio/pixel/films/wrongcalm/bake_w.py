from ward import *
PS=POSES();S_=lambda d:dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float16))
def fr(cm,ps,**f):
    room=rend(ROOM_,None,cm);nm=list(room['names']);o=dict(room=S_(room),win=room['pid']==nm.index('m_win') if 'm_win' in nm else None,F=[])
    for p,q in ps:
        d=rend(BED+BLN+him(),p,cm,**q);k=d['m']&(d['z']>room['z']);o['F'].append((d['im'],k))
    o['anch']={k:tuple(float(a) for a in room['pix'](np.array(v))) for k,v in dict(rail=(RX,RY,0),lamp=(LX,.2,LZ)).items()};o['head']=[tuple(float(a) for a in room['pix'](poser(p)(np.array([[0,.79,.03]]),'h_hair')[0])) for p,_ in ps];return o
lo=[(mix(PS['L1'],PS['L3'],.5-.5*np.cos(i*np.pi/3)),dict(mouth=(.75,.55,.8,.45,.7,.35)[i],open=1.05,brow=1)) for i in range(6)]
br=lambda i:dict(PS['Q'],waist=(PS['Q']['waist'][0]+.9*i,0,0))
qu=[(br(i),dict(mouth=0,open=.45,brow=0)) for i in range(3)]
if __name__=='__main__':
    o={}
    o['wide']=fr(CWA,lo+qu);o['mid']=fr(CWM,lo+qu)
    B=[]
    room=rend(ROOM_,None,CWF)
    for i in range(5):
        reg('b_blk',blanket(i,(1. if i<4 else 0.)));d=rend(BED+BLN+him(),PS['Q'],CWF,face=0);k=d['m']&(d['z']>room['z']);B.append((d['im'],k))
    o['fit']=dict(room=S_(room),F=B);dump('ward',o)
    show_([dict(im=np.where(f[1][...,None],f[0],o[k]['room']['im']),m=np.ones((520,300),bool)) for k in o for f in (o[k]['F'][1],o[k]['F'][-1],o[k]['F'][0])],HERE+'tmp/w.png')
    a=cv2.imread(HERE+'tmp/w.png');cv2.imwrite(HERE+'tmp/w.jpg',cv2.resize(a,None,fx=.5,fy=.5))
