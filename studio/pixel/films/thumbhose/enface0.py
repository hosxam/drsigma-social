from leaf import *
import leaf
def tube():
    th=np.linspace(0,2*np.pi,97);zs=np.linspace(.0105,.050,40);V=[]
    for z in zs:
        q=(z-.0105)/.0395;r=.0113+.004*q+.024*q**1.6;rr=r*(1+.012*np.sin(th*3+1)+.012*np.sin(th*7+q*4));V.append(W3(rr,th,z+0*th))
    V=np.array(V).reshape(-1,3);n=97;F=[]
    for a in range(39):
        for b in range(96):p=a*n+b;F+=[(p,p+1,p+n+1),(p,p+n+1,p+n)]
    return trimesh.Trimesh(V,np.array(F),process=False)
organ._C['tube']=[('tube',tube())];organ._C['root']=[('root',rootopen())]

z=AX_A;up=np.array([0,0,1.]);up=up-(up@z)*z;up/=np.linalg.norm(up);R=np.stack([np.cross(up,z),up,z]);organ.nview=lambda *a:R
LE=hx('2e0a12 5a1c22 8c3a38 b8605a d88a7c eeb09e fad0c0 ffe8dc fff6f0 ffffff ffffff');CH=hx('4a3a24 7a6440 a48c60 c8b284 e0d0a6 f0e6c8 faf4e2 fffdf4 ffffff ffffff ffffff');TB=hx('1c0408 380810 5a0e18 801822 a02a2c bc443c d26652 e68e74 f4b69c fcdcc8 fff4ea');RT=hx('200610 3c0e1c 5e182a 82283a a23e4a bc5c60 d2807c e6a69c f4c8bc fce4da fff6f0')
def en(k,ch,g=0.,ext=.0400,w=300,h=520,aon=14):
    setvalve(k,ch,g);return sprite([('tube','.',TB,'wet'),('root','.',RT,'wet'),('lf','leaf',LE,'smooth'),('lf','chalk',CH,'bone')],w,h,ext=ext,cen=ORG+AX_A*.006,aon=aon,aol=.012,edge=.004)

def frame_mesh(open_=1.):
    r=.0099*open_;n=9;Z=[-.0015,.0030,.0075,.0120];P=lambda i,j:W3(np.array([r]),np.array([(i+(j%2)*.5)*2*np.pi/n]),np.array([Z[j]]))[0];M=[]
    for j in range(3):
        for i in range(n):
            a=P(i,j)
            for di in((0,-1) if j%2==0 else (0,1)):
                b=P(i+di,j+1);M.append(trimesh.creation.cylinder(radius=.00036,segment=[a,b],sections=8))
            M.append(trimesh.creation.icosphere(subdivisions=1,radius=.0005).apply_translation(a))
    for i in range(n):M.append(trimesh.creation.icosphere(subdivisions=1,radius=.0005).apply_translation(P(i,3)))
    return trimesh.util.concatenate(M)
STL=hx('10141c 283040 465468 687a90 8c9cb0 b0bcca d0d8e0 eaeef2 ffffff ffffff ffffff');BO=hx('4a2c1c 7c5238 a87c5c cca484 e2c4a6 f0dcc4 faeede fffaf2 ffffff ffffff ffffff')
def newv(k,aon=14,ext=.0400):
    ra,hh=leaf.RA,leaf.HH;leaf.RA=.0101;setvalve(1.06,.75,0.,'old');leaf.RA=.0094;L=[cusp(i,k,0.,0.) for i in range(3)];organ._C['nl']=[('nleaf%d'%i,m) for i,(m,c) in enumerate(L)];leaf.RA,leaf.HH=ra,hh;organ._C['st']=[('stent',frame_mesh())]
    return sprite([('tube','.',TB,'wet'),('root','.',RT,'wet'),('old','leaf',LE,'smooth'),('old','chalk',CH,'bone'),('st','.',STL,'x'),('nl','.',BO,'smooth')],300,520,ext=ext,cen=ORG+AX_A*.006,aon=aon,aol=.012,edge=.004)
if __name__=='__main__':
    import sect0
    organ._C['root']=[('root',rootopen())]
    e=np.cross(sect0.n,AX_A);leaf.PH0=float(np.arctan2(e@leaf._e2,e@leaf._e1)+np.radians(30));Q='q' in sys.argv
    sl=lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'])
    if Q:l=[en(.5,.5,aon=6),en(.06,1.,.0001,aon=6),newv(0.,6),newv(.95,6)]
    else:
        O={};n_=11;O['grow']=[sl(en(float(lp_(.95,.09,(i/(n_-1))**.8)),float((i/(n_-1))**1.1),.0001)) for i in range(n_)];print('grow')
        O['beat']=[sl(en(k,1.,.0001 if k else 0.)) for k in(0.,.03,.06,.09)];O['new']=[sl(newv(k)) for k in(0.,.2,.45,.7,.95)];pickle.dump(O,open(ME+'a/enf.pkl','wb'));l=O['grow'][::3]+O['beat'][::3]+O['new'][::4]
    show(l,ME+'tmp/en.png',k=1.4,bg=(24,4,10))
