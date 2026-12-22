"""the mother: ivory scarf, cobalt dress, seven months pregnant"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
IV="hx('3a2a34 5e4848 86695e ab8c78 c8ab92 dcc4aa ead8c0 f4e8d4 fbf4e6 fffaf2 ffffff')";CO="hx('080c2c 101a48 1a2c6a 26428e 365cae 4c78c8 6a96da 90b4e8 b8d0f2 dce8fa ffffff')"
src=re.sub(r"HJ=hx\('.*?'\)","HJ="+IV,src);src=re.sub(r"GN=hx\('.*?'\)","GN="+CO,src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('1c0c1c 30182c 48263e 623650 7c4a62 966076 ae7a8c c498a4 d8b6bc ead4d4 f8eeec')",src)
exec(src)
from facepe import paint
_d=drape
def drape(v,n=''):
    v=_d(v,n);x,y,z=v.T;g=.150*np.exp(-((x/.155)**2+(np.where(y>.17,(y-.17)/.125,(y-.17)/.17))**2)**1.25)*(z>-.06)*(np.abs(x)<.215);v[:,2]+=g;v[:,2]=np.maximum(v[:,2],-9);h=np.clip((.05-y)/.25,0,1)*(z>-.06)*(np.abs(x)<.2);v[:,2]+=.045*h;return v
A_='/home/claude/px/vid/twodates/a/'
def headp(d,nd,eye,worry,gaze,smile):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),0,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];bod=d['P'];d['P']=P;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);d['im']=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,smile,0.,.2);d['P']=bod;return d
if __name__=='__main__':
    t=time.time();A=sys.argv[1:];O={};test='test' in A
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',_d)],300,520,ext=.40,cen=(-.004,.690,0),yaw=-10,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,0,n),n)));O['face']=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));print(time.time()-t,flush=True)
    B=[]
    for nd,ey,wo,sm in([(4,.9,.35,.2)] if test else [(4,.9,.35,.1),(4,.08,.35,.1),(13,.62,.0,.9),(13,.08,.0,.9)]):
        b=headp(body(0,0,nd,w=300,h=520,ext=1.12,cen=(.0,.36,0),yaw=48,aol=.06,aon=14),nd,ey,wo,(0,0),sm);B.append((b['im'],b['m']));print(time.time()-t,flush=True)
    O['body']=B;f=O['face'];show([dict(im=paint(f['im'],f['P'],f['face'],.95,.35,(.3,0),1.,0.,.2,0.,.2),m=f['m'])]+[dict(im=x,m=m) for x,m in B],'/home/claude/px/vid/twodates/tmp/her.png',k=1.6,bg=(90,60,90))
    if not test:pickle.dump(O,open(A_+'her.pkl','wb'))
