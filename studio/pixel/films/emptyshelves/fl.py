import sys;sys.path.insert(0,'/home/claude/px/vid/emptyshelves')
import film as F,cv2,subprocess,time
t=time.time();p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','270x480','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','ultrafast','-pix_fmt','yuv420p',F.ME+'t/low.mp4'],stdin=subprocess.PIPE)
for i in range(int(F.DUR*30)):p.stdin.write(F.frame(i/30).tobytes())
p.stdin.close();p.wait();print(time.time()-t)
