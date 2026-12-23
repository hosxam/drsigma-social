from ik import *
G,M=arms(GP,MP);G.update(twL=100,twR=-100);M.update(twL=80,twR=-80)
U0=dict(GP,waist=(3,0,0),neck=(8,0,0))
for s_ in(1,-1):U0=solve(U0,s_,ptw(U0,(s_*.09,-.12,.10),'h_trou',1)+np.array([0,.03,0]),True,(-20,-6,-50,-35))
U0=dict(U0);U0.update(twL=100,twR=-100)
W1=arms(dict(GP,neck=(4,0,0)),MP)[0];W1.update(twL=100,twR=-100)
RC=camera(-6,11,150,(-.38,.02,-.3));CC=camera(-4,4,980,tuple(toworld(G,np.array([[0,7.0,.6]]))[0]+np.array([0,-.03,0])));HC=camera(22,3,1180,tuple(toworld(G,np.array([[0,6.95,.8]]))[0]+np.array([.012,-.015,0])));PC=camera(50,5,560,tuple(toworld(G,np.array([[0,6.6,.2]]))[0]+np.array([-.035,-.05,-.03])))
SUNK=dict(aon=18,aol=.25)
def go(parts,cam,f=None,mum=True,wor=.9,op=.85,mg=(.25,-.2),edge=None,hair=None,mj=0,face=True):
    d=render(parts,cam,edge=edge or (.02 if cam['ppm']<500 else .008),**SUNK)
    if mum:d=mface(d,op,wor,mg)
    if hair is not None:d['hairp']=hair
    if f is not None:
        d=paintk(d,**f)
        if cam['ppm']>500 and f.get('jaw',0)>.12:d=mouthin(d,f['jaw'])
    r=LT(d);r['im']=lamp(r['im'],d['X'],d['m']);r['ins']=d.get('ins');r.pop('A');r.pop('pid');r.pop('names');return r
def pk(r):q=pack(r);return q
def soft(a,k=1.):
    l=cv2.resize(cv2.resize(a,(60,104),interpolation=cv2.INTER_AREA),(300,520),interpolation=1).astype(float)*k;return (np.floor(l/18+(np.tile(B8,(66,38))[:520,:300,None]+.5)*.95)*18).clip(0,255).astype(np.uint8)
def corr():
    Y,X=np.mgrid[0:520,0:300];v=.72-.25*np.abs(X-45)/60-.10*(Y>330)+.06*vn(np.stack([X/40,Y/30,0*X],-1),1.,4)+.2*(np.abs(Y-330)<2);p=hx('0c2a34 14424c 1e5e66 32828a 58a8a8 92cec6 d2eee2');return p[np.clip(np.floor(np.clip(v,0,.99)*7+np.tile(B8,(66,38))[:520,:300]*.9),0,6).astype(int)].astype(np.uint8)
def rooms():
    o={}
    for n,c in(('R',RC),('M',MC)):r=go(room(),c,None,False);r['im'][~r['m']]=corr()[~r['m']];o[n]=dict(im=r['im'],z=r['z'],m=r['m'])
    for n,c in(('C',CC),('H',HC),('P',PC)):
        r=go(room()+mom(M),c,None,True);a=r['im']
        for y in range(520):
            k=np.flatnonzero(r['m'][y]);last=k[-1] if len(k) else 0
            if last<299:a[y,last-3:]=a[y,last-4]
        o[n]=dict(im=soft(a))
    # night outside the door hole : corridor
    dump('rooms',o)
F0=dict(cry=.08,lid=-.1,jaw=.32,gaze=(.05,0),red=.75)
def pairs():
    o={}
    for n,c in(('R',RC),('M',MC)):
        o[n]=[pk(go(mom(dict(M,neck=(16+a*.8,8-2*a,0)))+kid4(dict(G,waist=(32-a,0,0),neck=(-30+a,0,0)),**{k:v for k,v in dict(F0,lid=l,jaw=.12 if n=='R' else .32).items() if k in('cry','lid','jaw')}),c,dict(F0,lid=l,jaw=.12 if n=='R' else .32),op=.12 if l>.8 and n=='M' else .85)) for a,l in((0,-.1),(.8,-.1),(1.6,-.1),(1.,1.))]
    dump('pairs',o)
def close():
    o={};K_=lambda P,f,c,m=True:(lambda r:dict(pk(r),ins=r['ins'][r['m'].any(1)][:, :][:, r['m'].any(0)]))(go((mom(M) if m else [])+kid4(P,**{k:v for k,v in f.items() if k in('cry','lid','jaw')}),c,f,m))
    g=lambda a:dict(G,waist=(32-a,0,0),neck=(-30+a,0,0))
    o['C']=[K_(g(a),dict(F0,**k),CC) for a,k in((0,{}),(.7,{}),(1.4,{}),(.7,dict(lid=1.)),(0,dict(gaze=(-.2,.1))),(0,dict(cry=.34,lid=.2,jaw=.2)),(.8,dict(cry=.40,lid=.35,jaw=.25)))]
    o['H']=[K_(g(a),dict(F0,**k),HC,False) for a,k in((0,dict(jaw=.42,gaze=(.18,-.05))),(.7,dict(jaw=.42,gaze=(.18,-.05))),(1.4,dict(jaw=.42,gaze=(.18,-.05))),(.7,dict(jaw=.42,lid=1.)),(.5,dict(jaw=.42,gaze=(0,.05))))]
    dump('close',o)
def prof():
    o=[];f=dict(cry=.08,lid=-.1,jaw=0.,red=.75)
    P=[(mix(U0,W1,k),0.) for k in np.linspace(0,1,6)]+[(mix(W1,G,k),0.) for k in(.25,.5,.75,1)]+[(G,j) for j in(.12,.25,.40)]+[(dict(G,waist=(32-a,0,0),neck=(-30+a,0,0)),.40) for a in(.8,1.6)]
    for p,j in P:q=dict(f,jaw=j);r=go(mom(M)+kid4(p,cry=.08,lid=-.1,jaw=j),PC,dict(q,gaze=(.05,0)));o.append(pk(r))
    dump('prof',o)
if __name__=='__main__':
    for k in(sys.argv[1:] or('rooms','pairs','close','prof')):globals()[k]()
    L=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
    def cp(bg,q):im=bg.copy();x,y=q['o'];h,w=q['m'].shape;im[y:y+h,x:x+w][q['m']]=q['im'][q['m']];return im
    r=L('rooms');o=[r['R']['im'],r['H']['im']]
    try:p=L('pairs');o+=[cp(r['R']['im'],p['R'][0]),cp(r['M']['im'],p['M'][1])]
    except Exception as e:print(e)
    try:p=L('close');o+=[cp(r['C']['im'],p['C'][i]) for i in(0,3,5)]+[cp(r['H']['im'],p['H'][i]) for i in(0,3)]
    except Exception as e:print(e)
    try:p=L('prof');o+=[cp(r['P']['im'],p[i]) for i in(0,5,9,12)]
    except Exception as e:print(e)
    while len(o)%7:o.append(o[0]*0)
    cv2.imwrite(A_+'../ref/bp.png',np.concatenate([np.concatenate(o[i:i+7],1) for i in range(0,len(o),7)])[...,::-1])
