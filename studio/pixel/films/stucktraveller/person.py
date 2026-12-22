"""the woman: same body kit as the pe film, her own clothes. emerald scarf, saffron dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import types,re
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
src=re.sub(r"HJ=hx\('.*?'\)","HJ=hx('04161a 08262a 0c3a3c 125050 1a6a66 26847c 3a9e92 5cb8a8 88d0c0 b8e6da e8faf4')",src)
src=re.sub(r"GN=hx\('.*?'\)","GN=hx('3a1a10 5c2c16 82421c a85c24 c87830 de9440 eeb058 f8ca7c fce0a8 fff0d0 ffffff')",src)
src=src.replace("TR=GN","TR=hx('1c1420 2e2234 44344c 5c4866 745e7e 8e7896 a894ae c2b0c6 dacede eee6f0 ffffff')").replace("geope.TUc=hx('14060e 220c18 361424 4c1e32 642a42 7e3a52 964e64 b06a7c c88c98 dcb0b6 f0d8d8')","geope.TUc=hx('021014 061c20 0a2c30 103e40 185250 226662 307c74 48948a 6cb0a2 9accbe d0ece2')")
exec(src)
_arms=arms
FK=[0.]
def arms(v):
    """her left hand goes to the lower belly on that side"""
    y=v[:,1];b=np.interp(y,[-.1,0,.1,.3,.45,.5],[.345,.305,.265,.200,.175,.17]);w=np.clip((v[:,0]-b)/.018,0,1)*(y<.5);o=_arms(v)
    if FK[0]<=0:return o
    e=np.array([.232,.315,-.075]);k=w*np.clip((.36-o[:,1])/.09,0,1);q=(o-e);u=np.array([-.60,-.62,.50]);u/=np.linalg.norm(u);d0=np.array([.05,-1,.05]);d0/=np.linalg.norm(d0);u=d0*(1-FK[0])+u*FK[0];u/=np.linalg.norm(u);ax=np.cross(d0,u);sn=np.linalg.norm(ax);ax/=sn+1e-9;an=np.arctan2(sn,d0@u);a=(an*k)[:,None]
    r=q*np.cos(a)+np.cross(np.broadcast_to(ax,q.shape),q)*np.sin(a)+ax*(q@ax)[:,None]*(1-np.cos(a));return e+r
sys.path.insert(0,'/home/claude/px/vid/pe')
from facepe import paint
def headfix(d,psi,nd,eye,worry,gaze=(0,0),pale=0.):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),psi,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];bod=d['P'];d['P']=P;k0=d['pid']==0;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);d['im']=paint(d['im'],P,d['face'],eye,worry,gaze,pale=pale);d['P']=bod;return d
A_='/home/claude/px/vid/stucktraveller/a/'
if __name__=='__main__':
    t=time.time();a=sys.argv[1:];sm='show' in a
    if 'face' in a:
        o=[]
        for q in(0,.5):
            d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.40,cen=(-.004,.680,0),yaw=10,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,q,n),n)));o.append(dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32)));print(time.time()-t,flush=True)
        pickle.dump(o,open(A_+'face.pkl','wb'));show([dict(im=x['im'],m=x['m']) for x in o],'/tmp/st/face.png',k=1.5)
    if 'body' in a:
        o=[]
        for i in range(6):
            q=i/5;FK[0]=min(1,q*1.35);d=headfix(body(20*q,0,8*q,w=300,h=520,ext=1.10,cen=(.01,.36,0),yaw=22,aol=.06,aon=14),20*q,8*q,1-.45*q,.2+1.0*q);o.append((d['im'],d['m'],[float(x) for x in d['pix'](bend(np.array([[.062,.06,.085]]),20*q,0)[0])]));print(time.time()-t,flush=True)
        FK[0]=0
        l=body(3,0,0,w=300,h=300,ext=1.72,cen=(0,.0,.0),yaw=62,roll=90,aol=.08,aon=14);pickle.dump(dict(st=o,lie=(l['im'],l['m'])),open(A_+'body.pkl','wb'));show([dict(im=x[0],m=x[1]) for x in(o[0],o[5])]+[l],'/tmp/st/body.png',k=1.5)
