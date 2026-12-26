import sys,pickle;sys.path[:0]=['/home/claude/px/vid/nightbiscuit','/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
V='/home/claude/px/vid/';pk=lambda n:pickle.load(open(V+n+'.pkl','rb'))
o=[]
def add(a,m=None):
    a=np.asarray(a)[...,:3].astype(np.uint8).copy()
    if m is not None:a[~(np.asarray(m)>0)]=(60,90,80)
    b=np.zeros((520,300,3),np.uint8);h,w=min(520,a.shape[0]),min(300,a.shape[1]);b[:h,:w]=a[:h,:w];o.append(b)
s=pk('stone/a/scan');add(s[0]['im'],s[0]['m']);add(s[9]['im'],s[9]['m'])
l=pk('smokealarm/a/lie');add(l[0]['n']);add(l[0]['l'],l[0]['man'])
c=pk('coveredexit/a/room');add(c['wall']);add(c['bed'][0][0] if not isinstance(c['bed'][0],dict) else c['wall'])
h=pk('psacalendar/a/hand');add(h['pinch']['im'],h['pinch']['m']);add(h['push']['im'],h['push']['m'])
import scen as NB
add(NB.BUST.draw(open=(1,1),worry=.9)[:520,40:340],NB.BUST.m[:520,40:340])
cv2.imwrite(V+'lowpuddle/t/ex3.png',np.hstack(o)[...,::-1]);print(NB.BUST.im.shape)
