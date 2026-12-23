"""her: sixty, ivory scarf, moss dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
LV="hx('3a2c28 5c4a40 80695a a08872 bca58a d2bea2 e2d2b8 eee2cc f6eedc fcf8ec ffffff')";GR="hx('0a140e 14241a 1e3828 2a4e36 3a6646 4e7e58 68966c 88b088 aecaa8 d4e4cc ffffff')"
src=re.sub(r"HJ=hx\('.*?'\)","HJ="+LV,src);src=re.sub(r"GN=hx\('.*?'\)","GN="+GR,src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('0c1810 16281c 22402c 30583c 40704e 548862 6ea07a 8eb896 b2d0b6 d6e6d6 f4faf2')",src)
src=src.replace("TR=GN","TR=hx('140e10 241a1c 382a2a 4e3c3a 66504a 80685e 9a8276 b49e90 ceBcac e4d8cc ffffff')")
exec(src)
sys.path.insert(0,'/home/claude/px/vid/onedrop');from facepe_o import paint
def headp(d,nd,eye,worry,gaze,smile):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),0,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];bod=d['P'];d['P']=P;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);b=d['im'].copy();d['ims']=[paint(b,P,d['face'],e,worry,gaze,1.,0.,smile,0.,.15) for e in(eye,.1)];d['P']=bod;return d
A_='/home/claude/px/vid/onedrop/a/'
if __name__=='__main__':
    t=time.time();O={}
    d=fix(sprite([('skinf','.','skin','skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.685,0),yaw=-7,pitch=0,aon=14,deform=lambda v,n:hijab(jaw(v,0,n),n)));O['face']=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));print(time.time()-t,flush=True)
    for n,yaw in(('L',28),('R',-30)):
        b=headp(body(0,0,0,w=300,h=520,ext=1.16,cen=(0,.34,0),yaw=yaw,aol=.06,aon=14),0,.88,0.,(0,0),.95);O[n]=[(x,b['m']) for x in b['ims']];print(time.time()-t,flush=True)
    pickle.dump(O,open(A_+'her.pkl','wb'));f=O['face'];show([dict(im=paint(f['im'],f['P'],f['face'],.92,0,(0,0),1.,0.,1.,0.,.15),m=f['m'])]+[dict(im=O[n][0][0],m=O[n][0][1]) for n in 'LR'],'/home/claude/px/vid/onedrop/t/her.png',k=1.6,bg=(210,180,140))
