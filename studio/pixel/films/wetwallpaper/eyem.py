"""his right eye, close: the shared eye painter without the scarf, older skin, grey brow"""
import sys;sys.path.insert(0,'/home/claude/px/vid/glaucoma')
import eyef as EF,pickle;sys.path.pop(0);sys.path.insert(0,"/home/claude/px/vid/wetwallpaper")
from sec import *
EF.HJ=EF.HJ
def skin():
    src=open(EF.__file__).read();a=src.index('def skin():');b=src.index('def Image_(im)');s=src[a:b];i=s.index('    # hijab');s=s[:i]+'    return im\n'
    s=s.replace("[(22,12,14),(38,22,22),(62,38,32)]","[(70,62,66),(128,120,124),(196,190,192)]").replace("for k in range(4):","for k in range(6):").replace("h-=1.0*np.exp","h-=1.9*np.exp").replace("h-=3.4*np.exp(-(d/7)**2)","h-=5.0*np.exp(-(d/6)**2)").replace("h-=1.3*np.exp","h-=2.6*np.exp")
    s=s.replace("SK_,.8)","SKM,.8)");g=dict(vars(EF),SKM=hx('32100e 501c18 74301f 945034 b06c48 c88760 dca07a ecbc98 f6d6b8 fcead4 ffffff'));exec(s,g);return g['skin']()
if __name__=='__main__':
    S=skin();O=EF.sclera();pickle.dump((S,O[0],O[1]),open(HERE+'a/eye.pkl','wb'))
