import sys;sys.path[:0]=['/home/claude/px/vid/wetwallpaper']
from room import *
import inside as N,eyem
p=paper();im=p.copy();furniture(im);deco(im,.3);w=pickle.load(open(HERE+'a/wife.pkl','rb'));m=pickle.load(open(HERE+'a/man.pkl','rb'));S,O,_=pickle.load(open(HERE+'a/eye.pkl','rb'));e=eyem.EF.front(S,[O]*9)
T=[]
for s in(5,7,9,11,12):N.TREE=N.tree(s);N.WL=None;T.append(N.make_in())
cv2.imwrite(HERE+'t.png',np.concatenate([im,plaster(),w['im'],m['im'],e]+T,1)[...,::-1])
