import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
f=sys.argv[1];a,s=sf.read(f);x=resample_poly(a,16000//8000,s//8000).astype('float32')
m=WhisperModel('small.en',compute_type='int8');W=[]
for g in m.transcribe(x,word_timestamps=True)[0]:
    print(round(g.start,2),round(g.end,2),g.text);W+=[[w.word.strip(),round(w.start,3),round(w.end,3)] for w in g.words]
json.dump(W,open(f.replace('.wav','.json'),'w'))
e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));q=e<.008;print('dur',len(a)/s,'silence',q.mean()*len(a)/s)
import subprocess
