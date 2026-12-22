from house import *
t0=time.time();M_=model();o={}
def sky_(cam):
    Y,X=np.mgrid[0:520,0:300].astype(float);v=np.clip(.92-.0021*Y+.08*vn(np.stack([X/60.,Y/22.,0*X],-1),1.,3),0,.99);s=hx('0a0c26 10163a 182252 22326c 304886 4462a0');im=s[::-1][np.clip((v*6*0+(1-v)*6+BBt(520,300)*.9).astype(int),0,5)[...]].copy() if 0 else s[np.clip(((Y/520)*5.2+.5*vn(np.stack([X/60.,Y/22.,0*X],-1),1.,3)+BBt(520,300)*.9).astype(int),0,5)]
    r=np.random.default_rng(3)
    for i in range(90):x,y=int(r.integers(300)),int(r.integers(330));im[y,x]=(236,242,255) if i%3 else (150,170,220)
    d=np.hypot(X-52,Y-118);im[(d<44)&(BBt(520,300)<.0-.35*(d-22)/22)]+=22;im[d<20]=(248,244,218);im[np.hypot(X-60,Y-112)<17]=s[1];return np.clip(im,0,255).astype(np.uint8)
only=sys.argv[1:]
for n,cam in(('house',CH),('kit',CK),('fire',CF),('land',CA)):
    if only and n not in only:continue
    d=render([q for q in M_ if n!='land' or q[4]!='grass'],cam,aon=16,aol=.35,edge=.035 if cam['ppm']<120 else .02,pls=PLH);g=1/(1+(np.linalg.norm(d['X']-LAH,axis=-1)/.95)**2);d['PL'][1]=(d['PL'][1]*1.15+.42*g*(.35+.65*d['ac'])*d['m']);d['PL'].append(0*d['v']);L=lights(d,amb=(.40,.46,.66),moon=(.34,.46,.60),gm=1.4,gr=1.35);s=sky_(cam);k=~d['m'];L['n'][k]=s[k];L['r'][k]=0
    nm=np.array(d['names']+['']);p=nm[d['pid']];k=p=='wsky';L['n'][k]=(40,66,130);L['r'][k]=0
    L['al']=np.char.startswith(p,'al_');L['pt']=dict(al=tuple(float(a) for a in proj(cam,ALH+np.array([0,-.05,0]))[:2]),wins=[tuple(float(a) for a in proj(cam,np.array(q))[:2]) for q in((-.62,G1+.70,D0),(.86,G1+.76,D0),(0,G1+.62,D0))]);L.pop('names');L.pop('z');o[n]=L;print(n,round(time.time()-t0,1),L['pt'],flush=True)
f=A_+'house.pkl'
if only and os.path.exists(f):q=pickle.load(open(f,'rb'));q.update(o);o=q
pickle.dump(o,open(f,'wb'))
cv2.imwrite('/tmp/sm/house.png',np.concatenate([np.clip(np.concatenate([L['n'],L['n']*.5+L['r']],1),0,255) for L in o.values()],1).astype(np.uint8)[...,::-1])
