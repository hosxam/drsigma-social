"""her face from the front"""
import sys;sys.path.insert(0,'/home/claude/px/vid/burningtoes')
import geope
from geope import *
from facepe import paint
A_='/home/claude/px/vid/burningtoes/a/'
HJ_=hx('3a2430 5a3c44 7e5c5c a07e76 bea090 d6bca8 e8d4be f4e6d4 fcf4e8 ffffff ffffff');DR=hx('2a0418 480a2a 6c1240 901e54 b2306a cc4a80 e06a98 ee90b2 f8b8ce fee0ea ffffff');UN=hx('1a0a14 34182a 523044 704a5a 8e6872 aa8888 c4a8a0 dac8ba ece0d2 f8f2e8 ffffff')
SKW=hx('2a0e0c 48201a 6c3828 8e5038 ae6c4c c88862 dca47c ecc09c f6d8bc fceedc ffffff')
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
k=1.0;geope.TUc=UN;o={}
d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ_,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.42,cen=(-.004,.672,0),yaw=-5,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),k,n)));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),kx=k);pickle.dump(o,open(A_+'face.pkl','wb'))
show([dict(im=paint(o['im'],o['P'],o['face'],a,b,g,1,0,c,0,.12).astype(np.uint8),m=o['m']) for a,b,g,c in((1,.7,(0,0),0),(.9,1.,(0,-1),0),(1.,0,(0,0),.8))],'/home/claude/px/vid/burningtoes/t/face.png',k=1.6,bg=(30,40,80))
