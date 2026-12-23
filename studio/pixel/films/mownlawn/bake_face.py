"""her close up (cobalt scarf, pearl top), and the see-through clothed figure with real organs"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
import re,time
src=open('/home/claude/px/vid/pe/bake_person.py').read().split("if __name__")[0]
src=re.sub(r"HJ=hx\('.*?'\)","HJ=hx('060a2a 0c1446 142268 1c348c 284ab0 3c66ce 5a86e2 82a8f0 aecaf8 d8e6fd ffffff')",src);src=re.sub(r"GN=hx\('.*?'\)","GN=hx('1c2440 333e60 505c82 727ea2 949fbe b2bbd4 ccd3e4 e0e5f0 f0f3f9 fbfcff ffffff')",src);src=re.sub(r"geope.TUc=hx\('.*?'\)","geope.TUc=hx('04061c 080e34 0e184e 16266a 223888 324ea2 4868ba 6886ce 92aae0 c2d0f0 eef2fc')",src)
SK_="x";src=src.replace("'skin','skin',B(tuck)","SK_,'skin',B(tuck)");exec(src)
SK_=hx('2e100c 50221a 78402c 9a5a3e b87856 d2966e e6b48c f2ceaa fae2c8 fff2e2 ffffff')
sys.path.insert(0,'/home/claude/px/vid/mownlawn');from facepe_m import paint
A_='/home/claude/px/vid/mownlawn/a/';HERE='/home/claude/px/vid/mownlawn/'
def shape(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+.02*w)-.006;v[:,1]+=-.03*(v[:,1]-.752)*w*(v[:,1]<.752)
    return v
O_={}
d=fix(sprite([('skinf','.',SK_,'skin'),('hijab','.',HJ,'x'),(D+'tunic.glb','.',GN,'skin',drape)],300,520,ext=.42,cen=(-.004,.672,0),yaw=9,pitch=2,aon=14,deform=lambda v,n:shape(hijab(v,n),n)))
O_['face']=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32));print(time.time()-t,flush=True)
kw=dict(w=300,h=520,ext=1.12,cen=(0,.40,0),yaw=0,pitch=0)
b=body(0,0,0,aon=10,aol=.06,**kw);O_['body']=(b['im'],b['m'],b['pid']);print(time.time()-t,flush=True)
low=lambda v:np.stack([v[:,0],v[:,1]*.935,v[:,2]],1)        # shared male organ frame -> her smaller frame
def org(L):r=sprite([(f,x,p,s,low) for f,x,p,s in L],aon=12,**kw);return r['im'],r['m']
O_['belly']=org([('liver','.','liver','lobe'),('colon','.','colon','haustra'),('sbowel','.','gut','tube')]);O_['lungs']=org([('lung','.','lung','lung')]);O_['air']=org([('larynx','.','cart','cartilage'),('trachea','.','cart','tube')])
pickle.dump(O_,open(A_+'face.pkl','wb'));f=O_['face'];o=[dict(im=paint(f['im'],f['P'],f['face'],e,w,g,1.,0.,sm,0.,.15),m=f['m']) for e,w,g,sm in((.95,-.1,(0,0),1.),(.8,.9,(.2,-.1),.0),(1.,1.2,(-.25,0),-.2))]
a=O_['body'][0].copy()
for k in('lungs','belly','air'):q,m=O_[k];a[m]=q[m]
o.append(dict(im=a,m=O_['body'][1]));show(o,HERE+'t/f.png',k=1.4,bg=(70,60,90));print(time.time()-t)
