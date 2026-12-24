import sys;sys.path.insert(0,'/home/claude/px/vid/thirstycells')
from film import *
D='/home/claude/px/vid/thirstycells/';a,b=int((c['shock']-.12)*30)-1,int((c['shock']+.32)*30)+2
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-i',D+'raw.mp4','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-filter_complex',f"[1:v]scale=1080:1920:flags=neighbor,setpts=PTS+{a}/30/TB[p];[0:v][p]overlay=eof_action=pass:enable='between(n,{a},{b-1})'[v]",'-map','[v]','-c:v','libx264','-crf','14','-preset','veryfast','-tune','animation','-pix_fmt','yuv420p',D+'raw2.mp4'],stdin=subprocess.PIPE)
for i in range(a,b):p.stdin.write(frame(i/30).tobytes())
p.stdin.close();print(p.wait(),a,b)
