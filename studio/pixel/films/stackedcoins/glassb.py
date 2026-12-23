from legskin import *
import organ
o=pickle.load(open(A_+'bones.pkl','rb'));CY=hx('0c3a4c 1a6478 2e8ea4 54b4c4 88d2dc b8e8ec dcf6f6 f4fefe ffffff')
BON=hx('241a1c 45343a 6b5450 937766 b99c80 d6bd9c ead8b8 f6ead2 fcf6e8 ffffff ffffff')
organ._C['skl']=[('skl',mhleg())];organ._C['ft']=[(k,m) for k,m in o['foot'].items()]
for n in('tib','fib','tibc'):organ._C[n]=[(n+k,m) for k,m in o[n].items()]
BL=[('ft','.',BON,'bone'),('tib','shaft|epi',BON,'bone'),('tib','disc',CY,'cartilage'),('fib','shaft|epi',BON,'bone'),('fib','disc',CY,'cartilage')]
def slim(d):
    n=d['names'];p=d['pid'];g=np.full(p.shape,0,np.uint8);nm=np.array([1 if 'disc' in q and q[0]=='t' else 2 if 'disc' in q else 3 if q=='tibshaft' else 4 if q=='tibepi' else 5 if q[:3]=='fib' else 6 for q in n]+[0]);return dict(im=d['im'],m=d['m'],k=nm[p].astype(np.uint8),view=d['view'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16))
out={}
for nm,kw in(('leg',dict(ext=.60,cen=(.226,-.625,.045),yaw=-38,pitch=8,w=300,h=520)),('ank',dict(ext=.27,cen=(.238,-.800,.0),yaw=-18,pitch=3,w=300,h=520)),('sec',dict(ext=.140,cen=(.2385,-.790,.0),yaw=0,pitch=0,w=300,h=520))):
    s=sprite([('skl','.','skin','skin')],aon=1,**kw);v=s['view'];nz=np.zeros(s['m'].shape)
    P=s['P'].astype(float);gy,gx=np.gradient(gf(np.where(s['m'],((P-v['c'])@v['R'].T)[...,2],0),1.5));k=v['s'];out[nm]=dict(skm=s['m'],fr=np.clip(np.hypot(gx,gy)*k*.45,0,1).astype(np.float16),view=v)
    if nm!='sec':out[nm]['b']=slim(sprite(BL,aon=20,aol=.03,**kw))
    else:
        out[nm]['back']=slim(sprite(BL[:1]+BL[3:],aon=20,aol=.03,**kw))
        for q in('shaft','disc','epi'):
            d=sprite([('tibc',q,CY if q=='disc' else BON,'bone')],aon=20,aol=.03,**kw);Q=d['P'];d2=slim(d);d2['cut']=d['m']&(np.abs(Q[...,2]-.004)<.0009);out[nm][q]=d2
pickle.dump(out,open(A_+'glass.pkl','wb'))
def pr(d,m):a=np.full(d['im'].shape,(13,17,25),np.uint8);a[m]=d['im'][m];return a
r=[]
for n in('leg','ank'):
    a=pr(out[n]['b'],out[n]['b']['m']);f=out[n]['fr'].astype(float)[...,None];r.append(np.clip(a+f*np.array([60,140,200])*.6,0,255).astype(np.uint8))
a=pr(out['sec']['back'],out['sec']['back']['m'])
for q in('shaft','disc','epi'):d=out['sec'][q];a[d['m']]=d['im'][d['m']];a[d['cut']]=(a[d['cut']]*.7).astype(np.uint8)
r.append(a);W2=pickle.load(open('/home/claude/px/vid/whitesand/a/ppE.pkl','rb'))
for k,d in W2.items():print(k,type(d),(list(d) if isinstance(d,dict) else len(d)))
L=pickle.load(open(A_+'ankle.pkl','rb'))
for x in(L['leg'],L['th'][1],L['spl']):r.append(np.where(x['m'][...,None],x['im'],90))
cv2.imwrite(D+'p.png',np.concatenate(r,1)[...,::-1].astype(np.uint8))
