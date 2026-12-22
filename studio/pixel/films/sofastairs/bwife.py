"""his wife: plum scarf, sage dress, stands by the stairs and listens"""
import re,time,sys
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
import os;sys.path.insert(0,'/home/claude/px/vid/pe')
HJc="hx('1a0a24 2e143c 442258 5c3276 764694 9060ae a87ec4 c09ed8 d8c0e8 ece0f4 ffffff')";GNc="hx('0c2016 183424 284c36 3c664a 548262 709c7c 8eb498 aecab4 cadecc e4f0e4 ffffff')"
src=re.sub(r"HJ=hx\('.*?'\)","HJ="+HJc,src);src=re.sub(r"GN=hx\('.*?'\)","GN="+GNc,src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('14061c 240e30 381a48 4e2a60 663e78 805890 9a76a6 b496bc ceb6d2 e4d6e6 f6f0f6')",src)
exec(src)
from facepe import paint
def skirt():
    n=120;th=np.linspace(0,2*np.pi,n,endpoint=False);V=[];F=[];ys=np.linspace(.16,-.795,60)
    for y in ys:
        k=np.clip((-.06-y)/.735,0,1);f=1+(.02+.055*k)*np.sin(th*11+2*np.sin(th*2))+.02*k*np.sin(th*23);V.append(np.stack([(.120+.125*k**.9)*np.sin(th)*f,np.full(n,y),-.035+(.085+.120*k**.9)*np.cos(th)*f],1))
    for j in range(len(ys)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,a+n,b],[b,a+n,b+n]]
    return trimesh.Trimesh(np.concatenate(V),np.array(F),process=False)
O._C['skirt']=[('skirt',skirt())]
def body(psi,phi,nd=0,**k):
    B=lambda f:(lambda v:bend(nod(arms(f(v)),nd),psi,phi));H_=lambda v,n:bend(nod(arms(hijab(v,n)),nd),psi,phi) if n=='hijab' else v
    return sprite([(D+'skinp.glb','.','skin','skin',B(tuck)),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',B(drape)),('skirt','.',HJ,'skin')],deform=H_,**k)
def headp(d,nd,eye,worry,smile,mouth=0.):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),0,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];bod=d['P'];d['P']=P;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);d['im']=paint(d['im'],P,d['face'],eye,worry,(0,0),1.,0.,smile,0.,.2);d['P']=bod;return d
t=time.time();B=[]
for nd,ey,wo in((6,.9,.6),(11,.8,.8),(9,.08,.6)):
    b=headp(body(0,0,nd,w=200,h=400,ext=400/204.,cen=(0,.0,0),yaw=-46,pitch=11,aol=.06,aon=14),nd,ey,wo,0.);B.append(dict(im=b['im'],m=b['m']));print(time.time()-t,flush=True)
pickle.dump(B,open('/home/claude/px/vid/sofastairs/a/wife.pkl','wb'));show(B,'/home/claude/px/vid/sofastairs/tmp/wife.png',k=2,bg=(190,110,80))
