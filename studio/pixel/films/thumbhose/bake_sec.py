from sect0 import *
import leaf
e=np.cross(n,AX_A);leaf.PH0=float(np.arctan2(e@leaf._e2,e@leaf._e1)+np.radians(30))
KS=(0.,.045,.09)
Q='q' in sys.argv
V_=dict(mid=(.168,ORG+(-LX)*.018+R[0]*.006),near=(.060,ORG+AX_A*.0095-R[0]*.000))
def walls(d,ext,cen):
    """cut edge of the aortic wall: the real mesh sectioned by the same plane"""
    a=d['im'];m0=d['m'];k=np.zeros((520,300),np.uint8)
    asc=[m for nn,m in organ._load(BV) if re.search('ascending_aorta|aortic_arch',nn)]+[rootopen()]
    s=520/ext;w=.0019*s
    for m in asc:
        S=trimesh.intersections.mesh_plane(m,n,rc)
        for P in S:
            if ((P-ORG)@AX_A).min()<.001 or ((P-ORG)@R[0]).max()>.030:continue
            z=pj(P,cen,ext);cv2.line(k,*[tuple(int(v) for v in np.round(p*8)) for p in z],1,int(round(w)),shift=3)
    # the strip of root wall between the aorta and the septum: line of the wall + its inner face
    sn=520/.060;cn=V_['near'][1];N2S=lambda P:pj(np.array([cn+(x-150)/sn*R[0]+(260-y)/sn*R[1] for x,y in P]),cen,ext)
    hole=np.zeros((520,300),np.uint8);cv2.fillPoly(hole,[np.round(N2S([(188,205),(236,205),(236,240),(226,300),(222,334),(205,322),(190,292)])*8).astype(np.int32)],1,shift=3);kd=d['kind'];h=(hole>0)&((kd==6)|(kd==2)|(kd==1)|(kd<0))&(d['cut']<0)
    bb=np.tile(B8,(66,38))[:520,:300];yy,xx=np.mgrid[0:520,0:300];nz=vn(np.stack([xx,yy,0*xx],-1)*1.,.2,3);pl=hcut.PAL['r'];a[h]=pl[np.clip((.30+.05*nz)*11+bb*.75,0,10).astype(int)][h];m0=m0|h
    cv2.polylines(k,[np.round(N2S([(232,228),(229,262),(226,300),(223,330)])*8).astype(np.int32)],False,1,int(round(w)),shift=3)
    k=k>0;solid=(d['cut']>=0)&(d['cut']!=1)
    keep=k&~solid
    o=(cv2.dilate(keep.astype(np.uint8),np.ones((3,3)))>0)&~keep&~solid;a[o]=(18,3,10);ed=cv2.distanceTransform(keep.astype(np.uint8),cv2.DIST_L2,5);yy,xx=np.mgrid[0:520,0:300]
    pal=hx('8c2a2c b8463e dc6a56 f4967a fcc4a4');bb=np.tile(B8,(66,38))[:520,:300];g=.55+.25*np.sin((xx*.8+yy*.5)*.9)+.4*bb*.7-.25*(ed<1.5)*0;a[keep]=pal[np.clip((g*4.2),0,4).astype(int)][keep];a[keep&(ed<1.5)]=(255,176,150)
    d['m']=m0|keep|o;d['wall']=keep;return d
if __name__=='__main__':
    O={}
    for nm,(ext,cen) in V_.items():
        for i,k in enumerate(KS):
            if Q and i!=2:continue
            setvalve(k,1.,.0001 if k else 0.);d=walls(sec(ext,cen,aon=5 if Q else 22),ext,cen);d.pop('view');O[(nm,i)]=d;print(nm,i,flush=True)
        O[nm]=dict(ext=ext,slit=pj(ORG+AX_A*.0085,cen,ext),ring=pj(ORG,cen,ext),ap=pj(ap,cen,ext),up=pj(ORG+AX_A*.03,cen,ext));print(nm,{a:np.round(b,1) for a,b in O[nm].items()})
    if not Q:pickle.dump(O,open(ME+'a/sec.pkl','wb'))
    a=[]
    for nm in V_:
        for i in range(3):
            if (nm,i) in O:z=O[(nm,i)]['im'].copy();z[~O[(nm,i)]['m']]=(10,30,26);a.append(z)
    cv2.imwrite(ME+'tmp/s1.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=2 if Q else 1.1,fy=2 if Q else 1.1,interpolation=0))
