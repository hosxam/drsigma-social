"""redo only the jogger parts, take the rest from the finished render"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietpatch')
from film import *
d=HERE;N=int(DUR*30);src=subprocess.Popen(['ffmpeg','-loglevel','error','-i',d+'raw.mp4','-vf',f'scale={VW}:{VH}:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','14','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',d+'raw2.mp4'],stdin=subprocess.PIPE)
n=0
for i in range(N):
    b=src.stdout.read(VW*VH*3);n+=len(b)==VW*VH*3;f.stdin.write(b if 182<=i<1349 else frame(i/30).tobytes())
f.stdin.close();print(f.wait(),n,N);os.replace(d+'raw2.mp4',d+'raw.mp4')
