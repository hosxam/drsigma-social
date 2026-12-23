from bones import *
import pickle,time,cv2
t=time.time();o={}
for k,a in dict(thin=dict(dens=.30),crack=dict(gap=.13,dens=.30),brk=dict(frac=.7,gap=.16,dens=.30),dense=dict(dens=1.),cast=dict(frac=.0,gap=.07,dens=.30,cast=1.)).items():
    q=xray(40,.55,-.4,**a);o[k]=q['im'];o['v_'+k]=q['v'].astype(np.float32);print(k,time.time()-t,flush=True)
pickle.dump(o,open('/home/claude/px/vid/quietbeams/a/xr.pkl','wb'));cv2.imwrite('/home/claude/px/vid/quietbeams/t/x.png',np.concatenate([o[k] for k in('thin','crack','brk','dense','cast')],1)[...,::-1])
