import numpy as np,soundfile as sf,json,subprocess
a,s=sf.read('vo.wav');e=np.sqrt(np.convolve(a**2,np.ones(720)/720,'same'))
def q(t,w=.12):
    i,j=int((t-w)*s),int((t+w)*s);return (i+int(np.argmin(e[i:j])))/s
A0=q(4.17,.09);A1=q(6.22);B0,B1=0.,q(3.88,.1);C0=q(6.33,.08);C1=q(8.72);D0=q(12.5,.14);D1=q(24.72,.16);E0=q(25.78,.1);EM=q(38.63,.14);E1=min(53.5,len(a)/s)
gaps=[.28,.12,.5,.38,.75,0];segs=[(A0,A1),(B0,B1),(C0,C1),(D0,D1),(E0,EM),(EM,E1)];out=[];off=[];p=0.
for (x,y),g in zip(segs,gaps):
    k=a[int(x*s):int(y*s)].copy();f=int(.008*s);k[:f]*=np.linspace(0,1,f);k[-f:]*=np.linspace(1,0,f);off.append(p);out+=[k,np.zeros(int(g*s))];p+=(len(k)+int(g*s))/s
sf.write('t4.wav',np.concatenate(out),s);R=1.07
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','t4.wav','-af',f'rubberband=tempo={R}:formant=preserved','-ar','48000','vo4.wav'],check=True)
json.dump(dict(segs=segs,off=off,R=R,P=p,dur=round((p+.45)/R,3)),open('c4.json','w'));print(segs,off,p,(p+.45)/R)
