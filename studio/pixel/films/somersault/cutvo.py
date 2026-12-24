import json,numpy as np,soundfile as sf
D='/home/claude/px/vid/somersault/';v,sr=sf.read('/home/claude/tts/vo_somersault.wav');W=json.load(open('/home/claude/tts/vo_somersault.json'))
i=[w[0] for w in W].index('36');a=W[i-1];b=W[i+4];print(a,b,W[i-2],W[i+5])
e=np.sqrt(np.convolve(v**2,np.ones(240)/240,'same'));
for t in np.arange(33.2,35.8,.04):print(round(t,2),round(float(20*np.log10(e[int(t*sr)]+1e-6))),end=' | ')
print()
n=lambda t:int(round(t*sr));A,B,G,X=33.68,35.34,.08,.02
L=v[:n(A)].copy();R=v[n(B-X):].copy();f=np.linspace(0,1,n(X));L[-n(X):]*=np.cos(f*np.pi/2);R[:n(X)]*=np.sin(f*np.pi/2)
o=np.concatenate([L,np.zeros(n(G)),R]);d=(len(L)+n(G))/sr-(B-X);sf.write(D+'vo_somersault.wav',o,sr)
Q=[w for w in W[:i-1]]+[[w[0],round(w[1]+d,3),round(w[2]+d,3)] for w in W[i+4:]];
Q=[w for w in Q if w[0]!='pregnancy.'];json.dump(Q,open(D+'vo_somersault.json','w'));print('shift',d,'len',len(o)/sr,[q for q in Q if 32<q[1]<36])
