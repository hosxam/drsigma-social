"""newborn chest+tummy film: path lengths from the real meshes (ribs, spine, lungs, heart, windpipe, liver), squashed to a baby's short wide chest; tube coiled high, air bubble in the stomach, bowel gas"""
from kit import *
from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
o=pickle.load(open('/home/claude/px/vid/loudfilm/a/xr.pkl','rb'));xr=o
yy,xx=np.mgrid[0:520,0:300].astype(float)
def wp(a):  # baby: chest shorter and wider, ribs flatter
    sx=150+(xx-150)/1.05;sy=143+(yy-120)/.80;return mc(a.astype(float),[sy,sx],order=1,mode='nearest')
q={k:wp(v) for k,v in xr.items()}
torso=1/(1+np.exp((np.abs(xx-150)-(104+14*np.exp(-((yy-330)/90)**2)-60*np.exp(-((yy-60)/38)**2)))/2.5))
sk=np.where(yy<520,.20*np.sqrt(np.clip(1-((xx-150)/125)**2,0,1)),0)*torso
lu=gf(np.minimum(np.maximum(0,gf(q['lu'],2.5)-np.minimum(gf(q['he'],2),.09)),.105),1.6);low=np.clip((yy-262)/30,0,1)
ARM=0
for g_ in(-1,1):
    d,u=polyd(xx,yy,bez([(150+g_*84,140),(150+g_*128,120),(150+g_*150,40)],30));ARM=ARM+.15*np.sqrt(np.clip(1-(d/27)**2,0,1))*(d<27)*(1-torso)+.07*np.sqrt(np.clip(1-(d/6.5)**2,0,1))*(d<6.5)
    d,u=polyd(xx,yy,bez([(150+g_*14,132),(150+g_*50,108),(150+g_*88,126)],30));ARM=ARM+.035*(d<3)
mu=sk-lu*.95-q['tr']*.8+.34*np.minimum(q['he'],.09)+.5*q['ao']+2.9*np.minimum(q['rib'],.014)+ARM+gf(np.minimum(q['vert'],.03),(1.2,0))*1.0+.16*np.minimum(q['li'],.2)*1.
bl=lambda cx,cy,rx,ry,p=2.,s=.07:1/(1+np.exp((((np.abs((xx-cx)/rx))**p+np.abs((yy-cy)/ry)**p)**(1/p)-1)/s))
mu0=mu.copy()
g=bl(196,298,33,23,2.3)*.9;r=np.random.default_rng(5);bw=np.zeros_like(mu)
for i in range(34):
    x=r.uniform(86,214);y=r.uniform(352,452);a=r.uniform(-1,1);w=r.uniform(9,15);c,s=math.cos(a),math.sin(a);u=(xx-x)*c+(yy-y)*s;v=-(xx-x)*s+(yy-y)*c;bw=np.maximum(bw,1/(1+np.exp((np.hypot(u/w,v/7.)-1)/.10))*r.uniform(.45,.8))
rim=lambda m:np.clip(gf(m,1.)-gf(m,3.5),0,1)
def film(mu,gas):
    a=mu-.115*g*gas-.055*bw*gas+.02*rim(g)*gas;v=1-np.exp(-6.*np.clip(a,0,1));b=(sk>.02)|(mu>.02);return a,v,b
_,v,b=film(mu0,1.);lo,hi=np.percentile(v[b],[1,99.3])
def dev(mu,gas):a,v,b=film(mu,gas);v=np.clip((v-lo)/(hi-lo),0,1)*b;v=v**1.35*.92+.04*b;return np.clip(v+(v-gf(v,2.))*.7,0,1)
v=dev(mu0,1.);rows=[120+(y-143)*.8 for y in(143,319)];print('lung rows',rows)
import sys
P=hx('01060a 04121a 0a2230 123648 1e5064 326e80 528f9c 7cb0b8 a6ccd0 cce4e4 eaf6f4 ffffff')
im=P[np.clip(np.floor(np.clip(v,0,.999)*12+np.tile(B8,(66,38))[:520,:300]*.9),0,11).astype(int)].astype(np.uint8)
pickle.dump(dict(im=im,v=v.astype('f4')),open('/home/claude/px/vid/blindpouch/a/xr.pkl','wb'));cv2.imwrite('/home/claude/px/vid/blindpouch/t/xr.png',cv2.resize(im[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
