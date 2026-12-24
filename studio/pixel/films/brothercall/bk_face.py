"""two close faces: nurse (white scarf, sky scrub) and patient (rose scarf, lavender dress); jaw 0..1; plus tilts for a nod"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brothercall')
from geope import *
import geope,time
T='test' in sys.argv;t0=time.time();BR='/home/claude/px/vid/brothercall/'
ex=open('/home/claude/px/vid/turnedpage/bake_face.py').read();exec(ex[ex.index('def jaw('):ex.index("if __name__")])
def nod(v,deg):
    y=v[:,1];w=np.clip((y-.60)/.10,0,1);a=np.radians(deg)*w;dy,dz=v[:,1]-.64,v[:,2]+.05;o=v.copy();o[:,1]=.64+dy*np.cos(a)-dz*np.sin(a);o[:,2]=-.05+dy*np.sin(a)+dz*np.cos(a);return o
def tone(p,m):return np.clip(p.astype(float)*np.array(m),0,255).astype(np.uint8)
WHOF=dict(N=dict(hj='6a7088 8a90a6 a8aec0 c0c6d4 d4d9e4 e4e8f0 f0f3f8 fafbfe ffffff ffffff ffffff',tu='14304e 1e4a72 2c6694 4080b2 5a9aca 7ab4dc 9ccaea badcf4 d6ebfa eef7fe ffffff',dr='0a2038 123458 1c4a78 2a6298 3c7cb4 5698ca 78b4de 9ccdec c0e2f6 e0f2fc ffffff',sk=(1.,.98,.96),yaw=10),
 P=dict(hj='32061e 540e34 7a1a4c a02c62 c0447a d86492 e888aa f4aac2 fac8d8 fde2ea fff4f8',tu='2c0418 4a0a2a 6c143e 8c2454 aa3a6c c45886 d87ca0 e8a0ba f4c2d2 fadee6 fff2f6',dr='1a1030 2e1e50 443070 5c4690 7660ae 907cc6 aa9ad8 c4b8e6 dcd4f2 f0ecfa ffffff',sk=(.86,.76,.70),yaw=-12))
def face(w,q,nd=0):
    c=WHOF[w];geope.TUc=hx(c['tu']);sk=tone(P_['skin'],c['sk']);g=lambda v,n='':nod(v,nd)
    return fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hx(c['hj']),'x'),(D+'tunic.glb','.',hx(c['dr']),'skin',lambda v:nod(drape(v),nd))],300,520,ext=.36,cen=(-.004,.690,0),yaw=c['yaw'],pitch=0,aon=4 if T else 16,deform=lambda v,n:nod(hijab(jaw(v,q,n),n),nd)))
import facepe as FP
def P0(d,nd):
    """rest coords of the head for painting: undo the nod"""
    P=d['P'].astype(float);a=np.radians(-nd);y,z=P[...,1]-.64,P[...,2]+.05;w=np.clip((P[...,1]-.60)/.10,0,1);a=a*w;o=P.copy();o[...,1]=.64+y*np.cos(a)-z*np.sin(a);o[...,2]=-.05+y*np.sin(a)+z*np.cos(a);return o.astype(np.float32)
if __name__=='__main__':
    o={}
    for w in 'NP':
        o[w]=[]
        for q,nd in ([(0,0),(.6,0)] if T else [(0,0),(.35,0),(.7,0),(1.,0)]+([(0,3),(0,6),(0,9),(0,12)] if w=='P' else [])):d=face(w,q,nd);o[w].append(dict(im=d['im'],m=d['m'],face=d['face'],P=P0(d,nd)));print(w,q,nd,round(time.time()-t0,1),flush=True)
    pickle.dump(o,open(D+'face%s.pkl'%('_t' if T else ''),'wb'),4)
    L=[FP.paint(f['im'],f['P'],f['face'],o=1.,smile=s,worry=wr) for f,s,wr in((o['N'][0],0,0),(o['N'][1],.8,0),(o['P'][0],0,.6),(o['P'][-1],0,0))]
    import cv2;cv2.imwrite(BR+'t/face.png',np.concatenate(L,1)[...,::-1])
