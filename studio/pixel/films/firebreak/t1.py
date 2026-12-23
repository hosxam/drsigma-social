from cls import *
o=[]
for ppm,i in((64,0),(64,2),(128,0),(128,1),(256,0),(256,5)):
    d=shot(desk(i)+chair()+child(i),ccam(ppm,(0,.12,.1)),w=int(ppm*1.1),h=int(ppm*1.3),i=i);k=256//ppm;a=d['im'].copy();a[~d['m']]=(24,32,64);o.append(np.repeat(np.repeat(a,k,0),k,1));print(ppm,time.time()-t0,flush=True)
h=max(x.shape[0] for x in o);cv2.imwrite(OUTD+'/ref/k.png' if 0 else '/home/claude/px/vid/firebreak/ref/k.png',np.concatenate([np.pad(x,((0,h-x.shape[0]),(0,4),(0,0))) for x in o],1)[...,::-1])
