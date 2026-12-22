import sys,numpy as np,soundfile as sf,subprocess
f,o,sp=sys.argv[1:4];a,s=sf.read(f);e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'));q=e<.009
out=[];i=0;n=len(a);fd=int(.012*s)
while i<n:
    j=i
    while j<n and q[j]==q[i]:j+=1
    seg=a[i:j]
    if q[i]:
        L=(j-i)/s;keep=L if L<.16 else min(.15+(L-.16)*.17,.30);
        if i==0:keep=.05
        k=int(keep*s);h=k//2;seg=np.concatenate([seg[:h],seg[len(seg)-(k-h):]]) if k<len(seg) else seg
    out.append(seg);i=j
b=np.concatenate(out);sf.write('t.wav',b,s)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t.wav','-af',f'rubberband=tempo={sp}:formant=preserved,highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2','-ar','48000',o],check=False)
print(len(b)/s,sf.info(o).duration)
