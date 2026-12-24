"""big hands for the view over the sheet + the glowing baby seen through it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from bk_h2 import one,SOFT,HERE
import pickle
O={('L',r):one(SOFT,1,r,56,38) for r in(-60,-45,-30,-15,0,15)};O.update({('R',r):one(SOFT,-1,r,56,38) for r in(-15,0,15,30,45,60,75)})
pickle.dump(O,open(HERE+'a/bh.pkl','wb'))
