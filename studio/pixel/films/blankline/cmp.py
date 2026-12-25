import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/blankline']
import importlib.util as U,numpy as np,subprocess
s=U.spec_from_file_location('film_bl','/home/claude/px/vid/blankline/film.py');F=U.module_from_spec(s);s.loader.exec_module(F)
from PIL import Image
D='/home/claude/px/vid/blankline/';o=[]
for i in map(int,sys.argv[1:]):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(i/30-.01 if i else 0),'-i',D+'raw.mp4','-frames:v','1','-vf','scale=270:480:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
    f=np.frombuffer(b,np.uint8).reshape(480,270,3);g=np.asarray(F.frame(i/30))
    print(i,round(i/30,2),g.dtype,round(float(np.abs(f.astype(int)-g.astype(int)).mean()),2),flush=True);o.append(np.concatenate([f,g.astype(np.uint8)],0))
Image.fromarray(np.concatenate(o,1)).save(D+'t/cmp.png')
