"""local copy of the voice without 'or big blisters' and 'five to seven days'; the shared original is only read"""
import json,numpy as np,soundfile as sf
D='/home/claude/px/vid/honeycrust/';v,sr=sf.read('/home/claude/tts/vo_honeycrust.wav');n=lambda t:int(round(t*sr));x=n(.012);k=np.sin(np.linspace(0,np.pi/2,x))**2
def join(a,b):return np.concatenate([a[:-x],a[-x:]*(1-k)+b[:x]*k,b[x:]])
q1,q2=v[n(30.365):n(30.435)],v[n(31.525):n(31.61)];tone=q1
while len(tone)<n(.72):tone=join(join(tone,q2[::-1]),join(q1[::-1],q2))
tone=tone[:n(.72)];P1=join(join(v[:n(30.43)],tone),v[n(31.53):n(35.079)]);sh1=(n(35.079)-len(P1))/sr
f=n(.016);P1[-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2;o=join(join(P1,v[n(35.925):n(35.985)]),v[n(35.925):]);sh2=(len(v)-len(o))/sr;sf.write(D+'vo_honeycrust.wav',o,sr)
W=json.load(open('/home/claude/tts/vo_honeycrust.json'));q=[]
for a,s,e in W:
    if 30.5<s<31.5 or 34.9<s<36.0:continue
    d=0 if s<31 else sh1 if s<35.5 else sh2;q.append([a,round(s-d,3),round((35.07 if a=='patches' else e)-d,3)])
json.dump(q,open(D+'vo_honeycrust.json','w'));print('removed',sh1,sh2,' '.join(a for a,_,_ in q))
