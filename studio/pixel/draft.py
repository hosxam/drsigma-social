"""draft.py <name> : fake word timings from the script so scenes can be built before the voice exists"""
import sys,json,re;from scripts7 import S
n=sys.argv[1];t=.05;W=[]
for p in S[n].split('\n'):
    for w in p.split():
        d=.10+.048*len(w);W.append([w,round(t,3),round(t+d,3)]);t+=d+(.32 if w[-1] in '.?!' else .14 if w[-1]==',' else 0)
    t+=.12
json.dump(W,open(f'/home/claude/tts/vo_{n}.json','w'));print(n,'draft length',round(t,1))
import numpy as np,soundfile as sf
sf.write(f'/home/claude/tts/vo_{n}.wav',np.random.default_rng(0).normal(0,.01,int((t+1)*48000)),48000)
