import sys,time;sys.path.insert(0,'/home/claude/px/vid/wronglabel')
import film,cv2,numpy as np,traceback
ts=[float(x) for x in sys.argv[2:]];o=[];w=[]
for t in ts:
    a=time.time()
    try:o.append(film.frame(t))
    except Exception:print(t);traceback.print_exc();o.append(np.zeros((480,270,3),np.uint8))
    w.append((round(time.time()-a,3),t))
print(sorted(w)[-4:])
R=[np.concatenate(o[i:i+8]+[o[0]*0]*(8-len(o[i:i+8])),1) for i in range(0,len(o),8)];cv2.imwrite('/home/claude/px/vid/wronglabel/t/'+sys.argv[1]+'.png',np.concatenate(R,0)[...,::-1])
