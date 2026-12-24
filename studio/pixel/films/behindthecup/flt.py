import sys,subprocess
sys.path[:0]=['/home/claude/px/vid/behindthecup','/home/claude/px']
import film as F
a,b=float(sys.argv[1]),float(sys.argv[2])
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','/home/claude/px/vid/behindthecup/t/fl.mp4'],stdin=subprocess.PIPE)
for i in range(int(a*30),int(b*30)):p.stdin.write(F.frame(i/30).tobytes())
p.stdin.close();p.wait()
