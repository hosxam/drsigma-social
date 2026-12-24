"""my own copy of the narration without the 'no organ damage ... clinic' lines"""
import numpy as np,soundfile as sf,json
ME='/home/claude/px/vid/toofastdown/'
v,sr=sf.read('/home/claude/tts/vo_toofastdown.wav');J=json.load(open('/home/claude/tts/vo_toofastdown.json'));print(sr,v.shape,len(v)/sr)
r=lambda a,b:np.sqrt((v[int(a*sr):int(b*sr)]**2).mean())
for t in np.arange(39.4,40.5,.02):print('%.2f:%.4f'%(t,r(t,t+.02)),end=' ')
print()
for t in np.arange(43.8,44.7,.02):print('%.2f:%.4f'%(t,r(t,t+.02)),end=' ')
print()
A,B,X=40.235,44.215,.020                       # leave in the quiet after "rules", come back in the quiet before "You're"
a,b,n=int(A*sr),int(B*sr),int(X*sr);k=np.sin(np.linspace(0,np.pi/2,n))**2
o=np.concatenate([v[:a-n],v[a-n:a]*(1-k)+v[b:b+n]*k,v[b+n:]]);S=(b-(a-n))/sr
sf.write(ME+'vo.wav',o,sr);W=[w for w in J if w[1]<40.2]+[[w[0],round(w[1]-S,3),round(w[2]-S,3)] for w in J if w[1]>44.3]
json.dump(W,open(ME+'vo.json','w'));print('shift',S,'len',len(o)/sr);print(W[-20:])
