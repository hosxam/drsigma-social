"""her: sea-green scarf, plum dress, tired. Face close-up and half body"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
LV="hx('04201e 08322e 0e4a42 16665a 228474 36a28e 58beA8 86d6c0 b4e8d6 dcf6ea ffffff'.lower())";GR="hx('1a0a20 2c1234 42204c 5a2e64 743e7c 8e5494 a870ac c294c4 dabadc eedcf0 ffffff')"
src=re.sub(r"HJ=hx\('.*?'\)","HJ="+LV,src);src=re.sub(r"GN=hx\('.*?'\)","GN="+GR,src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('041c1e 082c2c 0e403c 165650 206e64 34887a 54a494 7ebcac aad4c6 d2eae0 f4fcf8')",src)
src=src.replace("TR=GN","TR=hx('14101e 221c30 342c46 48405e 5e5676 766e8e 9088a6 aca6be c8c4d6 e4e2ec ffffff')")
src=src.replace("'skin','skin',B(tuck)","SK_,'skin',B(tuck)")
SK_="x"
exec(src)
SK_=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
sys.path.insert(0,'/home/claude/px/vid/quietbeat');from facepe_b import paint
def headp(d,nd,sets):
    q=np.array([[0,.75,0],[.05,.75,0],[0,.80,0],[0,.75,.05]]);f=bend(nod(q,nd),0,0);A=np.stack([(f[i]-f[0])/.05 for i in(1,2,3)]);P=(d['P']-f[0])@np.linalg.inv(A)+q[0];d['P']=P;d=fix(d,d['names'][0]);d['face']&=(P[...,1]>.655)&(np.hypot(P[...,0]+.004,(P[...,1]-.752)*.8)<.075);b=d['im'].copy();d['ims']=[paint(b,P,d['face'],**k) for k in sets];d['P2']=P;return d
A_='/home/claude/px/vid/quietbeat/a/'
SETS=[dict(o=.50,worry=.75,tired=1.),dict(o=.1,worry=.7,tired=1.),dict(o=.88,worry=0,smile=.45,tired=.4),dict(o=.80,worry=1.,tired=.8,gaze=(-.2,-.15))]
def cheek(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+.05*w)-.006
    return v
if __name__=='__main__':
    t=time.time();O={}
    d=fix(sprite([('skinf','.',SK_,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.665,0),yaw=6,pitch=0,aon=14,deform=lambda v,n:cheek(hijab(v,n),n)));O['face']=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));print(time.time()-t,flush=True)
    for n,yaw,nd in(('L',-26,5),('F',4,7)):
        b=headp(body(0,0,nd,w=300,h=520,ext=1.16,cen=(0,.34,0),yaw=yaw,aol=.06,aon=14),nd,SETS);O[n]=[(x,b['m']) for x in b['ims']];O[n+'P']=b['P2'].astype(np.float32);print(time.time()-t,flush=True)
    pickle.dump(O,open(A_+'her.pkl','wb'));f=O['face'];show([dict(im=paint(f['im'],f['P'],f['face'],**k),m=f['m']) for k in(SETS[0],SETS[2])]+[dict(im=O[n][0][0],m=O[n][0][1]) for n in 'LF'],'/home/claude/px/vid/quietbeat/t/her.png',k=1.6,bg=(226,170,140))
