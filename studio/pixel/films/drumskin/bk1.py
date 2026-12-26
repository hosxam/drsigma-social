"""boy in bed, bolt upright; hand on the ear"""
from bed import *
def poses():
    H=dict(SITB,neck=(5,0,-11),waist=(5,0,-3),shR=(-14,0,9),elR=(-34,24,0));H=solve(H,1,EAR(H,1,.10)+np.array([0,0,.010]),(-60,40,-120,0,0,0),face_=(-1,0,0),up=(-.25,1,-.3),el=(.24,.24,.06),w=(1400,0,0,3))
    P=[]
    for a,k in((-58,0),(-34,.35),(-10,.75),(7,1.)):
        q=dict(SITB,waist=(a*.55,0,-3*k),rroot=(a*.45,0,0),neck=(-a*.10+4,0,-11*k));q['hipL']=(-84-a*.45,0,-6);q['hipR']=(-84-a*.45,0,6)
        for n in('shL','elL','shR','elR'):q[n]=tuple(np.array(SITB[n])*(1-k)+np.array(H[n])*k)
        q['twL']=H['twL']*k;P.append(q)
    return H,P
def base(op=0.):return bwalls()+matt()+[pillow()]+table(op)+lampm()+[quilt(),fold()]
if __name__=='__main__':
    H,P=poses();o={};B=base();CR=dict(cry=.36,jaw=.30,lid=.12)
    L=[('r0',P[0],dict(lid=1.)),('r1',P[1],dict(lid=.6)),('r2',P[2],dict(lid=-.1,cry=.2,jaw=.2)),('r3',P[3],dict(CR,lid=-.1)),('h0',H,CR),('h1',dict(H,neck=(8,0,-14),waist=(7,0,-4)),dict(cry=.42,jaw=.42,lid=1.)),('h2',dict(H,neck=(3,14,-8)),dict(cry=.3,jaw=.0,lid=.05)),('h3',dict(H,neck=(3,14,-8)),dict(cry=.3,jaw=.0,lid=1.))]
    if T_:L=[L[0],L[2],L[3],L[5]]
    for n,p,f in L:
        d=go(B+kid5(p,**f),WC5,f=dict(red=.55,**f));o[n]=np.ascontiguousarray(d['im']);(lidline(o[n],p,WC5,f.get('cry',0),BW,BHH) if f['lid']>.7 else 0);print(n,round(time.time()-t0),flush=True)
    cx,cy,cz=.31,.80,ZW5+.05;o['clk']=proj(WC5,np.array([(cx,cy,cz),(cx+.126,cy,cz),(cx,cy+.126,cz)]),BW,BHH)[:,:2]
    if T_:cv2.imwrite(HERE+'t/bed.png',np.concatenate([o[k][100:520,60:420] for k in o if k!='clk'],1)[...,::-1])
    else:W1('bed',o)
