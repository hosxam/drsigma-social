"""faces (two mothers), a fingertip for the seed"""
import sys;sys.path.insert(0,'/home/claude/px/vid/tabletfortwo')
import geope
from geope import *
from facepe import paint
import math,time;t0=time.time();A_='/home/claude/px/vid/tabletfortwo/a/'
CO=hx('300a10 541420 7c2430 a63a40 cc584e e67a62 f59c7c fcbc9c fed8be fff0e2 ffffff');SG=hx('0c1c1c 16302e 224842 326258 467c6c 609684 7eb09c 9ec8b4 c0dece e0f0e4 f8fcf6')
PM=hx('140a22 241238 381c52 4e2a6c 663c86 8052a0 9a6cb8 b68ace d0ace2 e8d0f2 f8ecfc');BT=hx('4a2c10 704818 986a26 be8c38 dcac50 f0c86c fadc8e feeab0 fff4d0 fffbea ffffff')
UNA=hx('1a0a10 341420 542030 743040 924452 ac5c64 c47a7c d89c98 e8bebA f4dcd8 fcf2f0'.lower());UNB=hx('0c0818 180e2a 281842 38245a 4a3270 5e4488 765ca0 9078b6 ac98cc cabce0 e8e0f2')
SKA=hx('3c1a14 5e2e22 844a36 a86850 c68a6c dca688 ecc0a2 f6d4ba fce6d2 fff4e8 ffffff');SKB=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
def face(sk,hj,tu,un,k,yaw):
    geope.TUc=un;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],300,520,ext=.42,cen=(-.004,.672,0),yaw=yaw,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),k,n)));return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),kx=k)
def finger():
    """right index finger held up, soft side to us"""
    m,I=hand({2:(2,6,4),3:(62,88,50),4:(66,90,50),5:(70,88,50),1:(-8,30,40)},{2:2,3:1,4:-2,5:-4,1:0});n=I['n'];u=I['u'];R0=np.stack([np.cross(u,-n),u,-n]);best=None
    for s in(1,-1):
        R0=np.stack([np.cross(u,s*n),u,s*n]);R0/=np.linalg.norm(R0,axis=1,keepdims=True);v=(np.asarray(m.vertices)-I['wr'])@R0.T;q=trimesh.Trimesh(v,m.faces,process=False)
        if q.volume<0:q.invert()
        q.export(D+'fing.glb');O._C.pop(D+'fing.glb',None);t=v[v[:,1].argmax()];o=sprite([(D+'fing.glb','.',SKA,'skin')],300,520,ext=.86,cen=(t[0]+.02,t[1]-.30,0),yaw=0,pitch=0,aon=18,aol=.12,edge=.0045);yield dict(im=o['im'],m=o['m'],tip=(150-.02*260,260-.72*260))
if __name__=='__main__':
    o=dict(A=face(SKA,CO,SG,UNA,.97,-6),B=face(SKB,PM,BT,UNB,1.04,7));f=list(finger());o['f']=f;pickle.dump(o,open(A_+'ppl.pkl','wb'));print(time.time()-t0)
    show([dict(im=paint(q['im'],q['P'],q['face'],.92,0,(0,0),1,0,.7,0,.12),m=q['m']) for q in(o['A'],o['B'])]+f,'/home/claude/px/vid/tabletfortwo/t/ppl.png',k=1.6,bg=(150,200,190))
