import sys,subprocess,fcntl;sys.path.insert(0,'/home/claude/px/vid/sealedsoil')
from film import *
d='/home/claude/px/vid/sealedsoil/';A=1280;N=int(DUR*30)
F=[frame(i/30) for i in range(A,N)];print(len(F),'frames ok',flush=True)
with open('/tmp/render.lock','w') as Lk:
    fcntl.flock(Lk,fcntl.LOCK_EX)
    # keep the first A frames already rendered, add the tail, one encode
    r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',d+'raw.tmp.mp4','-frames:v',str(A),'-vf',f'scale={VW}:{VH}:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','15','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',d+'raw.mp4'],stdin=subprocess.PIPE)
    n=0
    while True:
        b=r.stdout.read(VW*VH*3)
        if len(b)<VW*VH*3:break
        f.stdin.write(b);n+=1
    print('head',n);assert n==A
    for x in F:f.stdin.write(x.tobytes())
    f.stdin.close();print('ffmpeg',f.wait(),n+len(F))
