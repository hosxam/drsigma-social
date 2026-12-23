"""real heart mesh of the kit, seen from the left front; the arch is lifted a little because a newborn's duct is as wide and long as this"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ
D_='/home/claude/px/vid/closingpipe/'
BV='/home/claude/px/mesh/bv.glb';H2='/home/claude/px/mesh/h2.glb'
RED_=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6 ffffff');PUR=hx('160a28 2a1546 402468 5a388a 7650a6 926ebe ae90d2 c8b2e2 dfd0f0 f2eafa ffffff')
MYO=hx('2a0810 520e18 7e1a22 a62c2e c44640 da6a58 ea9078 f6b69c fdd8c2 ffeee0 ffffff');ATR=hx('260814 48121e 70222e 963a42 b4585c cc7c78 e0a096 f0c4b6 fae0d4 fff2ea ffffff')
def smooth(a,b,x):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
LIFT=.013
def warp(v,n):
    v=v.copy()
    if re.search('aort|subclav|carotid|brachioceph|superior_vena',n):
        k=smooth(.520,.560,v[:,1])
        if 'descending_aorta' in n:k=smooth(.44,.545,v[:,1])
        v[:,1]+=LIFT*k
    return v
def beatwarp(ph):
    s=math.sin(math.pi*np.clip(ph/.55,0,1))**1.3
    def f(v,n):
        v=warp(v,n)
        if re.search('ventric|septum|coronary|cardiac|marginal|diagonal|descending_artery|descending_branch|oblique|posterior_vein',n):
            w=smooth(.522,.47,v[:,1])*s;c=np.array([.034,.470,.045]);v=v+(c-v)*np.array([.10,.045,.10])*w[:,None]
        return v
    return f
import math
LAY=[(H2,'left_ventricle|septum|right_ventricle',MYO,'lobe'),(H2,'cardiac_atrium',ATR,'lobe'),(BV,'superior_vena_cava|brachiocephalic_vein_R|inferior_vena_cava_a','vein','smooth'),(BV,'pulmonary_trunk|pulmonary_artery',PUR,'smooth'),(BV,'ascending_aorta|aortic_arch|descending_aorta_a|subclavian_artery|common_carotid|brachiocephalic_artery',RED_,'smooth'),(BV,'coronary_artery|descending_artery|marginal|diagonal','inflamed','smooth'),(BV,'cardiac_vein|coronary_sinus|posterior_vein|oblique','vein','smooth'),(BV,'pulmonary_vein','colon','smooth')]
YAW,PIT=-60,10
SC=.912;DX,DY=14,-30;S_=520/.155*SC
_R=nview(YAW,PIT)
def cen_():c=np.array([.012,.532,.0]);return c-DX/S_*_R[0]+DY/S_*_R[1]
def Q(x,y):return ((np.asarray(x,float)-150)*SC+150+DX,(np.asarray(y,float)-260)*SC+260+DY)   # old test pixels -> canvas pixels
