"""redraw only the head-growing scene inside raw.mp4"""
import sys,subprocess,fcntl,os
sys.path[:0]=['/home/claude/px/vid/powercut','/home/claude/px']
import film as F,numpy as np
d='/home/claude/px/vid/powercut/';a,b=int((F.c['why']-.5)*30),int((F.c['just']+.5)*30);new={i:F.frame(i/30) for i in range(a,b)}
with open('/tmp/render.lock','w') as L:
    fcntl.flock(L,fcntl.LOCK_EX)
    r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',d+'raw.mp4','-vf','scale=270:480:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    w=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','15','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',d+'raw2.mp4'],stdin=subprocess.PIPE)
    n=0
    while True:
        q=r.stdout.read(270*480*3)
        if len(q)<270*480*3:break
        w.stdin.write(new[n].tobytes() if n in new else q);n+=1
    w.stdin.close();e=w.wait();print('patched',a,b,'of',n,'exit',e)
    if e==0 and n==1482:os.replace(d+'raw2.mp4',d+'raw.mp4')
    else:sys.exit(1)
