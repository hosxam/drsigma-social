"""fl.py [raw|t0 t1] : every window over 1.5 flashes a second, same rule as flashall.py; with times it renders those frames itself"""
import sys,numpy as np,cv2,subprocess
def ana(a,t0=0.):
    a=a.reshape(len(a),-1)/255.;r=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype('f4');ext=r[0].copy();dirn=np.zeros(r.shape[1],int);ev=[]
    for i in range(1,len(r)):
        v=r[i];up=(v-ext>=.1)&(dirn<=0)&(ext<.8);dn=(ext-v>=.1)&(dirn>=0)&(v<.8)
        for m,s in((up,1),(dn,-1)):
            if m.mean()>=.25:ev.append((t0+i/30,s,round(float(m.mean()),2)))
        dirn[up]=1;dirn[dn]=-1;ext=np.where(up|dn,v,np.where(dirn>0,np.maximum(ext,v),np.where(dirn<0,np.minimum(ext,v),ext)))
    alt=[]
    for e in ev:
        if not alt or alt[-1][1]!=e[1]:alt.append(e)
    b=[(sum(1 for q in alt[k:] if q[0]-e[0]<1)/2,round(e[0],2)) for k,e in enumerate(alt)];print('max',max(b,default=0),[x for x in b if x[0]>1.4]);print([(round(a,2),s,m) for a,s,m in ev])
if len(sys.argv)>2:
    sys.path.insert(0,'/home/claude/px/vid/squeezedcord');import film as F
    t0,t1=map(float,sys.argv[1:3]);o=[cv2.cvtColor(cv2.resize(F.frame(i/30),(54,96),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY) for i in range(int(t0*30),min(int(t1*30),int(F.DUR*30)))];ana(np.array(o),t0)
else:
    p=subprocess.run(['ffmpeg','-v','error','-i','/home/claude/px/vid/squeezedcord/'+sys.argv[1]+'.mp4','-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'],capture_output=True);ana(np.frombuffer(p.stdout,np.uint8).reshape(-1,96,54))
