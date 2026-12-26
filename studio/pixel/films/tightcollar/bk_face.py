"""the patient at night: ice-blue hijab, green gown; two colleagues for the call; the front of the neck alone for the inset"""
import geope,sys
from geope import *
from facepe import paint
import time;t0=time.time();A_='/home/claude/px/vid/tightcollar/a/';T_='/home/claude/px/vid/tightcollar/t/'
ICE=hx('141c34 24304e 3a4a6e 54688e 7288aa 92a8c4 b0c4d8 cadae8 e0ecf4 f0f8fc ffffff');PLUM=hx('1c0a24 301238 4a1e50 682e6a 844684 a0629c ba82b4 d0a4ca e4c6e0 f2e2f0 fcf6fc')
GWN=hx('06201e 0c3430 144c44 20685a 308470 4ca088 70baa0 98d0b8 bee4d0 dcf2e6 f4fcf8');TEAL=hx('04181e 082a34 10404c 1c5a66 2c7682 469298 68aeae 90c8c4 b8dfda daf1ec f4fcfa');NAVY=hx('080c24 101a3c 1a2a58 283e76 3a5694 5472b0 7490c8 98b0dc bccef0 dae6f8 f4f8fe')
ROSE=hx('240a18 401228 601e3c 822e52 a2446a be6082 d4829a e6a6b4 f2c8d0 fae4e6 fff8f8');SCR=hx('0a1c3c 122e5a 1e447a 2e5e9a 467cb6 649acc 88b6de aed0ec d0e4f6 e8f4fc ffffff')
SK=hx('260c12 461a1c 6c2c22 924636 b2644a cc845e deA47c ecc09a f6d8b8 fdecd6 ffffff');SKL=hx('301216 54221e 803828 a85640 c67658 de9672 eeb48e f8cca8 fee0c4 fff2e0 ffffff');SKD=hx('1a0a0c 30140f 4e2318 6e3726 8e4f36 aa6a4a c28862 d6a680 e8c4a2 f6e0c8 ffffff')
def jaw(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.03*w)-.006
    return v
def face(yaw=-3,hj=ICE,gw=GWN,un=PLUM,sk=SK,wid=1.,w=300,h=520,ext=.46,cen=(-.004,.655,0),aon=16,edge=.0045):
    geope.TUc=un;geope.WID=wid;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',gw,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=0,aon=aon,edge=edge,deform=lambda v,n:jaw(hijab(v,n),n)))
    P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.97-.006;return dict(im=d['im'],m=d['m'],face=d['face'],pid=d['pid'].astype(np.int8),P=P.astype(np.float32))
def swell(q):
    def f(v,n):
        v=np.array(v,float);x,y,z=v.T;g=np.exp(-((x+.004)/.050)**4-((y-.606)/.034)**2)*np.clip((z+.045)/.04,0,1);v[:,2]+=.017*q*g;v[:,0]+=(x+.004)*.16*q*np.exp(-((y-.606)/.036)**2)*np.clip((z+.06)/.05,0,1);return v
    return f
if __name__=='__main__':
    PT=-24
    T='test' in sys.argv;a=5 if T else 18
    if 'doc' in sys.argv:
        o=pickle.load(open(A_+'face.pkl','rb'));o['doc']=[face(0,ROSE,SCR,NAVY,SKD,1.03,150,150,.32,(-.004,.725,0),a,.016),face(0,TEAL,TEAL,NAVY,SKL,.98,150,150,.32,(-.004,.725,0),a,.016)];pickle.dump(o,open(A_+'face.pkl','wb'));sys.exit()
    o=dict(F=face(aon=a),nk=[sprite([('skinf','.',SK,'skin')],300,300,ext=.135,cen=(-.004,.612,0),yaw=0,pitch=PT,gain=1.30,aon=a,deform=swell(q)) for q in((0,1) if T else np.linspace(0,1,7))])
    o['nk']=[{k:d[k] for k in('im','m')}|dict(P=d['P'].astype(np.float32)) for d in o['nk']]
    o['doc']=[face(0,ROSE,SCR,NAVY,SKD,1.03,150,150,.32,(-.004,.725,0),a,.016),face(0,TEAL,TEAL,NAVY,SKL,.98,150,150,.32,(-.004,.725,0),a,.016)]
    pickle.dump(o,open(A_+('face_t' if T else 'face')+'.pkl','wb'));print(time.time()-t0);I=[]
    for q in(o['F'],*o['doc']):
        x=paint(q['im'],q['P'],q['face'],.95,.7,(0,0),1,0,0,0,.1);x[~q['m']]=(40,50,90);I+=[np.pad(x,((0,520-len(x)),(0,0),(0,0)))]
    I+=[np.pad(q['im'],((0,220),(0,0),(0,0))) for q in(o['nk'][0],o['nk'][-1])];cv2.imwrite(T_+'face.png',np.concatenate(I,1)[...,::-1])
