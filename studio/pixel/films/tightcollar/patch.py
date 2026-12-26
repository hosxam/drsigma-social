"""re-draws only frames a..b (seconds) and writes them into raw.mp4"""
import sys;sys.path[:0]=['/home/claude/px/vid/tightcollar']
from film import *
a,b=int(float(sys.argv[1])*30),int(float(sys.argv[2])*30);d='/home/claude/px/vid/tightcollar/'
r=subprocess.Popen(['ffmpeg','-v','error','-i',d+'raw.mp4','-vf','scale=270:480:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-crf','13','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',d+'raw2.mp4'],stdin=subprocess.PIPE)
i=0
while True:
    q=r.stdout.read(270*480*3)
    if len(q)<270*480*3:break
    w.stdin.write(frame(i/30).tobytes() if a<=i<b else q);i+=1
w.stdin.close();print(i,w.wait());assert i==int(DUR*30);os.replace(d+'raw2.mp4',d+'raw.mp4')
