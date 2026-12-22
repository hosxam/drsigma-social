import pickle,cv2,numpy as np,sys
L=lambda n:pickle.load(open('/home/claude/px/vid/naloxone/a/'+n+'.pkl','rb'))
def on(a,m,bg=(24,20,44)):a=a.copy();a[~m]=bg;return a
def row(l,h):return np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in l],1)
