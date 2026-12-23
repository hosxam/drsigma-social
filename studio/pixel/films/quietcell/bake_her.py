"""her: lavender scarf, garnet dress, smiling"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
LV="hx('1a1236 2e2256 463878 5f509a 7a6cb6 968ace b2a8e0 cac4ee e0dcf8 f2f0fe ffffff')";GR="hx('1e0412 3c081e 60102c 861c3a aa2e46 c84a54 de6e68 ee9880 fac4a6 ffe6d2 ffffff')"
src=re.sub(r"HJ=hx\('.*?'\)","HJ="+LV,src);src=re.sub(r"GN=hx\('.*?'\)","GN="+GR,src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('0e0a24 1a1438 2a2052 3c306c 504286 66589e 8072b4 9c90c8 b8b0dc d6d2ee f0eefa')",src)
src=src.replace("TR=GN","TR=hx('14101e 221c30 342c46 48405e 5e5676 766e8e 9088a6 aca6be c8c4d6 e4e2ec ffffff')")
exec(src)
from facepe import paint
def headp(d,nd,eye,worry,gaze,smile):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),0,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];bod=d['P'];d['P']=P;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);b=d['im'].copy();d['ims']=[paint(b,P,d['face'],e,worry,gaze,1.,0.,smile,0.,.15) for e in(eye,.1)];d['P']=bod;return d
A_='/home/claude/px/vid/quietcell/a/'
if __name__=='__main__':
    t=time.time();O={}
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.685,0),yaw=-7,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,0,n),n)));O['face']=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));print(time.time()-t,flush=True)
    for n,yaw in(('L',28),('R',-30)):
        b=headp(body(0,0,0,w=300,h=520,ext=1.16,cen=(0,.34,0),yaw=yaw,aol=.06,aon=14),0,.88,0.,(0,0),.95);O[n]=[(x,b['m']) for x in b['ims']];print(time.time()-t,flush=True)
    pickle.dump(O,open(A_+'her.pkl','wb'));f=O['face'];show([dict(im=paint(f['im'],f['P'],f['face'],.92,0,(0,0),1.,0.,1.,0.,.15),m=f['m'])]+[dict(im=O[n][0][0],m=O[n][0][1]) for n in 'LR'],'/home/claude/px/vid/quietcell/t/her.png',k=1.6,bg=(210,180,140))
