import sys,time;sys.path.insert(0,'/home/claude/px/vid/quietsmile')
import film,cv2,numpy as np,traceback
ts=[float(x) for x in sys.argv[2:]];o=[];w=[]
if len(ts)==3 and ts[2]>=8:ts=list(np.linspace(ts[0],ts[1],int(ts[2])))
for t in ts:
    a=time.time()
    try:o.append(film.frame(t))
    except Exception:print(t);traceback.print_exc();o.append(np.zeros((480,270,3),np.uint8))
    w.append((round(time.time()-a,3),round(t,2)))
print(sorted(w)[-5:])
R=[np.concatenate(o[i:i+6]+[o[0]*0]*(6-len(o[i:i+6])),1) for i in range(0,len(o),6)];cv2.imwrite('/home/claude/px/vid/quietsmile/t/'+sys.argv[1]+'.png',np.concatenate(R,0)[...,::-1])
